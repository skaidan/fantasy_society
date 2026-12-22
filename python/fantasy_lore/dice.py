"""Dice rolling with optional seeding for reproducible generation."""

import hashlib
import random
from collections.abc import Sequence
from typing import Any

from .content import top, visible


def seed_from_text(text: str) -> int:
    """Derive a stable seed (0-999999) from text; unlike hash(), identical across runs."""
    return int(hashlib.sha256(text.encode()).hexdigest(), 16) % 1000000


def derived_rng(seed: int, part: str) -> random.Random:
    """A generator of its own for one part of a settlement ("names", "places", ...).

    It is seeded with the whole SHA-256 of ``f"{seed}:{part}"``, so distinct seeds never share a
    stream through ``seed_from_text``'s 1,000,000 values, and it never touches the dice.
    """
    return random.Random(int(hashlib.sha256(f"{seed}:{part}".encode()).hexdigest(), 16))


class DiceRoller:
    """Handles all dice rolling with optional seeding for reproducibility"""

    def __init__(self, seed: int | None = None):
        if seed is not None:
            self.seed = seed
        else:
            self.seed = random.randint(0, 1000000)
        # Private generator: never touches the global random state
        self.rng = random.Random(self.seed)

    def roll(self, dice_type: int, modifier: int = 0) -> int:
        """Roll a single die with optional modifier"""
        result = self.rng.randint(1, dice_type)
        return max(1, result + modifier)  # Ensure never below 1

    def roll_multiple(self, count: int, dice_type: int, modifier: int = 0) -> int:
        """Roll multiple dice and sum results"""
        total = sum(self.rng.randint(1, dice_type) for _ in range(count))
        return max(1, total + modifier)

    def sample(self, pool: Sequence[Any], count: int) -> list[Any]:
        """``count`` different options of ``pool`` (at most what the content version may use)."""
        options = visible(pool)
        return self.rng.sample(options, min(count, len(options)))

    def roll_on(self, table: list[tuple[int, Any]], modifier: int = 0) -> Any:
        """Roll the die of a table (its top roll, for the content version in use) and read it.

        The die is as large as the options the version may use: a later version that appends a
        row with a higher top roll rolls a larger die, and an earlier one rolls the same die as
        before the row existed.
        """
        return self.select_from_table(table, self.roll(top(table), modifier))

    def select_from_table(self, table: list[tuple[int, Any]], roll: int) -> Any:
        """Select from a lookup table based on roll result"""
        rows = visible(table)
        for threshold, value in sorted(rows, key=lambda x: x[0]):
            if roll <= threshold:
                return value
        return rows[-1][1]  # Return last if roll exceeds all
