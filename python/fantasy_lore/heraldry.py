"""A coat of arms in words: a blazon in English or Spanish from the plain terms of the sheet.

``azure, a drakkar or`` / ``de azur, un drakkar de oro``. The terms are Azgaar's (``world_sheet.Arms``);
the words for them are in ``heraldry_tables`` and ``heraldry_charges``. A term without words (a
charge, an ordinary, a line, a division) is left out, never shown as it came; without a readable
field, or when nothing is left of what the arms had besides the field, there is no blazon and
the arms are not told in that language. Nothing here draws dice.
"""

import re
from dataclasses import dataclass

from .heraldry_charges import CHARGES, TONIC_A
from .heraldry_tables import (
    DIVISIONS,
    LINES,
    NUMBERS_EN,
    NUMBERS_ES,
    ORDINARIES,
    PATTERN_SIZES,
    PATTERNS,
    TINCTURES,
)
from .i18n import Language
from .world_sheet import Arms, ArmsCharge, ArmsPart

_BRACE = re.compile(r"\{([^}]*)\}")
_VOWELS = "aeiouáéíóú"
_ACCENT_OFF = str.maketrans("áéíóú", "aeiou")


def plural_en(word: str) -> str:
    """The plural of an English noun of heraldry (the irregular ones are written in the table)."""
    if word.endswith(("s", "x", "z", "ch", "sh")):
        return word + "es"
    if word.endswith("y") and word[-2:-1] not in ("a", "e", "i", "o", "u"):
        return word[:-1] + "ies"
    return word + "s"


def plural_es(word: str) -> str:
    """The plural of a Spanish noun or adjective (the irregular ones are written in the table)."""
    if word.endswith("z"):
        return word[:-1] + "ces"
    if word[-1] in _VOWELS:
        return word + ("es" if word[-1] in "íú" else "s")
    if word.endswith(("ón", "án", "én", "ín", "ún", "ás", "és", "ís", "ós", "ús")):
        return word[:-2] + word[-2].translate(_ACCENT_OFF) + word[-1] + "es"
    return word + "es"


@dataclass(frozen=True)
class Noun:
    """A charge or a noun phrase in one language: its singular and plural forms, and (Spanish)
    its gender and whether it takes ``un`` as a feminine word that starts with a tonic ``a``."""

    singular: str
    plural: str
    gender: str = "m"
    tonic: bool = False


def _noun(text: str, *, es: bool, gender: str | None) -> Noun | None:
    match = _BRACE.search(text)
    if match is None:
        return None
    head, _, plural_head = match.group(1).partition("/")
    plural_head = plural_head or (plural_es(head) if es else plural_en(head))
    before, after = text[: match.start()], text[match.end() :]
    singular = (before + head + after).replace("*", "")
    words = [plural_es(w[1:]) if w.startswith("*") else w for w in after.split(" ")]
    plural = before + plural_head + " ".join(words)
    letter = gender or ("f" if head.endswith("a") else "m")
    return Noun(singular, plural, letter, es and letter == "f" and head in TONIC_A)


def _load() -> dict[str, dict[Language, Noun | None]]:
    table: dict[str, dict[Language, Noun | None]] = {}
    for line in CHARGES.strip().splitlines():
        if not line.strip() or line.startswith("#"):
            continue
        key, _, rest = line.partition("=")
        parts = [p.strip() for p in rest.split(";")]
        en, es = parts[0], parts[1]
        gender = parts[2] if len(parts) > 2 else None
        table[key.strip()] = {
            Language.EN: _noun(en, es=False, gender=None),
            Language.ES: _noun(es, es=True, gender=gender) if es != "-" else None,
        }
    return table


_CHARGES = _load()


def charge_noun(key: str, language: Language) -> Noun | None:
    """The words for a charge of Azgaar (any ``inescutcheon...`` is an escutcheon)."""
    if key.startswith("inescutcheon"):
        if language is Language.EN:
            return Noun("inescutcheon", "inescutcheons")
        return Noun("escusón", "escusones")
    entry = _CHARGES.get(key)
    return None if entry is None else entry[language]


def _article_en(phrase: str) -> str:
    first = phrase.split(" ")[0].lower()
    vowel = first[:1] in "aeiou" and not first.startswith(("uni", "use", "usu", "eu"))
    return "an" if vowel or first.startswith(("hour", "heir")) else "a"


def _article_es(noun: Noun) -> str:
    return "una" if noun.gender == "f" and not noun.tonic else "un"


def _split_pattern(tincture: str) -> list[str] | None:
    """``["chequy", "or", "purpure"]`` of ``chequy-or-purpure-small``; ``None`` for a bad one."""
    parts = tincture.split("-")
    if len(parts) > 3 and parts[-1] in PATTERN_SIZES:
        parts = parts[:-1]
    return parts if len(parts) == 3 else None


def _tincture_word(key: str, language: Language) -> str | None:
    pair = TINCTURES.get(key)
    return None if pair is None else pair[0 if language is Language.EN else 1]


def tincture_phrase(tincture: str, language: Language) -> str | None:
    """A tincture or a pattern as it follows a noun: ``or`` / ``de oro``; ``None`` when a word
    of it is not known."""
    en = language is Language.EN
    plain = _tincture_word(tincture, language)
    if plain is not None:
        return plain if en else f"de {plain}"
    parts = _split_pattern(tincture)
    if parts is None:
        return None
    first, second = _tincture_word(parts[1], language), _tincture_word(parts[2], language)
    if first is None or second is None:
        return None
    if parts[0].startswith("semy_of_"):
        noun = charge_noun(parts[0][len("semy_of_") :], language)
        if noun is None:
            return None
        if en:
            return f"{first} semy of {noun.plural} {second}"
        return f"de {first} sembrado de {noun.plural} de {second}"
    word = PATTERNS.get(parts[0])
    pattern = None if word is None else word[0 if en else 1]
    if pattern is None:
        return None
    return f"{pattern} {first} and {second}" if en else f"{pattern} de {first} y {second}"


def _line(line: str | None, language: Language, gender: str = "m") -> str:
    """The words of a line (``wavy`` / ``ondado``), empty for a straight or unknown one."""
    pair = LINES.get(line or "straight")
    if pair is None:
        return ""
    if language is Language.EN:
        return pair[0]
    word = pair[1]
    return word[:-1] + "a" if gender == "f" and word.endswith("o") else word


def _join(*words: str) -> str:
    return " ".join(w for w in words if w)


def _field(arms: Arms, language: Language) -> str | None:
    """The field alone, or the field and its division."""
    first = tincture_phrase(arms.field, language)
    if first is None:
        return None
    division = arms.division
    names = None if division is None else DIVISIONS.get(division.kind)
    second = None if division is None else tincture_phrase(division.tincture, language)
    if division is None or names is None or second is None:
        return first
    en = language is Language.EN
    word = _join(names[0 if en else 1], _line(division.line, language))
    plain_first, plain_second = (
        _tincture_word(arms.field, language),
        _tincture_word(division.tincture, language),
    )
    if plain_first is not None and plain_second is not None:
        return (
            f"{word} {plain_first} and {plain_second}"
            if en
            else f"{word} de {plain_first} y {plain_second}"
        )
    return f"{word}, {first}, and {second}" if en else f"{word}, {first}, y {second}"


def _ordinary(part: ArmsPart, language: Language) -> str | None:
    names = ORDINARIES.get(part.kind)
    tincture = tincture_phrase(part.tincture, language)
    if names is None or tincture is None:
        return None
    if language is Language.EN:
        return _join(_article_en(names[0]), names[0], _line(part.line, language), tincture)
    gender = names[2]
    noun = Noun(names[1], names[1], gender, names[1].split(" ")[0] in TONIC_A)
    # the line agrees with the first word (the ordinary); a pair of piles is masculine
    return _join(_article_es(noun), names[1], _line(part.line, language, gender), tincture)


def _charge(charge: ArmsCharge, language: Language) -> str | None:
    noun = charge_noun(charge.charge, language)
    tincture = tincture_phrase(charge.tincture, language)
    if noun is None or tincture is None:
        return None
    if language is Language.EN:
        if charge.count == 1:
            return _join(_article_en(noun.singular), noun.singular, tincture)
        return _join(NUMBERS_EN[charge.count], noun.plural, tincture)
    if charge.count == 1:
        return _join(_article_es(noun), noun.singular, tincture)
    return _join(NUMBERS_ES[charge.count], noun.plural, tincture)


def blazon(arms: Arms, language: Language) -> str | None:
    """The coat of arms in words, or ``None`` when it cannot be said in this language."""
    field = _field(arms, language)
    if field is None:
        return None
    ordinaries = [p for p in (_ordinary(o, language) for o in arms.ordinaries) if p]
    charges = [p for p in (_charge(c, language) for c in arms.charges) if p]
    # a plain field when the arms had more would say something false
    said = field != tincture_phrase(arms.field, language) or bool(ordinaries or charges)
    if (arms.division or arms.ordinaries or arms.charges) and not said:
        return None
    return ", ".join([field, *ordinaries, *charges])
