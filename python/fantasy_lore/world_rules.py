"""Apply the world around a burg to a rolled settlement: the world wins over the dice.

Like the map rules, nothing is rolled here (the one exception is the capital of a monarchy, which
rolls on a stream of its own, ``derived_rng(seed, "world-government")``): the generators roll
everything first and ``apply_world`` overrides the fields the world decides, and only those. A
field the world says nothing about (a Minimal export has no biome, no height) keeps its roll.

The tables are in ``world_tables`` and are explained in ``docs/AZGAAR_MAPPINGS.md``. The fields
the world fixes are listed in ``Settlement.world_set``, so the coherence rules, which run
afterwards, never move them.
"""

from . import tables
from .content import visible
from .dice import derived_rng
from .models import Entry, Settlement, SettlementType
from .world_info import ProfileWorld
from .world_tables import (
    CITY_TERRAIN,
    COMMUNE,
    COOPERATIVE,
    EMPIRE,
    FOCUS_BY_GROUP,
    FORTIFICATION_BY_TERRAIN,
    GOVERNMENT,
    MONARCHY_CAPITAL_DICE,
    MOUNTAIN_HEIGHT,
    OLIGARCHIC,
    PRODUCTION_BY_BIOME,
    PRODUCTION_MOUNTAIN,
    PRODUCTION_WATER,
    TERRAIN_BY_BIOME,
    TYPE_BY_GROUP,
)

T = SettlementType

_LOCATION_TABLES: dict[SettlementType, list] = {
    T.TRADING_POST: tables.TRADING_POST_LOCATION,
    T.VILLAGE: tables.VILLAGE_LOCATION,
    T.VILLA: tables.VILLA_LOCATION,
    T.CITY: tables.CITY_LOCATION,
    T.CAPITAL: tables.CAPITAL_LOCATION,
    T.FORTIFICATION: tables.FORTIFICATION_LOCATION,
}
_LEADERSHIP_TABLES: dict[SettlementType, list] = {
    T.TRADING_POST: tables.TRADING_POST_LEADERSHIP,
    T.VILLAGE: tables.VILLAGE_LEADERSHIP,
    T.VILLA: tables.VILLA_LEADERSHIP,
    T.CITY: tables.CITY_GOVERNMENT,
    T.CAPITAL: tables.CAPITAL_GOVERNMENT,
}


def group_key(group: str | None) -> str:
    """A burg group as the tables spell it: lower case, with underscores."""
    return (group or "").strip().lower().replace(" ", "_").replace("-", "_")


def world_settlement_type(world: ProfileWorld | None) -> SettlementType | None:
    """The settlement type a burg group asks for (table 1), or ``None`` to go by population."""
    return TYPE_BY_GROUP.get(group_key(world.group)) if world is not None else None


def _entry(table: list, label: str) -> Entry | None:
    """The entry of a dice table with this label (``None`` when the table has none)."""
    for _, row in visible(table):
        while isinstance(row, tuple):
            row = row[0]
        if row.label == label:
            return row
    return None


def _terrain(world: ProfileWorld) -> str | None:
    return TERRAIN_BY_BIOME.get(world.biome) if world.biome is not None else None


def _water(world: ProfileWorld) -> bool:
    return world.port or world.coast is True


def _knows_the_land(world: ProfileWorld) -> bool:
    """Whether the export says anything about where the burg is (a Minimal one does not)."""
    return (
        world.port
        or world.biome is not None
        or world.height is not None
        or world.coast is not None
        or world.river is not None
    )


def _mountain(world: ProfileWorld) -> bool:
    return world.height is not None and world.height >= MOUNTAIN_HEIGHT


def _capital_location(world: ProfileWorld, terrain: str | None) -> str:
    if _water(world):
        return "Coastal Harbor"
    if world.river is True:
        return "River Crossing"
    if world.island is True:
        return "Island"
    if _mountain(world):
        return "Mountain Pass"
    return "Great Plains" if terrain == "Plains" else "Central Valley"


def _fortification_location(world: ProfileWorld, terrain: str | None) -> str:
    if _water(world):
        return "Coastal Defense"
    if world.river is True:
        return "River Crossing"
    if terrain in FORTIFICATION_BY_TERRAIN:
        return FORTIFICATION_BY_TERRAIN[terrain]
    if _mountain(world):
        return "Mountain Pass"
    if world.island is True:
        return "Island Fortress"
    return "Plains Fort"


def world_location(kind: SettlementType, world: ProfileWorld) -> str | None:
    """The label of the location table 3 gives, or ``None`` when the export says nothing."""
    if not _knows_the_land(world):
        return None
    terrain = _terrain(world)
    if kind is T.CAPITAL:
        return _capital_location(world, terrain)
    if kind is T.FORTIFICATION:
        return _fortification_location(world, terrain)
    if _water(world):
        return "Coast"
    if world.river is True:
        return "River"
    if _mountain(world):
        return "Mountains"
    if terrain is None:
        return None
    return CITY_TERRAIN.get(terrain, terrain) if kind is T.CITY else terrain


def world_production(world: ProfileWorld, location: str) -> str | None:
    """The production of a village (table 3, approved): water, then rock, then the biome."""
    if _water(world):
        return PRODUCTION_WATER
    if location == "Mountains" and _mountain(world):
        return PRODUCTION_MOUNTAIN
    return PRODUCTION_BY_BIOME.get(world.biome) if world.biome is not None else None


def world_government(kind: SettlementType, world: ProfileWorld, seed: int | None) -> Entry | None:
    """The government of the state (table 2), or ``None`` to keep the rolled one."""
    state = world.state
    if state is None or state.form is None:
        return None  # neutral lands, or an export with no form
    form, name = state.form, (state.form_name or "").strip().lower()
    if form == "Anarchy":
        if kind in (T.CITY, T.CAPITAL, T.VILLA, T.VILLAGE):
            return COOPERATIVE
        if kind is T.TRADING_POST:
            return _entry(tables.TRADING_POST_LEADERSHIP, COMMUNE)
        return None
    if kind not in (T.CITY, T.CAPITAL) or form not in GOVERNMENT:
        return None
    city, capital = GOVERNMENT[form]
    label = city if kind is T.CITY else capital
    if form == "Monarchy" and kind is T.CAPITAL:
        if name == EMPIRE:
            label = "Empire"
        else:
            label = derived_rng(seed or 0, "world-government").choice(
                visible(MONARCHY_CAPITAL_DICE)
            )
    elif form == "Republic" and name in OLIGARCHIC:
        label = "Oligarchy" if kind is T.CITY else "Council of Houses"
    return _entry(_LEADERSHIP_TABLES[kind], label)


def apply_world(settlement: Settlement, world: ProfileWorld) -> None:
    """Override ``settlement`` with what the world says (in place); see ``world_tables``."""
    settlement.world = world
    kind = settlement.settlement_type
    fixed: list[str] = []

    label = world_location(kind, world)
    entry = _entry(_LOCATION_TABLES[kind], label) if label is not None else None
    if entry is not None:
        settlement.location = entry
        fixed.append("location")

    government = world_government(kind, world, settlement.seed)
    if government is not None:
        settlement.leadership = government
        fixed.append("leadership")

    focus = FOCUS_BY_GROUP.get(group_key(world.group))
    if focus is not None and kind is T.VILLA:
        settlement.specialty = _entry(tables.VILLA_FOCUS, focus.label) or focus
        fixed.append("specialty")
    elif kind is T.VILLAGE:
        production = world_production(world, settlement.location.label)
        found = _entry(tables.VILLAGE_PRODUCTION, production) if production else None
        if found is not None:
            settlement.specialty = found
            fixed.append("specialty")
    settlement.world_set = fixed
