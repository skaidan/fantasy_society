"""
Enclave Lore Builder
Generates narrative lore from places and locations in enclaves based on
enclaves.md (Spanish) and ENCLAVE_ANALYSIS.md (English).

Every place carries its name, description, characteristics and lore in English and in
Spanish. Both languages come from one template choice (one dice roll per place) and the
place is keyed on its canonical English name, so "Baker" (analysis) and "Panadero"
(enclaves) are one and the same place.
"""

import json
import logging
import random
import re
import unicodedata
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

from .i18n import (
    Language,
    LocalizedList,
    LocalizedText,
    join_es,
    language_heading,
    lower_first,
    translate,
)
from .translations_es import (
    ANALYSIS_PLACE_ALIASES,
    PLACE_CLOSINGS_ES,
    PLACE_DESCRIPTIONS_ES,
    PLACE_EN_TO_ES,
    PLACE_ES_TO_EN,
    PLACE_PHRASES_ES,
    PLACE_TYPE_NAMES_ES,
)

logger = logging.getLogger(__name__)

DEFAULT_LORE_SEED = 42


class PlaceType(Enum):
    """Types of places found in enclaves"""

    SHOP = "shop"
    SERVICE = "service"
    WORSHIP = "worship"
    LOCATION = "location"
    DISTRICT = "district"
    FORTIFICATION = "fortification"


@dataclass
class Place:
    """Represents a place within an enclave"""

    name: LocalizedText
    place_type: PlaceType
    description: LocalizedText
    enclave_type: str
    related_characteristics: LocalizedList
    lore: LocalizedText = field(default_factory=LocalizedText)

    @property
    def key(self) -> str:
        """Identity of the place across languages: its canonical English name."""
        return self.name.en.casefold()


def normalize(text: str) -> str:
    """Case- and accent-insensitive form of a text, for searching ("Médico" == "medico")."""
    decomposed = unicodedata.normalize("NFKD", text)
    return "".join(c for c in decomposed if not unicodedata.combining(c)).casefold()


def _characteristics(names: tuple[str, ...]) -> LocalizedList:
    return LocalizedList(
        en=list(names),
        es=[translate(n, Language.ES, "characteristic") for n in names],
    )


def _warn_untranslated(name: str, source: str) -> None:
    logger.warning("missing translation (es) for place %r from %s", name, source)


class EnclaveAnalysisExtractor:
    """Extracts place information from ENCLAVE_ANALYSIS.md"""

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.content = self._read_file()
        self.places: list[Place] = []

    def _read_file(self) -> str:
        """Read the analysis file"""
        with open(self.file_path, encoding="utf-8") as f:
            return f.read()

    def extract_places_from_analysis(self) -> list[Place]:
        """Parse the places listed in PASO 3 (LUGARES DE INTERÉS).

        Each ``#### <Heading>`` subsection holds an optional ``Default: <name> (note)`` line
        and an optional ``Examples: a, b, c, etc.`` line; both are read as place names, in
        document order.
        """
        section = re.search(
            r"^### PASO 3: LUGARES DE INTER.S\s*$(.*?)(?=^#{1,3} |^---\s*$|\Z)",
            self.content,
            re.DOTALL | re.MULTILINE,
        )
        if section is None:
            return []

        places: list[Place] = []
        for heading, body in re.findall(
            r"^#### (.+?)\s*$(.*?)(?=^#### |\Z)", section.group(1), re.M | re.S
        ):
            spec = _ANALYSIS_SECTIONS.get(re.sub(r"\s*\(.*\)\s*$", "", heading).strip())
            if spec is None:
                continue
            place_type, description, characteristics = spec
            for name in _analysis_names(body):
                canonical = ANALYSIS_PLACE_ALIASES.get(name, name)
                spanish = PLACE_EN_TO_ES.get(canonical)
                if spanish is None:  # unknown place: keep the original text in both languages
                    _warn_untranslated(name, "ENCLAVE_ANALYSIS.md")
                    spanish = canonical
                places.append(
                    Place(
                        name=LocalizedText(en=canonical, es=spanish),
                        place_type=place_type,
                        description=LocalizedText(
                            en=description.replace("{name}", name.lower()),
                            es=PLACE_DESCRIPTIONS_ES.get(description, description).replace(
                                "{name}", spanish.lower()
                            ),
                        ),
                        enclave_type="general",
                        related_characteristics=_characteristics(characteristics),
                    )
                )

        self.places.extend(places)
        return places


# Heading of a PASO 3 subsection -> (place type, description template, characteristics)
_ANALYSIS_SECTIONS: dict[str, tuple[PlaceType, str, tuple[str, ...]]] = {
    "Shops": (
        PlaceType.SHOP,
        "A shop specializing in {name} services",
        ("Shops", "Commercial", "Trade"),
    ),
    "Services": (
        PlaceType.SERVICE,
        "A service provider offering {name}",
        ("Services", "Essential", "Commerce"),
    ),
    "Places of Worship": (
        PlaceType.WORSHIP,
        "A place of spiritual gathering and worship",
        ("Religion", "Culture", "Community"),
    ),
}


def _analysis_names(body: str) -> list[str]:
    """Names from the ``Default:`` and ``Examples:`` lines of a subsection, without repeats."""
    names: list[str] = []
    for line in body.splitlines():
        key, _, value = line.partition(":")
        if key.strip() == "Default":
            names.append(re.sub(r"\s*\(.*?\)", "", value).strip())
        elif key.strip() == "Examples":
            names.extend(item.strip() for item in value.split(","))
    return [n for n in dict.fromkeys(names) if n and n.lower() not in ("etc", "etc.")]


class EnclavesMarkdownExtractor:
    """Extracts the places of the pregenerated enclaves in enclaves.md (Spanish guide)"""

    def __init__(self, file_path: str):
        self.file_path = Path(file_path)
        self.content = self._read_file()
        self.places: list[Place] = []

    def _read_file(self) -> str:
        """Read the enclaves markdown file"""
        with open(self.file_path, encoding="utf-8") as f:
            return f.read()

    def extract_pregenerated_places(self) -> list[Place]:
        """Parse the ``**Tiendas:**``, ``**Servicios:**`` and ``**Lugar de culto:**`` entries.

        The pregenerated enclaves list their shops and services as comma-separated
        names ("2 posadas, vidente, taberna") and describe the worship place by its size.
        """
        places: list[Place] = []

        for match in _LIST_LINE.finditer(self.content):
            # The tutorial of each chapter shows how to mark the default shop and service
            # ("... anótalos. / Tiendas: Bazar.") - that is an example, not an enclave.
            preceding = self.content[: match.start()].splitlines()[-6:]
            if any("anótalos" in line for line in preceding):
                continue
            place_type, characteristics = _PREGENERATED_LISTS[match.group(1)]
            # The list ends at its first period; anything after it is prose
            text = re.split(r"\.(?:\s|$)", re.sub(r"\s+", " ", match.group(2)))[0]
            for item in _split_items(text):
                name = _clean_item(item)
                if name and not _is_placeholder(name):
                    places.append(self._place(name, place_type, characteristics))

        for match in _WORSHIP_SIZE.finditer(self.content):
            name = _clean_item(match.group(1).rstrip(". "))
            # "Secreto" is not a kind of building: the size of that place of worship is unknown
            if name.lower() != "secreto":
                places.append(
                    self._place(name, PlaceType.WORSHIP, ("Religion", "Culture", "Community"))
                )

        self.places.extend(places)
        return places

    @staticmethod
    def _place(name: str, place_type: PlaceType, characteristics: tuple[str, ...]) -> Place:
        english = PLACE_ES_TO_EN.get(name)
        if english is None:  # unknown place: keep the original text in both languages
            _warn_untranslated(name, "enclaves.md")
            english = name
        description = "A place found in the pregenerated enclaves"
        return Place(
            name=LocalizedText(en=english, es=PLACE_EN_TO_ES.get(english, name)),
            place_type=place_type,
            description=LocalizedText(en=description, es=PLACE_DESCRIPTIONS_ES[description]),
            enclave_type="pregenerated",
            related_characteristics=_characteristics(characteristics),
        )


# "**Tiendas:** a, b", "**Servicios** : a, b", "Tiendas: a, b", "Servicios : a, b", "_Servicios:_ a"
# at the start of a line; the list ends at a blank line, a code fence, a bullet or the next label.
_LIST_LINE = re.compile(
    r"^[ \t]*[*_]*(Tiendas|Servicios)[*_]*[ \t]*:[*_]*\s*(.+?)(?=\n\s*\n|\n```|\n\*\*|\n- |\nCantidad|\Z)",
    re.M | re.S,
)

# "Lugar de culto[ N]:" (also bold/italic) followed by a bullet "Tamaño: _Templo_"
_WORSHIP_SIZE = re.compile(
    r"[Ll]ugar(?:es)? de culto(?: \d+)?:[*_]*\s*(?:```\s*)?-?\s*(?:\*\*)?Tama.o:\*\*\s*_([^_]+)_"
)

_PREGENERATED_LISTS = {
    "Tiendas": (PlaceType.SHOP, ("Shops", "Commercial", "Trade")),
    "Servicios": (PlaceType.SERVICE, ("Services", "Essential", "Commerce")),
}


def _split_items(text: str) -> list[str]:
    """Split on commas that are not inside parentheses."""
    items, depth, current = [], 0, ""
    for char in text:
        depth += (char == "(") - (char == ")")
        if char == "," and depth <= 0:
            items.append(current)
            current = ""
        else:
            current += char
    return [*items, current]


def _is_placeholder(name: str) -> bool:
    """ "Ninguno" or a dice instruction ("Tienda de magia (tira 1d6): 1: armadura") is no place."""
    return name.lower() in ("ninguno", "ninguna") or bool(
        re.search(r"\btira\b|\d+(?:-\d+)?:", name)
    )


def _clean_item(text: str) -> str:
    """Drop the quantity prefix ("2 posadas" -> "posadas") and capitalize the first letter."""
    name = re.sub(r"^\d+\s+", "", text.strip())
    return name[:1].upper() + name[1:]


class LoreBuilder:
    """Builds narrative lore for places, in English and Spanish from one dice roll.

    ``lore_templates`` (English) and ``lore_templates_es`` have the same shape: the template
    at the same index says the same thing in both languages. The Spanish ones never use the
    place name in an agreement slot ("{name}" can be masculine, feminine or plural), so they
    work for every place: the name goes between quotes and is referred to as "este lugar".
    """

    def __init__(self, seed: int | None = None):
        self.rng = random.Random(seed)
        self.lore_templates = {
            PlaceType.SHOP: [
                "{name} has long been a cornerstone of commerce in the enclave. Merchants from distant lands seek it out for its renowned quality and fair dealings.",
                "The {name} stands as a testament to craftsmanship and trade. Stories echo within its walls of deals struck and fortunes made.",
                "Travelers know the {name} as a trusted waypoint. It has weathered many seasons and economic shifts.",
            ],
            PlaceType.SERVICE: [
                "The {name} serves as a vital institution in the enclave, offering essential support to residents and visitors alike.",
                "Many have relied upon the {name} in their time of need. Its reputation extends far beyond the enclave's borders.",
                "The {name} operates as a nexus of activity, where stories intersect and fortunes are determined.",
            ],
            PlaceType.WORSHIP: [
                "The {name} stands as a spiritual anchor for the community. Believers gather here to find solace and connection.",
                "Sacred ground, the {name} has been a place of faith and contemplation for generations.",
                "The {name} houses the collective beliefs and hopes of the enclave's people.",
            ],
            PlaceType.LOCATION: [
                "The {name} exists as a defining feature of the enclave, shaping its character and culture.",
                "Locals and travelers alike recognize the {name} as a critical landmark in the settlement's geography.",
                "The {name} holds significance both practical and symbolic for those who inhabit the enclave.",
            ],
            PlaceType.DISTRICT: [
                "The {name} district represents a distinct character within the enclave, with its own culture and traditions.",
                "The {name} thrives as its own micro-community, though bound to the larger settlement.",
            ],
            PlaceType.FORTIFICATION: [
                "The {name} stands as a bulwark against threats, both real and imagined.",
                "Built with purpose and reinforced by necessity, the {name} represents the enclave's commitment to survival.",
            ],
        }
        self.lore_templates_es = {
            PlaceType.SHOP: [
                "{The} es desde hace mucho un pilar del comercio del enclave. Mercaderes de tierras lejanas acuden a {it} por su fama de calidad y trato justo.",
                "{The} da testimonio del buen oficio y del comercio. Entre sus muros resuenan historias de tratos cerrados y fortunas hechas.",
                "Los viajeros conocen {the} como un punto de parada de confianza. Ha resistido muchas estaciones y vaivenes económicos.",
            ],
            PlaceType.SERVICE: [
                "{The} es una institución vital del enclave y ofrece apoyo esencial a residentes y visitantes por igual.",
                "Muchos han recurrido {a_the} en sus horas de necesidad. Su fama se extiende mucho más allá de las fronteras del enclave.",
                "{The} funciona como un nudo de actividad, donde se cruzan las historias y se decide la fortuna de la gente.",
            ],
            PlaceType.WORSHIP: [
                "{The} es el ancla espiritual de la comunidad. Los creyentes se reúnen aquí en busca de consuelo y comunión.",
                "Tierra sagrada, {the} lleva generaciones siendo un lugar de fe y contemplación.",
                "{The} guarda las creencias y las esperanzas colectivas de la gente del enclave.",
            ],
            PlaceType.LOCATION: [
                "{The} es un rasgo definitorio del enclave y moldea su carácter y su cultura.",
                "Lugareños y viajeros reconocen {the} como un hito fundamental en la geografía del asentamiento.",
                "{The} tiene un significado a la vez práctico y simbólico para quienes habitan el enclave.",
            ],
            PlaceType.DISTRICT: [
                "El distrito de {name} tiene un carácter propio dentro del enclave, con su propia cultura y sus tradiciones.",
                "El distrito de {name} prospera como una microcomunidad propia, aunque unida al asentamiento principal.",
            ],
            PlaceType.FORTIFICATION: [
                "Contra las amenazas, reales e imaginarias, la fortificación de {name} se alza como un baluarte.",
                "Construida con un propósito y reforzada por la necesidad, la fortificación de {name} representa el empeño del enclave por sobrevivir.",
            ],
        }

    def generate_lore(self, place: Place) -> LocalizedText:
        """Generate narrative lore for a place, in both languages"""
        kind = place.place_type if place.place_type in self.lore_templates else PlaceType.LOCATION
        # One roll, the same template index in both languages
        index = self.rng.randrange(len(self.lore_templates[kind]))

        lore_en = self.lore_templates[kind][index].replace("{name}", place.name.en)
        lore_es = _fill_es(self.lore_templates_es[kind][index], place)

        # Add related characteristics
        if place.related_characteristics:
            lore_en += f" Its essence is tied to {', '.join(place.related_characteristics.en)}."
            closing = PLACE_CLOSINGS_ES.get(tuple(place.related_characteristics.en))
            if closing is None:
                ties = join_es([lower_first(c) for c in place.related_characteristics.es])
                closing = f"Su esencia está ligada a {ties}."
            lore_es += f" {closing}"

        return LocalizedText(en=lore_en, es=lore_es)

    def enrich_places_with_lore(self, places: list[Place]) -> list[Place]:
        """Add lore to all places"""
        for place in places:
            place.lore = self.generate_lore(place)
        return places


def _inline_name_es(name: str) -> str:
    """A name inside a sentence: "Mercenarios: escribas" reads "«Mercenarios (escribas)»"."""
    head, sep, rest = name.partition(": ")
    return f"«{head} ({rest})»" if sep else f"«{name}»"


def _forms_es(place: Place) -> dict[str, str]:
    """The words of the Spanish templates for ``place``, agreeing with its article.

    A known place is a singular noun phrase ("la panadería"): ``The`` starts a sentence,
    ``the`` follows a verb, ``de_the`` and ``a_the`` contract with "el" ("del", "al"), and
    ``it`` / ``lo`` are the pronouns. An unknown place falls back to its quoted name, which
    stays grammatical in the same slots ("este lugar" for the pronoun).
    """
    quoted = _inline_name_es(place.name.es)
    phrase = PLACE_PHRASES_ES.get(place.name.en)
    if phrase is None:
        return {
            "name": quoted,
            "The": quoted,
            "the": quoted,
            "de_the": f"de {quoted}",
            "a_the": f"a {quoted}",
            "it": "este lugar",
        }
    masculine = phrase.startswith("el ")
    return {
        "name": quoted,
        "The": phrase[:1].upper() + phrase[1:],
        "the": phrase,
        "de_the": ("del " + phrase[3:]) if masculine else f"de {phrase}",
        "a_the": ("al " + phrase[3:]) if masculine else f"a {phrase}",
        "it": "él" if masculine else "ella",
    }


def _fill_es(template: str, place: Place) -> str:
    """Fill a Spanish template in one pass, so a name cannot contain a placeholder."""
    forms = _forms_es(place)
    return re.sub(r"\{(\w+)\}", lambda m: forms.get(m.group(1), m.group(0)), template)


class LoreLibrary:
    """Main orchestrator for building enclave lore"""

    def __init__(self, analysis_path: str, enclaves_path: str, seed: int | None = None):
        self.analysis_extractor = EnclaveAnalysisExtractor(analysis_path)
        self.enclaves_extractor = EnclavesMarkdownExtractor(enclaves_path)
        self.lore_builder = LoreBuilder(seed=seed)
        self.all_places: list[Place] = []

    def build(self) -> list[Place]:
        """Build lore from both sources"""
        logger.info("Extracting places from ENCLAVE_ANALYSIS.md...")
        self.all_places.extend(self.analysis_extractor.extract_places_from_analysis())

        logger.info(f"Extracted {len(self.analysis_extractor.places)} places from analysis")

        logger.info("\nExtracting places from enclaves.md...")
        self.all_places.extend(self.enclaves_extractor.extract_pregenerated_places())

        logger.info(f"Extracted {len(self.enclaves_extractor.places)} places from enclaves")

        # Remove duplicates: a place is its canonical English name, whatever the language
        # or the number it was written in ("Baker", "Panadero")
        seen = set()
        unique_places = []
        for place in self.all_places:
            if place.key not in seen:
                seen.add(place.key)
                unique_places.append(place)

        self.all_places = unique_places

        logger.info(f"\nTotal unique places: {len(self.all_places)}")

        # Generate lore
        logger.info("\nGenerating lore for all places...")
        self.all_places = self.lore_builder.enrich_places_with_lore(self.all_places)

        return self.all_places

    def find(self, query: str) -> list[Place]:
        """Places whose name (either language) contains ``query``, ignoring case and accents."""
        wanted = normalize(query)
        return [
            p
            for p in self.all_places
            if wanted in normalize(p.name.en) or wanted in normalize(p.name.es)
        ]

    def get(self, name: str) -> Place | None:
        """The place called ``name`` in either language, ignoring case and accents."""
        wanted = normalize(name)
        for place in self.all_places:
            if wanted in (normalize(place.name.en), normalize(place.name.es)):
                return place
        return None

    def export_json(self, output_path: str) -> None:
        """Export lore as JSON: every text field is an ``{"en", "es"}`` object"""
        data = {
            "metadata": {
                "total_places": len(self.all_places),
                "source_files": ["ENCLAVE_ANALYSIS.md", "enclaves.md"],
            },
            "places": [place_to_dict(place) for place in self.all_places],
        }

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        logger.info(f"\nLore exported to: {output_path}")

    def export_markdown(self, output_path: str) -> None:
        """Export lore as Markdown, each place in English and in Spanish"""
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("# Enclave Places Lore / Lore de los lugares de enclave\n\n")
            f.write("Generated from ENCLAVE_ANALYSIS.md and enclaves.md / ")
            f.write("Generado a partir de ENCLAVE_ANALYSIS.md y enclaves.md\n\n")

            # Group by place type
            by_type: dict[str, list[Place]] = {}
            for place in self.all_places:
                place_type = place.place_type.value
                if place_type not in by_type:
                    by_type[place_type] = []
                by_type[place_type].append(place)

            # Write organized lore
            for place_type, places in sorted(by_type.items()):
                f.write(f"## {place_type.title()} / {PLACE_TYPE_NAMES_ES[place_type]}\n\n")

                for place in sorted(places, key=lambda p: p.name.en):
                    f.write(f"### {place.name.en} / {place.name.es}\n\n")
                    f.write(f"**Type / Tipo:** {place.place_type.value} / ")
                    f.write(f"{PLACE_TYPE_NAMES_ES[place.place_type.value].lower()}\n")
                    f.write(f"**Description:** {place.description.en}\n")
                    f.write(f"**Descripción:** {place.description.es}\n")
                    f.write(f"**Enclave Context:** {place.enclave_type}\n")

                    if place.related_characteristics:
                        f.write(
                            f"**Characteristics:** {', '.join(place.related_characteristics.en)}\n"
                        )
                        f.write(
                            f"**Características:** {', '.join(place.related_characteristics.es)}\n"
                        )

                    f.write(f"\n**Lore (English):**\n\n{place.lore.en}\n\n")
                    f.write(f"**Lore (español):**\n\n{place.lore.es}\n\n")
                    f.write("---\n\n")

        logger.info(f"Markdown lore exported to: {output_path}")

    def summary(self, language: Language | None = None) -> str:
        """Return a text summary of the generated lore (``None``: both languages)"""
        if language is None:
            return "\n".join(f"{language_heading(lang)}\n{self.summary(lang)}" for lang in Language)
        es = language is Language.ES
        lines = [
            "",
            "=" * 60,
            "RESUMEN DEL LORE DE ENCLAVES" if es else "ENCLAVE LORE SUMMARY",
            "=" * 60,
            f"\n{'Lugares totales' if es else 'Total Places'}: {len(self.all_places)}\n",
        ]

        # Group by type
        by_type: dict[str, int] = {}
        for place in self.all_places:
            place_type = place.place_type.value
            by_type[place_type] = by_type.get(place_type, 0) + 1

        lines.append("Lugares por tipo:" if es else "Places by Type:")
        for place_type, count in sorted(by_type.items()):
            shown = PLACE_TYPE_NAMES_ES[place_type] if es else place_type.title()
            lines.append(f"  {shown}: {count}")

        lines.append("\n5 primeros lugares con lore:" if es else "\nTop 5 Places with Lore:")
        for i, place in enumerate(self.all_places[:5], 1):
            lines.append(f"\n{i}. {place.name.get(language)} ({place.place_type.value})")
            lines.append(f"   {place.lore.get(language)[:100]}...")
        return "\n".join(lines)


def place_to_dict(place: Place, *, with_lore: bool = True) -> dict[str, object]:
    """JSON view of a place: name, description, characteristics and lore in both languages."""
    data: dict[str, object] = {
        "name": {"en": place.name.en, "es": place.name.es},
        "type": place.place_type.value,
        "description": {"en": place.description.en, "es": place.description.es},
        "enclave_type": place.enclave_type,
        "characteristics": {
            "en": place.related_characteristics.en,
            "es": place.related_characteristics.es,
        },
    }
    if with_lore:
        data["lore"] = {"en": place.lore.en, "es": place.lore.es}
    return data
