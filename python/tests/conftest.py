"""Fixtures shared by the tests (the helpers are in ``support.py``)."""

import pytest
from support import SYSTEM, changed_in_cache

from fantasy_lore import EnclaveGenerator, content


@pytest.fixture(scope="session")
def system() -> EnclaveGenerator:
    return SYSTEM


@pytest.fixture(scope="session", autouse=True)
def _shared_settlements_stay_untouched():
    """The settlements of ``support.generate`` are shared: fail if a test changed one."""
    yield
    assert changed_in_cache() == [], "a test changed a settlement of the shared cache (use fresh)"


# The goldens that were written before content version 2 stay as they are: they are the proof that
# version 1 does not move. These modules run with content 1 (the goldens of version 2 are in
# ``test_content_goldens.py``).
CONTENT_ONE_MODULES = {
    "test_census_snapshot",
    "test_city_profile",
    "test_export",
    "test_snapshots",
    "test_text_snapshots",
    "test_world",
    "test_world_sheet",
}


@pytest.fixture(autouse=True)
def _goldens_use_content_one(request):
    if request.module.__name__.rpartition(".")[2] in CONTENT_ONE_MODULES:
        with content.using_content(1):
            yield
    else:
        yield
