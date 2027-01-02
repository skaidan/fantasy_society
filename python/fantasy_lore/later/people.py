"""Births, deaths, marriages, departures and arrivals, and who takes over what is left.

Nothing is left dangling: whoever is gone is taken out of the families, the census, the factions,
the relations, the rumours, the notices and the festivals at once. When a key character goes,
another person of the same sheet (or a newcomer) takes their office.
"""

from __future__ import annotations

from ..i18n import LocalizedText, euphony_es
from ..models import Family, FamilyMember, Household, Person, Resident
from ..society.build import agree_pair
from ..society.factions import crime_level
from ..society.family import MAX_MEMBERS, slug
from ..society.notables import NOTABLES
from ..society.roles import professions
from ..society.secrets import SECRETS
from ..society.traits import TRAITS
from ..society.wants import MOTIVATIONS
from . import texts_people as texts
from .affairs import names_someone
from .lines import fill, join, pairs
from .state import State

ADULT = 18

# kinship of the others once <heir> (by their kinship to the old head) heads the family
HEIR_KINSHIP = {
    "spouse": {"child": "child", "grandchild": "grandchild"},
    "child": {"spouse": "parent", "child": "sibling"},
    "sibling": {"sibling": "sibling", "parent": "parent"},
}

KIN_WORDS = {
    "sibling": (("brother", "sister"), ("hermano", "hermana")),
    "parent": (("father", "mother"), ("padre", "madre")),
    "child": (("son", "daughter"), ("hijo", "hija")),
}


# -- who takes over ----------------------------------------------------------------------------


def _heirs(state: State, family: Family, dead: Person) -> list[FamilyMember]:
    """The adults who can head the family after its head, the likeliest first."""
    found = []
    for heir in family.members:
        kinds = HEIR_KINSHIP.get(heir.kinship)
        if heir.name == dead.name or heir.age < ADULT or kinds is None:
            continue
        others = [m for m in family.members if m.name not in (dead.name, heir.name)]
        if all(m.kinship in kinds for m in others):
            found.append(heir)
    order = ("spouse", "child", "sibling")
    return sorted(found, key=lambda m: (m.gender != dead.gender, order.index(m.kinship), -m.age))


def can_go(state: State, family: Family, member: FamilyMember) -> bool:
    """Whether this member can die or leave without the family falling into nonsense."""
    if member.age < ADULT or member.name in state.born:
        return False
    if member.kinship != "head":
        return True
    if len(family.members) == 1:
        return True
    person = state.person(member.name)
    return person is not None and bool(_heirs(state, family, person))


def _profession(person: Person, gender: str) -> LocalizedText:
    if gender == person.gender:
        return person.profession
    # The notables of the larger settlements keep their professions in their own table.
    for prof in (*professions(), *(notable.prof for notable in NOTABLES)):
        if prof.text(person.gender) == person.profession:
            return prof.text(gender)
    return person.profession


def _new_person(state: State, old: Person, member: FamilyMember, family: Family) -> Person:
    rng = state.rng
    return Person(
        id=slug(member.name),
        name=member.name,
        gender=member.gender,
        age=member.age,
        family=family.id,
        profession=_profession(old, member.gender),
        role=old.role,
        trait=agree_pair(rng.choice(TRAITS), member.gender),
        motivation=agree_pair(rng.choice(MOTIVATIONS), member.gender),
        secret=agree_pair(rng.choice(SECRETS), member.gender),
        district=family.district,
        place=old.place,
    )


def _remove_member(state: State, family: Family, name: str) -> None:
    family.members = [m for m in family.members if m.name != name]
    if not family.members:
        state.s.society.families.remove(family)
    elif len(family.members) == 1:
        gender = family.members[0].gender
        family.note = fill(pairs(texts.ALONE_NOTE)[0], gender=gender)
    state.census_remove(name)


def depart(state: State, family: Family, member: FamilyMember) -> LocalizedText:
    """Take somebody out of the sheet; the words say who takes over, when somebody must."""
    person = state.person(member.name)
    heir: Person | None = None
    if person is not None:
        heir = _successor(state, person, family)
    _remove_member(state, family, member.name)
    state.gone.add(member.name)
    forget(state, member.name, member.person, heir)
    if person is None or heir is None:
        return LocalizedText()
    return state.picker.line(
        texts.SUCCESSION, {"heir": heir.name, "prof": heir.profession}, heir.gender
    )


def _successor(state: State, dead: Person, family: Family) -> Person:
    """Whoever takes the office of ``dead``, put in their place in the list of people."""
    people = state.s.society.people
    if family.head == dead.id:
        member = _heirs(state, family, dead)[0] if len(family.members) > 1 else None
        if member is not None:
            kinds = HEIR_KINSHIP[member.kinship]
            for other in family.members:
                if other.name not in (dead.name, member.name):
                    other.kinship = kinds[other.kinship]
            member.kinship = "head"
            family.members.sort(key=lambda m: m.kinship != "head")
            if member.person is not None:  # a key character already: the office goes elsewhere
                family.head = member.person
                return _newcomer(state, dead, family.standing, family.district)
    else:
        found = [
            m
            for m in family.members
            if m.person is None and m.age >= ADULT and m.gender == dead.gender
        ]
        member = found[0] if found else None
    if member is None:
        return _newcomer(state, dead, family.standing, family.district)
    heir = _new_person(state, dead, member, family)
    people[people.index(dead)] = heir
    member.person = heir.id
    if family.head == dead.id:
        family.head = heir.id
    for household in state.s.society.census:
        for resident in household.members:
            if resident.name == member.name:
                resident.person = heir.id
    return heir


def _newcomer(state: State, dead: Person, standing: str, district: int | None) -> Person:
    """Nobody at home can take the office: somebody of the same sex, with a household of their
    own."""
    surname = state.surname()
    age = state.rng.randint(25, 50)
    member = FamilyMember(state.full_name(dead.gender, surname), dead.gender, age, "head")
    family = Family(
        id=f"family-{slug(surname)}",
        surname=surname,
        standing=standing,
        head=slug(member.name),
        members=[member],
        district=district,
        note=fill(pairs(texts.ALONE_NOTE)[0], gender=dead.gender),
    )
    member.person = family.head
    state.s.society.families.append(family)
    heir = _new_person(state, dead, member, family)
    state.s.society.people[state.s.society.people.index(dead)] = heir
    if state.s.society.census:
        resident = Resident(member.name, member.gender, age, "head", heir.profession)
        resident.person = heir.id
        state.s.society.census.append(Household(family.id, surname, standing, [resident], district))
    return heir


def forget(state: State, name: str, ident: str | None, heir: Person | None) -> None:
    """Every mention of somebody who is gone, outside the families and the list of people."""
    s = state.s
    society = s.society
    if ident is not None:
        for faction in list(society.factions):
            if faction.leader == ident:
                if heir is None:
                    continue
                faction.leader = heir.id
                faction.members = [m for m in faction.members if m != heir.id]
            faction.members = [m for m in faction.members if m != ident]
        society.relations = [r for r in society.relations if ident not in (r.source, r.target)]
    society.relations = [r for r in society.relations if name not in r.reason.en]
    for festival in s.festivals:
        if festival.leader_kind == "person" and (
            festival.leader_id == ident or name in festival.leader.en
        ):
            if heir is None:
                festival.leader, festival.leader_kind, festival.leader_id = LocalizedText(), "", ""
            else:
                festival.leader = LocalizedText(
                    f"{heir.name} ({heir.profession.en})",
                    euphony_es(f"{heir.name} ({heir.profession.es})"),
                )
                festival.leader_id = heir.id
    s.hooks = [h for h in s.hooks if not names_someone((h.rumour, h.truth), {name})]
    if s.notices is not None:
        s.notices.items = [
            n
            for n in s.notices.items
            if n.poster_id != (ident or name)
            and not names_someone((n.title, n.text, n.signed, n.truth, n.place), {name})
        ]


# -- the events --------------------------------------------------------------------------------


def _victim(state: State, ages: int = ADULT) -> tuple[Family, FamilyMember] | None:
    found = [(f, m) for f, m in state.members() if m.age >= ages and can_go(state, f, m)]
    return state.rng.choice(found) if found else None


def death(state: State) -> bool:
    rng = state.rng
    causes = {"illness": 4, "accident": 3, "hazard": 2, "old": 4}
    if crime_level(state.s) >= 3:
        causes["violence"] = 3
    weather = state.s.weather
    hazard = weather is not None and any(
        e.season == state.season_of_year and e.hazard for e in weather.seasons
    )
    if not hazard:
        del causes["hazard"]
    cause = rng.choices(list(causes), list(causes.values()))[0]
    victim = _victim(state, 60 if cause == "old" else ADULT)
    if victim is None:
        return False
    family, member = victim
    block = getattr(texts, f"DEATH_{cause.upper()}")
    line = state.picker.line(block, {"name": member.name, "age": str(member.age)}, member.gender)
    secret = None
    if cause == "violence":
        kin = {m.name for m in family.members}
        suspects = [p for p in state.s.society.people if p.name not in kin]
        if suspects:
            killer = rng.choice(suspects).name
            secret = LocalizedText(
                f"{member.name} was killed by {killer}, who has a story ready for that night.",
                f"A {member.name} l{'a' if member.gender == 'f' else 'o'} mató {killer}, que tiene "
                "preparada una versión para esa noche.",
            )
    state.say("death", join(line, depart(state, family, member)), secret)
    return True


def leaving(state: State) -> bool:
    victim = _victim(state)
    if victim is None:
        return False
    family, member = victim
    line = state.picker.line(texts.LEAVING, {"name": member.name}, member.gender)
    state.say("leaving", join(line, depart(state, family, member)))
    return True


def _couple(family: Family) -> tuple[FamilyMember, FamilyMember] | None:
    """(mother, father) when the family has a pair of head and spouse that can have a child."""
    pair = [m for m in family.members if m.kinship in ("head", "spouse")]
    if len(pair) != 2 or {m.gender for m in pair} != {"f", "m"}:
        return None
    mother, father = sorted(pair, key=lambda m: m.gender)
    return (mother, father) if ADULT <= mother.age <= 44 else None


def birth(state: State) -> bool:
    found = [
        (f, couple)
        for f in state.s.society.families
        if len(f.members) < MAX_MEMBERS
        and (couple := _couple(f)) is not None
        and couple[0].name not in state.done
    ]
    if not found:
        return False
    family, (mother, father) = state.rng.choice(found)
    gender = state.rng.choice("fm")
    head = next(m for m in family.members if m.kinship == "head")
    child = FamilyMember(state.full_name(gender, head.name.split(" ", 1)[1]), gender, 0, "child")
    family.members.append(child)
    family.note = LocalizedText()
    state.born[child.name] = state.season
    state.done.add(mother.name)  # one birth a mother in the time told
    state.census_add(family.id, Resident(child.name, gender, 0, "child"))
    slots = {
        "child": child.name,
        "mother": mother.name,
        "father": father.name,
        "family": family.surname,
    }
    state.say("birth", state.picker.line(texts.BIRTHS, slots, gender))
    return True


def _single(state: State, family: Family, member: FamilyMember) -> bool:
    if not 18 <= member.age <= 55 or member.name in state.born:
        return False
    if member.kinship == "spouse":
        return False
    return member.kinship != "head" or all(m.kinship != "spouse" for m in family.members)


def marriage(state: State) -> bool:
    singles = [(f, m) for f, m in state.members() if _single(state, f, m)]
    hosts = [(f, m) for f, m in singles if m.kinship == "head" and len(f.members) < MAX_MEMBERS]
    matches = [
        (a, b)
        for b in hosts
        for a in singles
        if a[1].kinship != "head"
        and a[0].id != b[0].id
        and a[1].gender != b[1].gender
        and abs(a[1].age - b[1].age) <= 18
    ]
    if not matches:
        return False
    (old, mover), (new, partner) = state.rng.choice(matches)
    slots = {"a": mover.name, "b": partner.name, "family": new.surname}
    state.say("marriage", state.picker.line(texts.MARRIAGES, slots, mover.gender))
    _remove_member(state, old, mover.name)
    mover.kinship = "spouse"
    new.members.insert(1, mover)
    new.note = LocalizedText()
    state.census_add(
        new.id, Resident(mover.name, mover.gender, mover.age, "spouse", person=mover.person)
    )
    person = state.person(mover.name)
    if person is not None:
        person.family, person.district = new.id, new.district
    return True


def arrival(state: State) -> bool:
    rng = state.rng
    found = []
    for family in state.s.society.families:
        if len(family.members) >= MAX_MEMBERS:
            continue
        head = next((m for m in family.members if m.kinship == "head"), None)
        if head is not None and head.age >= ADULT:
            found.append((family, head))
    if not found:
        return False
    family, head = rng.choice(found)
    kind = "sibling"
    if head.age <= 55 and rng.random() < 0.3:
        kind = "parent"
    elif head.age >= 40 and rng.random() < 0.5:
        kind = "child"
    low, high = {
        "sibling": (max(ADULT, head.age - 10), head.age + 10),
        "parent": (head.age + 18, head.age + 30),
        "child": (ADULT, head.age - 18),
    }[kind]
    age = rng.randint(low, max(low, high))
    gender = rng.choice("fm")
    name = state.full_name(gender, head.name.split(" ", 1)[1])
    family.members.append(FamilyMember(name, gender, age, kind))
    family.note = LocalizedText()
    state.census_add(family.id, Resident(name, gender, age, kind))
    en, es = (pair[1 if gender == "f" else 0] for pair in KIN_WORDS[kind])
    slots = {"name": name, "head": head.name, "kin": LocalizedText(en, es)}
    state.say("arrival", state.picker.line(texts.ARRIVALS, slots, gender))
    return True
