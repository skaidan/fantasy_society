"""Generate a Capital settlement."""

from ..models import CapitalDetails, Entry, SettlementType
from ..tables import (
    CAPITAL_AGE,
    CAPITAL_ATTITUDE,
    CAPITAL_DEMOGRAPHICS,
    CAPITAL_GOVERNMENT,
    CAPITAL_GOVERNMENT_BUILDINGS,
    CAPITAL_LANDMARKS,
    CAPITAL_LAW_ENFORCEMENT,
    CAPITAL_LOCATION,
    CAPITAL_SERVICES,
    CAPITAL_SHOPS,
    CAPITAL_SPECIALTY,
    CAPITAL_WEALTH,
    CAPITAL_WORSHIP_PLACES,
    COMMON_CRIME_RATE,
)
from .base import SettlementGenerator


class CapitalGenerator(SettlementGenerator):
    """Generate a Capital settlement"""

    settlement_type = SettlementType.CAPITAL
    name_prefix = "Capital"
    name_range = (100, 999)
    details: CapitalDetails

    def _basic_info(self) -> None:
        """Basic Information"""
        self.details = self.settlement.details = CapitalDetails()
        # Capital is always at a major location
        self.settlement.location = self.roller.select_from_table(
            CAPITAL_LOCATION, self.roller.roll(8)
        )

        # Age
        self.settlement.age = self.roller.select_from_table(CAPITAL_AGE, self.roller.roll(20))

        # Government - Capitals have strong governance
        self.settlement.leadership = self.roller.select_from_table(
            CAPITAL_GOVERNMENT, self.roller.roll(20)
        )

        # Size - Always huge
        self.settlement.size = Entry("Huge")

        # Specialty (capital role)
        self.settlement.specialty = self.roller.select_from_table(
            CAPITAL_SPECIALTY, self.roller.roll(6)
        )

        # Visitor Flow (capitals always have massive flow)
        self.settlement.visitor_flow = Entry("Extreme", "International pilgrimage")

        # Regions influenced
        self.details.regions_influenced = self.roller.roll(4) + 2

    def _community(self) -> None:
        """Community Characteristics"""
        # Demographics - Very cosmopolitan
        self.settlement.demographics = self.roller.select_from_table(
            CAPITAL_DEMOGRAPHICS, self.roller.roll(20)
        )

        # Population Density - Very high
        self.settlement.population_density = Entry("Extremely High", "Dense urban core")

        # Law Enforcement - Strong
        self.settlement.law_enforcement = self.roller.select_from_table(
            CAPITAL_LAW_ENFORCEMENT, self.roller.roll(20)
        )

        # Crime Rate
        self.settlement.crime_rate = self.roller.select_from_table(
            COMMON_CRIME_RATE, self.roller.roll(20)
        )

        # Wealth - Capitals are wealthy
        self.settlement.wealth = self.roller.select_from_table(CAPITAL_WEALTH, self.roller.roll(20))

        # Attitude
        self.settlement.attitude = self.roller.select_from_table(
            CAPITAL_ATTITUDE, self.roller.roll(20)
        )

    def _places(self) -> None:
        """Capital Structures"""
        # Government buildings
        self.details.government_buildings = list(CAPITAL_GOVERNMENT_BUILDINGS)

        # Major landmarks
        self.details.landmarks = self.roller.rng.sample(
            CAPITAL_LANDMARKS, min(8, len(CAPITAL_LANDMARKS))
        )

        # Extensive shops
        self.settlement.shops = list(CAPITAL_SHOPS)

        # Major services
        self.settlement.services = list(CAPITAL_SERVICES)

        # Major worship
        self.settlement.worship_places = list(CAPITAL_WORSHIP_PLACES)

    def _lore(self) -> None:
        """Generate narrative"""
        lore = f"""Capital: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
GOVERNMENT: {self.settlement.leadership}
SIZE: Huge Imperial City
REGIONAL INFLUENCE: Governs {self.details.regions_influenced} regions

This enormous capital serves as the administrative and cultural center of a vast realm. The city combines governance infrastructure with grand architecture and extensive commerce.

GOVERNMENT BUILDINGS:
{", ".join(self.details.government_buildings)}

MAJOR LANDMARKS:
{", ".join(self.details.landmarks)}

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
