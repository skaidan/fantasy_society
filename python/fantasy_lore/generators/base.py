"""Base class that fixes the generation flow shared by all settlement types."""

from abc import ABC, abstractmethod
from typing import ClassVar

from ..dice import DiceRoller
from ..models import Settlement, SettlementType


class SettlementGenerator(ABC):
    """Template for a settlement generator.

    ``generate`` always runs the same four steps in order; each subclass supplies
    its own tables and narrative template by implementing them. The order of the
    random draws is part of the contract: seeded output must stay stable.
    """

    settlement_type: ClassVar[SettlementType]
    name_prefix: ClassVar[str]
    name_range: ClassVar[tuple[int, int]]

    def __init__(self, roller: DiceRoller):
        self.roller = roller
        self.settlement: Settlement

    def generate(self, name: str | None = None) -> Settlement:
        """Generate a complete settlement"""
        self.settlement = Settlement(
            settlement_type=self.settlement_type,
            name=name or f"{self.name_prefix} #{self.roller.rng.randint(*self.name_range)}",
            seed=self.roller.seed,
        )

        self._basic_info()
        self._community()
        self._places()
        self._lore()

        return self.settlement

    @abstractmethod
    def _basic_info(self) -> None:
        """Location, age, specialty, visitor flow, condition, size"""

    @abstractmethod
    def _community(self) -> None:
        """Demographics, leadership, law enforcement, crime, wealth, attitude"""

    @abstractmethod
    def _places(self) -> None:
        """Shops, services, worship places and type-specific features"""

    @abstractmethod
    def _lore(self) -> None:
        """Narrative text built from the generated fields"""
