"""Generate a Trading Post settlement."""

from ..i18n import Language
from ..models import SettlementType
from ..prose_en import (
    TRADING_POST_ATTITUDE_EN,
    TRADING_POST_CONDITION_EN,
    TRADING_POST_VISITORS_EN,
)
from ..prose_es import TRADING_POST_ATTITUDE_ES, TRADING_POST_CONDITION_ES, TRADING_POST_VISITORS_ES
from ..prose_more import phrase
from ..tables import (
    TRADING_POST_AGE,
    TRADING_POST_ATTITUDE,
    TRADING_POST_CONDITION,
    TRADING_POST_CRIME_RATE,
    TRADING_POST_DEMOGRAPHICS,
    TRADING_POST_LAW_ENFORCEMENT,
    TRADING_POST_LEADERSHIP,
    TRADING_POST_LOCATION,
    TRADING_POST_POPULATION_DENSITY,
    TRADING_POST_SERVICES,
    TRADING_POST_SHOPS,
    TRADING_POST_SIZE,
    TRADING_POST_SIZE_TO_SHOPS,
    TRADING_POST_SPECIALTY,
    TRADING_POST_VISITOR_FLOW,
    TRADING_POST_WEALTH,
    TRADING_POST_WORSHIP_PLACES,
)
from .base import SettlementGenerator


class TradingPostGenerator(SettlementGenerator):
    """Generate a Trading Post settlement"""

    settlement_type = SettlementType.TRADING_POST
    name_range = (1, 999)

    def _basic_info(self) -> None:
        """Generate basic information"""
        # Location (d10)
        self.settlement.location = self.roller.roll_on(TRADING_POST_LOCATION)

        # Age (d20) - Modifies visitor flow
        self.settlement.age, age_modifier = self.roller.roll_on(TRADING_POST_AGE)
        self.settlement.modifiers["visitor_flow"] = age_modifier

        # Specialty (d6)
        self.settlement.specialty = self.roller.roll_on(TRADING_POST_SPECIALTY)

        # Visitor Flow (d20) - Modified by Age
        self.settlement.visitor_flow, size_mod, crime_mod = self.roller.roll_on(
            TRADING_POST_VISITOR_FLOW, self.settlement.modifiers.get("visitor_flow", 0)
        )
        self.settlement.modifiers["size"] = self.settlement.modifiers.get("size", 0) + size_mod
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Condition (d20) - Modifies wealth
        self.settlement.condition, wealth_mod = self.roller.roll_on(TRADING_POST_CONDITION)
        self.settlement.modifiers["wealth"] = (
            self.settlement.modifiers.get("wealth", 0) + wealth_mod
        )

        # Size (d20) - Modified by visitor flow and condition
        self.settlement.size = self.roller.roll_on(
            TRADING_POST_SIZE, self.settlement.modifiers.get("size", 0)
        )

    def _community(self) -> None:
        """Generate community characteristics"""
        # Demographics (d20)
        self.settlement.demographics = self.roller.roll_on(TRADING_POST_DEMOGRAPHICS)

        # Attitude (d20)
        self.settlement.attitude = self.roller.roll_on(TRADING_POST_ATTITUDE)

        # Population Density (d20)
        self.settlement.population_density, size_mod, crime_mod = self.roller.roll_on(
            TRADING_POST_POPULATION_DENSITY
        )
        self.settlement.modifiers["size"] = self.settlement.modifiers.get("size", 0) + size_mod
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Leadership (d20)
        self.settlement.leadership = self.roller.roll_on(TRADING_POST_LEADERSHIP)

        # Law Enforcement (d20)
        self.settlement.law_enforcement, crime_mod = self.roller.roll_on(
            TRADING_POST_LAW_ENFORCEMENT
        )
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Crime Rate (d20) - Final with all modifiers
        self.settlement.crime_rate = self.roller.roll_on(
            TRADING_POST_CRIME_RATE, self.settlement.modifiers.get("crime", 0)
        )

        # Wealth (d20) - Modified by condition
        self.settlement.wealth = self.roller.roll_on(
            TRADING_POST_WEALTH, self.settlement.modifiers.get("wealth", 0)
        )

    def _places(self) -> None:
        """Generate places of interest"""
        # Number of shops based on size

        min_shops, max_shops = TRADING_POST_SIZE_TO_SHOPS.get(self.settlement.size.label, (1, 5))
        shop_count = self.roller.rng.randint(min_shops, max_shops)

        # Sample shops list
        self.settlement.shops = self.roller.sample(TRADING_POST_SHOPS, shop_count)

        # Services
        service_count = self.roller.rng.randint(1, 4)
        self.settlement.services = self.roller.sample(TRADING_POST_SERVICES, service_count)

        # Worship places
        worship_count = self.roller.rng.randint(1, 2)
        self.settlement.worship_places = self.roller.sample(
            TRADING_POST_WORSHIP_PLACES, worship_count
        )

    header_fields = ("location", "age", "specialty")
    community_fields = (
        "demographics",
        "population_density",
        "leadership",
        "law_enforcement",
        "crime_rate",
        ("wealth", "population_wealth"),
    )

    def _lore(self, language: Language) -> str:
        """The narrative in English or Spanish"""
        s = self.settlement
        if language is Language.EN:
            intro = (
                f"This {str(s.size).lower()} trading post serves as a meeting place for "
                f"travelers, and {phrase(TRADING_POST_VISITORS_EN, s.visitor_flow.label, s)}.\n"
                f"The settlement {phrase(TRADING_POST_CONDITION_EN, s.condition.label, s)}, and "
                f"{phrase(TRADING_POST_ATTITUDE_EN, s.attitude.label, s)}."
            )
        else:
            intro = (
                f"Este puesto comercial, de tamaño {self._es_prose(s.size, 'size')}, sirve de "
                f"punto de encuentro a los viajeros, y {phrase(TRADING_POST_VISITORS_ES, s.visitor_flow.label, s)}.\n"
                f"El asentamiento {phrase(TRADING_POST_CONDITION_ES, s.condition.label, s)}, y "
                f"{phrase(TRADING_POST_ATTITUDE_ES, s.attitude.label, s)}."
            )
        return self._compose(
            language,
            [
                self._heading(language),
                self._header(language),
                intro,
                self._districts_text(language),
                self._community_block(language, "population_governance"),
                self._establishments(language),
            ],
        )
