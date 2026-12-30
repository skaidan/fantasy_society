"""Bilingual support: the languages, localized values and the English -> Spanish lookup.

The generators keep working with canonical English data (table labels are identifiers for
code). Only the text meant to be read is produced in both languages: ``translate`` maps an
English string to Spanish through the catalog in ``translations_es``.
"""

import logging
import re
from collections.abc import Iterable, Iterator
from contextlib import contextmanager
from contextvars import ContextVar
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
    """The same text in English and in Spanish.

    The Spanish text is kept contracted (see ``contract_es``): whatever builds it, a name that
    starts with its article never follows "de" or "a" as "de El Club".
    """

    en: str = ""
    es: str = ""

    def __post_init__(self) -> None:
        fixed = contract_es(self.es)
        if fixed != self.es:
            object.__setattr__(self, "es", fixed)

    def get(self, language: Language) -> str:
        return self.en if language is Language.EN else self.es

    def __bool__(self) -> bool:
        return bool(self.en or self.es)


@dataclass(frozen=True)
class LocalizedList:
    """The same list of strings in English and in Spanish."""

    en: list[str] = field(default_factory=list)
    es: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        fixed = [contract_es(item) for item in self.es]
        if fixed != self.es:
            object.__setattr__(self, "es", fixed)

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


def upper_first(text: str) -> str:
    """Uppercase the first letter and leave the rest alone ("the Harbor" -> "The Harbor")."""
    return text[:1].upper() + text[1:]


# The number words the lore writes out. 0 is "no"/"ningún" (the word before a noun that
# is absent); the Spanish "un" is the masculine form.
NUMBERS_EN = {
    0: "no",
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    9: "nine",
}
NUMBERS_ES = {
    0: "ningún",
    1: "un",
    2: "dos",
    3: "tres",
    4: "cuatro",
    5: "cinco",
    6: "seis",
    7: "siete",
    9: "nueve",
}


def a_en(text: str) -> str:
    """ "a"/"an" before ``text`` ("an elderly", "a young", "an 8-year-old")."""
    vowel = text[:1].lower() in "aeiou" or text.startswith(("8", "11-", "18-"))
    return ("an " if vowel else "a ") + text


_ARTICLES_ES = {
    (True, False, "m"): "el",
    (True, False, "f"): "la",
    (True, True, "m"): "los",
    (True, True, "f"): "las",
    (False, False, "m"): "un",
    (False, False, "f"): "una",
}


def article_es(
    gender: str, *, definite: bool = True, plural: bool = False, capital: bool = False
) -> str:
    """Spanish article of a gender ("m"/"f"): el, la, los, las, or un, una (indefinite singular).

    Any gender other than "f" takes the masculine form.
    """
    word = _ARTICLES_ES[(definite, plural, "f" if gender == "f" else "m")]
    return word.capitalize() if capital else word


def with_article_es(preposition: str, name: str) -> str:
    """Spanish "de" or "a" before a name that starts with its article: "del Tintero Verde",
    "de las Máscaras", "al Tintero Verde", "a las Máscaras". A name without an article is kept.

    Only the first word is tested ("Elmira Vieja" has no article), and the article is lowered.
    """
    article, _, rest = name.partition(" ")
    if article.lower() == "el":
        return f"{'del' if preposition == 'de' else 'al'} {rest}"
    if article.lower() in ("la", "las", "los"):
        return f"{preposition} {article.lower()} {rest}"
    return f"{preposition} {name}"


def town_es(preposition: str, name: str) -> str:
    """Spanish preposition before the name of a town (a settlement or a burg of its world).

    The article of a toponym is part of the name: it keeps its capital and is not contracted
    ("de El Paso", "a Las Pe\u00f1as"), as the RAE says. ``with_article_es`` is for every other name.
    """
    return f"{preposition} {name}"


# The town names in reach that start with their article (see ``using_towns``)
_TOWNS: ContextVar[frozenset[str]] = ContextVar("towns", default=frozenset())
_ARTICLED = re.compile(r"(?:El|La|Los|Las) ")


@contextmanager
def using_towns(names: Iterable[str]) -> Iterator[None]:
    """Tell ``contract_es`` which town names the texts built inside the block may hold.

    Added to the names of an outer block. Only a name that starts with its article matters.
    """
    found = frozenset(name for name in names if _ARTICLED.match(name))
    token = _TOWNS.set(_TOWNS.get() | found)
    try:
        yield
    finally:
        _TOWNS.reset(token)


def _starts_town(text: str, start: int, towns: frozenset[str]) -> bool:
    return any(
        text.startswith(town, start) and not text[start + len(town) :][:1].isalnum()
        for town in towns
    )


_UNCONTRACTED = re.compile(r"\b([Dd]e|[Aa]) (El|La|Los|Las) (?=\S)")


def contract_es(text: str) -> str:
    """Spanish text where "de" or "a" is followed by a capital article of a name: "de El Club"
    becomes "del Club", "a Las Máscaras" becomes "a las Máscaras".

    For the hand-written sentences that put a name after a plain "de" or "a". The marks of the
    texts (``<fac_de>`` and the like) already come contracted from ``with_article_es``.

    A town name is left alone ("de El Paso", see ``town_es``). The text alone cannot tell a town
    from a faction, so the caller says which towns it may meet with ``using_towns``: the
    settlement and the burgs of its world. A match is skipped when one of those names starts at
    the article. No marker is written in the text, so none can leak into an output. Texts that may
    hold a town name must be built inside such a block, or the net contracts it.
    """
    towns = _TOWNS.get()

    def fix(m: re.Match[str]) -> str:
        if towns and _starts_town(m.string, m.start(2), towns):
            return m.group(0)
        fixed = with_article_es(m.group(1).lower(), f"{m.group(2)} x")[:-1]
        return fixed[0].upper() + fixed[1:] if m.group(1)[0].isupper() else fixed

    return _UNCONTRACTED.sub(fix, text)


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


def join_list(items: list[str], language: Language) -> str:
    """``join_en`` or ``join_es`` by language."""
    return join_en(items) if language is Language.EN else join_es(items)


def join_or(items: list[str], language: Language) -> str:
    """ "a, b or c" / "a, b ni c" (the English "or" and the Spanish "ni" of a negation)."""
    if len(items) == 1:
        return items[0]
    word = "or" if language is Language.EN else "ni"
    return f"{', '.join(items[:-1])} {word} {items[-1]}"


HEADINGS = {Language.EN: "ENGLISH", Language.ES: "ESPAÑOL"}


def language_heading(language: Language) -> str:
    """A rule that tells which language the text below it is written in."""
    return f"{'=' * 20} {HEADINGS[language]} {'=' * 20}"


def both_languages(en: str, es: str) -> str:
    """English text followed by the Spanish one, each under its own heading."""
    return f"{language_heading(Language.EN)}\n{en}\n\n{language_heading(Language.ES)}\n{es}"
