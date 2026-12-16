"""Generate a Villa settlement - hybrid between Trading Post and Village."""

from ..i18n import Language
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

    header_fields = ("location", "age", "specialty")
    community_fields = (
        "visitor_flow",
        "demographics",
        "population_density",
        "leadership",
        "law_enforcement",
        "crime_rate",
        "wealth",
        "attitude",
    )

    def _lore(self, language: Language) -> str:
        """The narrative in English or Spanish"""
        size = self.settlement.size
        if language is Language.EN:
            intro = (
                f"This {str(size).lower()} villa combines commerce and community. The settlement "
                "features both merchant activity and established community structures."
            )
        else:
            intro = (
                f"Esta villa, de tamaño {self._es_prose(size, 'size')}, combina comercio y "
                "comunidad. El asentamiento reúne actividad mercantil y estructuras "
                "comunitarias consolidadas."
            )
        return self._compose(
            language,
            [
                self._heading(language),
                self._header(language),
                intro,
                self._districts_text(language),
                self._community_block(language),
                self._establishments(language),
            ],
        )
