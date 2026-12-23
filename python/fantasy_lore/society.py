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

from .content import current, settlement_key, visible
from .dice import derived_rng
from .i18n import LocalizedText
from .map_rules import NOBLE_ROLES, noble_chance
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
    settlement_cap,
    slug,
    sort_members,
)
from .society_notables_10 import pick_notables
from .society_prof_more import (
    FORTIFICATION_COUNCIL_ALTS,
    KEEPER_ALTS,
    LAW_ALTS,
    LEADERSHIP_ALTS,
    OFFICER_ALTS,
    WORSHIP_ALTS,
    alternative,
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
    alts: tuple[Prof, ...] = ()  # other professions of the slot, from content version 11
    slot: str = ""  # what tells this slot from another (the key of the stable pick)


def _leadership_specs(s: Settlement, rng: random.Random) -> list[Spec]:
    label = s.leadership.label
    if s.settlement_type is SettlementType.FORTIFICATION and label == "Council":
        rule: Rule = FORTIFICATION_COUNCIL
    else:
        rule = LEADERSHIP[label]
    role = {"ruler": "ruler", "council": "councillor", "informal": "informal_leader"}[rule.kind]
    count = rng.randint(3, 5) if rule.kind == "council" else 1
    alts = (
        FORTIFICATION_COUNCIL_ALTS
        if rule is FORTIFICATION_COUNCIL
        else LEADERSHIP_ALTS.get(label, ())
    )
    return [
        Spec(
            role,
            rule.professions,
            rule.standings,
            rule.ages,
            rule.tags,
            alts=alts,
            slot=f"leader.{label}",
        )
        for _ in range(count)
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
    alts = (
        OFFICER_ALTS if rule is FORTIFICATION_OFFICER else LAW_ALTS.get(s.law_enforcement.label, ())
    )
    return [
        Spec(
            role,
            rule.professions,
            rule.standings,
            rule.ages,
            rule.tags,
            alts=alts,
            slot=f"law.{role}",
        )
    ]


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
        alts=KEEPER_ALTS.get(place.kind, ()),
        slot=f"keeper.{place.kind}",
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


# Secrets that a job that reads and writes rules out
ILLITERATE = "has never learned to read well"
READING_ROLES = ("ruler", "councillor", "law", "officer", "worship")
READING_FAMILIES = ("scribe", "library", "bank", "mage", "temple")
# Habits that a ruler nobody has seen in public cannot have (hook leader_crown)
UNSEEN_RULER = ("receives petitioners standing", "goes out alone at dawn")


def _adapt_to_hooks(specs: list[Spec], s: Settlement, hook_keys: frozenset[str]) -> None:
    """Keep the data of the key characters true to the rumours chosen for the settlement.

    leader_family needs a ruler with an adult child (the heir who will not inherit);
    leader_crown needs a ruler who is not seen in public. Whatever reads or writes for a living
    cannot hide that they never learned to.
    """
    for spec in specs:
        family = family_of(s.notable_places[spec.place].kind) if spec.place is not None else ""
        if spec.role in READING_ROLES or family in READING_FAMILIES:
            spec.forbid_secret += (ILLITERATE,)
        if spec.role != "ruler":
            continue
        if "leader_family" in hook_keys and spec.ages[1] >= 40:
            spec.heir = True
            spec.together = True
            spec.ages = (max(spec.ages[0], 40), spec.ages[1])
        if "leader_crown" in hook_keys:
            spec.forbid_trait += UNSEEN_RULER


def key_specs(
    s: Settlement, rng: random.Random, hook_keys: frozenset[str] = frozenset()
) -> list[Spec]:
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
                    alts=WORSHIP_ALTS.get(s.worship_places[0], ()),
                    slot=f"worship.{s.worship_places[0]}",
                )
            )
    for i, place in enumerate(s.notable_places):
        if i != merged:
            specs.append(_keeper_spec(place, i))
    if current() >= 10:
        # well-known residents with no office: more people who can lead a faction
        for n in pick_notables(s.settlement_type, rng):
            specs.append(Spec("informal_leader", (n.prof,), n.standings, n.ages, n.tags))
    _adapt_to_hooks(specs, s, hook_keys)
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
            return MAX_MEMBERS
        return min(self.left[index], MAX_MEMBERS)

    def take(self, index: int | None, count: int) -> None:
        if index is not None and self.districts[index].inhabitants is not None:
            self.left[index] -= count
        if self.total is not None:
            self.total -= count


LEADING = ("ruler", "councillor", "informal_leader")


class _Builder:
    def __init__(self, s: Settlement, population: int | None):
        self.s = s
        self.rng = derived_rng(s.seed if s.seed is not None else 0, "society")
        self.names = NamePool(self.rng)
        # the chance of a noble family has a stream of its own: the society moves only where one is founded
        self.noble_rng = derived_rng(s.seed if s.seed is not None else 0, "society-noble")
        self.cap = settlement_cap(s)
        self.used: dict[str, set[tuple[str, str]]] = {
            "trait": set(),
            "want": set(),
            "secret": set(),
        }
        self.people: list[Person] = []
        self.families: list[Family] = []
        self.dropped: list[Spec] = []
        districts = s.districts
        total = population
        if districts and all(d.inhabitants is not None for d in districts):
            total = sum(d.inhabitants or 0 for d in districts)
            if population is not None:
                total = min(total, population)
        self.housing = _Housing(
            districts,
            {i: d.inhabitants for i, d in enumerate(districts) if d.inhabitants is not None},
            total,
        )

    # texts
    def _pick(
        self, kind: str, general, by_role, tags: tuple[str, ...], gender: str, forbid=()
    ) -> LocalizedText:
        def allowed(pair) -> bool:
            return not any(pair[0].startswith(f) for f in forbid)

        pool = [x for x in visible(general) if allowed(x)]
        special = [x for t in tags for x in visible(by_role.get(t, [])) if allowed(x)]
        taken = self.used[kind]
        if special and self.rng.random() < ROLE_TEXT_CHANCE:
            fresh = [x for x in special if x not in taken] or special
        else:
            fresh = [x for x in pool if x not in taken] or pool
        choice = self.rng.choice(fresh)
        taken.add(choice)
        return agree_pair(choice, gender)

    # homes
    def _room(self, index: int | None, reserve: int) -> int:
        """Members a new family may have: what the district and the map leave, keeping one
        place for each key character still to come."""
        room = MAX_MEMBERS if index is None else self.housing.room(index)
        total = self.housing.total
        if total is not None:
            room = min(room, max(total - reserve, min(total, 1)))
        return room

    def _homes(self, standing: str, spec: Spec, need: int, reserve: int) -> list[tuple[int, int]]:
        found = []
        for i, d in enumerate(self.s.districts):
            if d.inhabitants == 0 or self._room(i, reserve) < need:
                continue
            weight = district_fit(standing, spec.role, d)
            if weight > 0:
                found.append((i, weight))
        # a household that lives where the keeper works (the story says so), when it can
        home = self._workplace(spec)
        if home is not None and any(i == home for i, _ in found):
            return [(i, w) for i, w in found if i == home]
        return found

    def _workplace(self, spec: Spec) -> int | None:
        """The district of the place whose story needs the keeper's household, if the map
        says where the place is."""
        if spec.place is None or not (spec.together or spec.children):
            return None
        return self.s.notable_places[spec.place].district

    def _place_family(
        self, spec: Spec, standings: list[str], need: int, reserve: int
    ) -> tuple[str, int | None, int] | None:
        """(standing, district, room) for a new family with room for ``need`` people, or None.

        Standings are tried in order of preference and never above the best the role allows;
        a ruler that finds no fitting district gets a home in any with room.
        """
        if not self.s.districts:
            room = self._room(None, reserve)
            if room < need:
                return None
            return self._weighted_standing(standings), None, room
        top = max(STANDING_RANK[x] for x in standings)
        extra = [
            x
            for x in STANDING_RANK
            if x not in standings and STANDING_RANK[x] <= min(top, self.cap)
        ]
        for group in (standings, extra):
            pool = list(group)
            while pool:
                standing = self._weighted_standing(pool)
                pool.remove(standing)
                options = self._homes(standing, spec, need, reserve)
                if options:
                    index = self.rng.choices([i for i, _ in options], [w for _, w in options])[0]
                    return standing, index, self._room(index, reserve)
        if spec.role in LEADING:
            anywhere = [
                i
                for i, d in enumerate(self.s.districts)
                if d.inhabitants != 0 and self._room(i, reserve) >= need
            ]
            if anywhere:
                index = self.rng.choice(anywhere)
                return standings[0], index, self._room(index, reserve)
        return None

    def _weighted_standing(self, standings: list[str]) -> str:
        weights = [4, 2, 1, 1, 1][: len(standings)]
        return self.rng.choices(standings, weights)[0]

    # people
    def _make_person(
        self, spec: Spec, member: FamilyMember, family: Family, district: int | None
    ) -> Person:
        gender = member.gender
        prof = self.rng.choice(visible(spec.professions))
        if spec.alts:  # content version 11: another profession that fits the slot, no dice
            where = f"{settlement_key(self.s)}/prof.{spec.slot}/{len(self.people)}"
            prof = alternative(prof, spec.alts, where)
        person = Person(
            id=slug(member.name),
            name=member.name,
            gender=gender,
            age=member.age,
            family=family.id,
            profession=prof.text(gender),
            role=spec.role,
            trait=self._pick("trait", TRAITS, ROLE_TRAITS, spec.tags, gender, spec.forbid_trait),
            motivation=self._pick("want", MOTIVATIONS, ROLE_MOTIVATIONS, spec.tags, gender),
            secret=self._pick(
                "secret", SECRETS, ROLE_SECRETS, spec.tags, gender, spec.forbid_secret
            ),
            district=district,
            place=spec.place,
        )
        member.person = person.id
        return person

    def _try_share(self, spec: Spec) -> bool:
        """Take the place of an unclaimed relative in a family that fits the role."""
        if spec.heir:
            return False
        allowed = allowed_standings(spec.standings, self.cap)
        candidates: list[tuple[Family, FamilyMember]] = []
        home = self._workplace(spec)
        for family in self.families:
            if family.standing not in allowed or (home is not None and family.district != home):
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

    def _may_be_noble(self, spec: Spec, standings: list[str]) -> bool:
        """With noble estates on the map, a family of noble standing is possible for a role
        that would not give one (drawn from a stream of its own, so the rest of the society
        moves only where a noble family is founded)."""
        m = self.s.map
        if m is None or not m.count("noble_estate") or spec.role not in NOBLE_ROLES:
            return False
        if "noble" in standings or self.cap < STANDING_RANK["noble"]:
            return False
        return self.noble_rng.random() < noble_chance(m.count("noble_estate"))

    def _found_family(self, spec: Spec, reserve: int, *, relaxed: bool = False) -> bool:
        need = 2 if (spec.together or spec.children) and not relaxed else 1
        standings = allowed_standings(spec.standings, self.cap)
        if self._may_be_noble(spec, standings):
            standings.append("noble")
        placed = self._place_family(spec, standings, need, reserve)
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
            together=spec.together and not relaxed,
            children=spec.children and not relaxed,
            worship=spec.worship,
            heir=spec.heir and not relaxed,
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
        self.housing.take(district, len(family.members))
        self.families.append(family)
        self.people.append(self._make_person(spec, head, family, district))
        return True

    def build(self, specs: list[Spec]) -> Society:
        share = SHARE_CHANCE[self.s.settlement_type]
        for i, spec in enumerate(specs):
            reserve = len(specs) - i - 1
            if self.families and self.rng.random() < share and self._try_share(spec):
                continue
            if self._found_family(spec, reserve):
                continue
            # No room for the household that the story asks for: share one, or give way
            if (spec.together or spec.children) and self._try_share(spec):
                continue
            if not self._found_family(spec, reserve, relaxed=True):
                self.dropped.append(spec)
        return Society(self.people, self.families)


def build_society(
    settlement: Settlement,
    population: int | None = None,
    hook_keys: frozenset[str] = frozenset(),
) -> Society:
    """The key characters of ``settlement`` and their families.

    ``population`` is the inhabitants of the map, when there is a city profile; the people
    never outnumber it, nor the inhabitants of the district they live in. ``hook_keys`` are the
    keys of the rumours chosen for the settlement: the data of the people never contradicts them.

    When even the relaxed search finds no room (a map with fewer places than key characters)
    the last key characters are left out; rulers are placed first and always get a home.
    """
    builder = _Builder(settlement, population)
    specs = key_specs(settlement, builder.rng, hook_keys)
    return builder.build(specs)
