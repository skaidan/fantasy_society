"""Seed-based golden-file snapshot tests for settlement generation.

Regenerate goldens with: UPDATE_SNAPSHOTS=1 python -m pytest tests/test_snapshots.py
"""

from pathlib import Path

import pytest
from support import (
    GOLDEN_CASES,
    GOLDEN_IDS,
    check_golden,
    lf,
    updating,
    write_golden,
)

from fantasy_lore import EnclaveGenerator, SettlementType

SNAPSHOT_DIR = Path(__file__).parent / "snapshots"


def _generate(stype: SettlementType, seed: int) -> str:
    system = EnclaveGenerator()
    settlement = system.generate_settlement(stype, seed=seed)
    return system.export_to_json(settlement)


@pytest.mark.parametrize(("stype", "seed"), GOLDEN_CASES, ids=GOLDEN_IDS)
def test_settlement_snapshot(stype: SettlementType, seed: int) -> None:
    first = lf(_generate(stype, seed))
    second = lf(_generate(stype, seed))
    assert first == second, "Generation is not deterministic for this seed"

    path = SNAPSHOT_DIR / f"{stype.name.lower()}_{seed}.json"
    check_golden(
        path,
        first,
        message=(
            f"Output for {stype.name} seed={seed} differs from {path.name}. "
            "If the change is intentional, regenerate with UPDATE_SNAPSHOTS=1."
        ),
    )


COHERENT_CASES = [(SettlementType.VILLAGE, 29), (SettlementType.TRADING_POST, 2)]


@pytest.mark.parametrize(
    ("stype", "seed"), COHERENT_CASES, ids=[f"{s.name.lower()}_{n}" for s, n in COHERENT_CASES]
)
def test_coherent_settlement_snapshot(stype: SettlementType, seed: int) -> None:
    """The settlements of ``--coherent``: the same seeds as above would differ in a few fields."""
    system = EnclaveGenerator()
    text = lf(system.export_to_json(system.generate_settlement(stype, seed=seed, coherent=True)))
    path = SNAPSHOT_DIR / "coherent" / f"{stype.name.lower()}_{seed}.json"
    if updating():
        write_golden(path, text)
        return
    check_golden(path, text)
    plain = system.export_to_json(system.generate_settlement(stype, seed=seed))
    assert text != lf(plain), "the chosen seed no longer shows a rule at work"
