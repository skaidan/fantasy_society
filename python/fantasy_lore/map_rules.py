"""What the rest of the city profile decides (phase 6, step 1).

The map wins over the dice, with no new dice: a field that the map constrains keeps the roll
when it fits and otherwise takes the entry that sits at the same position among the entries that
do (``constrained_entry``), so every unconstrained field stays as it was. Every rule names the
labels it uses in the tables below; the tests check that each label exists and that each rule
holds. The society, the places and the rumours are built afterwards and follow through
``denied`` (what the map rules out) and the helpers at the end.

| Map says                | Rule                                                                  |
|-------------------------|-----------------------------------------------------------------------|
| no walls                | no city or capital "Gates", no fortification "Walls" or "Gates"        |
| walls                   | a fortification lists "Walls"                                          |
| no market               | no "Market Hall", no rolled "Market Square" district, no text of a market |
| no guardhouse           | the law is never one of the strongest entries of its type              |
| a guardhouse            | the law is never "None"                                                |
| no noble estate         | no noble government, family or faction, no castle or palace             |
| noble estates           | a noble family is possible for a councillor, officer or informal leader |
| no workshop             | no guild; no merchant house: no company of merchants                    |
| administrative buildings| a capital lists no more government buildings than the map has           |
"""

import re
from collections.abc import Callable

from . import tables
from .content import visible
from .models import (
    CapitalDetails,
    CityDetails,
    Entry,
    FortificationDetails,
    MapInfo,
    Settlement,
    SettlementType,
)

T = SettlementType


def _entries(table) -> list[Entry]:
    """The entries of a table in order (the law tables of some types pair them with a modifier)."""
    out = []
    for _, row in sorted(visible(table), key=lambda r: r[0]):
        while isinstance(row, tuple):
            row = row[0]
        out.append(row)
    return out


# -- the tables of labels ----------------------------------------------------------------------

LEADERSHIP_TABLES: dict[SettlementType, list] = {
    T.TRADING_POST: tables.TRADING_POST_LEADERSHIP,
    T.VILLAGE: tables.VILLAGE_LEADERSHIP,
    T.VILLA: tables.VILLA_LEADERSHIP,
    T.CITY: tables.CITY_GOVERNMENT,
    T.CAPITAL: tables.CAPITAL_GOVERNMENT,
    T.FORTIFICATION: tables.FORTIFICATION_COMMANDER_TYPE,
}
LAW_TABLES: dict[SettlementType, list] = {
    T.TRADING_POST: tables.TRADING_POST_LAW_ENFORCEMENT,
    T.VILLAGE: tables.VILLAGE_LAW_ENFORCEMENT,
    T.VILLA: tables.VILLA_LAW_ENFORCEMENT,
    T.CITY: tables.CITY_LAW_ENFORCEMENT,
    T.CAPITAL: tables.CAPITAL_LAW_ENFORCEMENT,
}

# Governments whose ruler is noble by definition: they need a noble house to exist
NOBLE_GOVERNMENTS = frozenset({
    "Hereditary ruler", "Local lord/lady", "Monarchy", "Absolute Monarchy",
    "Constitutional Monarchy", "Empire", "Council of Houses", "Local Noble",
})  # fmt: skip
# The strongest entries of the law table of each type: they need a guardhouse
STRONGEST_LAW: dict[SettlementType, frozenset[str]] = {
    T.TRADING_POST: frozenset({"Well-equipped guard", "Overwhelming presence"}),
    T.VILLAGE: frozenset({"Organized guard"}),
    T.VILLA: frozenset({"Professional guard", "Well-equipped guard"}),
    T.CITY: frozenset({"Strong", "Overwhelming"}),
    T.CAPITAL: frozenset({"Elite guard", "Overwhelming military presence"}),
}
# The entry that says there is no law at all (the other types have none)
NO_LAW = "None"
WALL_LANDMARKS = frozenset({"Gates"})
WALL_FEATURES = frozenset({"Walls", "Gates"})
MARKET_LANDMARKS = frozenset({"Market Hall"})
MARKET_DISTRICTS = frozenset({"Market Square"})
NOBLE_LANDMARKS = frozenset({"Castle/Fortress", "Grand Palace"})
NOBLE_GOVERNMENT_BUILDINGS = frozenset({"Royal Palace"})
# Kinds of faction that need a noble house (and the court and the household of one)
NOBLE_FACTIONS = frozenset({"noble", "court", "household", "rival_house"})

# Chance that a councillor, officer or informal leader founds a noble family when the map has
# noble estates and the role would not give one: 5% plus 1% for each estate, at most 30%
NOBLE_ROLES = ("councillor", "officer", "informal_leader")


def noble_chance(estates: int) -> float:
    return min(0.30, 0.05 + 0.01 * estates)


# -- what the map denies -----------------------------------------------------------------------


def lacks(s: Settlement, building: str) -> bool:
    """Whether there is a map and it has no building of this type (a map-less burg has no map,
    so it lacks nothing: its counts are not facts)."""
    return s.map is not None and not s.map.mapless and s.map.count(building) == 0


def noble_denied(s: Settlement) -> bool:
    return lacks(s, "noble_estate")


def denied(s: Settlement) -> frozenset[str]:
    """The claims that a text must not make: ``market``, ``gates`` and ``walls``."""
    if s.map is None:
        return frozenset()
    found = set()
    if not s.map.mapless and not s.map.count("market"):
        found.add("market")
    if not s.map.features.get("walls", False):
        found |= {"gates", "walls"}
    return frozenset(found)


# What a text says when it claims one of them (English source of every catalogue)
CLAIMS: dict[str, re.Pattern[str]] = {
    "market": re.compile(r"\bmarkets?\b", re.IGNORECASE),
    "gates": re.compile(r"\bgates\b", re.IGNORECASE),
    "walls": re.compile(r"\bsafest walls\b|\bcity walls\b", re.IGNORECASE),
}


def allowed(s: Settlement, *texts: str) -> bool:
    """Whether none of the English ``texts`` claims what the map denies."""
    no = denied(s)
    return not no or not any(CLAIMS[c].search(t) for c in no for t in texts)


# -- fitting a rolled field --------------------------------------------------------------------


def constrained_entry(current: Entry, entries: list[Entry], fits: Callable[[str], bool]) -> Entry:
    """``current`` when it fits; otherwise the entry at the same position among those that do."""
    if fits(current.label):
        return current
    candidates = [e for e in entries if fits(e.label)]
    if not candidates:
        return current
    labels = [e.label for e in entries]
    position = labels.index(current.label) if current.label in labels else 0
    return candidates[position % len(candidates)]


def _fit_leadership(s: Settlement, m: MapInfo) -> None:
    if m.mapless or m.count("noble_estate"):
        return
    entries = _entries(LEADERSHIP_TABLES[s.settlement_type])
    s.leadership = constrained_entry(s.leadership, entries, lambda x: x not in NOBLE_GOVERNMENTS)


def _fit_law(s: Settlement, m: MapInfo) -> None:
    table = LAW_TABLES.get(s.settlement_type)
    if m.mapless or table is None or not s.law_enforcement.label:
        return
    strongest = STRONGEST_LAW[s.settlement_type]
    if m.count("guardhouse"):
        fits: Callable[[str], bool] = lambda x: x != NO_LAW  # noqa: E731
    else:
        fits = lambda x: x not in strongest  # noqa: E731
    s.law_enforcement = constrained_entry(s.law_enforcement, _entries(table), fits)


def _fit_rolled_districts(s: Settlement, m: MapInfo) -> None:
    """A rolled district called "Market Square" needs a market: it becomes another kind."""
    if m.mapless or m.count("market"):
        return
    names = visible(tables.CITY_DISTRICT_TYPES)
    for d in s.districts:
        if d.id is not None or d.name not in MARKET_DISTRICTS:
            continue
        taken = {x.name for x in s.districts}
        fits = lambda x, taken=taken: x not in MARKET_DISTRICTS and x not in taken  # noqa: E731
        entries = [Entry(n) for n in names]
        d.name = constrained_entry(Entry(d.name), entries, fits).label


def _without(items: list[str], names: frozenset[str]) -> list[str]:
    return [i for i in items if i not in names]


def _fit_features(s: Settlement, m: MapInfo) -> None:
    walls = m.features.get("walls", False)
    known = not m.mapless  # the counts of a map-less burg are not facts
    market = bool(m.count("market")) or not known
    noble = bool(m.count("noble_estate")) or not known
    details = s.details
    if isinstance(details, (CityDetails, CapitalDetails)):
        if not walls:
            details.landmarks = _without(details.landmarks, WALL_LANDMARKS)
        if not noble:
            details.landmarks = _without(details.landmarks, NOBLE_LANDMARKS)
    if isinstance(details, CityDetails) and not market:
        details.landmarks = _without(details.landmarks, MARKET_LANDMARKS)
    if isinstance(details, CapitalDetails):
        buildings = details.government_buildings
        if not noble:
            buildings = _without(buildings, NOBLE_GOVERNMENT_BUILDINGS)
        if known:
            details.government_buildings = buildings[: m.count("administrative")]
        else:
            details.government_buildings = buildings
    if isinstance(details, FortificationDetails):
        if not walls:
            details.military_features = _without(details.military_features, WALL_FEATURES)
        elif "Walls" not in details.military_features:
            wanted = visible(tables.FORTIFICATION_MILITARY_FEATURES)
            have = {*details.military_features, "Walls"}
            details.military_features = [f for f in wanted if f in have]


def apply_map(settlement: Settlement, m: MapInfo) -> None:
    """Fit the rolled fields to the map (in place); see the table at the top of the module."""
    settlement.map = m
    _fit_leadership(settlement, m)
    _fit_law(settlement, m)
    _fit_rolled_districts(settlement, m)
    _fit_features(settlement, m)
