"""City profiles: loading and validation, and how a profile steers the generator."""

import copy
import json
import logging
import re
from pathlib import Path

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.city_profile import (
    CityProfile,
    ProfileError,
    load_city_profile,
    parse_city_profile,
)
from fantasy_lore.enclave import settlement_to_dict, type_for_population
from fantasy_lore.formatting import settlement_full, settlement_summary
from fantasy_lore.i18n import Language
from fantasy_lore.profile_rules import RIVER_LOCATIONS, WATER_LOCATIONS, districts_from_profile

PROFILE_DIR = Path(__file__).resolve().parents[2] / "data" / "city_profiles"
SCHEMA = json.loads((PROFILE_DIR / "city-profile.schema.json").read_text(encoding="utf-8"))
NAMES = ["underhill", "greenway_wharf", "moonlight"]


def raw(name: str = "underhill") -> dict:
    return json.loads((PROFILE_DIR / f"{name}.json").read_text(encoding="utf-8"))


def make(**changes) -> CityProfile:
    """A small profile built from Underhill's with some fields replaced."""
    data = raw()
    for key, value in changes.items():
        if key in ("walls", "river", "water"):
            data["features"][key] = value
        elif key in ("temple", "inn", "tavern"):
            if value:
                data["buildings"][key] = value
            else:
                data["buildings"].pop(key, None)
        else:
            data[key] = value
    return parse_city_profile(data)


# -- loading and validation ----------------------------------------------------


@pytest.mark.parametrize("name", NAMES)
def test_committed_profiles_load(name):
    profile = load_city_profile(PROFILE_DIR / f"{name}.json")
    data = raw(name)
    assert profile.name == data["name"]
    assert profile.seed == data["seed"]
    assert len(profile.districts) == len(data["districts"])
    assert profile.count("temple") == data["buildings"].get("temple", 0)


def _variants() -> list[tuple[str, dict]]:
    """Invalid profiles, each broken in one way."""
    base = raw("moonlight")
    cases: list[tuple[str, dict]] = []

    def broken(label, change):
        data = copy.deepcopy(base)
        change(data)
        cases.append((label, data))

    broken("version 2", lambda d: d.update(profileVersion=2))
    broken("version string", lambda d: d.update(profileVersion="1"))
    broken("version true", lambda d: d.update(profileVersion=True))
    broken("missing name", lambda d: d.pop("name"))
    broken("missing districts", lambda d: d.pop("districts"))
    broken("missing features.water", lambda d: d["features"].pop("water"))
    broken("extra top-level", lambda d: d.update(extra=1))
    broken("extra feature", lambda d: d["features"].update(fire=True))
    broken("unknown building", lambda d: d["buildings"].update(castle=1))
    broken("empty name", lambda d: d.update(name=""))
    broken("name number", lambda d: d.update(name=5))
    broken("seed string", lambda d: d.update(seed="12"))
    broken("seed bool", lambda d: d.update(seed=True))
    broken("seed float", lambda d: d.update(seed=1.5))
    broken("population zero", lambda d: d.update(population=0))
    broken("population negative", lambda d: d.update(population=-5))
    broken("population bool", lambda d: d.update(population=True))
    broken("walls string", lambda d: d["features"].update(walls="yes"))
    broken("walls number", lambda d: d["features"].update(walls=1))
    broken("building zero", lambda d: d["buildings"].update(temple=0))
    broken("building bool", lambda d: d["buildings"].update(temple=True))
    broken("building negative", lambda d: d["buildings"].update(inn=-1))
    broken("buildings list", lambda d: d.update(buildings=[]))
    broken("districts object", lambda d: d.update(districts={}))
    broken("district not object", lambda d: d["districts"].append("x"))
    broken("district no id", lambda d: d["districts"][0].pop("id"))
    broken("district empty id", lambda d: d["districts"][0].update(id=""))
    broken("district empty name", lambda d: d["districts"][0].update(name=""))
    broken("district bad type", lambda d: d["districts"][0].update(type="castle"))
    broken("district bad wealth", lambda d: d["districts"][0].update(wealth="rich"))
    broken("district wealth mixed", lambda d: d["districts"][0].update(wealth="mixed"))
    broken("district population negative", lambda d: d["districts"][0].update(population=-1))
    broken("district population bool", lambda d: d["districts"][0].update(population=False))
    broken("district population string", lambda d: d["districts"][0].update(population="5"))
    broken("district extra", lambda d: d["districts"][0].update(color="red"))
    cases.append(("not an object", []))  # type: ignore[arg-type]
    return cases


def _schema_accepts(data) -> bool:
    jsonschema = pytest.importorskip("jsonschema")
    return jsonschema.Draft202012Validator(SCHEMA).is_valid(data)


def _python_accepts(data) -> bool:
    try:
        parse_city_profile(data)
    except ProfileError:
        return False
    return True


@pytest.mark.parametrize("name", NAMES)
def test_committed_profiles_pass_the_schema_and_python(name):
    assert _schema_accepts(raw(name))
    assert _python_accepts(raw(name))


@pytest.mark.parametrize(("label", "data"), _variants(), ids=[v[0] for v in _variants()])
def test_invalid_variants_get_the_same_verdict_as_the_schema(label, data):
    assert not _schema_accepts(data), f"the schema accepts {label}"
    assert not _python_accepts(data), f"python accepts {label}"


def test_valid_variants_get_the_same_verdict_as_the_schema():
    for change in (
        lambda d: d.update(seed=-4),
        lambda d: d.update(districts=[]),
        lambda d: d.update(buildings={}),
        lambda d: d["districts"][0].update(population=0),
        lambda d: d.update(population=5000.0),  # an integer written with a decimal point
    ):
        data = raw()
        change(data)
        assert _schema_accepts(data) == _python_accepts(data) is True


def test_errors_name_the_field():
    cases = {
        "profileVersion": lambda d: d.update(profileVersion=2),
        "districts[0].wealth": lambda d: d["districts"][0].update(wealth="rich"),
        "features.river": lambda d: d["features"].update(river=1),
        "buildings.temple": lambda d: d["buildings"].update(temple=True),
        "extra: unknown field": lambda d: d.update(extra=1),
        "population": lambda d: d.update(population=-1),
        "name: missing": lambda d: d.pop("name"),
    }
    for expected, change in cases.items():
        data = raw()
        change(data)
        with pytest.raises(ProfileError, match=re.escape(expected.split(":")[0])) as info:
            parse_city_profile(data)
        if ":" in expected:
            assert expected.split(": ")[1] in str(info.value)


def test_load_reports_unreadable_and_malformed_files(tmp_path):
    with pytest.raises(ProfileError, match="cannot read"):
        load_city_profile(tmp_path / "nothing.json")
    bad = tmp_path / "bad.json"
    bad.write_text("{not json", encoding="utf-8")
    with pytest.raises(ProfileError, match="not valid JSON"):
        load_city_profile(bad)


# -- type inference ------------------------------------------------------------


def test_type_follows_the_population():
    expected = {
        1: SettlementType.VILLAGE,
        1000: SettlementType.VILLAGE,
        1001: SettlementType.VILLA,
        15000: SettlementType.VILLA,
        15001: SettlementType.CITY,
        100000: SettlementType.CITY,
        100001: SettlementType.CAPITAL,
    }
    for population, stype in expected.items():
        assert type_for_population(population) is stype


def test_committed_profiles_infer_their_type():
    system = EnclaveGenerator()
    for name, stype in (
        ("underhill", SettlementType.VILLA),
        ("greenway_wharf", SettlementType.VILLA),
        ("moonlight", SettlementType.VILLA),
    ):
        s = system.generate_settlement(profile=load_city_profile(PROFILE_DIR / f"{name}.json"))
        assert s.settlement_type is stype


def test_explicit_arguments_beat_the_profile():
    profile = make()
    system = EnclaveGenerator()
    s = system.generate_settlement(profile=profile)
    assert (s.name, s.seed) == ("Underhill", 12345)
    s = system.generate_settlement(
        SettlementType.FORTIFICATION, name="Redoubt", seed=7, profile=profile
    )
    assert (s.settlement_type, s.name, s.seed) == (SettlementType.FORTIFICATION, "Redoubt", 7)
    assert [d.name for d in s.districts] == [d["name"] for d in raw()["districts"]]


# -- the map wins over the dice ------------------------------------------------


def test_one_district_per_map_district_in_order():
    profile = load_city_profile(PROFILE_DIR / "underhill.json")
    s = EnclaveGenerator().generate_settlement(SettlementType.CITY, profile=profile)
    assert [d.name for d in s.districts] == [d.name for d in profile.districts]
    assert [d.id for d in s.districts] == [d.id for d in profile.districts]
    assert [d.type for d in s.districts] == [d.type for d in profile.districts]
    assert [d.inhabitants for d in s.districts] == [d.population for d in profile.districts]


def test_district_size_and_character_come_from_the_map():
    def district(i, wealth, population):
        return {
            "id": f"d{i}",
            "name": f"D{i}",
            "type": "mixed",
            "wealth": wealth,
            "population": population,
        }

    # mean 100: below 50 is Small, above 150 is Large, 50 and 150 are Medium
    populations = [49, 50, 100, 150, 151, 100, 0, 100, 100, 100]
    data = raw()
    wealth = ["wealthy", "moderate", "poor"]
    data["districts"] = [district(i, wealth[i % 3], p) for i, p in enumerate(populations)]
    # make the mean exactly 100
    data["districts"][-1]["population"] += 1000 - sum(populations)
    profile = parse_city_profile(data)
    result = districts_from_profile(profile)
    assert [d.population for d in result] == [
        "Small",
        "Medium",
        "Medium",
        "Medium",
        "Large",
        "Medium",
        "Small",
        "Medium",
        "Medium",
        "Large",
    ]
    assert [d.character for d in result] == [
        {"wealthy": "Rich", "moderate": "Moderate", "poor": "Poor"}[wealth[i % 3]]
        for i in range(10)
    ]
    assert districts_from_profile(make(districts=[])) == []


def test_worship_is_limited_by_the_temples():
    system = EnclaveGenerator()
    for stype in SettlementType:
        for seed in range(1, 15):
            free = system.generate_settlement(stype, seed=seed)
            none = system.generate_settlement(stype, seed=seed, profile=make(temple=0))
            one = system.generate_settlement(stype, seed=seed, profile=make(temple=1))
            assert none.worship_places == []
            assert one.worship_places == free.worship_places[:1]


def test_inns_and_taverns_need_buildings_on_the_map():
    system = EnclaveGenerator()
    inn_like, tavern_like = {"Inn", "Grand Inns", "Lodging"}, {"Tavern"}
    seen_inn = seen_tavern = False
    for stype in SettlementType:
        for seed in range(1, 40):
            free = system.generate_settlement(stype, seed=seed)
            for inn, tavern in ((0, 0), (3, 0), (0, 3), (3, 3)):
                s = system.generate_settlement(
                    stype, seed=seed, profile=make(inn=inn, tavern=tavern)
                )
                names = set(s.services) | set(s.shops)
                assert inn or not names & inn_like
                assert tavern or not names & tavern_like
                # nothing else is touched, and the order is kept
                missing = (set() if inn else inn_like) | (set() if tavern else tavern_like)
                assert s.services == [x for x in free.services if x not in missing]
                assert s.shops == [x for x in free.shops if x not in missing]
            seen_inn |= bool(set(free.services + free.shops) & inn_like)
            seen_tavern |= bool(set(free.services + free.shops) & tavern_like)
    assert seen_inn and seen_tavern, "the test never saw an inn or a tavern to remove"


def test_location_follows_the_water_of_the_map():
    system = EnclaveGenerator()
    for stype in SettlementType:
        for seed in range(1, 40):
            for river, water in ((True, True), (True, False), (False, True), (False, False)):
                s = system.generate_settlement(
                    stype, seed=seed, profile=make(river=river, water=water)
                )
                label = s.location.label
                if river or water:
                    wanted = (RIVER_LOCATIONS if river else set()) | (
                        WATER_LOCATIONS if water else set()
                    )
                    assert label in wanted, (stype, seed, river, water, label)
                else:
                    assert label not in RIVER_LOCATIONS | WATER_LOCATIONS, (stype, seed, label)


def test_a_location_that_already_fits_is_kept():
    system = EnclaveGenerator()
    kept = 0
    for stype in SettlementType:
        for seed in range(1, 60):
            free = system.generate_settlement(stype, seed=seed)
            s = system.generate_settlement(stype, seed=seed, profile=make())
            if free.location.label in RIVER_LOCATIONS | WATER_LOCATIONS:
                assert s.location == free.location
                kept += 1
    assert kept


# -- reproducibility -----------------------------------------------------------

EMPTY_LABEL = r"^(Shops|Services|Worship|Tiendas|Servicios|Lugares de culto):\s*$"
CONSTRAINED = {"name", "location", "worship_places", "services", "shops", "districts", "lore"}


@pytest.mark.parametrize("stype", list(SettlementType))
def test_unconstrained_fields_equal_those_without_a_profile(stype):
    system = EnclaveGenerator()
    profiles = [
        load_city_profile(PROFILE_DIR / "underhill.json"),
        load_city_profile(PROFILE_DIR / "moonlight.json"),
        make(temple=0, inn=0, tavern=0, river=False, water=False),
    ]
    for profile in profiles:
        for seed in (1, 2, 3, 42, 6578):
            free = settlement_to_dict(system.generate_settlement(stype, seed=seed))
            mapped = settlement_to_dict(
                system.generate_settlement(stype, seed=seed, profile=profile)
            )
            for key in free:
                if key not in CONSTRAINED:
                    assert mapped[key] == free[key], (stype, seed, key)


def test_same_profile_and_seed_give_the_same_settlement():
    profile = load_city_profile(PROFILE_DIR / "underhill.json")
    a = EnclaveGenerator().generate_settlement(profile=profile)
    b = EnclaveGenerator().generate_settlement(profile=profile)
    assert settlement_to_dict(a) == settlement_to_dict(b)


def test_without_a_profile_the_output_is_unchanged():
    system = EnclaveGenerator()
    for stype in SettlementType:
        a = system.generate_settlement(stype, seed=5)
        b = system.generate_settlement(stype, seed=5, profile=None)
        assert settlement_to_dict(a) == settlement_to_dict(b)
        assert a.districts == ([] if stype is not SettlementType.CITY else a.districts)


def test_districts_are_stored_for_every_type():
    system = EnclaveGenerator()
    profile = load_city_profile(PROFILE_DIR / "greenway_wharf.json")
    for stype in SettlementType:
        s = system.generate_settlement(stype, seed=1, profile=profile)
        assert len(s.districts) == len(profile.districts)
        data = settlement_to_dict(s)
        assert data["districts"][0].keys() == {
            "name",
            "population",
            "character",
            "id",
            "type",
            "inhabitants",
        }
        full = settlement_full(s, Language.EN)
        assert "DISTRICTS" in full and profile.districts[0].name in full
        assert "DISTRITOS" in settlement_full(s, Language.ES)
    # rolled districts carry no map data
    city = system.generate_settlement(SettlementType.CITY, seed=1)
    assert city.districts and all(d.id is None and d.inhabitants is None for d in city.districts)


# -- lore ----------------------------------------------------------------------


@pytest.mark.parametrize("stype", list(SettlementType))
def test_lore_reads_well_with_empty_lists_and_map_names(stype, caplog):
    profile = make(temple=0, inn=0, tavern=0, river=False, water=False)
    system = EnclaveGenerator()
    with caplog.at_level(logging.WARNING):
        for seed in range(1, 40):
            s = system.generate_settlement(stype, seed=seed, profile=profile)
            for language in Language:
                lore = s.lore.get(language)
                for line in lore.splitlines():
                    assert not re.match(EMPTY_LABEL, line), (stype, seed, line)
                settlement_full(s, language)
                settlement_summary(s, language)
    assert not [r for r in caplog.records if "missing translation" in r.getMessage()]


def test_map_district_names_are_never_translated(caplog):
    profile = load_city_profile(PROFILE_DIR / "underhill.json")
    system = EnclaveGenerator()
    with caplog.at_level(logging.WARNING):
        s = system.generate_settlement(SettlementType.CITY, profile=profile)
        for language in Language:
            lore = s.lore.get(language)
            full = settlement_full(s, language)
            for d in profile.districts:
                assert d.name in lore and d.name in full
    assert not [r for r in caplog.records if "missing translation" in r.getMessage()]
    assert f"divided into {len(profile.districts)} distinct districts" in s.lore.en
    assert f"se divide en {len(profile.districts)} distritos" in s.lore.es


def test_lore_of_fortification_without_worship_or_provisions():
    profile = make(temple=0, inn=0, tavern=0)
    system = EnclaveGenerator()
    for seed in range(1, 30):
        s = system.generate_settlement(SettlementType.FORTIFICATION, seed=seed, profile=profile)
        assert "spiritual" not in s.lore.en and "espiritual" not in s.lore.es
        if not s.services and not s.shops:
            assert "no services or shops" in s.lore.en
            assert "no cuenta con servicios" in s.lore.es
