"""Generate a Village settlement."""

from ..i18n import Language, join_en, join_es
from ..models import SettlementType, VillageDetails
from ..prose_en import (
    VILLAGE_ATTITUDE_EN,
    VILLAGE_DEMOGRAPHICS_EN,
    VILLAGE_DENSITY_EN,
    VILLAGE_PRODUCTION_EN,
    VILLAGE_WEALTH_EN,
    adversity_phrase_en,
)
from ..prose_es import (
    VILLAGE_ATTITUDE_ES,
    VILLAGE_DEMOGRAPHICS_ES,
    VILLAGE_DENSITY_ES,
    VILLAGE_PRODUCTION_ES,
    VILLAGE_WEALTH_ES,
    adversity_phrase,
)
from ..prose_more import phrase
from ..tables import (
    VILLAGE_ADVERSITY_COUNT,
    VILLAGE_ADVERSITY_KINDS,
    VILLAGE_ADVERSITY_SEVERITY,
    VILLAGE_AGE,
    VILLAGE_ATTITUDE,
    VILLAGE_CRIME_RATE,
    VILLAGE_DEMOGRAPHICS,
    VILLAGE_LAW_ENFORCEMENT,
    VILLAGE_LEADERSHIP,
    VILLAGE_LOCATION,
    VILLAGE_POPULATION_DENSITY,
    VILLAGE_PRODUCTION,
    VILLAGE_SERVICES,
    VILLAGE_SHOPS,
    VILLAGE_SIZE,
    VILLAGE_SIZE_TO_SHOPS,
    VILLAGE_VISITOR_FLOW,
    VILLAGE_WEALTH,
    VILLAGE_WORSHIP_PLACES,
)
from .base import SettlementGenerator


class VillageGenerator(SettlementGenerator):
    """Generate a Village settlement"""

    settlement_type = SettlementType.VILLAGE
    name_range = (100, 999)
    details: VillageDetails

    def _basic_info(self) -> None:
        """Basic Information"""
        self.details = self.settlement.details = VillageDetails()
        # Location (d10)
        self.settlement.location = self.roller.roll_on(VILLAGE_LOCATION)

        # Age (d20) - Villages have different age mechanics
        age_result = self.roller.roll_on(VILLAGE_AGE)
        self.settlement.age = age_result[0]
        self.settlement.modifiers["density"] = age_result[1]
        self.settlement.modifiers["adversity"] = age_result[2]

        # Resource Production (d6) - Main specialization for villages
        self.settlement.specialty = self.roller.roll_on(VILLAGE_PRODUCTION)

        # Adversities (d20) - Villages have vulnerability to adversities
        adversity_name, adversity_count = self.roller.roll_on(
            VILLAGE_ADVERSITY_COUNT, self.settlement.modifiers.get("adversity", 0)
        )
        self.details.adversities_count = adversity_count

        # Generate adversities if any
        self.details.adversities = []
        for _ in range(adversity_count):
            adversity_type = self.roller.roll_on(VILLAGE_ADVERSITY_KINDS)
            result_severity, result_mod = self.roller.roll_on(VILLAGE_ADVERSITY_SEVERITY)

            self.details.adversities.append(f"{adversity_type} ({result_severity})")
            self.settlement.modifiers["density"] = (
                self.settlement.modifiers.get("density", 0) + result_mod
            )
            self.settlement.modifiers["wealth"] = (
                self.settlement.modifiers.get("wealth", 0) + result_mod
            )

        # Size (d20) - Based on population density modifications
        self.settlement.size = self.roller.roll_on(
            VILLAGE_SIZE, self.settlement.modifiers.get("density", 0)
        )

        # Visitor Flow (d20) - Villages can be isolated or along trade routes
        self.settlement.visitor_flow = self.roller.roll_on(VILLAGE_VISITOR_FLOW)

    def _community(self) -> None:
        """Community Characteristics"""
        # Demographics (d20)
        self.settlement.demographics = self.roller.roll_on(VILLAGE_DEMOGRAPHICS)

        # Population Density (modified by Age and Adversities)
        self.settlement.population_density = self.roller.roll_on(
            VILLAGE_POPULATION_DENSITY, self.settlement.modifiers.get("density", 0)
        )

        # Leadership (d20)
        self.settlement.leadership = self.roller.roll_on(VILLAGE_LEADERSHIP)

        # Law Enforcement (d20)
        self.settlement.law_enforcement, crime_mod = self.roller.roll_on(VILLAGE_LAW_ENFORCEMENT)
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Crime Rate (d20)
        self.settlement.crime_rate = self.roller.roll_on(
            VILLAGE_CRIME_RATE, self.settlement.modifiers.get("crime", 0)
        )

        # Wealth (d20) - Modified by Condition/Adversities
        self.settlement.wealth = self.roller.roll_on(
            VILLAGE_WEALTH, self.settlement.modifiers.get("wealth", 0)
        )

        # Attitude (d20)
        self.settlement.attitude = self.roller.roll_on(VILLAGE_ATTITUDE)

    def _places(self) -> None:
        """Places of Interest"""
        # Shops (based on size)

        min_shops, max_shops = VILLAGE_SIZE_TO_SHOPS.get(self.settlement.size.label, (2, 4))
        shop_count = self.roller.rng.randint(min_shops, max_shops)
        self.settlement.shops = self.roller.sample(VILLAGE_SHOPS, shop_count)

        # Services (1-2 for villages)
        service_count = self.roller.roll(2)
        self.settlement.services = self.roller.sample(VILLAGE_SERVICES, service_count)

        # Worship (1-2)
        worship_count = self.roller.roll(2)
        self.settlement.worship_places = self.roller.sample(VILLAGE_WORSHIP_PLACES, worship_count)

    header_fields = ("location", "age", "specialty")
    community_fields = (
        "visitor_flow",
        "leadership",
        "law_enforcement",
        "crime_rate",
        ("wealth", "population_wealth"),
        ("attitude", "community_attitude"),
    )

    def _lore(self, language: Language) -> str:
        """The narrative in English or Spanish"""
        s = self.settlement
        if language is Language.EN:
            adversities = [adversity_phrase_en(a, s) for a in self.details.adversities]
            noun = "adversity" if len(adversities) == 1 else "adversities"
            adversity_text = (
                f"\n\nThe village has suffered {len(adversities)} {noun}: {join_en(adversities)}."
                if adversities
                else ""
            )
            intro = (
                f"This {str(s.size).lower()} village {phrase(VILLAGE_PRODUCTION_EN, s.specialty.label, s)}.\n"
                f"{phrase(VILLAGE_DEMOGRAPHICS_EN, s.demographics.label, s)} "
                f"{phrase(VILLAGE_DENSITY_EN, s.population_density.label, s)}\n"
                f"{phrase(VILLAGE_WEALTH_EN, s.wealth.label, s)} {phrase(VILLAGE_ATTITUDE_EN, s.attitude.label, s)}"
            )
        else:
            adversities = [adversity_phrase(a, s) for a in self.details.adversities]
            noun = "adversidad" if len(adversities) == 1 else "adversidades"
            adversity_text = (
                f"\n\nEl pueblo ha sufrido {len(adversities)} {noun}: {join_es(adversities)}."
                if adversities
                else ""
            )
            intro = (
                f"Este pueblo, de tamaño {self._es_prose(s.size, 'size')}, "
                f"{phrase(VILLAGE_PRODUCTION_ES, s.specialty.label, s)}.\n"
                f"{phrase(VILLAGE_DEMOGRAPHICS_ES, s.demographics.label, s)} "
                f"{phrase(VILLAGE_DENSITY_ES, s.population_density.label, s)}\n"
                f"{phrase(VILLAGE_WEALTH_ES, s.wealth.label, s)} {phrase(VILLAGE_ATTITUDE_ES, s.attitude.label, s)}"
            )
        return self._compose(
            language,
            [
                self._heading(language),
                self._header(language),
                intro + adversity_text,
                self._districts_text(language),
                self._community_block(language),
                self._establishments(language),
            ],
        )
