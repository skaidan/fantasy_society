"""The script that counts the variants of the lore: it must not change what is generated."""

import importlib.util
import sys
from pathlib import Path

from fantasy_lore import dice
from fantasy_lore.enclave import EnclaveGenerator, settlement_to_dict
from fantasy_lore.models import SettlementType

PATH = Path(__file__).resolve().parents[2] / "scripts" / "count_lore_variants.py"
spec = importlib.util.spec_from_file_location("count_lore_variants", PATH)
assert spec and spec.loader
script = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = script
spec.loader.exec_module(script)


def test_tracing_changes_no_number_and_is_undone():
    before = dice.random
    plain = settlement_to_dict(EnclaveGenerator().generate_settlement(SettlementType.CITY, seed=7))
    with script.tracing(script.pool_index()):
        settlement, draws = script.generate_traced(
            EnclaveGenerator(), settlement_type=SettlementType.CITY, seed=7
        )
    assert settlement_to_dict(settlement) == plain
    assert draws and {d.stream for d in draws} >= {"dice", "society", "factions", "hooks"}
    assert dice.random is before and script._Tracing.sink is None


def test_a_run_is_the_same_every_time():
    first = script.report(script.run_mixed(12, 1, list(SettlementType)))
    second = script.report(script.run_mixed(12, 1, list(SettlementType)))
    assert first == second
    assert "## Repetition" in first and "Traits of the people" in first


def test_repetition_counts_the_first_repeat():
    rows = [["a"], ["b"], ["a"], ["c"], ["d"], ["c"]]
    result = script.repetition(rows)
    assert (result.settlements, result.distinct) == (6, 4)
    assert result.within5 == 1.0 and result.median_first == 3.5
    assert script.repetition([["a", "a"]]).median_first == 1.0
    unique = [[str(i)] for i in range(20)]
    assert script.repetition(unique).recycled == 0.0


def test_masking_makes_templates_equal():
    s = EnclaveGenerator().generate_settlement(SettlementType.VILLAGE, seed=3)
    mask = script.Masker(s)
    person = s.society.people[0]
    assert mask(f"{person.name} says that {s.name} has 12 wells.") == "~ says that ~ has # wells."
    assert mask("He keeps her key.") == mask("She keeps his key.")


def test_sections_leave_out_labels():
    text = (
        "Village: X\n\nLOCATION: Coast\n\nCOMMUNITY:\n- Wealth: Poor\n\nPEOPLE:\nA is here. B too."
    )
    assert script.sections_of(text) == {"PEOPLE": ["A is here.", "B too."]}


def test_the_content_option_picks_the_version(capsys):
    reports = {}
    for version in (1, 2, 3):
        assert script.main(["--count", "12", "--content", str(version)]) == 0
        reports[version] = capsys.readouterr().out
    assert len({reports[1], reports[2], reports[3]}) == 3
    assert "society_traits.TRAITS | 1293 | 1293" in reports[3]
    assert "society_traits.TRAITS | 1293" in reports[2]  # the inventory lists every option
    assert "society_traits.TRAITS | 1293" in reports[1]
    assert script.main(["--count", "12", "--content", "1"]) == 0
    assert capsys.readouterr().out == reports[1]
