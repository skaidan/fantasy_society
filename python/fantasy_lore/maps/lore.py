"""The map in words: one short paragraph for the lore and the MAP section of the full report.

Nothing here draws dice; the wording rotates by the seed, which is a count and not a roll. The
paragraph tells whether the settlement is walled and how much of each kind of building the map
has, in words for the size of each count relative to the inhabitants (the exact number only for
one, two or three). It never says anything the rest of the settlement denies: a fortification
without walls says so, and a capital with no noble estates has no palace in its lore.
"""

from dataclasses import dataclass

from ..i18n import (
    NUMBERS_EN,
    NUMBERS_ES,
    Language,
    join_en,
    join_es,
    join_or,
    translate,
    upper_first,
)
from ..models import Settlement, SettlementType
from ..pickers import settlement_key
from ..report import Fields, Section, Source
from ..world import say

# Count per thousand inhabitants (administrative buildings: per thousand too) at which a kind of
# building passes from "hardly any" to "a few", from "a few" to "a good many" and from "a good
# many" to "everywhere"
THRESHOLDS: dict[str, tuple[float, float, float]] = {
    "market": (0.8, 2.0, 4.0),
    "guardhouse": (0.8, 2.0, 4.0),
    "noble_estate": (1.0, 4.0, 10.0),
    "merchant_house": (3.0, 10.0, 25.0),
    "craftsman_workshop": (10.0, 30.0, 90.0),
    "administrative": (0.5, 2.0, 5.0),
}


@dataclass(frozen=True)
class Noun:
    """A building in both languages: singular and plural, and the gender of the Spanish."""

    en: str
    en_pl: str
    es: str
    es_pl: str
    feminine: bool


NOUNS: dict[str, Noun] = {
    "market": Noun("market", "markets", "mercado", "mercados", False),
    "guardhouse": Noun("guardhouse", "guardhouses", "puesto de guardia", "puestos de guardia", False),
    "noble_estate": Noun("noble estate", "noble estates", "casa señorial", "casas señoriales", True),
    "merchant_house": Noun("merchant house", "merchant houses", "casa mercantil", "casas mercantiles", True),
    "craftsman_workshop": Noun("workshop", "workshops", "taller", "talleres", False),
    "administrative": Noun(
        "administrative building", "administrative buildings", "edificio administrativo",
        "edificios administrativos", False,
    ),
}  # fmt: skip

# More than three of a kind, by level: hardly any, a few, a good many, everywhere
PHRASES_EN: dict[str, tuple[str, str, str, str]] = {
    "market": ("markets few and far between", "a handful of markets", "markets in most quarters", "markets on every side"),
    "guardhouse": ("hardly a guardhouse for its size", "a few guardhouses", "guardhouses at many corners", "a guardhouse at every turn"),
    "noble_estate": ("a few noble estates scattered about", "a handful of noble estates", "quite a few noble estates", "noble estates in every quarter"),
    "merchant_house": ("scarcely any merchant houses", "a few merchant houses", "merchant houses along the main streets", "merchant houses on every other street"),
    "craftsman_workshop": ("hardly a workshop to speak of", "a few workshops", "workshops in most streets", "workshops on every side"),
    "administrative": ("hardly an office of government", "a few offices of government", "a fair number of administrative buildings", "administrative buildings in every district"),
}  # fmt: skip

PHRASES_ES: dict[str, tuple[str, str, str, str]] = {
    "market": ("mercados muy escasos", "un puñado de mercados", "mercados en casi todos los barrios", "mercados por todas partes"),
    "guardhouse": ("apenas un puesto de guardia para su tamaño", "unos pocos puestos de guardia", "puestos de guardia en muchas esquinas", "un puesto de guardia a cada paso"),
    "noble_estate": ("unas pocas casas señoriales dispersas", "un puñado de casas señoriales", "no pocas casas señoriales", "casas señoriales en todos los barrios"),
    "merchant_house": ("casi ninguna casa mercantil", "unas pocas casas mercantiles", "casas mercantiles a lo largo de las calles principales", "casas mercantiles en una de cada dos calles"),
    "craftsman_workshop": ("apenas un taller digno de ese nombre", "unos pocos talleres", "talleres en casi todas las calles", "talleres por todas partes"),
    "administrative": ("apenas una oficina de gobierno", "unas pocas oficinas de gobierno", "un buen número de edificios administrativos", "edificios administrativos en todos los distritos"),
}  # fmt: skip


def level(kind: str, count: int, population: int) -> int:
    """0 hardly any, 1 a few, 2 a good many, 3 everywhere (for more than three)."""
    ratio = count * 1000 / max(population, 1)
    return sum(ratio >= t for t in THRESHOLDS[kind])


def positive(kind: str, count: int, population: int, language: Language, key: str = "") -> str:
    """A noun phrase for a count of one or more."""
    n = NOUNS[kind]
    en = language is Language.EN
    if count == 1:
        if en:
            return f"a single {n.en}"
        return ("una única " if n.feminine else "un único ") + n.es
    if count in (2, 3):
        return f"{NUMBERS_EN[count]} {n.en_pl}" if en else f"{NUMBERS_ES[count]} {n.es_pl}"
    lvl = level(kind, count, population)
    return say(f"map_lore:PHRASES:{kind}:{lvl}", key, language)


def negative(kind: str, language: Language) -> str:
    n = NOUNS[kind]
    return n.en if language is Language.EN else n.es


def clause(prefix: str, verb: int, kinds: list[str], s: Settlement, language: Language) -> str:
    """ "It has A and B, but no C": the buildings that the map has, then those it lacks.

    ``prefix`` opens the sentence ("" or "Besides, ") and ``verb`` picks one of the
    ways to say "has".
    """
    assert s.map is not None
    population = _population(s)
    key = settlement_key(s)
    have = [positive(k, s.map.count(k), population, language, key) for k in kinds if s.map.count(k)]
    none = [negative(k, language) for k in kinds if not s.map.count(k)]
    if language is Language.EN:
        if have:
            text = say(
                "map_lore:clause:1", key, language, prefix=prefix, has="", have=join_en(have)
            )
        else:
            text = say(
                "map_lore:clause:2",
                key,
                language,
                prefix=prefix,
                has="",
                none=join_or(none, language),
            )
        if have and none:
            text += say("map_lore:clause:3", key, language, none=join_or(none, language))
        return upper_first(text) + "."
    has = ("tiene", "cuenta con")[verb]
    if have:
        text = say("map_lore:clause:1", key, language, prefix=prefix, has=has, have=join_es(have))
        if none:
            text += say("map_lore:clause:3", key, language, none=join_or(none, language))
    else:
        text = say(
            "map_lore:clause:2", key, language, prefix=prefix, has=has, none=join_or(none, language)
        )
    return upper_first(text) + "."


def _population(s: Settlement) -> int:
    """The inhabitants of the map: the districts' (the map's own count), or a thousand."""
    total = sum(d.inhabitants or 0 for d in s.districts)
    return total or 1000


TRADE = ["market", "merchant_house", "craftsman_workshop"]

RULE = ["guardhouse", "administrative", "noble_estate"]

NO_MAP_SENTENCE = {
    Language.EN: "No map of its streets and buildings exists, so they are left to the storyteller.",
    Language.ES: "No existe un mapa de sus calles y edificios, así que quedan en manos del narrador.",
}

NO_MAP_ROW = {
    Language.EN: ("City map", "none: the buildings are not known"),
    Language.ES: ("Mapa de la ciudad", "ninguno: no se conocen los edificios"),
}


def map_paragraph(s: Settlement, language: Language) -> str:
    """The paragraph for the lore; empty without a map."""
    if s.map is None:
        return ""
    walls = s.map.features.get("walls", False)
    fort = s.settlement_type is SettlementType.FORTIFICATION
    # a fortification is no "open place" and its barracks are its guardhouse
    pick = (s.seed or 0) % (2 if fort else 3)
    rule = [k for k in RULE if not (fort and k == "guardhouse")]
    key = settlement_key(s)
    first = say(
        f"map_lore:map_paragraph:{'walled' if walls else 'open'}{pick}", key, language, name=s.name
    )
    prefix = say(f"map_lore:map_paragraph:prefix{pick % 2}", key, language) + " "
    if s.map.mapless:
        # no map was read: the walls are a fact of the sheet, the buildings are not known
        return f"{first} {say('map_lore:NO_MAP_SENTENCE:1', key, language)}"
    return " ".join(
        [
            first,
            clause("", pick % 2, TRADE, s, language),
            clause(prefix, pick % 2, rule, s, language),
        ]
    )


# -- the full report ---------------------------------------------------------------------------

HEADING = {Language.EN: "MAP", Language.ES: "MAPA"}

SOURCE_LABEL = {Language.EN: "Source", Language.ES: "Fuente"}

BUILDING_NAMES = {
    Language.EN: {
        "noble_estate": "Noble estates", "merchant_house": "Merchant houses",
        "craftsman_workshop": "Craftsman workshops", "common_house": "Common houses",
        "temple": "Temples", "tavern": "Taverns", "inn": "Inns", "market": "Markets",
        "guardhouse": "Guardhouses", "administrative": "Administrative buildings",
    },
    Language.ES: {
        "noble_estate": "Casas señoriales", "merchant_house": "Casas mercantiles",
        "craftsman_workshop": "Talleres de oficio", "common_house": "Casas del común",
        "temple": "Templos", "tavern": "Tabernas", "inn": "Posadas", "market": "Mercados",
        "guardhouse": "Puestos de guardia", "administrative": "Edificios administrativos",
    },
}  # fmt: skip

FEATURE_NAMES = {
    Language.EN: {"walls": "Walls", "river": "River", "water": "Open water"},
    Language.ES: {"walls": "Murallas", "river": "Río", "water": "Agua abierta"},
}

YES_NO = {Language.EN: ("yes", "no"), Language.ES: ("sí", "no")}


def map_report_section(s: Settlement, language: Language) -> Section | None:
    """The MAP / MAPA section of the full report: the flags and the exact counts."""
    if s.map is None:
        return None
    yes, no = YES_NO[language]
    rows = [
        (name, yes if s.map.features.get(key, False) else no)
        for key, name in FEATURE_NAMES[language].items()
    ]
    names = BUILDING_NAMES[language]
    if s.map.mapless:
        rows.append(NO_MAP_ROW[language])
        # only what the sheet says (a temple, a market) is a fact
        rows += [(names[key], str(s.map.count(key))) for key in names if s.map.count(key)]
    else:
        rows += [(names[key], str(s.map.count(key))) for key in names]
        rows += [
            (translate(key, language), str(s.map.count(key)))
            for key in sorted(set(s.map.buildings) - set(names))
        ]
    blocks: tuple[Fields | Source, ...] = (Fields(tuple(rows), "plain4"),)
    if s.map.source is not None:
        blocks += (Source(SOURCE_LABEL[language], s.map.source.url),)
    return Section(HEADING[language], blocks)
