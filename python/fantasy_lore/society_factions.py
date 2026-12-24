"""Factions and the relations between people and factions (step 2 of the society).

``add_factions`` runs after ``build_society`` with a random stream of its own
(``derived_rng(seed, "factions")``), so the people and families of step 1, and every other
field, are exactly what they were. It only reads them: the leader and the members of a faction
are people that already exist, and no person is created.

A kind of faction has a predicate on the data (``ELIGIBLE``, which compares labels from the
tables, never their descriptions) and a fit for each person (``fit``): the leader is the person
who fits best, and nobody leads two factions. The number of factions follows the type
(``COUNTS``). A criminal group follows the crime rate (``crime_level``) and is hidden unless it
is the underworld that rules. Relations are chosen after the factions: each faction gets one, each key
character gets one with somebody outside the family, and the total stays near two per faction
plus one per key character.
"""

import random
import re
from dataclasses import dataclass

from . import tables
from .content import current, visible
from .dice import derived_rng
from .faction_agreement import grammar, said
from .faction_goals import ALL_KINDS, GOALS, KINDS, METHODS, NEW_KINDS, public_goals
from .faction_names import NAMES
from .i18n import LocalizedText
from .map_rules import NOBLE_FACTIONS, allowed, lacks, noble_denied
from .models import Entry, Faction, Person, Settlement, SettlementType
from .places import family_of
from .society_factions_10 import CRIME_KINDS, WEIGHT, is_public
from .society_factions_10 import eligible as eligible_10
from .society_factions_10 import fit as fit_10
from .society_family import WEALTH_TIER
from .society_relations import build_relations

T = SettlementType

# Number of factions per type (the least and the most)
COUNTS: dict[SettlementType, tuple[int, int]] = {
    T.VILLAGE: (0, 1),
    T.TRADING_POST: (1, 2),
    T.FORTIFICATION: (1, 2),
    T.VILLA: (2, 3),
    T.CITY: (3, 4),
    T.CAPITAL: (5, 6),
}
# Content version 10: about twice as many factions
COUNTS_10: dict[SettlementType, tuple[int, int]] = {
    T.VILLAGE: (1, 3),
    T.TRADING_POST: (2, 4),
    T.FORTIFICATION: (2, 4),
    T.VILLA: (4, 6),
    T.CITY: (6, 9),
    T.CAPITAL: (10, 14),
}
# The kind that is typical of each type: it is always eligible, so the minimum can be filled
TYPICALS: dict[SettlementType, tuple[str, ...]] = {
    T.VILLAGE: ("farmers",),
    T.TRADING_POST: ("caravaneers",),
    T.FORTIFICATION: ("veterans",),
    T.VILLA: ("household", "farmers"),
    T.CITY: ("burghers",),
    T.CAPITAL: ("court", "burghers"),
}
TYPICAL = {t: kinds[0] for t, kinds in TYPICALS.items()}
SIZE_RANK = {
    T.VILLAGE: 0,
    T.TRADING_POST: 1,
    T.FORTIFICATION: 2,
    T.VILLA: 2,
    T.CITY: 3,
    T.CAPITAL: 4,
}

# -- labels of the tables ----------------------------------------------------------------------


def _labels(table) -> list[str]:
    out = []
    for row in table:
        entry = row[1]
        while isinstance(entry, tuple):
            entry = entry[0]
        out.append(entry.label if isinstance(entry, Entry) else entry)
    return out


# The labels of the crime rate of each type, from the lowest to the highest
CRIME_ORDER: dict[SettlementType, list[str]] = {
    T.VILLAGE: _labels(tables.VILLAGE_CRIME_RATE),
    T.TRADING_POST: _labels(tables.TRADING_POST_CRIME_RATE)[::-1],
    T.FORTIFICATION: _labels(tables.FORTIFICATION_CRIME_RATE),
    T.VILLA: _labels(tables.COMMON_CRIME_RATE),
    T.CITY: _labels(tables.COMMON_CRIME_RATE),
    T.CAPITAL: _labels(tables.COMMON_CRIME_RATE),
}


def crime_level(s: Settlement) -> int:
    """0 (the lowest rate of the type) to 4 (the highest)."""
    order = CRIME_ORDER[s.settlement_type]
    index = order.index(s.crime_rate.label)
    return round(index * 4 / (len(order) - 1))


# Shops and services that tell a trade (labels of the shop and service tables)
CRAFT_TRADES = frozenset({
    "Blacksmith", "Armor Smith", "Armorer", "Weaponsmith", "Carpenter", "Mason", "Potter",
    "Weaver", "Tailor", "Leatherworker", "Baker", "Butcher", "Cooper", "Jeweler", "Tinker",
    "Artist", "Miller",
})  # fmt: skip
MONEY_TRADES = frozenset({
    "Bank", "Banking", "Banking Houses", "Moneylender", "Caravan Master",
})  # fmt: skip
MONEY_SPECIALTIES = frozenset({"Trade Hub", "Commercial Hub"})
SCHOLAR_TRADES = frozenset({
    "Library", "Scribe", "Mage's Tower", "Mage Shop", "Mages Guild", "Scholars", "Alchemist",
    "Artificer",
})  # fmt: skip
SCHOLAR_SPECIALTIES = frozenset({"Academic Center", "Cultural Center"})
GUARD_SERVICES = frozenset({"Hired Blades", "Guard Hire", "Guard Companies"})
NOBLE_RULERS = frozenset({
    "Hereditary ruler", "Hereditary elder", "Local lord/lady", "Monarchy", "Absolute Monarchy",
    "Constitutional Monarchy", "Empire", "Council of Houses", "Local Noble", "Royal Officer",
})  # fmt: skip
HOSTILE = frozenset({"Hostile", "Unfriendly", "Cold"})
UNDERWORLD = "Criminal/Underworld"


def _stock(s: Settlement) -> set[str]:
    return set(s.shops) | set(s.services)


def _wealth_tier(s: Settlement) -> int:
    return WEALTH_TIER.get(s.wealth.label, 2)


def _noble_people(s: Settlement) -> bool:
    return any(f.standing == "noble" for f in s.society.families)


def eligible(kind: str, s: Settlement) -> bool:
    """Whether the data of the settlement supports a faction of this kind."""
    stock = _stock(s)
    if kind in NOBLE_FACTIONS and noble_denied(s):
        return False  # no noble house on the map: no house, no court, no household
    if kind == "guild":
        return bool(stock & CRAFT_TRADES) and not lacks(s, "craftsman_workshop")
    if kind == "merchants":
        return not lacks(s, "merchant_house") and (
            bool(stock & MONEY_TRADES)
            or s.specialty.label in MONEY_SPECIALTIES
            or (s.leadership.label == "Merchant prince")
        )
    if kind == "noble":
        return s.leadership.label in NOBLE_RULERS or _noble_people(s)
    if kind == "temple":
        return bool(s.worship_places)
    if kind == "criminal":
        return crime_level(s) >= 1
    if kind == "guard":
        return (
            s.settlement_type is T.FORTIFICATION
            or bool(stock & GUARD_SERVICES)
            or s.law_enforcement.label not in ("", "None")
        )
    if kind == "scholars":
        return bool(stock & SCHOLAR_TRADES) or s.specialty.label in SCHOLAR_SPECIALTIES
    if kind == "popular":
        return _wealth_tier(s) <= 1 or s.attitude.label in HOSTILE
    if kind in NEW_KINDS:
        return current() >= 10 and eligible_10(
            kind,
            s,
            stock,
            SIZE_RANK[s.settlement_type],
            crime_level(s),
            _wealth_tier(s),
            eligible("noble", s),
        )
    return kind in TYPICALS[s.settlement_type]


# -- the people ---------------------------------------------------------------------------------


@dataclass
class _Info:
    person: Person
    standing: str
    place_family: str


def _infos(s: Settlement) -> dict[str, _Info]:
    families = {f.id: f for f in s.society.families}
    out = {}
    for p in s.society.people:
        pf = family_of(s.notable_places[p.place].kind) if p.place is not None else ""
        out[p.id] = _Info(p, families[p.family].standing, pf)
    return out


LEADERS = ("ruler", "councillor", "informal_leader")


def _fit_guild(info: _Info, s: Settlement) -> int:
    role, pf = info.person.role, info.place_family
    keeper = role == "keeper"
    if role in ("ruler", "law", "officer", "worship"):
        return 0
    if keeper and pf in ("smith", "craft"):
        return 5
    if keeper and pf in ("food", "stores", "healer"):
        return 3
    return 2 if info.standing == "craft" else 0


def _fit_merchants(info: _Info, s: Settlement) -> int:
    role, pf, standing = info.person.role, info.place_family, info.standing
    keeper = role == "keeper"
    if keeper and pf == "bank":
        return 6
    if keeper and pf in ("travel", "stores", "craft", "food"):
        return 4 if standing in ("merchant", "noble") else 3
    if keeper and pf in ("inn", "tavern", "stables"):
        return 2
    return 2 if standing == "merchant" and role in LEADERS else 0


def _fit_noble(info: _Info, s: Settlement) -> int:
    role = info.person.role
    if info.standing == "noble":
        return {"ruler": 6, "councillor": 5}.get(role, 3)
    if role == "ruler" and s.leadership.label in NOBLE_RULERS:
        return 4
    return 0


def _fit_temple(info: _Info, s: Settlement) -> int:
    return 6 if info.person.role == "worship" else 0


def _fit_criminal(info: _Info, s: Settlement) -> int:
    role = info.person.role
    if s.leadership.label == UNDERWORLD:
        return 9 if role == "ruler" else 0
    if role != "keeper":
        return 0
    base = {"intrigue": 6, "tavern": 4, "inn": 3, "stables": 3, "travel": 3, "food": 2}
    return base.get(info.place_family, 1) + (1 if info.standing in ("poor", "common") else 0)


def _fit_guard(info: _Info, s: Settlement) -> int:
    role = info.person.role
    if role in ("law", "officer"):
        return 6
    if role == "keeper" and info.place_family == "guards":
        return 5
    if s.settlement_type is T.FORTIFICATION and role in ("ruler", "councillor"):
        return 3
    return 0


def _fit_scholars(info: _Info, s: Settlement) -> int:
    keeper = info.person.role == "keeper"
    pf = info.place_family
    if keeper and pf in ("mage", "library", "scribe"):
        return 5
    return 2 if keeper and pf in ("healer", "temple") else 0


def _fit_popular(info: _Info, s: Settlement) -> int:
    role = info.person.role
    if role == "informal_leader":
        return 6
    if role in ("ruler", "law", "officer", "worship"):
        return 0
    if info.standing in ("poor", "common"):
        return 3
    return 1 if role == "keeper" else 0


# The eight original kinds, one function each
BASE_FIT = {
    "guild": _fit_guild,
    "merchants": _fit_merchants,
    "noble": _fit_noble,
    "temple": _fit_temple,
    "criminal": _fit_criminal,
    "guard": _fit_guard,
    "scholars": _fit_scholars,
    "popular": _fit_popular,
}


def fit(kind: str, info: _Info, s: Settlement) -> int:
    """How well a person fits to lead a faction of ``kind`` (0 when not at all)."""
    role = info.person.role
    if kind in NEW_KINDS:
        return fit_10(kind, role, info.place_family, info.standing, info.person.profession.en)
    if kind in BASE_FIT:
        return BASE_FIT[kind](info, s)
    # the kinds typical of a type take almost anybody: the minimum can always be filled
    if role in ("law", "officer") and kind != "veterans":
        return 0
    return TYPICAL_FIT[kind](info, s)


def _typical_farmers(info: _Info, s: Settlement) -> int:
    base = 3 if info.person.role in LEADERS else 0
    if info.person.role == "keeper":
        base = 3 if info.place_family in ("food", "stores", "stables", "healer") else 2
    return base + (1 if info.standing in ("common", "craft") else 0) or 1


def _typical_caravaneers(info: _Info, s: Settlement) -> int:
    if info.place_family == "travel":
        return 6
    return {"stables": 4, "stores": 3, "inn": 2}.get(info.place_family, 1)


def _typical_veterans(info: _Info, s: Settlement) -> int:
    role = info.person.role
    if role == "officer":
        return 6
    if role in ("ruler", "councillor"):
        return 5
    return 3 if info.place_family in ("smith", "guards") else 1


def _typical_household(info: _Info, s: Settlement) -> int:
    role = info.person.role
    if role == "ruler":
        return 5
    return 4 if role == "councillor" else 2 if info.person.role == "keeper" else 1


def _typical_burghers(info: _Info, s: Settlement) -> int:
    role = info.person.role
    if role == "councillor":
        return 4
    if role == "ruler":
        return 3
    return 3 if info.standing in ("merchant", "craft") else 1


def _typical_court(info: _Info, s: Settlement) -> int:
    role = info.person.role
    if role in ("ruler", "councillor"):
        return 5
    return 4 if info.standing == "noble" else 1


TYPICAL_FIT = {
    "farmers": _typical_farmers,
    "caravaneers": _typical_caravaneers,
    "veterans": _typical_veterans,
    "household": _typical_household,
    "burghers": _typical_burghers,
    "court": _typical_court,
}

# The common kinds have these weights; the one typical of the type weighs 4
KIND_WEIGHT = {
    "guild": 3, "merchants": 3, "noble": 2, "temple": 3, "criminal": 0, "guard": 2,
    "scholars": 2, "popular": 2,
}  # fmt: skip
CRIME_WEIGHT = (0, 1, 3, 5, 9)
MAX_MEMBERSHIPS = 2


@dataclass
class _Draft:
    kind: str
    leader: str
    members: list[str]
    public: bool


def _choose_kinds(s: Settlement, rng: random.Random, infos: dict[str, _Info]) -> list[_Draft]:
    newest = current() >= 10
    low, high = (COUNTS_10 if newest else COUNTS)[s.settlement_type]
    if not infos:
        return []
    count = rng.randint(low, high)
    level = crime_level(s)
    kinds = [
        k
        for k in (ALL_KINDS if newest else KINDS)
        if eligible(k, s) and any(fit(k, i, s) for i in infos.values())
    ]
    weights = {
        k: (
            CRIME_WEIGHT[level]
            if k == "criminal"
            else CRIME_WEIGHT[level] / 2
            if k in CRIME_KINDS
            else 4
            if k == TYPICAL[s.settlement_type]
            else WEIGHT[k]
            if k in NEW_KINDS
            else KIND_WEIGHT.get(k, 1)
        )
        for k in kinds
    }
    chosen: list[str] = []
    if "criminal" in kinds and level == 4 and count:
        chosen.append("criminal")
    typical = TYPICAL[s.settlement_type]
    if typical in kinds and count and typical not in chosen and rng.random() < 0.5:
        chosen.append(typical)
    chosen = chosen[:count]
    # a rival house needs the house it rivals: it is drawn only once a noble house is chosen
    pool = [k for k in kinds if k not in chosen and weights[k] > 0 and k != "rival_house"]
    rival = "rival_house" in kinds and weights["rival_house"] > 0
    while len(chosen) < count and pool:
        kind = rng.choices(pool, [weights[k] for k in pool])[0]
        pool.remove(kind)
        chosen.append(kind)
        if kind == "noble" and rival:
            pool.append("rival_house")
    spare = [k for k in kinds if k not in chosen and k != "rival_house"]
    rng.shuffle(spare)
    drafts: list[_Draft] = []
    leaders: set[str] = set()

    def candidates(kind: str) -> dict[str, int]:
        scores = {pid: fit(kind, i, s) for pid, i in infos.items() if pid not in leaders}
        return {pid: score for pid, score in scores.items() if score > 0}

    # the kinds with the fewest people to lead them choose first
    queue = sorted(chosen, key=lambda k: len(candidates(k)))
    while queue and len(drafts) < count:
        kind = queue.pop(0)
        options = candidates(kind)
        if not options:
            if spare:
                queue.append(spare.pop())
            continue
        leader = rng.choices(list(options), [options[c] ** 2 for c in options])[0]
        leaders.add(leader)
        # a den of thieves is known to exist; who runs the gang behind it is not
        public = kind != "criminal" or s.leadership.label == UNDERWORLD
        if kind in NEW_KINDS:
            public = is_public(kind, rng)
        drafts.append(_Draft(kind, leader, [], public))
        if len(drafts) < low and not queue and spare:
            queue.append(spare.pop())
    return drafts


def _members(
    drafts: list[_Draft], s: Settlement, infos: dict[str, _Info], rng: random.Random
) -> None:
    memberships = {pid: 0 for pid in infos}
    leaders = {d.leader for d in drafts}
    for d in drafts:
        memberships[d.leader] += 1
    for d in drafts:
        want = min(rng.choice([0, 1, 1, 2, 2, 3, 4]), max(0, len(infos) - 2 - len(d.members)))
        leader_family = infos[d.leader].person.family
        pool: dict[str, int] = {}
        for pid, info in infos.items():
            if pid in leaders or memberships[pid] >= MAX_MEMBERSHIPS:
                continue
            score = fit(d.kind, info, s)
            if d.kind == "noble" and info.person.family == leader_family:
                score += 3
            if d.kind == "criminal" and d.public is False and info.person.role in ("ruler",):
                score = 0
            if score > 0:
                pool[pid] = score
        while len(d.members) < want and pool:
            pid = rng.choices(list(pool), [pool[k] ** 2 for k in pool])[0]
            del pool[pid]
            d.members.append(pid)
            memberships[pid] += 1


def _influence(d: _Draft, s: Settlement, info: _Info, rng: random.Random) -> int:
    if d.kind == "criminal":
        base = max(1, crime_level(s) + (1 if crime_level(s) == 4 else 0))
    else:
        tier = _wealth_tier(s)
        base = 2 + (1 if tier >= 3 else 0) - (1 if tier == 0 else 0)
        base += 1 if SIZE_RANK[s.settlement_type] >= 3 else 0
        if d.kind == "popular":
            base -= 1
    role = info.person.role
    base += 1 if role in ("ruler", "councillor") else 0
    base += rng.choice((-1, 0, 0, 1))
    return max(1, min(5, base))


def _name_of(kind: str, used: set[str], place_names: set[str], rng: random.Random):
    pool = [
        (en, es)
        for en, es in visible(NAMES[kind])
        if en not in used and en.lower() not in place_names and es.lower() not in place_names
    ]
    return rng.choice(pool)


def _slug(en: str) -> str:
    return "faction-" + re.sub(r"[^a-z0-9]+", "-", en.lower().removeprefix("the ")).strip("-")


def add_factions(s: Settlement) -> None:
    """Build the factions and relations of ``s.society`` (step 2)."""
    if not s.society.people:
        return
    rng = derived_rng(s.seed if s.seed is not None else 0, "factions")
    infos = _infos(s)
    drafts = _choose_kinds(s, rng, infos)
    _members(drafts, s, infos, rng)
    place_names = {n.lower() for p in s.notable_places for n in (p.name.en, p.name.es)}
    used: set[str] = set()
    factions: list[Faction] = []
    for d in drafts:
        en, es = _name_of(d.kind, used, place_names, rng)
        used.add(en)
        goals = public_goals(d.kind) if d.public else visible(GOALS[d.kind])
        goals = [g for g in goals if allowed(s, g[1])]
        goal = rng.choice(goals)
        method = rng.choice([m for m in visible(METHODS[d.kind]) if allowed(s, m[0])])
        # From content version 15 a goal or a method agrees with the name of its faction
        own = {"f": grammar(es)}
        goal_es, method_es = said(goal[2], own), said(method[1], own)
        factions.append(
            Faction(
                id=_slug(en),
                kind=d.kind,
                name=LocalizedText(en, es),
                leader=d.leader,
                members=list(d.members),
                goal=LocalizedText(goal[1], goal_es),
                method=LocalizedText(method[0], method_es),
                influence=_influence(d, s, infos[d.leader], rng),
                public=d.public,
            )
        )
    _ruler_not_weakest(factions, infos)
    _spread_influence(factions, infos, crime_level(s))
    s.society.factions = factions
    s.society.relations = build_relations(s, rng, infos)


def _spread_influence(factions: list[Faction], infos: dict[str, _Info], crime: int) -> None:
    """At most one faction has influence 5 and two share any other level above the lowest (from
    content version 10, one faction in five in a settlement with more than ten).

    Those that do not fit go down a level. The faction of the ruler keeps its place before the
    rest, then the criminals where crime is at its highest, then the order of the list.
    """

    def rank(f: Faction) -> int:
        if infos[f.leader].person.role == "ruler":
            return 0
        return 1 if f.kind == "criminal" and crime == 4 else 2

    # from version 10 a large settlement lets more factions share a level (one in five)
    share = max(2, -(-len(factions) // 5)) if current() >= 10 else 2
    for level in range(5, 1, -1):
        here = sorted((f for f in factions if f.influence == level), key=rank)
        for f in here[(share // 2 if share > 2 else 1) if level == 5 else share :]:
            f.influence = level - 1


def _ruler_not_weakest(factions: list[Faction], infos: dict[str, _Info]) -> None:
    """The faction that the ruler leads is never the weakest one."""
    ruled = [f for f in factions if infos[f.leader].person.role == "ruler"]
    others = [f for f in factions if f not in ruled]
    if not ruled or not others:
        return
    floor = min(f.influence for f in others) + 1
    for f in ruled:
        f.influence = max(f.influence, min(5, floor))
