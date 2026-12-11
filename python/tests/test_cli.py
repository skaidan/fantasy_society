import pytest

from fantasy_lore import SettlementType
from fantasy_lore.enclave_cli import EnclaveCLI


@pytest.fixture
def cli():
    return EnclaveCLI()


def test_display_fortification(cli, capsys):
    s = cli.system.generate_settlement(SettlementType.FORTIFICATION, seed=6578)
    cli.last_settlement = s
    cli.display_settlement(s, show_full=True)
    assert s.name in capsys.readouterr().out


def test_batch_fortifications(cli):
    batch = cli.system.generate_multiple(3, SettlementType.FORTIFICATION)
    assert len(batch) == 3
    for s in batch:
        assert s.garrison_size
        assert s.purpose


@pytest.mark.parametrize("stype", list(SettlementType))
def test_all_types_display(cli, stype, capsys):
    s = cli.system.generate_settlement(stype, seed=42)
    cli.display_settlement(s, show_full=False)
    assert capsys.readouterr().out


@pytest.mark.parametrize("seed", [6578, 1234, 999])
def test_fortification_seeds(cli, seed):
    f = cli.system.generate_settlement(SettlementType.FORTIFICATION, seed=seed)
    assert f.name and f.lore
