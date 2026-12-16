"""Generate a City settlement with districts."""

from ..i18n import Language
from ..models import CityDetails, District, Entry, SettlementType
from ..places import districts_with_places
from ..tables import (
    CITY_AGE,
    CITY_ATTITUDE,
    CITY_DEMOGRAPHICS,
    CITY_DISTRICT_CHARACTERS,
    CITY_DISTRICT_POPULATIONS,
    CITY_DISTRICT_TYPES,
    CITY_GOVERNMENT,
    CITY_LANDMARKS,
    CITY_LAW_ENFORCEMENT,
    CITY_LOCATION,
    CITY_SERVICES,
    CITY_SHOPS,
    CITY_SPECIALTY,
    CITY_WEALTH,
    CITY_WORSHIP_PLACES,
    COMMON_CRIME_RATE,
)
from .base import SettlementGenerator


class CityGenerator(SettlementGenerator):
    """Generate a City settlement with districts"""

    settlement_type = SettlementType.CITY
    name_range = (100, 999)
    details: CityDetails

    def _basic_info(self) -> None:
        """Basic Information"""
        self.details = self.settlement.details = CityDetails()
        # Location
        self.settlement.location = self.roller.select_from_table(
            CITY_LOCATION, self.roller.roll(10)
        )

        # Age
        self.settlement.age = self.roller.select_from_table(CITY_AGE, self.roller.roll(20))

        # Government Type
        self.settlement.leadership = self.roller.select_from_table(
            CITY_GOVERNMENT, self.roller.roll(20)
        )

        # Size (always large for cities)
        self.settlement.size = Entry("Large")

        # Specialty (city focus)
        self.settlement.specialty = self.roller.select_from_table(
            CITY_SPECIALTY, self.roller.roll(6)
        )

        # Visitor Flow (cities always have high flow)
        self.settlement.visitor_flow = Entry("Very High", "Major destination")

        # Number of Districts (d4+2 = 3-6 districts)
        district_count = self.roller.roll(4) + 2

        selected_types = self.roller.rng.sample(
            CITY_DISTRICT_TYPES, min(district_count, len(CITY_DISTRICT_TYPES))
        )
        for _i, dtype in enumerate(selected_types):
            self.settlement.districts.append(
                District(
                    name=dtype,
                    population=CITY_DISTRICT_POPULATIONS[self.roller.roll(3) % 3],
                    character=CITY_DISTRICT_CHARACTERS[self.roller.roll(3) % 3],
                )
            )

    def _community(self) -> None:
        """Community Characteristics"""
        # Demographics
        self.settlement.demographics = self.roller.select_from_table(
            CITY_DEMOGRAPHICS, self.roller.roll(20)
        )

        # Population Density - Always high for cities
        self.settlement.population_density = Entry("High", "Urban density")

        # Law Enforcement
        self.settlement.law_enforcement = self.roller.select_from_table(
            CITY_LAW_ENFORCEMENT, self.roller.roll(20)
        )

        # Crime Rate
        self.settlement.crime_rate = self.roller.select_from_table(
            COMMON_CRIME_RATE, self.roller.roll(20)
        )

        # Wealth
        self.settlement.wealth = self.roller.select_from_table(CITY_WEALTH, self.roller.roll(20))

        # Attitude
        self.settlement.attitude = self.roller.select_from_table(
            CITY_ATTITUDE, self.roller.roll(20)
        )

    def _places(self) -> None:
        """Landmarks and Features"""
        # Major landmarks

        landmark_count = self.roller.roll(4) + 2
        self.details.landmarks = self.roller.rng.sample(
            CITY_LANDMARKS, min(landmark_count, len(CITY_LANDMARKS))
        )

        # Create shop distribution across districts
        self.settlement.shops = self.roller.rng.sample(CITY_SHOPS, min(20, len(CITY_SHOPS)))

        # Major services
        self.settlement.services = self.roller.rng.sample(CITY_SERVICES, min(8, len(CITY_SERVICES)))

        # Worship
        self.settlement.worship_places = self.roller.rng.sample(
            CITY_WORSHIP_PLACES, min(5, len(CITY_WORSHIP_PLACES))
        )

    def _lore_en(self) -> str:
        """English narrative"""
        district_desc = "\n\n".join(
            districts_with_places(
                self.settlement.districts, Language.EN, self.settlement.notable_places
            )
        )

        lore = f"""City: {self.settlement.name}

LOCATION: {self.settlement.location}
AGE: {self.settlement.age}
GOVERNMENT: {self.settlement.leadership}
SIZE: Large Urban Center
SPECIALTY: {self.settlement.specialty}

{self._map_block(Language.EN)}This large city is divided into {len(self.settlement.districts)} distinct districts:

{district_desc}

COMMUNITY:
- Visitor Flow: {self.settlement.visitor_flow}
- Demographics: {self.settlement.demographics}
- Population Density: {self.settlement.population_density}
- Law Enforcement: {self.settlement.law_enforcement}
- Crime Rate: {self.settlement.crime_rate}
- Wealth: {self.settlement.wealth}
- Attitude: {self.settlement.attitude}

MAJOR LANDMARKS:
{self._names(self.details.landmarks)}

ESTABLISHMENTS:
Shops: {self._names(self.settlement.shops)}
Services: {self._names(self.settlement.services)}
Worship: {self._names(self.settlement.worship_places)}{self._sections_end(Language.EN)}
        """.strip()
        return lore

    def _lore_es(self) -> str:
        """Spanish narrative"""
        s = self.settlement
        d = self.details
        district_desc = "\n\n".join(
            districts_with_places(s.districts, Language.ES, s.notable_places)
        )

        return f"""{self._heading_es()}

UBICACIÓN: {self._es(s.location, "location")}
ANTIGÜEDAD: {self._es(s.age, "age")}
GOBIERNO: {self._es(s.leadership, "leadership")}
TAMAÑO: Gran centro urbano
ESPECIALIDAD: {self._es(s.specialty, "specialty")}

{self._map_block(Language.ES)}Esta gran ciudad se divide en {len(s.districts)} distritos diferenciados:

{district_desc}

COMUNIDAD:
- Afluencia de visitantes: {self._es(s.visitor_flow, "visitor_flow")}
- Demografía: {self._es(s.demographics, "demographics")}
- Densidad de población: {self._es(s.population_density, "population_density")}
- Fuerzas del orden: {self._es(s.law_enforcement, "law_enforcement")}
- Delincuencia: {self._es(s.crime_rate, "crime_rate")}
- Riqueza: {self._es(s.wealth, "wealth")}
- Actitud: {self._es(s.attitude, "attitude")}

LUGARES EMBLEMÁTICOS:
{self._names(self._es_items(d.landmarks, "landmark"), Language.ES)}

ESTABLECIMIENTOS:
Tiendas: {self._names(self._es_items(s.shops, "shop"), Language.ES)}
Servicios: {self._names(self._es_items(s.services, "service"), Language.ES)}
Lugares de culto: {self._names(self._es_items(s.worship_places, "worship"), Language.ES)}{self._sections_end(Language.ES)}""".strip()
