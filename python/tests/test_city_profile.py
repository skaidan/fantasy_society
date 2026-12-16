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
    broken("district buildings list", lambda d: d["districts"][0].update(buildings=[]))
    broken(
        "district buildings unknown", lambda d: d["districts"][0].update(buildings={"castle": 1})
    )
    broken("district buildings zero", lambda d: d["districts"][0].update(buildings={"temple": 0}))
    broken("district buildings negative", lambda d: d["districts"][0].update(buildings={"inn": -2}))
    broken("district buildings float", lambda d: d["districts"][0].update(buildings={"inn": 1.5}))
    broken("district buildings bool", lambda d: d["districts"][0].update(buildings={"inn": True}))
    broken("district buildings string", lambda d: d["districts"][0].update(buildings={"inn": "2"}))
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
        lambda d: d["districts"][0].update(buildings={}),
        lambda d: d["districts"][0].pop("buildings", None),  # profiles from before the field
        lambda d: d["districts"][0].update(buildings={"inn": 2.0, "temple": 1}),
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
        "districts[0].buildings.inn": lambda d: d["districts"][0].update(buildings={"inn": 0}),
        "districts[0].buildings.castle: unknown field": lambda d: d["districts"][0].update(
            buildings={"castle": 1}
        ),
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
CONSTRAINED = {
    "name",
    "location",
    "worship_places",
    "services",
    "shops",
    "districts",
    "notable_places",
    "hooks",
    "society",
    "lore",
    # phase 6: what the rest of the map decides (see test_map_rules.py)
    "map",
    "leadership",
    "law_enforcement",
}
# The parts of ``details`` that the map constrains
MAP_DETAILS = ("support_features", "landmarks", "government_buildings", "military_features")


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
                if key == "details" and free[key]:
                    # a fortification loses its chapel when the map has no temple, and the
                    # landmarks and buildings follow the map
                    rest = {k: v for k, v in free[key].items() if k not in MAP_DETAILS}
                    assert {k: v for k, v in mapped[key].items() if k not in MAP_DETAILS} == rest
                elif key not in CONSTRAINED:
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
            "buildings",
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


# -- review fixes ----------------------------------------------------------------


def test_a_map_without_districts_keeps_the_rolled_ones():
    system = EnclaveGenerator()
    free = system.generate_settlement(SettlementType.CITY, seed=3)
    mapped = system.generate_settlement(SettlementType.CITY, seed=3, profile=make(districts=[]))
    assert mapped.districts == free.districts and free.districts
    assert f"divided into {len(free.districts)} distinct districts" in mapped.lore.en
    villa = system.generate_settlement(SettlementType.VILLA, seed=3, profile=make(districts=[]))
    assert villa.districts == []


def test_a_fortification_without_temples_has_no_chapel():
    system = EnclaveGenerator()
    seen_chapel = False
    for seed in range(1, 80):
        free = system.generate_settlement(SettlementType.FORTIFICATION, seed=seed)
        s = system.generate_settlement(
            SettlementType.FORTIFICATION, seed=seed, profile=make(temple=0)
        )
        kept = system.generate_settlement(
            SettlementType.FORTIFICATION, seed=seed, profile=make(temple=2)
        )
        assert "Chapel" not in s.details.support_features
        assert s.details.support_features == [
            f for f in free.details.support_features if f != "Chapel"
        ]
        assert kept.details.support_features == free.details.support_features
        seen_chapel |= "Chapel" in free.details.support_features
        assert "chapel" not in s.lore.en.lower() and "capilla" not in s.lore.es.lower()
    assert seen_chapel


def test_fortification_lore_with_no_support_features():
    system = EnclaveGenerator()
    s = system.generate_settlement(SettlementType.FORTIFICATION, seed=1, profile=make(temple=0))
    s.details.support_features = []
    from fantasy_lore.dice import DiceRoller
    from fantasy_lore.generators import GENERATORS

    generator = GENERATORS[SettlementType.FORTIFICATION](DiceRoller(seed=1))
    generator.settlement, generator.details = s, s.details
    en, es = generator._lore_en(), generator._lore_es()
    assert "for defensive operations.\n" in en and "supplemented" not in en
    assert "defensivas.\n" in es and "además de" not in es


def test_the_script_check_reports_every_failure():
    import importlib.util

    path = Path(__file__).resolve().parents[2] / "scripts" / "check_profile_integration.py"
    spec = importlib.util.spec_from_file_location("check_profile_integration", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)

    profile = raw()
    settlement = settlement_to_dict(
        EnclaveGenerator().generate_settlement(profile=parse_city_profile(profile))
    )
    assert module.check(profile, settlement) == []

    def broken(**changes):
        data = copy.deepcopy(settlement)
        data.update(changes)
        return module.check(profile, data)

    assert any("name" in p for p in broken(name="Other"))
    assert any("district names" in p for p in broken(districts=[]))
    assert any(
        "district ids" in p
        for p in broken(districts=[{**d, "id": "x"} for d in settlement["districts"]])
    )
    assert any("worship" in p for p in broken(worship_places=["Shrine"] * 13))
    no_inn = copy.deepcopy(profile)
    no_inn["buildings"].pop("inn")
    for item in ("Inn", "Grand Inns", "Lodging"):
        data = {**settlement, "services": [item]}
        assert any("inn" in p for p in module.check(no_inn, data)), item
    no_tavern = copy.deepcopy(profile)
    no_tavern["buildings"].pop("tavern")
    assert any("tavern" in p for p in module.check(no_tavern, {**settlement, "shops": ["Tavern"]}))
    assert any("location" in p for p in broken(location={"label": "Desert", "description": ""}))
    dry = copy.deepcopy(profile)
    dry["features"].update(river=False, water=False)
    assert any("location" in p for p in module.check(dry, settlement))
    assert any("empty lore" in p for p in broken(lore={"en": "", "es": "x"}))


# -- goldens ---------------------------------------------------------------------

GOLDEN_DIR = Path(__file__).parent / "snapshots" / "profile"


def test_underhill_profile_goldens():
    import os

    system = EnclaveGenerator()
    s = system.generate_settlement(profile=load_city_profile(PROFILE_DIR / "underhill.json"))
    outputs = {
        "underhill.json": system.export_to_json(s),
        "underhill.full.txt": settlement_full(s, Language.EN),
        "underhill.full.es.txt": settlement_full(s, Language.ES),
    }
    for name, text in outputs.items():
        text = text.replace("\r\n", "\n")
        path = GOLDEN_DIR / name
        if os.environ.get("UPDATE_SNAPSHOTS") == "1":
            GOLDEN_DIR.mkdir(parents=True, exist_ok=True)
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            continue
        assert path.exists(), f"{name} is missing; run with UPDATE_SNAPSHOTS=1"
        assert text == path.read_text(encoding="utf-8").replace("\r\n", "\n"), name


@pytest.mark.parametrize("name", NAMES)
def test_district_counts_are_read_and_never_exceed_the_total(name):
    profile = parse_city_profile(raw(name))
    assert any(d.buildings for d in profile.districts)
    for kind, total in profile.buildings.items():
        assert sum(d.count(kind) for d in profile.districts) <= total
    assert all(set(d.buildings) <= set(profile.buildings) for d in profile.districts)


def test_a_profile_without_district_counts_reads_as_zero():
    data = raw()
    for district in data["districts"]:
        district.pop("buildings", None)
    profile = parse_city_profile(data)
    assert all(d.buildings == {} and d.count("temple") == 0 for d in profile.districts)


def test_the_profile_can_come_from_standard_input(monkeypatch, capsys):
    """`fantasy-city profile ... | fantasy-lore generate --profile -` gives what the file gives."""
    import io

    from fantasy_lore.cli import main

    path = PROFILE_DIR / "underhill.json"
    assert main(["generate", "--profile", str(path), "-f", "json"]) == 0
    from_file = capsys.readouterr().out
    stdin = io.TextIOWrapper(io.BytesIO(path.read_bytes()), encoding="utf-8")
    monkeypatch.setattr("sys.stdin", stdin)
    assert main(["generate", "--profile", "-", "-f", "json"]) == 0
    assert capsys.readouterr().out == from_file


def test_a_broken_profile_on_standard_input_is_named(monkeypatch, capsys):
    import io

    from fantasy_lore.cli import main

    monkeypatch.setattr("sys.stdin", io.TextIOWrapper(io.BytesIO(b"{not json"), encoding="utf-8"))
    assert main(["generate", "--profile", "-"]) == 1
    assert "standard input" in capsys.readouterr().err


# -- the optional source (a watabou URL) -----------------------------------------------

SOURCE_URL = (
    "https://watabou.github.io/city-generator/?name=Underhill&population=1200&size=26&seed=7"
)
SOURCE = {"url": SOURCE_URL, "generator": "mfcg", "version": "0.11.5"}


def with_source(source) -> dict:
    data = raw()
    data["source"] = source
    return data


def test_a_profile_without_source_has_none():
    assert parse_city_profile(raw()).source is None


def test_a_profile_keeps_its_source():
    profile = parse_city_profile(with_source(SOURCE))
    assert profile.source is not None
    assert (profile.source.url, profile.source.generator, profile.source.version) == (
        SOURCE_URL,
        "mfcg",
        "0.11.5",
    )


SOURCE_CASES = [
    ("valid", SOURCE, True),
    (
        "index.html",
        {**SOURCE, "url": "https://watabou.github.io/city-generator/index.html?seed=1"},
        True,
    ),
    ("no query", {**SOURCE, "url": "https://watabou.github.io/city-generator/"}, True),
    ("http", {**SOURCE, "url": SOURCE_URL.replace("https", "http")}, False),
    ("other host", {**SOURCE, "url": "https://evil.example/city-generator/?seed=1"}, False),
    (
        "host suffix",
        {**SOURCE, "url": "https://watabou.github.io.evil.example/city-generator/"},
        False,
    ),
    (
        "userinfo",
        {**SOURCE, "url": "https://x@watabou.github.io/city-generator/"},
        False,
    ),
    ("other path", {**SOURCE, "url": "https://watabou.github.io/other/?seed=1"}, False),
    ("fragment", {**SOURCE, "url": SOURCE_URL + "#x"}, False),
    ("space", {**SOURCE, "url": SOURCE_URL + " x"}, False),
    ("angle bracket", {**SOURCE, "url": SOURCE_URL + "<b>"}, False),
    ("quote", {**SOURCE, "url": SOURCE_URL + '"'}, False),
    ("no url", {"generator": "mfcg", "version": "1"}, False),
    ("no generator", {"url": SOURCE_URL, "version": "1"}, False),
    ("no version", {"url": SOURCE_URL, "generator": "mfcg"}, False),
    ("empty generator", {**SOURCE, "generator": ""}, False),
    ("empty version", {**SOURCE, "version": ""}, False),
    ("version number", {**SOURCE, "version": 1}, False),
    ("extra key", {**SOURCE, "note": "x"}, False),
    ("not an object", "https://watabou.github.io/city-generator/", False),
    ("null", None, False),
]


@pytest.mark.parametrize(
    ("label", "source", "valid"), SOURCE_CASES, ids=[c[0] for c in SOURCE_CASES]
)
def test_source_gets_the_same_verdict_as_the_schema(label, source, valid):
    data = with_source(source)
    assert _schema_accepts(data) is valid, f"schema: {label}"
    assert _python_accepts(data) is valid, f"python: {label}"


def test_source_errors_name_the_field():
    with pytest.raises(ProfileError, match="source.url"):
        parse_city_profile(
            with_source({**SOURCE, "url": "http://watabou.github.io/city-generator/"})
        )
    with pytest.raises(ProfileError, match="source.version"):
        parse_city_profile(with_source({**SOURCE, "version": ""}))


def _settlement(source):
    data = raw() if source is None else with_source(source)
    return EnclaveGenerator().generate_settlement(profile=parse_city_profile(data))


def test_the_settlement_json_has_the_source_only_when_there_is_one():
    plain = json.loads(settlement_to_dict_json(_settlement(None)))
    assert "source" not in plain["map"]
    with_url = json.loads(settlement_to_dict_json(_settlement(SOURCE)))
    assert with_url["map"]["source"] == SOURCE


def settlement_to_dict_json(settlement) -> str:
    return EnclaveGenerator().export_to_json(settlement)


def test_the_source_changes_nothing_but_its_own_line():
    """Same profile, with and without source: the settlement is the same except map.source."""
    plain = json.loads(settlement_to_dict_json(_settlement(None)))
    with_url = json.loads(settlement_to_dict_json(_settlement(SOURCE)))
    del with_url["map"]["source"]
    assert plain == with_url


def test_the_full_report_shows_the_source_in_both_languages():
    s = _settlement(SOURCE)
    assert f"Source: {SOURCE_URL}" in settlement_full(s, Language.EN)
    assert f"Fuente: {SOURCE_URL}" in settlement_full(s, Language.ES)
    plain = _settlement(None)
    assert "Source:" not in settlement_full(plain, Language.EN)
    assert "Fuente:" not in settlement_full(plain, Language.ES)


def test_markdown_and_html_show_the_source():
    from fantasy_lore.export import settlement_markdown, settlements_html

    s = _settlement(SOURCE)
    markdown = settlement_markdown(s)
    assert f"**Source:** <{SOURCE_URL}>" in markdown
    assert f"**Fuente:** <{SOURCE_URL}>" in markdown
    page = settlements_html([s])
    escaped = SOURCE_URL.replace("&", "&amp;")
    assert f'<a href="{escaped}" rel="noopener noreferrer">{escaped}</a>' in page
    assert "<dt>Source</dt>" in page
    assert "<dt>Fuente</dt>" in page
    plain = _settlement(None)
    assert "**Source:**" not in settlement_markdown(plain)
    assert 'rel="noopener noreferrer"' not in settlements_html([plain])


def test_the_source_url_is_escaped_in_html():
    from fantasy_lore.export import settlements_html

    url = "https://watabou.github.io/city-generator/?name=A&seed=1&size=9"
    page = settlements_html([_settlement({**SOURCE, "url": url})])
    assert "name=A&amp;seed=1&amp;size=9" in page
    assert "name=A&seed=1" not in page


SOURCE_GOLDEN_DIR = Path(__file__).parent / "snapshots" / "profile"


def test_underhill_with_source_goldens():
    import os

    from fantasy_lore.export import settlement_markdown, settlements_html

    system = EnclaveGenerator()
    s = system.generate_settlement(profile=parse_city_profile(with_source(SOURCE)))
    outputs = {
        "underhill_source.json": system.export_to_json(s),
        "underhill_source.full.txt": settlement_full(s, Language.EN),
        "underhill_source.full.es.txt": settlement_full(s, Language.ES),
        "underhill_source.md": settlement_markdown(s),
        "underhill_source.html": settlements_html([s]),
    }
    for name, text in outputs.items():
        text = text.replace("\r\n", "\n")
        path = SOURCE_GOLDEN_DIR / name
        if os.environ.get("UPDATE_SNAPSHOTS") == "1":
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            continue
        assert path.exists(), f"{name} is missing; run with UPDATE_SNAPSHOTS=1"
        assert text == path.read_text(encoding="utf-8").replace("\r\n", "\n"), name


# -- map-less profiles: a burg of an Azgaar world that has no city map --------------------------

MAPLESS = {
    "profileVersion": 1,
    "name": "Ad Traiectum",
    "seed": 1234567890013,
    "population": 2744,
    "features": {"walls": False, "river": False, "water": True},
    "buildings": {"temple": 1},
    "districts": [],
}


def test_a_mapless_profile_loads_and_has_no_source():
    profile = parse_city_profile(MAPLESS)
    assert profile.districts == ()
    assert profile.source is None
    assert profile.name == "Ad Traiectum"
    assert profile.population == 2744
    assert profile.features.water is True
    assert _schema_accepts(MAPLESS)


def test_a_mapless_profile_generates_in_both_languages():
    system = EnclaveGenerator()
    s = system.generate_settlement(profile=parse_city_profile(MAPLESS))
    assert s.name == "Ad Traiectum"
    for language in (Language.EN, Language.ES):
        assert "Ad Traiectum" in settlement_full(s, language)
    again = EnclaveGenerator().generate_settlement(profile=parse_city_profile(MAPLESS))
    assert settlement_to_dict(again) == settlement_to_dict(s)


def test_mapless_profiles_without_buildings_are_valid_too():
    data = copy.deepcopy(MAPLESS)
    data["buildings"] = {}
    assert _schema_accepts(data)
    parse_city_profile(data)


def test_ad_traiectum_mapless_goldens():
    import os

    from fantasy_lore.export import settlement_markdown, settlements_html

    system = EnclaveGenerator()
    s = system.generate_settlement(profile=parse_city_profile(MAPLESS))
    outputs = {
        "mapless.json": system.export_to_json(s),
        "mapless.full.txt": settlement_full(s, Language.EN),
        "mapless.full.es.txt": settlement_full(s, Language.ES),
        "mapless.md": settlement_markdown(s),
        "mapless.html": settlements_html([s]),
    }
    for name, text in outputs.items():
        text = text.replace("\r\n", "\n")
        path = SOURCE_GOLDEN_DIR / name
        if os.environ.get("UPDATE_SNAPSHOTS") == "1":
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(text)
            continue
        assert path.exists(), f"{name} is missing; run with UPDATE_SNAPSHOTS=1"
        assert text == path.read_text(encoding="utf-8").replace("\r\n", "\n"), name
