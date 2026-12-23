"""Apply a city profile to a rolled settlement: the map wins over the dice.

The generators roll everything first, exactly as they do without a profile, and
``apply_profile`` then overrides the fields the map decides. Because nothing is rolled here,
the fields the map does not touch are identical to those of the same type and seed without a
profile, and the lore (written afterwards) tells the corrected story.
"""

from . import tables
from .city_profile import CityProfile
from .content import visible
from .map_rules import apply_map
from .models import (
    District,
    Entry,
    FortificationDetails,
    MapInfo,
    MapSource,
    Settlement,
    SettlementType,
)
from .world_rules import apply_world

_WEALTH_TO_CHARACTER = {"wealthy": "Rich", "moderate": "Moderate", "poor": "Poor"}

# Location entries that only make sense next to a river or next to open water
RIVER_LOCATIONS = frozenset({"River", "River Crossing", "Confluence", "Delta"})
WATER_LOCATIONS = frozenset(
    {"Coast", "Coastal Harbor", "Coastal Defense", "Island", "Island Fortress"}
)

_LOCATION_TABLES: dict[SettlementType, list[tuple[int, Entry]]] = {
    SettlementType.TRADING_POST: tables.TRADING_POST_LOCATION,
    SettlementType.VILLAGE: tables.VILLAGE_LOCATION,
    SettlementType.VILLA: tables.VILLA_LOCATION,
    SettlementType.CITY: tables.CITY_LOCATION,
    SettlementType.CAPITAL: tables.CAPITAL_LOCATION,
    SettlementType.FORTIFICATION: tables.FORTIFICATION_LOCATION,
}

# Services and shops that need a building on the map (the others never depend on it)
INN_LIKE = frozenset({"Inn", "Grand Inns", "Lodging"})
TAVERN_LIKE = frozenset({"Tavern"})


def apply_profile(settlement: Settlement, profile: CityProfile) -> None:
    """Override ``settlement`` with what the map says (in place)."""
    if profile.districts:  # a map with no districts says nothing about them: keep the rolled ones
        settlement.districts = districts_from_profile(profile)
    if not profile.mapless:  # without a map the counts are not facts: the rolled places stand
        settlement.worship_places = settlement.worship_places[: profile.count("temple")]
        if isinstance(settlement.details, FortificationDetails) and not profile.count("temple"):
            support = settlement.details.support_features
            settlement.details.support_features = [f for f in support if f != "Chapel"]

        missing = _missing(profile)
        settlement.services = [s for s in settlement.services if s not in missing]
        settlement.shops = [s for s in settlement.shops if s not in missing]
    settlement.location = constrained_location(settlement, profile)
    features = profile.features
    apply_map(
        settlement,
        MapInfo(
            {"walls": features.walls, "river": features.river, "water": features.water},
            dict(profile.buildings),
            MapSource(profile.source.url, profile.source.generator, profile.source.version)
            if profile.source is not None
            else None,
            mapless=profile.mapless,
        ),
    )
    # The world is the last word: it decides the fields it has a table for (see world_rules)
    if profile.world is not None:
        apply_world(settlement, profile.world)


def _missing(profile: CityProfile) -> frozenset[str]:
    """Names of establishments the map has no building for."""
    names: set[str] = set()
    if not profile.count("inn"):
        names |= INN_LIKE
    if not profile.count("tavern"):
        names |= TAVERN_LIKE
    return frozenset(names)


def districts_from_profile(profile: CityProfile) -> list[District]:
    """One district per map district, in the same order."""
    populations = [d.population for d in profile.districts]
    mean = sum(populations) / len(populations) if populations else 0.0
    result = []
    for d in profile.districts:
        if d.population < 0.5 * mean:
            size = "Small"
        elif d.population > 1.5 * mean:
            size = "Large"
        else:
            size = "Medium"
        result.append(
            District(
                name=d.name,
                population=size,
                character=_WEALTH_TO_CHARACTER[d.wealth],
                id=d.id,
                type=d.type,
                inhabitants=d.population,
                buildings=dict(d.buildings),
                public_buildings=list(d.public_buildings),
            )
        )
    return result


def constrained_location(settlement: Settlement, profile: CityProfile) -> Entry:
    """The rolled location, or the matching entry at the same position of the table.

    Entries about rivers need a river on the map and entries about the coast need water. When
    the map has either, the location is one of the matching entries; when it has none, those
    entries are excluded. A location that already fits is kept; otherwise the replacement is
    picked from the position of the rolled entry, so it needs no new dice roll.
    """
    entries = [entry for _, entry in sorted(visible(_LOCATION_TABLES[settlement.settlement_type]))]
    labels = [e.label for e in entries]
    wanted: set[str] = set()
    if profile.features.river:
        wanted |= RIVER_LOCATIONS
    if profile.features.water:
        wanted |= WATER_LOCATIONS
    if wanted:
        candidates = [e for e in entries if e.label in wanted]
    else:
        candidates = [e for e in entries if e.label not in RIVER_LOCATIONS | WATER_LOCATIONS]
    current = settlement.location
    if not candidates or current.label in {e.label for e in candidates}:
        return current
    position = labels.index(current.label) if current.label in labels else 0
    return candidates[position % len(candidates)]
