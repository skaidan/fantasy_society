"""The travel of a whole-world run: the table of the index between the capitals of the states (or
the biggest burgs when there are few states) and, on each state page, the way to the capitals of
its neighbours. The ways are those of ``world.hubs``; only burgs that are in the run are listed in
the index.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from typing import TYPE_CHECKING

from ..i18n import Language
from ..travel import FOOT, HORSE, KM, SHIP, days_text, distance_text, half_days, land_days
from .travel import WorldTravel

if TYPE_CHECKING:  # pages imports this module
    from .pages import Record, StateGroup

# The most hubs of the table of the index (their pairs grow as the square)
MOST_HUBS = 12

HEADINGS = {
    Language.EN: "Travel between the capitals",
    Language.ES: "Viajes entre las capitales",
}

TOWN_HEADINGS = {
    Language.EN: "Travel between the main towns",
    Language.ES: "Viajes entre las principales poblaciones",
}

NEIGHBOURS = {
    Language.EN: "Ways to the neighbouring capitals",
    Language.ES: "Caminos a las capitales vecinas",
}

COLUMNS = {
    Language.EN: ("From", "To", "Distance", "On foot", "On horse", "Of that, by ship"),
    Language.ES: ("De", "A", "Distancia", "A pie", "A caballo", "De ello, en barco"),
}


@dataclass(frozen=True)
class Way:
    """One row: ``start`` is empty on a state page, whose rows all leave from its capital."""

    start: int
    end: int
    end_name: str
    distance: str
    foot: str
    horse: str
    ship: str


def way_of(start: int, to: WorldTravel, language: Language) -> Way | None:
    """The row of a journey; ``None`` for a unit that cannot be measured."""
    km = KM.get(to.unit.lower())
    if km is None:
        return None
    ship = half_days(sum(x.distance for x in to.legs if x.by == "sea") * km / SHIP)
    land = any(x.by != "sea" for x in to.legs)

    def told(days: float) -> str:
        return days_text(days, language) if days else "-"

    return Way(
        start,
        to.id,
        to.name,
        distance_text(to.distance, to.unit, language),
        told(half_days(land_days(to.legs, FOOT, km)) + ship if land else 0),
        told(half_days(land_days(to.legs, HORSE, km)) + ship if land else 0),
        told(ship),
    )


def hub_ways(
    groups: Sequence[StateGroup], language: Language
) -> tuple[str, list[Way], dict[int, Record]]:
    """(heading, rows, records by id) of the table of the index: every pair of the largest hubs
    of the run, once."""
    records = {r.id: r for g in groups for p in g.provinces for r in p.records}
    hubs = sorted(
        (r for r in records.values() if r.world is not None and r.world.hubs),
        key=lambda r: (not r.capital, -r.people, r.id),
    )[:MOST_HUBS]
    rows: list[Way] = []
    for i, start in enumerate(hubs):
        assert start.world is not None
        to = {w.id: w for w in start.world.hubs}
        for end in hubs[i + 1 :]:
            if end.id in to and (row := way_of(start.id, to[end.id], language)) is not None:
                rows.append(row)
    towns = any(not r.capital for r in hubs)
    return (TOWN_HEADINGS if towns else HEADINGS)[language], rows, records


def neighbour_ways(group: StateGroup, language: Language) -> list[Way]:
    """From the capital of a state to the capitals of the states next to it."""
    capital = next(
        (r for p in group.provinces for r in p.records if r.capital and r.world is not None), None
    )
    if capital is None or capital.world is None:
        return []
    next_to = {n.name for n in capital.world.neighbours} - {group.name}
    return [
        row
        for to in capital.world.hubs
        if to.capital and to.state in next_to
        if (row := way_of(capital.id, to, language)) is not None
    ]
