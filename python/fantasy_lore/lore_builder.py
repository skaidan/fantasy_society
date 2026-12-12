"""
Enclave Lore Builder
Generates narrative lore from places and locations in enclaves based on
enclaves.md and ENCLAVE_ANALYSIS.md
"""

import json
import logging
import random
import re
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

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

    name: str
    place_type: PlaceType
    description: str
    enclave_type: str
    related_characteristics: list[str]
    lore: str = ""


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
                places.append(
                    Place(
                        name=name,
                        place_type=place_type,
                        description=description.replace("{name}", name.lower()),
                        enclave_type="general",
                        related_characteristics=list(characteristics),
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
        return Place(
            name=name,
            place_type=place_type,
            description="A place found in the pregenerated enclaves",
            enclave_type="pregenerated",
            related_characteristics=list(characteristics),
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


def dedup_key(name: str) -> str:
    """Case-insensitive key that also folds a plural first word ("Bazares" -> "bazar").

    Simple Spanish rules: ``-es`` after r/l/n/d/z/j drops "es", ``-s`` after a vowel drops
    "s" (so "fabricantes" -> "fabricante", "posadas" -> "posada").
    """
    first, _, rest = name.lower().partition(" ")
    if len(first) > 3:
        if first.endswith("es") and first[-3] in "rlndzj":
            first = first[:-2]
        elif first.endswith("s") and first[-2] in "aeiou":
            first = first[:-1]
    return f"{first} {rest}".strip()


class LoreBuilder:
    """Builds narrative lore for places"""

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

    def generate_lore(self, place: Place) -> str:
        """Generate narrative lore for a place"""
        templates = self.lore_templates.get(
            place.place_type, self.lore_templates[PlaceType.LOCATION]
        )
        template = self.rng.choice(templates)

        lore = template.replace("{name}", place.name)

        # Add related characteristics
        if place.related_characteristics:
            characteristics_str = ", ".join(place.related_characteristics)
            lore += f" Its essence is tied to {characteristics_str}."

        return lore

    def enrich_places_with_lore(self, places: list[Place]) -> list[Place]:
        """Add lore to all places"""
        for place in places:
            place.lore = self.generate_lore(place)
        return places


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

        # Remove duplicates by name
        seen = set()
        unique_places = []
        for place in self.all_places:
            key = dedup_key(place.name)
            if key not in seen:
                seen.add(key)
                unique_places.append(place)

        self.all_places = unique_places

        logger.info(f"\nTotal unique places: {len(self.all_places)}")

        # Generate lore
        logger.info("\nGenerating lore for all places...")
        self.all_places = self.lore_builder.enrich_places_with_lore(self.all_places)

        return self.all_places

    def export_json(self, output_path: str) -> None:
        """Export lore as JSON"""
        data = {
            "metadata": {
                "total_places": len(self.all_places),
                "source_files": ["ENCLAVE_ANALYSIS.md", "enclaves.md"],
            },
            "places": [
                {
                    "name": place.name,
                    "type": place.place_type.value,
                    "description": place.description,
                    "enclave_type": place.enclave_type,
                    "characteristics": place.related_characteristics,
                    "lore": place.lore,
                }
                for place in self.all_places
            ],
        }

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

        logger.info(f"\nLore exported to: {output_path}")

    def export_markdown(self, output_path: str) -> None:
        """Export lore as Markdown"""
        with open(output_path, "w", encoding="utf-8") as f:
            f.write("# Enclave Places Lore\n\n")
            f.write("Generated from ENCLAVE_ANALYSIS.md and enclaves.md\n\n")

            # Group by place type
            by_type: dict[str, list[Place]] = {}
            for place in self.all_places:
                place_type = place.place_type.value
                if place_type not in by_type:
                    by_type[place_type] = []
                by_type[place_type].append(place)

            # Write organized lore
            for place_type, places in sorted(by_type.items()):
                f.write(f"## {place_type.title()}\n\n")

                for place in sorted(places, key=lambda p: p.name):
                    f.write(f"### {place.name}\n\n")
                    f.write(f"**Type:** {place.place_type.value}\n")
                    f.write(f"**Description:** {place.description}\n")
                    f.write(f"**Enclave Context:** {place.enclave_type}\n")

                    if place.related_characteristics:
                        f.write(
                            f"**Characteristics:** {', '.join(place.related_characteristics)}\n"
                        )

                    f.write(f"\n**Lore:**\n\n{place.lore}\n\n")
                    f.write("---\n\n")

        logger.info(f"Markdown lore exported to: {output_path}")

    def summary(self) -> str:
        """Return a text summary of the generated lore"""
        lines = [
            "",
            "=" * 60,
            "ENCLAVE LORE SUMMARY",
            "=" * 60,
            f"\nTotal Places: {len(self.all_places)}\n",
        ]

        # Group by type
        by_type: dict[str, int] = {}
        for place in self.all_places:
            place_type = place.place_type.value
            by_type[place_type] = by_type.get(place_type, 0) + 1

        lines.append("Places by Type:")
        for place_type, count in sorted(by_type.items()):
            lines.append(f"  {place_type.title()}: {count}")

        lines.append("\nTop 5 Places with Lore:")
        for i, place in enumerate(self.all_places[:5], 1):
            lines.append(f"\n{i}. {place.name} ({place.place_type.value})")
            lines.append(f"   {place.lore[:100]}...")
        return "\n".join(lines)
