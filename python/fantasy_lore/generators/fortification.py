"""Generate a Fortification settlement."""

from ..i18n import Language, join_es, lower_first, translate
from ..models import Entry, FortificationDetails, SettlementType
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
Key facilities include {", ".join(self.details.military_features[:3])} for defensive operations, supplemented by {", ".join(self.details.support_features)} for garrison support.

SERVICES & AMENITIES:
The garrison sustains itself through {", ".join(self.settlement.services)} and {", ".join(self.settlement.shops[:2])} for essential needs. A {self.settlement.worship_places[0].lower() if self.settlement.worship_places else "chapel"} provides spiritual comfort to those stationed here.

OVERVIEW:
This {str(self.details.fortification_type).lower()} represents {"a critical" if self.details.purpose.label == "Strategic Position" else "an important"} military installation, {"struggling with" if self.details.morale.label == "Low" else "maintaining"} {"difficult" if self.settlement.attitude.label == "Hostile" else "manageable"} circumstances.""".strip()

        return lore

    def _lore_es(self) -> str:
        """Spanish narrative"""
        s = self.settlement
        d = self.details
        label = {
            "size": s.size.label,
            "age": s.age.label,
            "purpose": d.purpose.label,
            "morale": d.morale.label,
            "relations": s.attitude.label,
            "condition": s.condition.label,
        }

        size_desc = {
            "Small": "puesto fortificado modesto",
            "Medium": "fortificación consolidada",
            "Large": "imponente fortaleza militar",
            "Massive": "descomunal bastión de poder",
        }.get(label["size"], "fortificación")

        # Neutral phrases: they agree with any of the nouns above
        age_desc = {
            "Recent": "de construcción reciente",
            "Established": "de larga data",
            "Historic": "con siglos a sus espaldas",
            "Ancient": "de origen ancestral",
        }.get(label["age"], "")

        purpose_narrative = {
            "Border Defense": "vigila la frontera frente a las amenazas externas",
            "Trade Control": "mantiene un control estricto sobre el comercio de la región",
            "Prisoner Holding": "sirve como centro de detención seguro",
            "Strategic Position": "domina una posición estratégica vital",
            "Resource Protection": "defiende valiosos recursos de la región",
            "Outpost": "ofrece un puesto avanzado remoto",
        }.get(label["purpose"], "cumple su propósito militar")

        morale_narrative = {
            "Low": "la moral es preocupante",
            "Fair": "la moral es aceptable",
            "Good": "la moral es sólida",
            "Excellent": "la moral es excepcional",
        }.get(label["morale"], "")

        relations_narrative = {
            "Hostile": "Las relaciones con los vecinos son abiertamente hostiles.",
            "Tense": "Las relaciones son tensas y difíciles.",
            "Neutral": "Mantiene relaciones neutrales con los asentamientos cercanos.",
            "Friendly": "Ha establecido relaciones amistosas con sus vecinos.",
        }.get(label["relations"], "Las relaciones con el exterior varían.")

        condition_narrative = {
            "Poor": "se encuentra en mal estado, con daños visibles",
            "Fair": "se mantiene en un estado aceptable",
            "Good": "está bien conservada y es defendible",
            "Excellent": "se halla en excelente estado, con reparaciones recientes",
        }.get(label["condition"], "")

        fort_type = lower_first(
            translate(d.fortification_type.label, Language.ES, "fortification_type")
        )
        leadership = lower_first(self._es(s.leadership, "leadership"))
        provisions = [
            *self._es_items(s.services, "service"),
            *self._es_items(s.shops[:2], "shop"),
        ]
        worship = (
            lower_first(translate(s.worship_places[0], Language.ES, "worship"))
            if s.worship_places
            else "capilla"
        )

        return f"""{self.name_es}: {size_desc.capitalize()} {age_desc}

UBICACIÓN: {self._es(s.location, "location")}

Esta fortificación {age_desc}, de tipo {fort_type}, {purpose_narrative}. La guarnición, de {d.garrison_soldiers} soldados, vela por el orden y la seguridad. Al mando: {leadership}.

ESTADO ESTRUCTURAL:
La fortificación {condition_narrative}. Actualmente, {morale_narrative} entre las tropas acuarteladas.

POSICIÓN TÁCTICA:
{relations_narrative}

INFRAESTRUCTURA MILITAR:
Entre sus instalaciones clave figuran {join_es(self._es_items(d.military_features[:3], "military_feature"))} para las operaciones defensivas, complementadas con {join_es(self._es_items(d.support_features, "support_feature"))} como apoyo a la guarnición.

SERVICIOS Y COMODIDADES:
La guarnición se sostiene con estos servicios y comercios para cubrir lo esencial: {join_es(provisions)}. Para el consuelo espiritual de la tropa hay un lugar de culto ({worship}).

RESUMEN:
Esta fortificación de tipo {fort_type} constituye una instalación militar {"crítica" if d.purpose.label == "Strategic Position" else "importante"}, que {"lidia con" if d.morale.label == "Low" else "sobrelleva"} circunstancias {"difíciles" if s.attitude.label == "Hostile" else "manejables"}.""".strip()
