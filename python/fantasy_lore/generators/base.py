"""Base class that fixes the generation flow shared by all settlement types."""

from abc import ABC, abstractmethod
from collections.abc import Sequence
from dataclasses import dataclass
from typing import ClassVar

from ..around import build_around
from ..city_profile import CityProfile
from ..coherence import apply_coherence
from ..dice import DiceRoller
from ..encounters import build_encounters
from ..factions import factions_section
from ..faith import build_faith
from ..festivals import build_traditions, festivals_section
from ..food import build_food
from ..glance import add_glances
from ..history import build_history
from ..hooks import generate_hooks, generate_society_hooks, with_rumours
from ..i18n import Language, LocalizedText, entry_text, lower_first, translate, using_towns
from ..later import advance
from ..laws import build_laws
from ..legends import build_legends
from ..maps import keep_households_at_home, map_paragraph, place_buildings, place_in_districts
from ..models import Entry, Settlement, SettlementType
from ..names import generate_name
from ..notices import build_notices
from ..pickers import settlement_key
from ..places import HEADING, choose_places, districts_with_places, place_paragraphs
from ..profile_rules import apply_profile
from ..society import add_factions, build_census, build_society, census_section, people_section
from ..trade import build_prices, build_trade
from ..travel import build_travel
from ..weather import build_weather
from ..world import add_faith, world_paragraph, world_towns
from .labels import label


@dataclass(frozen=True)
class Fixed:
    """A header field with a text of its own instead of an entry of the settlement."""

    key: str
    en: str
    es: str


# An entry of the settlement (its label is the attribute's), or (attribute, label key)
FieldSpec = str | tuple[str, str] | Fixed


class SettlementGenerator(ABC):
    """Template for a settlement generator.

    ``generate`` always runs the same steps in order; each subclass supplies its own
    tables and narrative templates by implementing them. The order of the random draws
    is part of the contract: seeded output must stay stable. The lore is written in
    English and Spanish from the finished settlement, so neither language draws dice.
    """

    settlement_type: ClassVar[SettlementType]
    header_fields: ClassVar[tuple[FieldSpec, ...]] = ()
    community_fields: ClassVar[tuple[FieldSpec, ...]] = ()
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
        after: int = 0,
    ) -> Settlement:
        """Generate a complete settlement.

        With a ``profile`` the dice are rolled exactly as without one (the number that used to
        name the settlement is drawn even when the name is given) and the map then overrides the
        fields it decides. A name that is not given is invented last, from the final location.

        With ``coherent`` the coherence rules then fix the fields that contradict each other
        (no new dice; after the map, which still wins; see ``coherence``).

        With ``after`` the finished settlement is then moved that many seasons on (see ``later``).
        """
        world = profile.world if profile is not None else None
        # The Spanish texts keep the article of a town's name ("de El Paso")
        with using_towns([name or "", *world_towns(world)]):
            return self._build(name, profile, census, coherent, after)

    def _build(
        self,
        name: str | None,
        profile: CityProfile | None,
        census: bool,
        coherent: bool,
        after: int,
    ) -> Settlement:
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
        # With the public buildings of each district, each place gets its building and plan
        place_buildings(self.settlement)
        # Factions and relations only read the people: step 1 stays as it was
        add_factions(self.settlement)
        # The rumours about the society come last: they read the final people and factions
        self.settlement.hooks += generate_society_hooks(self.settlement, self.settlement.hooks)
        # The census only adds to the society: it reads the final people and draws on its own
        if census:
            self.settlement.society.census = build_census(self.settlement)
        # Everybody is there now: each gets a look, a voice and a habit (a stream of their own)
        add_glances(self.settlement)
        # and draw on a stream of their own
        self.settlement.festivals, self.settlement.customs = build_traditions(self.settlement)
        self.settlement.legends = build_legends(self.settlement)
        self.settlement.prices = build_prices(self.settlement)
        self.settlement.trade = build_trade(self.settlement)
        self.settlement.food = build_food(self.settlement)
        self.settlement.laws = build_laws(self.settlement)
        self.settlement.history = build_history(self.settlement)
        self.settlement.notices = build_notices(self.settlement)
        self.settlement.around = build_around(self.settlement)
        self.settlement.weather = build_weather(self.settlement)
        self.settlement.travel = build_travel(self.settlement)
        self.settlement.faith = build_faith(self.settlement)
        self.settlement.encounters = build_encounters(self.settlement)
        if after:
            advance(self.settlement, after)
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
    def _lore(self, language: Language) -> str:
        """The narrative in ``language``, built from the generated fields (no dice)"""

    def _lore_en(self) -> str:
        """English narrative"""
        return self._lore(Language.EN)

    def _lore_es(self) -> str:
        """Spanish narrative"""
        return self._lore(Language.ES)

    # -- The layout shared by the lores built from blocks -----------------------

    def _compose(self, language: Language, blocks: list[str]) -> str:
        """The non-empty blocks, a blank line apart, and the sections at the end."""
        text = "\n\n".join(block for block in blocks if block)
        return (text + self._sections_end(language)).strip()

    def _heading(self, language: Language) -> str:
        """First line of the lore: the type and the name, which is never translated."""
        if language is Language.ES:
            return self._heading_es()
        return f"{self.settlement_type.name.replace('_', ' ').title()}: {self.settlement.name}"

    def _value(self, attr: str, language: Language) -> str:
        """The entry ``attr`` of the settlement as it is told in ``language``."""
        entry = getattr(self.settlement, attr)
        return f"{entry}" if language is Language.EN else self._es(entry, attr)

    def _fields(self, specs: Sequence[FieldSpec], language: Language) -> list[tuple[str, str]]:
        """``(label, value)`` of each field: an entry of the settlement or a fixed text."""
        fields = []
        for spec in specs:
            if isinstance(spec, Fixed):
                fields.append(
                    (label(spec.key, language), spec.en if language is Language.EN else spec.es)
                )
                continue
            attr, key = (spec, spec) if isinstance(spec, str) else spec
            fields.append((label(key, language), self._value(attr, language)))
        return fields

    def _districts_text(self, language: Language) -> str:
        """The map and districts as a block of its own (nothing without either)."""
        return self._districts(language).removesuffix("\n\n")

    def _header(self, language: Language) -> str:
        """``LABEL: value`` lines under the heading."""
        return "\n".join(
            f"{name.upper()}: {value}" for name, value in self._fields(self.header_fields, language)
        )

    def _community_block(self, language: Language, title: str = "community") -> str:
        """The titled list of community fields."""
        items = "\n".join(
            f"- {name}: {value}" for name, value in self._fields(self.community_fields, language)
        )
        return f"{label(title, language).upper()}:\n{items}"

    def _list_block(self, title: str, items: list[str], context: str, language: Language) -> str:
        """A titled comma-separated list (the items are translated in Spanish)."""
        if language is Language.ES:
            items = self._es_items(items, context)
        return f"{label(title, language).upper()}:\n{self._names(items, language)}"

    def _establishments(
        self,
        language: Language,
        title: str = "establishments",
        shops: str = "shops",
        worship: str = "worship",
    ) -> str:
        """Shops, services and worship places under a title."""
        s = self.settlement
        lists = [
            (shops, s.shops, "shop"),
            ("services", s.services, "service"),
            (worship, s.worship_places, "worship"),
        ]
        lines = []
        for key, items, context in lists:
            if language is Language.ES:
                items = self._es_items(items, context)
            lines.append(f"{label(key, language)}: {self._names(items, language)}")
        return f"{label(title, language).upper()}:\n" + "\n".join(lines)

    def _districts_block(self, language: Language, heading: str) -> str:
        """The districts section (heading and one paragraph each), or nothing without districts."""
        districts = self.settlement.districts
        if not districts:
            return self._map_block(language)
        paragraphs = "\n\n".join(
            districts_with_places(
                districts,
                language,
                self.settlement.notable_places,
                settlement_key(self.settlement),
            )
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
        paragraphs = "\n\n".join(
            place_paragraphs(
                places, language, self.settlement.districts, settlement_key(self.settlement)
            )
        )
        return f"{HEADING[language]}:\n{paragraphs}"

    def _sections(self, language: Language) -> str:
        """The notable places, the people, the factions and the census, as paragraphs of sections, or nothing."""
        parts = [
            self._places_section(language),
            people_section(self.settlement, language),
            factions_section(self.settlement, language),
            festivals_section(self.settlement, language),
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
