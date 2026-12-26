"""Content version 18: festivals and customs.

From version 18 every settlement keeps two to four festivals a year (fewer for a hamlet or a fort,
more for a city or a capital) and one to three local customs. The kinds are catalogued in
``festival_kinds_*`` and ``custom_kinds_*``; ``festivals`` chooses among the ones that fit the
settlement, on a random stream of its own. Versions 1 to 17 give exactly what they gave: no key in
the JSON, no section in the text.
"""

import copy
import dataclasses
import json
import re
from collections import Counter
from pathlib import Path

import pytest
from support import SYSTEM, check_golden, fresh, generate, profile_of

from fantasy_lore import SettlementType, content
from fantasy_lore import festivals as fest
from fantasy_lore.content import since
from fantasy_lore.content_labels import LABELS
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export import settlement_markdown, settlement_tree, settlements_html
from fantasy_lore.faction_agreement import agreed, grammar
from fantasy_lore.formatting import settlement_full, settlement_report
from fantasy_lore.hooks import lore_text
from fantasy_lore.i18n import Language, LocalizedText, with_article_es

T = SettlementType
EN, ES = Language.EN, Language.ES
GOLDEN_DIR = Path(__file__).parent / "snapshots" / "content18"
FACTION_NAMES = {
    "ms": "El Libro Gris",
    "fs": "La Puerta Roja",
    "mp": "Los Cascos Amortiguados",
    "fp": "Las Lanzas Libres",
}
SEEDS = range(1, 61)
SWEEP = [(t, seed) for t in SettlementType for seed in SEEDS]

FORBIDDEN = re.compile(
    r"\b(?:okay|boss|cop|cops|police|sex|sexual|naked|rape|slave|slaves|nazi|jew|jews|muslim"
    r"|christian|christians|church|pope|christmas|easter|halloween|thanksgiving|ramadan|diwali"
    r"|hanukkah|computer|phone|internet|email|dollar|dollars|nuclear|radio|gun|guns|bullet"
    r"|bullets|jail|prison|tourist|tourists)\b",
    re.IGNORECASE,
)
FORBIDDEN_ES = re.compile(
    r"\b(?:iglesia|papa|policía|cárcel|ordenador|teléfono|internet|dólar|dólares|pistola|bala"
    r"|balas|sexo|sexual|desnud[oa]|esclav[oa]s?|navidad|pascua|turistas?)\b",
    re.IGNORECASE,
)
LEFT_OVER = re.compile(r"<[a-z_+=0-9]*:|<[a-z_]+>|[{}]")


def sentences(text: str) -> list[str]:
    return [s for s in re.split(r"(?<=[.!?])\s+", text.strip()) if s]


def festival_text(f, language: Language) -> str:
    return " ".join(
        part.get(language) for part in (f.name, f.text, f.hook, f.leader) if part.get(language)
    )


# -- the catalogue -------------------------------------------------------------------------------


def test_the_version_is_at_least_eighteen_and_has_a_label():
    assert content.CONTENT_VERSION >= 18
    assert LABELS[18] == ("festivals and customs", "fiestas y costumbres")


def test_the_pools_are_big_and_every_kind_is_added_in_version_18():
    assert len(fest.FESTIVALS) >= 80
    assert len(fest.CUSTOMS) >= 120
    assert len(fest.PATRONS) >= 40
    for pool in (fest.FESTIVALS, fest.CUSTOMS, fest.PATRONS, fest.LEAD_PERSON, fest.LEAD_FACTION):
        assert {since(option) for option in pool} == {18}
    assert len({k.key for k in fest.FESTIVALS}) == len(fest.FESTIVALS)
    assert len({k.key for k in fest.CUSTOMS}) == len(fest.CUSTOMS)


def test_the_catalogue_has_the_variety_it_promises():
    kinds = fest.FESTIVALS
    assert len({k.theme for k in kinds}) >= 70
    assert {s for k in kinds for s in k.seasons} == set(fest.SEASONS)
    assert sum(k.hook_secret for k in kinds) >= 30
    assert sum(not k.hook_secret for k in kinds) >= 30
    assert sum(bool(k.lead) for k in kinds) >= 50
    # faction kinds, roles, terrains and specialties are all asked for somewhere
    asked = {t for k in (*kinds, *fest.CUSTOMS) for g in k.need for t in g}
    for token in (
        "coast",
        "river",
        "forest",
        "mountain",
        "desert",
        "tundra",
        "swamp",
        "underground",
    ):
        assert token in asked, token
    for token in ("farm", "mine", "fish", "trade", "faith", "war", "craft", "learning"):
        assert token in asked, token
    assert len({t for t in asked if t.startswith("fac:")}) >= 25


def test_every_kind_can_be_chosen_by_some_settlement():
    for kind in (*fest.FESTIVALS, *fest.CUSTOMS):
        for group in kind.need:
            assert not set(group) <= set(kind.avoid), kind.key
    for kind in fest.FESTIVALS:
        assert kind.seasons and kind.name[0] and kind.hook[0]


@pytest.mark.parametrize("kind", fest.FESTIVALS, ids=lambda k: k.key)
def test_each_festival_kind_reads_well_in_both_languages(kind):
    for i in (0, 1):
        for part in (kind.name[i], kind.text[i], kind.hook[i]):
            assert part == part.strip() and part
            assert "  " not in part
        assert kind.text[i][0].isupper() and kind.text[i].endswith(".")
        assert 2 <= len(sentences(kind.text[i])) <= 3, kind.key
        assert not kind.hook[i].endswith("."), kind.key
        assert not kind.hook[i][0].isupper() or kind.hook[i].startswith("<"), kind.key
    assert kind.text[0] != kind.text[1] and kind.hook[0] != kind.hook[1]
    assert not FORBIDDEN.search(" ".join((kind.name[0], kind.text[0], kind.hook[0]))), kind.key
    assert not FORBIDDEN_ES.search(" ".join((kind.name[1], kind.text[1], kind.hook[1]))), kind.key
    assert kind.name[1].split()[0] in ("El", "La", "Los", "Las"), kind.key  # it has a gender
    assert "<f:" not in kind.text[0] and "<n:" not in kind.text[0]


@pytest.mark.parametrize("kind", fest.CUSTOMS, ids=lambda k: k.key)
def test_each_custom_kind_reads_well_in_both_languages(kind):
    en, es = kind.text
    assert en != es and en[0].isupper() and en.endswith(".") and es.endswith(".")
    assert 1 <= len(sentences(en)) <= 3 and 1 <= len(sentences(es)) <= 3
    assert not FORBIDDEN.search(en) and not FORBIDDEN_ES.search(es), kind.key
    assert "<f:" not in en and "<n:" not in en  # the English needs no agreement
    # a slot is only used when the conditions guarantee it
    needs = {t for g in kind.need for t in g}
    uses = set(re.findall(r"<([a-z_]+)>", en + es))
    if uses & {"place", "place_de", "place_en", "place_a"}:
        assert any(t.startswith("place:") for t in needs), kind.key
    if uses & {"fac", "fac_de", "fac_a"}:
        assert any(t.startswith("fac:") for t in needs), kind.key
    if "deity" in uses:
        assert "deity" in needs, kind.key
    assert uses <= {
        "town",
        "place",
        "place_de",
        "place_en",
        "place_a",
        "fac",
        "fac_de",
        "fac_a",
        "deity",
    }


def test_no_two_kinds_share_a_text_or_a_name():
    for pool in (
        [k.text for k in fest.FESTIVALS],
        [k.name for k in fest.FESTIVALS],
        [k.hook for k in fest.FESTIVALS],
        [k.text for k in fest.CUSTOMS],
    ):
        for i in (0, 1):
            texts = [t[i] for t in pool]
            assert len(set(texts)) == len(texts)


def test_the_patrons_and_the_leader_sentences_agree_in_both_languages():
    for en, es in fest.PATRONS:
        assert en and es and en != es and not FORBIDDEN.search(en)
        assert es[0].isupper() or es.split()[0] in ("el", "la", "los", "las")
    for pool in (fest.LEAD_PERSON, fest.LEAD_FACTION, fest.LEAD_RULER):
        assert len(pool) >= 4 and len({p[0] for p in pool}) == len(pool)
    assert all("<who>" in en and "<who>" in es for en, es in fest.LEAD_PERSON)
    assert all("<fac>" in en and re.search("<fac(_de)?>", es) for en, es in fest.LEAD_FACTION)
    assert all("<who>" in en and "<who>" in es for en, es in fest.LEAD_RULER)
    assert not any("<f:" in en for en, _ in (*fest.LEAD_FACTION, *fest.LEAD_RULER))


# -- present from 18, absent before --------------------------------------------------------------


@pytest.mark.parametrize("version", [1, 2, 9, 16, 17])
@pytest.mark.parametrize("stype", list(SettlementType))
def test_no_version_before_18_has_festivals_or_customs(version, stype):
    s = SYSTEM.generate_settlement(stype, seed=11, content=version)
    assert s.content == version and not s.festivals and not s.customs
    data = settlement_to_dict(s)
    assert "festivals" not in data and "customs" not in data
    for language in (EN, ES):
        assert "FESTIVALS" not in lore_text(s, language) and "FIESTAS" not in lore_text(s, language)
        full = settlement_full(s, language)
        assert "FESTIVALS AND CUSTOMS" not in full and "FIESTAS Y COSTUMBRES" not in full


@pytest.mark.parametrize("stype", list(SettlementType))
def test_version_18_has_them_in_every_format(stype):
    s = generate(stype, 7)
    assert s.content >= 18 and s.festivals and s.customs
    data = settlement_to_dict(s)
    assert len(data["festivals"]) == len(s.festivals) and len(data["customs"]) == len(s.customs)
    for language in (EN, ES):
        heading = fest.HEADING[language]
        assert heading in lore_text(s, language)
        assert heading in settlement_full(s, language)
        names = [f.name.get(language) for f in s.festivals]
        text = settlement_full(s, language)
        markdown = settlement_markdown(s, [language])
        html = settlements_html([s], [language])
        for name in names:
            assert name in text and name in markdown
            assert name.replace("'", "&#x27;") in html or name in html
        assert f"## {heading}" in markdown
        assert f"<h2>{heading}</h2>" in html
        for custom in s.customs:
            assert custom.text.get(language) in text


@pytest.mark.parametrize("fmt", ["obsidian", "foundry"])
@pytest.mark.parametrize("language", [EN, ES])
def test_obsidian_and_foundry_have_the_block_in_the_settlement_note(fmt, language):
    s = generate(T.CITY, 7)
    files = settlement_tree(s, fmt, [language])
    joined = "\n".join(files.values())
    assert fest.HEADING[language] in joined
    for f in s.festivals:
        assert f.name.get(language) in joined
    for c in s.customs:
        assert c.text.get(language) in joined


def test_a_whole_world_run_has_them_from_18_only(tmp_path):
    from test_world_run import run

    for fmt, marker in (("json", '"festivals"'), ("markdown", "FESTIVALS AND CUSTOMS")):
        new = tmp_path / f"new-{fmt}"
        run(new, fmt=fmt)
        pages = [p for p in new.iterdir() if p.stem != "index"]
        assert pages
        assert all(marker in p.read_text("utf-8") for p in pages)
        old = tmp_path / f"old-{fmt}"
        run(old, fmt=fmt, content=17)
        assert all(marker not in p.read_text("utf-8") for p in old.iterdir())


# -- how many ------------------------------------------------------------------------------------


def test_the_counts_follow_the_type():
    counts: dict[str, Counter] = {t.value: Counter() for t in SettlementType}
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        hamlet = stype is T.VILLAGE and s.size.label in fest.HAMLET_SIZES
        counts[stype.value][(len(s.festivals), len(s.customs))] += 1
        assert 2 <= len(s.festivals) <= 4 and 1 <= len(s.customs) <= 3
        if hamlet or stype is T.FORTIFICATION:
            assert len(s.festivals) == 2
        if stype in (T.CITY, T.CAPITAL):
            assert len(s.festivals) >= 3 and len(s.customs) >= 2
        if stype is T.CAPITAL:
            assert len(s.festivals) == 4
        low, high = fest.FESTIVAL_COUNT[stype]
        if not hamlet:
            assert low <= len(s.festivals) <= high
    assert max(f for c in counts["city"] for f, _ in [c]) == 4
    assert {f for f, _ in counts["village"]} == {2, 3}
    assert {c for _, c in counts["city"]} == {2, 3}
    mean = {t: sum(f * n for (f, _), n in c.items()) / sum(c.values()) for t, c in counts.items()}
    assert mean["capital"] > mean["city"] > mean["village"] >= mean["fortification"]


def test_every_kind_is_drawn_by_some_settlement_over_many_seeds():
    drawn = Counter()
    customs = Counter()
    for stype in SettlementType:
        for seed in range(1, 240):
            s = generate(stype, seed)
            drawn.update(f.key for f in s.festivals)
            customs.update(c.key for c in s.customs)
    assert len(drawn) >= 80
    assert len(customs) >= 100
    # only a kind that needs a rare faction or a world can be missing
    missing = {k.key for k in fest.FESTIVALS} - set(drawn)
    for key in missing:
        kind = next(k for k in fest.FESTIVALS if k.key == key)
        assert any(
            t.startswith(("fac:", "place:", "role:")) or t in ("deity",)
            for g in kind.need
            for t in g
        ), key


# -- they fit the settlement ---------------------------------------------------------------------


def test_every_festival_and_custom_fits_the_settlement_it_is_in():
    by_festival = {k.key: k for k in fest.FESTIVALS}
    by_custom = {k.key: k for k in fest.CUSTOMS}
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        env = fest.environment(s)
        for f in s.festivals:
            kind = by_festival[f.key]
            assert fest.fits(kind.need, kind.avoid, env), (stype, seed, f.key)
            assert f.season in kind.seasons, (stype, seed, f.key)
        for c in s.customs:
            kind_c = by_custom[c.key]
            assert fest.fits(kind_c.need, kind_c.avoid, env), (stype, seed, c.key)


def test_what_does_not_belong_is_never_chosen():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        env = fest.environment(s)
        for c in s.customs:
            if c.key.startswith(("coast_", "river_")):
                assert "water" in env.tags and "desert" not in env.tags, (stype, seed, c.key)
            if c.key.startswith("desert_"):
                assert {"desert", "hot"} & env.tags and "cold" not in env.tags
            if c.key.startswith("tundra_"):
                assert env.tags & {"tundra", "cold", "snow"} and "hot" not in env.tags
            if c.key.startswith("mine_"):
                assert "mine" in env.tags
            if c.key.startswith("underground_"):
                assert "underground" in env.tags
        for f in s.festivals:
            if f.key in ("frost_first", "thaw_breaking", "avalanche_vigil", "ice_fishing"):
                assert env.tags & {"cold", "tundra", "mountain"} and not env.tags & {
                    "hot",
                    "desert",
                }
            if f.key in ("water_day", "caravan_return"):
                assert env.tags & {"desert", "hot", "trade", "travel"}
            if f.key in ("boats_blessing", "tide_low", "light_house", "fish_run"):
                assert env.tags & {"coast", "river", "water", "fish", "island", "port"}
            if f.key in ("lamps_down", "dark_hour"):
                assert "underground" in env.tags
            if f.key in ("swallow_return", "flock_drive") and "underground" in env.tags:
                raise AssertionError((stype, seed, f.key))


def test_a_desert_or_cold_village_follows_its_climate():
    seen = Counter()
    for seed in range(1, 400):
        s = generate(T.VILLAGE, seed)
        if s.location.label == "Desert":
            seen["desert"] += 1
            keys = {f.key for f in s.festivals} | {c.key for c in s.customs}
            assert not keys & {"frost_first", "thaw_breaking", "ice_fishing", "tundra_boot_fire"}
        if s.location.label == "Tundra":
            seen["tundra"] += 1
            keys = {f.key for f in s.festivals} | {c.key for c in s.customs}
            assert not keys & {"water_day", "desert_water_first", "hot_noon_rest"}
    assert seen["desert"] and seen["tundra"]


def test_a_fishing_village_blesses_the_boats_and_an_inland_one_does_not():
    fish = inland = 0
    for seed in range(1, 400):
        s = generate(T.VILLAGE, seed)
        keys = {c.key for c in s.customs} | {f.key for f in s.festivals}
        if s.specialty.label == "Fishing":
            fish += 1
        elif s.location.label in ("Plains", "Mountains", "Forest", "Desert", "Underground"):
            inland += 1
            assert not keys & {"coast_boat_names", "coast_blessing_boats", "boats_blessing"}
    assert fish and inland


def test_the_faction_that_leads_is_public_and_a_person_is_a_person_of_the_place():
    led = 0
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        public = {f.id: f for f in s.society.factions if f.public}
        people = {p.id: p for p in s.society.people}
        leaders = []
        for f in s.festivals:
            if not f.leader_kind:
                assert not f.leader_id and not f.leader.en
                continue
            led += 1
            leaders.append(f.leader_id)
            if f.leader_kind == "faction":
                assert f.leader_id in public
                assert f.leader.en == public[f.leader_id].name.en
                assert f.leader.es == public[f.leader_id].name.es
            else:
                assert f.leader_kind == "person" and f.leader_id in people
                assert f.leader.en.startswith(people[f.leader_id].name)
        for faction in s.society.factions:
            if not faction.public:
                for f in s.festivals:
                    assert faction.name.en not in festival_text(f, EN)
                    assert faction.name.es not in festival_text(f, ES)
    assert led > 100


def test_no_two_festivals_of_a_settlement_share_a_theme_a_name_or_a_season_when_avoidable():
    by_key = {k.key: k for k in fest.FESTIVALS}
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        themes = [by_key[f.key].theme for f in s.festivals]
        assert len(set(themes)) == len(themes)
        assert len({f.name.en for f in s.festivals}) == len(s.festivals)
        assert len({f.name.es for f in s.festivals}) == len(s.festivals)
        assert len({c.key for c in s.customs}) == len(s.customs)
        order = [fest.SEASONS.index(f.season) for f in s.festivals]
        assert order == sorted(order)


def test_a_festival_never_repeats_a_leader_when_another_could_lead():
    repeats = 0
    total = 0
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        leaders = [f.leader_id for f in s.festivals if f.leader_id]
        total += len(leaders)
        repeats += len(leaders) - len(set(leaders))
    assert repeats * 10 < total


# -- the text ------------------------------------------------------------------------------------


def test_no_text_keeps_a_mark_or_a_slot_and_nothing_repeats_inside_a_settlement():
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        for language in (EN, ES):
            texts = []
            for f in s.festivals:
                assert fest.festival_paragraph(s, f, 0, language, secret=True)
                for part in (f.name, f.text, f.hook, f.leader):
                    assert not LEFT_OVER.search(part.get(language)), (stype, seed, f.key)
                texts.append(f.text.get(language))
                lead = fest._leader_sentence(s, f, 0, language)
                assert not LEFT_OVER.search(lead)
            for c in s.customs:
                assert not LEFT_OVER.search(c.text.get(language))
                texts.append(c.text.get(language))
            assert len(set(texts)) == len(texts)
            full = fest.festivals_section(s, language)
            assert not LEFT_OVER.search(full) and "  " not in full
            for line in full.splitlines():
                assert line == line.strip()


def test_the_english_never_conjugates_with_the_name_of_a_faction():
    verbs = {"is", "are", "has", "have", "takes", "take", "runs", "run", "opens", "open", "sets"}
    checked = 0
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        for i, f in enumerate(s.festivals):
            sentence = fest._leader_sentence(s, f, i, EN)
            if f.leader_kind == "faction":
                checked += 1
                after = sentence.split(f.leader.en, 1)[1].split()
                assert not after or after[0].strip(".,") not in verbs, sentence
    assert checked > 20


@pytest.mark.parametrize("grammar_key", list(FACTION_NAMES))
def test_every_spanish_leader_and_custom_agrees_with_every_gender_and_number(grammar_key):
    name = FACTION_NAMES[grammar_key]
    assert grammar(name) == grammar_key
    plural = grammar_key.endswith("p")
    for festival_name in (
        "El Día de los Faroles",
        "La Noche de los Faroles",
        "Los Fuegos de Otoño",
        "Las Brasas del Solsticio",
    ):
        for _en, es in fest.LEAD_FACTION:
            marked = agreed(
                es.replace("<fac_de>", with_article_es("de", name)).replace("<fac>", name),
                {"f": grammar(name), "n": grammar(festival_name)},
            )
            assert not LEFT_OVER.search(marked), es
            forms = re.findall(r"<f:([^<>]*)>", es)
            for group in forms:
                options = group.split("|")
                expected = options[1] if plural else options[0]
                if len(options) == 4:
                    expected = options[("ms", "fs", "mp", "fp").index(grammar_key)]
                assert expected in marked, (es, marked)
    for kind in fest.CUSTOMS:
        if "<f:" in kind.text[1]:
            marked = agreed(kind.text[1], {"f": grammar(name)})
            assert not LEFT_OVER.search(marked.replace("<fac>", "").replace("<town>", ""))


def test_a_renamed_faction_changes_the_verbs_of_the_leader_sentence():
    seen = Counter()
    for stype, seed in SWEEP:
        base = generate(stype, seed)
        for i, f in enumerate(base.festivals):
            if f.leader_kind != "faction":
                continue
            for grammar_key, name in FACTION_NAMES.items():
                s = fresh(stype, seed)
                faction = next(x for x in s.society.factions if x.id == f.leader_id)
                faction.name = LocalizedText(faction.name.en, name)
                s.festivals[i].leader = LocalizedText(faction.name.en, name)
                sentence = fest._leader_sentence(s, s.festivals[i], i, ES)
                bare = (
                    name.split(" ", 1)[1] if name.split()[0] in ("El", "La", "Las", "Los") else name
                )
                assert bare in sentence and not LEFT_OVER.search(sentence)
                seen[grammar_key] += 1
                if grammar_key.endswith("p"):
                    assert not re.search(r"\b(?:manda|abre|fija|se encarga|está)\b", sentence)
                else:
                    assert not re.search(r"\b(?:mandan|abren|fijan|se encargan|están)\b", sentence)
        if sum(seen.values()) > 40:
            break
    assert set(seen) == set(FACTION_NAMES)


def test_the_world_deity_is_the_patron_of_a_holy_festival():
    from test_world import _cases

    from fantasy_lore.city_profile import parse_city_profile

    profile = parse_city_profile(_cases()["map_and_world"])
    s = SYSTEM.generate_settlement(T.CITY, seed=9, profile=profile)
    env = fest.environment(s)
    assert env.deity == s.world.religion.deity
    holy = next(k for k in fest.FESTIVALS if k.holy and "<patron" in k.name[0] + k.name[1])
    slots = fest.slots_for(s, env, holy, EN)
    assert slots["patron"] == env.deity and slots["patron_de"] == f"de {env.deity}"
    assert fest.slots_for(s, env, holy, ES)["patron"] == env.deity
    plain = next(k for k in fest.FESTIVALS if not k.holy and "<patron" in k.name[0])
    assert fest.slots_for(s, env, plain, EN)["patron"] != env.deity


def test_a_climate_comes_from_the_biome_of_the_world():
    from test_world import _cases

    from fantasy_lore.city_profile import parse_city_profile

    data = _cases()["map_and_world"]
    for biome, tag in (("Hot desert", "desert"), ("Tundra", "cold"), ("Wetland", "swamp")):
        changed = copy.deepcopy(data)
        changed["world"]["biome"] = biome
        s = SYSTEM.generate_settlement(T.VILLAGE, seed=3, profile=parse_city_profile(changed))
        assert tag in fest.environment(s).tags


# -- the secrets ---------------------------------------------------------------------------------


def secret_cases():
    found = []
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        if any(f.hook_secret for f in s.festivals):
            found.append((stype, seed))
    return found


def test_a_hook_that_reveals_a_secret_is_only_for_the_game_master():
    cases = secret_cases()
    assert len(cases) > 50
    for stype, seed in cases[:40]:
        s = generate(stype, seed)
        secret = [f for f in s.festivals if f.hook_secret]
        public = [f for f in s.festivals if f.hook and not f.hook_secret]
        for language in (EN, ES):
            for players in (False, True):
                lore = lore_text(s, language, players=players)
                full = settlement_full(s, language, players=players)
                for f in secret:
                    hidden = f.hook.get(language)
                    assert (hidden in lore) is (not players)
                    assert (hidden in full) is (not players)
                    heading = fest.HOOKS_HEADING[language]
                    assert (heading in lore) is (not players)
                for f in public:
                    assert f.hook.get(language) in lore and f.hook.get(language) in full
            # the festival itself is public: its name and what happens are in the players' copy
            players_lore = lore_text(s, language, players=True)
            for f in s.festivals:
                assert f.name.get(language) in players_lore and f.text.get(language) in players_lore
        data = settlement_to_dict(s, players=True)
        hidden_json = json.dumps(data, ensure_ascii=False)
        for f in secret:
            assert f.hook.en not in hidden_json and f.hook.es not in hidden_json
        for entry in data["festivals"]:
            assert ("hook" in entry) == ("hook_secret" in entry)
            if "hook" in entry:
                assert entry["hook_secret"] is False
        gm = json.dumps(settlement_to_dict(s), ensure_ascii=False)
        for f in secret:
            assert f.hook.en in gm


def test_the_players_copy_of_every_format_hides_the_secret_hooks():
    cases = secret_cases()
    for stype, seed in cases[:6]:
        s = generate(stype, seed)
        secret = [f.hook.get(EN) for f in s.festivals if f.hook_secret]
        secret_es = [f.hook.get(ES) for f in s.festivals if f.hook_secret]
        for players in (False, True):
            outputs = {
                "markdown": settlement_markdown(s, [EN, ES], players=players),
                "html": settlements_html([s], [EN, ES], players=players),
                "obsidian": "\n".join(settlement_tree(s, "obsidian", players=players).values()),
                "foundry": "\n".join(settlement_tree(s, "foundry", players=players).values()),
            }
            for fmt, text in outputs.items():
                for hook in (*secret, *secret_es):
                    shown = hook.replace("'", "&#x27;") in text or hook in text
                    assert shown is (not players), (fmt, players, hook)


def test_a_festival_without_a_hook_has_no_hook_in_the_json():
    seen = {"hook": 0, "none": 0}
    for stype, seed in SWEEP[:200]:
        s = generate(stype, seed)
        for entry, f in zip(settlement_to_dict(s)["festivals"], s.festivals, strict=True):
            if f.hook:
                seen["hook"] += 1
                assert entry["hook"]["en"].startswith("This year ")
                assert entry["hook"]["es"].startswith("Este año ")
                assert isinstance(entry["hook_secret"], bool)
            else:
                seen["none"] += 1
                assert "hook" not in entry and "hook_secret" not in entry
            if not f.leader_kind:
                assert "leader" not in entry and "leader_id" not in entry
            assert set(entry["name"]) == {"en", "es"} and entry["season"] in fest.SEASONS
    assert seen["hook"] and seen["none"]


# -- nothing else moves --------------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
@pytest.mark.parametrize("profile", [None, "underhill", "moonlight"])
def test_a_version_18_settlement_is_the_version_17_one_plus_the_new_section(stype, profile):
    if profile and stype in (T.TRADING_POST, T.FORTIFICATION):
        pytest.skip("a map is for the types that have districts")
    loaded = profile_of(profile) if profile else None
    for seed in (1, 2, 3, 40, 500):
        old = SYSTEM.generate_settlement(stype, seed=seed, profile=loaded, content=17)
        new = SYSTEM.generate_settlement(stype, seed=seed, profile=loaded, content=18)
        before, after = dataclasses.asdict(old), dataclasses.asdict(new)
        for key in ("content", "lore", "festivals", "customs"):
            before.pop(key), after.pop(key)
        assert before == after, (stype, seed)
        for language in (EN, ES):
            old_lore, new_lore = old.lore.get(language), new.lore.get(language)
            section = fest.festivals_section(new, language)
            assert section and section in new_lore
            assert new_lore.replace(f"\n\n{section}", "").replace(f"{section}\n\n", "") == old_lore


def test_the_same_seed_gives_the_same_festivals_and_the_stream_is_its_own():
    a = SYSTEM.generate_settlement(T.CITY, seed=77)
    b = SYSTEM.generate_settlement(T.CITY, seed=77)
    assert a.festivals == b.festivals and a.customs == b.customs
    other = SYSTEM.generate_settlement(T.CITY, seed=78)
    assert other.festivals != a.festivals
    # nothing that the other streams drew depends on the festivals: the census and the coherence
    # rules change neither the people nor the places, whatever the festivals are
    plain = SYSTEM.generate_settlement(T.VILLAGE, seed=5, census=True)
    again = SYSTEM.generate_settlement(T.VILLAGE, seed=5, census=True, content=17)
    assert plain.society.people == again.society.people
    assert plain.notable_places == again.notable_places and plain.hooks == again.hooks


def test_the_text_of_a_settlement_made_with_the_census_has_the_section_before_it():
    s = SYSTEM.generate_settlement(T.VILLAGE, seed=5, census=True)
    for language in (EN, ES):
        lore = s.lore.get(language)
        assert lore.index(fest.HEADING[language]) < lore.index(
            "CENSUS" if language is EN else "CENSO"
        )


# -- the layout of the report and of the JSON ----------------------------------------------------


def test_the_report_has_a_section_of_lists():
    s = generate(T.CAPITAL, 3)
    for language in (EN, ES):
        report = settlement_report(s, language)
        (section,) = [x for x in report.sections if x.title == fest.HEADING[language]]
        festivals, customs = section.blocks
        assert len(festivals.items) == len(s.festivals) and len(customs.items) == len(s.customs)
        assert festivals.label == fest.FESTIVALS_LABEL[language]
        assert customs.label == fest.CUSTOMS_LABEL[language]
        for item, f in zip(festivals.items, s.festivals, strict=True):
            assert item.text == f"{f.name.get(language)} ({fest.SEASON_NAME[language][f.season]})"
            assert item.details[0] == f.text.get(language)


def test_the_json_festival_is_a_small_object():
    s = generate(T.CAPITAL, 3)
    data = settlement_to_dict(s)
    keys = list(data)
    assert keys.index("festivals") < keys.index("customs") < keys.index("details")
    entry = data["festivals"][0]
    assert {"key", "name", "season", "text"} <= set(entry)
    assert set(data["customs"][0]) == {"key", "text"}
    json.dumps(data, ensure_ascii=False)


# -- goldens -------------------------------------------------------------------------------------

# A village, a city and a fort with their own festivals and customs (see the report of the version)
CASES_18 = [
    ("village", T.VILLAGE, 18007, None),
    ("city_underhill", T.CITY, 18003, "underhill"),
    ("fortification", T.FORTIFICATION, 18011, None),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("name", "stype", "seed", "profile"), CASES_18)
def test_content_eighteen_festival_goldens(name, stype, seed, profile, language):
    loaded = profile_of(profile) if profile else None
    settlement = SYSTEM.generate_settlement(stype, seed=seed, profile=loaded, content=18)
    assert settlement.content == 18
    suffix = "" if language is Language.EN else ".es"
    check_golden(GOLDEN_DIR / f"{name}{suffix}.txt", settlement_full(settlement, language))


# -- every kind renders -------------------------------------------------------------------------


def _environment_for(kind) -> fest.Environment:
    """An environment that fits ``kind``: the first token of each group is true."""
    from fantasy_lore.models import Faction, NotablePlace, Person
    from fantasy_lore.places import ENTRIES

    tags: set[str] = set()
    factions: dict = {}
    people: dict = {}
    places: dict = {}
    deity = None
    for group in kind.need:
        token = next(t for t in group if t not in kind.avoid)
        if token.startswith("fac:"):
            faction = Faction(
                id=f"f-{token[4:]}",
                kind=token[4:],
                name=LocalizedText("The Test Hounds", "Los Perros de Prueba"),
                leader="p",
                influence=3,
            )
            factions[token[4:]] = [faction]
        elif token.startswith("role:"):
            person = Person(
                id=f"p-{token[5:]}", name="Test Person", gender="f", age=40, family="x",
                profession=LocalizedText("a tester", "una probadora"), role=token[5:],
                trait=LocalizedText(), motivation=LocalizedText(), secret=LocalizedText(),
            )  # fmt: skip
            people[token[5:]] = [person]
        elif token.startswith("place:"):
            family = token[6:]
            place_kind = next(k for k, v in ENTRIES.items() if v[0] == family)
            places[family] = [
                NotablePlace(
                    kind=place_kind,
                    group="shop",
                    name=LocalizedText("The Test Place", "El Lugar de Prueba"),
                    trait=LocalizedText(),
                    story=LocalizedText(),
                )
            ]
        elif token == "deity":
            deity = "Kalmin, the Test Deity"
        else:
            tags.add(token)
    return fest.Environment(frozenset(tags), factions, people, places, deity)


@pytest.mark.parametrize("name", FACTION_NAMES.values())
def test_every_kind_renders_for_an_environment_that_fits_it_without_marks(name):
    s = generate(T.CITY, 3)
    for kind in fest.FESTIVALS:
        env = _environment_for(kind)
        for faction_list in env.factions.values():
            faction_list[0].name = LocalizedText("The Test Hounds", name)
        assert fest.fits(kind.need, kind.avoid, env), kind.key
        f = fest._festival(s, env, kind, kind.seasons[0], True, set(), "k")
        for part in (f.name, f.text, f.hook):
            for language in (EN, ES):
                assert part.get(language) and not LEFT_OVER.search(part.get(language)), kind.key
        assert f.hook_secret == kind.hook_secret
        assert f.name.es.split()[0] in ("El", "La", "Los", "Las"), kind.key
        if kind.lead and f.leader_kind:
            assert f.leader.en and f.leader.es
    for kind_c in fest.CUSTOMS:
        env = _environment_for(kind_c)
        for faction_list in env.factions.values():
            faction_list[0].name = LocalizedText("The Test Hounds", name)
        assert fest.fits(kind_c.need, kind_c.avoid, env), kind_c.key
        custom = fest._custom(s, env, kind_c, "k")
        for language in (EN, ES):
            text = custom.text.get(language)
            assert text and not LEFT_OVER.search(text) and text[0].isupper(), kind_c.key


@pytest.mark.parametrize(
    ("name", "of", "to"),
    [
        ("El Tintero Verde", "del Tintero Verde", "al Tintero Verde"),
        (
            "Las Máscaras y los Cascabeles",
            "de las Máscaras y los Cascabeles",
            "a las Máscaras y los Cascabeles",
        ),
        (
            "Los Mayordomos Compasivos",
            "de los Mayordomos Compasivos",
            "a los Mayordomos Compasivos",
        ),
        (
            "La Cofradía del Buen Peso",
            "de la Cofradía del Buen Peso",
            "a la Cofradía del Buen Peso",
        ),
        ("Doble o Nada", "de Doble o Nada", "a Doble o Nada"),
    ],
)
def test_a_faction_named_with_an_article_contracts_after_de_and_a(name, of, to):
    assert with_article_es("de", name) == of
    assert with_article_es("a", name) == to


@pytest.mark.parametrize(
    "name", ["El Tintero Verde", "Las Máscaras", "Los Mayordomos", "La Cofradía"]
)
def test_no_spanish_text_puts_the_article_of_a_faction_after_de_or_a(name):
    s = generate(T.CITY, 3)
    article = re.compile(r"\b(?:de|a) (?:El|La|Las|Los) ")
    contracted = {
        "El Tintero Verde": ("del Tintero", "al Tintero"),
        "Las Máscaras": ("de las Máscaras", "a las Máscaras"),
    }
    seen = set()
    for kinds, make in (
        (
            fest.FESTIVALS,
            lambda kind, env: fest._festival(s, env, kind, kind.seasons[0], True, set(), "k"),
        ),
        (fest.CUSTOMS, lambda kind, env: fest._custom(s, env, kind, "k")),
    ):
        for kind in kinds:
            env = _environment_for(kind)
            for faction_list in env.factions.values():
                faction_list[0].name = LocalizedText("The Test Hounds", name)
            for place_list in env.places.values():  # the places have their own slots
                place_list[0].name = LocalizedText("Test Place", "Lugar de Prueba")
            item = make(kind, env)
            texts = (
                [item.text.es, item.leader.es]
                if hasattr(item, "leader") and item.leader
                else [item.text.es]
            )
            if getattr(item, "hook", None):
                texts.append(item.hook.es)
            for text in texts:
                assert not article.search(text), (kind.key, text)
                seen.update(w for w in contracted.get(name, ()) if w in text)
    if name in contracted:
        assert seen, name
