#!/usr/bin/env python3
"""
Enclave Autobuild System
Complete procedural generation system for fantasy settlements based on enclaves.md
Supports: Trading Posts, Villages, Villas, Cities, Capitals, Fortifications
"""

import hashlib
import json
import random
from dataclasses import asdict, dataclass, field
from enum import Enum
from typing import Any


class SettlementType(Enum):
    """Supported settlement types"""

    TRADING_POST = "puestos_comerciales"
    VILLAGE = "pueblos"
    VILLA = "villas"
    CITY = "ciudades"
    CAPITAL = "capitales"
    FORTIFICATION = "fortificaciones"


class DiceRoll(Enum):
    """Dice types available in the generation system"""

    D4 = 4
    D6 = 6
    D8 = 8
    D10 = 10
    D20 = 20


@dataclass
class Characteristic:
    """Base class for settlement characteristics"""

    value: Any
    modifier: int = 0
    description: str = ""


@dataclass
class Settlement:
    """Complete settlement data"""

    settlement_type: SettlementType
    name: str = "Unnamed Settlement"
    seed: int | None = None

    # Basic Information (Paso 1)
    location: str = ""
    age: str = ""
    specialty: str = ""
    visitor_flow: str = ""
    condition: str = ""
    size: str = ""

    # Community (Paso 2)
    demographics: str = ""
    attitude: str = ""
    population_density: str = ""
    leadership: str = ""
    law_enforcement: str = ""
    crime_rate: str = ""
    wealth: str = ""

    # Places of Interest (Paso 3)
    shops: list[str] = field(default_factory=list)
    services: list[str] = field(default_factory=list)
    worship_places: list[str] = field(default_factory=list)

    # Detailed characteristics
    characteristics: dict[str, Any] = field(default_factory=dict)
    modifiers: dict[str, int] = field(default_factory=dict)
    lore: str = ""


def seed_from_text(text: str) -> int:
    """Derive a stable seed (0-999999) from text; unlike hash(), identical across runs."""
    return int(hashlib.sha256(text.encode()).hexdigest(), 16) % 1000000


class DiceRoller:
    """Handles all dice rolling with optional seeding for reproducibility"""

    def __init__(self, seed: int | None = None):
        if seed is not None:
            self.seed = seed
        else:
            self.seed = random.randint(0, 1000000)
        # Private generator: never touches the global random state
        self.rng = random.Random(self.seed)

    def roll(self, dice_type: int, modifier: int = 0) -> int:
        """Roll a single die with optional modifier"""
        result = self.rng.randint(1, dice_type)
        return max(1, result + modifier)  # Ensure never below 1

    def roll_multiple(self, count: int, dice_type: int, modifier: int = 0) -> int:
        """Roll multiple dice and sum results"""
        total = sum(self.rng.randint(1, dice_type) for _ in range(count))
        return max(1, total + modifier)

    def select_from_table(self, table: list[tuple[int, Any]], roll: int) -> Any:
        """Select from a lookup table based on roll result"""
        for threshold, value in sorted(table, key=lambda x: x[0]):
            if roll <= threshold:
                return value
        return table[-1][1]  # Return last if roll exceeds all


class TradingPostGenerator:
    """Generates Trading Posts (Puestos Comerciales)"""

    def __init__(self, roller: DiceRoller):
        self.roller = roller
        self.settlement = Settlement(settlement_type=SettlementType.TRADING_POST)

    def generate(self, name: str | None = None) -> Settlement:
        """Generate a complete trading post"""
        self.settlement.name = name or f"Trading Post #{self.roller.rng.randint(1, 999)}"
        self.settlement.seed = self.roller.seed

        # Paso 1: Basic Information
        self._paso_1()

        # Paso 2: Community
        self._paso_2()

        # Paso 3: Places of Interest
        self._paso_3()

        self._generate_lore()
        return self.settlement

    def _paso_1(self):
        """Generate basic information"""
        # Location (d10)
        location_table = [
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
        location_roll = self.roller.roll(10)
        self.settlement.location = self.roller.select_from_table(location_table, location_roll)

        # Age (d20) - Modifies visitor flow
        age_table = [
            (3, ("Recent", -1)),
            (8, ("Established", 0)),
            (13, ("Long-lived", 1)),
            (17, ("Old", 2)),
            (19, ("Ancient", 3)),
            (20, ("Unknown", 4)),
        ]
        age_roll = self.roller.roll(20)
        self.settlement.age, age_modifier = self.roller.select_from_table(age_table, age_roll)
        self.settlement.modifiers["visitor_flow"] = age_modifier

        # Specialty (d6)
        specialty_table = [
            (1, "Unusual shipping methods"),
            (2, "Food and beverage"),
            (3, "Hospitality - Quality inn"),
            (4, "Information hub"),
            (5, "Connections - Finding services"),
            (6, "Unscrupulous contractors - Mercenaries"),
        ]
        specialty_roll = self.roller.roll(6)
        self.settlement.specialty = self.roller.select_from_table(specialty_table, specialty_roll)

        # Visitor Flow (d20) - Modified by Age
        visitor_flow_roll = self.roller.roll(20, self.settlement.modifiers.get("visitor_flow", 0))
        visitor_flow_table = [
            (2, ("Desert - No visitors", 0, 2)),
            (6, ("Groups - Few visitors", 1, 1)),
            (14, ("Clusters - Regular visitors", 2, 0)),
            (18, ("Crowds - Many visitors", 3, -1)),
            (20, ("Masses - Constant flow", 4, -2)),
        ]
        self.settlement.visitor_flow, size_mod, crime_mod = self.roller.select_from_table(
            visitor_flow_table, visitor_flow_roll
        )
        self.settlement.modifiers["size"] = self.settlement.modifiers.get("size", 0) + size_mod
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Condition (d20) - Modifies wealth
        condition_table = [
            (3, ("Ramshackle", -6)),
            (8, ("Poor", -3)),
            (14, ("Decent", 0)),
            (18, ("Good", 3)),
            (20, ("Immaculate", 6)),
        ]
        condition_roll = self.roller.roll(20)
        self.settlement.condition, wealth_mod = self.roller.select_from_table(
            condition_table, condition_roll
        )
        self.settlement.modifiers["wealth"] = (
            self.settlement.modifiers.get("wealth", 0) + wealth_mod
        )

        # Size (d20) - Modified by visitor flow and condition
        size_roll = self.roller.roll(20, self.settlement.modifiers.get("size", 0))
        size_table = [
            (3, "Tiny"),
            (7, "Minute"),
            (11, "Small"),
            (15, "Medium"),
            (18, "Large"),
            (20, "Huge"),
        ]
        self.settlement.size = self.roller.select_from_table(size_table, size_roll)

    def _paso_2(self):
        """Generate community characteristics"""
        # Demographics (d20)
        demographics_table = [
            (5, "Single race - 100%"),
            (10, "Two races - 60/40"),
            (14, "Normal distribution - 50/25/15/10"),
            (17, "Wide distribution - 20% primary, rest mixed"),
            (19, "Contrast - 80/20"),
            (20, "Changing - No fixed distribution"),
        ]
        demographics_roll = self.roller.roll(20)
        self.settlement.demographics = self.roller.select_from_table(
            demographics_table, demographics_roll
        )

        # Attitude (d20)
        attitude_table = [
            (2, "Hostile - Unfriendly to visitors"),
            (6, "Unfriendly - Suspicious or fearful"),
            (14, "Neutral - Distant but can be pleasant"),
            (18, "Friendly - Welcoming"),
            (20, "Open - Welcoming, visitors celebrated"),
        ]
        attitude_roll = self.roller.roll(20)
        self.settlement.attitude = self.roller.select_from_table(attitude_table, attitude_roll)

        # Population Density (d20)
        density_table = [
            (2, ("Nearly empty", 0, 2)),
            (6, ("Solitary", 1, 1)),
            (14, ("Balanced", 2, 0)),
            (18, ("Congested", 3, -1)),
            (20, ("Overwhelming", 4, -2)),
        ]
        density_roll = self.roller.roll(20)
        self.settlement.population_density, size_mod, crime_mod = self.roller.select_from_table(
            density_table, density_roll
        )
        self.settlement.modifiers["size"] = self.settlement.modifiers.get("size", 0) + size_mod
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Leadership (d20)
        leadership_table = [
            (1, "No leader"),
            (4, "Hereditary ruler"),
            (7, "Merchant prince"),
            (10, "Criminal/Underworld"),
            (13, "Oligarchy - Multiple rulers"),
            (16, "Local council"),
            (19, "Elected leader"),
            (20, "Anarcho-syndicalist commune"),
        ]
        leadership_roll = self.roller.roll(20)
        self.settlement.leadership = self.roller.select_from_table(
            leadership_table, leadership_roll
        )

        # Law Enforcement (d20)
        law_table = [
            (2, ("None", -8)),
            (6, ("Sheriff", -4)),
            (14, ("Small guard", 0)),
            (18, ("Well-equipped guard", 4)),
            (20, ("Overwhelming presence", 8)),
        ]
        law_roll = self.roller.roll(20)
        self.settlement.law_enforcement, crime_mod = self.roller.select_from_table(
            law_table, law_roll
        )
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Crime Rate (d20) - Final with all modifiers
        crime_roll = self.roller.roll(20, self.settlement.modifiers.get("crime", 0))
        crime_table = [
            (2, "Constant crime"),
            (6, "Habitual crime"),
            (14, "Average crime"),
            (18, "Infrequent crime"),
            (20, "Scarce crime"),
        ]
        self.settlement.crime_rate = self.roller.select_from_table(crime_table, crime_roll)

        # Wealth (d20) - Modified by condition
        wealth_roll = self.roller.roll(20, self.settlement.modifiers.get("wealth", 0))
        wealth_table = [
            (2, "No resources"),
            (6, "Impoverished"),
            (14, "Average"),
            (17, "Prosperous"),
            (19, "Wealthy"),
            (20, "Rich"),
        ]
        self.settlement.wealth = self.roller.select_from_table(wealth_table, wealth_roll)

    def _paso_3(self):
        """Generate places of interest"""
        # Number of shops based on size
        size_to_shops = {
            "Tiny": (2, 10),
            "Minute": (4, 12),
            "Small": (6, 14),
            "Medium": (8, 16),
            "Large": (10, 18),
            "Huge": (12, 20),
        }

        min_shops, max_shops = size_to_shops.get(self.settlement.size, (1, 5))
        shop_count = self.roller.rng.randint(min_shops, max_shops)

        # Sample shops list
        shops = [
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
        self.settlement.shops = self.roller.rng.sample(shops, min(shop_count, len(shops)))

        # Services
        services = [
            "Inn",
            "Stables",
            "Moneylender",
            "Hired Blades",
            "Healer",
            "Lodging",
            "Guides",
            "Caravan Master",
        ]
        service_count = self.roller.rng.randint(1, 4)
        self.settlement.services = self.roller.rng.sample(
            services, min(service_count, len(services))
        )

        # Worship places
        worship_places = ["Temple", "Shrine", "Cult Location", "Altar"]
        worship_count = self.roller.rng.randint(1, 2)
        self.settlement.worship_places = self.roller.rng.sample(
            worship_places, min(worship_count, len(worship_places))
        )

    def _generate_lore(self):
        """Generate narrative lore"""
        lore = f"""
Trading Post: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
SPECIALTY: {self.settlement.specialty}

This {self.settlement.size.lower()} trading post serves as a hub for {self.settlement.visitor_flow.lower()}. 
The settlement is in {self.settlement.condition.lower()} condition and is known to be {self.settlement.attitude.lower()}.

POPULATION & GOVERNANCE:
- Demographics: {self.settlement.demographics}
- Population Density: {self.settlement.population_density}
- Leadership: {self.settlement.leadership}
- Law Enforcement: {self.settlement.law_enforcement}
- Crime Rate: {self.settlement.crime_rate}
- Population Wealth: {self.settlement.wealth}

ESTABLISHMENTS:
Shops: {", ".join(self.settlement.shops)}
Services: {", ".join(self.settlement.services)}
Worship: {", ".join(self.settlement.worship_places)}
        """.strip()
        self.settlement.lore = lore


# ===== VILLAGE GENERATOR =====
# Village (Pueblo) Generator
class VillageGenerator:
    """Generate a Village (Pueblo) settlement"""

    def __init__(self, roller):
        self.roller = roller
        self.settlement = None

    def generate(self, name: str | None = None) -> Settlement:
        """Generate complete village"""

        self.settlement = Settlement(
            settlement_type=SettlementType.VILLAGE,
            name=name or f"Village #{self.roller.rng.randint(100, 999)}",
            seed=self.roller.seed,
        )

        self._paso_1()
        self._paso_2()
        self._paso_3()
        self._generate_lore()

        return self.settlement

    def _paso_1(self):
        """Paso 1: Basic Information"""
        # Location (d10)
        location_table = [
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
        self.settlement.location = self.roller.select_from_table(
            location_table, self.roller.roll(10)
        )

        # Age (d20) - Villages have different age mechanics
        age_table = [
            (5, ("Recent", -5, -4)),  # (name, density_mod, adversity_mod)
            (10, ("Settled", -2, -2)),
            (14, ("Long-lived", 0, 0)),
            (18, ("Old", 0, 2)),
            (20, ("Ancient", 0, 4)),
        ]
        age_result = self.roller.select_from_table(age_table, self.roller.roll(20))
        self.settlement.age = age_result[0]
        self.settlement.modifiers["density"] = age_result[1]
        self.settlement.modifiers["adversity"] = age_result[2]

        # Resource Production (d6) - Main specialization for villages
        production_table = [
            (1, "Agriculture - Grain and crops"),
            (2, "Livestock - Herding animals"),
            (3, "Mining - Extracting minerals"),
            (4, "Forestry - Timber and wood"),
            (5, "Fishing - Aquatic resources"),
            (6, "Crafting - Artisan goods"),
        ]
        self.settlement.specialty = self.roller.select_from_table(
            production_table, self.roller.roll(6)
        )

        # Adversities (d20) - Villages have vulnerability to adversities
        adversity_roll = self.roller.roll(20, self.settlement.modifiers.get("adversity", 0))
        adversity_table = [
            (2, ("None", 0)),
            (6, ("One", 1)),
            (14, ("Two", 2)),
            (18, ("Three", 3)),
            (20, ("Four", 4)),
        ]
        adversity_name, adversity_count = self.roller.select_from_table(
            adversity_table, adversity_roll
        )
        self.settlement.adversities_count = adversity_count

        # Generate adversities if any
        self.settlement.adversities = []
        for _ in range(adversity_count):
            adversity_type_roll = self.roller.roll(20)
            adversity_type_table = [
                (3, "Conflict - Internal strife"),
                (6, "Famine - Food shortage"),
                (9, "Incursion - External attack"),
                (12, "Plague - Disease outbreak"),
                (15, "Natural Disaster - Flood, storm, etc."),
                (18, "Betrayal - Treachery or theft"),
                (20, "Loss of Resources - Depletion"),
            ]
            adversity_type = self.roller.select_from_table(
                adversity_type_table, adversity_type_roll
            )

            adversity_result_roll = self.roller.roll(20)
            result_table = [
                (5, ("Minor", -1)),
                (10, ("Moderate", -2)),
                (15, ("Severe", -3)),
                (20, ("Catastrophic", -5)),
            ]
            result_severity, result_mod = self.roller.select_from_table(
                result_table, adversity_result_roll
            )

            self.settlement.adversities.append(f"{adversity_type} ({result_severity})")
            self.settlement.modifiers["density"] = (
                self.settlement.modifiers.get("density", 0) + result_mod
            )
            self.settlement.modifiers["wealth"] = (
                self.settlement.modifiers.get("wealth", 0) + result_mod
            )

        # Size (d20) - Based on population density modifications
        size_roll = self.roller.roll(20, self.settlement.modifiers.get("density", 0))
        size_table = [
            (3, "Tiny"),
            (6, "Small"),
            (10, "Medium"),
            (14, "Large"),
            (18, "Very Large"),
            (20, "Huge"),
        ]
        self.settlement.size = self.roller.select_from_table(size_table, size_roll)

        # Visitor Flow (d20) - Villages can be isolated or along trade routes
        visitor_table = [
            (5, "Very Low - Remote isolation"),
            (10, "Low - Rarely visited"),
            (15, "Moderate - Some travelers"),
            (20, "High - On trade route"),
        ]
        self.settlement.visitor_flow = self.roller.select_from_table(
            visitor_table, self.roller.roll(20)
        )

    def _paso_2(self):
        """Paso 2: Community Characteristics"""
        # Demographics (d20)
        demographics_table = [
            (3, "Homogeneous - Single dominant culture"),
            (8, "Mostly Homogeneous - 80/20 split"),
            (13, "Mixed - Multiple cultures"),
            (18, "Diverse - Many different backgrounds"),
            (20, "Highly Diverse - Multicultural"),
        ]
        self.settlement.demographics = self.roller.select_from_table(
            demographics_table, self.roller.roll(20)
        )

        # Population Density (modified by Age and Adversities)
        density_roll = self.roller.roll(20, self.settlement.modifiers.get("density", 0))
        density_table = [
            (3, "Very Sparse"),
            (8, "Sparse"),
            (13, "Moderate"),
            (18, "Dense"),
            (20, "Very Dense"),
        ]
        self.settlement.population_density = self.roller.select_from_table(
            density_table, density_roll
        )

        # Leadership (d20)
        leadership_table = [
            (3, "No formal leader"),
            (8, "Hereditary elder"),
            (13, "Elected leader"),
            (18, "Council of elders"),
            (20, "Charismatic leader"),
        ]
        self.settlement.leadership = self.roller.select_from_table(
            leadership_table, self.roller.roll(20)
        )

        # Law Enforcement (d20)
        law_table = [
            (5, ("None", -2)),
            (10, ("Militia", 0)),
            (15, ("Local watch", 2)),
            (20, ("Organized guard", 4)),
        ]
        self.settlement.law_enforcement, crime_mod = self.roller.select_from_table(
            law_table, self.roller.roll(20)
        )
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Crime Rate (d20)
        crime_roll = self.roller.roll(20, self.settlement.modifiers.get("crime", 0))
        crime_table = [
            (3, "Very Low - Rare crime"),
            (8, "Low - Infrequent crime"),
            (13, "Moderate - Average crime"),
            (18, "High - Common crime"),
            (20, "Very High - Constant crime"),
        ]
        self.settlement.crime_rate = self.roller.select_from_table(crime_table, crime_roll)

        # Wealth (d20) - Modified by Condition/Adversities
        wealth_roll = self.roller.roll(20, self.settlement.modifiers.get("wealth", 0))
        wealth_table = [
            (3, "Impoverished"),
            (8, "Poor"),
            (13, "Average"),
            (18, "Prosperous"),
            (20, "Wealthy"),
        ]
        self.settlement.wealth = self.roller.select_from_table(wealth_table, wealth_roll)

        # Attitude (d20)
        attitude_table = [
            (3, "Hostile - Suspicious of outsiders"),
            (8, "Unfriendly - Wary"),
            (13, "Neutral - Tolerant"),
            (18, "Friendly - Welcoming"),
            (20, "Very Friendly - Celebrating visitors"),
        ]
        self.settlement.attitude = self.roller.select_from_table(
            attitude_table, self.roller.roll(20)
        )

    def _paso_3(self):
        """Paso 3: Places of Interest"""
        # Shops (based on size)
        size_to_shops = {
            "Tiny": (2, 4),
            "Small": (3, 6),
            "Medium": (4, 8),
            "Large": (5, 12),
            "Very Large": (6, 15),
            "Huge": (8, 20),
        }

        shops_list = [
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

        min_shops, max_shops = size_to_shops.get(self.settlement.size, (2, 4))
        shop_count = self.roller.rng.randint(min_shops, max_shops)
        self.settlement.shops = self.roller.rng.sample(shops_list, min(shop_count, len(shops_list)))

        # Services (1-2 for villages)
        services_list = ["Inn", "Healer", "Blacksmith", "Stable", "Miller", "Herbalist"]
        service_count = self.roller.roll(2)
        self.settlement.services = self.roller.rng.sample(
            services_list, min(service_count, len(services_list))
        )

        # Worship (1-2)
        worship_list = ["Temple", "Shrine", "Sacred Grove", "Altar"]
        worship_count = self.roller.roll(2)
        self.settlement.worship_places = self.roller.rng.sample(
            worship_list, min(worship_count, len(worship_list))
        )

    def _generate_lore(self):
        """Generate narrative description"""
        adversity_text = ""
        if self.settlement.adversities:
            adversity_text = f"\n\nChallenges: The village has faced {len(self.settlement.adversities)} adversity/adversities: {', '.join(self.settlement.adversities)}."

        lore = f"""Village: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
SPECIALTY: {self.settlement.specialty}

This {self.settlement.size.lower()} village is focused on {self.settlement.specialty.lower()}. 
The community is {self.settlement.demographics.lower()} and {self.settlement.population_density.lower()}.
The settlement is {self.settlement.wealth.lower()} and known to be {self.settlement.attitude.lower()}.{adversity_text}

COMMUNITY:
- Leadership: {self.settlement.leadership}
- Law Enforcement: {self.settlement.law_enforcement}
- Crime Rate: {self.settlement.crime_rate}
- Population Wealth: {self.settlement.wealth}
- Community Attitude: {self.settlement.attitude}

ESTABLISHMENTS:
Shops: {", ".join(self.settlement.shops)}
Services: {", ".join(self.settlement.services)}
Worship: {", ".join(self.settlement.worship_places)}
        """.strip()
        self.settlement.lore = lore


# Villa Generator
class VillaGenerator:
    """Generate a Villa settlement - hybrid between Trading Post and Village"""

    def __init__(self, roller):
        self.roller = roller
        self.settlement = None

    def generate(self, name: str | None = None) -> Settlement:
        """Generate complete villa"""

        self.settlement = Settlement(
            settlement_type=SettlementType.VILLA,
            name=name or f"Villa #{self.roller.rng.randint(100, 999)}",
            seed=self.roller.seed,
        )

        self._paso_1()
        self._paso_2()
        self._paso_3()
        self._generate_lore()

        return self.settlement

    def _paso_1(self):
        """Paso 1: Basic Information"""
        # Location (d10)
        location_table = [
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
        self.settlement.location = self.roller.select_from_table(
            location_table, self.roller.roll(10)
        )

        # Age (d20)
        age_table = [
            (5, "Recent"),
            (10, "Established"),
            (15, "Long-lived"),
            (20, "Ancient"),
        ]
        self.settlement.age = self.roller.select_from_table(age_table, self.roller.roll(20))

        # Primary Focus (d6)
        focus_table = [
            (1, "Commerce - Trading focus"),
            (2, "Agriculture - Community farming"),
            (3, "Craft - Artisan production"),
            (4, "Strategic - Location control"),
            (5, "Religious - Spiritual center"),
            (6, "Mixed - Balanced economy"),
        ]
        self.settlement.specialty = self.roller.select_from_table(focus_table, self.roller.roll(6))

        # Size (d20)
        size_table = [
            (5, "Small"),
            (10, "Medium"),
            (15, "Large"),
            (20, "Very Large"),
        ]
        self.settlement.size = self.roller.select_from_table(size_table, self.roller.roll(20))

        # Visitor Flow (d20)
        visitor_table = [
            (5, "Very Low - Rarely visits"),
            (10, "Low - Occasional visitors"),
            (15, "Moderate - Regular flow"),
            (20, "High - Constant stream"),
        ]
        self.settlement.visitor_flow = self.roller.select_from_table(
            visitor_table, self.roller.roll(20)
        )

    def _paso_2(self):
        """Paso 2: Community Characteristics"""
        # Demographics
        demographics_table = [
            (5, "Homogeneous"),
            (10, "Mostly Homogeneous"),
            (15, "Mixed"),
            (20, "Diverse"),
        ]
        self.settlement.demographics = self.roller.select_from_table(
            demographics_table, self.roller.roll(20)
        )

        # Population Density
        density_table = [
            (5, "Sparse"),
            (10, "Moderate"),
            (15, "Dense"),
            (20, "Very Dense"),
        ]
        self.settlement.population_density = self.roller.select_from_table(
            density_table, self.roller.roll(20)
        )

        # Leadership
        leadership_table = [
            (5, "Local lord/lady"),
            (10, "Council"),
            (15, "Elected leader"),
            (20, "Oligarchy"),
        ]
        self.settlement.leadership = self.roller.select_from_table(
            leadership_table, self.roller.roll(20)
        )

        # Law Enforcement
        law_table = [
            (5, "Militia"),
            (10, "Local guard"),
            (15, "Professional guard"),
            (20, "Well-equipped guard"),
        ]
        self.settlement.law_enforcement = self.roller.select_from_table(
            law_table, self.roller.roll(20)
        )

        # Crime Rate
        crime_table = [
            (5, "Low"),
            (10, "Moderate"),
            (15, "High"),
            (20, "Very High"),
        ]
        self.settlement.crime_rate = self.roller.select_from_table(
            crime_table, self.roller.roll(20)
        )

        # Wealth
        wealth_table = [
            (5, "Poor"),
            (10, "Average"),
            (15, "Prosperous"),
            (20, "Wealthy"),
        ]
        self.settlement.wealth = self.roller.select_from_table(wealth_table, self.roller.roll(20))

        # Attitude
        attitude_table = [
            (5, "Unfriendly"),
            (10, "Neutral"),
            (15, "Friendly"),
            (20, "Very Friendly"),
        ]
        self.settlement.attitude = self.roller.select_from_table(
            attitude_table, self.roller.roll(20)
        )

    def _paso_3(self):
        """Paso 3: Places of Interest"""
        shops_list = [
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

        size_to_count = {
            "Small": (5, 10),
            "Medium": (8, 15),
            "Large": (12, 20),
            "Very Large": (15, 30),
        }
        min_c, max_c = size_to_count.get(self.settlement.size, (5, 10))
        shop_count = self.roller.rng.randint(min_c, max_c)
        self.settlement.shops = self.roller.rng.sample(shops_list, min(shop_count, len(shops_list)))

        services_list = ["Inn", "Stables", "Healer", "Guides", "Blacksmith", "Banking"]
        self.settlement.services = self.roller.rng.sample(services_list, self.roller.roll(3))

        worship_list = ["Temple", "Shrine", "Altar", "Sacred Site"]
        self.settlement.worship_places = self.roller.rng.sample(worship_list, self.roller.roll(2))

    def _generate_lore(self):
        """Generate narrative"""
        lore = f"""Villa: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
SPECIALTY: {self.settlement.specialty}

This {self.settlement.size.lower()} villa combines commerce and community. The settlement features both merchant activity and established community structures.

COMMUNITY:
- Demographics: {self.settlement.demographics}
- Population Density: {self.settlement.population_density}
- Leadership: {self.settlement.leadership}
- Law Enforcement: {self.settlement.law_enforcement}
- Crime Rate: {self.settlement.crime_rate}
- Wealth: {self.settlement.wealth}
- Attitude: {self.settlement.attitude}

ESTABLISHMENTS:
Shops: {", ".join(self.settlement.shops)}
Services: {", ".join(self.settlement.services)}
Worship: {", ".join(self.settlement.worship_places)}
        """.strip()
        self.settlement.lore = lore


# ===== CITY & CAPITAL GENERATORS =====
# City (Ciudad) Generator
class CityGenerator:
    """Generate a City (Ciudad) settlement with districts"""

    def __init__(self, roller):
        self.roller = roller
        self.settlement = None

    def generate(self, name: str | None = None) -> Settlement:
        """Generate complete city"""
        self.settlement = Settlement(
            settlement_type=SettlementType.CITY,
            name=name or f"City #{self.roller.rng.randint(100, 999)}",
            seed=self.roller.seed,
        )

        self._paso_1()
        self._paso_2()
        self._paso_3()
        self._generate_lore()

        return self.settlement

    def _paso_1(self):
        """Paso 1: Basic Information"""
        # Location
        location_table = [
            (1, "Coast"),
            (2, "Forest"),
            (3, "Mountains"),
            (4, "Plains"),
            (5, "River"),
            (6, "Valley"),
            (10, "Crossroads"),
        ]
        self.settlement.location = self.roller.select_from_table(
            location_table, self.roller.roll(10)
        )

        # Age
        age_table = [
            (5, "Young"),
            (10, "Mature"),
            (15, "Old"),
            (20, "Ancient"),
        ]
        self.settlement.age = self.roller.select_from_table(age_table, self.roller.roll(20))

        # Government Type
        gov_table = [
            (3, "Monarchy"),
            (6, "Republic"),
            (9, "Oligarchy"),
            (12, "Theocracy"),
            (15, "Democracy"),
            (18, "Autocracy"),
            (20, "Mixed"),
        ]
        self.settlement.leadership = self.roller.select_from_table(gov_table, self.roller.roll(20))

        # Size (always large for cities)
        self.settlement.size = "Large"

        # Specialty (city focus)
        specialty_table = [
            (1, "Trade Hub - Major commerce"),
            (2, "Military Center - Strategic garrison"),
            (3, "Religious Capital - Spiritual focus"),
            (4, "Artisan Hub - Craft production"),
            (5, "Academic Center - Knowledge center"),
            (6, "Mixed - Balanced development"),
        ]
        self.settlement.specialty = self.roller.select_from_table(
            specialty_table, self.roller.roll(6)
        )

        # Visitor Flow (cities always have high flow)
        self.settlement.visitor_flow = "Very High - Major destination"

        # Number of Districts (d4+2 = 3-6 districts)
        district_count = self.roller.roll(4) + 2
        self.settlement.districts = []

        district_types = [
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

        selected_types = self.roller.rng.sample(
            district_types, min(district_count, len(district_types))
        )
        for _i, dtype in enumerate(selected_types):
            self.settlement.districts.append(
                {
                    "name": dtype,
                    "population": ["Small", "Medium", "Large"][self.roller.roll(3) % 3],
                    "character": ["Rich", "Moderate", "Poor"][self.roller.roll(3) % 3],
                }
            )

    def _paso_2(self):
        """Paso 2: Community Characteristics"""
        # Demographics
        demographics_table = [
            (5, "Homogeneous"),
            (10, "Mostly Homogeneous"),
            (15, "Mixed"),
            (20, "Very Diverse"),
        ]
        self.settlement.demographics = self.roller.select_from_table(
            demographics_table, self.roller.roll(20)
        )

        # Population Density - Always high for cities
        self.settlement.population_density = "High - Urban density"

        # Law Enforcement
        law_table = [
            (5, "Weak"),
            (10, "Moderate"),
            (15, "Strong"),
            (20, "Overwhelming"),
        ]
        self.settlement.law_enforcement = self.roller.select_from_table(
            law_table, self.roller.roll(20)
        )

        # Crime Rate
        crime_table = [
            (5, "Low"),
            (10, "Moderate"),
            (15, "High"),
            (20, "Very High"),
        ]
        self.settlement.crime_rate = self.roller.select_from_table(
            crime_table, self.roller.roll(20)
        )

        # Wealth
        wealth_table = [
            (5, "Poor"),
            (10, "Average"),
            (15, "Prosperous"),
            (20, "Very Wealthy"),
        ]
        self.settlement.wealth = self.roller.select_from_table(wealth_table, self.roller.roll(20))

        # Attitude
        attitude_table = [
            (5, "Unfriendly"),
            (10, "Neutral"),
            (15, "Friendly"),
            (20, "Welcoming"),
        ]
        self.settlement.attitude = self.roller.select_from_table(
            attitude_table, self.roller.roll(20)
        )

    def _paso_3(self):
        """Paso 3: Landmarks and Features"""
        # Major landmarks
        landmarks = [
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

        landmark_count = self.roller.roll(4) + 2
        self.settlement.landmarks = self.roller.rng.sample(
            landmarks, min(landmark_count, len(landmarks))
        )

        # Create shop distribution across districts
        shops = [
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
        self.settlement.shops = self.roller.rng.sample(shops, min(20, len(shops)))

        # Major services
        services = [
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
        self.settlement.services = self.roller.rng.sample(services, min(8, len(services)))

        # Worship
        worship = ["Great Temple", "Cathedral", "Shrines", "Altars", "Sacred Sites"]
        self.settlement.worship_places = self.roller.rng.sample(worship, min(5, len(worship)))

    def _generate_lore(self):
        """Generate narrative"""
        district_desc = "\n".join(
            [
                f"  - {d['name']}: {d['population']}, {d['character']}"
                for d in self.settlement.districts
            ]
        )

        lore = f"""City: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
GOVERNMENT: {self.settlement.leadership}
SIZE: Large Urban Center

This large city is divided into {len(self.settlement.districts)} distinct districts:

{district_desc}

COMMUNITY:
- Demographics: {self.settlement.demographics}
- Population Density: {self.settlement.population_density}
- Law Enforcement: {self.settlement.law_enforcement}
- Crime Rate: {self.settlement.crime_rate}
- Wealth: {self.settlement.wealth}
- Attitude: {self.settlement.attitude}

MAJOR LANDMARKS:
{", ".join(self.settlement.landmarks)}

ESTABLISHMENTS:
Shops: {", ".join(self.settlement.shops[:10])}... and many more
Services: {", ".join(self.settlement.services)}
Worship: {", ".join(self.settlement.worship_places)}
        """.strip()
        self.settlement.lore = lore


# Capital (Capital) Generator
class CapitalGenerator:
    """Generate a Capital (Capital) settlement"""

    def __init__(self, roller):
        self.roller = roller
        self.settlement = None

    def generate(self, name: str | None = None) -> Settlement:
        """Generate complete capital"""
        self.settlement = Settlement(
            settlement_type=SettlementType.CAPITAL,
            name=name or f"Capital #{self.roller.rng.randint(100, 999)}",
            seed=self.roller.seed,
        )

        self._paso_1()
        self._paso_2()
        self._paso_3()
        self._generate_lore()

        return self.settlement

    def _paso_1(self):
        """Paso 1: Basic Information"""
        # Capital is always at a major location
        location_table = [
            (1, "River Crossing"),
            (2, "Coastal Harbor"),
            (3, "Mountain Pass"),
            (4, "Great Plains"),
            (5, "Central Valley"),
            (6, "Island"),
            (7, "Delta"),
            (8, "Confluence"),
        ]
        self.settlement.location = self.roller.select_from_table(
            location_table, self.roller.roll(8)
        )

        # Age
        age_table = [
            (5, "Founded"),
            (10, "Established"),
            (15, "Historic"),
            (20, "Ancient"),
        ]
        self.settlement.age = self.roller.select_from_table(age_table, self.roller.roll(20))

        # Government - Capitals have strong governance
        gov_table = [
            (3, "Absolute Monarchy"),
            (6, "Constitutional Monarchy"),
            (9, "Royal Republic"),
            (12, "Theocracy"),
            (15, "Representative Democracy"),
            (18, "Council of Houses"),
            (20, "Empire"),
        ]
        self.settlement.leadership = self.roller.select_from_table(gov_table, self.roller.roll(20))

        # Size - Always huge
        self.settlement.size = "Huge"

        # Specialty (capital role)
        specialty_table = [
            (1, "Political Center - Seat of power"),
            (2, "Religious Center - Spiritual capital"),
            (3, "Commercial Hub - Trade dominance"),
            (4, "Military Capital - Defense focus"),
            (5, "Cultural Center - Arts & learning"),
            (6, "Multi-Purpose - Balanced seat"),
        ]
        self.settlement.specialty = self.roller.select_from_table(
            specialty_table, self.roller.roll(6)
        )

        # Visitor Flow (capitals always have massive flow)
        self.settlement.visitor_flow = "Extreme - International pilgrimage"

        # Regions influenced
        self.settlement.regions_influenced = self.roller.roll(4) + 2

    def _paso_2(self):
        """Paso 2: Community Characteristics"""
        # Demographics - Very cosmopolitan
        demographics_table = [
            (3, "Mostly Homogeneous"),
            (8, "Mixed"),
            (13, "Very Mixed"),
            (18, "Extremely Diverse"),
            (20, "Every race represented"),
        ]
        self.settlement.demographics = self.roller.select_from_table(
            demographics_table, self.roller.roll(20)
        )

        # Population Density - Very high
        self.settlement.population_density = "Extremely High - Dense urban core"

        # Law Enforcement - Strong
        law_table = [
            (3, "Extensive guard"),
            (8, "Professional city watch"),
            (13, "Army garrison"),
            (18, "Elite guard"),
            (20, "Overwhelming military presence"),
        ]
        self.settlement.law_enforcement = self.roller.select_from_table(
            law_table, self.roller.roll(20)
        )

        # Crime Rate
        crime_table = [
            (5, "Low"),
            (10, "Moderate"),
            (15, "High"),
            (20, "Very High"),
        ]
        self.settlement.crime_rate = self.roller.select_from_table(
            crime_table, self.roller.roll(20)
        )

        # Wealth - Capitals are wealthy
        wealth_table = [
            (5, "Prosperous"),
            (10, "Very Wealthy"),
            (15, "Extremely Wealthy"),
            (20, "Fabulously Rich"),
        ]
        self.settlement.wealth = self.roller.select_from_table(wealth_table, self.roller.roll(20))

        # Attitude
        attitude_table = [
            (5, "Cold"),
            (10, "Professional"),
            (15, "Welcoming"),
            (20, "Celebrating"),
        ]
        self.settlement.attitude = self.roller.select_from_table(
            attitude_table, self.roller.roll(20)
        )

    def _paso_3(self):
        """Paso 3: Capital Structures"""
        # Government buildings
        self.settlement.government_buildings = [
            "Royal Palace",
            "Parliament",
            "Treasury",
            "Courts of Law",
            "Archives",
            "Ministry Buildings",
        ]

        # Major landmarks
        landmarks = [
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
        self.settlement.landmarks = self.roller.rng.sample(landmarks, min(8, len(landmarks)))

        # Extensive shops
        shops = [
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
        self.settlement.shops = shops

        # Major services
        services = [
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
        self.settlement.services = services

        # Major worship
        worship = [
            "Grand Cathedral",
            "Temple District",
            "Sacred Temples",
            "Shrines",
            "Altars",
            "Monastic Communities",
            "Holy Orders",
        ]
        self.settlement.worship_places = worship

    def _generate_lore(self):
        """Generate narrative"""
        lore = f"""Capital: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
GOVERNMENT: {self.settlement.leadership}
SIZE: Huge Imperial City
REGIONAL INFLUENCE: Governs {self.settlement.regions_influenced} regions

This enormous capital serves as the administrative and cultural center of a vast realm. The city combines governance infrastructure with grand architecture and extensive commerce.

GOVERNMENT BUILDINGS:
{", ".join(self.settlement.government_buildings)}

MAJOR LANDMARKS:
{", ".join(self.settlement.landmarks)}

COMMUNITY:
- Demographics: {self.settlement.demographics}
- Population Density: {self.settlement.population_density}
- Law Enforcement: {self.settlement.law_enforcement}
- Crime Rate: {self.settlement.crime_rate}
- Wealth: {self.settlement.wealth}
- Attitude: {self.settlement.attitude}

COMMERCE & SERVICES:
Shops & Traders: {len(self.settlement.shops)}+ types available
Services: {len(self.settlement.services)}+ major services
Worship Sites: {len(self.settlement.worship_places)}+ temples and shrines
        """.strip()
        self.settlement.lore = lore


# Fortification (Fortificación) Generator
class FortificationGenerator:
    """Generate a Fortification (Fortificación) settlement"""

    def __init__(self, roller):
        self.roller = roller
        self.settlement = None

    def generate(self, name: str | None = None) -> Settlement:
        """Generate complete fortification"""
        self.settlement = Settlement(
            settlement_type=SettlementType.FORTIFICATION,
            name=name or f"Fort #{self.roller.rng.randint(100, 999)}",
            seed=self.roller.seed,
        )

        self._paso_1()
        self._paso_2()
        self._paso_3()
        self._generate_lore()

        return self.settlement

    def _paso_1(self):
        """Paso 1: Basic Information"""
        # Location - Fortifications are strategic
        location_table = [
            (1, "Mountain Pass"),
            (2, "River Crossing"),
            (3, "Coastal Defense"),
            (4, "Border Control"),
            (5, "Island Fortress"),
            (6, "Desert Stronghold"),
            (7, "Forest Outpost"),
            (8, "Plains Fort"),
        ]
        self.settlement.location = self.roller.select_from_table(
            location_table, self.roller.roll(8)
        )

        # Type of Fortification
        type_table = [
            (1, "Tower"),
            (2, "Fort"),
            (3, "Castle"),
            (4, "Fortress"),
            (5, "Citadel"),
            (6, "Stronghold"),
        ]
        self.settlement.fortification_type = self.roller.select_from_table(
            type_table, self.roller.roll(6)
        )

        # Age
        age_table = [
            (5, "Recent"),
            (10, "Established"),
            (15, "Historic"),
            (20, "Ancient"),
        ]
        self.settlement.age = self.roller.select_from_table(age_table, self.roller.roll(20))

        # Size (fortifications vary)
        size_table = [
            (5, "Small"),
            (10, "Medium"),
            (15, "Large"),
            (20, "Massive"),
        ]
        self.settlement.size = self.roller.select_from_table(size_table, self.roller.roll(20))

        # Garrison Size
        garrison_table = [
            (5, ("Small", 10, 50)),
            (10, ("Medium", 50, 150)),
            (15, ("Large", 150, 300)),
            (20, ("Huge", 300, 1000)),
        ]
        garrison_name, min_sol, max_sol = self.roller.select_from_table(
            garrison_table, self.roller.roll(20)
        )
        self.settlement.garrison_size = garrison_name
        self.settlement.garrison_soldiers = self.roller.rng.randint(min_sol, max_sol)

        # Specialty (fortification purpose in settlement context)
        specialty_table = [
            (1, "Military stronghold"),
            (2, "Prison fortress"),
            (3, "Trade checkpoint"),
            (4, "Resource defense"),
            (5, "Border patrol"),
            (6, "Strategic garrison"),
        ]
        self.settlement.specialty = self.roller.select_from_table(
            specialty_table, self.roller.roll(6)
        )

        # Visitor Flow (fortifications have controlled access)
        visitor_flow_table = [
            (5, "Very Low - Restricted access"),
            (10, "Low - Limited visitors"),
            (15, "Moderate - Regulated flow"),
            (20, "High - Open to merchants/officials"),
        ]
        self.settlement.visitor_flow = self.roller.select_from_table(
            visitor_flow_table, self.roller.roll(20)
        )

    def _paso_2(self):
        """Paso 2: Community Characteristics"""
        # Purpose
        purpose_table = [
            (1, "Border Defense"),
            (2, "Trade Control"),
            (3, "Prisoner Holding"),
            (4, "Strategic Position"),
            (5, "Resource Protection"),
            (6, "Outpost"),
        ]
        self.settlement.purpose = self.roller.select_from_table(purpose_table, self.roller.roll(6))

        # Commander Type
        commander_table = [
            (3, "Military Commander"),
            (6, "Local Noble"),
            (9, "Mercenary Captain"),
            (12, "Royal Officer"),
            (15, "Elder/Leader"),
            (18, "Council"),
            (20, "Autonomous"),
        ]
        self.settlement.leadership = self.roller.select_from_table(
            commander_table, self.roller.roll(20)
        )

        # Condition
        condition_table = [
            (5, "Poor"),
            (10, "Fair"),
            (15, "Good"),
            (20, "Excellent"),
        ]
        self.settlement.condition = self.roller.select_from_table(
            condition_table, self.roller.roll(20)
        )

        # Population (soldiers + support)
        self.settlement.population_density = "Military - Disciplined"

        # Morale
        morale_table = [
            (5, "Low"),
            (10, "Fair"),
            (15, "Good"),
            (20, "Excellent"),
        ]
        self.settlement.morale = self.roller.select_from_table(morale_table, self.roller.roll(20))

        # Relations with neighbors
        relations_table = [
            (5, "Hostile"),
            (10, "Tense"),
            (15, "Neutral"),
            (20, "Friendly"),
        ]
        self.settlement.attitude = self.roller.select_from_table(
            relations_table, self.roller.roll(20)
        )

        # Crime Rate (fortifications have controlled crime)
        crime_table = [
            (5, "Very Low - Strictly enforced"),
            (10, "Low - Well controlled"),
            (15, "Moderate - Some petty crime"),
            (20, "High - Corruption within ranks"),
        ]
        self.settlement.crime_rate = self.roller.select_from_table(
            crime_table, self.roller.roll(20)
        )

        # Wealth (based on condition and garrison size)
        wealth_table = [
            (5, "Poor - Basic supplies only"),
            (10, "Fair - Adequate resources"),
            (15, "Good - Well funded"),
            (20, "Excellent - Abundant resources"),
        ]
        self.settlement.wealth = self.roller.select_from_table(wealth_table, self.roller.roll(20))

    def _paso_3(self):
        """Paso 3: Fortification Features"""
        # Military facilities
        self.settlement.military_features = [
            "Barracks",
            "Armory",
            "Training Grounds",
            "Watchtowers",
            "Walls",
            "Gates",
            "Stables",
        ]

        # Support facilities
        support = ["Infirmary", "Supply Store", "Kitchen", "Chapel", "Command Center"]
        self.settlement.support_features = self.roller.rng.sample(support, self.roller.roll(4))

        # Services for garrison
        services = ["Blacksmith", "Armorer", "Healer", "Quartermaster", "Tavern"]
        self.settlement.services = self.roller.rng.sample(services, min(5, len(services)))

        # Limited shops (mostly military-focused)
        shops = ["Blacksmith", "Armorer", "Leatherworker", "Weaponsmith", "Herbalist"]
        self.settlement.shops = self.roller.rng.sample(shops, self.roller.roll(3))

        # Worship
        self.settlement.worship_places = ["Chapel", "Shrine"]

    def _generate_lore(self):
        """Generate narrative"""
        # Build narrative summary based on characteristics
        size_desc = {
            "Small": "modest stronghold",
            "Medium": "well-established fortification",
            "Large": "impressive military fortress",
            "Massive": "towering bastion of power",
        }.get(str(self.settlement.size), "fortification")

        age_desc = {
            "Recent": "newly constructed",
            "Established": "long-standing",
            "Historic": "time-weathered",
            "Ancient": "ancient",
        }.get(str(self.settlement.age), "")

        purpose_narrative = {
            "Border Defense": "guards the border against external threats",
            "Trade Control": "maintains strict control over regional trade",
            "Prisoner Holding": "serves as a secure detention facility",
            "Strategic Position": "commands a vital strategic location",
            "Resource Protection": "defends valuable regional resources",
            "Outpost": "provides a remote outpost",
        }.get(str(self.settlement.purpose), "serves its military purpose")

        morale_narrative = {
            "Low": "morale is concerning",
            "Fair": "morale is acceptable",
            "Good": "morale is strong",
            "Excellent": "morale is exceptional",
        }.get(str(self.settlement.morale), "")

        relations_narrative = {
            "Hostile": "relations with neighbors are openly hostile",
            "Tense": "relations are strained and difficult",
            "Neutral": "maintains neutral relations with surrounding settlements",
            "Friendly": "has established friendly relations with neighbors",
        }.get(str(self.settlement.attitude), "")

        condition_narrative = {
            "Poor": "in poor condition with visible damage",
            "Fair": "maintained in fair condition",
            "Good": "well-maintained and defensible",
            "Excellent": "in excellent condition with recent repairs",
        }.get(str(self.settlement.condition), "")

        lore = f"""{self.settlement.name}: {age_desc.capitalize() if age_desc else "A"} {size_desc}

LOCATION: {self.settlement.location}

This {age_desc if age_desc else "fortified"} {self.settlement.fortification_type.lower()} {purpose_narrative}. The garrison of {self.settlement.garrison_soldiers} soldiers maintains order and security under the command of a {str(self.settlement.leadership).lower()}.

STRUCTURAL STATUS:
The fortification is {condition_narrative.lower()}. Currently, {morale_narrative.lower()} among the stationed forces.

TACTICAL POSITION:
{relations_narrative.capitalize() if relations_narrative else "Relations with the outside world vary."}

MILITARY INFRASTRUCTURE:
Key facilities include {", ".join(self.settlement.military_features[:3])} for defensive operations, supplemented by {", ".join(self.settlement.support_features)} for garrison support.

SERVICES & AMENITIES:
The garrison sustains itself through {", ".join(self.settlement.services)} and {", ".join(self.settlement.shops[:2])} for essential needs. A {self.settlement.worship_places[0].lower() if self.settlement.worship_places else "chapel"} provides spiritual comfort to those stationed here.

OVERVIEW:
This {self.settlement.fortification_type.lower()} represents {"a critical" if "Strategic" in str(self.settlement.purpose) else "an important"} military installation, {"struggling with" if "Low" in str(self.settlement.morale) else "maintaining"} {"difficult" if "Hostile" in str(self.settlement.attitude) else "manageable"} circumstances.""".strip()

        self.settlement.lore = lore


class EnclavAutobuildSystem:
    """Main system orchestrating settlement generation"""

    def __init__(self):
        self.generators = {
            SettlementType.TRADING_POST: TradingPostGenerator,
            SettlementType.VILLAGE: VillageGenerator,
            SettlementType.VILLA: VillaGenerator,
            SettlementType.CITY: CityGenerator,
            SettlementType.CAPITAL: CapitalGenerator,
            SettlementType.FORTIFICATION: FortificationGenerator,
        }

    def generate_settlement(
        self,
        settlement_type: SettlementType | None = None,
        name: str | None = None,
        seed: int | None = None,
    ) -> Settlement:
        """Generate a settlement of given type"""

        if settlement_type is None:
            if seed is not None:
                # Deterministic type pick so seeded calls are reproducible
                settlement_type = random.Random(seed).choice(list(self.generators.keys()))
            else:
                settlement_type = random.choice(list(self.generators.keys()))

        # For now, only Trading Posts are fully implemented
        if settlement_type not in self.generators:
            raise NotImplementedError(f"Generator for {settlement_type} not yet implemented")

        roller = DiceRoller(seed=seed)
        generator_class = self.generators[settlement_type]
        generator = generator_class(roller)

        return generator.generate(name=name)

    def generate_multiple(
        self,
        count: int,
        settlement_type: SettlementType | None = None,
        seed: int | None = None,
    ) -> list[Settlement]:
        """Generate multiple settlements.

        When ``seed`` is given, settlement ``i`` (0-based) uses seed ``seed + i``,
        so the whole batch is reproducible while settlements differ from each other.
        Without a seed each settlement is randomly seeded.
        """
        return [
            self.generate_settlement(
                settlement_type=settlement_type,
                seed=None if seed is None else seed + i,
            )
            for i in range(count)
        ]

    def export_to_json(self, settlement: Settlement) -> str:
        """Export settlement to JSON"""
        return json.dumps(asdict(settlement), indent=2, default=str, ensure_ascii=False)

    def export_to_text(self, settlement: Settlement) -> str:
        """Export settlement as formatted text"""
        return settlement.lore

    def export_to_both(self, settlement: Settlement) -> dict[str, str]:
        """Export in both formats"""
        return {"json": self.export_to_json(settlement), "text": self.export_to_text(settlement)}


def main():
    """Test the system with all 6 settlement types"""
    print("=" * 70)
    print("ENCLAVE AUTOBUILD SYSTEM - Complete Implementation Demo")
    print("=" * 70)
    print()

    # Create system
    system = EnclavAutobuildSystem()

    # Generate one settlement of each type
    print("GENERATING ALL 6 SETTLEMENT TYPES")
    print("=" * 70)

    settlements_by_type = {}
    for settlement_type in SettlementType:
        settlement = system.generate_settlement(
            settlement_type=settlement_type,
            seed=42000 + seed_from_text(settlement_type.value) % 1000,
        )
        settlements_by_type[settlement_type] = settlement
        print(f"\n✓ {settlement_type.name:15} | {settlement.name}")

    # Demonstrate detailed output for key types
    print("\n" + "=" * 70)
    print("DETAILED EXAMPLES")
    print("=" * 70)

    # Trading Post detail
    post = settlements_by_type[SettlementType.TRADING_POST]
    print(f"\n--- TRADING POST: {post.name} ---")
    print(f"Location: {post.location}")
    print(f"Size: {post.size}")
    print(f"Shops: {', '.join(post.shops[:5])}...")
    print(f"Lore:\n{post.lore[:300]}...")

    # City detail (with districts)
    city = settlements_by_type[SettlementType.CITY]
    print(f"\n--- CITY: {city.name} ---")
    print(f"Location: {city.location}")
    print(f"Size: {city.size}")
    if hasattr(city, "districts"):
        print(f"Districts: {len(city.districts)}")
        for i, district in enumerate(city.districts[:3], 1):
            print(f"  {i}. {district.get('name', 'Unknown')}")
    print(f"Lore:\n{city.lore[:300]}...")

    # Fortification detail (with garrison)
    fort = settlements_by_type[SettlementType.FORTIFICATION]
    print(f"\n--- FORTIFICATION: {fort.name} ---")
    print(f"Location: {fort.location}")
    print(f"Size: {fort.size}")
    if hasattr(fort, "garrison_size"):
        print(f"Garrison: {fort.garrison_size}")
    if hasattr(fort, "purpose"):
        print(f"Purpose: {fort.purpose}")
    print(f"Lore:\n{fort.lore[:300]}...")

    # Export demonstration
    print("\n" + "=" * 70)
    print("EXPORT FORMATS")
    print("=" * 70)

    # JSON export
    print("\n--- JSON EXPORT (Trading Post) ---")
    json_str = system.export_to_json(post)
    print(json_str[:500] + "...")

    # Text export
    print("\n--- TEXT EXPORT (City) ---")
    text_str = system.export_to_text(city)
    print(text_str[:300] + "...")

    # Batch generation statistics
    print("\n" + "=" * 70)
    print("BATCH GENERATION STATISTICS")
    print("=" * 70)

    print("\nGenerating 30 mixed settlements...")
    types_list = list(SettlementType)
    type_counts = {t: 0 for t in types_list}

    for i in range(30):
        stype = types_list[i % len(types_list)]
        system.generate_settlement(settlement_type=stype, seed=5000 + i)
        type_counts[stype] += 1

    print("\nGenerated settlements by type:")
    for stype, count in sorted(type_counts.items(), key=lambda x: x[1], reverse=True):
        print(f"  {stype.name:15} : {count:2} settlements")

    print("\n" + "=" * 70)
    print("✅ SYSTEM OPERATIONAL - All 6 settlement types working!")
    print("=" * 70)


if __name__ == "__main__":
    main()
