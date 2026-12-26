"""The space of the skeletons of the local legends and a seeded bijection onto it (content version 19).

A skeleton is one piece of each of the six tables, so with tables of ``n1`` .. ``n6`` pieces there
are ``n1 * n2 * ... * n6`` of them. Each is a number from 0 to ``total - 1`` in a mixed radix: the
position of the origin, then of the actor, and so on. This module holds the arithmetic only; the
pieces, the conditions and the texts are in ``legends``.

``Permutation`` is a Feistel network on the numbers of the space with cycle walking: a bijection
of ``range(size)`` onto itself, so two different inputs never give the same output, whatever the
key. The network works on pairs of numbers below ``n = ceil(sqrt(size))`` (a round adds a keyed
hash of one half to the other, modulo ``n``), so the walk leaves the range almost never (the pairs
number ``n * n``, within a few parts in a hundred thousand of ``size``) and a call costs six mixes. The key changes the bijection (a world, or a settlement standing alone, has its own). No
state is kept: the permutation is a pure function of the key and the size.

The slot of a legend is a small number that is unique in its world (the burg and the place).
The legend of slot ``k`` is one of the skeletons ``P(k + LANES * t)`` for ``t = 0, 1, 2 ...``
(``P`` the permutation), the *lane* of ``k``. Lanes of different slots never meet because the
numbers ``k + LANES * t`` are all different and ``P`` is a bijection, so two slots can never
get the same skeleton, whatever place or settlement they belong to. Inside its lane a slot
chooses by its own seeded stream the first skeleton whose pieces all fit its place.
"""

from __future__ import annotations

from collections.abc import Sequence
from functools import lru_cache
from math import isqrt, prod

LANES = 1 << 20  # the number of slots that can be told apart (a world of 174,762 burgs of 6 places)
_MASK64 = (1 << 64) - 1
ROUNDS = 6


def _mix(x: int, key: int) -> int:
    """A well-mixed 64-bit number from two (the finaliser of splitmix64)."""
    x = (x + key + 0x9E3779B97F4A7C15) & _MASK64
    x = ((x ^ (x >> 30)) * 0xBF58476D1CE4E5B9) & _MASK64
    x = ((x ^ (x >> 27)) * 0x94D049BB133111EB) & _MASK64
    return x ^ (x >> 31)


class Permutation:
    """A seeded bijection of ``range(size)``: a Feistel network with cycle walking."""

    def __init__(self, size: int, key: int) -> None:
        if size < 2:
            raise ValueError("a permutation needs at least two numbers")
        self.size = size
        self.n = isqrt(size - 1) + 1  # the smallest n with n * n >= size
        self.keys = tuple(_mix(key, i) for i in range(ROUNDS))

    def _round(self, value: int) -> int:
        n = self.n
        left, right = divmod(value, n)
        for k in self.keys:
            left, right = right, (left + _mix(right, k)) % n
        return left * n + right

    def __call__(self, number: int) -> int:
        if not 0 <= number < self.size:
            raise ValueError(f"{number} is not in the space of {self.size}")
        value = self._round(number)
        while value >= self.size:  # cycle walking: the orbit comes back into the range
            value = self._round(value)
        return value


@lru_cache(maxsize=64)
def permutation(size: int, key: int) -> Permutation:
    return Permutation(size, key)


def total(sizes: Sequence[int]) -> int:
    """The number of skeletons of tables of these sizes."""
    return prod(sizes)


def decode(number: int, sizes: Sequence[int]) -> tuple[int, ...]:
    """The position of each piece of the skeleton ``number`` (the last table varies fastest)."""
    digits = []
    for size in reversed(sizes):
        number, digit = divmod(number, size)
        digits.append(digit)
    return tuple(reversed(digits))


def encode(digits: Sequence[int], sizes: Sequence[int]) -> int:
    """The number of the skeleton with these piece positions (the inverse of ``decode``)."""
    number = 0
    for digit, size in zip(digits, sizes, strict=True):
        number = number * size + digit
    return number


def lane_size(slot: int, size: int) -> int:
    """How many skeletons the lane of ``slot`` holds in a space of ``size`` skeletons."""
    return (size - slot + LANES - 1) // LANES


def in_lane(slot: int, step: int, sizes: Sequence[int], key: int) -> tuple[int, ...]:
    """The skeleton at ``step`` of the lane of ``slot``."""
    size = total(sizes)
    return decode(permutation(size, key)(slot + LANES * step), sizes)
