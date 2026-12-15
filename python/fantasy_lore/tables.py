"""Dice tables and word lists used by the settlement generators.

Tables are lists of ``(max_roll, value)`` pairs consumed by ``DiceRoller.select_from_table``.
Tables shared by several generators are prefixed ``COMMON_``.

Open Game Content: the tables of this module are Open Game Content and may only be Used
under and in terms of the Open Game License 1.0a (see LICENSE-OGL.txt at the repository root).
"""

from .models import Entry

# ======== TRADING POST ========

# Location (d10)
TRADING_POST_LOCATION = [
    (1, Entry("Coast", "Near water and maritime trade")),
    (2, Entry("Forest", "Among dense trees")),
    (3, Entry("Mountains", "Rocky pass or high peak")),
    (4, Entry("Plains", "Open fields")),
    (5, Entry("River", "Near flowing water")),
    (6, Entry("Swamp", "Stagnant waters")),
    (7, Entry("Underground", "Cave network")),
    (8, Entry("Valley", "Sunken terrain")),
    (9, Entry("Tundra", "Very cold environment")),
    (10, Entry("Desert", "Arid, dry environment")),
]

# Age (d20) - Modifies visitor flow
TRADING_POST_AGE = [
    (3, (Entry("Recent"), -1)),
    (8, (Entry("Established"), 0)),
    (13, (Entry("Long-lived"), 1)),
    (17, (Entry("Old"), 2)),
    (19, (Entry("Ancient"), 3)),
    (20, (Entry("Unknown"), 4)),
]

# Specialty (d6)
TRADING_POST_SPECIALTY = [
    (1, Entry("Unusual shipping methods")),
    (2, Entry("Food and beverage")),
    (3, Entry("Hospitality", "Quality inn")),
    (4, Entry("Information hub")),
    (5, Entry("Connections", "Finding services")),
    (6, Entry("Unscrupulous contractors", "Mercenaries")),
]

TRADING_POST_VISITOR_FLOW = [
    (2, (Entry("Desert", "No visitors"), 0, 2)),
    (6, (Entry("Groups", "Few visitors"), 1, 1)),
    (14, (Entry("Clusters", "Regular visitors"), 2, 0)),
    (18, (Entry("Crowds", "Many visitors"), 3, -1)),
    (20, (Entry("Masses", "Constant flow"), 4, -2)),
]

# Condition (d20) - Modifies wealth
TRADING_POST_CONDITION = [
    (3, (Entry("Ramshackle"), -6)),
    (8, (Entry("Poor"), -3)),
    (14, (Entry("Decent"), 0)),
    (18, (Entry("Good"), 3)),
    (20, (Entry("Immaculate"), 6)),
]

TRADING_POST_SIZE = [
    (3, Entry("Tiny")),
    (7, Entry("Minute")),
    (11, Entry("Small")),
    (15, Entry("Medium")),
    (18, Entry("Large")),
    (20, Entry("Huge")),
]

# Demographics (d20)
TRADING_POST_DEMOGRAPHICS = [
    (5, Entry("Single race", "100%")),
    (10, Entry("Two races", "60/40")),
    (14, Entry("Normal distribution", "50/25/15/10")),
    (17, Entry("Wide distribution", "20% primary, rest mixed")),
    (19, Entry("Contrast", "80/20")),
    (20, Entry("Changing", "No fixed distribution")),
]

# Attitude (d20)
TRADING_POST_ATTITUDE = [
    (2, Entry("Hostile", "Unfriendly to visitors")),
    (6, Entry("Unfriendly", "Suspicious or fearful")),
    (14, Entry("Neutral", "Distant but can be pleasant")),
    (18, Entry("Friendly", "Welcoming")),
    (20, Entry("Open", "Welcoming, visitors celebrated")),
]

# Population Density (d20)
TRADING_POST_POPULATION_DENSITY = [
    (2, (Entry("Nearly empty"), 0, 2)),
    (6, (Entry("Solitary"), 1, 1)),
    (14, (Entry("Balanced"), 2, 0)),
    (18, (Entry("Congested"), 3, -1)),
    (20, (Entry("Overwhelming"), 4, -2)),
]

# Leadership (d20)
TRADING_POST_LEADERSHIP = [
    (1, Entry("No leader")),
    (4, Entry("Hereditary ruler")),
    (7, Entry("Merchant prince")),
    (10, Entry("Criminal/Underworld")),
    (13, Entry("Oligarchy", "Multiple rulers")),
    (16, Entry("Local council")),
    (19, Entry("Elected leader")),
    (20, Entry("Anarcho-syndicalist commune")),
]

# Law Enforcement (d20)
TRADING_POST_LAW_ENFORCEMENT = [
    (2, (Entry("None"), -8)),
    (6, (Entry("Sheriff"), -4)),
    (14, (Entry("Small guard"), 0)),
    (18, (Entry("Well-equipped guard"), 4)),
    (20, (Entry("Overwhelming presence"), 8)),
]

TRADING_POST_CRIME_RATE = [
    (2, Entry("Constant crime")),
    (6, Entry("Habitual crime")),
    (14, Entry("Average crime")),
    (18, Entry("Infrequent crime")),
    (20, Entry("Scarce crime")),
]

TRADING_POST_WEALTH = [
    (2, Entry("No resources")),
    (6, Entry("Impoverished")),
    (14, Entry("Average")),
    (17, Entry("Prosperous")),
    (19, Entry("Wealthy")),
    (20, Entry("Rich")),
]

# Number of shops based on size
TRADING_POST_SIZE_TO_SHOPS = {
    "Tiny": (2, 10),
    "Minute": (4, 12),
    "Small": (6, 14),
    "Medium": (8, 16),
    "Large": (10, 18),
    "Huge": (12, 20),
}

# Sample shops list
TRADING_POST_SHOPS = [
    "Blacksmith",
    "Baker",
    "Butcher",
    "Carpenter",
    "Cooper",
    "Herbalist",
    "Alchemist",
    "Jeweler",
    "Tailor",
    "Armor Smith",
    "Artist",
    "Bank",
    "Mage's Tower",
    "Scribe",
    "Tavern",
    "Healer",
    "Leatherworker",
    "Mason",
    "Potter",
    "Weaver",
]

# Services
TRADING_POST_SERVICES = [
    "Inn",
    "Stables",
    "Moneylender",
    "Hired Blades",
    "Healer",
    "Lodging",
    "Guides",
    "Caravan Master",
]

# Worship places
TRADING_POST_WORSHIP_PLACES = ["Temple", "Shrine", "Cult Location", "Altar"]


# ======== VILLAGE ========

# Location (d10)
VILLAGE_LOCATION = [
    (1, Entry("Coast", "Near water and maritime trade")),
    (2, Entry("Forest", "Woodland resources")),
    (3, Entry("Mountains", "Mining or herding")),
    (4, Entry("Plains", "Agricultural lands")),
    (5, Entry("River", "Fishing or water resources")),
    (6, Entry("Swamp", "Marshland resources")),
    (7, Entry("Underground", "Cave dwelling")),
    (8, Entry("Valley", "Protected lowlands")),
    (9, Entry("Tundra", "Cold frontier")),
    (10, Entry("Desert", "Arid lands")),
]

# Age (d20) - Villages have different age mechanics
VILLAGE_AGE = [
    (5, (Entry("Recent"), -5, -4)),  # (name, density_mod, adversity_mod)
    (10, (Entry("Settled"), -2, -2)),
    (14, (Entry("Long-lived"), 0, 0)),
    (18, (Entry("Old"), 0, 2)),
    (20, (Entry("Ancient"), 0, 4)),
]

# Resource Production (d6) - Main specialization for villages
VILLAGE_PRODUCTION = [
    (1, Entry("Agriculture", "Grain and crops")),
    (2, Entry("Livestock", "Herding animals")),
    (3, Entry("Mining", "Extracting minerals")),
    (4, Entry("Forestry", "Timber and wood")),
    (5, Entry("Fishing", "Aquatic resources")),
    (6, Entry("Crafting", "Artisan goods")),
]

VILLAGE_ADVERSITY_COUNT = [
    (2, (Entry("None"), 0)),
    (6, (Entry("One"), 1)),
    (14, (Entry("Two"), 2)),
    (18, (Entry("Three"), 3)),
    (20, (Entry("Four"), 4)),
]

VILLAGE_SIZE = [
    (3, Entry("Tiny")),
    (6, Entry("Small")),
    (10, Entry("Medium")),
    (14, Entry("Large")),
    (18, Entry("Very Large")),
    (20, Entry("Huge")),
]

# Visitor Flow (d20) - Villages can be isolated or along trade routes
VILLAGE_VISITOR_FLOW = [
    (5, Entry("Very Low", "Remote isolation")),
    (10, Entry("Low", "Rarely visited")),
    (15, Entry("Moderate", "Some travelers")),
    (20, Entry("High", "On trade route")),
]

VILLAGE_ADVERSITY_KINDS = [
    (3, Entry("Conflict", "Internal strife")),
    (6, Entry("Famine", "Food shortage")),
    (9, Entry("Incursion", "External attack")),
    (12, Entry("Plague", "Disease outbreak")),
    (15, Entry("Natural Disaster", "Flood, storm, etc.")),
    (18, Entry("Betrayal", "Treachery or theft")),
    (20, Entry("Loss of Resources", "Depletion")),
]

VILLAGE_ADVERSITY_SEVERITY = [
    (5, (Entry("Minor"), -1)),
    (10, (Entry("Moderate"), -2)),
    (15, (Entry("Severe"), -3)),
    (20, (Entry("Catastrophic"), -5)),
]

# Demographics (d20)
VILLAGE_DEMOGRAPHICS = [
    (3, Entry("Homogeneous", "Single dominant culture")),
    (8, Entry("Mostly Homogeneous", "80/20 split")),
    (13, Entry("Mixed", "Multiple cultures")),
    (18, Entry("Diverse", "Many different backgrounds")),
    (20, Entry("Highly Diverse", "Multicultural")),
]

VILLAGE_POPULATION_DENSITY = [
    (3, Entry("Very Sparse")),
    (8, Entry("Sparse")),
    (13, Entry("Moderate")),
    (18, Entry("Dense")),
    (20, Entry("Very Dense")),
]

# Leadership (d20)
VILLAGE_LEADERSHIP = [
    (3, Entry("No formal leader")),
    (8, Entry("Hereditary elder")),
    (13, Entry("Elected leader")),
    (18, Entry("Council of elders")),
    (20, Entry("Charismatic leader")),
]

# Law Enforcement (d20)
VILLAGE_LAW_ENFORCEMENT = [
    (5, (Entry("None"), -2)),
    (10, (Entry("Militia"), 0)),
    (15, (Entry("Local watch"), 2)),
    (20, (Entry("Organized guard"), 4)),
]

VILLAGE_CRIME_RATE = [
    (3, Entry("Very Low", "Rare crime")),
    (8, Entry("Low", "Infrequent crime")),
    (13, Entry("Moderate", "Average crime")),
    (18, Entry("High", "Common crime")),
    (20, Entry("Very High", "Constant crime")),
]

VILLAGE_WEALTH = [
    (3, Entry("Impoverished")),
    (8, Entry("Poor")),
    (13, Entry("Average")),
    (18, Entry("Prosperous")),
    (20, Entry("Wealthy")),
]

# Attitude (d20)
VILLAGE_ATTITUDE = [
    (3, Entry("Hostile", "Suspicious of outsiders")),
    (8, Entry("Unfriendly", "Wary")),
    (13, Entry("Neutral", "Tolerant")),
    (18, Entry("Friendly", "Welcoming")),
    (20, Entry("Very Friendly", "Celebrating visitors")),
]

# Shops (based on size)
VILLAGE_SIZE_TO_SHOPS = {
    "Tiny": (2, 4),
    "Small": (3, 6),
    "Medium": (4, 8),
    "Large": (5, 12),
    "Very Large": (6, 15),
    "Huge": (8, 20),
}

VILLAGE_SHOPS = [
    "Baker",
    "Blacksmith",
    "Carpenter",
    "Healer",
    "Leatherworker",
    "Mason",
    "Potter",
    "Scribe",
    "Tailor",
    "Tinker",
    "Weaver",
    "Alchemist",
]

# Services (1-2 for villages)
VILLAGE_SERVICES = ["Inn", "Healer", "Blacksmith", "Stable", "Miller", "Herbalist"]

# Worship (1-2)
VILLAGE_WORSHIP_PLACES = ["Temple", "Shrine", "Sacred Grove", "Altar"]


# ======== VILLA ========

# Location (d10)
VILLA_LOCATION = [
    (1, Entry("Coast")),
    (2, Entry("Forest")),
    (3, Entry("Mountains")),
    (4, Entry("Plains")),
    (5, Entry("River")),
    (6, Entry("Swamp")),
    (7, Entry("Underground")),
    (8, Entry("Valley")),
    (9, Entry("Tundra")),
    (10, Entry("Desert")),
]

# Age (d20)
VILLA_AGE = [
    (5, Entry("Recent")),
    (10, Entry("Established")),
    (15, Entry("Long-lived")),
    (20, Entry("Ancient")),
]

# Primary Focus (d6)
VILLA_FOCUS = [
    (1, Entry("Commerce", "Trading focus")),
    (2, Entry("Agriculture", "Community farming")),
    (3, Entry("Craft", "Artisan production")),
    (4, Entry("Strategic", "Location control")),
    (5, Entry("Religious", "Spiritual center")),
    (6, Entry("Mixed", "Balanced economy")),
]

# Size (d20)
VILLA_SIZE = [
    (5, Entry("Small")),
    (10, Entry("Medium")),
    (15, Entry("Large")),
    (20, Entry("Very Large")),
]

# Visitor Flow (d20)
VILLA_VISITOR_FLOW = [
    (5, Entry("Very Low", "Rarely visits")),
    (10, Entry("Low", "Occasional visitors")),
    (15, Entry("Moderate", "Regular flow")),
    (20, Entry("High", "Constant stream")),
]

# Demographics
VILLA_DEMOGRAPHICS = [
    (5, Entry("Homogeneous")),
    (10, Entry("Mostly Homogeneous")),
    (15, Entry("Mixed")),
    (20, Entry("Diverse")),
]

# Population Density
VILLA_POPULATION_DENSITY = [
    (5, Entry("Sparse")),
    (10, Entry("Moderate")),
    (15, Entry("Dense")),
    (20, Entry("Very Dense")),
]

# Leadership
VILLA_LEADERSHIP = [
    (5, Entry("Local lord/lady")),
    (10, Entry("Council")),
    (15, Entry("Elected leader")),
    (20, Entry("Oligarchy")),
]

# Law Enforcement
VILLA_LAW_ENFORCEMENT = [
    (5, Entry("Militia")),
    (10, Entry("Local guard")),
    (15, Entry("Professional guard")),
    (20, Entry("Well-equipped guard")),
]


# ======== COMMON ========

# Crime Rate
COMMON_CRIME_RATE = [
    (5, Entry("Low")),
    (10, Entry("Moderate")),
    (15, Entry("High")),
    (20, Entry("Very High")),
]


# ======== VILLA ========

# Wealth
VILLA_WEALTH = [
    (5, Entry("Poor")),
    (10, Entry("Average")),
    (15, Entry("Prosperous")),
    (20, Entry("Wealthy")),
]

# Attitude
VILLA_ATTITUDE = [
    (5, Entry("Unfriendly")),
    (10, Entry("Neutral")),
    (15, Entry("Friendly")),
    (20, Entry("Very Friendly")),
]

VILLA_SHOPS = [
    "Armor Smith",
    "Baker",
    "Bank",
    "Blacksmith",
    "Butcher",
    "Carpenter",
    "Healer",
    "Inn",
    "Jeweler",
    "Leatherworker",
    "Mason",
    "Potter",
    "Scribe",
    "Stables",
    "Tailor",
    "Tavern",
    "Tinker",
    "Weaver",
    "Alchemist",
]

VILLA_SIZE_TO_COUNT = {
    "Small": (5, 10),
    "Medium": (8, 15),
    "Large": (12, 20),
    "Very Large": (15, 30),
}

VILLA_SERVICES = ["Inn", "Stables", "Healer", "Guides", "Blacksmith", "Banking"]

VILLA_WORSHIP_PLACES = ["Temple", "Shrine", "Altar", "Sacred Site"]


# ======== CITY ========

# Location
CITY_LOCATION = [
    (1, Entry("Coast")),
    (2, Entry("Forest")),
    (3, Entry("Mountains")),
    (4, Entry("Plains")),
    (5, Entry("River")),
    (6, Entry("Valley")),
    (10, Entry("Crossroads")),
]

# Age
CITY_AGE = [
    (5, Entry("Young")),
    (10, Entry("Mature")),
    (15, Entry("Old")),
    (20, Entry("Ancient")),
]

# Government Type
CITY_GOVERNMENT = [
    (3, Entry("Monarchy")),
    (6, Entry("Republic")),
    (9, Entry("Oligarchy")),
    (12, Entry("Theocracy")),
    (15, Entry("Democracy")),
    (18, Entry("Autocracy")),
    (20, Entry("Mixed")),
]

# Specialty (city focus)
CITY_SPECIALTY = [
    (1, Entry("Trade Hub", "Major commerce")),
    (2, Entry("Military Center", "Strategic garrison")),
    (3, Entry("Religious Capital", "Spiritual focus")),
    (4, Entry("Artisan Hub", "Craft production")),
    (5, Entry("Academic Center", "Knowledge center")),
    (6, Entry("Mixed", "Balanced development")),
]

CITY_DISTRICT_TYPES = [
    "Noble Quarter",
    "Merchant District",
    "Common District",
    "Harbor",
    "Temple Quarter",
    "Craftsman District",
    "Market Square",
    "Slums",
    "Administrative Center",
    "Military Quarter",
]

# Population and character of a district (d3 each)
CITY_DISTRICT_POPULATIONS = ["Small", "Medium", "Large"]
CITY_DISTRICT_CHARACTERS = ["Rich", "Moderate", "Poor"]

# Demographics
CITY_DEMOGRAPHICS = [
    (5, Entry("Homogeneous")),
    (10, Entry("Mostly Homogeneous")),
    (15, Entry("Mixed")),
    (20, Entry("Very Diverse")),
]

# Law Enforcement
CITY_LAW_ENFORCEMENT = [
    (5, Entry("Weak")),
    (10, Entry("Moderate")),
    (15, Entry("Strong")),
    (20, Entry("Overwhelming")),
]

# Wealth
CITY_WEALTH = [
    (5, Entry("Poor")),
    (10, Entry("Average")),
    (15, Entry("Prosperous")),
    (20, Entry("Very Wealthy")),
]

# Attitude
CITY_ATTITUDE = [
    (5, Entry("Unfriendly")),
    (10, Entry("Neutral")),
    (15, Entry("Friendly")),
    (20, Entry("Welcoming")),
]

# Major landmarks
CITY_LANDMARKS = [
    "Grand Temple",
    "Castle/Fortress",
    "Market Hall",
    "Theater",
    "Academy",
    "Library",
    "Monuments",
    "Bridges",
    "Gates",
    "Plazas",
]

# Create shop distribution across districts
CITY_SHOPS = [
    "Armor Smith",
    "Baker",
    "Bank",
    "Blacksmith",
    "Butcher",
    "Carpenter",
    "Herbalist",
    "Inn",
    "Jeweler",
    "Leatherworker",
    "Library",
    "Mason",
    "Potter",
    "Scribe",
    "Stables",
    "Tailor",
    "Tavern",
    "Tinker",
    "Weaver",
    "Alchemist",
]

# Major services
CITY_SERVICES = [
    "Inn",
    "Stables",
    "Healers",
    "Banking",
    "Blacksmith",
    "Guard Hire",
    "Guides",
    "Caravan Master",
    "Information Broker",
    "Mages Guild",
]

# Worship
CITY_WORSHIP_PLACES = ["Great Temple", "Cathedral", "Shrines", "Altars", "Sacred Sites"]


# ======== CAPITAL ========

# Capital is always at a major location
CAPITAL_LOCATION = [
    (1, Entry("River Crossing")),
    (2, Entry("Coastal Harbor")),
    (3, Entry("Mountain Pass")),
    (4, Entry("Great Plains")),
    (5, Entry("Central Valley")),
    (6, Entry("Island")),
    (7, Entry("Delta")),
    (8, Entry("Confluence")),
]

# Age
CAPITAL_AGE = [
    (5, Entry("Founded")),
    (10, Entry("Established")),
    (15, Entry("Historic")),
    (20, Entry("Ancient")),
]

# Government - Capitals have strong governance
CAPITAL_GOVERNMENT = [
    (3, Entry("Absolute Monarchy")),
    (6, Entry("Constitutional Monarchy")),
    (9, Entry("Royal Republic")),
    (12, Entry("Theocracy")),
    (15, Entry("Representative Democracy")),
    (18, Entry("Council of Houses")),
    (20, Entry("Empire")),
]

# Specialty (capital role)
CAPITAL_SPECIALTY = [
    (1, Entry("Political Center", "Seat of power")),
    (2, Entry("Religious Center", "Spiritual capital")),
    (3, Entry("Commercial Hub", "Trade dominance")),
    (4, Entry("Military Capital", "Defense focus")),
    (5, Entry("Cultural Center", "Arts & learning")),
    (6, Entry("Multi-Purpose", "Balanced seat")),
]

# Demographics - Very cosmopolitan
CAPITAL_DEMOGRAPHICS = [
    (3, Entry("Mostly Homogeneous")),
    (8, Entry("Mixed")),
    (13, Entry("Very Mixed")),
    (18, Entry("Extremely Diverse")),
    (20, Entry("Every race represented")),
]

# Law Enforcement - Strong
CAPITAL_LAW_ENFORCEMENT = [
    (3, Entry("Extensive guard")),
    (8, Entry("Professional city watch")),
    (13, Entry("Army garrison")),
    (18, Entry("Elite guard")),
    (20, Entry("Overwhelming military presence")),
]

# Wealth - Capitals are wealthy
CAPITAL_WEALTH = [
    (5, Entry("Prosperous")),
    (10, Entry("Very Wealthy")),
    (15, Entry("Extremely Wealthy")),
    (20, Entry("Fabulously Rich")),
]

# Attitude
CAPITAL_ATTITUDE = [
    (5, Entry("Cold")),
    (10, Entry("Professional")),
    (15, Entry("Welcoming")),
    (20, Entry("Celebrating")),
]

# Government buildings
CAPITAL_GOVERNMENT_BUILDINGS = [
    "Royal Palace",
    "Parliament",
    "Treasury",
    "Courts of Law",
    "Archives",
    "Ministry Buildings",
]

# Major landmarks
CAPITAL_LANDMARKS = [
    "Grand Palace",
    "Central Temple",
    "Great Library",
    "University",
    "Theater",
    "Monument District",
    "Harbor Complex",
    "Academy",
    "Museum",
    "Gates",
]

# Extensive shops
CAPITAL_SHOPS = [
    "Armor Smith",
    "Baker",
    "Bank",
    "Blacksmith",
    "Butcher",
    "Carpenter",
    "Herbalist",
    "Inn",
    "Jeweler",
    "Leatherworker",
    "Library",
    "Mason",
    "Potter",
    "Scribe",
    "Stables",
    "Tailor",
    "Tavern",
    "Tinker",
    "Weaver",
    "Alchemist",
    "Mage Shop",
    "Artificer",
]

# Major services
CAPITAL_SERVICES = [
    "Grand Inns",
    "Stables",
    "Master Healers",
    "Banking Houses",
    "Blacksmiths",
    "Guard Companies",
    "Information Network",
    "Caravan Master",
    "Mages Guild",
    "Thieves Den",
    "Scholars",
]

# Major worship
CAPITAL_WORSHIP_PLACES = [
    "Grand Cathedral",
    "Temple District",
    "Sacred Temples",
    "Shrines",
    "Altars",
    "Monastic Communities",
    "Holy Orders",
]


# ======== FORTIFICATION ========

# Location - Fortifications are strategic
FORTIFICATION_LOCATION = [
    (1, Entry("Mountain Pass")),
    (2, Entry("River Crossing")),
    (3, Entry("Coastal Defense")),
    (4, Entry("Border Control")),
    (5, Entry("Island Fortress")),
    (6, Entry("Desert Stronghold")),
    (7, Entry("Forest Outpost")),
    (8, Entry("Plains Fort")),
]

# Type of Fortification
FORTIFICATION_TYPES = [
    (1, Entry("Tower")),
    (2, Entry("Fort")),
    (3, Entry("Castle")),
    (4, Entry("Fortress")),
    (5, Entry("Citadel")),
    (6, Entry("Stronghold")),
]

# Age
FORTIFICATION_AGE = [
    (5, Entry("Recent")),
    (10, Entry("Established")),
    (15, Entry("Historic")),
    (20, Entry("Ancient")),
]

# Size (fortifications vary)
FORTIFICATION_SIZE = [
    (5, Entry("Small")),
    (10, Entry("Medium")),
    (15, Entry("Large")),
    (20, Entry("Massive")),
]

# Garrison Size
FORTIFICATION_GARRISON = [
    (5, (Entry("Small"), 10, 50)),
    (10, (Entry("Medium"), 50, 150)),
    (15, (Entry("Large"), 150, 300)),
    (20, (Entry("Huge"), 300, 1000)),
]

# Specialty (fortification purpose in settlement context)
FORTIFICATION_SPECIALTY = [
    (1, Entry("Military stronghold")),
    (2, Entry("Prison fortress")),
    (3, Entry("Trade checkpoint")),
    (4, Entry("Resource defense")),
    (5, Entry("Border patrol")),
    (6, Entry("Strategic garrison")),
]

# Visitor Flow (fortifications have controlled access)
FORTIFICATION_VISITOR_FLOW = [
    (5, Entry("Very Low", "Restricted access")),
    (10, Entry("Low", "Limited visitors")),
    (15, Entry("Moderate", "Regulated flow")),
    (20, Entry("High", "Open to merchants/officials")),
]

# Purpose
FORTIFICATION_PURPOSE = [
    (1, Entry("Border Defense")),
    (2, Entry("Trade Control")),
    (3, Entry("Prisoner Holding")),
    (4, Entry("Strategic Position")),
    (5, Entry("Resource Protection")),
    (6, Entry("Outpost")),
]

# Commander Type
FORTIFICATION_COMMANDER_TYPE = [
    (3, Entry("Military Commander")),
    (6, Entry("Local Noble")),
    (9, Entry("Mercenary Captain")),
    (12, Entry("Royal Officer")),
    (15, Entry("Elder/Leader")),
    (18, Entry("Council")),
    (20, Entry("Autonomous")),
]

# Condition
FORTIFICATION_CONDITION = [
    (5, Entry("Poor")),
    (10, Entry("Fair")),
    (15, Entry("Good")),
    (20, Entry("Excellent")),
]

# Morale
FORTIFICATION_MORALE = [
    (5, Entry("Low")),
    (10, Entry("Fair")),
    (15, Entry("Good")),
    (20, Entry("Excellent")),
]

# Relations with neighbors
FORTIFICATION_RELATIONS = [
    (5, Entry("Hostile")),
    (10, Entry("Tense")),
    (15, Entry("Neutral")),
    (20, Entry("Friendly")),
]

# Crime Rate (fortifications have controlled crime)
FORTIFICATION_CRIME_RATE = [
    (5, Entry("Very Low", "Strictly enforced")),
    (10, Entry("Low", "Well controlled")),
    (15, Entry("Moderate", "Some petty crime")),
    (20, Entry("High", "Corruption within ranks")),
]

# Wealth (based on condition and garrison size)
FORTIFICATION_WEALTH = [
    (5, Entry("Poor", "Basic supplies only")),
    (10, Entry("Fair", "Adequate resources")),
    (15, Entry("Good", "Well funded")),
    (20, Entry("Excellent", "Abundant resources")),
]

# Military facilities
FORTIFICATION_MILITARY_FEATURES = [
    "Barracks",
    "Armory",
    "Training Grounds",
    "Watchtowers",
    "Walls",
    "Gates",
    "Stables",
]

# Support facilities
FORTIFICATION_SUPPORT_FEATURES = [
    "Infirmary",
    "Supply Store",
    "Kitchen",
    "Chapel",
    "Command Center",
]

# Services for garrison
FORTIFICATION_SERVICES = ["Blacksmith", "Armorer", "Healer", "Quartermaster", "Tavern"]

# Limited shops (mostly military-focused)
FORTIFICATION_SHOPS = ["Blacksmith", "Armorer", "Leatherworker", "Weaponsmith", "Herbalist"]

# Worship
FORTIFICATION_WORSHIP_PLACES = ["Chapel", "Shrine"]
