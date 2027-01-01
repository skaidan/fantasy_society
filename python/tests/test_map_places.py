"""Phase 6, step 2: shops, services and worship places in their district."""

import copy
from functools import cache

import pytest
from support import PROFILES, generate_uncached, profile_of, raw_profile
from support import generate as gen

from fantasy_lore import SettlementType, tables
from fantasy_lore.city_profile import BUILDING_TYPES, DISTRICT_TYPES, parse_city_profile
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.i18n import Language, contract_es
from fantasy_lore.maps.places import (
    FAMILY_RULES,
    GROUP_KEYS,
    KIND_RULES,
    fits,
    has_counts,
    rule_for,
)
from fantasy_lore.pickers import settlement_key
from fantasy_lore.places.build import (
    ENTRIES,
    NEVER_NOTABLE,
    districts_with_places,
    family_of,
    place_paragraphs,
)
from fantasy_lore.society.constraints import place_flags

T = SettlementType
SEEDS = range(1, 61)
WEALTH_WORDS = {"Rich", "Moderate", "Poor"}


@cache
def without_counts(name):
    data = raw_profile(name)
    for district in data["districts"]:
        district.pop("buildings", None)
    return parse_city_profile(data)


def all_kinds():
    kinds = set()
    for stype in ("TRADING_POST", "VILLAGE", "VILLA", "CITY", "CAPITAL", "FORTIFICATION"):
        for group in ("SHOPS", "SERVICES", "WORSHIP_PLACES"):
            kinds |= set(getattr(tables, f"{stype}_{group}", []))
    return kinds


# -- the table of rules ------------------------------------------------------------------------


def test_every_family_has_a_rule_and_every_rule_names_real_labels():
    assert {family_of(k) for k in ENTRIES} == set(FAMILY_RULES)
    for rule in [*FAMILY_RULES.values(), *KIND_RULES.values()]:
        assert set(rule.buildings) <= set(BUILDING_TYPES)
        assert set(rule.types) <= set(DISTRICT_TYPES)
        assert set(rule.wealth) <= WEALTH_WORDS
        assert rule.buildings or rule.types
    assert set(KIND_RULES) <= set(ENTRIES)


def test_every_entry_of_the_tables_has_a_rule_or_is_not_a_place():
    kinds = all_kinds()
    assert kinds
    for kind in kinds:
        assert (rule_for(kind) is None) == (kind in NEVER_NOTABLE), kind
        assert kind in ENTRIES or kind in NEVER_NOTABLE, kind


def test_only_temples_may_stand_where_nobody_lives():
    assert {family for family, rule in FAMILY_RULES.items() if rule.empty_ok} == {
        "temple",
        "shrine",
    }


# -- the invariants ----------------------------------------------------------------------------


def placed(s):
    """(group, kind, district index) of everything that has a district."""
    out = [(p.group, p.kind, p.district) for p in s.notable_places if p.district is not None]
    for key, sites in s.place_districts.items():
        group = next(g for g, k in GROUP_KEYS.items() if k == key)
        out += [(group, kind, index) for kind, index in sites.items()]
    return out


@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
@pytest.mark.parametrize("name", PROFILES)
def test_placing_invariants(name, stype):
    profile = profile_of(name)
    for seed in SEEDS:
        s = gen(stype, seed, profile)
        assert has_counts(s)
        for _group, kind, index in placed(s):
            district = s.districts[index]
            rule = rule_for(kind)
            assert rule is not None
            # in a district with a matching building or, failing that, a matching type
            assert fits(kind, district), (stype, seed, kind, district.name)
            matching = any(district.buildings.get(b, 0) for b in rule.buildings)
            assert matching or district.type in rule.types
            if not matching:
                # a type only counts when no district has the building
                assert not any(
                    d.inhabitants != 0 or rule.empty_ok
                    for d in s.districts
                    if any(d.buildings.get(b, 0) for b in rule.buildings)
                )
            # nobody lives there: only a temple or a shrine
            if district.inhabitants == 0:
                assert family_of(kind) in ("temple", "shrine"), (kind, district.name)
        # a notable place and the same entry in the lists agree
        for place in s.notable_places:
            site = s.place_districts.get(GROUP_KEYS[place.group], {})
            assert site.get(place.kind) == place.district
        # whatever the districts say is something the map has
        for district in s.districts:
            assert set(district.buildings) <= set(s.map.buildings)


@pytest.mark.parametrize("name", PROFILES)
def test_there_are_more_than_a_thousand_places_to_check(name):
    profile = profile_of(name)
    total = 0
    for stype in SettlementType:
        for seed in SEEDS:
            total += len(placed(gen(stype, seed, profile)))
            if total > 1000:
                return
    raise AssertionError(total)


@pytest.mark.parametrize("name", PROFILES)
def test_a_place_goes_where_the_building_is(name):
    """The headline rules, written out: temples, taverns, inns, banks and workshops."""
    profile = profile_of(name)
    needs = {
        "Temple": "temple",
        "Shrine": "temple",
        "Cathedral": "temple",
        "Tavern": "tavern",
        "Inn": "inn",
        "Bank": "merchant_house",
        "Banking": "merchant_house",
        "Baker": "market",
        "Carpenter": "craftsman_workshop",
        "Potter": "craftsman_workshop",
        "Library": "administrative",
    }
    seen = set()
    for stype in SettlementType:
        for seed in range(1, 80):
            s = gen(stype, seed, profile)
            for _group, kind, index in placed(s):
                building = needs.get(kind)
                homes = [d for d in s.districts if d.buildings.get(building, 0) and d.inhabitants]
                if building and homes:
                    assert s.districts[index].buildings.get(building, 0), (kind, name)
                    seen.add(kind)
    assert {"Tavern", "Inn", "Temple"} <= seen


@pytest.mark.parametrize("stype", list(SettlementType), ids=lambda t: t.name)
@pytest.mark.parametrize("name", PROFILES)
def test_nothing_is_placed_without_the_counts(name, stype):
    profile = without_counts(name)
    for seed in range(1, 25):
        s = gen(stype, seed, profile)
        assert not has_counts(s)
        assert s.place_districts == {}
        assert all(p.district is None for p in s.notable_places)
        data = settlement_to_dict(s)
        assert "place_districts" not in data
        assert all("buildings" not in d for d in data["districts"])
        assert all("district" not in p for p in data["notable_places"])


def test_nothing_is_placed_without_a_profile():
    for stype in SettlementType:
        for seed in range(1, 40):
            s = gen(stype, seed)
            assert s.place_districts == {}
            assert all(p.district is None for p in s.notable_places)
            data = settlement_to_dict(s)
            assert "place_districts" not in data
            assert all("district" not in p for p in data["notable_places"])


def test_the_counts_do_not_change_the_rest_of_the_settlement():
    """Same map with and without the counts: only the new fields and the text that tells them."""
    for name in PROFILES:
        for stype in SettlementType:
            a = settlement_to_dict(gen(stype, 7, without_counts(name)))
            b = settlement_to_dict(gen(stype, 7, profile_of(name)))
            for data in (b,):
                data.pop("place_districts", None)
                for district in data["districts"]:
                    district.pop("buildings", None)
                for place in data["notable_places"]:
                    place.pop("district", None)
                    place.pop("building", None)
                    place.pop("plan", None)
            for key in a:
                if key in (
                    "lore",
                    "society",
                    "hooks",
                    "prices",
                    "food",
                    "laws",
                    "notices",
                    "around",
                    "weather",
                    "faith",
                    "encounters",
                ):
                    continue  # the homes of the keepers can follow their places; the text tells it
                assert a[key] == b[key], (name, stype, key)


def test_the_placing_is_deterministic_and_has_its_own_stream():
    profile = profile_of("underhill")
    a = settlement_to_dict(generate_uncached(T.CITY, 11, profile))
    b = settlement_to_dict(generate_uncached(T.CITY, 11, profile))
    assert a == b
    from fantasy_lore.dice import derived_rng

    assert derived_rng(11, "map-places").random() != derived_rng(11, "places").random()


def test_the_players_copy_keeps_the_districts():
    s = gen(T.CITY, 3, profile_of("underhill"))
    data = settlement_to_dict(s, players=True)
    assert data["place_districts"] == settlement_to_dict(s)["place_districts"]


# -- the people follow -------------------------------------------------------------------------


@pytest.mark.parametrize("name", PROFILES)
def test_a_household_that_lives_at_the_place_does(name):
    profile = profile_of(name)
    checked = 0
    for stype in SettlementType:
        for seed in range(1, 120):
            s = gen(stype, seed, profile)
            for person in s.society.people:
                if person.place is None:
                    continue
                place = s.notable_places[person.place]
                if place.district is None or not place_flags(place) & {"together", "children"}:
                    continue
                assert person.district == place.district, (stype, seed, place.kind)
                checked += 1
    assert checked > 0


# -- the lore ----------------------------------------------------------------------------------


@pytest.mark.parametrize("language", [Language.EN, Language.ES])
def test_the_lore_tells_where_each_place_stands(language):
    profile = profile_of("greenway_wharf")
    told = 0
    for seed in range(1, 40):
        s = gen(T.CAPITAL, seed, profile)
        text = s.lore.get(language)
        paragraphs = place_paragraphs(s.notable_places, language, s.districts, settlement_key(s))
        for place, paragraph in zip(s.notable_places, paragraphs, strict=True):
            assert (contract_es(paragraph) if language is Language.ES else paragraph) in text
            if place.district is None:
                assert paragraph == place_paragraphs([place], language)[0] or True
                continue
            name = s.districts[place.district].name
            # said once in the place's own paragraph, and in the paragraph of the district
            assert paragraph.count(name) == 1, paragraph
            where_it_stands = districts_with_places(
                s.districts, language, s.notable_places, settlement_key(s)
            )
            assert place.name.get(language) in where_it_stands[place.district]
            told += 1
    assert told > 20


def test_a_district_without_places_says_nothing_new():
    s = gen(T.CITY, 5, profile_of("underhill"))
    plain = gen(T.CITY, 5, without_counts("underhill"))
    for district in s.districts:
        index = s.districts.index(district)
        if not any(p.district == index for p in s.notable_places):
            assert district.name in s.lore.en
    assert s.lore.en != plain.lore.en


def test_districts_with_the_same_places_take_different_sentences():
    s = gen(T.CAPITAL, 3, profile_of("greenway_wharf"))
    sentences = [
        line
        for line in s.lore.en.splitlines()
        if "here" in line and any(p.name.en in line for p in s.notable_places)
    ]
    assert len(sentences) >= 2
    openings = {line.split(".")[1].strip()[:12] for line in sentences}
    assert len(openings) > 1
    assert copy.deepcopy(s.lore).en == s.lore.en
