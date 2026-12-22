"""Generate a Capital settlement."""

from ..content import visible
from ..i18n import Language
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
from .base import Fixed, SettlementGenerator
from .labels import label


class CapitalGenerator(SettlementGenerator):
    """Generate a Capital settlement"""

    settlement_type = SettlementType.CAPITAL
    name_range = (100, 999)
    details: CapitalDetails

    def _basic_info(self) -> None:
        """Basic Information"""
        self.details = self.settlement.details = CapitalDetails()
        # Capital is always at a major location
        self.settlement.location = self.roller.roll_on(CAPITAL_LOCATION)

        # Age
        self.settlement.age = self.roller.roll_on(CAPITAL_AGE)

        # Government - Capitals have strong governance
        self.settlement.leadership = self.roller.roll_on(CAPITAL_GOVERNMENT)

        # Size - Always huge
        self.settlement.size = Entry("Huge")

        # Specialty (capital role)
        self.settlement.specialty = self.roller.roll_on(CAPITAL_SPECIALTY)

        # Visitor Flow (capitals always have massive flow)
        self.settlement.visitor_flow = Entry("Extreme", "International pilgrimage")

        # Regions influenced
        self.details.regions_influenced = self.roller.roll(4) + 2

    def _community(self) -> None:
        """Community Characteristics"""
        # Demographics - Very cosmopolitan
        self.settlement.demographics = self.roller.roll_on(CAPITAL_DEMOGRAPHICS)

        # Population Density - Very high
        self.settlement.population_density = Entry("Extremely High", "Dense urban core")

        # Law Enforcement - Strong
        self.settlement.law_enforcement = self.roller.roll_on(CAPITAL_LAW_ENFORCEMENT)

        # Crime Rate
        self.settlement.crime_rate = self.roller.roll_on(COMMON_CRIME_RATE)

        # Wealth - Capitals are wealthy
        self.settlement.wealth = self.roller.roll_on(CAPITAL_WEALTH)

        # Attitude
        self.settlement.attitude = self.roller.roll_on(CAPITAL_ATTITUDE)

    def _places(self) -> None:
        """Capital Structures"""
        # Government buildings
        self.details.government_buildings = list(visible(CAPITAL_GOVERNMENT_BUILDINGS))

        # Major landmarks
        self.details.landmarks = self.roller.sample(CAPITAL_LANDMARKS, 8)

        # Extensive shops
        self.settlement.shops = list(visible(CAPITAL_SHOPS))

        # Major services
        self.settlement.services = list(visible(CAPITAL_SERVICES))

        # Major worship
        self.settlement.worship_places = list(visible(CAPITAL_WORSHIP_PLACES))

    header_fields = (
        "location",
        "age",
        ("leadership", "government"),
        Fixed("size", "Huge Imperial City", "Enorme ciudad imperial"),
        "specialty",
    )
    community_fields = (
        "visitor_flow",
        "demographics",
        "population_density",
        "law_enforcement",
        "crime_rate",
        "wealth",
        "attitude",
    )

    def _header(self, language: Language) -> str:
        """The shared header and the regions the capital governs"""
        regions = self.details.regions_influenced
        if language is Language.EN:
            influence = f"Governs {regions} regions"
        else:
            influence = f"Gobierna {regions} regiones"
        return f"{super()._header(language)}\n{label('regional_influence', language).upper()}: {influence}"

    def _lore(self, language: Language) -> str:
        """The narrative in English or Spanish"""
        d = self.details
        if language is Language.EN:
            intro = (
                "This enormous capital serves as the administrative and cultural center of a "
                "vast realm. The city combines governance infrastructure with grand "
                "architecture and extensive commerce."
            )
        else:
            intro = (
                "Esta enorme capital es el centro administrativo y cultural de un vasto reino. "
                "La ciudad combina una infraestructura de gobierno con una arquitectura "
                "grandiosa y un extenso comercio."
            )
        return self._compose(
            language,
            [
                self._heading(language),
                self._header(language),
                intro,
                self._list_block(
                    "government_buildings", d.government_buildings, "government_building", language
                ),
                self._list_block("landmarks", d.landmarks, "landmark", language),
                self._districts_text(language),
                self._community_block(language),
                self._establishments(language, "commerce", "shops_traders", "worship_sites"),
            ],
        )
