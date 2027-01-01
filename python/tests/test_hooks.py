"""Rumours and adventure hooks: availability, selection, text safety and the players' copy."""

import dataclasses
import itertools
import json
import re
from collections import Counter
from collections.abc import Iterator

import pytest
from support import (
    generate,
    generate_uncached,
    harmless_habits,
    hide_festival_secrets,
    hide_tells,
    profile_of,
    without_encounters,
)

from fantasy_lore import EnclaveGenerator, SettlementType, tables
from fantasy_lore.cli import main
from fantasy_lore.dice import derived_rng
from fantasy_lore.enclave import _hide_factions, settlement_to_dict
from fantasy_lore.hooks import build as hooks_module
from fantasy_lore.hooks.build import CATALOG, HOOK_COUNT, generate_hooks, lore_text
from fantasy_lore.hooks.templates import HookTemplate
from fantasy_lore.i18n import Language
from fantasy_lore.models import District, Entry, Hook, Settlement
from fantasy_lore.profile_rules import INN_LIKE, RIVER_LOCATIONS, WATER_LOCATIONS
from fantasy_lore.world.info import RELATIONS, ProfileWorld, WorldNeighbour

T = SettlementType
PROFILES = ("underhill", "moonlight", "greenway_wharf")
SEEDS = range(1, 301)


def _profile(name):
    return profile_of(name)


def _sweep(stype, seeds=SEEDS):
    """Settlements of ``stype`` for a range of seeds (shared: never modify them)."""
    return [generate(stype, seed) for seed in seeds]


# -- the catalogue ----------------------------------------------------------------------------


def test_the_catalogue_is_large_enough_and_keys_are_unique():
    keys = [t.key for t in CATALOG]
    assert len(keys) == len(set(keys))
    assert len(CATALOG) >= 60
    assert sum(1 for t in CATALOG if not t.sources) >= 12
    assert all(len(t.variants) >= 1 for t in CATALOG)


def test_both_languages_are_written_for_every_variant():
    for template in CATALOG:
        for variant in template.variants:
            for pair in (variant.rumour, variant.truth):
                assert len(pair) == 2 and all(len(text) > 30 for text in pair), template.key
                assert pair[0] != pair[1], template.key
            # a Spanish text is not the English one with the words left in place
            assert not re.search(r"\b(the|and|with)\b", variant.rumour[1]), template.key
            assert variant.truth[0].count(".") >= 2 and variant.truth[1].count(".") >= 2


def test_some_hooks_have_variants():
    assert sum(1 for t in CATALOG if len(t.variants) >= 2) >= 12


# Tables of every (type, field) a condition may use. Fields without a table are constants of
# the generator (city and capital visitor flow).
_PREFIX = {
    T.TRADING_POST: "TRADING_POST",
    T.VILLAGE: "VILLAGE",
    T.VILLA: "VILLA",
    T.CITY: "CITY",
    T.CAPITAL: "CAPITAL",
    T.FORTIFICATION: "FORTIFICATION",
}
_SPECIALTY = {T.VILLAGE: "VILLAGE_PRODUCTION", T.VILLA: "VILLA_FOCUS"}
_LEADERSHIP = {
    T.CITY: "CITY_GOVERNMENT",
    T.CAPITAL: "CAPITAL_GOVERNMENT",
    T.FORTIFICATION: "FORTIFICATION_COMMANDER_TYPE",
}
_CRIME = {T.TRADING_POST: "TRADING_POST", T.VILLAGE: "VILLAGE", T.FORTIFICATION: "FORTIFICATION"}
_CONSTANT_VISITORS = {T.CITY: {"Very High"}, T.CAPITAL: {"Extreme"}}


def _labels(obj) -> set[str]:
    if isinstance(obj, Entry):
        return {obj.label}
    if isinstance(obj, str):
        return {obj}
    if isinstance(obj, (list, tuple)):
        return set().union(*(_labels(item) for item in obj)) if obj else set()
    return set()


def _table(stype: SettlementType, field: str) -> set[str] | None:
    """Every label of the table behind ``field`` for ``stype`` (None: the type has none)."""
    p = _PREFIX[stype]
    name = {
        "specialty": _SPECIALTY.get(stype, f"{p}_SPECIALTY"),
        "leadership": _LEADERSHIP.get(stype, f"{p}_LEADERSHIP"),
        "crime_rate": f"{_CRIME[stype]}_CRIME_RATE" if stype in _CRIME else "COMMON_CRIME_RATE",
        "attitude": "FORTIFICATION_RELATIONS" if stype is T.FORTIFICATION else f"{p}_ATTITUDE",
        "morale": "FORTIFICATION_MORALE",
        "purpose": "FORTIFICATION_PURPOSE",
        "adversities": "VILLAGE_ADVERSITY_KINDS",
        "landmarks": f"{p}_LANDMARKS",
        "government_buildings": "CAPITAL_GOVERNMENT_BUILDINGS",
        "location": f"{p}_LOCATION",
        "age": f"{p}_AGE",
        "wealth": f"{p}_WEALTH",
        "law_enforcement": f"{p}_LAW_ENFORCEMENT",
        "visitor_flow": f"{p}_VISITOR_FLOW",
        "condition": f"{p}_CONDITION",
        "services": f"{p}_SERVICES",
        "shops": f"{p}_SHOPS",
        "worship_places": f"{p}_WORSHIP_PLACES",
    }[field]
    if field == "visitor_flow" and stype in _CONSTANT_VISITORS:
        return _CONSTANT_VISITORS[stype]
    table = getattr(tables, name, None)
    return None if table is None else _labels([v for _, v in table] if _is_dice(table) else table)


def _is_dice(table) -> bool:
    return bool(table) and isinstance(table[0], tuple) and isinstance(table[0][0], int)


def test_every_label_a_condition_uses_exists_in_its_table():
    for template in CATALOG:
        for cond in template.when:
            if not cond.labels:
                continue
            known: set[str] = set()
            for stype in template.types:
                for field in cond.fields:
                    found = _table(stype, field)
                    if found:
                        known |= found
            assert cond.labels <= known, (template.key, sorted(cond.labels - known))
            # and every type the hook is offered to can reach at least one of its labels
            for stype in template.types:
                reachable = set()
                for field in cond.fields:
                    reachable |= _table(stype, field) or set()
                assert reachable & cond.labels, (template.key, stype)


def test_the_tables_used_above_match_what_the_generators_produce():
    """Guards the map of tables: every label that a sweep produces is in its table."""
    for stype in SettlementType:
        for s in _sweep(stype, range(1, 120)):
            for field in ("location", "age", "wealth", "crime_rate", "visitor_flow", "attitude"):
                label = getattr(s, field).label
                assert label in (_table(stype, field) or set()), (stype, field, label)


# A hook that needs a notable place of a family may speak of that kind of place
_FAMILIES_OF = {
    frozenset(INN_LIKE): ("inn",),
    frozenset({"Tavern"}): ("tavern",),
    frozenset({"Healer", "Healers"}): ("healer",),
    frozenset({"Library", "Great Library"}): ("library",),
}


def _guaranteed(template: HookTemplate, labels: frozenset[str], *fields: str) -> bool:
    if template.place_family and template.place_family in _FAMILIES_OF.get(labels, ()):
        return True
    return any(
        (not fields or set(c.fields) & set(fields)) and (c.labels & labels or not labels)
        for c in template.when
    )


_LINT = [
    # (English pattern, Spanish pattern, what must guarantee it)
    (r"\binn(keeper)?\b", r"posad", lambda t: _guaranteed(t, frozenset(INN_LIKE))),
    (r"tavern", r"taberna", lambda t: _guaranteed(t, frozenset({"Tavern"}))),
    (r"healer", r"curander", lambda t: _guaranteed(t, frozenset({"Healer", "Healers"}))),
    (
        r"temple|shrine|priest|clergy|worship|faithful|pilgrim|relic",
        r"templo|santuario|sacerdot|clero|\bculto|fieles|peregrin|reliquia|cepillo",
        lambda t: (
            _guaranteed(
                t,
                frozenset(
                    {"Grand Temple", "Central Temple", "Religious Capital", "Religious Center"}
                ),
            )
            or _guaranteed(t, frozenset(), "worship_places")
            or t.place_family in ("temple", "shrine")
        ),
    ),
    (r"\bwalls?\b", r"muros?\b|muralla", lambda t: _guaranteed(t, frozenset({"Walls"}))),
    (
        r"\b(sea|shore|tide|harbou?r|ship|sailors?|wreck|boats?|dockers?)\b",
        r"\bmar\b|orilla|marea|puerto|barco|marinero|naufrag|estibador|barquito|costa\b",
        lambda t: _guaranteed(t, frozenset(WATER_LOCATIONS | RIVER_LOCATIONS | {"Harbor Complex"})),
    ),
    (r"\bmin(e|er|ers)\b", r"\bmina\b|minero", lambda t: _guaranteed(t, frozenset({"Mining"}))),
    (
        r"\b(guards|guardsmen|the watch|patrols?|sheriff|militia|garrison|soldiers?|sergeants?)\b",
        r"guardias|patrullas?|alguacil|milicia|guarnición|soldados?|sargentos?",
        lambda t: (
            t.types == frozenset({T.FORTIFICATION})
            or _guaranteed(t, frozenset(), "law_enforcement")
        ),
    ),
    (r"\bbridges?\b", r"puente", lambda t: _guaranteed(t, frozenset({"Bridges"}))),
    (
        r"\b(farm\w*|crops?|harvest\w*|fields?)\b",
        r"labrador|cultivo|cosecha|\bcampos?\b",
        lambda t: _guaranteed(t, frozenset({"Agriculture"})),
    ),
    (
        r"\blibrar(y|ians)\b",
        r"bibliotec",
        lambda t: _guaranteed(t, frozenset({"Library", "Great Library"})),
    ),
]


def test_a_text_names_a_building_or_a_trade_only_when_its_condition_guarantees_it():
    for template in CATALOG:
        for variant in template.variants:
            en = " ".join((variant.rumour[0], variant.truth[0])).lower()
            es = " ".join((variant.rumour[1], variant.truth[1])).lower()
            for pattern_en, pattern_es, guarantee in _LINT:
                for text, pattern in ((en, pattern_en), (es, pattern_es)):
                    if re.search(pattern, text):
                        assert guarantee(template), (template.key, pattern)


# -- availability and selection ---------------------------------------------------------------


def test_general_hooks_are_always_available():
    general = [t for t in CATALOG if not t.sources]
    assert not any(t.when or t.check for t in general)
    for stype in SettlementType:
        for s in _sweep(stype, range(1, 25)):
            for template in general:
                assert template.matched_sources(s) == [], (template.key, stype)


@pytest.mark.parametrize("stype", list(SettlementType))
def test_every_settlement_gets_its_full_count_without_repeats(stype):
    expected = {
        T.VILLAGE: 2,
        T.TRADING_POST: 2,
        T.VILLA: 2,
        T.FORTIFICATION: 2,
        T.CITY: 3,
        T.CAPITAL: 3,
    }[stype]
    assert HOOK_COUNT[stype] == expected
    for s in _sweep(stype):
        # the rumours about the society come after these (see test_hooks_society)
        hooks = [h for h in s.hooks if h.sources != ["society"]]
        assert len(hooks) == expected, (stype, s.seed)
        assert len({h.key for h in hooks}) == expected
        # the hooks that name a notable place are capped by PLACE_LIMIT instead (see its test)
        mains = [h.sources[0] for h in hooks if h.sources and h.sources != ["notable_places"]]
        assert len(mains) == len(set(mains)), (stype, s.seed, mains)


@pytest.mark.parametrize("stype", list(SettlementType))
def test_a_hook_tied_to_the_data_is_used_whenever_one_is_available(stype):
    for s in _sweep(stype):
        tied_available = any(t.sources and t.matched_sources(s) is not None for t in CATALOG)
        assert tied_available == any(h.sources for h in s.hooks), (stype, s.seed)


def _constructed_districts(s: Settlement) -> list[Settlement]:
    """Cities with the districts a rolled sweep cannot give: an empty one, two with one name."""
    districts = [
        dataclasses.replace(d, inhabitants=0 if i == 0 else 10 * (i + 1))
        for i, d in enumerate(s.districts)
    ]
    twin = [dataclasses.replace(d, name=s.districts[0].name) for d in s.districts]
    return [
        dataclasses.replace(s, districts=districts),
        dataclasses.replace(s, districts=twin),
    ]


def _in_a_world(s: Settlement) -> Settlement:
    """The settlement with a world that has a neighbour of every relation (the diplomacy hooks)."""
    neighbours = tuple(WorldNeighbour("Zorbia", relation) for relation in RELATIONS)
    world = ProfileWorld("azgaar", "1.162.0", False, False, neighbours=neighbours)
    return dataclasses.replace(s, world=world)


def _available_settlements(template: HookTemplate) -> Iterator[Settlement]:
    """Settlements the template fits, made one at a time: a test stops at the one it needs, and no
    seed is generated past it."""
    if template.key in ("dist_empty", "dist_twin"):  # no rolled city has them
        for city in _sweep(T.CITY, range(1, 30)):
            yield from (c for c in _constructed_districts(city) if template.matched_sources(c))
        return
    types = sorted(template.types, key=lambda t: t.value)
    for seed in range(1, 400):
        for stype in types:
            s = generate(stype, seed)
            if template.key.startswith("world_"):
                s = _in_a_world(s)
            if template.matched_sources(s) is not None:
                yield s


@pytest.mark.parametrize("template", CATALOG, ids=lambda t: t.key)
def test_every_hook_is_reachable(template):
    found = False
    for s in itertools.islice(_available_settlements(template), 6):
        found = True
        # what fits does not depend on the seed: only the draw is repeated (generate_hooks)
        available = hooks_module._available(s)
        for seed in range(400):
            chosen = hooks_module._choose(s, available, derived_rng(seed, "hooks"))
            if any(t is template for t, _ in chosen):
                return
    assert found, f"{template.key} is never available"
    raise AssertionError(f"{template.key} is never drawn")


def test_every_variant_renders_in_both_languages():
    for template in CATALOG:
        s = next(_available_settlements(template), None)
        assert s is not None, template.key
        rng = derived_rng(1, "check")
        for variant in template.variants:
            slots = template.slots(s, rng) if template.slots else None
            hook = hooks_module._render(template, variant, slots, [])
            for text in (hook.rumour, hook.truth):
                for language in Language:
                    shown = text.get(language)
                    assert shown and "{" not in shown and "}" not in shown, template.key


def _city_with(districts: list[District]) -> Settlement:
    base = EnclaveGenerator().generate_settlement(T.CITY, seed=5)
    return dataclasses.replace(base, districts=districts)


def _rumours_of(s: Settlement, key: str) -> list[Hook]:
    found = []
    for seed in range(300):
        found += [h for h in generate_hooks(dataclasses.replace(s, seed=seed)) if h.key == key]
    return found


def test_the_district_hooks_cite_the_names_of_a_map():
    mapped = _city_with(
        [
            District("Gold Hill", "Large", "Rich", id="d1", inhabitants=900),
            District("Mud Row", "Small", "Poor", id="d2", inhabitants=0),
            District("Old Gate", "Small", "Moderate", id="d3", inhabitants=40),
            District("Old Gate", "Small", "Moderate", id="d4", inhabitants=50),
        ]
    )
    poor_rich = _rumours_of(mapped, "dist_poor_rich")
    assert poor_rich
    for hook in poor_rich:
        for text in (hook.rumour, hook.truth):
            assert "Mud Row" in text.en and "Gold Hill" in text.en
            assert "Mud Row" in text.es and "Gold Hill" in text.es
    for hook in _rumours_of(mapped, "dist_empty"):
        assert "Mud Row" in hook.rumour.en and "Mud Row" in hook.rumour.es
    twins = _rumours_of(mapped, "dist_twin")
    assert twins
    for hook in twins:
        assert "Old Gate" in hook.rumour.en and "Old Gate" in hook.rumour.es


def test_the_district_hooks_name_rolled_districts_with_their_article():
    rolled = _city_with(
        [District("Harbor", "Small", "Poor"), District("Noble Quarter", "Large", "Rich")]
    )
    hooks = _rumours_of(rolled, "dist_poor_rich")
    assert hooks
    for hook in hooks:
        assert "the Harbor" in hook.rumour.en and "the Noble Quarter" in hook.rumour.en
        assert "el puerto" in hook.rumour.es and "el barrio noble" in hook.rumour.es
    plain = _city_with([District("Harbor", "Small", "Poor"), District("Slums", "Large", "Poor")])
    assert not _rumours_of(plain, "dist_poor_rich")


# -- the profile, the dice and the lore ---------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
@pytest.mark.parametrize("name", PROFILES)
def test_with_a_profile_the_hooks_follow_the_final_lists(name, stype):
    profile = _profile(name)
    for seed in range(1, 41):
        s = generate(stype, seed, profile)
        keys = {h.key for h in s.hooks}
        if "place_inn" in keys:
            assert INN_LIKE & set(s.services + s.shops)
        if "place_tavern" in keys:
            assert "Tavern" in s.services + s.shops
        if "place_worship" in keys:
            assert s.worship_places
        if "loc_coast" in keys:
            assert s.location.label in WATER_LOCATIONS
        if "loc_river" in keys:
            assert s.location.label in RIVER_LOCATIONS


def test_the_hooks_move_no_other_field(monkeypatch):
    """The same type and seed give the same data and the same lore with and without hooks."""

    def build(on: bool):
        make = generate if on else generate_uncached  # switched off: never the shared ones
        if not on:
            monkeypatch.setattr("fantasy_lore.generators.base.generate_hooks", lambda s: [])
            monkeypatch.setattr(
                "fantasy_lore.generators.base.generate_society_hooks", lambda s, e: []
            )
        else:
            monkeypatch.undo()
        out = []
        for stype in SettlementType:
            for seed in range(1, 40):
                out.append(make(stype, seed))
            for name in PROFILES:
                out.append(make(stype, 5, _profile(name)))
        return out

    with_hooks = build(True)
    without = build(False)
    for a, b in zip(with_hooks, without, strict=True):
        da, db = settlement_to_dict(a), settlement_to_dict(b)
        assert da["hooks"] and not db["hooks"]
        # the people are told what the rumours say (a ruling family has an heir): they may differ
        for key in (
            "hooks",
            "lore",
            "society",
            "festivals",
            "customs",
            "legends",
            "prices",
            "trade",
            "food",
            "laws",
            "history",
            "notices",
            "around",
            "weather",
            "faith",
            "encounters",
        ):
            da.pop(key)
            db.pop(key)
        assert da == db
        # the lore is the same up to the people and gains the rumours at its end
        for language, people, rumours in (
            ("en", "PEOPLE:", "RUMOURS:"),
            ("es", "GENTE:", "RUMORES:"),
        ):
            ta, tb = getattr(a.lore, language), getattr(b.lore, language)
            assert ta.split(people)[0] == tb.split(people)[0]
            assert f"\n\n{rumours}\n1. " in ta and rumours not in tb


def test_the_hooks_use_a_stream_of_their_own_and_are_deterministic():
    s = EnclaveGenerator().generate_settlement(T.CITY, seed=42)
    assert generate_hooks(s) == s.hooks[: HOOK_COUNT[T.CITY]] == generate_hooks(s)
    other = dataclasses.replace(s, seed=43)
    assert generate_hooks(other)  # a different seed has a stream of its own
    assert derived_rng(42, "hooks").random() == derived_rng(42, "hooks").random()
    assert derived_rng(42, "hooks").random() != derived_rng(42, "places").random()


@pytest.mark.parametrize("stype", list(SettlementType))
def test_the_lore_has_the_rumours_and_then_the_truths_for_the_master(stype):
    s = EnclaveGenerator().generate_settlement(stype, seed=7)
    for language, rumours, master in (
        (Language.EN, "RUMOURS:", "FOR THE GAME MASTER"),
        (Language.ES, "RUMORES:", "PARA EL MÁSTER"),
    ):
        narrative = s.lore.get(language)
        full = lore_text(s, language)
        assert narrative.rstrip().splitlines()[-len(s.hooks) - 1] == rumours
        assert master not in narrative
        assert full.startswith(narrative) and master in full
        assert full.index(rumours) < full.index(master)
        for number, hook in enumerate(s.hooks, 1):
            assert f"{number}. {hook.rumour.get(language)}" in narrative
            assert f"{number}. {hook.truth.get(language)}" in full
            assert hook.truth.get(language) not in narrative


# -- the players' copy --------------------------------------------------------------------------


def _generate_cli(capsys, *args):
    assert main(["generate", *args]) == 0
    return capsys.readouterr().out


@pytest.mark.parametrize("stype", list(SettlementType))
@pytest.mark.parametrize("fmt", ["lore", "full", "json"])
@pytest.mark.parametrize("lang", ["en", "es", "both"])
def test_players_leaves_no_truth_in_any_format(capsys, stype, fmt, lang):
    base = ["--type", stype.value, "--seed", "42", "--format", fmt, "--lang", lang]
    s = EnclaveGenerator().generate_settlement(stype, seed=42)
    master = _generate_cli(capsys, *base)
    players = _generate_cli(capsys, *base, "--players")
    shown = list(Language) if fmt == "json" or lang == "both" else [Language(lang)]
    for hook in s.hooks:
        for language in shown:
            assert hook.truth.get(language) in master
            assert hook.truth.get(language) not in players
            assert hook.rumour.get(language) in players
    # the truths are in no other language either
    for hook in s.hooks:
        for text in (hook.truth.en, hook.truth.es):
            assert text not in players
    assert "FOR THE GAME MASTER" not in players and "PARA EL MÁSTER" not in players
    if fmt != "json":
        # nothing else changes: the copy is the full text without the section of the truths
        cut = master
        for language in shown:
            section = hooks_module.master_for(s, language)
            cut = cut.replace("\n\n" + section, "")
            cut = harmless_habits(cut, s, language)
            cut = without_encounters(cut, language)
        assert cut == players


@pytest.mark.parametrize("stype", list(SettlementType))
def test_the_players_json_is_the_full_json_without_the_truths(stype):
    system = EnclaveGenerator()
    s = system.generate_settlement(stype, seed=3)
    full = json.loads(system.export_to_json(s))
    players = json.loads(system.export_to_json(s, players=True))
    assert all("truth" in hook for hook in full["hooks"])
    assert all("truth" not in hook for hook in players["hooks"])
    for hook in full["hooks"]:
        del hook["truth"]
    for person in full["society"]["people"]:
        del person["secret"]
    _hide_factions(full["society"])
    hide_festival_secrets(full)
    hide_tells(full, s)
    assert players == full
    assert "truth" not in system.export_to_json(s, players=True)
    assert '"secret"' not in system.export_to_json(s, players=True)


@pytest.mark.parametrize("stype", list(SettlementType))
def test_the_players_text_is_the_full_text_without_its_last_section(stype):
    system = EnclaveGenerator()
    s = system.generate_settlement(stype, seed=11)
    for language in Language:
        full = system.export_to_text(s, language)
        players = system.export_to_text(s, language, players=True)
        assert full.startswith(players)
        assert (
            full[len(players) :]
            .lstrip()
            .startswith("FOR THE GAME MASTER" if language is Language.EN else "PARA EL MÁSTER")
        )
        assert players == s.lore.get(language)


def test_the_json_of_a_batch_follows_players_too(capsys):
    out = _generate_cli(capsys, "--type", "village", "--seed", "1", "-n", "3", "-f", "json")
    batch = json.loads(out)
    assert all("truth" in h for s in batch for h in s["hooks"])
    out = _generate_cli(
        capsys, "--type", "village", "--seed", "1", "-n", "3", "-f", "json", "--players"
    )
    assert not any("truth" in h for s in json.loads(out) for h in s["hooks"])


def test_every_seed_produces_hooks_with_the_expected_fields():
    for stype in SettlementType:
        for s in _sweep(stype, range(1, 40)):
            for hook in s.hooks:
                assert isinstance(hook, Hook) and hook.key
                assert hook.rumour.en and hook.rumour.es and hook.truth.en and hook.truth.es
    counts = Counter(h.key for s in _sweep(T.VILLAGE, range(1, 120)) for h in s.hooks)
    assert len(counts) > 8
