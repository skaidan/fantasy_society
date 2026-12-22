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
        self.settlement.location = self.roller.roll_on(VILLA_LOCATION)

        # Age (d20)
        self.settlement.age = self.roller.roll_on(VILLA_AGE)

        # Primary Focus (d6)
        self.settlement.specialty = self.roller.roll_on(VILLA_FOCUS)

        # Size (d20)
        self.settlement.size = self.roller.roll_on(VILLA_SIZE)

        # Visitor Flow (d20)
        self.settlement.visitor_flow = self.roller.roll_on(VILLA_VISITOR_FLOW)

    def _community(self) -> None:
        """Community Characteristics"""
        # Demographics
        self.settlement.demographics = self.roller.roll_on(VILLA_DEMOGRAPHICS)

        # Population Density
        self.settlement.population_density = self.roller.roll_on(VILLA_POPULATION_DENSITY)

        # Leadership
        self.settlement.leadership = self.roller.roll_on(VILLA_LEADERSHIP)

        # Law Enforcement
        self.settlement.law_enforcement = self.roller.roll_on(VILLA_LAW_ENFORCEMENT)

        # Crime Rate
        self.settlement.crime_rate = self.roller.roll_on(COMMON_CRIME_RATE)

        # Wealth
        self.settlement.wealth = self.roller.roll_on(VILLA_WEALTH)

        # Attitude
        self.settlement.attitude = self.roller.roll_on(VILLA_ATTITUDE)

    def _places(self) -> None:
        """Places of Interest"""

        min_c, max_c = VILLA_SIZE_TO_COUNT.get(self.settlement.size.label, (5, 10))
        shop_count = self.roller.rng.randint(min_c, max_c)
        self.settlement.shops = self.roller.sample(VILLA_SHOPS, shop_count)

        self.settlement.services = self.roller.sample(VILLA_SERVICES, self.roller.roll(3))

        self.settlement.worship_places = self.roller.sample(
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
