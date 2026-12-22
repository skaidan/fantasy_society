"""Golden files of content version 2: the full sheet of a few settlements, in both languages.

The goldens of version 1 (every other golden of the suite) were written before version 2 existed
and are generated with content 1, so that they prove version 1 does not move. These cover what
version 2 adds (the people's traits, wants and secrets). Rewrite them on purpose with
UPDATE_SNAPSHOTS=1.
"""

from pathlib import Path

import pytest
from support import SYSTEM, check_golden

from fantasy_lore import SettlementType
from fantasy_lore.formatting import settlement_full
from fantasy_lore.i18n import Language

GOLDEN_DIR = Path(__file__).parent / "snapshots" / "content2"
CASES = [
    (SettlementType.VILLA, 19773),
    (SettlementType.CITY, 85320),
    (SettlementType.TRADING_POST, 9495),
    (SettlementType.CAPITAL, 7),
]


@pytest.mark.parametrize("language", list(Language))
@pytest.mark.parametrize(("stype", "seed"), CASES)
def test_content_two_goldens(stype, seed, language):
    settlement = SYSTEM.generate_settlement(stype, seed=seed, content=2)
    assert settlement.content == 2
    suffix = "" if language is Language.EN else ".es"
    check_golden(
        GOLDEN_DIR / f"{stype.value}_{seed}{suffix}.txt", settlement_full(settlement, language)
    )
