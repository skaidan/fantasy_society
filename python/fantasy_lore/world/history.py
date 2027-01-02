"""The history of a burg in the ``world`` block: ``calendar`` and ``history``.

``fantasy-city world`` writes them from the Chronicle of an Azgaar map. They are validated here
with the same verdict as the schema ``data/city_profiles/city-profile.schema.json`` and carried
on ``ProfileWorld``; ``history`` (the section of the lore) tells them.
"""

import re
from dataclasses import dataclass
from typing import Any

from .._validate import integer_of, object_of, text_of

MAX_TEXT = 120

MAX_EVENTS = 12

MAX_CHRONICLE = 200

MAX_NEAR = 3

RESULTS = ("won", "lost")

MAX_STATES = 6

MAX_TAGS = 6

# What the burg's state is in an event (``first`` and ``other``: its place in a custom event)
ROLES = ("attacker", "defender", "suzerain", "vassal", "ally", "first", "other")

_TERM = re.compile(r"[a-z][a-z-]{0,29}")


class HistoryError(ValueError):
    """``world.calendar`` or ``world.history`` breaks the contract."""


@dataclass(frozen=True)
class WorldCalendar:
    """The current year of the map and its era."""

    year: int
    era: str | None = None
    era_short: str | None = None


@dataclass(frozen=True)
class WorldEvent:
    """An event of the Chronicle that touches the burg.

    ``end`` is ``None`` for a war, alliance or vassalage still going on. ``role`` is ``None`` when
    only the place is touched (a battle near the burg). ``states`` are the other states and
    ``allies`` those on the side of the burg's state.
    """

    type: str
    name: str
    year: int
    end: int | None = None
    role: str | None = None
    states: tuple[str, ...] = ()
    allies: tuple[str, ...] = ()
    tags: tuple[str, ...] = ()
    # only in a state's chronicle: how it ended for the state, and its burgs it happened by
    result: str | None = None
    near: tuple[int, ...] = ()


@dataclass(frozen=True)
class WorldChronicle:
    """The history of a state: every event that names it, and the year it was founded."""

    events: tuple[WorldEvent, ...] = ()
    founded: int | None = None


def _text(value: Any, path: str) -> str:
    return text_of(HistoryError, value, path, limit=MAX_TEXT, controls=True)


def _year(value: Any, path: str) -> int:
    return integer_of(HistoryError, value, path)


def parse_calendar(value: Any) -> WorldCalendar:
    raw = object_of(HistoryError, value, "world.calendar", ("year",), ("year", "era", "eraShort"))
    return WorldCalendar(
        _year(raw["year"], "world.calendar.year"),
        _text(raw["era"], "world.calendar.era") if "era" in raw else None,
        _text(raw["eraShort"], "world.calendar.eraShort") if "eraShort" in raw else None,
    )


def _list(value: Any, path: str, limit: int) -> list[Any]:
    if not isinstance(value, list):
        raise HistoryError(f"{path}: must be a list")
    if not 1 <= len(value) <= limit:
        raise HistoryError(f"{path}: between 1 and {limit} items")
    return value


def _term(value: Any, path: str) -> str:
    if not isinstance(value, str) or not _TERM.fullmatch(value):
        raise HistoryError(f"{path}: must be a plain word")
    return value


EVENT_KEYS = ("type", "name", "year", "end", "role", "states", "allies", "tags")


def _event(item: Any, where: str, keys: tuple[str, ...]) -> WorldEvent:
    raw = object_of(HistoryError, item, where, ("type", "name", "year"), keys)
    role = raw.get("role")
    if "role" in raw and (not isinstance(role, str) or role not in ROLES):
        raise HistoryError(f"{where}.role: must be one of {', '.join(ROLES)}")
    names: dict[str, tuple[str, ...]] = {}
    for key in ("states", "allies"):
        if key in raw:
            found = _list(raw[key], f"{where}.{key}", MAX_STATES)
            names[key] = tuple(_text(n, f"{where}.{key}[{j}]") for j, n in enumerate(found))
    tags: tuple[str, ...] = ()
    if "tags" in raw:
        found = _list(raw["tags"], f"{where}.tags", MAX_TAGS)
        tags = tuple(_term(t, f"{where}.tags[{j}]") for j, t in enumerate(found))
    result = raw.get("result")
    if "result" in raw and (not isinstance(result, str) or result not in RESULTS):
        raise HistoryError(f"{where}.result: must be one of {', '.join(RESULTS)}")
    near: tuple[int, ...] = ()
    if "near" in raw:
        found = _list(raw["near"], f"{where}.near", MAX_NEAR)
        near = tuple(_year(n, f"{where}.near[{j}]") for j, n in enumerate(found))
        if any(n < 1 for n in near):
            raise HistoryError(f"{where}.near: burg ids start at 1")
    return WorldEvent(
        type=_term(raw["type"], f"{where}.type"),
        name=_text(raw["name"], f"{where}.name"),
        year=_year(raw["year"], f"{where}.year"),
        end=_year(raw["end"], f"{where}.end") if "end" in raw else None,
        role=role,
        states=names.get("states", ()),
        allies=names.get("allies", ()),
        tags=tags,
        result=result,
        near=near,
    )


def parse_history(value: Any) -> tuple[WorldEvent, ...]:
    items = _list(value, "world.history", MAX_EVENTS)
    return tuple(_event(item, f"world.history[{i}]", EVENT_KEYS) for i, item in enumerate(items))


def parse_chronicle(value: Any) -> WorldChronicle:
    where = "world.chronicle"
    raw = object_of(HistoryError, value, where, ("events",), ("founded", "events"))
    items = raw["events"]
    if not isinstance(items, list) or len(items) > MAX_CHRONICLE:
        raise HistoryError(f"{where}.events: a list of at most {MAX_CHRONICLE} items")
    keys = (*EVENT_KEYS, "result", "near")
    return WorldChronicle(
        tuple(_event(item, f"{where}.events[{i}]", keys) for i, item in enumerate(items)),
        _year(raw["founded"], f"{where}.founded") if "founded" in raw else None,
    )
