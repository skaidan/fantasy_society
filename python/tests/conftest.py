"""Fixtures shared by the tests (the helpers are in ``support.py``)."""

import os
import zlib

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


@pytest.fixture
def first_wording(monkeypatch):
    """The first of the wordings of every sentence that has several (``stable_pick``), for the
    tests of what a sentence says."""
    for module in ("world.wordings", "prose.variants"):
        monkeypatch.setattr(f"fantasy_lore.{module}.stable_pick", lambda options, key: options[0])


# The modules that choose by ``pickers.settlement_key``
CHOSEN_BY_NAME = (
    "factions.lore",
    "festivals.build",
    "generators.base",
    "generators.city",
    "legends.build",
    "maps.lore",
    "trade.prices",
    "prose.variants",
    "society.build",
    "society.census",
    "society.lore",
    "world.lore",
    "world.sheet_lore",
)


@pytest.fixture
def choices_by_seed(monkeypatch):
    """What is chosen by a hash of the seed and the name is chosen by the seed alone, for the
    tests that change the name."""
    for module in CHOSEN_BY_NAME:
        monkeypatch.setattr(f"fantasy_lore.{module}.settlement_key", lambda s: str(s.seed))


def _shard_of(nodeid: str, total: int) -> int:
    """The shard (1..total) of a test: a stable hash of its node id, the same on every machine."""
    return zlib.crc32(nodeid.encode("utf-8")) % total + 1


def pytest_collection_modifyitems(config, items):
    """``FANTASY_SHARD=k/N`` keeps only the tests of shard k of N (CI runs one shard per job).

    Without the variable every test runs. Every worker of ``pytest -n`` applies the same rule to
    the same collection, so they agree.
    """
    spec = os.environ.get("FANTASY_SHARD")
    if not spec:
        return
    index, _, total = spec.partition("/")
    index, total = int(index), int(total)
    if not 1 <= index <= total:
        raise pytest.UsageError(f"FANTASY_SHARD={spec!r}: expected k/N with 1 <= k <= N")
    kept = [item for item in items if _shard_of(item.nodeid, total) == index]
    dropped = [item for item in items if _shard_of(item.nodeid, total) != index]
    if dropped:
        config.hook.pytest_deselected(items=dropped)
    items[:] = kept
