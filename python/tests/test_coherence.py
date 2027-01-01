"""Phase 8: the optional coherence rules (--coherent)."""

import copy
import json

import pytest
from support import SYSTEM, fresh, generate, generate_uncached
from test_map_rules import REAL, SCENARIOS, profile_of

from fantasy_lore import SettlementType, tables
from fantasy_lore.cli import FORMATS, main
from fantasy_lore.coherence import (
    FISHING_LOCATIONS,
    FORESTRY_LOCATIONS,
    HARBOR,
    HARBOR_LOCATIONS,
    LUXURY_SERVICES,
    LUXURY_SHOPS,
    MINING_LOCATIONS,
    NO_RULER,
    POOR_WEALTH,
    PRODUCTION_LOCATIONS,
    RELIGIOUS_SPECIALTY,
    RULES,
    SPECIALTY_NEEDS,
    SPECIALTY_TABLES,
    THEOCRACY,
    apply_coherence,
    violations,
)
from fantasy_lore.enclave import settlement_to_dict
from fantasy_lore.maps.rules import (
    LAW_TABLES,
    LEADERSHIP_TABLES,
    NO_LAW,
    NOBLE_GOVERNMENTS,
    STRONGEST_LAW,
    _entries,
)
from fantasy_lore.models import CapitalDetails, Entry, MapInfo

T = SettlementType

# Fields a rule can change; the rest of the settlement is built from them or does not depend on them
RULE_FIELDS = {"shops", "services", "specialty", "leadership", "law_enforcement", "details"}
DERIVED = {
    "notable_places",
    "hooks",
    "society",
    "lore",
    "place_districts",
    "coherent",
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
}


def labels(table):
    return {e.label for e in _entries(table)}


def _flat(items):
    return set(items)


def rolled(stype, seed, **fields):
    """A settlement that follows every rule, with some fields replaced to break one of them."""
    s = fresh(stype, seed, coherent=True)
    for key, value in fields.items():
        setattr(s, key, value)
    return s


# -- the labels exist --------------------------------------------------------------------------


def test_every_label_the_rules_name_is_in_its_table():
    wealth = {
        T.TRADING_POST: tables.TRADING_POST_WEALTH,
        T.VILLA: tables.VILLA_WEALTH,
        T.CITY: tables.CITY_WEALTH,
    }
    for stype, poor in POOR_WEALTH.items():
        assert poor <= labels(wealth[stype]), stype
    shops = set(tables.TRADING_POST_SHOPS) | set(tables.VILLA_SHOPS) | set(tables.CITY_SHOPS)
    shops |= set(tables.CAPITAL_SHOPS)
    services = set(tables.CAPITAL_SERVICES) | set(tables.CITY_SERVICES) | set(tables.VILLA_SERVICES)
    assert shops >= LUXURY_SHOPS
    assert services >= LUXURY_SERVICES
    for stype, specialty in RELIGIOUS_SPECIALTY.items():
        assert specialty in labels(SPECIALTY_TABLES[stype])
    for specialty, needs in SPECIALTY_NEEDS.items():
        assert specialty in labels(tables.TRADING_POST_SPECIALTY)
        assert needs <= set(tables.TRADING_POST_SHOPS) | set(tables.TRADING_POST_SERVICES)
    assert set(PRODUCTION_LOCATIONS) <= labels(tables.VILLAGE_PRODUCTION)
    locations = labels(tables.VILLAGE_LOCATION)
    assert locations >= MINING_LOCATIONS
    assert locations >= FORESTRY_LOCATIONS
    assert (FISHING_LOCATIONS & locations) == {"Coast", "River", "Swamp"}
    assert HARBOR in tables.CAPITAL_LANDMARKS
    assert HARBOR_LOCATIONS & labels(tables.CAPITAL_LOCATION)
    leadership = set()
    for stype in (T.TRADING_POST, T.VILLAGE):
        leadership |= {e.label for e in _entries(LEADERSHIP_TABLES[stype])}
    assert leadership >= NO_RULER
    assert THEOCRACY in {e.label for e in _entries(tables.CITY_GOVERNMENT)}


def test_the_rules_have_distinct_ids_fields_and_a_reason():
    ids = [rule.id for rule in RULES]
    assert len(ids) == len(set(ids))
    assert 5 <= len(RULES) <= 10
    for rule in RULES:
        assert rule.fields
        assert rule.reason.endswith(".")


# -- every rule holds --------------------------------------------------------------------------


def _swept(stype, seed, profile=None):
    """The first seeds are shared with other tests; the rest of the long sweeps are not kept."""
    make = generate if seed <= 100 else generate_uncached
    return make(stype, seed, profile, coherent=True)


PARTS = range(2)  # the long sweeps are dealt in halves (every other seed), to spread the work
# Every rule also has a test of its own: the sweeps only look for a settlement that breaks one
SWEEP = range(1, 301)
PROFILE_SWEEP = range(1, 101)


@pytest.mark.parametrize("part", PARTS)
@pytest.mark.parametrize("stype", list(T))
def test_every_rule_holds_without_a_profile(stype, part):
    for seed in SWEEP[part :: len(PARTS)]:
        s = _swept(stype, seed)
        assert violations(s) == [], (stype, seed)


@pytest.mark.parametrize("part", PARTS)
@pytest.mark.parametrize("name", REAL)
@pytest.mark.parametrize("stype", list(T))
def test_every_rule_holds_with_a_profile(stype, name, part):
    for seed in PROFILE_SWEEP[part :: len(PARTS)]:
        s = _swept(stype, seed, profile_of(name))
        assert violations(s) == [], (stype, name, seed)


@pytest.mark.parametrize("stype", list(T), ids=lambda t: t.name)
@pytest.mark.parametrize("name", list(SCENARIOS))
def test_every_rule_holds_with_the_map_scenarios(name, stype):
    for seed in range(1, 31):
        s = generate(stype, seed, profile_of(name), coherent=True)
        assert violations(s) == [], (stype, name, seed)


WORSHIP_RULES = {"theocracy_needs_worship", "religious_needs_worship"}


def _fired_without_a_temple(stype, seed):
    base = generate(stype, seed, profile_of("nothing"))
    assert base.worship_places == []
    return set(apply_coherence(copy.deepcopy(base)))


@pytest.mark.parametrize("part", range(3))
@pytest.mark.parametrize("stype", [T.VILLA, T.CITY, T.CAPITAL])
def test_the_rules_run_when_the_map_has_no_temple(stype, part):
    for seed in range(1, 121)[part::3]:
        assert _fired_without_a_temple(stype, seed) <= {rule.id for rule in RULES}


def test_the_rules_that_need_worship_fire_when_the_map_has_no_temple():
    fired = set()
    for seed in range(1, 301):
        for stype in (T.VILLA, T.CITY, T.CAPITAL):
            fired |= _fired_without_a_temple(stype, seed)
        if fired >= WORSHIP_RULES:
            return  # both fired: the rest of the seeds cannot change it
    assert fired >= WORSHIP_RULES


def test_a_second_pass_changes_nothing():
    for stype in T:
        for seed in range(1, 41):
            s = generate(stype, seed, coherent=True)
            before = copy.deepcopy(s)
            assert apply_coherence(s) == []
            assert s == before


# -- one test for each rule --------------------------------------------------------------------


def test_theocracy_needs_worship():
    s = rolled(T.CITY, 1, leadership=Entry(THEOCRACY), worship_places=[])
    assert apply_coherence(s) == ["theocracy_needs_worship"]
    assert s.leadership.label != THEOCRACY
    kept = rolled(T.CITY, 1, leadership=Entry(THEOCRACY), worship_places=["Cathedral"])
    assert apply_coherence(kept) == []
    assert kept.leadership.label == THEOCRACY


def test_theocracy_moves_to_a_government_the_map_allows():
    s = rolled(T.CAPITAL, 1, leadership=Entry(THEOCRACY), worship_places=[])
    s.map = MapInfo({}, {"temple": 0})  # no noble estate: no noble government
    apply_coherence(s)
    assert s.leadership.label not in NOBLE_GOVERNMENTS | {THEOCRACY}


@pytest.mark.parametrize(
    ("stype", "leader", "strong"),
    [
        (T.TRADING_POST, "No leader", "Overwhelming presence"),
        (T.TRADING_POST, "Anarcho-syndicalist commune", "Well-equipped guard"),
        (T.VILLAGE, "No formal leader", "Organized guard"),
    ],
)
def test_no_ruler_no_strong_law(stype, leader, strong):
    s = rolled(stype, 1, leadership=Entry(leader), law_enforcement=Entry(strong))
    assert "no_ruler_no_strong_law" in apply_coherence(s)
    assert s.law_enforcement.label not in STRONGEST_LAW[stype]
    # a ruled place keeps its guard
    ruled = rolled(stype, 1, leadership=Entry("Elected leader"), law_enforcement=Entry(strong))
    assert apply_coherence(ruled) == []
    assert ruled.law_enforcement.label == strong


def test_no_ruler_law_keeps_the_guardhouse_rule_of_the_map():
    for stype, leader, strong in (
        (T.TRADING_POST, "No leader", "Overwhelming presence"),
        (T.VILLAGE, "No formal leader", "Organized guard"),
    ):
        for seed in range(1, 40):
            s = rolled(stype, seed, leadership=Entry(leader), law_enforcement=Entry(strong))
            s.map = MapInfo({}, {"guardhouse": 2})
            apply_coherence(s)
            assert s.law_enforcement.label != NO_LAW
            assert s.law_enforcement.label not in STRONGEST_LAW[stype]


@pytest.mark.parametrize(
    ("stype", "wealth"),
    [
        (T.TRADING_POST, "No resources"),
        (T.TRADING_POST, "Impoverished"),
        (T.VILLA, "Poor"),
        (T.CITY, "Poor"),
    ],
)
def test_poor_no_luxury(stype, wealth):
    s = rolled(
        stype,
        1,
        wealth=Entry(wealth),
        shops=["Baker", "Jeweler", "Bank", "Mason"],
        services=["Inn", "Banking", "Stables"],
    )
    assert apply_coherence(s) == ["poor_no_luxury"]
    assert s.shops == ["Baker", "Mason"]
    assert s.services == ["Inn", "Stables"]


def test_a_place_that_is_not_poor_keeps_its_luxuries():
    s = rolled(
        T.CITY, 1, wealth=Entry("Prosperous"), shops=["Jeweler", "Bank"], services=["Banking"]
    )
    assert apply_coherence(s) == []
    assert s.shops == ["Jeweler", "Bank"]


@pytest.mark.parametrize(
    ("stype", "specialty"),
    [(T.VILLA, "Religious"), (T.CITY, "Religious Capital"), (T.CAPITAL, "Religious Center")],
)
def test_religious_needs_worship(stype, specialty):
    s = rolled(stype, 1, specialty=Entry(specialty), worship_places=[])
    assert apply_coherence(s) == ["religious_needs_worship"]
    assert s.specialty.label != specialty
    kept = rolled(stype, 1, specialty=Entry(specialty), worship_places=["Shrine"])
    assert apply_coherence(kept) == []


@pytest.mark.parametrize("specialty", list(SPECIALTY_NEEDS))
def test_specialty_needs_places(specialty):
    s = rolled(T.TRADING_POST, 1, specialty=Entry(specialty), shops=["Mason"], services=["Stables"])
    assert apply_coherence(s) == ["specialty_needs_places"]
    assert s.specialty.label not in SPECIALTY_NEEDS
    need = sorted(SPECIALTY_NEEDS[specialty])[0]
    kept = rolled(T.TRADING_POST, 1, specialty=Entry(specialty), shops=[need], services=[])
    assert apply_coherence(kept) == []


@pytest.mark.parametrize(
    ("production", "allowed", "rule"),
    [
        ("Fishing", FISHING_LOCATIONS, "fishing_needs_water"),
        ("Mining", MINING_LOCATIONS, "mining_needs_rock"),
        ("Forestry", FORESTRY_LOCATIONS, "forestry_needs_forest"),
    ],
)
def test_village_production_fits_its_location(production, allowed, rule):
    for location in sorted(labels(tables.VILLAGE_LOCATION)):
        s = rolled(T.VILLAGE, 3, specialty=Entry(production), location=Entry(location))
        changed = apply_coherence(s)
        if location in allowed:
            assert changed == [], (production, location)
            assert s.specialty.label == production
        else:
            assert changed == [rule], (production, location)
            assert s.specialty.label != production
            assert s.location.label == location  # the location is never moved
            assert s.specialty.label in labels(tables.VILLAGE_PRODUCTION)


def test_a_moved_production_fits_every_rule():
    for location in labels(tables.VILLAGE_LOCATION):
        for production in PRODUCTION_LOCATIONS:
            s = rolled(T.VILLAGE, 5, specialty=Entry(production), location=Entry(location))
            apply_coherence(s)
            assert violations(s) == []


def test_harbor_needs_water():
    for location in sorted(labels(tables.CAPITAL_LOCATION)):
        s = rolled(T.CAPITAL, 1, location=Entry(location))
        assert isinstance(s.details, CapitalDetails)
        s.details.landmarks = ["Theater", HARBOR, "Museum"]
        changed = apply_coherence(s)
        if location in HARBOR_LOCATIONS:
            assert changed == [] and HARBOR in s.details.landmarks
        else:
            assert changed == ["harbor_needs_water"]
            assert s.details.landmarks == ["Theater", "Museum"]


# -- what stays as it was ----------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(T))
@pytest.mark.parametrize("name", [None, "underhill", "nothing"])
def test_untouched_fields_are_identical_to_the_default(stype, name):
    profile = profile_of(name) if name else None
    for seed in range(1, 31):
        a = settlement_to_dict(generate(stype, seed, profile))
        b = settlement_to_dict(generate(stype, seed, profile, coherent=True))
        assert b["coherent"] is True and "coherent" not in a
        for key in b:
            if key in DERIVED or key in RULE_FIELDS:
                continue
            assert a[key] == b[key], (stype, name, seed, key)


@pytest.mark.parametrize("stype", list(T), ids=lambda t: t.name)
@pytest.mark.parametrize("name", [*REAL, "no_guardhouse", "no_noble_estate", "nothing", "no_walls"])
def test_the_map_wins(name, stype):
    """Coherence never moves what the map fixed, and every map rule still holds."""
    for seed in range(1, 33):
        plain = generate(stype, seed, profile_of(name))
        s = generate(stype, seed, profile_of(name), coherent=True)
        assert (s.location, s.worship_places, s.districts, s.map, s.name) == (
            plain.location,
            plain.worship_places,
            plain.districts,
            plain.map,
            plain.name,
        )
        # lists only shrink, so what the map removed stays removed
        assert set(s.shops) <= set(plain.shops)
        assert set(s.services) <= set(plain.services)
        assert s.map is not None
        if not s.map.count("noble_estate"):
            assert s.leadership.label not in NOBLE_GOVERNMENTS
        if stype in LAW_TABLES:
            if s.map.count("guardhouse"):
                assert s.law_enforcement.label != NO_LAW
            else:
                assert s.law_enforcement.label not in STRONGEST_LAW[stype]
        details, plain_details = s.details, plain.details
        if details is not None and hasattr(details, "landmarks"):
            assert set(details.landmarks) <= set(plain_details.landmarks)
        if not s.map.features.get("walls", False) and details is not None:
            assert "Gates" not in getattr(details, "landmarks", [])


def test_the_law_and_leadership_tables_still_have_an_entry_for_every_rule():
    # constrained_entry gives the current entry back when nothing fits, which would leave a rule
    # broken: each table keeps at least one entry every rule accepts
    for stype in LAW_TABLES:
        assert set(labels(LAW_TABLES[stype])) - STRONGEST_LAW[stype] - {NO_LAW}
    for table in LEADERSHIP_TABLES.values():
        assert labels(table) - NOBLE_GOVERNMENTS - {THEOCRACY}


# -- the option itself -------------------------------------------------------------------------


def test_the_json_records_the_option_only_when_it_is_on():
    plain = json.loads(SYSTEM.export_to_json(SYSTEM.generate_settlement(T.CITY, seed=1)))
    on = json.loads(
        SYSTEM.export_to_json(SYSTEM.generate_settlement(T.CITY, seed=1, coherent=True))
    )
    assert "coherent" not in plain
    assert on["coherent"] is True


def test_generate_multiple_passes_the_option_on():
    batch = SYSTEM.generate_multiple(4, T.TRADING_POST, seed=10, coherent=True)
    assert all(s.coherent and violations(s) == [] for s in batch)
    assert not any(s.coherent for s in SYSTEM.generate_multiple(2, T.CITY, seed=10))


@pytest.mark.parametrize("fmt", FORMATS)
@pytest.mark.parametrize("count", [1, 3])
def test_the_cli_takes_every_format_with_the_option(fmt, count, capsys):
    argv = ["generate", "--type", "TRADING_POST", "--seed", "7", "--format", fmt]
    argv += ["--count", str(count)]
    assert main(argv) == 0
    plain = capsys.readouterr().out
    assert main([*argv, "--coherent"]) == 0
    coherent = capsys.readouterr().out
    assert coherent.strip()
    if fmt == "json":
        assert '"coherent": true' in coherent
        assert '"coherent"' not in plain
    else:
        # the same settlements, same format: only the fields of the rules can differ
        assert len(coherent.splitlines()) > 5


def test_the_cli_option_without_a_profile_matches_the_library(capsys):
    assert (
        main(["generate", "--type", "VILLAGE", "--seed", "9", "--format", "json", "--coherent"])
        == 0
    )
    out = json.loads(capsys.readouterr().out)
    expected = SYSTEM.generate_settlement(T.VILLAGE, seed=9, coherent=True)
    assert out == json.loads(SYSTEM.export_to_json(expected))


def test_no_lore_names_what_a_rule_removed():
    for stype in (T.TRADING_POST, T.VILLA, T.CITY):
        for seed in range(1, 41):
            plain = generate(stype, seed)
            s = generate(stype, seed, coherent=True)
            for item in set(plain.shops) - set(s.shops):
                assert item not in s.shops
                assert all(p.kind != item for p in s.notable_places)
            for item in set(plain.services) - set(s.services):
                assert all(p.kind != item for p in s.notable_places)
