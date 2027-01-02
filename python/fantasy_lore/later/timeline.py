"""``advance``: the same settlement some seasons later.

Season ``k`` draws from ``derived_rng(seed, "later:k")`` and from what the seasons before it left,
so the first seasons of a longer span are the shorter span. Whatever is rebuilt at the end comes
from the builders of the sheet, with their own streams.
"""

from __future__ import annotations

from collections.abc import Iterable

from ..dice import derived_rng
from ..encounters import build_encounters
from ..faith import build_faith
from ..glance import add_glances
from ..i18n import LocalizedText
from ..laws import build_laws
from ..legends import build_legends
from ..models import Glance, Later, Settlement, SettlementType
from ..world import using_towns_of
from . import affairs, people, place
from .state import State, stable

MAX_SEASONS = 8

SEASONS = ("spring", "summer", "autumn", "winter")

T = SettlementType

# events of a season (least, most): a year is at most about a dozen lines
EVENTS = {
    T.VILLAGE: (1, 2),
    T.TRADING_POST: (1, 2),
    T.FORTIFICATION: (1, 2),
    T.VILLA: (2, 3),
    T.CITY: (2, 3),
    T.CAPITAL: (3, 3),
}

# What can happen and how often
KINDS = (
    (people.birth, 5),
    (people.death, 4),
    (people.marriage, 3),
    (people.leaving, 2),
    (people.arrival, 2),
    (affairs.faction, 5),
    (affairs.hook, 4),
    (affairs.notice, 4),
    (place.prices, 2),
    (place.festival, 3),
    (place.around, 2),
    (place.law, 2),
    (place.building, 2),
)


def _season(state: State) -> None:
    rng = derived_rng(state.s.seed or 0, f"later:{state.season}")
    state.picker.rng = rng
    low, high = EVENTS[state.s.settlement_type]
    if state.s.settlement_type is T.VILLAGE and state.s.size.label in ("Tiny", "Small"):
        low = 0
    wanted = rng.randint(low, high)
    left = list(KINDS)
    found = 0
    while found < wanted and left:
        index = rng.choices(range(len(left)), [w for _, w in left])[0]
        make, _ = left.pop(index)
        if make(state):
            found += 1


def advance(s: Settlement, seasons: int) -> None:
    """Move a finished settlement ``seasons`` on, in place; ``s.later`` says what happened."""
    if not 1 <= seasons <= MAX_SEASONS:
        raise ValueError(f"seasons must be from 1 to {MAX_SEASONS}")
    now = stable(f"{s.seed}:season") % 4
    calendar = s.world.calendar if s.world is not None else None
    with using_towns_of(s):
        state = State(s)
        for season in range(1, seasons + 1):
            state.season = season
            state.season_of_year = SEASONS[(now + season) % 4]
            _season(state)
        _grow_older(state, seasons)
        _rebuild(state)
    year = None if calendar is None else calendar.year + (now + seasons) // 4
    era = "" if calendar is None else (calendar.era or "")
    s.later = Later(seasons, SEASONS[(now + seasons) % 4], year, era, state.events)


def _grow_older(state: State, seasons: int) -> None:
    """A year older for each year that passes; the babies are as old as their time."""

    def age(name: str, old: int) -> int:
        born = state.born.get(name)
        if born is not None:
            return (seasons - born) // 4
        return old + (seasons + stable(name) % 4) // 4

    society = state.s.society
    for person in society.people:
        person.age = age(person.name, person.age)
    for family in society.families:
        for member in family.members:
            member.age = age(member.name, member.age)
    for household in society.census:
        for resident in household.members:
            resident.age = age(resident.name, resident.age)


def _names(found: Iterable[LocalizedText], gone: set[str]) -> bool:
    return any(name in text.en or name in text.es for text in found for name in gone)


def _rebuild(state: State) -> None:
    """What the sheet builds from the people and the factions, built again where it must."""
    s = state.s
    _keep_glances(s)
    gone = state.gone | state.dissolved
    if s.laws is not None and _names((n.text for n in s.laws.practice), gone):
        s.laws.practice = build_laws(s).practice
    if _names((t for x in s.legends for t in (x.text, x.saying, x.truth)), gone):
        fresh = {x.place: x for x in build_legends(s)}
        s.legends = [
            fresh.get(x.place, x) if _names((x.text, x.saying, x.truth), gone) else x
            for x in s.legends
        ]
    faith = s.faith
    if faith is not None:
        told = (faith.clergy_text, faith.secret, faith.hook, faith.relations, *faith.signs)
        if _names((*told, *faith.others), gone):
            fresh_faith = build_faith(s)
            for name in ("clergy_text", "clergy", "secret", "hook", "mood", "relations",
                         "signs", "others"):  # fmt: skip
                setattr(faith, name, getattr(fresh_faith, name))
    if s.encounters is not None:
        s.encounters = build_encounters(s)


def _keep_glances(s: Settlement) -> None:
    """A look, a voice and a habit for whoever is new; the others keep their own."""
    society = s.society
    people = {p.name: p.glance for p in society.people if p.glance is not None}
    members = {m.name: m.glance for f in society.families for m in f.members if m.glance}
    residents = {r.name: r.glance for h in society.census for r in h.members if r.glance}
    add_glances(s)

    def kept(name: str, fresh: Glance | None) -> Glance | None:
        return people.get(name) or members.get(name) or residents.get(name) or fresh

    for person in society.people:
        person.glance = kept(person.name, person.glance)
    for family in society.families:
        for member in family.members:
            member.glance = kept(member.name, member.glance)
    for household in society.census:
        for resident in household.members:
            resident.glance = kept(resident.name, resident.glance)
