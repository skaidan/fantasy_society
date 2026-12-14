"""Bilingual support: the languages, localized values and the English -> Spanish lookup.

The generators keep working with canonical English data (table labels are identifiers for
code). Only the text meant to be read is produced in both languages: ``translate`` maps an
English string to Spanish through the catalog in ``translations_es``.
"""

import logging
import re
from dataclasses import dataclass, field
from enum import Enum
from typing import TYPE_CHECKING

from .translations_es import CATALOG, CONTEXTUAL

if TYPE_CHECKING:  # models imports this module for LocalizedText
    from .models import District, Entry

logger = logging.getLogger(__name__)


class Language(Enum):
    """Languages the lore is written in."""

    EN = "en"
    ES = "es"


LANGUAGES = tuple(Language)


@dataclass(frozen=True)
class LocalizedText:
    """The same text in English and in Spanish."""

    en: str = ""
    es: str = ""

    def get(self, language: Language) -> str:
        return self.en if language is Language.EN else self.es

    def __bool__(self) -> bool:
        return bool(self.en or self.es)


@dataclass(frozen=True)
class LocalizedList:
    """The same list of strings in English and in Spanish."""

    en: list[str] = field(default_factory=list)
    es: list[str] = field(default_factory=list)

    def get(self, language: Language) -> list[str]:
        return self.en if language is Language.EN else self.es

    def __bool__(self) -> bool:
        return bool(self.en or self.es)


def translate(text: str, language: Language, context: str | None = None) -> str:
    """Return ``text`` in ``language``.

    English is returned as is. For Spanish the canonical English string is looked up in the
    catalog; ``context`` (usually the name of the field the value belongs to) selects a
    different form when one English word needs two Spanish ones ("Good" condition vs.
    "Good" morale). A missing key logs a warning and returns the original text.
    """
    if language is Language.EN or not text:
        return text
    if context is not None:
        hit = CONTEXTUAL.get((text, context))
        if hit is not None:
            return hit
    hit = CATALOG.get(text)
    if hit is None:
        logger.warning("missing translation (es) for %r (context %r)", text, context)
        return text
    return hit


def entry_text(
    entry: "Entry", language: Language, context: str | None = None, *, style: str = "dash"
) -> str:
    """The displayed text of a table result: ``label - description`` or ``label (description)``.

    The English text is always the ``str(entry)`` the lore has always shown.
    """
    if language is Language.EN:
        return str(entry)
    label = translate(entry.label, language, context)
    if not entry.description:
        return label
    description = translate(
        entry.description, language, f"{context}_description" if context else None
    )
    if not label:
        return description
    return f"{label} ({description})" if style == "paren" else f"{label} - {description}"


def district_name(district: "District", language: Language) -> str:
    """Name of a district: rolled ones are translated, the names of a map never are."""
    if district.id is not None:
        return district.name
    return translate(district.name, language, "district")


def translate_all(items: list[str], language: Language, context: str | None = None) -> list[str]:
    return [translate(item, language, context) for item in items]


def translate_adversity(adversity: str, language: Language) -> str:
    """Translate the ``"Incursion - External attack (Severe)"`` strings of a village.

    The result is "Incursión - Ataque externo (gravedad severa)".
    """
    if language is Language.EN:
        return adversity
    kind, _, rest = adversity.rpartition(" (")
    severity = translate(rest.removesuffix(")"), language, "adversity_severity").lower()
    label, sep, description = kind.partition(" - ")
    text = translate(label, language, "adversity_kind")
    if sep:
        text += f" - {translate(description, language, 'adversity_kind_description')}"
    return f"{text} (gravedad {severity})"


def lower_first(text: str) -> str:
    """Lowercase the first letter ("Tienda de magia" -> "tienda de magia")."""
    return text[:1].lower() + text[1:]


def _needs_e(word: str) -> bool:
    """Spanish "y" becomes "e" before a word that starts with the sound /i/."""
    word = word.lower().lstrip("¿¡«(\"'")
    if word.startswith("hi"):
        return word[2:3] not in ("a", "e", "o", "u", "")
    return word.startswith("i") and word[1:2] not in ("a", "e", "o", "u")


def euphony_es(text: str) -> str:
    """Spanish "y" written "e" before the sound i-: "Davor e Ingrel". For names put in a text."""
    return re.sub(r"\by (?=(\w+))", lambda m: "e " if _needs_e(m.group(1)) else m.group(0), text)


def join_es(items: list[str]) -> str:
    """Join items as a sentence list: "a, b y c" (with "e" before a word starting in i-)."""
    if len(items) <= 1:
        return "".join(items)
    conjunction = "e" if _needs_e(items[-1]) else "y"
    return f"{', '.join(items[:-1])} {conjunction} {items[-1]}"


def join_en(items: list[str]) -> str:
    """Join items as a sentence list: "a, b and c"."""
    if len(items) <= 1:
        return "".join(items)
    return f"{', '.join(items[:-1])} and {items[-1]}"


HEADINGS = {Language.EN: "ENGLISH", Language.ES: "ESPAÑOL"}


def language_heading(language: Language) -> str:
    """A rule that tells which language the text below it is written in."""
    return f"{'=' * 20} {HEADINGS[language]} {'=' * 20}"


def both_languages(en: str, es: str) -> str:
    """English text followed by the Spanish one, each under its own heading."""
    return f"{language_heading(Language.EN)}\n{en}\n\n{language_heading(Language.ES)}\n{es}"
