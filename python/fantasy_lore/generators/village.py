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
        s = self.settlement
        adversities = [adversity_phrase_en(a) for a in self.details.adversities]
        adversity_text = ""
        if adversities:
            count = len(adversities)
            noun = "adversity" if count == 1 else "adversities"
            adversity_text = f"\n\nThe village has suffered {count} {noun}: {join_en(adversities)}."

        return f"""Village: {s.name}

LOCATION: {s.location}
AGE: {s.age}
SPECIALTY: {s.specialty}

This {str(s.size).lower()} village {VILLAGE_PRODUCTION_EN[s.specialty.label]}.
{VILLAGE_DEMOGRAPHICS_EN[s.demographics.label]} {VILLAGE_DENSITY_EN[s.population_density.label]}
{VILLAGE_WEALTH_EN[s.wealth.label]} {VILLAGE_ATTITUDE_EN[s.attitude.label]}{adversity_text}

{self._districts_en()}COMMUNITY:
- Visitor Flow: {s.visitor_flow}
- Leadership: {s.leadership}
- Law Enforcement: {s.law_enforcement}
- Crime Rate: {s.crime_rate}
- Population Wealth: {s.wealth}
- Community Attitude: {s.attitude}

ESTABLISHMENTS:
Shops: {self._names(s.shops)}
Services: {self._names(s.services)}
Worship: {self._names(s.worship_places)}{self._places_end(Language.EN)}""".strip()

    def _lore_es(self) -> str:
        """Spanish narrative"""
        s = self.settlement
        adversities = [adversity_phrase(a) for a in self.details.adversities]
        adversity_text = ""
        if adversities:
            count = len(adversities)
            noun = "adversidad" if count == 1 else "adversidades"
            adversity_text = f"\n\nEl pueblo ha sufrido {count} {noun}: {join_es(adversities)}."

        return f"""{self._heading_es()}

UBICACIÓN: {self._es(s.location, "location")}
ANTIGÜEDAD: {self._es(s.age, "age")}
ESPECIALIDAD: {self._es(s.specialty, "specialty")}

Este pueblo, de tamaño {self._es_prose(s.size, "size")}, {VILLAGE_PRODUCTION_ES[s.specialty.label]}.
{VILLAGE_DEMOGRAPHICS_ES[s.demographics.label]} {VILLAGE_DENSITY_ES[s.population_density.label]}
{VILLAGE_WEALTH_ES[s.wealth.label]} {VILLAGE_ATTITUDE_ES[s.attitude.label]}{adversity_text}

{self._districts_es()}COMUNIDAD:
- Afluencia de visitantes: {self._es(s.visitor_flow, "visitor_flow")}
- Liderazgo: {self._es(s.leadership, "leadership")}
- Fuerzas del orden: {self._es(s.law_enforcement, "law_enforcement")}
- Delincuencia: {self._es(s.crime_rate, "crime_rate")}
- Riqueza de la población: {self._es(s.wealth, "wealth")}
- Actitud de la comunidad: {self._es(s.attitude, "attitude")}

ESTABLECIMIENTOS:
Tiendas: {self._names_es(self._es_items(s.shops, "shop"))}
Servicios: {self._names_es(self._es_items(s.services, "service"))}
Lugares de culto: {self._names_es(self._es_items(s.worship_places, "worship"))}{self._places_end(Language.ES)}""".strip()
