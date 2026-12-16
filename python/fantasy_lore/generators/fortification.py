"""Generate a Fortification settlement."""

from ..i18n import Language, join_en, join_es, lower_first, translate
from ..models import Entry, FortificationDetails, SettlementType
from ..prose_en import (
    FORTIFICATION_AGE_EN,
    FORTIFICATION_COMMAND_EN,
    FORTIFICATION_CONDITION_EN,
    FORTIFICATION_CRIME_EN,
    FORTIFICATION_DENSITY_EN,
    FORTIFICATION_GARRISON_EN,
    FORTIFICATION_MORALE_EN,
    FORTIFICATION_PURPOSE_EN,
    FORTIFICATION_RELATIONS_EN,
    FORTIFICATION_SIZE_EN,
    FORTIFICATION_SPECIALTY_EN,
    FORTIFICATION_VISITORS_EN,
    FORTIFICATION_WEALTH_EN,
    FORTIFICATION_WORSHIP_EN,
)
from ..prose_es import (
    FORTIFICATION_AGE_ES,
    FORTIFICATION_COMMAND_ES,
    FORTIFICATION_CONDITION_ES,
    FORTIFICATION_CRIME_ES,
    FORTIFICATION_DENSITY_ES,
    FORTIFICATION_FEATURES_ES,
    FORTIFICATION_GARRISON_ES,
    FORTIFICATION_MORALE_ES,
    FORTIFICATION_PROVISIONS_ES,
    FORTIFICATION_PURPOSE_ES,
    FORTIFICATION_RELATIONS_ES,
    FORTIFICATION_SIZE_ES,
    FORTIFICATION_SPECIALTY_ES,
    FORTIFICATION_VISITORS_ES,
    FORTIFICATION_WEALTH_ES,
    FORTIFICATION_WORSHIP_ES,
)
from ..tables import (
    FORTIFICATION_AGE,
    FORTIFICATION_COMMANDER_TYPE,
    FORTIFICATION_CONDITION,
    FORTIFICATION_CRIME_RATE,
    FORTIFICATION_GARRISON,
    FORTIFICATION_LOCATION,
    FORTIFICATION_MILITARY_FEATURES,
    FORTIFICATION_MORALE,
    FORTIFICATION_PURPOSE,
    FORTIFICATION_RELATIONS,
    FORTIFICATION_SERVICES,
    FORTIFICATION_SHOPS,
    FORTIFICATION_SIZE,
    FORTIFICATION_SPECIALTY,
    FORTIFICATION_SUPPORT_FEATURES,
    FORTIFICATION_TYPES,
    FORTIFICATION_VISITOR_FLOW,
    FORTIFICATION_WEALTH,
    FORTIFICATION_WORSHIP_PLACES,
)
from .base import SettlementGenerator


class FortificationGenerator(SettlementGenerator):
    """Generate a Fortification settlement"""

    settlement_type = SettlementType.FORTIFICATION
    name_range = (100, 999)
    details: FortificationDetails

    def _basic_info(self) -> None:
        """Basic Information"""
        self.details = self.settlement.details = FortificationDetails()
        # Location - Fortifications are strategic
        self.settlement.location = self.roller.select_from_table(
            FORTIFICATION_LOCATION, self.roller.roll(8)
        )

        # Type of Fortification
        self.details.fortification_type = self.roller.select_from_table(
            FORTIFICATION_TYPES, self.roller.roll(6)
        )

        # Age
        self.settlement.age = self.roller.select_from_table(FORTIFICATION_AGE, self.roller.roll(20))

        # Size (fortifications vary)
        self.settlement.size = self.roller.select_from_table(
            FORTIFICATION_SIZE, self.roller.roll(20)
        )

        # Garrison Size
        garrison_name, min_sol, max_sol = self.roller.select_from_table(
            FORTIFICATION_GARRISON, self.roller.roll(20)
        )
        self.details.garrison_size = garrison_name
        self.details.garrison_soldiers = self.roller.rng.randint(min_sol, max_sol)

        # Specialty (fortification purpose in settlement context)
        self.settlement.specialty = self.roller.select_from_table(
            FORTIFICATION_SPECIALTY, self.roller.roll(6)
        )

        # Visitor Flow (fortifications have controlled access)
        self.settlement.visitor_flow = self.roller.select_from_table(
            FORTIFICATION_VISITOR_FLOW, self.roller.roll(20)
        )

    def _community(self) -> None:
        """Community Characteristics"""
        # Purpose
        self.details.purpose = self.roller.select_from_table(
            FORTIFICATION_PURPOSE, self.roller.roll(6)
        )

        # Commander Type
        self.settlement.leadership = self.roller.select_from_table(
            FORTIFICATION_COMMANDER_TYPE, self.roller.roll(20)
        )

        # Condition
        self.settlement.condition = self.roller.select_from_table(
            FORTIFICATION_CONDITION, self.roller.roll(20)
        )

        # Population (soldiers + support)
        self.settlement.population_density = Entry("Military", "Disciplined")

        # Morale
        self.details.morale = self.roller.select_from_table(
            FORTIFICATION_MORALE, self.roller.roll(20)
        )

        # Relations with neighbors
        self.settlement.attitude = self.roller.select_from_table(
            FORTIFICATION_RELATIONS, self.roller.roll(20)
        )

        # Crime Rate (fortifications have controlled crime)
        self.settlement.crime_rate = self.roller.select_from_table(
            FORTIFICATION_CRIME_RATE, self.roller.roll(20)
        )

        # Wealth (based on condition and garrison size)
        self.settlement.wealth = self.roller.select_from_table(
            FORTIFICATION_WEALTH, self.roller.roll(20)
        )

    def _places(self) -> None:
        """Fortification Features"""
        # Military facilities
        self.details.military_features = list(FORTIFICATION_MILITARY_FEATURES)

        # Support facilities
        self.details.support_features = self.roller.rng.sample(
            FORTIFICATION_SUPPORT_FEATURES, self.roller.roll(4)
        )

        # Services for garrison
        self.settlement.services = self.roller.rng.sample(
            FORTIFICATION_SERVICES, min(5, len(FORTIFICATION_SERVICES))
        )

        # Limited shops (mostly military-focused)
        self.settlement.shops = self.roller.rng.sample(FORTIFICATION_SHOPS, self.roller.roll(3))

        # Worship
        self.settlement.worship_places = list(FORTIFICATION_WORSHIP_PLACES)

    def _lore(self, language: Language) -> str:
        """The narrative in English or Spanish; its sections are told in prose, not as lists"""
        return self._lore_text_en() if language is Language.EN else self._lore_text_es()

    def _lore_text_en(self) -> str:
        """English narrative: every generated fact, as sentences"""
        s = self.settlement
        d = self.details
        age = FORTIFICATION_AGE_EN[s.age.label]
        fort_type = str(d.fortification_type).lower()

        # The chapel is told once: with the worship places when the map has one
        support = [
            f"the {f.lower()}"
            for f in d.support_features
            if not (f == "Chapel" and "Chapel" in s.worship_places)
        ]
        support_clause = (
            f", supplemented by {join_en(support)} for garrison support" if support else ""
        )
        # An item that is both a service and a shop is named once
        services = [x.lower() for x in s.services]
        trades = [x.lower() for x in s.shops if x.lower() not in services]
        provisions = []
        if services:
            provisions.append(
                f"The garrison relies on its {join_en(services)} for essential needs."
            )
        if trades:
            inside = "the walls" if "Walls" in d.military_features else "the fortification"
            provisions.append(f"Trade within {inside} is handled by its {join_en(trades)}.")
        if not provisions:
            provisions.append("The garrison has no services or shops of its own.")
        if s.worship_places:
            worship = join_en([FORTIFICATION_WORSHIP_EN[w] for w in s.worship_places])
            provisions.append(f"For spiritual comfort there is {worship}.")

        critical = "a critical" if d.purpose.label == "Strategic Position" else "an important"
        struggling = "struggling with" if d.morale.label == "Low" else "maintaining"
        difficult = "difficult" if s.attitude.label == "Hostile" else "manageable"

        return f"""Fortification: {s.name} - {age.capitalize()} {FORTIFICATION_SIZE_EN[s.size.label]}

LOCATION: {s.location}

This {age} {fort_type} {FORTIFICATION_PURPOSE_EN[d.purpose.label]}. Its {FORTIFICATION_GARRISON_EN[d.garrison_size.label]} garrison of {d.garrison_soldiers} soldiers maintains order and security {FORTIFICATION_COMMAND_EN[s.leadership.label]}. {FORTIFICATION_DENSITY_EN[s.population_density.label]} {FORTIFICATION_SPECIALTY_EN[s.specialty.label]}

STRUCTURAL STATUS:
The fortification is {FORTIFICATION_CONDITION_EN[s.condition.label]}. Currently, {FORTIFICATION_MORALE_EN[d.morale.label]} among the stationed forces.

TACTICAL POSITION:
{FORTIFICATION_RELATIONS_EN[s.attitude.label]} {FORTIFICATION_VISITORS_EN[s.visitor_flow.label]}

ORDER & RESOURCES:
{FORTIFICATION_CRIME_EN[s.crime_rate.label]} {FORTIFICATION_WEALTH_EN[s.wealth.label]}

{self._districts(Language.EN)}MILITARY INFRASTRUCTURE:
Key facilities include {join_en([f"the {f.lower()}" for f in d.military_features])} for defensive operations{support_clause}.

SERVICES & AMENITIES:
{" ".join(provisions)}

{self._sections_before(Language.EN)}OVERVIEW:
This {fort_type} represents {critical} military installation, {struggling} {difficult} circumstances.""".strip()

    def _lore_text_es(self) -> str:
        """Spanish narrative"""
        s = self.settlement
        d = self.details
        size_desc = FORTIFICATION_SIZE_ES[s.size.label]
        age_desc = FORTIFICATION_AGE_ES[s.age.label]
        fort_type = lower_first(translate(d.fortification_type.label, Language.ES))

        # The chapel is told once: with the worship places when the map has one
        support = join_es(
            [
                FORTIFICATION_FEATURES_ES[f]
                for f in d.support_features
                if not (f == "Chapel" and "Chapel" in s.worship_places)
            ]
        )
        support_clause = (
            f", además de {support} como apoyo a la guarnición".replace("de el ", "del ")
            if support
            else ""
        )
        # An item that is both a service and a shop is named once
        services = [FORTIFICATION_PROVISIONS_ES[x] for x in s.services]
        trades = [
            FORTIFICATION_PROVISIONS_ES[x]
            for x in s.shops
            if FORTIFICATION_PROVISIONS_ES[x] not in services
        ]
        provisions = []
        inside = "sus muros" if "Walls" in d.military_features else "la fortificación"
        if services:
            provisions.append(
                f"La guarnición cubre sus necesidades básicas con {join_es(services)}."
            )
        if trades:
            provisions.append(f"El comercio dentro de {inside} corre a cargo de {join_es(trades)}.")
        if not provisions:
            provisions.append("La guarnición no cuenta con servicios ni comercios propios.")
        if s.worship_places:
            worship = join_es([FORTIFICATION_WORSHIP_ES[w] for w in s.worship_places])
            provisions.append(f"Para el consuelo espiritual de la tropa hay {worship}.")

        critical = "crítica" if d.purpose.label == "Strategic Position" else "importante"
        circumstances = (
            "lidia con circunstancias" if d.morale.label == "Low" else "sobrelleva circunstancias"
        )
        circumstances += " difíciles" if s.attitude.label == "Hostile" else " manejables"

        provisions = [p.replace("de el ", "del ") for p in provisions]
        return f"""{self._heading_es()} - {size_desc.capitalize()} {age_desc}

UBICACIÓN: {self._es(s.location, "location")}

Esta fortificación, de tipo {fort_type} y {age_desc}, {FORTIFICATION_PURPOSE_ES[d.purpose.label]}. Su guarnición, {FORTIFICATION_GARRISON_ES[d.garrison_size.label]} y compuesta por {d.garrison_soldiers} soldados, vela por el orden y la seguridad {FORTIFICATION_COMMAND_ES[s.leadership.label]}. {FORTIFICATION_DENSITY_ES[s.population_density.label]} {FORTIFICATION_SPECIALTY_ES[s.specialty.label]}

ESTADO ESTRUCTURAL:
La fortificación {FORTIFICATION_CONDITION_ES[s.condition.label]}. Actualmente, la moral de las tropas acuarteladas es {FORTIFICATION_MORALE_ES[d.morale.label]}.

POSICIÓN TÁCTICA:
{FORTIFICATION_RELATIONS_ES[s.attitude.label]} {FORTIFICATION_VISITORS_ES[s.visitor_flow.label]}

ORDEN Y RECURSOS:
{FORTIFICATION_CRIME_ES[s.crime_rate.label]} {FORTIFICATION_WEALTH_ES[s.wealth.label]}

{self._districts(Language.ES)}INFRAESTRUCTURA MILITAR:
Entre sus instalaciones clave figuran {join_es([FORTIFICATION_FEATURES_ES[f] for f in d.military_features])}, pensadas para las operaciones defensivas{support_clause}.

SERVICIOS Y COMODIDADES:
{" ".join(provisions)}

{self._sections_before(Language.ES)}RESUMEN:
En resumen, esta fortificación de tipo {fort_type} es una instalación militar {critical} que {circumstances}."""
