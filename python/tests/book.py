"""The source book is not in the repository: tests that read it run only with a local copy."""

import pytest

from fantasy_lore.paths import enclaves_md

needs_book = pytest.mark.skipif(
    not enclaves_md().is_file(),
    reason="data/enclaves.md (the source book) is not distributed; put your own copy there",
)
