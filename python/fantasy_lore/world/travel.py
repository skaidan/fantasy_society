"""The journeys of the ``world`` block: ``travel`` and ``hubs``.

``fantasy-city world`` writes them from the routes of an Azgaar map. They are validated here with
the same verdict as the schema ``data/city_profiles/city-profile.schema.json`` and carried on
``ProfileWorld``; ``travel`` (the section of the lore) and the index of a world run tell them.
"""

from dataclasses import dataclass
from typing import Any

from .._validate import boolean_of, integer_of, object_of, text_of

MAX_TRAVEL = 8

MAX_HUBS = 59

MAX_LEGS = 16

KINDS = ("road", "trail", "sea")

GROUNDS = ("forest", "mountain", "swamp", "desert", "cold")


class TravelError(ValueError):
    """``world.travel`` or ``world.hubs`` breaks the contract."""


@dataclass(frozen=True)
class TravelLeg:
    """A stretch of one kind of route over one kind of land, in the map's unit."""

    by: str
    distance: float
    ground: str | None = None


@dataclass(frozen=True)
class WorldTravel:
    """A burg reached along the routes, by the shortest way."""

    id: int
    name: str
    distance: float
    unit: str
    legs: tuple[TravelLeg, ...]
    border: bool
    state: str | None = None
    capital: bool = False
    inn: str | None = None


def _text(value: Any, path: str) -> str:
    return text_of(TravelError, value, path, limit=120, controls=True)


def _length(value: Any, path: str) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TravelError(f"{path}: must be a number")
    if not 0 < value < float("inf"):
        raise TravelError(f"{path}: must be greater than 0")
    return value


def _leg(value: Any, where: str) -> TravelLeg:
    raw = object_of(TravelError, value, where, ("by", "distance"), ("by", "ground", "distance"))
    for key, allowed in (("by", KINDS), ("ground", GROUNDS)):
        if key in raw and (not isinstance(raw[key], str) or raw[key] not in allowed):
            raise TravelError(f"{where}.{key}: must be one of {', '.join(allowed)}")
    return TravelLeg(raw["by"], _length(raw["distance"], f"{where}.distance"), raw.get("ground"))


def _travel(value: Any, where: str) -> WorldTravel:
    required = ("id", "name", "distance", "unit", "legs", "border")
    raw = object_of(TravelError, value, where, required, (*required, "state", "capital", "inn"))
    burg = integer_of(TravelError, raw["id"], f"{where}.id")
    if burg < 1:
        raise TravelError(f"{where}.id: must be at least 1")
    legs = raw["legs"]
    if not isinstance(legs, list) or not 1 <= len(legs) <= MAX_LEGS:
        raise TravelError(f"{where}.legs: a list of 1 to {MAX_LEGS} items")
    return WorldTravel(
        id=burg,
        name=_text(raw["name"], f"{where}.name"),
        distance=_length(raw["distance"], f"{where}.distance"),
        unit=_text(raw["unit"], f"{where}.unit"),
        legs=tuple(_leg(leg, f"{where}.legs[{i}]") for i, leg in enumerate(legs)),
        border=boolean_of(TravelError, raw["border"], f"{where}.border"),
        state=_text(raw["state"], f"{where}.state") if "state" in raw else None,
        capital=(
            boolean_of(TravelError, raw["capital"], f"{where}.capital")
            if "capital" in raw
            else False
        ),
        inn=_text(raw["inn"], f"{where}.inn") if "inn" in raw else None,
    )


def parse_travel(value: Any, key: str, most: int) -> tuple[WorldTravel, ...]:
    if not isinstance(value, list) or not 1 <= len(value) <= most:
        raise TravelError(f"world.{key}: a list of 1 to {most} items")
    return tuple(_travel(item, f"world.{key}[{i}]") for i, item in enumerate(value))
