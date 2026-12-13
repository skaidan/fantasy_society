"""Generate a Trading Post settlement."""

from ..i18n import Language
from ..models import SettlementType
from ..prose_en import (
    TRADING_POST_ATTITUDE_EN,
    TRADING_POST_CONDITION_EN,
    TRADING_POST_VISITORS_EN,
)
from ..prose_es import TRADING_POST_ATTITUDE_ES, TRADING_POST_CONDITION_ES, TRADING_POST_VISITORS_ES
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
    name_prefix = "Trading Post"
    name_prefix_es = "Puesto comercial"
    name_range = (1, 999)

    def _basic_info(self) -> None:
        """Generate basic information"""
        # Location (d10)
        location_roll = self.roller.roll(10)
        self.settlement.location = self.roller.select_from_table(
            TRADING_POST_LOCATION, location_roll
        )

        # Age (d20) - Modifies visitor flow
        age_roll = self.roller.roll(20)
        self.settlement.age, age_modifier = self.roller.select_from_table(
            TRADING_POST_AGE, age_roll
        )
        self.settlement.modifiers["visitor_flow"] = age_modifier

        # Specialty (d6)
        specialty_roll = self.roller.roll(6)
        self.settlement.specialty = self.roller.select_from_table(
            TRADING_POST_SPECIALTY, specialty_roll
        )

        # Visitor Flow (d20) - Modified by Age
        visitor_flow_roll = self.roller.roll(20, self.settlement.modifiers.get("visitor_flow", 0))
        self.settlement.visitor_flow, size_mod, crime_mod = self.roller.select_from_table(
            TRADING_POST_VISITOR_FLOW, visitor_flow_roll
        )
        self.settlement.modifiers["size"] = self.settlement.modifiers.get("size", 0) + size_mod
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Condition (d20) - Modifies wealth
        condition_roll = self.roller.roll(20)
        self.settlement.condition, wealth_mod = self.roller.select_from_table(
            TRADING_POST_CONDITION, condition_roll
        )
        self.settlement.modifiers["wealth"] = (
            self.settlement.modifiers.get("wealth", 0) + wealth_mod
        )

        # Size (d20) - Modified by visitor flow and condition
        size_roll = self.roller.roll(20, self.settlement.modifiers.get("size", 0))
        self.settlement.size = self.roller.select_from_table(TRADING_POST_SIZE, size_roll)

    def _community(self) -> None:
        """Generate community characteristics"""
        # Demographics (d20)
        demographics_roll = self.roller.roll(20)
        self.settlement.demographics = self.roller.select_from_table(
            TRADING_POST_DEMOGRAPHICS, demographics_roll
        )

        # Attitude (d20)
        attitude_roll = self.roller.roll(20)
        self.settlement.attitude = self.roller.select_from_table(
            TRADING_POST_ATTITUDE, attitude_roll
        )

        # Population Density (d20)
        density_roll = self.roller.roll(20)
        self.settlement.population_density, size_mod, crime_mod = self.roller.select_from_table(
            TRADING_POST_POPULATION_DENSITY, density_roll
        )
        self.settlement.modifiers["size"] = self.settlement.modifiers.get("size", 0) + size_mod
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Leadership (d20)
        leadership_roll = self.roller.roll(20)
        self.settlement.leadership = self.roller.select_from_table(
            TRADING_POST_LEADERSHIP, leadership_roll
        )

        # Law Enforcement (d20)
        law_roll = self.roller.roll(20)
        self.settlement.law_enforcement, crime_mod = self.roller.select_from_table(
            TRADING_POST_LAW_ENFORCEMENT, law_roll
        )
        self.settlement.modifiers["crime"] = self.settlement.modifiers.get("crime", 0) + crime_mod

        # Crime Rate (d20) - Final with all modifiers
        crime_roll = self.roller.roll(20, self.settlement.modifiers.get("crime", 0))
        self.settlement.crime_rate = self.roller.select_from_table(
            TRADING_POST_CRIME_RATE, crime_roll
        )

        # Wealth (d20) - Modified by condition
        wealth_roll = self.roller.roll(20, self.settlement.modifiers.get("wealth", 0))
        self.settlement.wealth = self.roller.select_from_table(TRADING_POST_WEALTH, wealth_roll)

    def _places(self) -> None:
        """Generate places of interest"""
        # Number of shops based on size

        min_shops, max_shops = TRADING_POST_SIZE_TO_SHOPS.get(self.settlement.size.label, (1, 5))
        shop_count = self.roller.rng.randint(min_shops, max_shops)

        # Sample shops list
        self.settlement.shops = self.roller.rng.sample(
            TRADING_POST_SHOPS, min(shop_count, len(TRADING_POST_SHOPS))
        )

        # Services
        service_count = self.roller.rng.randint(1, 4)
        self.settlement.services = self.roller.rng.sample(
            TRADING_POST_SERVICES, min(service_count, len(TRADING_POST_SERVICES))
        )

        # Worship places
        worship_count = self.roller.rng.randint(1, 2)
        self.settlement.worship_places = self.roller.rng.sample(
            TRADING_POST_WORSHIP_PLACES, min(worship_count, len(TRADING_POST_WORSHIP_PLACES))
        )

    def _lore_en(self) -> str:
        """English narrative lore"""
        lore = f"""
Trading Post: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
SPECIALTY: {self.settlement.specialty}

This {str(self.settlement.size).lower()} trading post serves as a meeting place for travelers, and {TRADING_POST_VISITORS_EN[self.settlement.visitor_flow.label]}.
The settlement {TRADING_POST_CONDITION_EN[self.settlement.condition.label]}, and {TRADING_POST_ATTITUDE_EN[self.settlement.attitude.label]}.

{self._districts_en()}POPULATION & GOVERNANCE:
- Demographics: {self.settlement.demographics}
- Population Density: {self.settlement.population_density}
- Leadership: {self.settlement.leadership}
- Law Enforcement: {self.settlement.law_enforcement}
- Crime Rate: {self.settlement.crime_rate}
- Population Wealth: {self.settlement.wealth}

ESTABLISHMENTS:
Shops: {self._names(self.settlement.shops)}
Services: {self._names(self.settlement.services)}
Worship: {self._names(self.settlement.worship_places)}{self._places_end(Language.EN)}
        """.strip()
        return lore

    def _lore_es(self) -> str:
        """Spanish narrative"""
        s = self.settlement
        return f"""{self._heading_es()}

UBICACIÓN: {self._es(s.location, "location")}
ANTIGÜEDAD: {self._es(s.age, "age")}
ESPECIALIDAD: {self._es(s.specialty, "specialty")}

Este puesto comercial, de tamaño {self._es_prose(s.size, "size")}, sirve de punto de encuentro a los viajeros, y {TRADING_POST_VISITORS_ES[s.visitor_flow.label]}.
El asentamiento {TRADING_POST_CONDITION_ES[s.condition.label]}, y {TRADING_POST_ATTITUDE_ES[s.attitude.label]}.

{self._districts_es()}POBLACIÓN Y GOBIERNO:
- Demografía: {self._es(s.demographics, "demographics")}
- Densidad de población: {self._es(s.population_density, "population_density")}
- Liderazgo: {self._es(s.leadership, "leadership")}
- Fuerzas del orden: {self._es(s.law_enforcement, "law_enforcement")}
- Delincuencia: {self._es(s.crime_rate, "crime_rate")}
- Riqueza de la población: {self._es(s.wealth, "wealth")}

ESTABLECIMIENTOS:
Tiendas: {self._names_es(self._es_items(s.shops, "shop"))}
Servicios: {self._names_es(self._es_items(s.services, "service"))}
Lugares de culto: {self._names_es(self._es_items(s.worship_places, "worship"))}{self._places_end(Language.ES)}""".strip()
