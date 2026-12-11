"""Dice tables and word lists used by the settlement generators.

Tables are lists of ``(max_roll, value)`` pairs consumed by ``DiceRoller.select_from_table``.
Tables shared by several generators are prefixed ``COMMON_``.
"""


# ======== TRADING POST ========

# Location (d10)
TRADING_POST_LOCATION = [
    (1, "Coast - Near water and maritime trade"),
    (2, "Forest - Among dense trees"),
    (3, "Mountains - Rocky pass or high peak"),
    (4, "Plains - Open fields"),
    (5, "River - Near flowing water"),
    (6, "Swamp - Stagnant waters"),
    (7, "Underground - Cave network"),
    (8, "Valley - Sunken terrain"),
    (9, "Tundra - Very cold environment"),
    (10, "Desert - Arid, dry environment"),
]

# Age (d20) - Modifies visitor flow
TRADING_POST_AGE = [
    (3, ("Recent", -1)),
    (8, ("Established", 0)),
    (13, ("Long-lived", 1)),
    (17, ("Old", 2)),
    (19, ("Ancient", 3)),
    (20, ("Unknown", 4)),
]

# Specialty (d6)
TRADING_POST_SPECIALTY = [
    (1, "Unusual shipping methods"),
    (2, "Food and beverage"),
    (3, "Hospitality - Quality inn"),
    (4, "Information hub"),
    (5, "Connections - Finding services"),
    (6, "Unscrupulous contractors - Mercenaries"),
]

TRADING_POST_VISITOR_FLOW = [
    (2, ("Desert - No visitors", 0, 2)),
    (6, ("Groups - Few visitors", 1, 1)),
    (14, ("Clusters - Regular visitors", 2, 0)),
    (18, ("Crowds - Many visitors", 3, -1)),
    (20, ("Masses - Constant flow", 4, -2)),
]

# Condition (d20) - Modifies wealth
TRADING_POST_CONDITION = [
    (3, ("Ramshackle", -6)),
    (8, ("Poor", -3)),
    (14, ("Decent", 0)),
    (18, ("Good", 3)),
    (20, ("Immaculate", 6)),
]

TRADING_POST_SIZE = [
    (3, "Tiny"),
    (7, "Minute"),
    (11, "Small"),
    (15, "Medium"),
    (18, "Large"),
    (20, "Huge"),
]

# Demographics (d20)
TRADING_POST_DEMOGRAPHICS = [
    (5, "Single race - 100%"),
    (10, "Two races - 60/40"),
    (14, "Normal distribution - 50/25/15/10"),
    (17, "Wide distribution - 20% primary, rest mixed"),
    (19, "Contrast - 80/20"),
    (20, "Changing - No fixed distribution"),
]

# Attitude (d20)
TRADING_POST_ATTITUDE = [
    (2, "Hostile - Unfriendly to visitors"),
    (6, "Unfriendly - Suspicious or fearful"),
    (14, "Neutral - Distant but can be pleasant"),
    (18, "Friendly - Welcoming"),
    (20, "Open - Welcoming, visitors celebrated"),
]

# Population Density (d20)
TRADING_POST_POPULATION_DENSITY = [
    (2, ("Nearly empty", 0, 2)),
    (6, ("Solitary", 1, 1)),
    (14, ("Balanced", 2, 0)),
    (18, ("Congested", 3, -1)),
    (20, ("Overwhelming", 4, -2)),
]

# Leadership (d20)
TRADING_POST_LEADERSHIP = [
    (1, "No leader"),
    (4, "Hereditary ruler"),
    (7, "Merchant prince"),
    (10, "Criminal/Underworld"),
    (13, "Oligarchy - Multiple rulers"),
    (16, "Local council"),
    (19, "Elected leader"),
    (20, "Anarcho-syndicalist commune"),
]

# Law Enforcement (d20)
TRADING_POST_LAW_ENFORCEMENT = [
    (2, ("None", -8)),
    (6, ("Sheriff", -4)),
    (14, ("Small guard", 0)),
    (18, ("Well-equipped guard", 4)),
    (20, ("Overwhelming presence", 8)),
]

TRADING_POST_CRIME_RATE = [
    (2, "Constant crime"),
    (6, "Habitual crime"),
    (14, "Average crime"),
    (18, "Infrequent crime"),
    (20, "Scarce crime"),
]

TRADING_POST_WEALTH = [
    (2, "No resources"),
    (6, "Impoverished"),
    (14, "Average"),
    (17, "Prosperous"),
    (19, "Wealthy"),
    (20, "Rich"),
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
    (1, "Coast - Near water and maritime trade"),
    (2, "Forest - Woodland resources"),
    (3, "Mountains - Mining or herding"),
    (4, "Plains - Agricultural lands"),
    (5, "River - Fishing or water resources"),
    (6, "Swamp - Marshland resources"),
    (7, "Underground - Cave dwelling"),
    (8, "Valley - Protected lowlands"),
    (9, "Tundra - Cold frontier"),
    (10, "Desert - Arid lands"),
]

# Age (d20) - Villages have different age mechanics
VILLAGE_AGE = [
    (5, ("Recent", -5, -4)),  # (name, density_mod, adversity_mod)
    (10, ("Settled", -2, -2)),
    (14, ("Long-lived", 0, 0)),
    (18, ("Old", 0, 2)),
    (20, ("Ancient", 0, 4)),
]

# Resource Production (d6) - Main specialization for villages
VILLAGE_PRODUCTION = [
    (1, "Agriculture - Grain and crops"),
    (2, "Livestock - Herding animals"),
    (3, "Mining - Extracting minerals"),
    (4, "Forestry - Timber and wood"),
    (5, "Fishing - Aquatic resources"),
    (6, "Crafting - Artisan goods"),
]

VILLAGE_ADVERSITY_COUNT = [
    (2, ("None", 0)),
    (6, ("One", 1)),
    (14, ("Two", 2)),
    (18, ("Three", 3)),
    (20, ("Four", 4)),
]

VILLAGE_SIZE = [
    (3, "Tiny"),
    (6, "Small"),
    (10, "Medium"),
    (14, "Large"),
    (18, "Very Large"),
    (20, "Huge"),
]

# Visitor Flow (d20) - Villages can be isolated or along trade routes
VILLAGE_VISITOR_FLOW = [
    (5, "Very Low - Remote isolation"),
    (10, "Low - Rarely visited"),
    (15, "Moderate - Some travelers"),
    (20, "High - On trade route"),
]

VILLAGE_ADVERSITY_KINDS = [
    (3, "Conflict - Internal strife"),
    (6, "Famine - Food shortage"),
    (9, "Incursion - External attack"),
    (12, "Plague - Disease outbreak"),
    (15, "Natural Disaster - Flood, storm, etc."),
    (18, "Betrayal - Treachery or theft"),
    (20, "Loss of Resources - Depletion"),
]

VILLAGE_ADVERSITY_SEVERITY = [
    (5, ("Minor", -1)),
    (10, ("Moderate", -2)),
    (15, ("Severe", -3)),
    (20, ("Catastrophic", -5)),
]

# Demographics (d20)
VILLAGE_DEMOGRAPHICS = [
    (3, "Homogeneous - Single dominant culture"),
    (8, "Mostly Homogeneous - 80/20 split"),
    (13, "Mixed - Multiple cultures"),
    (18, "Diverse - Many different backgrounds"),
    (20, "Highly Diverse - Multicultural"),
]

VILLAGE_POPULATION_DENSITY = [
    (3, "Very Sparse"),
    (8, "Sparse"),
    (13, "Moderate"),
    (18, "Dense"),
    (20, "Very Dense"),
]

# Leadership (d20)
VILLAGE_LEADERSHIP = [
    (3, "No formal leader"),
    (8, "Hereditary elder"),
    (13, "Elected leader"),
    (18, "Council of elders"),
    (20, "Charismatic leader"),
]

# Law Enforcement (d20)
VILLAGE_LAW_ENFORCEMENT = [
    (5, ("None", -2)),
    (10, ("Militia", 0)),
    (15, ("Local watch", 2)),
    (20, ("Organized guard", 4)),
]

VILLAGE_CRIME_RATE = [
    (3, "Very Low - Rare crime"),
    (8, "Low - Infrequent crime"),
    (13, "Moderate - Average crime"),
    (18, "High - Common crime"),
    (20, "Very High - Constant crime"),
]

VILLAGE_WEALTH = [
    (3, "Impoverished"),
    (8, "Poor"),
    (13, "Average"),
    (18, "Prosperous"),
    (20, "Wealthy"),
]

# Attitude (d20)
VILLAGE_ATTITUDE = [
    (3, "Hostile - Suspicious of outsiders"),
    (8, "Unfriendly - Wary"),
    (13, "Neutral - Tolerant"),
    (18, "Friendly - Welcoming"),
    (20, "Very Friendly - Celebrating visitors"),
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
    (1, "Coast"),
    (2, "Forest"),
    (3, "Mountains"),
    (4, "Plains"),
    (5, "River"),
    (6, "Swamp"),
    (7, "Underground"),
    (8, "Valley"),
    (9, "Tundra"),
    (10, "Desert"),
]

# Age (d20)
VILLA_AGE = [
    (5, "Recent"),
    (10, "Established"),
    (15, "Long-lived"),
    (20, "Ancient"),
]

# Primary Focus (d6)
VILLA_FOCUS = [
    (1, "Commerce - Trading focus"),
    (2, "Agriculture - Community farming"),
    (3, "Craft - Artisan production"),
    (4, "Strategic - Location control"),
    (5, "Religious - Spiritual center"),
    (6, "Mixed - Balanced economy"),
]

# Size (d20)
VILLA_SIZE = [
    (5, "Small"),
    (10, "Medium"),
    (15, "Large"),
    (20, "Very Large"),
]

# Visitor Flow (d20)
VILLA_VISITOR_FLOW = [
    (5, "Very Low - Rarely visits"),
    (10, "Low - Occasional visitors"),
    (15, "Moderate - Regular flow"),
    (20, "High - Constant stream"),
]

# Demographics
VILLA_DEMOGRAPHICS = [
    (5, "Homogeneous"),
    (10, "Mostly Homogeneous"),
    (15, "Mixed"),
    (20, "Diverse"),
]

# Population Density
VILLA_POPULATION_DENSITY = [
    (5, "Sparse"),
    (10, "Moderate"),
    (15, "Dense"),
    (20, "Very Dense"),
]

# Leadership
VILLA_LEADERSHIP = [
    (5, "Local lord/lady"),
    (10, "Council"),
    (15, "Elected leader"),
    (20, "Oligarchy"),
]

# Law Enforcement
VILLA_LAW_ENFORCEMENT = [
    (5, "Militia"),
    (10, "Local guard"),
    (15, "Professional guard"),
    (20, "Well-equipped guard"),
]


# ======== COMMON ========

# Crime Rate
COMMON_CRIME_RATE = [
    (5, "Low"),
    (10, "Moderate"),
    (15, "High"),
    (20, "Very High"),
]


# ======== VILLA ========

# Wealth
VILLA_WEALTH = [
    (5, "Poor"),
    (10, "Average"),
    (15, "Prosperous"),
    (20, "Wealthy"),
]

# Attitude
VILLA_ATTITUDE = [
    (5, "Unfriendly"),
    (10, "Neutral"),
    (15, "Friendly"),
    (20, "Very Friendly"),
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
    (1, "Coast"),
    (2, "Forest"),
    (3, "Mountains"),
    (4, "Plains"),
    (5, "River"),
    (6, "Valley"),
    (10, "Crossroads"),
]

# Age
CITY_AGE = [
    (5, "Young"),
    (10, "Mature"),
    (15, "Old"),
    (20, "Ancient"),
]

# Government Type
CITY_GOVERNMENT = [
    (3, "Monarchy"),
    (6, "Republic"),
    (9, "Oligarchy"),
    (12, "Theocracy"),
    (15, "Democracy"),
    (18, "Autocracy"),
    (20, "Mixed"),
]

# Specialty (city focus)
CITY_SPECIALTY = [
    (1, "Trade Hub - Major commerce"),
    (2, "Military Center - Strategic garrison"),
    (3, "Religious Capital - Spiritual focus"),
    (4, "Artisan Hub - Craft production"),
    (5, "Academic Center - Knowledge center"),
    (6, "Mixed - Balanced development"),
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

# Demographics
CITY_DEMOGRAPHICS = [
    (5, "Homogeneous"),
    (10, "Mostly Homogeneous"),
    (15, "Mixed"),
    (20, "Very Diverse"),
]

# Law Enforcement
CITY_LAW_ENFORCEMENT = [
    (5, "Weak"),
    (10, "Moderate"),
    (15, "Strong"),
    (20, "Overwhelming"),
]

# Wealth
CITY_WEALTH = [
    (5, "Poor"),
    (10, "Average"),
    (15, "Prosperous"),
    (20, "Very Wealthy"),
]

# Attitude
CITY_ATTITUDE = [
    (5, "Unfriendly"),
    (10, "Neutral"),
    (15, "Friendly"),
    (20, "Welcoming"),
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
    (1, "River Crossing"),
    (2, "Coastal Harbor"),
    (3, "Mountain Pass"),
    (4, "Great Plains"),
    (5, "Central Valley"),
    (6, "Island"),
    (7, "Delta"),
    (8, "Confluence"),
]

# Age
CAPITAL_AGE = [
    (5, "Founded"),
    (10, "Established"),
    (15, "Historic"),
    (20, "Ancient"),
]

# Government - Capitals have strong governance
CAPITAL_GOVERNMENT = [
    (3, "Absolute Monarchy"),
    (6, "Constitutional Monarchy"),
    (9, "Royal Republic"),
    (12, "Theocracy"),
    (15, "Representative Democracy"),
    (18, "Council of Houses"),
    (20, "Empire"),
]

# Specialty (capital role)
CAPITAL_SPECIALTY = [
    (1, "Political Center - Seat of power"),
    (2, "Religious Center - Spiritual capital"),
    (3, "Commercial Hub - Trade dominance"),
    (4, "Military Capital - Defense focus"),
    (5, "Cultural Center - Arts & learning"),
    (6, "Multi-Purpose - Balanced seat"),
]

# Demographics - Very cosmopolitan
CAPITAL_DEMOGRAPHICS = [
    (3, "Mostly Homogeneous"),
    (8, "Mixed"),
    (13, "Very Mixed"),
    (18, "Extremely Diverse"),
    (20, "Every race represented"),
]

# Law Enforcement - Strong
CAPITAL_LAW_ENFORCEMENT = [
    (3, "Extensive guard"),
    (8, "Professional city watch"),
    (13, "Army garrison"),
    (18, "Elite guard"),
    (20, "Overwhelming military presence"),
]

# Wealth - Capitals are wealthy
CAPITAL_WEALTH = [
    (5, "Prosperous"),
    (10, "Very Wealthy"),
    (15, "Extremely Wealthy"),
    (20, "Fabulously Rich"),
]

# Attitude
CAPITAL_ATTITUDE = [
    (5, "Cold"),
    (10, "Professional"),
    (15, "Welcoming"),
    (20, "Celebrating"),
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
    (1, "Mountain Pass"),
    (2, "River Crossing"),
    (3, "Coastal Defense"),
    (4, "Border Control"),
    (5, "Island Fortress"),
    (6, "Desert Stronghold"),
    (7, "Forest Outpost"),
    (8, "Plains Fort"),
]

# Type of Fortification
FORTIFICATION_TYPES = [
    (1, "Tower"),
    (2, "Fort"),
    (3, "Castle"),
    (4, "Fortress"),
    (5, "Citadel"),
    (6, "Stronghold"),
]

# Age
FORTIFICATION_AGE = [
    (5, "Recent"),
    (10, "Established"),
    (15, "Historic"),
    (20, "Ancient"),
]

# Size (fortifications vary)
FORTIFICATION_SIZE = [
    (5, "Small"),
    (10, "Medium"),
    (15, "Large"),
    (20, "Massive"),
]

# Garrison Size
FORTIFICATION_GARRISON = [
    (5, ("Small", 10, 50)),
    (10, ("Medium", 50, 150)),
    (15, ("Large", 150, 300)),
    (20, ("Huge", 300, 1000)),
]

# Specialty (fortification purpose in settlement context)
FORTIFICATION_SPECIALTY = [
    (1, "Military stronghold"),
    (2, "Prison fortress"),
    (3, "Trade checkpoint"),
    (4, "Resource defense"),
    (5, "Border patrol"),
    (6, "Strategic garrison"),
]

# Visitor Flow (fortifications have controlled access)
FORTIFICATION_VISITOR_FLOW = [
    (5, "Very Low - Restricted access"),
    (10, "Low - Limited visitors"),
    (15, "Moderate - Regulated flow"),
    (20, "High - Open to merchants/officials"),
]

# Purpose
FORTIFICATION_PURPOSE = [
    (1, "Border Defense"),
    (2, "Trade Control"),
    (3, "Prisoner Holding"),
    (4, "Strategic Position"),
    (5, "Resource Protection"),
    (6, "Outpost"),
]

# Commander Type
FORTIFICATION_COMMANDER_TYPE = [
    (3, "Military Commander"),
    (6, "Local Noble"),
    (9, "Mercenary Captain"),
    (12, "Royal Officer"),
    (15, "Elder/Leader"),
    (18, "Council"),
    (20, "Autonomous"),
]

# Condition
FORTIFICATION_CONDITION = [
    (5, "Poor"),
    (10, "Fair"),
    (15, "Good"),
    (20, "Excellent"),
]

# Morale
FORTIFICATION_MORALE = [
    (5, "Low"),
    (10, "Fair"),
    (15, "Good"),
    (20, "Excellent"),
]

# Relations with neighbors
FORTIFICATION_RELATIONS = [
    (5, "Hostile"),
    (10, "Tense"),
    (15, "Neutral"),
    (20, "Friendly"),
]

# Crime Rate (fortifications have controlled crime)
FORTIFICATION_CRIME_RATE = [
    (5, "Very Low - Strictly enforced"),
    (10, "Low - Well controlled"),
    (15, "Moderate - Some petty crime"),
    (20, "High - Corruption within ranks"),
]

# Wealth (based on condition and garrison size)
FORTIFICATION_WEALTH = [
    (5, "Poor - Basic supplies only"),
    (10, "Fair - Adequate resources"),
    (15, "Good - Well funded"),
    (20, "Excellent - Abundant resources"),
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
