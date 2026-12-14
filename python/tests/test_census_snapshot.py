"""Golden files of the full report of a village with its census (seed 42, both languages).

Regenerate on purpose with: UPDATE_SNAPSHOTS=1 python -m pytest tests/test_census_snapshot.py
"""

import os
from pathlib import Path

import pytest

from fantasy_lore import EnclaveGenerator, SettlementType
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language

TEXT_DIR = Path(__file__).parent / "snapshots" / "text"


@pytest.mark.parametrize(
    ("language", "name"),
    [(Language.EN, "village_42.census.full.txt"), (Language.ES, "village_42.census.full.es.txt")],
)
def test_the_census_report_matches_its_golden(language, name):
    s = EnclaveGenerator().generate_settlement(SettlementType.VILLAGE, seed=42, census=True)
    text = settlement_full(s, language)
    path = TEXT_DIR / name
    if os.environ.get("UPDATE_SNAPSHOTS") == "1":
        path.write_text(text, encoding="utf-8", newline="\n")
    assert text == path.read_text(encoding="utf-8").replace("\r\n", "\n")
