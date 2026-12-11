import json

import pytest

from fantasy_lore import EnclavAutobuildSystem, SettlementType


@pytest.fixture(scope="module")
def system():
    return EnclavAutobuildSystem()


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
    assert len(system.generate_settlement(SettlementType.CITY, seed=42).districts) > 0
    assert hasattr(
        system.generate_settlement(SettlementType.FORTIFICATION, seed=42), "garrison_size"
    )
    assert len(system.generate_settlement(SettlementType.TRADING_POST, seed=42).shops) > 0


def test_exports(system):
    s = system.generate_settlement(SettlementType.CITY, seed=42)
    json.loads(system.export_to_json(s))
    assert system.export_to_text(s)
    both = system.export_to_both(s)
    assert "json" in both and "text" in both


def test_batch(system):
    assert len(system.generate_multiple(10, SettlementType.VILLAGE)) == 10
