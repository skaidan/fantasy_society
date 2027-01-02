"""What changes while the seasons pass: the sheet itself, and what is kept about the change."""

from __future__ import annotations

import hashlib
import random
from dataclasses import dataclass, field

from ..models import Family, FamilyMember, LaterEvent, Person, Resident, Settlement
from ..society.names import (
    FEMININE,
    FEMININE_14,
    MASCULINE,
    MASCULINE_14,
    SURNAMES,
    SURNAMES_14,
)
from .lines import Picker


def stable(text: str) -> int:
    return int(hashlib.sha256(text.encode()).hexdigest()[:8], 16)


@dataclass
class State:
    s: Settlement
    picker: Picker = field(default_factory=Picker)
    events: list[LaterEvent] = field(default_factory=list)
    season: int = 0  # 1 for the first season that passes
    season_of_year: str = "spring"  # the season that is passing
    gone: set[str] = field(default_factory=set)  # full names of the dead and the departed
    dissolved: set[str] = field(default_factory=set)  # names of factions, in both languages
    born: dict[str, int] = field(default_factory=dict)  # name -> season of birth
    done: set[str] = field(default_factory=set)  # things that happen once
    taken_names: set[str] = field(default_factory=set)

    def __post_init__(self) -> None:
        society = self.s.society
        self.taken_names = {p.name for p in society.people}
        self.taken_names |= {m.name for f in society.families for m in f.members}
        self.taken_names |= {r.name for h in society.census for r in h.members}

    @property
    def rng(self) -> random.Random:
        return self.picker.rng

    # -- names -----------------------------------------------------------------------------

    def surname(self) -> str:
        used = {f.surname for f in self.s.society.families}
        return self.rng.choice([n for n in SURNAMES + SURNAMES_14 if n not in used])

    def full_name(self, gender: str, surname: str) -> str:
        pool = FEMININE + FEMININE_14 if gender == "f" else MASCULINE + MASCULINE_14
        given = {n.split()[0] for n in self.taken_names}
        found = [n for n in pool if n not in given] or [
            n for n in pool if f"{n} {surname}" not in self.taken_names
        ]
        name = f"{self.rng.choice(found)} {surname}"
        self.taken_names.add(name)
        return name

    # -- the sheet ---------------------------------------------------------------------------

    def family(self, ident: str) -> Family:
        return next(f for f in self.s.society.families if f.id == ident)

    def person(self, name: str) -> Person | None:
        return next((p for p in self.s.society.people if p.name == name), None)

    def members(self) -> list[tuple[Family, FamilyMember]]:
        return [(f, m) for f in self.s.society.families for m in f.members]

    def census_remove(self, name: str) -> Resident | None:
        for household in list(self.s.society.census):
            for i, resident in enumerate(household.members):
                if resident.name != name:
                    continue
                household.members.pop(i)
                if not household.members:
                    self.s.society.census.remove(household)
                elif resident.kinship == "head":
                    heir = max(household.members, key=lambda r: r.age)
                    heir.kinship = "head"
                    household.members.remove(heir)
                    household.members.insert(0, heir)
                return resident
        return None

    def census_add(self, household_id: str, resident: Resident) -> None:
        for household in self.s.society.census:
            if household.id == household_id:
                household.members.append(resident)
                return

    def say(
        self,
        kind: str,
        text,
        secret=None,
    ) -> None:
        event = LaterEvent(self.season, self.season_of_year, kind, text)
        if secret is not None:
            event.secret = secret
        self.events.append(event)
