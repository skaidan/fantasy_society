"""The relations between the people and the factions of a settlement.

``build_relations`` follows ``add_factions``: each faction gets a relation with another faction
(or, with none to pair it with, with a person who leads), each key character gets one with
somebody outside the family, and the total stays near two per faction plus one per key
character. A pair has at most one relation, so no pair is both allied and rival. Between a
quarter and a half of the relations are secret: always blackmail and shared secrets, those that
touch a hidden faction, and as many others as it takes.
"""

import math
import random
from dataclasses import dataclass

from .content import visible
from .faction_goals import GOALS
from .i18n import LocalizedText
from .map_rules import allowed
from .models import Faction, Person, Relation, Settlement
from .relation_reasons import ALWAYS_SECRET, DIRECTED, PAIRS, REASONS
from .relation_render import allows, render_reason

# The kinds that need the texts of the people to allow them, see ``relation_render.FORBIDDEN``
KIND_WEIGHT = {
    "alliance": 3.0, "debt": 3.0, "rivalry": 3.0, "old_grudge": 2.0, "loyalty": 2.0,
    "love": 1.2, "blackmail": 1.0, "shared_secret": 1.0,
}  # fmt: skip
HOSTILE_KINDS = ("rivalry", "old_grudge", "blackmail")
ADULT = 18
PERSON, FACTION = "person", "faction"


def theme_of(faction: Faction) -> str:
    """The theme of the goal of a faction (money, land, faith, order, secrets or folk)."""
    return next(t for t, en, _ in GOALS[faction.kind] if en == faction.goal.en)


@dataclass
class _Rel:
    source: str
    source_type: str
    target: str
    target_type: str
    kind: str
    pair: str
    secret: bool = False


def _key(r: _Rel) -> frozenset:
    return frozenset({(r.source_type, r.source), (r.target_type, r.target)})


class _Builder:
    def __init__(self, s: Settlement, rng: random.Random, infos: dict) -> None:
        self.allows = allows
        self.s = s
        self.rng = rng
        self.people: dict[str, Person] = {p.id: p for p in s.society.people}
        self.factions: dict[str, Faction] = {f.id: f for f in s.society.factions}
        self.family_of = {p.id: p.family for p in s.society.people}
        self.spouses = {
            f.id for f in s.society.families if any(m.kinship == "spouse" for m in f.members)
        }
        self.rels: list[_Rel] = []
        self.paired: set[frozenset] = set()
        self.cap = 2 * len(self.factions) + len(self.people)

    # who is in a faction
    def inside(self, person_id: str, faction: Faction) -> bool:
        return person_id == faction.leader or person_id in faction.members

    def free(self, a: tuple[str, str], b: tuple[str, str]) -> bool:
        return a != b and frozenset({a, b}) not in self.paired

    def add(self, r: _Rel) -> None:
        self.rels.append(r)
        self.paired.add(_key(r))

    def involved(self, ident: str, kind: str) -> bool:
        return any(
            (r.source == ident and r.source_type == kind)
            or (r.target == ident and r.target_type == kind)
            for r in self.rels
        )

    # eligibility of a pair of people for a kind
    def person_ok(self, kind: str, a: Person, b: Person) -> bool:
        if a.family == b.family:
            return False
        if kind == "love":
            if min(a.age, b.age) < ADULT:
                return False
            if a.family in self.spouses or b.family in self.spouses:
                return False
        if kind in ("love", "shared_secret", "blackmail"):
            for person in (a, b):
                if not self.allows(kind if kind != "blackmail" else "shared_secret", person):
                    return False
        return not (kind == "debt" and not self.allows("debt", a))

    def pick_pp_kind(self, a: Person, b: Person) -> str:
        kinds = [k for k in KIND_WEIGHT if "pp" in PAIRS[k] and self.person_ok(k, a, b)]
        return self.rng.choices(kinds, [KIND_WEIGHT[k] for k in kinds])[0]

    def link_people(self, a: Person, b: Person) -> bool:
        if not self.free((PERSON, a.id), (PERSON, b.id)) or a.family == b.family:
            return False
        kind = self.pick_pp_kind(a, b)
        first, second = (a, b)
        if kind in DIRECTED and self.rng.random() < 0.5:
            first, second = b, a
        elif kind not in DIRECTED and first.id > second.id:
            first, second = second, first
        self.add(_Rel(first.id, PERSON, second.id, PERSON, kind, "pp"))
        return True

    # faction bonds
    def faction_kinds(self, f: Faction, g: Faction) -> list[str]:
        kinds = [k for k in KIND_WEIGHT if "ff" in PAIRS[k]]
        if theme_of(f) != theme_of(g):
            kinds.remove("rivalry")
        if {f.leader, *f.members} & {g.leader, *g.members}:
            # nobody belongs to two groups that are at odds
            kinds = [k for k in kinds if k not in HOSTILE_KINDS]
        return kinds

    def link_factions(self, f: Faction, g: Faction) -> bool:
        if not self.free((FACTION, f.id), (FACTION, g.id)):
            return False
        kinds = self.faction_kinds(f, g)
        kind = self.rng.choices(kinds, [KIND_WEIGHT[k] for k in kinds])[0]
        first, second = (f, g)
        if kind in DIRECTED and self.rng.random() < 0.5:
            first, second = g, f
        elif first.id > second.id:
            first, second = second, first
        self.add(_Rel(first.id, FACTION, second.id, FACTION, kind, "ff"))
        return True

    def link_faction_person(self, f: Faction, p: Person) -> bool:
        """A bond between a faction and a person who is not in it."""
        if self.inside(p.id, f) or not self.free((FACTION, f.id), (PERSON, p.id)):
            return False
        options: list[tuple[str, str]] = []  # (kind, pair)
        for kind in KIND_WEIGHT:
            if "fp" in PAIRS[kind]:
                options.append((kind, "fp"))
            if "pf" in PAIRS[kind] and (kind != "debt" or self.allows("debt", p)):
                options.append((kind, "pf"))
        if f.kind == "criminal":
            options = [o for o in options if o[0] != "loyalty"]
        kind, pair = self.rng.choices(options, [KIND_WEIGHT[k] for k, _ in options])[0]
        if pair == "fp":
            self.add(_Rel(f.id, FACTION, p.id, PERSON, kind, "fp"))
        else:
            self.add(_Rel(p.id, PERSON, f.id, FACTION, kind, "pf"))
        return True

    def covered(self, person_id: str) -> bool:
        return self.involved(person_id, PERSON)

    # the whole
    def build(self) -> list[_Rel]:
        factions = list(self.factions.values())
        people = list(self.people.values())
        self._bind_factions(factions, people)
        self._bind_gang_and_order(factions, people)
        self._bind_people(factions, people)
        self._add_extra(factions, people)
        self.secrecy()
        return self.rels

    def _bind_factions(self, factions: list[Faction], people: list[Person]) -> None:
        """Every faction has a bond with another faction, or with who rules."""
        rng = self.rng
        leading = [p for p in people if p.role in ("ruler", "councillor", "informal_leader")]
        for f in factions:
            if self.involved(f.id, FACTION):
                continue
            others = [
                g for g in factions if g is not f and self.free((FACTION, f.id), (FACTION, g.id))
            ]
            unbound = [g for g in others if not self.involved(g.id, FACTION)]
            done = False
            for g in rng.sample(unbound or others, len(unbound or others)):
                if self.link_factions(f, g):
                    done = True
                    break
            if done:
                continue
            candidates = [p for p in leading if not self.inside(p.id, f)] or [
                p for p in people if not self.inside(p.id, f)
            ]
            for p in rng.sample(candidates, len(candidates)):
                if self.link_faction_person(f, p):
                    break

    def _bind_gang_and_order(self, factions: list[Faction], people: list[Person]) -> None:
        """The head of the guard and the head of a hidden gang know each other."""
        rng = self.rng
        gangs = [f for f in factions if f.kind == "criminal" and not f.public]
        order = [p for p in people if p.role in ("law", "officer")]
        if gangs and order and rng.random() < 0.45:
            boss = self.people[gangs[0].leader]
            if self.free((PERSON, boss.id), (PERSON, order[0].id)):
                kinds = [
                    k
                    for k in ("blackmail", "shared_secret", "old_grudge")
                    if self.person_ok(k, boss, order[0])
                ]
                if kinds:
                    self.add(_Rel(boss.id, PERSON, order[0].id, PERSON, rng.choice(kinds), "pp"))

    def _bind_people(self, factions: list[Faction], people: list[Person]) -> None:
        """Every key character has a bond with somebody outside the family, when anybody is."""
        rng = self.rng
        for p in rng.sample(people, len(people)):
            if self.covered(p.id):
                continue
            if factions and rng.random() < 0.25:
                options = [f for f in factions if not self.inside(p.id, f)]
                if options and self.link_faction_person(rng.choice(options), p):
                    continue
            partners = [
                q
                for q in people
                if q.family != p.family and self.free((PERSON, p.id), (PERSON, q.id))
            ]
            lonely = [q for q in partners if not self.covered(q.id)]
            for q in rng.sample(lonely or partners, len(lonely or partners)):
                if self.link_people(p, q):
                    break

    def _add_extra(self, factions: list[Faction], people: list[Person]) -> None:
        """A few more, within the cap."""
        rng = self.rng
        extra = rng.randint(0, max(1, len(factions)))
        for _ in range(extra * 3):
            if len(self.rels) >= self.cap or extra <= 0:
                break
            if factions and rng.random() < 0.5 and len(factions) > 1:
                f, g = rng.sample(factions, 2)
                extra -= int(self.link_factions(f, g))
            elif len(people) > 1:
                a, b = rng.sample(people, 2)
                extra -= int(self.link_people(a, b))

    def secrecy(self) -> None:
        """Between a quarter and a half of the relations are secret."""
        rng = self.rng
        while len(self.rels) < 2 and self.add_known():
            pass
        n = len(self.rels)
        hidden_factions = {f.id for f in self.factions.values() if not f.public}
        forced = [
            r
            for r in self.rels
            if r.kind in ALWAYS_SECRET
            or (r.source_type == FACTION and r.source in hidden_factions)
            or (r.target_type == FACTION and r.target in hidden_factions)
        ]
        low, high = math.ceil(n / 4), n // 2
        # too many secrets: blackmail and shared secrets turn into plain bonds, and when that
        # is not enough there are more known relations between people
        while len(forced) > high:
            kept = [
                r
                for r in forced
                if r.kind in ALWAYS_SECRET and (r.pair == "pp" or self.target_public(r))
            ]
            if kept:
                r = rng.choice(kept)
                self.soften(r)
                forced.remove(r)
                continue
            if not self.add_known():
                break
            n = len(self.rels)
            high = n // 2
        low, high = math.ceil(n / 4), n // 2
        for r in forced:
            r.secret = True
        want = rng.randint(low, high) if low <= high else low
        rest = [r for r in self.rels if not r.secret]
        rng.shuffle(rest)
        for r in rest[: max(0, want - len(forced))]:
            r.secret = True

    def target_public(self, r: _Rel) -> bool:
        """A bond of a public faction (the only fp that can be softened)."""
        return r.pair == "fp" and self.factions[r.source].public

    def soften(self, r: _Rel) -> None:
        """Turn a blackmail or a shared secret into a bond that can be known."""
        if r.pair == "fp":
            r.kind = self.rng.choice(("alliance", "rivalry", "old_grudge"))
            return
        a, b = self.people[r.source], self.people[r.target]
        kinds = [
            k
            for k in KIND_WEIGHT
            if "pp" in PAIRS[k] and k not in ALWAYS_SECRET and self.person_ok(k, a, b)
        ]
        r.kind = self.rng.choices(kinds, [KIND_WEIGHT[k] for k in kinds])[0]
        if r.kind not in DIRECTED and r.source > r.target:
            r.source, r.target = r.target, r.source

    def add_known(self) -> bool:
        """One more relation between two people, of a kind that is not a secret."""
        people = list(self.people.values())
        if len(people) < 2:
            return False
        for _ in range(40):
            a, b = self.rng.sample(people, 2)
            if not self.free((PERSON, a.id), (PERSON, b.id)) or a.family == b.family:
                continue
            kinds = [
                k
                for k in KIND_WEIGHT
                if "pp" in PAIRS[k] and k not in ALWAYS_SECRET and self.person_ok(k, a, b)
            ]
            kind = self.rng.choices(kinds, [KIND_WEIGHT[k] for k in kinds])[0]
            self.add(_Rel(a.id, PERSON, b.id, PERSON, kind, "pp"))
            return True
        return False

    def spare(self, r: _Rel) -> bool:
        """True when taking ``r`` away leaves everybody it joins with another bond."""
        for ident, kind in ((r.source, r.source_type), (r.target, r.target_type)):
            if (
                sum(
                    1
                    for x in self.rels
                    if x is not r
                    and (
                        (x.source, x.source_type) == (ident, kind)
                        or (x.target, x.target_type) == (ident, kind)
                    )
                )
                == 0
            ):
                return False
        return True


def build_relations(s: Settlement, rng: random.Random, infos: dict) -> list[Relation]:
    """The relations of the settlement, with their reasons and whether they are known."""
    builder = _Builder(s, rng, infos)
    drafts = builder.build()
    people, factions = builder.people, builder.factions
    taken: set[tuple[str, str, int]] = set()
    relations: list[Relation] = []
    for r in drafts:
        source = people[r.source] if r.source_type == PERSON else factions[r.source]
        target = people[r.target] if r.target_type == PERSON else factions[r.target]
        reasons = visible(REASONS[r.kind, r.pair])
        usable = [i for i, text in enumerate(reasons) if allowed(s, text[0])]
        fresh = [i for i in usable if (r.kind, r.pair, i) not in taken] or usable
        index = rng.choice(fresh)
        taken.add((r.kind, r.pair, index))
        reason: LocalizedText = render_reason(r.kind, r.pair, index, source, target)
        relations.append(
            Relation(
                source=r.source,
                source_type=r.source_type,
                target=r.target,
                target_type=r.target_type,
                kind=r.kind,
                reason=reason,
                known=not r.secret,
            )
        )
    return relations
