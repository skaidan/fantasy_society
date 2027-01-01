"""The mapping tables from an Azgaar world to our lore (the data of ``world.rules``).

They are the tables the user approved on 2026-12-16; ``docs/AZGAAR_MAPPINGS.md`` explains each
one. Every label here names an entry of ``tables.py`` (the tests check that each one exists),
except "Cooperative", which is deliberately in no dice table: it only ever comes from a world,
so no seed without a world changes.
"""

from ..models import Entry, SettlementType

T = SettlementType

# 1. Burg group -> settlement type. Any group that is not here (one the user made) goes by
# population, as a profile without a world does.
TYPE_BY_GROUP: dict[str, SettlementType] = {
    "capital": T.CAPITAL,
    "city": T.CITY,
    "town": T.VILLA,
    "village": T.VILLAGE,
    "hamlet": T.VILLAGE,
    "fort": T.FORTIFICATION,
    "trading_post": T.TRADING_POST,
    "caravanserai": T.TRADING_POST,
    "monastery": T.VILLA,
}

# A group that also fixes the focus of a villa (an entry of ``VILLA_FOCUS``)
FOCUS_BY_GROUP: dict[str, Entry] = {"monastery": Entry("Religious", "Spiritual center")}

# 2. State form -> government. Only cities and capitals take the government of their state; the
# others keep their own leadership dice, except Anarchy.
COOPERATIVE = Entry("Cooperative")

COMMUNE = "Anarcho-syndicalist commune"  # the trading posts' own entry for the same idea

# Names of a form that make a republic an oligarchy
OLIGARCHIC = frozenset({"oligarchy", "trade company"})

# form -> (city, capital); "dice" means the capital rolls between two entries on its own stream
GOVERNMENT: dict[str, tuple[str, str]] = {
    "Monarchy": ("Monarchy", "dice"),
    "Republic": ("Republic", "Representative Democracy"),
    "Union": ("Mixed", "Council of Houses"),
    "Theocracy": ("Theocracy", "Theocracy"),
}

MONARCHY_CAPITAL_DICE = ("Absolute Monarchy", "Constitutional Monarchy")

EMPIRE = "empire"

# 3. Location. Priority: water, river, height, then the biome.
MOUNTAIN_HEIGHT = 60

# Azgaar's name of a biome -> the terrain of our location tables (Marine has none)
TERRAIN_BY_BIOME: dict[str, str] = {
    "Hot desert": "Desert",
    "Cold desert": "Desert",
    "Savanna": "Plains",
    "Grassland": "Plains",
    "Tropical seasonal forest": "Forest",
    "Temperate deciduous forest": "Forest",
    "Tropical rainforest": "Forest",
    "Temperate rainforest": "Forest",
    "Taiga": "Forest",
    "Tundra": "Tundra",
    "Glacier": "Tundra",
    "Wetland": "Swamp",
}

# What a city (whose table has no desert, tundra or swamp) takes instead
CITY_TERRAIN = {"Desert": "Plains", "Tundra": "Plains", "Swamp": "Valley"}

FORTIFICATION_BY_TERRAIN = {"Desert": "Desert Stronghold", "Forest": "Forest Outpost"}

# Village production, from the biome (and the water, and the height)
PRODUCTION_BY_BIOME: dict[str, str] = {
    "Tropical seasonal forest": "Forestry",
    "Temperate deciduous forest": "Forestry",
    "Tropical rainforest": "Forestry",
    "Temperate rainforest": "Forestry",
    "Taiga": "Forestry",
    "Grassland": "Agriculture",
    "Savanna": "Livestock",
}

PRODUCTION_WATER = "Fishing"

PRODUCTION_MOUNTAIN = "Mining"

# 6. Diplomacy -> the kind of hook (Neutral and Unknown give none). What Azgaar writes in the
# diplomacy of a state is what that state is to the other: "Vassal" is a vassal of it, "Suzerain"
# the suzerain over it. So a vassal burg owes tribute and a suzerain one is owed it.
HOOK_BY_RELATION: dict[str, str] = {
    "Ally": "friendship",
    "Friendly": "friendship",
    "Suspicion": "tension",
    "Rival": "tension",
    "Enemy": "conflict",
    "Vassal": "tribute_owed",
    "Suzerain": "tribute_due",
}
