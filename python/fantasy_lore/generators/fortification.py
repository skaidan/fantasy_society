"""Generate a Fortification settlement."""

from ..models import SettlementType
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
    name_range = (100, 999)

    def _basic_info(self):
        """Basic Information"""
        # Location - Fortifications are strategic
        self.settlement.location = self.roller.select_from_table(
            FORTIFICATION_LOCATION, self.roller.roll(8)
        )

        # Type of Fortification
        self.settlement.fortification_type = self.roller.select_from_table(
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
        self.settlement.garrison_size = garrison_name
        self.settlement.garrison_soldiers = self.roller.rng.randint(min_sol, max_sol)

        # Specialty (fortification purpose in settlement context)
        self.settlement.specialty = self.roller.select_from_table(
            FORTIFICATION_SPECIALTY, self.roller.roll(6)
        )

        # Visitor Flow (fortifications have controlled access)
        self.settlement.visitor_flow = self.roller.select_from_table(
            FORTIFICATION_VISITOR_FLOW, self.roller.roll(20)
        )

    def _community(self):
        """Community Characteristics"""
        # Purpose
        self.settlement.purpose = self.roller.select_from_table(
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
        self.settlement.population_density = "Military - Disciplined"

        # Morale
        self.settlement.morale = self.roller.select_from_table(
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

    def _places(self):
        """Fortification Features"""
        # Military facilities
        self.settlement.military_features = list(FORTIFICATION_MILITARY_FEATURES)

        # Support facilities
        self.settlement.support_features = self.roller.rng.sample(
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

    def _lore(self):
        """Generate narrative"""
        # Build narrative summary based on characteristics
        size_desc = {
            "Small": "modest stronghold",
            "Medium": "well-established fortification",
            "Large": "impressive military fortress",
            "Massive": "towering bastion of power",
        }.get(str(self.settlement.size), "fortification")

        age_desc = {
            "Recent": "newly constructed",
            "Established": "long-standing",
            "Historic": "time-weathered",
            "Ancient": "ancient",
        }.get(str(self.settlement.age), "")

        purpose_narrative = {
            "Border Defense": "guards the border against external threats",
            "Trade Control": "maintains strict control over regional trade",
            "Prisoner Holding": "serves as a secure detention facility",
            "Strategic Position": "commands a vital strategic location",
            "Resource Protection": "defends valuable regional resources",
            "Outpost": "provides a remote outpost",
        }.get(str(self.settlement.purpose), "serves its military purpose")

        morale_narrative = {
            "Low": "morale is concerning",
            "Fair": "morale is acceptable",
            "Good": "morale is strong",
            "Excellent": "morale is exceptional",
        }.get(str(self.settlement.morale), "")

        relations_narrative = {
            "Hostile": "relations with neighbors are openly hostile",
            "Tense": "relations are strained and difficult",
            "Neutral": "maintains neutral relations with surrounding settlements",
            "Friendly": "has established friendly relations with neighbors",
        }.get(str(self.settlement.attitude), "")

        condition_narrative = {
            "Poor": "in poor condition with visible damage",
            "Fair": "maintained in fair condition",
            "Good": "well-maintained and defensible",
            "Excellent": "in excellent condition with recent repairs",
        }.get(str(self.settlement.condition), "")

        lore = f"""{self.settlement.name}: {age_desc.capitalize() if age_desc else "A"} {size_desc}

LOCATION: {self.settlement.location}

This {age_desc if age_desc else "fortified"} {self.settlement.fortification_type.lower()} {purpose_narrative}. The garrison of {self.settlement.garrison_soldiers} soldiers maintains order and security under the command of a {str(self.settlement.leadership).lower()}.

STRUCTURAL STATUS:
The fortification is {condition_narrative.lower()}. Currently, {morale_narrative.lower()} among the stationed forces.

TACTICAL POSITION:
{relations_narrative.capitalize() if relations_narrative else "Relations with the outside world vary."}

MILITARY INFRASTRUCTURE:
Key facilities include {", ".join(self.settlement.military_features[:3])} for defensive operations, supplemented by {", ".join(self.settlement.support_features)} for garrison support.

SERVICES & AMENITIES:
The garrison sustains itself through {", ".join(self.settlement.services)} and {", ".join(self.settlement.shops[:2])} for essential needs. A {self.settlement.worship_places[0].lower() if self.settlement.worship_places else "chapel"} provides spiritual comfort to those stationed here.

OVERVIEW:
This {self.settlement.fortification_type.lower()} represents {"a critical" if "Strategic" in str(self.settlement.purpose) else "an important"} military installation, {"struggling with" if "Low" in str(self.settlement.morale) else "maintaining"} {"difficult" if "Hostile" in str(self.settlement.attitude) else "manageable"} circumstances.""".strip()

        self.settlement.lore = lore
