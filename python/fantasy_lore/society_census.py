"""The census of a village: every inhabitant, in households (step 4 of the society).

It is off by default and only for villages. ``build_census`` runs once everything else is final,
with a random stream of its own (``derived_rng(seed, "census")``), so it moves no other field:
the families of the key characters are households of the census as they are, and the census
only adds the rest of the inhabitants. The total is exact: the population of the village, drawn
from its size (``POPULATION_RANGES``), or the sum of the inhabitants of the districts of its map.
"""

from dataclasses import dataclass

from .city_profile import CityProfile
from .content import settlement_key
from .dice import derived_rng
from .i18n import LocalizedText
from .models import Household, Resident, Settlement, SettlementType
from .society_family import (
    KIN_ORDER,
    MAX_MEMBERS,
    MAX_MOTHER_AGE,
    MIN_PARENT_GAP,
    STANDING_RANK,
    WEALTH_TIER,
    NamePool,
    compose,
    district_fit,
    settlement_cap,
    sort_members,
)
from .society_prof_more import KEEPER_ALTS, alternative
from .society_roles import KEEPERS, Prof
from .society_work import RETIRED, YOUTH, choose, pool_for, youth_job

MAX_POPULATION = 1000

# Inhabitants of a village by its size (the label of the size table), inclusive
POPULATION_RANGES: dict[str, tuple[int, int]] = {
    "Tiny": (40, 100),
    "Small": (100, 200),
    "Medium": (200, 350),
    "Large": (350, 550),
    "Very Large": (550, 800),
    "Huge": (800, MAX_POPULATION),
}

# Chance that a new household shares the surname of one that exists (relatives)
RELATED_CHANCE = 0.3
# Size that a new household asks for, and how likely each is
HOUSEHOLD_SIZES = (1, 2, 3, 4, 5, 6)
HOUSEHOLD_WEIGHTS = (3, 8, 12, 20, 25, 32)
# Ages of the head of a new household, as (lowest, highest, weight)
HEAD_AGES = ((18, 29, 17), (30, 44, 35), (45, 59, 28), (60, 74, 16), (75, 82, 4))
# How likely each standing is, by the tier of the wealth of the village (0 destitute ... 4 rich)
STANDING_WEIGHTS: dict[int, dict[str, int]] = {
    0: {"poor": 60, "common": 36, "craft": 4},
    1: {"poor": 35, "common": 46, "craft": 15, "merchant": 4},
    2: {"poor": 22, "common": 48, "craft": 21, "merchant": 8, "noble": 1},
    3: {"poor": 16, "common": 46, "craft": 24, "merchant": 11, "noble": 3},
    4: {"poor": 12, "common": 42, "craft": 26, "merchant": 14, "noble": 6},
}
# Who takes a job at a shop, a service or a place of worship, by standing
POST_WEIGHTS = {"craft": 5, "merchant": 3, "common": 3, "poor": 1, "noble": 0}
WORSHIP_POST_WEIGHTS = {"craft": 2, "merchant": 2, "common": 3, "poor": 2, "noble": 2}
RETIRE_CHANCE = 0.35  # from 65; from 75 on, nearly everybody
RETIRE_CHANCE_OLD = 0.9
# Chance that a head of a household up to this age has children in it, so that the village
# has the children a pre-industrial village has
RAISING_UNTIL = 56
MORE_CHILDREN_UNTIL = 46
RAISING_CHANCE = 0.9
CHILD_AGE = 12  # younger than this has no occupation
YOUTH_AGE = 16  # from here on, a full job
OLD_AGE = 65


class CensusError(ValueError):
    """The census cannot be made for this settlement."""


def check_request(settlement_type: SettlementType, profile: CityProfile | None) -> None:
    """Raise ``CensusError`` when the census is not available, before anything is generated."""
    if settlement_type is not SettlementType.VILLAGE:
        raise CensusError("the census is only available for villages")
    if profile is not None and profile.districts:
        total = sum(d.population for d in profile.districts)
        if total > MAX_POPULATION:
            raise CensusError(
                f"the map has {total} inhabitants and the census goes up to {MAX_POPULATION}"
            )


def map_population(s: Settlement) -> int | None:
    """The inhabitants of the districts of the map, or ``None`` without a map."""
    if s.districts and all(d.inhabitants is not None for d in s.districts):
        return sum(d.inhabitants or 0 for d in s.districts)
    return None


@dataclass
class _Entry:
    """A resident while the census is built: the household they live in and their job."""

    resident: Resident
    household: Household
    key: bool


class _Census:
    def __init__(self, s: Settlement):
        self.s = s
        self.rng = derived_rng(s.seed if s.seed is not None else 0, "census")
        self.names = NamePool(self.rng)
        self.tier = WEALTH_TIER.get(s.wealth.label, 2)
        self.cap = settlement_cap(s)
        self.households: list[Household] = []
        self.entries: list[_Entry] = []
        self.used: set[str] = set()
        self.ids: set[str] = set()
        self.surnames: list[str] = []
        self.taken: set[int] = set()
        self.professions = {p.id: p.profession for p in s.society.people}

    # -- what the key characters already are -----------------------------------------------

    def _existing(self) -> None:
        for f in self.s.society.families:
            household = Household(f.id, f.surname, f.standing, [], f.district)
            for m in sort_members(f.members):
                work = self.professions.get(m.person or "", LocalizedText())
                resident = Resident(m.name, m.gender, m.age, m.kinship, work, m.person)
                household.members.append(resident)
                self.entries.append(_Entry(resident, household, m.person is not None))
                self.used.add(m.name)
            self.households.append(household)
            self.ids.add(f.id)
            self.surnames.append(f.surname)

    # -- how many people --------------------------------------------------------------------

    def _slots(self) -> list[tuple[int | None, int]]:
        """[district, people still to place] for each place where new households are made."""
        existing = sum(len(h.members) for h in self.households)
        target = map_population(self.s)
        if target is None:
            low, high = POPULATION_RANGES.get(self.s.size.label, POPULATION_RANGES["Medium"])
            drawn = self.rng.randint(low, high)
            return [(None, max(drawn, existing) - existing)]
        placed: dict[int, int] = {}
        for h in self.households:
            if h.district is not None:
                placed[h.district] = placed.get(h.district, 0) + len(h.members)
        return [
            (i, (d.inhabitants or 0) - placed.get(i, 0))
            for i, d in enumerate(self.s.districts)
            if (d.inhabitants or 0) - placed.get(i, 0) > 0
        ]

    # -- households -------------------------------------------------------------------------

    def _standing(self, district: int | None) -> str:
        weights = {
            k: v for k, v in STANDING_WEIGHTS[self.tier].items() if STANDING_RANK[k] <= self.cap
        }
        if district is not None:
            d = self.s.districts[district]
            fitting = {k: v * district_fit(k, "", d) for k, v in weights.items()}
            if any(fitting.values()):
                weights = {k: v for k, v in fitting.items() if v > 0}
        return self.rng.choices(list(weights), list(weights.values()))[0]

    def _surname(self) -> str:
        if self.surnames and self.rng.random() < RELATED_CHANCE:
            return self.rng.choice(self.surnames)
        return self.names.surname()

    def _household_id(self, surname: str) -> str:
        base = f"family-{surname.lower()}"
        found, n = base, 1
        while found in self.ids:
            n += 1
            found = f"{base}-{n}"
        self.ids.add(found)
        return found

    def _more_children(
        self, residents: list[tuple[str, str, int, str]], count: int, surname: str
    ) -> list[tuple[str, str, int, str]]:
        """Children that fill a household of parents up to the size it asked for: 16 years or
        more younger than both parents, not born when the only mother is past 45, and each age
        at most once (a mother does not bear five children in three years)."""
        parents = [r for r in residents if r[3] in ("head", "spouse")]
        if count <= 0 or not 1 <= len(parents) <= 2 or residents[0][2] > MORE_CHILDREN_UNTIL:
            return []
        if len(parents) == 1 and any(r[3] != "child" for r in residents[1:]):
            return []
        ceiling = min(r[2] for r in parents) - MIN_PARENT_GAP
        mothers = [r[2] for r in parents if r[1] == "f"]
        low = max(mothers[0] - MAX_MOTHER_AGE if len(mothers) == 1 else 0, 0)
        if ceiling < low:
            return []
        taken = {r[2] for r in residents if r[3] == "child"}
        free = [a for a in range(low, ceiling + 1) if a not in taken]
        found = []
        for age in sorted(self.rng.sample(free, min(count, len(free))), reverse=True):
            g = self.rng.choice("fm")
            found.append((f"{self.names.given(g)} {surname}", g, age, "child"))
        return found

    def _fresh_name(self, gender: str, surname: str, name: str) -> str:
        """``name`` if nobody in the village has it, else a new given name with the surname."""
        while name in self.used:
            name = f"{self.names.given(gender)} {surname}"
        self.used.add(name)
        return name

    def _household(self, district: int | None, room: int) -> Household:
        rng = self.rng
        wanted = rng.choices(HOUSEHOLD_SIZES, HOUSEHOLD_WEIGHTS)[0]
        low, high, _ = rng.choices(HEAD_AGES, [w for _, _, w in HEAD_AGES])[0]
        age = rng.randint(low, high)
        # A young head has had few children yet: one more for every two years past 17
        size = min(wanted, room, 2 + (age - 16) // 2)
        gender = rng.choice("fm")
        surname = self._surname()
        raising = size >= 3 and age <= RAISING_UNTIL and rng.random() < RAISING_CHANCE
        draft = compose(
            gender, age, surname, self.names, rng, min(size, MAX_MEMBERS), children=raising
        )
        head = f"{self.names.given(gender)} {surname}"
        household = Household(
            self._household_id(surname), surname, self._standing(district), [], district
        )
        residents = [(head, gender, age, "head")] + [
            (m.name, m.gender, m.age, m.kinship) for m in draft.members
        ]
        residents += self._more_children(residents, size - len(residents), surname)
        residents.sort(key=lambda r: (KIN_ORDER[r[3]], -r[2]))
        for name, g, a, kin in residents:
            resident = Resident(self._fresh_name(g, surname, name), g, a, kin)
            household.members.append(resident)
            self.entries.append(_Entry(resident, household, False))
        self.surnames.append(surname)
        return household

    def _fill(self) -> None:
        for slot in self._slots():
            district, left = slot
            while left > 0:
                household = self._household(district, left)
                self.households.append(household)
                left -= len(household.members)

    # -- jobs -------------------------------------------------------------------------------

    def _posts(self) -> list[tuple[str, bool]]:
        """(kind, is worship) of every shop, service and place of worship still without a
        worker once the key characters have taken the places they run."""
        s = self.s
        posts = [(k, False) for k in (*s.shops, *s.services) if k in KEEPERS]
        posts += [(k, True) for k in s.worship_places if k in KEEPERS]
        for person in s.society.people:
            if person.place is not None:
                kind = s.notable_places[person.place].kind
            elif person.role == "worship" and s.worship_places:
                kind = s.worship_places[0]
            else:
                continue
            for post in posts:
                if post[0] == kind:
                    posts.remove(post)
                    break
        return posts

    def _staff(self) -> None:
        for kind, worship in self._posts():
            table = WORSHIP_POST_WEIGHTS if worship else POST_WEIGHTS
            options, weights = [], []
            for i, e in enumerate(self.entries):
                if e.key or i in self.taken or not YOUTH_AGE + 2 <= e.resident.age < OLD_AGE:
                    continue
                weight = table[e.household.standing] * (
                    3 if e.resident.kinship in ("head", "spouse") else 1
                )
                if weight > 0:
                    options.append(i)
                    weights.append(weight)
            if not options:
                continue
            index = self.rng.choices(options, weights)[0]
            self.taken.add(index)
            e = self.entries[index]
            where = f"{settlement_key(self.s)}/prof.staff.{kind}/{index}"
            prof = alternative(KEEPERS[kind], KEEPER_ALTS.get(kind, ()), where)
            e.resident.occupation = prof.text(e.resident.gender)

    def _work(self) -> None:
        s = self.s
        pools = {
            st: pool_for(st, s.location.label, s.specialty.label)
            for st in ("poor", "common", "craft", "merchant", "noble")
        }
        for i, e in enumerate(self.entries):
            r = e.resident
            if e.key or i in self.taken or r.age < CHILD_AGE:
                continue
            if r.age < YOUTH_AGE:
                job: Prof = self.rng.choice(YOUTH)
                job = youth_job(job, f"{settlement_key(s)}/prof.youth/{i}")
            elif r.age >= OLD_AGE and self.rng.random() < (
                RETIRE_CHANCE_OLD if r.age >= 75 else RETIRE_CHANCE
            ):
                job = RETIRED
            else:
                job = choose(pools[e.household.standing], self.rng)
            r.occupation = job.text(r.gender)

    def build(self) -> list[Household]:
        self._existing()
        self._fill()
        self._staff()
        self._work()
        return sorted(
            self.households,
            key=lambda h: (-1 if h.district is None else h.district, h.surname, h.id),
        )


def build_census(settlement: Settlement) -> list[Household]:
    """The households of ``settlement``: the families of the key characters and everybody else.

    The number of people is exact (see the module docstring); nobody lives in a district
    without inhabitants. ``CensusError`` when the village has more than ``MAX_POPULATION``.
    """
    if settlement.settlement_type is not SettlementType.VILLAGE:
        raise CensusError("the census is only available for villages")
    total = map_population(settlement)
    if total is not None and total > MAX_POPULATION:
        raise CensusError(
            f"the map has {total} inhabitants and the census goes up to {MAX_POPULATION}"
        )
    return _Census(settlement).build()
