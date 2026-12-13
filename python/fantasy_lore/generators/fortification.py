"""Generate a Fortification settlement."""

from ..i18n import Language, join_es, lower_first, translate
from ..models import Entry, FortificationDetails, SettlementType
from ..prose_es import (
    FORTIFICATION_AGE_ES,
    FORTIFICATION_COMMAND_ES,
    FORTIFICATION_CONDITION_ES,
    FORTIFICATION_FEATURES_ES,
    FORTIFICATION_MORALE_ES,
    FORTIFICATION_PROVISIONS_ES,
    FORTIFICATION_PURPOSE_ES,
    FORTIFICATION_RELATIONS_ES,
    FORTIFICATION_SIZE_ES,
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
    name_prefix = "Fort"
    name_prefix_es = "Fortificación"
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

    def _lore_en(self) -> str:
        """English narrative"""
        # Build narrative summary based on characteristics
        size_desc = {
            "Small": "modest stronghold",
            "Medium": "well-established fortification",
            "Large": "impressive military fortress",
            "Massive": "towering bastion of power",
        }.get(self.settlement.size.label, "fortification")

        age_desc = {
            "Recent": "newly constructed",
            "Established": "long-standing",
            "Historic": "time-weathered",
            "Ancient": "ancient",
        }.get(self.settlement.age.label, "")

        purpose_narrative = {
            "Border Defense": "guards the border against external threats",
            "Trade Control": "maintains strict control over regional trade",
            "Prisoner Holding": "serves as a secure detention facility",
            "Strategic Position": "commands a vital strategic location",
            "Resource Protection": "defends valuable regional resources",
            "Outpost": "provides a remote outpost",
        }.get(self.details.purpose.label, "serves its military purpose")

        morale_narrative = {
            "Low": "morale is concerning",
            "Fair": "morale is acceptable",
            "Good": "morale is strong",
            "Excellent": "morale is exceptional",
        }.get(self.details.morale.label, "")

        relations_narrative = {
            "Hostile": "relations with neighbors are openly hostile",
            "Tense": "relations are strained and difficult",
            "Neutral": "maintains neutral relations with surrounding settlements",
            "Friendly": "has established friendly relations with neighbors",
        }.get(self.settlement.attitude.label, "")

        condition_narrative = {
            "Poor": "in poor condition with visible damage",
            "Fair": "maintained in fair condition",
            "Good": "well-maintained and defensible",
            "Excellent": "in excellent condition with recent repairs",
        }.get(self.settlement.condition.label, "")

        lore = f"""{self.settlement.name}: {age_desc.capitalize() if age_desc else "A"} {size_desc}

LOCATION: {self.settlement.location}

This {age_desc if age_desc else "fortified"} {str(self.details.fortification_type).lower()} {purpose_narrative}. The garrison of {self.details.garrison_soldiers} soldiers maintains order and security under the command of a {str(self.settlement.leadership).lower()}.

STRUCTURAL STATUS:
The fortification is {condition_narrative.lower()}. Currently, {morale_narrative.lower()} among the stationed forces.

TACTICAL POSITION:
{relations_narrative.capitalize() if relations_narrative else "Relations with the outside world vary."}

MILITARY INFRASTRUCTURE:
Key facilities include {", ".join(self.details.military_features[:3])} for defensive operations{self._support_en()}.

SERVICES & AMENITIES:
{self._provisions_en()}{self._worship_en()}

OVERVIEW:
This {str(self.details.fortification_type).lower()} represents {"a critical" if self.details.purpose.label == "Strategic Position" else "an important"} military installation, {"struggling with" if self.details.morale.label == "Low" else "maintaining"} {"difficult" if self.settlement.attitude.label == "Hostile" else "manageable"} circumstances.""".strip()

        return lore

    def _support_en(self) -> str:
        support = self.details.support_features
        if not support:
            return ""
        return f", supplemented by {', '.join(support)} for garrison support"

    def _provisions_en(self) -> str:
        s = self.settlement
        if s.services and s.shops:
            return (
                f"The garrison sustains itself through {', '.join(s.services)} "
                f"and {', '.join(s.shops[:2])} for essential needs."
            )
        if s.services or s.shops:
            items = s.services or s.shops[:2]
            return f"The garrison sustains itself through {', '.join(items)} for essential needs."
        return "The garrison has no services or shops of its own."

    def _worship_en(self) -> str:
        worship = self.settlement.worship_places
        if not worship:
            return ""
        return f" A {worship[0].lower()} provides spiritual comfort to those stationed here."

    def _lore_es(self) -> str:
        """Spanish narrative"""
        s = self.settlement
        d = self.details
        size_desc = FORTIFICATION_SIZE_ES[s.size.label]
        age_desc = FORTIFICATION_AGE_ES[s.age.label]
        fort_type = lower_first(translate(d.fortification_type.label, Language.ES))
        # A provision that is both a service and a shop is named once
        provisions = list(
            dict.fromkeys(FORTIFICATION_PROVISIONS_ES[item] for item in [*s.services, *s.shops[:2]])
        )
        if provisions:
            supplies = f"La guarnición cubre sus necesidades básicas con {join_es(provisions)}."
        else:
            supplies = "La guarnición no cuenta con servicios ni comercios propios."
        worship = FORTIFICATION_WORSHIP_ES[s.worship_places[0]] if s.worship_places else ""
        features = join_es([FORTIFICATION_FEATURES_ES[f] for f in d.military_features[:3]])
        support = join_es([FORTIFICATION_FEATURES_ES[f] for f in d.support_features])
        support_clause = f", además de {support} como apoyo a la guarnición".replace(
            "de el ", "del "
        )
        if not d.support_features:
            support_clause = ""
        if not worship:
            spiritual = ""
        elif f"la {worship.split()[-1]}" in support:  # the chapel was already listed as support
            spiritual = f" La {worship.split()[-1]} ofrece consuelo espiritual a la tropa."
        else:
            spiritual = f" Para el consuelo espiritual de la tropa hay {worship}."
        critical = "crítica" if d.purpose.label == "Strategic Position" else "importante"
        circumstances = (
            "lidia con circunstancias" if d.morale.label == "Low" else "sobrelleva circunstancias"
        )
        circumstances += " difíciles" if s.attitude.label == "Hostile" else " manejables"

        return f"""{self.name_es}: {size_desc.capitalize()} {age_desc}

UBICACIÓN: {self._es(s.location, "location")}

Esta fortificación, de tipo {fort_type} y {age_desc}, {FORTIFICATION_PURPOSE_ES[d.purpose.label]}. Su guarnición, de {d.garrison_soldiers} soldados, vela por el orden y la seguridad {FORTIFICATION_COMMAND_ES[s.leadership.label]}.

ESTADO ESTRUCTURAL:
La fortificación {FORTIFICATION_CONDITION_ES[s.condition.label]}. Actualmente, la moral de las tropas acuarteladas es {FORTIFICATION_MORALE_ES[d.morale.label]}.

POSICIÓN TÁCTICA:
{FORTIFICATION_RELATIONS_ES[s.attitude.label]}

INFRAESTRUCTURA MILITAR:
Entre sus instalaciones clave figuran {features}, pensadas para las operaciones defensivas{support_clause}.

SERVICIOS Y COMODIDADES:
{supplies}{spiritual}

RESUMEN:
En resumen, esta fortificación de tipo {fort_type} es una instalación militar {critical} que {circumstances}."""
