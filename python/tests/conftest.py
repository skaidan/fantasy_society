"""Fixtures shared by the tests (the helpers are in ``support.py``)."""

import pytest
from support import SYSTEM, changed_in_cache

from fantasy_lore import EnclaveGenerator


@pytest.fixture(scope="session")
def system() -> EnclaveGenerator:
    return SYSTEM


@pytest.fixture(scope="session", autouse=True)
def _shared_settlements_stay_untouched():
    """The settlements of ``support.generate`` are shared: fail if a test changed one."""
    yield
    assert changed_in_cache() == [], "a test changed a settlement of the shared cache (use fresh)"
