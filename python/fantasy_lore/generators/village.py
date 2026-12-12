"""Generate a Village settlement."""

from ..i18n import Language, join_es, translate_adversity
from ..models import SettlementType, VillageDetails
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
    name_prefix = "Village"
    name_prefix_es = "Pueblo"
    name_range = (100, 999)
    details: VillageDetails

    def _basic_info(self) -> None:
        """Basic Information"""
        self.details = self.settlement.details = VillageDetails()
        # Location (d10)
        self.settlement.location = self.roller.select_from_table(
            VILLAGE_LOCATION, self.roller.roll(10)
        )

        # Age (d20) - Villages have different age mechanics
        age_result = self.roller.select_from_table(VILLAGE_AGE, self.roller.roll(20))
        self.settlement.age = age_result[0]
        self.settlement.modifiers["density"] = age_result[1]
        self.settlement.modifiers["adversity"] = age_result[2]

        # Resource Production (d6) - Main specialization for villages
        self.settlement.specialty = self.roller.select_from_table(
            VILLAGE_PRODUCTION, self.roller.roll(6)
        )

        # Adversities (d20) - Villages have vulnerability to adversities
        adversity_roll = self.roller.roll(20, self.settlement.modifiers.get("adversity", 0))
        adversity_name, adversity_count = self.roller.select_from_table(
            VILLAGE_ADVERSITY_COUNT, adversity_roll
        )
        self.details.adversities_count = adversity_count

        # Generate adversities if any
        self.details.adversities = []
        for _ in range(adversity_count):
            adversity_type_roll = self.roller.roll(20)
            adversity_type = self.roller.select_from_table(
                VILLAGE_ADVERSITY_KINDS, adversity_type_roll
            )

            adversity_result_roll = self.roller.roll(20)
            result_severity, result_mod = self.roller.select_from_table(
                VILLAGE_ADVERSITY_SEVERITY, adversity_result_roll
            )

            self.details.adversities.append(f"{adversity_type} ({result_severity})")
            self.settlement.modifiers["density"] = (
                self.settlement.modifiers.get("density", 0) + result_mod
            )
            self.settlement.modifiers["wealth"] = (
                self.settlement.modifiers.get("wealth", 0) + result_mod
            )

        # Size (d20) - Based on population density modifications
        size_roll = self.roller.roll(20, self.settlement.modifiers.get("density", 0))
        self.settlement.size = self.roller.select_from_table(VILLAGE_SIZE, size_roll)

        # Visitor Flow (d20) - Villages can be isolated or along trade routes
        self.settlement.visitor_flow = self.roller.select_from_table(
            VILLAGE_VISITOR_FLOW, self.roller.roll(20)
        )

    def _community(self) -> None:
        """Community Characteristics"""
        # Demographics (d20)
        self.settlement.demographics = self.roller.select_from_table(
            VILLAGE_DEMOGRAPHICS, self.roller.roll(20)
        )

        # Population Density (modified by Age and Adversities)
        density_roll = self.roller.roll(20, self.settlement.modifiers.get("density", 0))
        self.settlement.population_density = self.roller.select_from_table(
            VILLAGE_POPULATION_DENSITY, density_roll
        )

        # Leadership (d20)
        self.settlement.leadership = self.roller.select_from_table(
            VILLAGE_LEADERSHIP, self.roller.roll(20)
        )

        # Law Enforcement (d20)
        self.settlement.law_enforcement, crime_mod = self.roller.select_from_table(
            VILLAGE_LAW_ENFORCEMENT, self.roller.roll(20)
        )
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Crime Rate (d20)
        crime_roll = self.roller.roll(20, self.settlement.modifiers.get("crime", 0))
        self.settlement.crime_rate = self.roller.select_from_table(VILLAGE_CRIME_RATE, crime_roll)

        # Wealth (d20) - Modified by Condition/Adversities
        wealth_roll = self.roller.roll(20, self.settlement.modifiers.get("wealth", 0))
        self.settlement.wealth = self.roller.select_from_table(VILLAGE_WEALTH, wealth_roll)

        # Attitude (d20)
        self.settlement.attitude = self.roller.select_from_table(
            VILLAGE_ATTITUDE, self.roller.roll(20)
        )

    def _places(self) -> None:
        """Places of Interest"""
        # Shops (based on size)

        min_shops, max_shops = VILLAGE_SIZE_TO_SHOPS.get(self.settlement.size.label, (2, 4))
        shop_count = self.roller.rng.randint(min_shops, max_shops)
        self.settlement.shops = self.roller.rng.sample(
            VILLAGE_SHOPS, min(shop_count, len(VILLAGE_SHOPS))
        )

        # Services (1-2 for villages)
        service_count = self.roller.roll(2)
        self.settlement.services = self.roller.rng.sample(
            VILLAGE_SERVICES, min(service_count, len(VILLAGE_SERVICES))
        )

        # Worship (1-2)
        worship_count = self.roller.roll(2)
        self.settlement.worship_places = self.roller.rng.sample(
            VILLAGE_WORSHIP_PLACES, min(worship_count, len(VILLAGE_WORSHIP_PLACES))
        )

    def _lore_en(self) -> str:
        """English narrative description"""
        adversity_text = ""
        if self.details.adversities:
            adversity_text = f"\n\nChallenges: The village has faced {len(self.details.adversities)} adversity/adversities: {', '.join(self.details.adversities)}."

        lore = f"""Village: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
SPECIALTY: {self.settlement.specialty}

This {str(self.settlement.size).lower()} village is focused on {str(self.settlement.specialty).lower()}. 
The community is {str(self.settlement.demographics).lower()} and {str(self.settlement.population_density).lower()}.
The settlement is {str(self.settlement.wealth).lower()} and known to be {str(self.settlement.attitude).lower()}.{adversity_text}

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
        return lore

    def _lore_es(self) -> str:
        """Spanish narrative"""
        s = self.settlement
        adversities = [
            translate_adversity(a, Language.ES).lower() for a in self.details.adversities
        ]
        adversity_text = ""
        if adversities:
            count = len(adversities)
            noun = "adversidad" if count == 1 else "adversidades"
            adversity_text = (
                f"\n\nDificultades: el pueblo ha sufrido {count} {noun}: {join_es(adversities)}."
            )

        return f"""Pueblo: {self.name_es}

UBICACIÓN: {self._es(s.location, "location")}
ANTIGÜEDAD: {self._es(s.age, "age")}
ESPECIALIDAD: {self._es(s.specialty, "specialty")}

Este pueblo, de tamaño {self._es_prose(s.size, "size")}, tiene como actividad principal: {self._es_prose(s.specialty, "specialty")}.
La demografía de la comunidad es {self._es_prose(s.demographics, "demographics")} y su población es {self._es_prose(s.population_density, "population_density")}.
La actitud de sus gentes es {self._es_prose(s.attitude, "attitude")}. En cuanto a la riqueza: {self._es_prose(s.wealth, "wealth")}.{adversity_text}

COMUNIDAD:
- Liderazgo: {self._es(s.leadership, "leadership")}
- Fuerzas del orden: {self._es(s.law_enforcement, "law_enforcement")}
- Delincuencia: {self._es(s.crime_rate, "crime_rate")}
- Riqueza de la población: {self._es(s.wealth, "wealth")}
- Actitud de la comunidad: {self._es(s.attitude, "attitude")}

ESTABLECIMIENTOS:
Tiendas: {", ".join(self._es_items(s.shops, "shop"))}
Servicios: {", ".join(self._es_items(s.services, "service"))}
Lugares de culto: {", ".join(self._es_items(s.worship_places, "worship"))}""".strip()
