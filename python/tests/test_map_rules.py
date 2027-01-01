"""Phase 6, step 1: the rest of the city profile (walls, markets, guardhouses, noble estates...)."""

import json
from functools import cache

import pytest
from support import generate, generate_uncached, raw_profile
from support import profile_of as real_profile

from fantasy_lore import SettlementType, tables
from fantasy_lore.city_profile import parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language
from fantasy_lore.maps.lore import map_paragraph
from fantasy_lore.maps.rules import (
    CLAIMS,
    LAW_TABLES,
    LEADERSHIP_TABLES,
    MARKET_DISTRICTS,
    MARKET_LANDMARKS,
    NO_LAW,
    NOBLE_FACTIONS,
    NOBLE_GOVERNMENT_BUILDINGS,
    NOBLE_GOVERNMENTS,
    NOBLE_LANDMARKS,
    STRONGEST_LAW,
    WALL_FEATURES,
    WALL_LANDMARKS,
    allowed,
    constrained_entry,
)
from fantasy_lore.models import CapitalDetails, Entry, FortificationDetails

T = SettlementType
REAL = ["underhill", "moonlight", "greenway_wharf"]
SEEDS = range(1, 17)

FULL = {
    "noble_estate": 5, "merchant_house": 8, "craftsman_workshop": 20, "common_house": 300,
    "temple": 2, "tavern": 3, "inn": 3, "market": 3, "guardhouse": 3, "administrative": 3,
}  # fmt: skip
# name -> (walls, buildings, with districts)
SCENARIOS = {
    "full": (True, FULL, True),
    "no_walls": (False, FULL, True),
    "no_market": (True, {**FULL, "market": 0}, True),
    "no_guardhouse": (True, {**FULL, "guardhouse": 0}, True),
    "no_noble_estate": (True, {**FULL, "noble_estate": 0}, True),
    "no_workshop": (True, {**FULL, "craftsman_workshop": 0}, True),
    "no_merchant_house": (True, {**FULL, "merchant_house": 0}, True),
    "no_administrative": (True, {**FULL, "administrative": 0}, True),
    "nothing": (False, {}, True),
    "nothing_no_districts": (False, {}, False),
    "no_market_no_districts": (True, {**FULL, "market": 0}, False),
}


def small_profile(walls, buildings, districts=True):
    data = raw_profile("underhill")
    data["name"] = "Small"
    data["population"] = 600
    data["features"]["walls"] = walls
    data["buildings"] = {k: v for k, v in buildings.items() if v}  # a type with none is absent
    kept = data["districts"][:3] if districts else []
    for d in kept:
        d["population"] = 200
    data["districts"] = kept
    return parse_city_profile(data)


@cache
def profile_of(name):
    if name in REAL:
        return real_profile(name)
    return small_profile(*SCENARIOS[name])


def gen(stype, name, seed):
    return generate(stype, seed, profile_of(name))


def sweep(names, stypes=T):
    for stype in stypes:
        for name in names:
            for seed in SEEDS:
                yield gen(stype, name, seed)


ALL = [*REAL, *SCENARIOS]
# the sweeps over every type and profile are split by type and by profile, so that the workers
# share them
BY_TYPE = pytest.mark.parametrize("stype", list(T), ids=lambda t: t.name)
BY_PROFILE = pytest.mark.parametrize("name", ALL)


# -- the labels exist --------------------------------------------------------------------------


def labels_of(table):
    return {e.label for _, e in [(0, x) for x in _flat(table)]}


def _flat(table):
    for _, row in table:
        while isinstance(row, tuple):
            row = row[0]
        yield row


def test_every_label_the_rules_name_is_in_its_table():
    governments = {e.label for t in LEADERSHIP_TABLES.values() for e in _flat(t)}
    assert governments >= NOBLE_GOVERNMENTS
    for stype, strongest in STRONGEST_LAW.items():
        assert strongest <= {e.label for e in _flat(LAW_TABLES[stype])}, stype
    assert NO_LAW in {e.label for e in _flat(tables.TRADING_POST_LAW_ENFORCEMENT)}
    assert NO_LAW in {e.label for e in _flat(tables.VILLAGE_LAW_ENFORCEMENT)}
    landmarks = set(tables.CITY_LANDMARKS) | set(tables.CAPITAL_LANDMARKS)
    assert landmarks >= WALL_LANDMARKS | NOBLE_LANDMARKS
    assert set(tables.CITY_LANDMARKS) >= MARKET_LANDMARKS
    assert set(tables.FORTIFICATION_MILITARY_FEATURES) >= WALL_FEATURES
    assert set(tables.CITY_DISTRICT_TYPES) >= MARKET_DISTRICTS
    assert set(tables.CAPITAL_GOVERNMENT_BUILDINGS) >= NOBLE_GOVERNMENT_BUILDINGS
    from fantasy_lore.factions.goals import ALL_KINDS  # noqa: PLC0415

    assert set(ALL_KINDS) >= NOBLE_FACTIONS


def test_constrained_entry_keeps_a_fit_and_repositions_otherwise():
    entries = [Entry(x) for x in "abcde"]
    assert constrained_entry(Entry("b"), entries, lambda x: x != "a").label == "b"
    # "a" is at position 0 of [b, c, d, e]; "e" at 4 wraps to position 0
    assert constrained_entry(Entry("a"), entries, lambda x: x != "a").label == "b"
    assert constrained_entry(Entry("c"), entries, lambda x: x in ("a", "e")).label == "a"
    assert constrained_entry(Entry("c"), entries, lambda x: False).label == "c"


# -- the rules ---------------------------------------------------------------------------------


def walls_of(s):
    return s.map.features["walls"]


def test_the_map_is_kept_as_it_is_in_the_profile():
    for name in ALL:
        profile = profile_of(name)
        s = gen(T.CITY, name, 1)
        assert s.map.buildings == dict(profile.buildings)
        assert s.map.features == {
            "walls": profile.features.walls,
            "river": profile.features.river,
            "water": profile.features.water,
        }
        data = settlement_to_dict(s)
        assert data["map"] == {"features": s.map.features, "buildings": s.map.buildings}
        assert json.loads(json.dumps(data)) == data


def test_without_a_profile_there_is_no_map():
    for stype in T:
        s = generate(stype, 3)
        assert s.map is None
        assert "map" not in settlement_to_dict(s)
        assert "MAP" not in settlement_full(s, Language.EN).split("\n")


@BY_PROFILE
@BY_TYPE
def test_walls(stype, name):
    for s in sweep([name], [stype]):
        d = s.details
        landmarks = getattr(d, "landmarks", [])
        if not walls_of(s):
            assert not set(landmarks) & WALL_LANDMARKS, (s.settlement_type, s.seed)
            if isinstance(d, FortificationDetails):
                assert not set(d.military_features) & WALL_FEATURES, s.seed
        elif isinstance(d, FortificationDetails):
            assert "Walls" in d.military_features, s.seed


@BY_PROFILE
@BY_TYPE
def test_markets(stype, name):
    for s in sweep([name], [stype]):
        if s.map.count("market"):
            continue
        assert not set(getattr(s.details, "landmarks", [])) & MARKET_LANDMARKS
        assert not {d.name for d in s.districts} & MARKET_DISTRICTS, (s.settlement_type, s.seed)


def test_a_rolled_market_square_becomes_another_district_without_a_market():
    found = 0
    for seed in range(1, 200):
        free = generate(T.CITY, seed)
        if "Market Square" not in {d.name for d in free.districts}:
            continue
        found += 1
        s = gen(T.CITY, "no_market_no_districts", seed)
        assert [d.id for d in s.districts] == [None] * len(s.districts)
        assert len(s.districts) == len(free.districts)
        assert "Market Square" not in {d.name for d in s.districts}
        assert len({d.name for d in s.districts}) == len(s.districts)
        if found == 5:
            break
    assert found


@BY_PROFILE
@BY_TYPE
def test_guardhouses(stype, name):
    for s in sweep([name], [stype]):
        table = LAW_TABLES.get(s.settlement_type)
        if table is None:
            continue
        law = s.law_enforcement.label
        if s.map.count("guardhouse"):
            assert law != NO_LAW, (s.settlement_type, s.seed)
        else:
            assert law not in STRONGEST_LAW[s.settlement_type], (s.settlement_type, s.seed)
        assert law in {e.label for e in _flat(table)}


@BY_PROFILE
@BY_TYPE
def test_noble_estates(stype, name):
    for s in sweep([name], [stype]):
        if s.map.count("noble_estate"):
            continue
        where = (s.settlement_type, s.seed)
        assert s.leadership.label not in NOBLE_GOVERNMENTS, where
        assert all(f.standing != "noble" for f in s.society.families), where
        assert not {f.kind for f in s.society.factions} & NOBLE_FACTIONS, where
        d = s.details
        assert not set(getattr(d, "landmarks", [])) & NOBLE_LANDMARKS, where
        if isinstance(d, CapitalDetails):
            assert not set(d.government_buildings) & NOBLE_GOVERNMENT_BUILDINGS, where


def test_with_noble_estates_a_noble_family_is_possible_beyond_the_ruler():
    """Some councillor, officer or informal leader founds a noble family."""
    seen = 0
    for s in sweep(["underhill", "moonlight", "full"]):
        families = {f.id: f for f in s.society.families}
        for p in s.society.people:
            if p.role in ("councillor", "officer", "informal_leader") and (
                families[p.family].standing == "noble"
            ):
                seen += 1
        if seen:
            break  # one is enough: the test only asks that it can happen
    assert seen > 0


@BY_PROFILE
@BY_TYPE
def test_guilds_and_companies_need_the_buildings(stype, name):
    for s in sweep([name], [stype]):
        kinds = {f.kind for f in s.society.factions}
        if not s.map.count("craftsman_workshop"):
            assert "guild" not in kinds, (s.settlement_type, s.seed)
        if not s.map.count("merchant_house"):
            assert "merchants" not in kinds, (s.settlement_type, s.seed)


@BY_PROFILE
def test_a_capital_has_no_more_government_buildings_than_the_map(name):
    for seed in SEEDS:
        s = gen(T.CAPITAL, name, seed)
        free = generate(T.CAPITAL, seed)
        have = s.details.government_buildings
        assert len(have) <= s.map.count("administrative")
        assert have == [b for b in free.details.government_buildings if b in have], (
            "order and names are those of the table"
        )


def test_a_city_with_the_things_it_has_keeps_its_landmarks():
    for seed in SEEDS:
        s = gen(T.CITY, "full", seed)
        free = generate(T.CITY, seed)
        assert s.details.landmarks == free.details.landmarks, seed


# -- the texts do not state what the map denies ------------------------------------------------


@pytest.mark.parametrize("name", ["no_market", "no_walls", "nothing", "no_market_no_districts"])
@BY_TYPE
def test_no_text_claims_what_the_map_denies(stype, name):
    for s in sweep([name], [stype]):
        for h in s.hooks:
            assert allowed(s, h.rumour.en, h.truth.en), (s.settlement_type, s.seed, h.key)
        for f in s.society.factions:
            assert allowed(s, f.goal.en, f.method.en), (s.settlement_type, s.seed, f.id)
        for r in s.society.relations:
            assert allowed(s, r.reason.en), (s.settlement_type, s.seed)
        for p in s.notable_places:
            assert allowed(s, p.trait.en, p.story.en), (s.settlement_type, s.seed, p.kind)


def test_the_claim_patterns_catch_what_the_catalogues_say():
    assert CLAIMS["market"].search("keep outsiders from selling cheap goods in the market")
    assert CLAIMS["gates"].search("searching carts at the gates without notice")
    assert CLAIMS["walls"].search("stop the newest recruits from being posted to the safest walls")
    assert not CLAIMS["gates"].search("turned away at the gate of a neighbouring house")


def test_a_template_that_only_speaks_of_a_market_is_unavailable_without_one():
    from fantasy_lore.hooks.build import CATALOG  # noqa: PLC0415

    s = gen(T.VILLAGE, "no_market", 1)
    for template in CATALOG:
        if not template.usable_variants(s):
            assert template.matched_sources(s) is None


# -- the lore and the report -------------------------------------------------------------------


def test_the_lore_paragraph_tells_the_map_in_both_languages():
    for stype in T:
        for name in ALL:
            s = gen(stype, name, 7)
            en, es = map_paragraph(s, Language.EN), map_paragraph(s, Language.ES)
            assert en and es
            assert en in s.lore.en and es in s.lore.es
            assert "wall" in en.lower()
            if s.districts and "DISTRICTS:" in s.lore.en:
                assert s.lore.en.index(en) < s.lore.en.index("DISTRICTS:")
                assert s.lore.es.index(es) < s.lore.es.index("DISTRITOS:")
            assert any(
                x in es
                for x in (
                    "sin murallas",
                    "No tiene murallas",
                    "Ninguna muralla",
                    "sin muralla",
                    "Carece de murallas",
                    "no hay murallas",
                )
            ) == (not walls_of(s))
            assert "  " not in en and "  " not in es
            # no chains of "y ... y ...": one "y" at most in each sentence
            assert all(x.replace("orden y el", "").count(" y ") <= 1 for x in es.split(". "))


def test_the_paragraph_says_none_where_the_map_has_none():
    s = gen(T.CITY, "nothing", 1)
    en = map_paragraph(s, Language.EN)
    assert "no market, merchant house or workshop" in en
    assert "no guardhouse, administrative building or noble estate" in en
    es = map_paragraph(s, Language.ES)
    assert "mercado, casa mercantil ni taller" in es
    assert "puesto de guardia, edificio administrativo ni casa señorial" in es


def test_the_paragraph_uses_exact_numbers_only_for_a_few():
    s = gen(T.VILLA, "moonlight", 1)
    en = map_paragraph(s, Language.EN)
    assert "three guardhouses" in en and "a single administrative building" in en
    assert "14" not in en and "77" not in en and "502" not in en


def test_a_fortification_is_never_an_open_place_or_without_a_guardhouse():
    for name in ("no_walls", "nothing"):
        for seed in range(1, 31):
            s = gen(T.FORTIFICATION, name, seed)
            en = map_paragraph(s, Language.EN) + map_paragraph(s, Language.ES)
            assert "open place" not in en and "lugar abierto" not in en
            assert "guardhouse" not in en and "puesto de guardia" not in en


def test_the_full_report_has_a_map_section_with_the_exact_counts():
    s = gen(T.CITY, "underhill", 1)
    en = settlement_full(s, Language.EN)
    es = settlement_full(s, Language.ES)
    assert "\nMAP\n" in en and "\nMAPA\n" in es
    assert "    Walls: yes" in en and "    Murallas: sí" in es
    assert "    Markets: 18" in en and "    Mercados: 18" in es
    assert "    Noble estates: 24" in en and "    Casas señoriales: 24" in es
    assert "    Common houses: 4068" in en
    assert en.index("\nMAP\n") < en.index("STEP 3: ESTABLISHMENTS")


# -- determinism and what stays as it was ------------------------------------------------------

CONSTRAINED = {
    "map", "leadership", "law_enforcement", "details", "districts", "location", "worship_places",
    "services", "shops", "notable_places", "hooks", "society", "lore", "place_districts",
}  # fmt: skip


@pytest.mark.parametrize("name", ["underhill", "no_walls", "nothing"])
def test_the_same_profile_and_seed_give_the_same_settlement(name):
    for stype in T:
        a = generate_uncached(stype, 11, profile_of(name))
        b = generate_uncached(stype, 11, profile_of(name))
        assert settlement_to_dict(a) == settlement_to_dict(b)


@pytest.mark.parametrize("stype", list(T))
def test_only_the_constrained_fields_differ_from_a_run_without_the_map_rules(stype, monkeypatch):
    """With the rules switched off the profile gives what it gave before this phase."""
    for name in ("no_walls", "nothing", "underhill"):
        with_rules = [settlement_to_dict(gen(stype, name, seed)) for seed in range(1, 21)]
        monkeypatch.setattr("fantasy_lore.profile_rules.apply_map", lambda s, m: None)
        without = [
            settlement_to_dict(generate_uncached(stype, seed, profile_of(name)))
            for seed in range(1, 21)
        ]
        monkeypatch.undo()
        for a, b in zip(with_rules, without, strict=True):
            for key in b:
                if key not in CONSTRAINED and key not in (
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
                    assert a[key] == b[key], (stype, name, key)
            assert "map" not in b


def test_a_fortification_without_walls_does_not_trade_within_them():
    for seed in range(1, 31):
        s = gen(T.FORTIFICATION, "no_walls", seed)
        assert "within the walls" not in s.lore.en
        assert "dentro de sus muros" not in s.lore.es
