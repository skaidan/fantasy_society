"""The money of a settlement (content version 20): the coins, the rounding and how a price reads.

One internal unit, the copper piece. A silver is ten coppers and a gold is a hundred. A price is
rounded the way people round it (a meal is never "3 gold 7 silver 4 copper") and shown with at most
two kinds of coin; below twenty it is all copper.

Where the coins come from, in this order (``docs/PRICES_AND_MARKETS.md``):

1. An Azgaar world that names its money (``moneyUnit``) gives the gold coin: one unit of the map is
   a gold coin of a troy ounce. Its silver and copper are the ones of the state.
2. A burg of a world has the three coins of its state (a family of this module, chosen by a stable
   hash of the name of the state, else of the culture, else of the burg): every burg of a state
   counts in the same coins.
3. Anything else (a settlement made alone) counts in plain gold, silver and copper.
"""

from __future__ import annotations

import hashlib
from collections.abc import Sequence
from dataclasses import dataclass

from .i18n import Language, LocalizedText, join_en, join_es
from .models import Coin, Currency, Settlement

GOLD, SILVER, COPPER = 100, 10, 1
KINDS = (("gold", GOLD), ("silver", SILVER), ("copper", COPPER))


@dataclass(frozen=True)
class Word:
    """A coin word in both languages: the English singular and plural, the Spanish singular and
    plural, and the Spanish gender."""

    en: str
    en_pl: str
    es: str
    es_pl: str
    gender: str


def _w(en: str, es: str, gender: str, en_pl: str = "", es_pl: str = "") -> Word:
    """A coin word with the regular English plural (+s) and Spanish plural (+s, or +es after a
    consonant) unless the plural is given."""
    plural_en = en_pl or en + "s"
    plural_es = es_pl or (es + "s" if es[-1] in "aeiouáéíóú" else es + "es")
    return Word(en, plural_en, es, plural_es, gender)


# Families of coins as (gold, silver, copper). The names are made up for this generator (none of
# them is the money of a published setting) and each is a plain word of both languages.
FAMILIES: tuple[tuple[Word, Word, Word], ...] = (
    (_w("sun", "sol", "m"), _w("moon", "luna", "f"), _w("star", "estrella", "f")),
    (_w("crown", "corona", "f"), _w("shield", "escudo", "m"), _w("nail", "clavo", "m")),
    (_w("lion", "león", "m", es_pl="leones"), _w("hare", "liebre", "f"), _w("sparrow", "gorrión", "m", es_pl="gorriones")),
    (_w("tower", "torre", "f"), _w("bridge", "puente", "m"), _w("brick", "ladrillo", "m")),
    (_w("key", "llave", "f"), _w("bell", "campana", "f"), _w("pin", "alfiler", "m")),
    (_w("oak", "roble", "m"), _w("elm", "olmo", "m"), _w("twig", "ramita", "f")),
    (_w("wheel", "rueda", "f"), _w("spoke", "radio", "m"), _w("rivet", "remache", "m")),
    (_w("eagle", "águila", "f"), _w("hawk", "halcón", "m", es_pl="halcones"), _w("feather", "pluma", "f")),
    (_w("harp", "arpa", "f"), _w("lute", "laúd", "m", es_pl="laúdes"), _w("string", "cuerda", "f")),
    (_w("anchor", "ancla", "f"), _w("oar", "remo", "m"), _w("knot", "nudo", "m")),
    (_w("ember", "brasa", "f"), _w("spark", "chispa", "f"), _w("ash", "ceniza", "f", en_pl="ash")),
    (_w("plough", "arado", "m"), _w("sickle", "hoz", "f", es_pl="hoces"), _w("grain", "espiga", "f")),
    (_w("throne", "trono", "m"), _w("sceptre", "cetro", "m"), _w("thorn", "espina", "f")),
    (_w("lamp", "lámpara", "f"), _w("candle", "vela", "f"), _w("wick", "mecha", "f")),
)  # fmt: skip

# The names of Azgaar's money units (the choices of the app) in Spanish, with their gender; a unit
# the user typed is kept as it is and takes the regular plural
AZGAAR_UNITS: dict[str, Word] = {
    "uncia": _w("uncia", "uncia", "f"),
    "mark": _w("mark", "marco", "m"),
    "crown": _w("crown", "corona", "f"),
    "sovereign": _w("sovereign", "soberano", "m"),
    "talent": _w("talent", "talento", "m"),
    "florin": _w("florin", "florín", "m", es_pl="florines"),
}

NEUTRAL = (
    Word("gold", "gold", "moneda de oro", "monedas de oro", "f"),
    Word("silver", "silver", "moneda de plata", "monedas de plata", "f"),
    Word("copper", "copper", "moneda de cobre", "monedas de cobre", "f"),
)
# After the first coin of a price the neutral Spanish coins are short: "2 monedas de oro y 3 de plata"
NEUTRAL_SHORT = ("de oro", "de plata", "de cobre")


def _stable(key: str, count: int) -> int:
    digest = hashlib.sha256(key.encode()).digest()
    return int.from_bytes(digest[:8], "big") % count


def _custom(unit: str) -> Word:
    """The Word of a unit the user wrote: Azgaar adds "s" unless it ends in one; Spanish takes
    "s" after a vowel, "es" after a consonant and nothing after "s" or "x"."""
    es_pl = (
        unit
        if unit[-1].lower() in "sx"
        else unit + ("s" if unit[-1].lower() in "aeiouáéíóú" else "es")
    )
    return Word(unit, unit if unit.endswith("s") else unit + "s", unit, es_pl, "m")


def unit_word(unit: str) -> Word:
    """The coin word of the unit that an Azgaar world names."""
    return AZGAAR_UNITS.get(unit.strip().lower()) or _custom(unit.strip())


def family_key(s: Settlement) -> str:
    """What decides the coins of a burg of a world: its state, else its culture, else its name."""
    w = s.world
    if w is not None and w.state is not None:
        return f"state:{w.state.name}"
    if w is not None and w.culture is not None:
        return f"culture:{w.culture}"
    return f"burg:{s.name}"


def currency_of(s: Settlement) -> Currency:
    """The money of a settlement (see the module doc for where the coins come from)."""
    w = s.world
    if w is None:
        words: Sequence[Word] = NEUTRAL
        source = "neutral"
    else:
        family = FAMILIES[_stable(family_key(s), len(FAMILIES))]
        words = family
        source = "state"
        if w.currency:
            words = (unit_word(w.currency), family[1], family[2])
            source = "map"
    coins = [
        Coin(
            kind,
            value,
            LocalizedText(word.en, word.es),
            LocalizedText(word.en_pl, word.es_pl),
            word.gender,
        )
        for (kind, value), word in zip(KINDS, words, strict=True)
    ]
    return Currency(source, coins)


# -- rounding and showing --------------------------------------------------------------------


def nice(copper: float) -> int:
    """A price as people round it: a copper below twenty, then to five, ten, fifty, a hundred and
    five hundred as it grows, so that a price below a gold has at most silver and copper and one
    of a gold or more never has copper (two kinds of coin at most)."""
    value = max(1, round(copper))
    if value < 20:
        return value
    for limit, step in ((100, 5), (500, 10), (2000, 50), (10000, 100)):
        if value < limit:
            return max(step, round(value / step) * step)
    return round(value / 500) * 500


def split(copper: int) -> list[tuple[int, str]]:
    """A price as (count, kind) pairs from the dearest coin down, at most two. Under a gold it is
    silver and copper; from a gold up it is gold and silver (a rounded price has no copper then)."""
    if copper < 20:
        return [(copper, "copper")]
    gold, rest = divmod(copper, GOLD)
    silver, bronze = divmod(rest, SILVER)
    parts = [(gold, "gold"), (silver, "silver"), (bronze, "copper")]
    found = [(n, kind) for n, kind in parts if n]
    return found[:2]


def _coin_text(count: int, coin: Coin, language: Language) -> str:
    plural = count != 1
    if language is Language.EN:
        return f"{count} {coin.plural.en if plural else coin.name.en}"
    return f"{count} {coin.plural.es if plural else coin.name.es}"


def show(copper: int, currency: Currency, language: Language) -> str:
    """The price in coins: "3 stars", "2 moons and 5 stars", "75 suns"."""
    by_kind = {c.kind: c for c in currency.coins}
    parts = split(copper)
    texts = []
    for i, (count, kind) in enumerate(parts):
        coin = by_kind[kind]
        if language is Language.ES and currency.source == "neutral" and i > 0:
            texts.append(f"{count} {NEUTRAL_SHORT[('gold', 'silver', 'copper').index(kind)]}")
        else:
            texts.append(_coin_text(count, coin, language))
    return join_en(texts) if language is Language.EN else join_es(texts)


def show_both(copper: int, currency: Currency) -> LocalizedText:
    return LocalizedText(show(copper, currency, Language.EN), show(copper, currency, Language.ES))


def rate_line(currency: Currency, language: Language) -> str:
    """ "1 sun = 10 moons = 100 stars", the coins of the local money."""
    by_kind = {c.kind: c for c in currency.coins}
    gold, silver, copper = (by_kind[k] for k in ("gold", "silver", "copper"))

    def pick(coin: Coin, n: int) -> str:
        return coin.plural.get(language) if n != 1 else coin.name.get(language)

    return f"1 {gold.name.get(language)} = 10 {pick(silver, 10)} = 100 {pick(copper, 100)}"
