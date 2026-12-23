"""Spanish agreement with the name of a faction (content versions 15 and 16).

A faction has a Spanish gender and number, as a person has a gender, and they come from its
name: the article that opens it ("El Libro Gris" is masculine singular, "La Puerta Roja"
feminine singular, "Los Cascos Amortiguados" masculine plural, "Las Lanzas Libres" feminine
plural). The few names with no article are read by their words: "Cascos y Cuernos" and "Tam y los
Suyos" are plural (they hold a ``y``), "Doble o Nada" is singular, and all three are masculine; a
feminine noun that takes ``El`` before a stressed a ("El Arca de Hierro") is feminine. The grammar
is not stored: it is read from the name, so a faction written by hand has one too and the data and
the JSON of the settlement are exactly what they were.

Versions 14 and earlier read every faction as masculine and singular, and their texts stay as they
were written. From version 15 a text that names a faction, or that says something about it, is
read through ``AGREEMENT_15`` (``agreement_texts_15``): the text as it was written is the key and
the value is the same text with the words that depend on the faction marked. The tables hold no
new option; no list changes length or order, so no draw moves.

Version 16 finishes the faction paragraph and the lines of the game master. Every sentence of them
whose subject or referent is the faction agrees with its name too, not with the kind: the strengths
("Tienen su peso en el lugar"), the goals ("No ocultan que quieren ..."), the members ("Cuentan con
...") and the pronouns ("Es fácil no reparar en ellas"), and the lines of a hidden faction ("Los
Hermanos de la Mano Vacía (ocultos: ...), dirigidos por ..."). ``AGREEMENT_16`` (``agreement_texts_16``)
maps the text that version 15 gives to the marked text of version 16; a sentence that names the kind
("una liga de cazarratas") keeps the kind's own agreement within that phrase.

The marks of a Spanish text::

    <f:ha|han>                     one word, by the number of the faction ("ha" or "han")
    <f:lo|la|los|las>              by gender and number: masculine singular, feminine singular,
                                   masculine plural, feminine plural
    <a+b:del otro|de la otra>      by the gender of two factions together (masculine unless both
                                   are feminine); the number is not asked, two are always two
    <f=1:lo|la|los|las>            the same, when the text as it was written used the second form
                                   (the key of the table is the text with each mark read that way)

The name before the colon is the slot of the faction in that family of texts: ``a`` and ``b``
for the ends of a relation, ``f`` and ``g`` for the factions of a rumour, ``me`` and ``you`` for
the two sides of a tie, ``f`` for the faction a goal, a method or a paragraph is about. A mark
whose slot is not a faction in the text is read as it was written. The English texts need none.
"""

import re
from collections.abc import Mapping

from . import agreement_texts_15 as texts
from . import agreement_texts_16 as texts16
from .content import current

AGREEMENT_FROM = 15
AGREEMENT_FROM_16 = 16

# "ms", "fs", "mp", "fp": gender and number, in the order of the four forms of a mark
GRAMMARS = ("ms", "fs", "mp", "fp")
_ARTICLES = {"el": "ms", "la": "fs", "los": "mp", "las": "fp"}
# Nouns that are feminine and take "el" because they start with a stressed a
_FEMININE_AFTER_EL = frozenset(
    {
        "agua",
        "águila",
        "ala",
        "alma",
        "ancla",
        "arca",
        "arma",
        "asa",
        "aula",
        "ave",
        "hacha",
        "hada",
    }
)
MARK = re.compile(r"<([a-z_]+(?:\+[a-z_]+)?)(?:=(\d))?:([^<>]*)>")


def grammar(name: str) -> str:
    """The gender and number of a faction from its Spanish name: ``ms``, ``fs``, ``mp`` or ``fp``."""
    words = name.split()
    if not words:
        return "ms"
    article = _ARTICLES.get(words[0].lower())
    if article is None:
        return "mp" if " y " in f" {name} " else "ms"
    if article == "ms" and len(words) > 1 and words[1].lower() in _FEMININE_AFTER_EL:
        return "fs"
    return article


def _form(forms: list[str], kind: str) -> str:
    """The form of a mark for a grammar (or, for two forms, a number)."""
    if len(forms) >= 4:
        return forms[GRAMMARS.index(kind)]
    return forms[1] if kind.endswith("p") else forms[0]


def _agree_mark(m: re.Match[str], grammars: Mapping[str, str]) -> str:
    slot, old, forms = m.group(1), int(m.group(2) or 0), m.group(3).split("|")
    if "+" in slot:
        kinds = [grammars.get(part) for part in slot.split("+")]
        if None in kinds:
            return forms[old]
        feminine = all(k is not None and k.startswith("f") for k in kinds)
        return forms[1] if feminine and len(forms) > 1 else forms[0]
    kind = grammars.get(slot)
    return forms[old] if kind is None else _form(forms, kind)


def agreed(text: str, grammars: Mapping[str, str]) -> str:
    """``text`` with its marks read for the factions in ``grammars`` (slot -> grammar)."""
    if "<" not in text or ":" not in text:
        return text
    return MARK.sub(lambda m: _agree_mark(m, grammars), text)


def original(marked: str) -> str:
    """The text as it was written: every mark read as the form it was written with."""
    return MARK.sub(lambda m: m.group(3).split("|")[int(m.group(2) or 0)], marked)


def _chain(*blocks: str) -> dict[str, str]:
    """The lines ``text => marked text`` of ``agreement_texts_16`` by the text that version 15 gives."""
    table: dict[str, str] = {}
    for block in blocks:
        for line in block.splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                key, marked = line.split(" => ")
                table[key] = marked
    return table


def _table(*blocks: str) -> dict[str, str]:
    table: dict[str, str] = {}
    for block in blocks:
        for line in block.splitlines():
            line = line.strip()
            if line and not line.startswith("#"):
                table[original(line)] = line
    return table


# What each family of texts holds is in ``agreement_texts_15``
AGREEMENT_15 = _table(
    texts.REASONS_15,
    texts.HOOKS_15,
    texts.TIES_15,
    texts.GOALS_15,
    texts.METHODS_15,
    texts.OPENINGS_15,
)
# The sentences of the faction paragraph that follow its opening, from version 16
AGREEMENT_16 = _chain(texts16.STRENGTHS_16, texts16.GOALS_16, texts16.MEMBERS_16)
# The frames that open the truth about a faction: a truth is a frame, then a text of AGREEMENT_15
FRAMES_15 = _table(texts.FRAMES_15)


def corrected(text: str) -> str:
    """The Spanish ``text`` with its agreement marks, from content version 15 (else as it is).

    From version 16 a text that version 15 gives may be corrected again (``AGREEMENT_16``)."""
    if current() < AGREEMENT_FROM:
        return text
    text = _corrected_15(text)
    return AGREEMENT_16.get(text, text) if current() >= AGREEMENT_FROM_16 else text


def _corrected_15(text: str) -> str:
    found = AGREEMENT_15.get(text)
    if found is not None:
        return found
    for frame, marked in FRAMES_15.items():
        if text.startswith(frame + " "):
            rest = text[len(frame) + 1 :]
            return f"{marked} {AGREEMENT_15.get(rest, rest)}"
    return text


def said(text: str, grammars: Mapping[str, str]) -> str:
    """A Spanish text of an option, corrected for the version in use and read for the factions."""
    return agreed(corrected(text), grammars)


def plural(name: str) -> bool:
    """Whether a faction name is plural in Spanish."""
    return grammar(name).endswith("p")
