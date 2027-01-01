"""The places around a burg in the ``world`` block: ``around``.

``fantasy-city world`` writes it from the markers of an Azgaar map and the battles of its
Chronicle within a day's travel. It is validated here with the same verdict as the schema
``data/city_profiles/city-profile.schema.json`` and carried on ``ProfileWorld``; ``around`` (the
section of the lore) tells it.
"""

import re
from dataclasses import dataclass
from typing import Any

from .._validate import integer_of, object_of, text_of

MAX_AROUND = 10

MAX_NOTE = 200

DIRECTIONS = ("N", "NE", "E", "SE", "S", "SW", "W", "NW")

ROUTES = ("road", "trail", "sea")

_TYPE = re.compile(r"[a-z][a-z0-9-]{0,39}")


class AroundError(ValueError):
    """``world.around`` breaks the contract."""


@dataclass(frozen=True)
class WorldPlace:
    """A marker of the map, or a battle of its Chronicle (``type`` ``battle``), near the burg."""

    type: str
    name: str
    direction: str
    distance: float
    unit: str
    note: str | None = None
    year: int | None = None
    war: str | None = None
    by: str | None = None


def _text(value: Any, path: str, limit: int = 120) -> str:
    return text_of(AroundError, value, path, limit=limit, controls=True)


def _place(value: Any, where: str) -> WorldPlace:
    required = ("type", "name", "direction", "distance", "unit")
    keys = (*required, "note", "year", "war", "by")
    raw = object_of(AroundError, value, where, required, keys)
    kind = raw["type"]
    if not isinstance(kind, str) or not _TYPE.fullmatch(kind):
        raise AroundError(f"{where}.type: must be a marker type")
    for key, allowed in (("direction", DIRECTIONS), ("by", ROUTES)):
        if key in raw and (not isinstance(raw[key], str) or raw[key] not in allowed):
            raise AroundError(f"{where}.{key}: must be one of {', '.join(allowed)}")
    distance = raw["distance"]
    if isinstance(distance, bool) or not isinstance(distance, (int, float)):
        raise AroundError(f"{where}.distance: must be a number")
    if not 0 < distance < float("inf"):
        raise AroundError(f"{where}.distance: must be greater than 0")
    return WorldPlace(
        type=kind,
        name=_text(raw["name"], f"{where}.name"),
        direction=raw["direction"],
        distance=distance,
        unit=_text(raw["unit"], f"{where}.unit"),
        note=_text(raw["note"], f"{where}.note", MAX_NOTE) if "note" in raw else None,
        year=integer_of(AroundError, raw["year"], f"{where}.year") if "year" in raw else None,
        war=_text(raw["war"], f"{where}.war") if "war" in raw else None,
        by=raw.get("by"),
    )


def parse_around(value: Any) -> tuple[WorldPlace, ...]:
    if not isinstance(value, list) or not 1 <= len(value) <= MAX_AROUND:
        raise AroundError(f"world.around: a list of 1 to {MAX_AROUND} items")
    return tuple(_place(item, f"world.around[{i}]") for i, item in enumerate(value))
