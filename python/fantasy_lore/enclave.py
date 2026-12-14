"""Orchestrator that turns a settlement type and seed into a generated settlement."""

import json
import random
from dataclasses import asdict
from typing import Any

from .city_profile import CityProfile
from .dice import DiceRoller
from .generators import GENERATORS
from .hooks import lore_text
from .i18n import Language, both_languages
from .models import Settlement, SettlementType


def settlement_to_dict(settlement: Settlement, *, players: bool = False) -> dict[str, Any]:
    """Plain-data view of a settlement, ready for ``json.dumps``.

    The type becomes its snake_case value, table results become ``{"label", "description"}``
    objects, ``lore`` is a ``{"en", "es"}`` object with the narrative in both languages and
    ``details`` is the type-specific section (``null`` for types without one). Every other
    field is canonical English data: identifiers for code, not text meant to be read.

    ``hooks`` carry each rumour with its truth; ``players`` leaves the truths out.
    """
    data = asdict(settlement)
    if players:
        for hook in data["hooks"]:
            del hook["truth"]
        for person in data["society"]["people"]:
            del person["secret"]
        _hide_factions(data["society"])
    data["settlement_type"] = settlement.settlement_type.value
    return data


def _hide_factions(society: dict[str, Any]) -> None:
    """Leave out of the players' copy the hidden factions, every secret relation, every relation
    that touches a hidden faction and the method of the rest: nothing is left dangling."""
    hidden = {f["id"] for f in society["factions"] if not f["public"]}
    society["factions"] = [f for f in society["factions"] if f["public"]]
    for faction in society["factions"]:
        del faction["method"]
    society["relations"] = [
        r
        for r in society["relations"]
        if r["known"] and r["source"] not in hidden and r["target"] not in hidden
    ]


def type_for_population(population: int) -> SettlementType:
    """Settlement type for a population (data/ENCLAVE_ANALYSIS.md); never a post or a fort."""
    if population <= 1000:
        return SettlementType.VILLAGE
    if population <= 15000:
        return SettlementType.VILLA
    if population <= 100000:
        return SettlementType.CITY
    return SettlementType.CAPITAL


class EnclaveGenerator:
    """Main system orchestrating settlement generation"""

    def __init__(self) -> None:
        self.generators = dict(GENERATORS)

    def generate_settlement(
        self,
        settlement_type: SettlementType | None = None,
        name: str | None = None,
        seed: int | None = None,
        profile: CityProfile | None = None,
    ) -> Settlement:
        """Generate a settlement of given type.

        With a city ``profile`` the map wins over the dice (see ``profile_rules``). An explicit
        ``settlement_type``, ``name`` or ``seed`` beats the profile's; otherwise the name and
        seed come from the profile and the type is inferred from its population.
        """
        if profile is not None:
            name = name or profile.name
            seed = profile.seed if seed is None else seed
            if settlement_type is None:
                settlement_type = type_for_population(profile.population)

        if settlement_type is None:
            if seed is not None:
                # Deterministic type pick so seeded calls are reproducible
                settlement_type = random.Random(seed).choice(list(self.generators.keys()))
            else:
                settlement_type = random.choice(list(self.generators.keys()))

        if settlement_type not in self.generators:
            raise NotImplementedError(f"Generator for {settlement_type} not yet implemented")

        roller = DiceRoller(seed=seed)
        generator_class = self.generators[settlement_type]
        generator = generator_class(roller)

        return generator.generate(name=name, profile=profile)

    def generate_multiple(
        self,
        count: int,
        settlement_type: SettlementType | None = None,
        seed: int | None = None,
    ) -> list[Settlement]:
        """Generate multiple settlements.

        When ``seed`` is given, settlement ``i`` (0-based) uses seed ``seed + i``,
        so the whole batch is reproducible while settlements differ from each other.
        Without a seed each settlement is randomly seeded.
        """
        return [
            self.generate_settlement(
                settlement_type=settlement_type,
                seed=None if seed is None else seed + i,
            )
            for i in range(count)
        ]

    def export_to_json(self, settlement: Settlement, *, players: bool = False) -> str:
        """Export settlement to JSON (``players``: without the truths of the hooks)"""
        data = settlement_to_dict(settlement, players=players)
        return json.dumps(data, indent=2, ensure_ascii=False)

    def export_to_text(
        self, settlement: Settlement, language: Language | None = None, *, players: bool = False
    ) -> str:
        """Export the lore of a settlement as text.

        ``language`` selects English or Spanish; ``None`` (the default) returns both,
        English first, each under its own heading. The lore ends with the rumours and the
        truths for the game master; ``players`` leaves the truths out.
        """
        if language is not None:
            return lore_text(settlement, language, players=players)
        return both_languages(
            lore_text(settlement, Language.EN, players=players),
            lore_text(settlement, Language.ES, players=players),
        )

    def export_to_both(self, settlement: Settlement) -> dict[str, str]:
        """Export in both formats"""
        return {"json": self.export_to_json(settlement), "text": self.export_to_text(settlement)}
