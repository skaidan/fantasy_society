import random

from fantasy_lore.autobuild_system import EnclavAutobuildSystem, SettlementType, seed_from_text


def test_generation_does_not_alter_global_random_state():
    system = EnclavAutobuildSystem()
    random.seed(1234)
    before = random.getstate()
    for stype in SettlementType:
        system.generate_settlement(stype, seed=7)
    assert random.getstate() == before


def test_generate_multiple_with_seed_is_reproducible_and_varied():
    system = EnclavAutobuildSystem()
    a = system.generate_multiple(3, SettlementType.VILLAGE, seed=100)
    b = system.generate_multiple(3, SettlementType.VILLAGE, seed=100)
    assert [s.seed for s in a] == [100, 101, 102]
    assert [system.export_to_json(s) for s in a] == [system.export_to_json(s) for s in b]
    assert len({system.export_to_json(s) for s in a}) == 3


def test_seed_from_text_is_stable():
    assert seed_from_text("dragon") == 925260


def test_generate_multiple_without_type_is_reproducible_with_seed():
    system = EnclavAutobuildSystem()
    random.seed(1)
    a = system.generate_multiple(8, None, seed=1)
    random.seed(999)
    b = system.generate_multiple(8, None, seed=1)
    assert [s.settlement_type for s in a] == [s.settlement_type for s in b]
    assert [s.name for s in a] == [s.name for s in b]
