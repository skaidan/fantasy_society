"""Generate a Villa settlement - hybrid between Trading Post and Village."""

from ..models import SettlementType
from ..tables import (
    COMMON_CRIME_RATE,
    VILLA_AGE,
    VILLA_ATTITUDE,
    VILLA_DEMOGRAPHICS,
    VILLA_FOCUS,
    VILLA_LAW_ENFORCEMENT,
    VILLA_LEADERSHIP,
    VILLA_LOCATION,
    VILLA_POPULATION_DENSITY,
    VILLA_SERVICES,
    VILLA_SHOPS,
    VILLA_SIZE,
    VILLA_SIZE_TO_COUNT,
    VILLA_VISITOR_FLOW,
    VILLA_WEALTH,
    VILLA_WORSHIP_PLACES,
)
from .base import SettlementGenerator


class VillaGenerator(SettlementGenerator):
    """Generate a Villa settlement - hybrid between Trading Post and Village"""

    settlement_type = SettlementType.VILLA
    name_prefix = "Villa"
    name_range = (100, 999)

    def _basic_info(self) -> None:
        """Basic Information"""
        # Location (d10)
        self.settlement.location = self.roller.select_from_table(
            VILLA_LOCATION, self.roller.roll(10)
        )

        # Age (d20)
        self.settlement.age = self.roller.select_from_table(VILLA_AGE, self.roller.roll(20))

        # Primary Focus (d6)
        self.settlement.specialty = self.roller.select_from_table(VILLA_FOCUS, self.roller.roll(6))

        # Size (d20)
        self.settlement.size = self.roller.select_from_table(VILLA_SIZE, self.roller.roll(20))

        # Visitor Flow (d20)
        self.settlement.visitor_flow = self.roller.select_from_table(
            VILLA_VISITOR_FLOW, self.roller.roll(20)
        )

    def _community(self) -> None:
        """Community Characteristics"""
        # Demographics
        self.settlement.demographics = self.roller.select_from_table(
            VILLA_DEMOGRAPHICS, self.roller.roll(20)
        )

        # Population Density
        self.settlement.population_density = self.roller.select_from_table(
            VILLA_POPULATION_DENSITY, self.roller.roll(20)
        )

        # Leadership
        self.settlement.leadership = self.roller.select_from_table(
            VILLA_LEADERSHIP, self.roller.roll(20)
        )

        # Law Enforcement
        self.settlement.law_enforcement = self.roller.select_from_table(
            VILLA_LAW_ENFORCEMENT, self.roller.roll(20)
        )

        # Crime Rate
        self.settlement.crime_rate = self.roller.select_from_table(
            COMMON_CRIME_RATE, self.roller.roll(20)
        )

        # Wealth
        self.settlement.wealth = self.roller.select_from_table(VILLA_WEALTH, self.roller.roll(20))

        # Attitude
        self.settlement.attitude = self.roller.select_from_table(
            VILLA_ATTITUDE, self.roller.roll(20)
        )

    def _places(self) -> None:
        """Places of Interest"""

        min_c, max_c = VILLA_SIZE_TO_COUNT.get(self.settlement.size.label, (5, 10))
        shop_count = self.roller.rng.randint(min_c, max_c)
        self.settlement.shops = self.roller.rng.sample(
            VILLA_SHOPS, min(shop_count, len(VILLA_SHOPS))
        )

        self.settlement.services = self.roller.rng.sample(VILLA_SERVICES, self.roller.roll(3))

        self.settlement.worship_places = self.roller.rng.sample(
            VILLA_WORSHIP_PLACES, self.roller.roll(2)
        )

    def _lore(self) -> None:
        """Generate narrative"""
        lore = f"""Villa: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
SPECIALTY: {self.settlement.specialty}

This {str(self.settlement.size).lower()} villa combines commerce and community. The settlement features both merchant activity and established community structures.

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
