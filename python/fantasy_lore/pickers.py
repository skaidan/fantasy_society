"""Seeded pickers with no random stream, shared by the lore."""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from typing import Any, TypeVar

T = TypeVar("T")


def settlement_key(settlement: Any) -> str:
    """What tells the choices of one settlement from another: its seed and its name."""
    return f"{settlement.seed}/{settlement.name}"


def framed_order(options: Sequence[T], key: str) -> list[T]:
    """The options in the order that ``framed`` walks them: sorted by a stable hash of ``key`` and
    of each option's place in the list, so each settlement and each slot has an order of its own."""
    ranked = sorted(
        range(len(options)),
        key=lambda i: hashlib.sha256(f"{key}:{i}".encode()).digest(),
    )
    return [options[i] for i in ranked]


def framed(options: Sequence[T], number: int, key: str) -> T:
    """The ``number``-th frame of the order of the slot ``key``, so the first person of every
    settlement does not open the same way. Neighbours never repeat until the list is used up."""
    order = framed_order(options, key)
    return order[number % len(order)]


def stable_pick(options: Sequence[T], key: str) -> T:
    """One of ``options`` by a stable hash of ``key`` (never Python's ``hash()``, no random
    stream)."""
    digest = hashlib.sha256(key.encode()).digest()
    return options[int.from_bytes(digest[:8], "big") % len(options)]


def top(options: Sequence[Any]) -> int:
    """The size of the die for a table of ``(top roll, value)`` rows."""
    return int(max(row[0] for row in options))
