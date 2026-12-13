"""Base class that fixes the generation flow shared by all settlement types."""

from abc import ABC, abstractmethod
from typing import ClassVar

from ..city_profile import CityProfile
from ..dice import DiceRoller
from ..district_lore import district_paragraphs
from ..i18n import Language, LocalizedText, entry_text, lower_first, translate
from ..models import Entry, Settlement, SettlementType
from ..places import HEADING, choose_places, place_paragraphs
from ..profile_rules import apply_profile


class SettlementGenerator(ABC):
    """Template for a settlement generator.

    ``generate`` always runs the same steps in order; each subclass supplies its own
    tables and narrative templates by implementing them. The order of the random draws
    is part of the contract: seeded output must stay stable. The lore is written in
    English and Spanish from the finished settlement, so neither language draws dice.
    """

    settlement_type: ClassVar[SettlementType]
    name_prefix: ClassVar[str]
    name_prefix_es: ClassVar[str]
    name_range: ClassVar[tuple[int, int]]

    def __init__(self, roller: DiceRoller):
        self.roller = roller
        self.settlement: Settlement
        self.name_es: str
        self.auto_name: bool

    def generate(self, name: str | None = None, profile: CityProfile | None = None) -> Settlement:
        """Generate a complete settlement.

        With a ``profile`` the dice are rolled exactly as without one (the number of a
        generated name is drawn even when the name is given) and the map then overrides
        the fields it decides, before the lore is written.
        """
        # A name given by the user is kept as is in both languages; a generated one
        # ("City #754") is built from the type name, "Ciudad #754" in Spanish.
        self.auto_name = not name
        number = self.roller.rng.randint(*self.name_range) if (not name or profile) else 0
        if name:
            self.name_es = name
        else:
            name = f"{self.name_prefix} #{number}"
            self.name_es = f"{self.name_prefix_es} #{number}"
        self.settlement = Settlement(
            settlement_type=self.settlement_type,
            name=name,
            seed=self.roller.seed,
        )

        self._basic_info()
        self._community()
        self._places()
        if profile is not None:
            apply_profile(self.settlement, profile)
        self.settlement.notable_places = choose_places(self.settlement)
        self.settlement.lore = LocalizedText(en=self._lore_en(), es=self._lore_es())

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
    def _lore_en(self) -> str:
        """English narrative built from the generated fields (no dice)"""

    @abstractmethod
    def _lore_es(self) -> str:
        """Spanish narrative built from the same fields (no dice)"""

    def _districts_block(self, language: Language, heading: str) -> str:
        """The districts section (heading and one paragraph each), or nothing without districts."""
        districts = self.settlement.districts
        if not districts:
            return ""
        paragraphs = "\n\n".join(district_paragraphs(districts, language))
        return f"{heading}:\n{paragraphs}\n\n"

    def _places_section(self, language: Language) -> str:
        """The notable places section (heading and one paragraph each), or nothing."""
        places = self.settlement.notable_places
        if not places:
            return ""
        paragraphs = "\n\n".join(place_paragraphs(places, language))
        return f"{HEADING[language]}:\n{paragraphs}"

    def _places_end(self, language: Language) -> str:
        """The section as the end of a lore (with its leading blank line), or nothing."""
        section = self._places_section(language)
        return f"\n\n{section}" if section else ""

    def _places_before(self, language: Language) -> str:
        """The section followed by a blank line, to sit before another section."""
        section = self._places_section(language)
        return f"{section}\n\n" if section else ""

    def _districts_en(self) -> str:
        return self._districts_block(Language.EN, "DISTRICTS")

    def _districts_es(self) -> str:
        return self._districts_block(Language.ES, "DISTRITOS")

    @staticmethod
    def _names(items: list[str]) -> str:
        """Comma-separated list for the lore; a map without such places has none."""
        return ", ".join(items) or "none"

    @staticmethod
    def _names_es(items: list[str]) -> str:
        return ", ".join(items) or "ninguno"

    # -- Spanish helpers ---------------------------------------------------

    def _heading_es(self) -> str:
        """First line of the Spanish lore: a generated name already says the type."""
        if self.auto_name:
            return self.name_es
        return f"{self.name_prefix_es}: {self.name_es}"

    @staticmethod
    def _es(entry: Entry, field: str) -> str:
        """``label - description`` in Spanish."""
        return entry_text(entry, Language.ES, field)

    @staticmethod
    def _es_prose(entry: Entry, field: str) -> str:
        """``label (description)`` in lower case, to be used inside a sentence."""
        return entry_text(entry, Language.ES, field, style="paren").lower()

    @staticmethod
    def _es_items(items: list[str], context: str) -> list[str]:
        """Translated list items in lower case, to be used inside a sentence."""
        return [lower_first(translate(item, Language.ES, context)) for item in items]
