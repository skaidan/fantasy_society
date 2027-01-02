"""Blocks of lines (``English || Spanish``) and how one is chosen and filled.

A line may have ``{name}``-style slots and ``{masculine|feminine}`` marks, which agree with the
subject of the line. No line is used twice in one settlement.
"""

import random
from collections.abc import Mapping
from functools import cache
from typing import Any

from ..i18n import LocalizedText, contract_es, euphony_es, upper_first
from ..society.build import agree

Pair = tuple[str, str]


@cache
def pairs(block: str) -> tuple[Pair, ...]:
    found = []
    for line in block.strip().splitlines():
        en, es = (part.strip() for part in line.split(" || "))
        found.append((en, es))
    return tuple(found)


def fill(pair: Pair, slots: Mapping[str, Any] | None = None, gender: str = "m") -> LocalizedText:
    slots = slots or {}
    texts = []
    for i, template in enumerate(pair):
        values = {
            key: value if isinstance(value, str) else (value.en if i == 0 else value.es)
            for key, value in slots.items()
        }
        texts.append(agree(template, gender).format(**values))
    en, es = texts
    return LocalizedText(upper_first(en), upper_first(euphony_es(contract_es(es))))


class Picker:
    """Lines chosen with the stream of the season, never one that was used before."""

    def __init__(self) -> None:
        self.used: set[str] = set()
        self.rng: random.Random = random.Random(0)

    def pick(self, block: str) -> Pair:
        found = [p for p in pairs(block) if p[0] not in self.used] or list(pairs(block))
        pair = self.rng.choice(found)
        self.used.add(pair[0])
        return pair

    def line(
        self,
        block: str,
        slots: Mapping[str, Any] | None = None,
        gender: str = "m",
    ) -> LocalizedText:
        return fill(self.pick(block), slots, gender)


def join(*texts: LocalizedText) -> LocalizedText:
    return LocalizedText(
        " ".join(t.en for t in texts if t.en), " ".join(t.es for t in texts if t.es)
    )
