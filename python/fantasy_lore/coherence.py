"""Optional coherence rules (phase 8): no odd combinations of fields.

Off by default, because they change the data of a seed. With ``coherent=True`` everything is
rolled exactly as without it and ``apply_coherence`` then fixes the fields that contradict each
other, with no new dice: a field that breaks a rule moves to the nearest allowed entry of its own
table (``constrained_entry``, the same function the map rules use) and a list item that breaks a
rule is dropped. A field that no rule touches stays as the same seed gives it without the option.

Stage: after the rolls and after the map rules (``apply_profile``), before the name, the notable
places, the rumours, the society and the lore, so everything written afterwards tells the
corrected story.

The world (``world.rules``) wins too: a field it fixed (the location, the leadership of a state's
city, the specialty it sets) is never moved, and the rule that would move it is skipped.

The map wins. The rules run after the map rules and never change what the map fixed (the
location, the districts, the worship places, the inns and taverns, the walls, markets and noble
estates): a rule that meets such a field moves the other side of the contradiction. When a rule
moves leadership or law it also keeps the map rules (no noble government without a noble estate,
no "None" law with a guardhouse, no strongest law without one).

Rules are checked in the order of ``RULES``. A rule that moves a field picks only entries that
every rule about that field accepts, so a later rule never breaks an earlier one;
``violations`` lists the rules a settlement breaks and is empty after ``apply_coherence``.

| id                          | fields              | rule                                              |
|-----------------------------|---------------------|---------------------------------------------------|
| theocracy_needs_worship     | leadership          | a theocracy has a place of worship                 |
| no_ruler_no_strong_law      | law_enforcement     | nobody rules: no strongest law                     |
| poor_no_luxury              | shops, services     | a poor place has no jeweller, bank or grand inn    |
| religious_needs_worship     | specialty           | a religious specialty has a place of worship       |
| specialty_needs_places      | specialty           | hospitality needs a bed, food and drink a kitchen  |
| fishing_needs_water         | specialty           | a fishing village is by water                      |
| mining_needs_rock           | specialty           | a mining village is in rock                        |
| forestry_needs_forest       | specialty           | a forestry village is not in desert, ice or caves  |
| harbor_needs_water          | landmarks           | a harbour complex is by a river or the sea         |
"""

from collections.abc import Callable
from dataclasses import dataclass

from . import tables
from .maps import (
    LAW_TABLES,
    LEADERSHIP_TABLES,
    NO_LAW,
    NOBLE_GOVERNMENTS,
    STRONGEST_LAW,
    constrained_entry,
    noble_denied,
)
from .maps.rules import _entries
from .models import CapitalDetails, Entry, Settlement, SettlementType
from .profile_rules import RIVER_LOCATIONS, WATER_LOCATIONS

T = SettlementType

# -- the data of the rules (labels as they are in tables.py; the tests check each one exists) ----

THEOCRACY = "Theocracy"
# Leadership entries that say nobody rules
NO_RULER = frozenset({"No leader", "Anarcho-syndicalist commune", "No formal leader"})

# Wealth entries that are poor, by type (the types that have none are absent)
POOR_WEALTH: dict[SettlementType, frozenset[str]] = {
    T.TRADING_POST: frozenset({"No resources", "Impoverished"}),
    T.VILLA: frozenset({"Poor"}),
    T.CITY: frozenset({"Poor"}),
}
# What a poor place cannot afford: nobody there has the money to keep it going
LUXURY_SHOPS = frozenset({"Jeweler", "Bank"})
LUXURY_SERVICES = frozenset({"Banking", "Banking Houses", "Grand Inns"})

# Specialties of a faith, by type, and the places of worship they need
RELIGIOUS_SPECIALTY: dict[SettlementType, str] = {
    T.VILLA: "Religious",
    T.CITY: "Religious Capital",
    T.CAPITAL: "Religious Center",
}
# Trading post specialties that need establishments (any one of them, among shops and services)
SPECIALTY_NEEDS: dict[str, frozenset[str]] = {
    "Hospitality": frozenset({"Inn", "Lodging", "Tavern"}),
    "Food and beverage": frozenset({"Baker", "Butcher", "Tavern"}),
}

# Village production and the locations where it can be done
_VILLAGE_LOCATIONS = frozenset(e.label for e in _entries(tables.VILLAGE_LOCATION))
FISHING_LOCATIONS = RIVER_LOCATIONS | WATER_LOCATIONS | {"Swamp"}
MINING_LOCATIONS = frozenset({"Mountains", "Underground", "Valley"})
FORESTRY_LOCATIONS = _VILLAGE_LOCATIONS - {"Desert", "Underground", "Tundra"}
PRODUCTION_LOCATIONS: dict[str, frozenset[str]] = {
    "Fishing": frozenset(FISHING_LOCATIONS),
    "Mining": MINING_LOCATIONS,
    "Forestry": FORESTRY_LOCATIONS,
}

HARBOR = "Harbor Complex"
HARBOR_LOCATIONS = frozenset(RIVER_LOCATIONS | WATER_LOCATIONS)

SPECIALTY_TABLES: dict[SettlementType, list] = {
    T.TRADING_POST: tables.TRADING_POST_SPECIALTY,
    T.VILLAGE: tables.VILLAGE_PRODUCTION,
    T.VILLA: tables.VILLA_FOCUS,
    T.CITY: tables.CITY_SPECIALTY,
    T.CAPITAL: tables.CAPITAL_SPECIALTY,
    T.FORTIFICATION: tables.FORTIFICATION_SPECIALTY,
}


# -- what each field accepts (all the rules about it, so a later rule keeps an earlier one) ------


def _establishments(s: Settlement) -> set[str]:
    return {*s.shops, *s.services}


def _specialty_fits(s: Settlement) -> Callable[[str], bool]:
    """Whether a specialty label is accepted by every rule about the specialty."""
    kind = s.settlement_type
    have = _establishments(s)
    location = s.location.label

    def fits(label: str) -> bool:
        if label == RELIGIOUS_SPECIALTY.get(kind) and not s.worship_places:
            return False
        if (
            kind is T.TRADING_POST
            and label in SPECIALTY_NEEDS
            and not SPECIALTY_NEEDS[label] & have
        ):
            return False
        if kind is T.VILLAGE and label in PRODUCTION_LOCATIONS:
            return location in PRODUCTION_LOCATIONS[label]
        return True

    return fits


def _leadership_fits(s: Settlement) -> Callable[[str], bool]:
    noble_no = noble_denied(s)

    def fits(label: str) -> bool:
        if label == THEOCRACY and not s.worship_places:
            return False
        return not (noble_no and label in NOBLE_GOVERNMENTS)  # the map rules stay true

    return fits


def _law_fits(s: Settlement) -> Callable[[str], bool]:
    strongest = STRONGEST_LAW.get(s.settlement_type, frozenset())
    ruled = s.leadership.label not in NO_RULER
    counted = s.map is not None and not s.map.mapless  # a map-less burg has no counts to trust
    guardhouse = counted and s.map is not None and s.map.count("guardhouse") > 0
    no_guardhouse = counted and not guardhouse

    def fits(label: str) -> bool:
        if not ruled and label in strongest:
            return False
        if guardhouse and label == NO_LAW:
            return False
        return not (no_guardhouse and label in strongest)

    return fits


# -- the rules ---------------------------------------------------------------------------------


@dataclass(frozen=True)
class Rule:
    """One coherence rule. ``broken`` says whether a settlement breaks it; ``fix`` repairs it."""

    id: str
    fields: tuple[str, ...]
    reason: str
    broken: Callable[[Settlement], bool]
    fix: Callable[[Settlement], None]


def _move_leadership(s: Settlement) -> None:
    entries = _entries(LEADERSHIP_TABLES[s.settlement_type])
    s.leadership = constrained_entry(s.leadership, entries, _leadership_fits(s))


def _move_law(s: Settlement) -> None:
    entries = _entries(LAW_TABLES[s.settlement_type])
    s.law_enforcement = constrained_entry(s.law_enforcement, entries, _law_fits(s))


def _move_specialty(s: Settlement) -> None:
    entries: list[Entry] = _entries(SPECIALTY_TABLES[s.settlement_type])
    s.specialty = constrained_entry(s.specialty, entries, _specialty_fits(s))


def _is_poor(s: Settlement) -> bool:
    return s.wealth.label in POOR_WEALTH.get(s.settlement_type, frozenset())


def _luxuries(s: Settlement) -> bool:
    return _is_poor(s) and bool(set(s.shops) & LUXURY_SHOPS or set(s.services) & LUXURY_SERVICES)


def _drop_luxuries(s: Settlement) -> None:
    s.shops = [x for x in s.shops if x not in LUXURY_SHOPS]
    s.services = [x for x in s.services if x not in LUXURY_SERVICES]


def _specialty_broken(accepts: Callable[[Settlement], bool]) -> Callable[[Settlement], bool]:
    """A rule about the specialty is broken when the current one fails its own predicate."""
    return lambda s: bool(s.specialty.label) and not accepts(s)


def _religious_ok(s: Settlement) -> bool:
    return s.specialty.label != RELIGIOUS_SPECIALTY.get(s.settlement_type) or bool(s.worship_places)


def _needs_ok(s: Settlement) -> bool:
    need = SPECIALTY_NEEDS.get(s.specialty.label)
    return (
        s.settlement_type is not T.TRADING_POST or need is None or bool(need & _establishments(s))
    )


def _production_ok(production: str) -> Callable[[Settlement], bool]:
    def ok(s: Settlement) -> bool:
        if s.settlement_type is not T.VILLAGE or s.specialty.label != production:
            return True
        return s.location.label in PRODUCTION_LOCATIONS[production]

    return ok


def _harbor_broken(s: Settlement) -> bool:
    d = s.details
    return (
        isinstance(d, CapitalDetails)
        and HARBOR in d.landmarks
        and s.location.label not in HARBOR_LOCATIONS
    )


def _drop_harbor(s: Settlement) -> None:
    if isinstance(s.details, CapitalDetails):
        s.details.landmarks = [x for x in s.details.landmarks if x != HARBOR]


RULES: tuple[Rule, ...] = (
    Rule(
        "theocracy_needs_worship",
        ("leadership",),
        "A theocracy is ruled by a faith, so it needs a place of worship.",
        lambda s: s.leadership.label == THEOCRACY and not s.worship_places,
        _move_leadership,
    ),
    Rule(
        "no_ruler_no_strong_law",
        ("law_enforcement",),
        "Nobody rules, so nobody pays for the strongest guard.",
        lambda s: (
            s.leadership.label in NO_RULER
            and s.law_enforcement.label in STRONGEST_LAW.get(s.settlement_type, frozenset())
        ),
        _move_law,
    ),
    Rule(
        "poor_no_luxury",
        ("shops", "services"),
        "A poor place has no money for a jeweller, a bank or a grand inn.",
        _luxuries,
        _drop_luxuries,
    ),
    Rule(
        "religious_needs_worship",
        ("specialty",),
        "A place known for its faith has somewhere to worship.",
        _specialty_broken(lambda s: _religious_ok(s)),
        _move_specialty,
    ),
    Rule(
        "specialty_needs_places",
        ("specialty",),
        "Hospitality needs an inn, lodging or a tavern; food and drink need a baker, a butcher "
        "or a tavern.",
        _specialty_broken(lambda s: _needs_ok(s)),
        _move_specialty,
    ),
    Rule(
        "fishing_needs_water",
        ("specialty",),
        "A fishing village is by a river, the sea or a marsh.",
        _specialty_broken(_production_ok("Fishing")),
        _move_specialty,
    ),
    Rule(
        "mining_needs_rock",
        ("specialty",),
        "A mining village is in the mountains, a valley between hills or underground.",
        _specialty_broken(_production_ok("Mining")),
        _move_specialty,
    ),
    Rule(
        "forestry_needs_forest",
        ("specialty",),
        "A village does not live on timber in a desert, on the ice or in a cave.",
        _specialty_broken(_production_ok("Forestry")),
        _move_specialty,
    ),
    Rule(
        "harbor_needs_water",
        ("details.landmarks",),
        "A harbour complex needs a river or the sea.",
        _harbor_broken,
        _drop_harbor,
    ),
)


def _held(s: Settlement, rule: Rule) -> bool:
    """Whether the world fixed every field the rule would move: then the world wins."""
    return bool(s.world_set) and all(f in s.world_set for f in rule.fields)


def violations(s: Settlement) -> list[str]:
    """The ids of the rules the settlement breaks (empty after ``apply_coherence``, except for
    a rule about a field the world fixed: the world wins and the rule is not held against it)."""
    return [rule.id for rule in RULES if rule.broken(s) and not _held(s, rule)]


def apply_coherence(s: Settlement) -> list[str]:
    """Fix the contradictions of a rolled settlement (in place); return the ids of the rules
    that changed something, in order."""
    changed = []
    for rule in RULES:
        if rule.broken(s) and not _held(s, rule):
            rule.fix(s)
            changed.append(rule.id)
    return changed
