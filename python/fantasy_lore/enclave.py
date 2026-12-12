"""Orchestrator that turns a settlement type and seed into a generated settlement."""

import json
import random
from dataclasses import asdict
from typing import Any

from .dice import DiceRoller
from .generators import GENERATORS
from .i18n import Language, both_languages
from .models import Settlement, SettlementType


def settlement_to_dict(settlement: Settlement) -> dict[str, Any]:
    """Plain-data view of a settlement, ready for ``json.dumps``.

    The type becomes its snake_case value, table results become ``{"label", "description"}``
    objects, ``lore`` is a ``{"en", "es"}`` object with the narrative in both languages and
    ``details`` is the type-specific section (``null`` for types without one). Every other
    field is canonical English data: identifiers for code, not text meant to be read.
    """
    data = asdict(settlement)
    data["settlement_type"] = settlement.settlement_type.value
    return data


class EnclaveGenerator:
    """Main system orchestrating settlement generation"""

    def __init__(self) -> None:
        self.generators = dict(GENERATORS)

    def generate_settlement(
        self,
        settlement_type: SettlementType | None = None,
        name: str | None = None,
        seed: int | None = None,
    ) -> Settlement:
        """Generate a settlement of given type"""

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

        return generator.generate(name=name)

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

    def export_to_json(self, settlement: Settlement) -> str:
        """Export settlement to JSON"""
        return json.dumps(settlement_to_dict(settlement), indent=2, ensure_ascii=False)

    def export_to_text(self, settlement: Settlement, language: Language | None = None) -> str:
        """Export the lore of a settlement as text.

        ``language`` selects English or Spanish; ``None`` (the default) returns both,
        English first, each under its own heading.
        """
        if language is not None:
            return settlement.lore.get(language)
        return both_languages(settlement.lore.en, settlement.lore.es)

    def export_to_both(self, settlement: Settlement) -> dict[str, str]:
        """Export in both formats"""
        return {"json": self.export_to_json(settlement), "text": self.export_to_text(settlement)}
