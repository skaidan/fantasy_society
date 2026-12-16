"""Seed-based golden-file snapshot tests for settlement generation.

Regenerate goldens with: UPDATE_SNAPSHOTS=1 python -m pytest tests/test_snapshots.py
"""

import os
from pathlib import Path

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType

SNAPSHOT_DIR = Path(__file__).parent / "snapshots"
SEEDS = [1, 42, 6578]
CASES = [(stype, seed) for stype in SettlementType for seed in SEEDS]


def _normalize(text: str) -> str:
    return text.replace("\r\n", "\n")


def _generate(stype: SettlementType, seed: int) -> str:
    system = EnclaveGenerator()
    settlement = system.generate_settlement(stype, seed=seed)
    return system.export_to_json(settlement)


@pytest.mark.parametrize(("stype", "seed"), CASES, ids=[f"{s.name.lower()}_{n}" for s, n in CASES])
def test_settlement_snapshot(stype: SettlementType, seed: int) -> None:
    first = _normalize(_generate(stype, seed))
    second = _normalize(_generate(stype, seed))
    assert first == second, "Generation is not deterministic for this seed"

    path = SNAPSHOT_DIR / f"{stype.name.lower()}_{seed}.json"
    if os.environ.get("UPDATE_SNAPSHOTS") == "1":
        SNAPSHOT_DIR.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(first)
        return

    if not path.exists():
        pytest.fail(
            f"Snapshot {path.name} is missing. Create it by running: "
            "UPDATE_SNAPSHOTS=1 python -m pytest tests/test_snapshots.py"
        )
    expected = _normalize(path.read_text(encoding="utf-8"))
    assert first == expected, (
        f"Output for {stype.name} seed={seed} differs from {path.name}. "
        "If the change is intentional, regenerate with UPDATE_SNAPSHOTS=1."
    )


COHERENT_CASES = [(SettlementType.VILLAGE, 29), (SettlementType.TRADING_POST, 2)]


@pytest.mark.parametrize(
    ("stype", "seed"), COHERENT_CASES, ids=[f"{s.name.lower()}_{n}" for s, n in COHERENT_CASES]
)
def test_coherent_settlement_snapshot(stype: SettlementType, seed: int) -> None:
    """The settlements of ``--coherent``: the same seeds as above would differ in a few fields."""
    system = EnclaveGenerator()
    text = _normalize(
        system.export_to_json(system.generate_settlement(stype, seed=seed, coherent=True))
    )
    path = SNAPSHOT_DIR / "coherent" / f"{stype.name.lower()}_{seed}.json"
    if os.environ.get("UPDATE_SNAPSHOTS") == "1":
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)
        return
    assert path.exists(), f"Snapshot {path.name} is missing: UPDATE_SNAPSHOTS=1 regenerates it"
    assert text == _normalize(path.read_text(encoding="utf-8"))
    plain = system.export_to_json(system.generate_settlement(stype, seed=seed))
    assert text != _normalize(plain), "the chosen seed no longer shows a rule at work"
