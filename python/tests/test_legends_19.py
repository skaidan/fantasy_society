"""Content version 19: local legends.

From version 19 every notable place of a settlement has a legend (what happened, what people say
now and, for the game master, what is really so), built from six independent pieces. The pieces are
in ``legend_pieces_*``, the choice in ``legends`` and ``legend_space``; the design and the guarantee
of low repetition are in ``docs/LOCAL_LEGENDS.md``. Versions 1 to 18 give exactly what they gave: no
key in the JSON, no section in the text.
"""

import dataclasses
import json
import math
import random
import re
import zlib
from collections import Counter
from pathlib import Path

import pytest
from support import SYSTEM, check_golden, fresh, generate, profile_of

from fantasy_lore import SettlementType, content
from fantasy_lore import legend_space as space
from fantasy_lore import legends as lg
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.content_labels import LABELS
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.export_foundry import foundry_files
from fantasy_lore.export_obsidian import obsidian_files
from fantasy_lore.faction_goals import ALL_KINDS
from fantasy_lore.festivals import BIOME_TAGS, LOCATION_TAGS, TYPE_TAGS
from fantasy_lore.formatting import settlement_full, settlement_report
from fantasy_lore.hooks import lore_text
from fantasy_lore.i18n import Language, LocalizedText
from fantasy_lore.models import Faction
from fantasy_lore.places import ENTRIES, family_of
from fantasy_lore.world_run import Entry, Legends, burg_settlement, load_entries
from fantasy_lore.world_run import generate as generate_burg
from fantasy_lore.world_ties import make_plan, make_town

T = SettlementType
EN, ES = Language.EN, Language.ES
WORLD = Path(__file__).parent / "data" / "world"
GOLDEN_DIR = Path(__file__).parent / "snapshots" / "content19"
SWEEP = [(t, seed) for t in SettlementType for seed in range(1, 41)]
LEFT_OVER = re.compile(r"<[a-z_+=0-9]*:|<[a-z_0-9]+>|[{}]")
FACTION_NAMES = {
    "ms": ("The Grey Book", "El Libro Gris"),
    "fs": ("The Red Door", "La Puerta Roja"),
    "mp": ("The Muffled Helmets", "Los Cascos Amortiguados"),
    "fp": ("The Free Lances", "Las Lanzas Libres"),
}
WANDER_CAP = 0.03


def legend_text(legend, language: Language) -> str:
    return " ".join(
        part.get(language) for part in (legend.text, legend.saying, legend.truth) if part
    )


# -- the catalogue -------------------------------------------------------------------------------


def test_the_version_is_at_least_nineteen_and_has_a_label():
    assert content.CONTENT_VERSION >= 19
    assert LABELS[19] == ("local legends", "leyendas locales")


def test_the_tables_hold_the_full_volume_of_the_design_and_all_are_added_in_version_19():
    for pool, least in zip(lg.POOLS, lg.TARGETS, strict=True):
        assert len(pool) >= least
        assert all(content.since(piece) == 19 for piece in pool)
    assert lg.sizes(19) == tuple(len(pool) for pool in lg.POOLS)
    assert lg.sizes(18) == (0, 0, 0, 0, 0, 0)


def test_the_number_of_combinations_is_computed_from_the_tables():
    sizes = [len(pool) for pool in lg.POOLS]
    assert lg.combinations(19) == math.prod(sizes)
    assert lg.combinations(19) >= math.prod(lg.TARGETS) >= 2_700_000_000
    print(f"pieces {sizes}: {lg.combinations(19):,} skeletons")


def test_the_full_volume_of_the_design_is_2_7_billion_skeletons():
    assert lg.TARGETS == (50, 30, 60, 30, 40, 25)
    assert math.prod(lg.TARGETS) == 2_700_000_000


def test_the_keys_are_unique_in_their_table():
    for pool in lg.POOLS:
        keys = [piece.key for piece in pool]
        assert len(set(keys)) == len(keys)


def test_each_table_is_big_enough_for_a_lane():
    # the lanes of the space: each slot needs many skeletons to choose from
    assert lg.combinations(19) // space.LANES >= 2000


SLOT_NAMES = {
    "town", "place", "person", "person2", "ruler", "deity", "fac", "hid", "who", "who_gm",
}  # fmt: skip
NEEDED = {"fac": "pubfac", "hid": "hidfac", "deity": "deity", "ruler": "role:ruler"}
SPANISH_ONLY = re.compile(r"_(?:de|a|en)$")
MARK = re.compile(r"<([a-z_]+):([^<>]*)>")


def _slots(text: str) -> set[str]:
    return {re.sub(r"_(?:de|a|en|l)$", "", s) for s in re.findall(r"<([a-z_0-9]+)>", text)}


def _pieces():
    return [(piece, pool_i) for pool_i, pool in enumerate(lg.POOLS) for piece in pool]


@pytest.mark.parametrize(
    "piece", [p for p, _ in _pieces()], ids=[f"{lg.TABLES[i]}-{p.key}" for p, i in _pieces()]
)
def test_each_piece_reads_well_in_both_languages(piece):
    en, es = piece.text
    assert en != es or "<" in en  # a name alone is the same in both
    assert len(en) > 6 and len(es) > 6
    texts = [en, es] + ([piece.gm[0], piece.gm[1]] if piece.gm else [])
    for text in texts:
        assert "  " not in text and text == text.strip() and "##" not in text
    # the same names in both languages, the Spanish forms of a name aside
    assert _slots(en) == _slots(es), piece.key
    assert _slots(en) <= SLOT_NAMES, piece.key
    assert not [s for s in re.findall(r"<([a-z_0-9]+)>", en) if SPANISH_ONLY.search(s)], piece.key
    assert not MARK.search(en), "the English texts need no agreement marks"
    if piece not in lg.TRUTHS:  # the players' JSON must hold no word "truth" at all
        assert "truth" not in en.lower(), piece.key
    for slot, forms in MARK.findall(es):
        assert slot in ("w", "g", "p", "f", "h"), piece.key
        assert len(forms.split("|")) in (2, 4), piece.key
    # a name that may be missing is only used by a piece that needs it
    for slot in _slots(en) & set(NEEDED):
        assert (NEEDED[slot],) in piece.need, (piece.key, slot)
    assert not re.search(r"\bde (?:El|La|Los|Las) |\ba (?:El|La|Los|Las) ", es), piece.key
    assert not re.search(r"<(?:who|fac|fac_l|hid_l)>\s+(?:is|are|was|were|has|have)\b", en)


def test_an_actor_is_told_by_a_grammar_and_a_hidden_one_has_its_real_name():
    for actor in lg.ACTORS:
        assert actor.grammar in ("ms", "fs", "mp", "fp", "fac", "hid")
        if actor.gm is not None:
            assert "hid" in actor.gm[0] and "hid" in actor.gm[1]
    assert {a.key for a in lg.ACTORS if a.gm} == {"hidden_faction"}


def test_every_piece_can_be_chosen_by_some_place():
    """A place exists that every piece fits: the first token of each group is true."""
    for piece, table in _pieces():
        tokens = {next(iter(group)) for group in piece.need}
        tokens |= {t for t in tokens if t.startswith("fac:")}
        assert lg.fits(piece, frozenset(tokens)), (lg.TABLES[table], piece.key)


# -- every place, every settlement, every land has enough to choose from -----------------------

# The groups a family of places can come from (the lists of the settlement it is picked from)
GROUPS_OF = {
    "mage": ("shop", "service"), "smith": ("shop", "service"), "craft": ("shop",),
    "food": ("shop", "service"), "bank": ("shop", "service"), "healer": ("shop", "service"),
    "library": ("shop",), "scribe": ("shop",), "tavern": ("shop",), "travel": ("service",),
    "inn": ("service",), "guards": ("service",), "intrigue": ("service",),
    "stores": ("service",), "stables": ("service",), "shrine": ("worship",),
    "temple": ("worship",), "grove": ("worship",),
}  # fmt: skip
# The floor: a place of any kind, in any settlement, on any land, fits at least 0.15 % of the
# skeletons (about 5 million). The lane of a slot holds about 3,200 of them, so it holds five
# that fit on average, and the lane that holds none (below 1 in 100) falls back to the best one.
FLOOR = 0.0015
SAMPLE = 3000


def _share(tokens: frozenset[str], seed: int) -> float:
    """The share of the skeletons whose six pieces fit ``tokens`` (a sample of ``SAMPLE``)."""
    rng = random.Random(seed)
    pools = lg.pools(19)
    fit = 0
    for _ in range(SAMPLE):
        chosen = [pool[rng.randrange(len(pool))] for pool in pools]
        fit += lg.violations(chosen, tokens) == 0
    return fit / SAMPLE


def test_every_kind_of_place_belongs_to_a_family_with_a_group():
    assert {family_of(kind) for kind in ENTRIES} == set(GROUPS_OF)


@pytest.mark.parametrize("stype", list(T))
def test_every_kind_of_place_has_enough_skeletons_in_every_type_of_settlement(stype):
    """The poorest place there is: only the type of settlement is known (no land, no faction)."""
    kinds = [(stype.value, set(TYPE_TAGS[stype]))]
    if stype is T.VILLAGE:
        kinds.append(("hamlet", set(TYPE_TAGS[stype]) | {"hamlet"}))
    worst = 1.0
    for name, tags in kinds:
        for family, groups in GROUPS_OF.items():
            for group in groups:
                tokens = frozenset(tags | {f"place:{family}", f"group:{group}"})
                share = _share(tokens, zlib.crc32(f"{name}/{family}/{group}".encode()))
                assert share >= FLOOR, (name, family, group, share)
                worst = min(worst, share)
    print(f"{stype.value}: the poorest place fits {worst:.3%} of {lg.combinations(19):,}")


@pytest.mark.parametrize(
    "land", [("loc", k) for k in LOCATION_TAGS] + [("biome", k) for k in BIOME_TAGS]
)
def test_every_land_has_enough_skeletons_for_every_type_of_settlement(land):
    kind, name = land
    tags = set(LOCATION_TAGS[name] if kind == "loc" else BIOME_TAGS[name])
    if tags & {"cold", "tundra", "mountain"}:
        tags.add("snow")
    for stype in (T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION):
        for family, group in (("tavern", "shop"), ("grove", "worship"), ("smith", "service")):
            tokens = frozenset(tags | set(TYPE_TAGS[stype]) | {f"place:{family}", f"group:{group}"})
            assert _share(tokens, len(name) + len(family)) >= FLOOR, (name, stype, family)


@pytest.mark.parametrize(
    "faith", [{"deity", "worship"}, {"grove", "worship"}, {"theocracy", "faith", "worship"}, set()]
)
def test_every_setting_of_faith_and_government_has_enough_skeletons(faith):
    for government in ("monarchy", "republic", "council", "theocracy"):
        tags = set(TYPE_TAGS[T.CITY]) | faith | {government}
        for family, group in (("temple", "worship"), ("tavern", "shop"), ("bank", "shop")):
            tokens = frozenset(tags | {f"place:{family}", f"group:{group}"})
            assert _share(tokens, len(government)) >= FLOOR, (faith, government, family)


def test_every_kind_of_faction_can_be_told_in_a_legend():
    """The names of a public and a hidden faction fit every kind: a kind shows no loose mark."""
    s = generate(T.CITY, 3)
    base = lg.base_of(s)
    for kind in ALL_KINDS:
        rich = lg.Base(
            base.tokens | {"pubfac", "hidfac", f"fac:{kind}", f"hid:{kind}"},
            base.env,
            (_faction(kind, "ms", True),),
            (_faction(kind, "fp", False),),
        )
        tokens = lg.place_tokens(rich, s.notable_places[0])
        assert _share(tokens, len(kind)) >= FLOOR, kind


# -- the space and its bijection -----------------------------------------------------------------


@pytest.mark.parametrize("size", [2, 3, 17, 1000, 4096, 5003])
def test_a_permutation_is_a_bijection_whatever_the_key(size):
    for key in (0, 1, 2**40 + 7):
        image = [space.Permutation(size, key)(n) for n in range(size)]
        assert sorted(image) == list(range(size))


def test_a_key_gives_another_bijection():
    a, b = space.Permutation(5003, 1), space.Permutation(5003, 2)
    assert [a(n) for n in range(50)] != [b(n) for n in range(50)]


def test_a_number_outside_the_space_is_an_error():
    with pytest.raises(ValueError, match="not in the space"):
        space.Permutation(10, 1)(10)


def test_encode_and_decode_are_inverse_and_the_last_table_varies_fastest():
    shape = (3, 4, 5)
    assert [space.decode(n, shape) for n in range(3)] == [(0, 0, 0), (0, 0, 1), (0, 0, 2)]
    assert all(space.encode(space.decode(n, shape), shape) == n for n in range(60))


def test_the_lanes_of_different_slots_never_meet():
    shape = lg.sizes(19)
    seen: dict[tuple[int, ...], tuple[int, int]] = {}
    for slot in list(range(40)) + [space.LANES - 1]:
        for step in range(space.lane_size(slot, space.total(shape)))[:200]:
            skeleton = space.in_lane(slot, step, shape, 12345)
            assert skeleton not in seen, (slot, step, seen[skeleton])
            seen[skeleton] = (slot, step)


def test_the_lanes_hold_burg_ids_up_to_100000_without_sharing_a_slot():
    assert space.LANES >= 100_000 * lg.PLACE_SLOTS + lg.PLACE_SLOTS
    seen = set()
    for burg in range(1, 100_001):
        for index in range(lg.PLACE_SLOTS):
            slot = (burg * lg.PLACE_SLOTS + index) % space.LANES
            assert slot not in seen
            seen.add(slot)


def test_the_lane_of_the_last_slot_is_long_enough_to_find_a_skeleton_that_fits():
    shape = lg.sizes(19)
    assert space.lane_size(space.LANES - 1, space.total(shape)) >= 2000
    assert space.lane_size(0, space.total(shape)) >= 2000


# -- a settlement ----------------------------------------------------------------------------


@pytest.mark.parametrize("version", [1, 5, 18])
@pytest.mark.parametrize("stype", list(T))
def test_no_version_before_19_has_legends(version, stype):
    s = SYSTEM.generate_settlement(stype, seed=11, content=version)
    assert s.legends == []
    assert "legends" not in settlement_to_dict(s)
    for language in (EN, ES):
        text = settlement_full(s, language)
        assert lg.HEADING[language] not in text
        assert lg.TRUTH_HEADING[language] not in text


@pytest.mark.parametrize("stype", list(T))
def test_a_version_19_settlement_is_the_version_18_one_plus_the_legends(stype):
    old = settlement_to_dict(SYSTEM.generate_settlement(stype, seed=21, content=18))
    new = settlement_to_dict(SYSTEM.generate_settlement(stype, seed=21, content=19))
    assert new.pop("legends") and "legends" not in old
    assert new.pop("content") == 19 and old.pop("content") == 18
    assert new == old


@pytest.mark.parametrize(("stype", "seed"), SWEEP[::6])
def test_every_notable_place_has_a_legend_that_fits_it(stype, seed):
    s = generate(stype, seed)
    assert [x.place for x in s.legends] == list(range(len(s.notable_places)))
    base = lg.base_of(s)
    for legend in s.legends:
        tokens = lg.place_tokens(base, s.notable_places[legend.place])
        chosen = lg.skeleton_pieces(legend.skeleton, s.content)
        assert lg.violations(chosen, tokens) == 0, (legend.skeleton, legend.place)
        for language in (EN, ES):
            for part in (legend.text, legend.saying, legend.truth):
                text = part.get(language)
                assert text and not LEFT_OVER.search(text), text
                assert text[0].isupper() or text[0] in "«'¿¡", text
                assert not re.search(r"\bde (?:El|La|Los|Las) |\ba (?:El|La|Los|Las) ", text)
                assert "  " not in text


def test_the_legends_of_a_settlement_never_share_a_skeleton_and_seldom_a_piece():
    skeletons: Counter = Counter()
    pieces: Counter = Counter()
    legends = 0
    for stype, seed in SWEEP:
        s = generate(stype, seed)
        mine = [tuple(x.skeleton) for x in s.legends]
        assert mine, (stype, seed)  # the 3 % cap counts on a legend in every burg
        assert len(set(mine)) == len(mine), (stype, seed)
        skeletons.update(mine)
        for i in range(6):
            pieces.update((stype, seed, i, x.skeleton[i]) for x in s.legends)
        legends += len(mine)
    # a piece used twice in one settlement is rare (it counts as a piece that does not fit)
    repeated = sum(1 for n in pieces.values() if n > 1)
    assert repeated <= 0.02 * legends, (repeated, legends)
    assert max(skeletons.values()) == 1


def test_the_same_seed_gives_the_same_legends_and_another_seed_other_ones():
    a = SYSTEM.generate_settlement(T.CITY, seed=4)
    b = SYSTEM.generate_settlement(T.CITY, seed=4)
    c = SYSTEM.generate_settlement(T.CITY, seed=5)
    assert a.legends == b.legends
    assert [x.skeleton for x in a.legends] != [x.skeleton for x in c.legends]


def test_a_settlement_standing_alone_never_has_a_wandering_legend():
    for stype, seed in SWEEP:
        assert not any(x.also for x in generate(stype, seed).legends)


def test_the_legends_move_no_other_field_and_are_not_part_of_the_lore():
    s = generate(T.CITY, 3)
    plain = dataclasses.replace(s, legends=[])
    for field in dataclasses.fields(s):
        if field.name != "legends":
            assert getattr(plain, field.name) == getattr(s, field.name)
    for language in (EN, ES):
        assert s.legends[0].text.get(language) not in lore_text(s, language)


# -- the sections ----------------------------------------------------------------------------


def test_the_report_has_a_section_of_places_with_their_legend_and_no_truth():
    s = generate(T.CITY, 3)
    for language in (EN, ES):
        report = settlement_report(s, language)
        section = next(x for x in report.sections if x.title == lg.HEADING[language])
        items = section.blocks[0].items
        assert [i.text for i in items] == [p.name.get(language) for p in s.notable_places]
        for item, legend in zip(items, s.legends, strict=True):
            assert item.details[0] == lg.legend_story(legend, language)
            assert item.details[1] == f"{lg.SAYS[language]} {legend.saying.get(language)}"
        text = settlement_full(s, language)
        players = settlement_full(s, language, players=True)
        for legend in s.legends:
            assert legend.truth.get(language) in text
            assert legend.truth.get(language) not in players
            assert legend.text.get(language) in players
        assert lg.TRUTH_HEADING[language] in text
        assert lg.TRUTH_HEADING[language] not in players


def test_the_truths_are_in_the_master_part_of_the_lore():
    s = generate(T.CAPITAL, 3)
    for language in (EN, ES):
        assert lg.legends_master(s, language) in lore_text(s, language)
        assert lg.legends_master(s, language) not in lore_text(s, language, players=True)


def test_the_json_legend_is_a_small_object_and_the_players_copy_keeps_no_truth():
    s = generate(T.CAPITAL, 3)
    data = settlement_to_dict(s)
    keys = list(data)
    assert keys.index("customs") < keys.index("legends") < keys.index("details")
    entry = data["legends"][0]
    assert set(entry) == {"place", "skeleton", "text", "saying", "truth"}
    assert len(entry["skeleton"]) == 6 and set(entry["text"]) == {"en", "es"}
    json.dumps(data, ensure_ascii=False)
    players = settlement_to_dict(s, players=True)
    assert set(players["legends"][0]) == {"place", "text", "saying"}
    assert s.legends[0].truth.en not in json.dumps(players)


@pytest.mark.parametrize("language", [EN, ES])
def test_obsidian_and_foundry_tell_the_legend_in_the_place_note_and_the_truth_apart(language):
    s = generate(T.CITY, 3)
    legend = s.legends[0]
    files = obsidian_files(s, [language])
    joined = "\n".join(files.values())
    assert legend.text.get(language) in joined
    assert legend.truth.get(language) in joined
    players = "\n".join(obsidian_files(s, [language], players=True).values())
    assert legend.text.get(language) in players
    assert legend.truth.get(language) not in players
    docs = "\n".join(foundry_files(s, [language]).values())
    assert legend.text.get(language) in docs
    assert legend.truth.get(language) in docs
    open_docs = "\n".join(foundry_files(s, [language], players=True).values())
    assert legend.text.get(language) in open_docs
    assert legend.truth.get(language) not in open_docs


# -- every piece renders ---------------------------------------------------------------------


def _faction(kind: str, grammar_key: str, public: bool) -> Faction:
    en, es = FACTION_NAMES[grammar_key]
    return Faction(
        id=f"f-{kind}-{grammar_key}", kind=kind, name=LocalizedText(en, es), leader="p",
        influence=3, public=public,
    )  # fmt: skip


def _rich_base(s, grammar_key: str) -> lg.Base:
    """The base of a settlement with every token true and a public and a hidden faction."""
    base = lg.base_of(s)
    people = dict(base.env.people)
    people.setdefault("ruler", [next(p for p in s.society.people if p.age >= 18)])
    env = dataclasses.replace(base.env, deity="Kalmin", people=people)
    tokens = frozenset({"pubfac", "hidfac", "deity", "role:ruler"})
    return lg.Base(
        base.tokens | tokens,
        env,
        (_faction("guild", grammar_key, True),),
        (_faction("thieves", grammar_key, False),),
    )


NEUTRAL = ("founding", "stranger_cloak", "warm_stone", "shrugged_off", "hurry_past", "half_true")


def _render(s, base, table: int, piece, index: int = 0):
    chosen = [
        next(p for p in pool if p.key == k) for pool, k in zip(lg.POOLS, NEUTRAL, strict=True)
    ]
    chosen[table] = piece
    return lg.write_legend(s, base, index, chosen)


@pytest.mark.parametrize("grammar_key", FACTION_NAMES)
def test_every_piece_renders_in_every_grammar_without_marks_or_a_wrong_contraction(grammar_key):
    s = generate(T.CITY, 3)
    base = _rich_base(s, grammar_key)
    for table, pool in enumerate(lg.POOLS):
        for piece in pool:
            variants = [piece]
            if table == 1:  # an actor of every Spanish gender and number
                variants = [dataclasses.replace(piece, grammar=g) for g in ("ms", "fs", "mp", "fp")]
                if piece.grammar in ("fac", "hid"):
                    variants = [piece]
            for variant in variants:
                legend = _render(s, base, table, variant)
                for language in (EN, ES):
                    for part in (legend.text, legend.saying, legend.truth):
                        text = part.get(language)
                        assert not LEFT_OVER.search(text), (piece.key, text)
                        assert not re.search(
                            r"\bde (?:El|La|Los|Las) |\ba (?:El|La|Los|Las) ", text
                        )
                        assert "  " not in text and ".." not in text, (piece.key, text)


PLACE_GRAMMARS = {
    "ms": ("the Rusty Anvil", "El Yunque Oxidado"),
    "fs": ("the Raven Tavern", "La Taberna del Cuervo"),
    "mp": ("the Three Wells", "Los Tres Pozos"),
    "fp": ("the Four Lamps", "Las Cuatro Lámparas"),
}
SINGULAR_PLACE = r"(?:Yunque Oxidado|Taberna del Cuervo)"
PLURAL_PLACE = r"(?:Tres Pozos|Cuatro Lámparas)"
# a verb of the wrong number straight after the name of the place, and "abierto" of the wrong form
SUBJECT = r"(?:^|[.,:;] |\bque |\bdonde )(?:el|la|los|las) (?:\w+ )?"  # the place opens a clause
WRONG_NUMBER = re.compile(
    rf"{SUBJECT}{SINGULAR_PLACE},? (?:nunca |siempre |ya )?(?:están|han|son|eran|fueron|tienen|cuelgan|quedan|siguen)\b"
    rf"|{SUBJECT}{PLURAL_PLACE},? (?:nunca |siempre |ya )?(?:está|ha|es|era|fue|tiene|cuelga|queda|sigue)\b",
    re.IGNORECASE,
)
OPEN = {"ms": "abierto", "fs": "abierta", "mp": "abiertos", "fp": "abiertas"}


@pytest.mark.parametrize("grammar_key", PLACE_GRAMMARS)
def test_every_piece_agrees_with_a_masculine_feminine_or_plural_place(grammar_key):
    s = fresh(T.CITY, 3)
    en, es = PLACE_GRAMMARS[grammar_key]
    s.notable_places[0] = dataclasses.replace(s.notable_places[0], name=LocalizedText(en, es))
    base = _rich_base(s, "ms")
    for table, pool in enumerate(lg.POOLS):
        for piece in pool:
            legend = _render(s, base, table, piece)
            for part in (legend.text, legend.saying, legend.truth):
                text = part.es
                assert not WRONG_NUMBER.search(text), (piece.key, text)
                if "<p:abierto" in piece.text[1]:  # the adjective that follows the place
                    for form in set(OPEN.values()) - {OPEN[grammar_key]}:
                        assert not re.search(rf"\b{form}\b", text), (piece.key, text)
                assert not re.search(r"\bde (?:el|la|los|las) (?:El|La|Los|Las) ", text)
            if table == 4:  # after "Hoy se dice:" a saying does not say "se dice" again
                assert "se dice" not in legend.saying.es.lower(), piece.key


def test_the_hidden_faction_is_named_only_in_what_the_game_master_reads():
    s = generate(T.CITY, 3)
    base = _rich_base(s, "ms")
    hidden = next(a for a in lg.ACTORS if a.key == "hidden_faction")
    truth = next(x for x in lg.TRUTHS if x.key == "real_culprit")
    chosen = [lg.ORIGINS[0], hidden, lg.OBJECTS[0], lg.OUTCOMES[0], lg.SAYINGS[0], truth]
    legend = lg.write_legend(s, base, 0, chosen)
    for language in (EN, ES):
        name = FACTION_NAMES["ms"][0 if language is EN else 1]
        assert name.lower() not in legend.text.get(language).lower()
        assert name.lower() in legend.truth.get(language).lower()


def test_a_spanish_faction_with_an_article_contracts_in_a_legend():
    s = generate(T.CITY, 3)
    base = _rich_base(s, "ms")
    actor = next(a for a in lg.ACTORS if a.key == "public_faction")
    flood = next(o for o in lg.ORIGINS if o.key == "flood")
    legend = lg.write_legend(
        s, base, 0, [flood, actor, lg.OBJECTS[0], lg.OUTCOMES[0], lg.SAYINGS[0], lg.TRUTHS[0]]
    )
    assert "culpó al Libro Gris, a quien habían visto" in legend.text.es
    plural = _rich_base(s, "fp")
    legend = lg.write_legend(
        s, plural, 0, [flood, actor, lg.OBJECTS[0], lg.OUTCOMES[0], lg.SAYINGS[0], lg.TRUTHS[0]]
    )
    assert "culpó a las Lanzas Libres, a quienes habían visto" in legend.text.es


def test_the_spanish_verbs_follow_the_number_and_the_gender_of_the_actor():
    s = generate(T.CITY, 3)
    base = _rich_base(s, "ms")
    plague = next(o for o in lg.ORIGINS if o.key == "plague")
    cases = {"ms": "fue el único", "fs": "fue la única", "mp": "fueron los únicos",
             "fp": "fueron las únicas"}  # fmt: skip
    actor = next(a for a in lg.ACTORS if a.key == "stranger_cloak")
    for grammar_key, form in cases.items():
        variant = dataclasses.replace(actor, grammar=grammar_key)
        legend = lg.write_legend(
            s,
            base,
            0,
            [plague, variant, lg.OBJECTS[0], lg.OUTCOMES[0], lg.SAYINGS[0], lg.TRUTHS[0]],
        )
        assert form in legend.text.es


# -- low repetition --------------------------------------------------------------------------


def _skeletons(settlements) -> Counter:
    counts: Counter = Counter()
    for s in settlements:
        counts.update(tuple(x.skeleton) for x in s.legends)
    return counts


def test_the_fixture_world_has_no_two_legends_with_the_same_skeleton():
    entries, _ = load_entries(WORLD, lambda _line: None)
    settlements = [burg_settlement(entries, e.id)[0] for e in entries]
    counts = _skeletons(settlements)
    total = sum(counts.values())
    repeats = sum(n - 1 for n in counts.values() if n > 1)
    wandering = sum(1 for s in settlements for x in s.legends if x.also)
    assert total >= 20
    assert repeats == wandering <= WANDER_CAP * total


def _big_world(count: int):
    """A world of ``count`` burgs made from the profile of a fixture burg: ids, names and seeds are
    their own, every burg lists the ones around it, and the states have ten burgs each."""
    raw = json.loads((WORLD / "1-lal-raz.json").read_text(encoding="utf-8"))
    populations = [180, 420, 900, 2500, 6000, 14000, 30000]
    entries = []
    for i in range(1, count + 1):
        data = json.loads(json.dumps(raw))
        data["name"] = f"Burg {i}"
        data["seed"] = 9000 + i
        data["population"] = populations[i % len(populations)]
        world = data["world"]
        world["id"] = i
        world["state"] = {"name": f"State {i // 10}", "fullName": f"State {i // 10} Realm"}
        world["capitalOfState"] = False
        near = [j for j in (i - 1, i + 1, i - 2, i + 2, i + 7) if 1 <= j <= count and j != i]
        world["nearby"] = [{"id": j, "name": f"Burg {j}", "direction": "N"} for j in near]
        profile = parse_city_profile(data)
        entries.append(Entry(i, f"{i}-burg", Path(f"{i}-burg.json"), profile))
    return entries


def _run_big_world(entries):
    legends = Legends(entries)
    plan = make_plan([])
    towns, settlements = {}, {}
    for entry in entries:
        s = generate_burg(SYSTEM, entry, False, content.CONTENT_VERSION, legends.key)
        settlements[entry.id] = s
        towns[entry.id] = make_town(s, entry.id, plan)
    for entry in entries:
        legends.tell(settlements[entry.id], entry.id, towns)
    return legends, settlements


@pytest.fixture(scope="module")
def big_world():
    entries = _big_world(120)
    legends, settlements = _run_big_world(entries)
    return entries, legends, settlements


def test_in_a_big_world_only_the_wandering_legends_repeat_a_skeleton_and_at_most_3_percent(
    big_world,
):
    _, legends, settlements = big_world
    found = list(settlements.values())
    counts = _skeletons(found)
    total = sum(counts.values())
    wandering = [(s.name, x) for s in found for x in s.legends if x.also]
    repeats = sum(n - 1 for n in counts.values() if n > 1)
    print(f"{len(found)} burgs, {total} legends, {len(wandering)} wandering, {repeats} repeats")
    assert total >= 300
    assert len(legends.wanderers) <= int(120 * WANDER_CAP)
    assert repeats == len(wandering)
    assert 1 <= len(wandering) <= WANDER_CAP * total
    # a wandering legend names the burg it was heard in, which is a burg of the world
    names = {s.name for s in found}
    for _name, legend in wandering:
        assert legend.also in names


def test_a_wandering_legend_says_where_else_it_is_told_in_both_languages(big_world):
    _, _, settlements = big_world
    seen = 0
    for s in settlements.values():
        for legend in s.legends:
            if not legend.also:
                continue
            seen += 1
            assert lg.ALSO[EN].format(name=legend.also) in lg.legend_story(legend, EN)
            assert f"También la cuentan en {legend.also}." in lg.legend_story(legend, ES)
            section = lg.legends_report_section(s, ES)
            assert section is not None
            assert any(
                f"También la cuentan en {legend.also}." in i.details[0]
                for i in section.blocks[0].items
            )
            assert settlement_to_dict(s)["legends"][legend.place]["also"] == legend.also
    assert seen


def test_a_wandering_legend_is_the_same_story_in_a_burg_nearby_and_fits_its_place(big_world):
    entries, legends, settlements = big_world
    by_name = {s.name: s for s in settlements.values()}
    by_id = {e.id: e for e in entries}
    for burg, s in settlements.items():
        for legend in s.legends:
            if not legend.also:
                continue
            assert burg in legends.wanderers
            source = by_name[legend.also]
            source_id = next(i for i, x in settlements.items() if x is source)
            assert source_id in [n.id for n in by_id[burg].profile.world.nearby]
            assert any(x.skeleton == legend.skeleton for x in source.legends)
            tokens = lg.place_tokens(lg.base_of(s), s.notable_places[legend.place])
            assert lg.violations(lg.skeleton_pieces(legend.skeleton, s.content), tokens) == 0


def test_a_single_burg_page_tells_the_same_legends_as_the_whole_run(big_world):
    entries, legends, settlements = big_world
    chosen = sorted(legends.wanderers)[:2] + [1, 60, 120]
    for burg in chosen:
        alone, _ = burg_settlement(entries, burg)
        assert (
            settlement_to_dict(alone)["legends"] == settlement_to_dict(settlements[burg])["legends"]
        )


@pytest.mark.parametrize("count", [1, 2, 5, 33, 34, 100, 333, 1000])
def test_the_wanderers_are_at_most_3_percent_and_never_take_a_story_from_a_wanderer(count):
    entries = [
        lg.WanderEntry(i, f"s{i // 7}", tuple(j for j in (i - 1, i + 1, i + 2) if 1 <= j <= count))
        for i in range(1, count + 1)
    ]
    found = lg.wanderers("world:1:1", entries)
    assert len(found) <= int(count * WANDER_CAP)
    for burg, sources in found.items():
        assert burg not in sources and not set(sources) & set(found)
    assert found == lg.wanderers("world:1:1", list(reversed(entries)))
    if count < 34:
        assert found == {}


def test_a_world_of_few_burgs_has_no_wandering_legend_and_a_big_one_has_some():
    entries = [lg.WanderEntry(i, "s", (i % 500 + 1,)) for i in range(1, 501)]
    assert 1 <= len(lg.wanderers("world:1:7", entries)) <= 15


def test_the_wanderers_prefer_a_burg_of_their_own_state():
    entries = [
        lg.WanderEntry(1, "A", (2, 3)),
        lg.WanderEntry(2, "B", ()),
        lg.WanderEntry(3, "A", ()),
    ]
    entries += [lg.WanderEntry(i, "C", ()) for i in range(4, 140)]
    found = lg.wanderers("world:1:3", entries)
    for burg, sources in found.items():
        if burg == 1:
            assert sources == (3, 2)


def test_10000_settlements_standing_alone_never_repeat_a_skeleton_inside_one_and_almost_never_across():
    contexts = []
    for stype in T:
        for seed in range(1, 16):
            s = generate(stype, seed)
            base = lg.base_of(s)
            contexts.append([lg.place_tokens(base, p) for p in s.notable_places])
    counts: Counter = Counter()
    total = 0
    for seed in range(10_000):
        used: set[tuple[int, int]] = set()
        mine = set()
        for slot, tokens in enumerate(contexts[seed % len(contexts)]):
            digits = lg.choose(f"{seed}/Test town", slot, tokens, 19, frozenset(used))
            used.update(enumerate(digits))
            assert digits not in mine
            mine.add(digits)
        counts.update(mine)
        total += len(mine)
    shared = sum(n for n in counts.values() if n > 1)
    share = shared / total
    print(
        f"{total} legends of 10000 settlements; {shared} share a skeleton with another seed "
        f"({share:.3%})"
    )
    # a place fits about 2 % of the 3.3 billion skeletons (0.15 % at worst), so a legend meets
    # another one about once in tens of millions of times: far under the one in a thousand asserted
    assert share < 0.001


def test_the_world_key_is_the_lowest_burg_and_does_not_depend_on_the_order():
    assert lg.world_key([(9, 5), (3, 8), (4, 1)]) == lg.world_key([(4, 1), (9, 5), (3, 8)])
    assert lg.world_key([(3, 8), (9, 5)]) == "world:3:8"


def test_two_burgs_of_a_world_never_share_a_slot():
    seen = set()
    for burg in range(1, 1000):
        for index in range(lg.PLACE_SLOTS):
            slot = (burg * lg.PLACE_SLOTS + index) % space.LANES
            assert slot not in seen
            seen.add(slot)


# -- goldens ---------------------------------------------------------------------------------

CASES_19 = [(stype, seed) for stype in T for seed in (19003, 19017)]


def _golden_text(s, language: Language) -> str:
    section = lg.legends_report_section(s, language)
    lines = [f"{s.name} ({s.settlement_type.value}, seed {s.seed})", ""]
    for item in section.blocks[0].items:
        lines += [item.text, *[f"  {d}" for d in item.details], ""]
    lines.append(lg.legends_master(s, language))
    return "\n".join(lines) + "\n"


@pytest.mark.parametrize("language", [EN, ES])
@pytest.mark.parametrize(("stype", "seed"), CASES_19)
def test_content_nineteen_legend_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=19)
    suffix = "" if language is EN else ".es"
    name = f"{stype.value}_{seed}{suffix}.txt"
    check_golden(GOLDEN_DIR / name, _golden_text(settlement, language))


def test_fresh_copies_are_not_shared():
    a = fresh(T.CITY, 3)
    a.legends.clear()
    assert generate(T.CITY, 3).legends


def test_the_profile_helper_still_gives_a_city_with_legends():
    s = SYSTEM.generate_settlement(T.CITY, seed=3, profile=profile_of("underhill"))
    assert s.legends and all(x.place < len(s.notable_places) for x in s.legends)
