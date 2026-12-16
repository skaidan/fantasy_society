"""Base class that fixes the generation flow shared by all settlement types."""

from abc import ABC, abstractmethod
from typing import ClassVar

from ..census_lore import census_section
from ..city_profile import CityProfile
from ..coherence import apply_coherence
from ..dice import DiceRoller
from ..faction_lore import factions_section
from ..hooks import generate_hooks, generate_society_hooks, with_rumours
from ..i18n import Language, LocalizedText, entry_text, lower_first, translate
from ..map_lore import map_paragraph
from ..map_places import keep_households_at_home, place_in_districts
from ..models import Entry, Settlement, SettlementType
from ..names import generate_name
from ..places import HEADING, choose_places, districts_with_places, place_paragraphs
from ..profile_rules import apply_profile
from ..society import build_society
from ..society_census import build_census
from ..society_factions import add_factions
from ..society_lore import people_section
from ..world_lore import add_faith, world_paragraph


class SettlementGenerator(ABC):
    """Template for a settlement generator.

    ``generate`` always runs the same steps in order; each subclass supplies its own
    tables and narrative templates by implementing them. The order of the random draws
    is part of the contract: seeded output must stay stable. The lore is written in
    English and Spanish from the finished settlement, so neither language draws dice.
    """

    settlement_type: ClassVar[SettlementType]
    name_range: ClassVar[tuple[int, int]]  # the number drawn where "Village #754" used to be

    def __init__(self, roller: DiceRoller):
        self.roller = roller
        self.settlement: Settlement

    def generate(
        self,
        name: str | None = None,
        profile: CityProfile | None = None,
        census: bool = False,
        coherent: bool = False,
    ) -> Settlement:
        """Generate a complete settlement.

        With a ``profile`` the dice are rolled exactly as without one (the number that used to
        name the settlement is drawn even when the name is given) and the map then overrides the
        fields it decides. A name that is not given is invented last, from the final location.

        With ``coherent`` the coherence rules then fix the fields that contradict each other
        (no new dice; after the map, which still wins; see ``coherence``).
        """
        # The number that used to name the settlement is still drawn (and thrown away), so every
        # later roll stays where it was; the name comes from its own stream, once fields are final.
        if not name or profile:
            self.roller.rng.randint(*self.name_range)
        self.settlement = Settlement(
            settlement_type=self.settlement_type,
            name=name or "",
            seed=self.roller.seed,
        )

        self._basic_info()
        self._community()
        self._places()
        if profile is not None:
            apply_profile(self.settlement, profile)
        if coherent:
            apply_coherence(self.settlement)
            self.settlement.coherent = True
        if not name:
            self.settlement.name = generate_name(
                self.settlement_type, self.settlement.location.label, self.roller.seed
            )
        self.settlement.notable_places = choose_places(self.settlement)
        add_faith(self.settlement, self.settlement.notable_places)
        # With the counts of each district, the places get a district (a stream of its own)
        place_in_districts(self.settlement)
        self.settlement.hooks = generate_hooks(self.settlement)
        # The people come after the places and the rumours (they must not contradict either)
        self.settlement.society = build_society(
            self.settlement,
            profile.population if profile is not None else None,
            frozenset(h.key for h in self.settlement.hooks),
        )
        keep_households_at_home(self.settlement)
        # Factions and relations only read the people: step 1 stays as it was
        add_factions(self.settlement)
        # The rumours about the society come last: they read the final people and factions
        self.settlement.hooks += generate_society_hooks(self.settlement, self.settlement.hooks)
        # The census only adds to the society: it reads the final people and draws on its own
        if census:
            self.settlement.society.census = build_census(self.settlement)
        lore = LocalizedText(en=self._lore_en(), es=self._lore_es())
        self.settlement.lore = with_rumours(lore, self.settlement.hooks)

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
            return self._map_block(language)
        paragraphs = "\n\n".join(
            districts_with_places(districts, language, self.settlement.notable_places)
        )
        return f"{self._map_block(language)}{heading}:\n{paragraphs}\n\n"

    def _map_block(self, language: Language) -> str:
        """The paragraphs that tell the world and the map, each with its blank line, or nothing
        without either."""
        paragraphs = [
            world_paragraph(self.settlement, language),
            map_paragraph(self.settlement, language),
        ]
        return "".join(f"{p}\n\n" for p in paragraphs if p)

    def _places_section(self, language: Language) -> str:
        """The notable places section (heading and one paragraph each), or nothing."""
        places = self.settlement.notable_places
        if not places:
            return ""
        paragraphs = "\n\n".join(place_paragraphs(places, language, self.settlement.districts))
        return f"{HEADING[language]}:\n{paragraphs}"

    def _sections(self, language: Language) -> str:
        """The notable places, the people, the factions and the census, as paragraphs of sections, or nothing."""
        parts = [
            self._places_section(language),
            people_section(self.settlement, language),
            factions_section(self.settlement, language),
            census_section(self.settlement, language),
        ]
        return "\n\n".join(part for part in parts if part)

    def _sections_end(self, language: Language) -> str:
        """The sections as the end of a lore (with their leading blank line), or nothing."""
        section = self._sections(language)
        return f"\n\n{section}" if section else ""

    def _sections_before(self, language: Language) -> str:
        """The sections followed by a blank line, to sit before another section."""
        section = self._sections(language)
        return f"{section}\n\n" if section else ""

    def _districts(self, language: Language) -> str:
        """The districts block, headed in the language."""
        return self._districts_block(
            language, "DISTRICTS" if language is Language.EN else "DISTRITOS"
        )

    @staticmethod
    def _names(items: list[str], language: Language = Language.EN) -> str:
        """Comma-separated list for the lore; a map without such places has none."""
        return ", ".join(items) or ("none" if language is Language.EN else "ninguno")

    # -- Spanish helpers ---------------------------------------------------

    def _heading_es(self) -> str:
        """First line of the Spanish lore: the type and the name, which is never translated."""
        return f"{translate(self.settlement_type.name, Language.ES)}: {self.settlement.name}"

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
