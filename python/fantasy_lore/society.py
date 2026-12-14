"""The key characters of a settlement and their families (step 1 of the society).

``build_society`` runs once the notable places are chosen, with a random stream of its own
(``derived_rng(seed, "society")``), so it moves no other field, and before the lore, which
writes from the stored data and draws nothing. Who holds each role comes from the fields the
settlement already has (``society_roles``); the family of each key character comes from
``society_family``; the texts of each person from ``society_traits`` and ``society_wants``.

Every key character holds exactly one role. With a city profile no district without
inhabitants is ever a home, and the number of people never exceeds the inhabitants of a
district or of the whole map.
"""

import random
import re
from dataclasses import dataclass, field

from .dice import derived_rng
from .i18n import LocalizedText
from .models import (
    Family,
    FamilyMember,
    NotablePlace,
    Person,
    Settlement,
    SettlementType,
    Society,
)
from .places import ENTRIES, family_of
from .society_constraints import place_flags
from .society_family import (
    MAX_MEMBERS,
    STANDING_RANK,
    NamePool,
    allowed_standings,
    alone_reason,
    compose,
    district_fit,
    slug,
    sort_members,
    standing_cap,
)
from .society_roles import (
    FAMILY_RULES,
    FORTIFICATION_COUNCIL,
    FORTIFICATION_OFFICER,
    KEEPERS,
    LAW,
    LEADERSHIP,
    WORSHIP,
    WORSHIP_AGES,
    WORSHIP_STANDINGS,
    Prof,
    Rule,
)
from .society_traits import ROLE_TRAITS, TRAITS
from .society_wants import MOTIVATIONS, ROLE_MOTIVATIONS, ROLE_SECRETS, SECRETS

# Chance that a key character shares the family of another one instead of founding their own
SHARE_CHANCE = {
    SettlementType.VILLAGE: 0.4,
    SettlementType.TRADING_POST: 0.4,
    SettlementType.FORTIFICATION: 0.4,
    SettlementType.VILLA: 0.3,
    SettlementType.CITY: 0.12,
    SettlementType.CAPITAL: 0.08,
}
# Chance that a person with a trait of their role takes it from the pool of that role
ROLE_TEXT_CHANCE = 0.5

_MARK = re.compile(r"\{([^|{}]*)\|([^|{}]*)\}")


def agree(text: str, gender: str) -> str:
    """Resolve the ``{masculine|feminine}`` marks of a text for ``gender``."""
    return _MARK.sub(lambda m: m.group(2) if gender == "f" else m.group(1), text)


def agree_pair(pair: tuple[str, str] | LocalizedText, gender: str) -> LocalizedText:
    en, es = (pair.en, pair.es) if isinstance(pair, LocalizedText) else pair
    return LocalizedText(agree(en, gender), agree(es, gender))


@dataclass
class Spec:
    """A key character still to be created."""

    role: str
    professions: tuple[Prof, ...]
    standings: tuple[str, ...]
    ages: tuple[int, int]
    tags: tuple[str, ...] = ()
    place: int | None = None
    together: bool = False
    children: bool = False
    worship: bool = False
    heir: bool = False
    forbid_trait: tuple[str, ...] = ()
    forbid_secret: tuple[str, ...] = ()


def _leadership_specs(s: Settlement, rng: random.Random) -> list[Spec]:
    label = s.leadership.label
    if s.settlement_type is SettlementType.FORTIFICATION and label == "Council":
        rule: Rule = FORTIFICATION_COUNCIL
    else:
        rule = LEADERSHIP[label]
    role = {"ruler": "ruler", "council": "councillor", "informal": "informal_leader"}[rule.kind]
    count = rng.randint(3, 5) if rule.kind == "council" else 1
    return [
        Spec(role, rule.professions, rule.standings, rule.ages, rule.tags) for _ in range(count)
    ]


def _law_specs(s: Settlement) -> list[Spec]:
    if s.settlement_type is SettlementType.FORTIFICATION:
        rule: Rule | None = FORTIFICATION_OFFICER
        role = "officer"
    else:
        rule = LAW[s.law_enforcement.label]
        role = "law"
    if rule is None:
        return []
    return [Spec(role, rule.professions, rule.standings, rule.ages, rule.tags)]


def _keeper_spec(place: NotablePlace, index: int, *, role: str = "keeper") -> Spec:
    standings, ages, tags = FAMILY_RULES[family_of(place.kind)]
    flags = place_flags(place)
    return Spec(
        role,
        (KEEPERS[place.kind],),
        standings,
        ages,
        tags,
        place=index,
        together="together" in flags or "children" in flags,
        children="children" in flags,
        worship=place.group == "worship",
    )


def _worship_place(s: Settlement) -> int | None:
    """The notable place whose keeper also leads worship, if there is one."""
    main = s.worship_places[0]
    worship = [i for i, p in enumerate(s.notable_places) if p.group == "worship"]
    same_kind = [i for i in worship if s.notable_places[i].kind == main]
    if same_kind:
        return same_kind[0]
    if main in ENTRIES:
        same_family = [i for i in worship if family_of(s.notable_places[i].kind) == family_of(main)]
        return same_family[0] if same_family else None
    return worship[0] if worship else None


def key_specs(s: Settlement, rng: random.Random) -> list[Spec]:
    """Who holds each role: leadership, order, worship and one keeper per notable place."""
    specs = _leadership_specs(s, rng) + _law_specs(s)
    merged: int | None = None
    if s.worship_places:
        merged = _worship_place(s)
        if merged is not None:
            specs.append(_keeper_spec(s.notable_places[merged], merged, role="worship"))
        else:
            specs.append(
                Spec(
                    "worship",
                    (WORSHIP[s.worship_places[0]],),
                    WORSHIP_STANDINGS,
                    WORSHIP_AGES,
                    ("priest",),
                    worship=True,
                )
            )
    for i, place in enumerate(s.notable_places):
        if i != merged:
            specs.append(_keeper_spec(place, i))
    return specs


# -- the builder ---------------------------------------------------------------


@dataclass
class _Housing:
    """What the map still has room for: people per district and in total."""

    districts: list
    left: dict[int, int] = field(default_factory=dict)
    total: int | None = None

    def room(self, index: int) -> int:
        d = self.districts[index]
        if d.inhabitants is None:
            return MAX_MEMBERS if self.total is None else min(MAX_MEMBERS, self.total)
        cap = self.left[index]
        return min(cap, MAX_MEMBERS, self.total if self.total is not None else cap)

    def take(self, index: int, count: int) -> None:
        if self.districts[index].inhabitants is not None:
            self.left[index] -= count
        if self.total is not None:
            self.total -= count


class _Builder:
    def __init__(self, s: Settlement, population: int | None):
        self.s = s
        self.rng = derived_rng(s.seed if s.seed is not None else 0, "society")
        self.names = NamePool(self.rng)
        self.cap = standing_cap(s.wealth.label)
        self.used: dict[str, set[tuple[str, str]]] = {
            "trait": set(),
            "want": set(),
            "secret": set(),
        }
        self.people: list[Person] = []
        self.families: list[Family] = []
        districts = s.districts
        housing_total = population
        if districts and all(d.inhabitants is not None for d in districts):
            housing_total = sum(d.inhabitants or 0 for d in districts)
            if population is not None:
                housing_total = min(housing_total, population)
        self.housing = _Housing(
            districts,
            {i: d.inhabitants for i, d in enumerate(districts) if d.inhabitants is not None},
            housing_total,
        )

    # texts
    def _pick(
        self, kind: str, general, by_role, tags: tuple[str, ...], gender: str
    ) -> LocalizedText:
        pool = list(general)
        special = [x for t in tags for x in by_role.get(t, [])]
        taken = self.used[kind]
        if special and self.rng.random() < ROLE_TEXT_CHANCE:
            fresh = [x for x in special if x not in taken] or special
        else:
            fresh = [x for x in pool if x not in taken] or pool
        choice = self.rng.choice(fresh)
        taken.add(choice)
        return agree_pair(choice, gender)

    # districts
    def _place_family(self, spec: Spec, standings: list[str]) -> tuple[str, int | None, int] | None:
        """(standing, district, room) for a new family; None if the map has no room."""
        districts = self.s.districts
        if not districts:
            room = (
                MAX_MEMBERS if self.housing.total is None else min(MAX_MEMBERS, self.housing.total)
            )
            if room < 1:
                return None
            return self._weighted_standing(standings), None, room
        order = list(standings)
        extra = [s for s in ("common", "craft", "poor", "merchant", "noble") if s not in order]
        for group in (order, [e for e in extra if self._standing_ok(e)]):
            pool = list(group)
            while pool:
                standing = self._weighted_standing(pool)
                pool.remove(standing)
                options = [
                    (i, district_fit(standing, spec.role, d))
                    for i, d in enumerate(districts)
                    if self.housing.room(i) >= 1 and (d.inhabitants is None or d.inhabitants > 0)
                ]
                options = [(i, w) for i, w in options if w > 0]
                if options:
                    index = self.rng.choices([i for i, _ in options], [w for _, w in options])[0]
                    return standing, index, self.housing.room(index)
        return None

    def _standing_ok(self, standing: str) -> bool:
        return STANDING_RANK[standing] <= self.cap

    def _weighted_standing(self, standings: list[str]) -> str:
        weights = [4, 2, 1, 1, 1][: len(standings)]
        return self.rng.choices(standings, weights)[0]

    # people
    def _make_person(
        self, spec: Spec, member: FamilyMember, family: Family, district: int | None
    ) -> Person:
        gender = member.gender
        prof = self.rng.choice(spec.professions)
        person = Person(
            id=slug(member.name),
            name=member.name,
            gender=gender,
            age=member.age,
            family=family.id,
            profession=prof.text(gender),
            role=spec.role,
            trait=self._pick("trait", TRAITS, ROLE_TRAITS, spec.tags, gender),
            motivation=self._pick("want", MOTIVATIONS, ROLE_MOTIVATIONS, spec.tags, gender),
            secret=self._pick("secret", SECRETS, ROLE_SECRETS, spec.tags, gender),
            district=district,
            place=spec.place,
        )
        member.person = person.id
        return person

    def _try_share(self, spec: Spec) -> bool:
        """Take the place of an unclaimed relative in a family that fits the role."""
        allowed = allowed_standings(spec.standings, self.cap)
        candidates: list[tuple[Family, FamilyMember]] = []
        for family in self.families:
            if family.standing not in allowed:
                continue
            for m in family.members:
                if m.person is not None or m.kinship in ("head", "grandchild"):
                    continue
                if not spec.ages[0] <= m.age <= spec.ages[1]:
                    continue
                if m.kinship == "child" and m.age < 18:
                    continue
                if spec.children and not any(
                    o.kinship == "child" and o is not m for o in family.members
                ):
                    continue
                candidates.append((family, m))
        if not candidates:
            return False
        family, member = self.rng.choice(candidates)
        self.people.append(self._make_person(spec, member, family, family.district))
        return True

    def _found_family(self, spec: Spec) -> bool:
        standings = allowed_standings(spec.standings, self.cap)
        placed = self._place_family(spec, standings)
        if placed is None:
            return False
        standing, district, room = placed
        gender = self.rng.choice("fm")
        age = self.rng.randint(*spec.ages)
        surname = self.names.surname()
        head_name = f"{self.names.given(gender)} {surname}"
        draft = compose(
            gender,
            age,
            surname,
            self.names,
            self.rng,
            room,
            together=spec.together,
            children=spec.children,
            worship=spec.worship,
        )
        head = FamilyMember(head_name, gender, age, "head")
        note = LocalizedText()
        if draft.alone:
            note = agree_pair(alone_reason(age, spec.worship, self.rng), gender)
        family = Family(
            id=f"family-{surname.lower()}",
            surname=surname,
            standing=standing,
            head=slug(head_name),
            members=sort_members([head, *draft.members]),
            district=district,
            note=note,
        )
        if district is not None:
            self.housing.take(district, len(family.members))
        elif self.housing.total is not None:
            self.housing.total -= len(family.members)
        self.families.append(family)
        self.people.append(self._make_person(spec, head, family, district))
        return True

    def build(self, specs: list[Spec]) -> Society:
        share = SHARE_CHANCE[self.s.settlement_type]
        for spec in specs:
            if self.families and self.rng.random() < share and self._try_share(spec):
                continue
            self._found_family(spec)
        return Society(self.people, self.families)


def build_society(settlement: Settlement, population: int | None = None) -> Society:
    """The key characters of ``settlement`` and their families.

    ``population`` is the inhabitants of the map, when there is a city profile; the people
    never outnumber it, nor the inhabitants of the district they live in.
    """
    builder = _Builder(settlement, population)
    specs = key_specs(settlement, builder.rng)
    return builder.build(specs)
