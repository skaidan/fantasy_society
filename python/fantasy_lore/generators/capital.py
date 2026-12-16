"""Generate a Capital settlement."""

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
