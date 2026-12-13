import json

import pytest

from fantasy_lore import CityDetails, EnclaveGenerator, FortificationDetails, SettlementType


@pytest.fixture(scope="module")
def system():
    return EnclaveGenerator()


def test_all_types_registered(system):
    assert {t.name for t in system.generators} == {t.name for t in SettlementType}
    assert len(SettlementType) == 6


@pytest.mark.parametrize("stype", list(SettlementType))
def test_generate_each_type(system, stype):
    s = system.generate_settlement(stype, seed=42)
    assert s.name
    assert s.lore


@pytest.mark.parametrize("stype", list(SettlementType))
def test_deterministic_with_seed(system, stype):
    a = system.generate_settlement(stype, seed=99999)
    b = system.generate_settlement(stype, seed=99999)
    assert a.name == b.name
    assert a.lore == b.lore


def test_type_specific_fields(system):
    city = system.generate_settlement(SettlementType.CITY, seed=42)
    assert isinstance(city.details, CityDetails)
    assert len(city.districts) > 0
    fort = system.generate_settlement(SettlementType.FORTIFICATION, seed=42)
    assert isinstance(fort.details, FortificationDetails)
    assert fort.details.garrison_size
    assert len(system.generate_settlement(SettlementType.TRADING_POST, seed=42).shops) > 0


def test_exports(system):
    s = system.generate_settlement(SettlementType.CITY, seed=42)
    json.loads(system.export_to_json(s))
    assert system.export_to_text(s)
    both = system.export_to_both(s)
    assert "json" in both and "text" in both


def test_batch(system):
    assert len(system.generate_multiple(10, SettlementType.VILLAGE)) == 10


def test_json_shape(system):
    city = json.loads(
        system.export_to_json(system.generate_settlement(SettlementType.CITY, seed=42))
    )
    assert city["settlement_type"] == "city"
    assert set(city["location"]) == {"label", "description"}
    assert city["districts"][0].keys() == {
        "name",
        "population",
        "character",
        "id",
        "type",
        "inhabitants",
    }
    post = json.loads(
        system.export_to_json(system.generate_settlement(SettlementType.TRADING_POST, seed=42))
    )
    assert post["details"] is None
