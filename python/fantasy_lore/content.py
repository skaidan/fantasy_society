"""The content version: which options of every pool a settlement may draw from.

Every pool of the lore (a dice table, a list of traits, the rumour catalogue...) is a list that
only ever grows. An option states the version that added it; an option with no mark belongs to
version 1, the content the generator was released with. A settlement is made with one version
(``Settlement.content``) and draws only from the options of that version or an earlier one, so a
seed and its version always give the same settlement, however many options later versions add.

The rule for whoever adds an option (``docs/python-lore.md``, "Growing the lore"):

* Append; never remove, reorder or edit an option of a released version.
* Wrap the new option in ``added(N, option)`` and raise ``CONTENT_VERSION`` to ``N`` once.
* Options of a later version go after every option of an earlier one (so what a version sees is
  always a prefix of the list), and the English and Spanish lists of a counted frame are
  appended together with the same version.

The filter is ``visible``: call it on a pool *before* anything reads the pool (a sort, a weight,
``len()``, a modulus, a draw). The version it uses is the one of the settlement being made, set
by ``using_content`` around the whole generation.
"""

from __future__ import annotations

import dataclasses
from collections.abc import Iterator, Sequence
from contextlib import contextmanager
from contextvars import ContextVar
from typing import Any, TypeVar

CONTENT_VERSION = 5  # the latest version; version 1 is exactly the content of the first release

T = TypeVar("T")


class ContentVersionError(ValueError):
    """The content version asked for does not exist."""


_current: ContextVar[int | None] = ContextVar("fantasy_lore_content", default=None)
# The highest version any option was added in: at or above it no option is hidden, so the
# filter has nothing to do (this is what keeps version 1 as fast as before there was a filter)
_newest = 1


def latest() -> int:
    """The newest content version."""
    return CONTENT_VERSION


def check_content(version: int | None) -> int:
    """``version`` as a content version (``None``: the latest); an error when it does not exist."""
    if version is None:
        return latest()
    if isinstance(version, bool) or not isinstance(version, int):
        raise ContentVersionError(f"content version must be a whole number, not {version!r}")
    if version < 1 or version > latest():
        raise ContentVersionError(
            f"content version {version} does not exist: choose a number from 1 to {latest()}"
        )
    return version


def current() -> int:
    """The version that draws use now: that of the settlement being made, else the latest."""
    version = _current.get()
    return latest() if version is None else version


@contextmanager
def using_content(version: int | None) -> Iterator[int]:
    """Everything generated inside the block uses this content version (``None``: the one in use,
    which is the latest unless an enclosing block chose another)."""
    number = current() if version is None else check_content(version)
    token = _current.set(number)
    try:
        yield number
    finally:
        _current.reset(token)


class _Str(str):
    """A text option added in a later version."""

    since: int


class _Tuple(tuple):
    """A tuple option (a pair of texts, a dice table row) added in a later version."""

    since: int


def since(option: object) -> int:
    """The version that added an option (1 when it carries no mark)."""
    return getattr(option, "since", 1)


def added(version: int, option: T) -> T:
    """``option`` marked as added in content ``version``.

    A text or a tuple is copied into an equal one that carries the mark; a dataclass with a
    ``since`` field is copied with it set.
    """
    global _newest
    if version < 2:
        raise ContentVersionError("version 1 is the content of the first release: append from 2")
    marked: Any
    if dataclasses.is_dataclass(option) and not isinstance(option, type):
        marked = dataclasses.replace(option, since=version)
    elif isinstance(option, str):
        marked = _Str(option)
        marked.since = version
    elif isinstance(option, tuple):
        marked = _Tuple(option)
        marked.since = version
    else:
        raise TypeError(f"cannot mark an option of type {type(option).__name__} with a version")
    _newest = max(_newest, version)
    return marked


def added_pairs(version: int, block: str) -> list[tuple[str, str]]:
    """The English and Spanish options of a block of text, each marked as added in ``version``.

    One option a line, the English text and the Spanish text apart by `` || ``; blank lines and
    lines that start with ``#`` are skipped. The long lists of the people (``society_traits_2``,
    ``society_wants_2``) are written this way, so that each option is one line to read and to check.
    """
    found = []
    for number, line in enumerate(block.splitlines(), 1):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(" || ")
        if len(parts) != 2 or not all(part.strip() for part in parts):
            raise ValueError(f"line {number} is not 'English || Spanish': {line!r}")
        found.append(added(version, (parts[0].strip(), parts[1].strip())))
    return found


def visible(options: Sequence[T], version: int | None = None) -> Sequence[T]:
    """The options of ``options`` that content ``version`` (default: ``current()``) may use.

    The very same object when none is hidden, so the pool a draw reads is still the constant it
    came from. Always call it before a sort, a weight, a ``len()``, a modulus or a draw.
    """
    if _newest <= 1:  # no option of a later version exists: nothing to hide (today's case)
        return options
    wanted = current() if version is None else version
    if wanted >= _newest:
        return options
    for option in options:
        if since(option) > wanted:
            return [o for o in options if since(o) <= wanted]
    return options


def counted(options: Sequence[T], number: int, version: int | None = None) -> T:
    """The option a counted frame uses for ``number``: one by position, with no random draw.

    The modulus is the length of what the version may use, never a literal, so a later
    version that appends a frame does not move the frames of an earlier one.
    """
    frames = visible(options, version)
    return frames[number % len(frames)]


def top(options: Sequence[Any], version: int | None = None) -> int:
    """The size of the die for a table of ``(top roll, value)`` rows, as the version sees it."""
    return int(max(row[0] for row in visible(options, version)))
