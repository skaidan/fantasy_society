import random

from fantasy_lore.autobuild_system import EnclavAutobuildSystem, SettlementType


def test_generation_does_not_alter_global_random_state():
    system = EnclavAutobuildSystem()
    random.seed(1234)
    before = random.getstate()
    for stype in SettlementType:
        system.generate_settlement(stype, seed=7)
    assert random.getstate() == before
