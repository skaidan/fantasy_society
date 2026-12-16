"""The place library: shops, services and places of worship, in English and Spanish.

The library is read from ``enclave_lore.json`` (see ``paths.lore_json``): every place
carries its name, description, characteristics and lore in English and in Spanish, and is
keyed on its canonical English name. ``place_to_dict`` and ``LoreLibrary.export_json`` write
that file; ``place_from_dict`` and ``LoreLibrary.load`` read it back, so loading and
exporting are exact inverses.
"""

import json
import unicodedata
from dataclasses import dataclass, field
from enum import Enum
from pathlib import Path

from .i18n import Language, LocalizedList, LocalizedText, language_heading
from .translations_es import PLACE_TYPE_NAMES_ES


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


class LoreLibrary:
    """The places of the enclaves, loaded from the lore JSON."""

    def __init__(
        self, places: list[Place] | None = None, metadata: dict[str, object] | None = None
    ):
        self.all_places: list[Place] = list(places or [])
        self.metadata: dict[str, object] = dict(metadata or {})

    @classmethod
    def load(cls, path: str | Path) -> "LoreLibrary":
        """Read the library from a lore JSON file (the inverse of ``export_json``)."""
        file = Path(path)
        try:
            data = json.loads(file.read_text(encoding="utf-8"))
            places = [place_from_dict(item) for item in data["places"]]
            metadata = data.get("metadata", {})
        except (KeyError, TypeError, ValueError, AttributeError) as exc:
            raise ValueError(f"{file} is not a valid lore file: {exc!r}") from exc
        return cls(places, metadata)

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
        """Write the library as JSON: every text field is an ``{"en", "es"}`` object."""
        metadata = {**self.metadata, "total_places": len(self.all_places)}
        data = {"metadata": metadata, "places": [place_to_dict(p) for p in self.all_places]}
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)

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


def _localized(value: object, field_name: str) -> dict[str, object]:
    if not isinstance(value, dict) or set(value) != {"en", "es"}:
        raise ValueError(f"{field_name} must be an object with 'en' and 'es'")
    return value


def place_from_dict(data: dict[str, object]) -> Place:
    """The inverse of ``place_to_dict``."""
    name = _localized(data["name"], "name")
    description = _localized(data["description"], "description")
    characteristics = _localized(data["characteristics"], "characteristics")
    lore = _localized(data["lore"], "lore") if "lore" in data else {"en": "", "es": ""}
    return Place(
        name=LocalizedText(str(name["en"]), str(name["es"])),
        place_type=PlaceType(data["type"]),
        description=LocalizedText(str(description["en"]), str(description["es"])),
        enclave_type=str(data["enclave_type"]),
        related_characteristics=LocalizedList(
            [str(x) for x in characteristics["en"]],  # type: ignore[attr-defined]
            [str(x) for x in characteristics["es"]],  # type: ignore[attr-defined]
        ),
        lore=LocalizedText(str(lore["en"]), str(lore["es"])),
    )
