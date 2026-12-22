"""Proper names for settlements: invented word compounds that fit the type and the location.

A name is one capitalised word: an invented stem or a plain word (``Ald``, ``Reed``) joined to
an ending that says something about the place (``-haven``, ``-crag``) or about the kind of
settlement (``-wick`` for a trading post, ``-hold`` for a fortification). It is a proper name,
the same in English and Spanish, so every part is either invented or a word that reads as part
of a name in both languages.

The name has its own random stream (``derived_rng(seed, "names:<type>")``), so choosing it moves
no dice and the same seed does not give the same name to settlements of different types.
Every location label of the six location tables maps to a theme in ``LOCATION_THEMES``, and the
parts of a theme only suggest that kind of place (no harbour in a desert).
"""

import random
import re
from collections.abc import Sequence
from dataclasses import dataclass

from .content import current, since, visible
from .dice import derived_rng
from .models import SettlementType

# Invented roots, valid in any place, chosen by ear: short, distinct from each other, and
# neither a word in English or Spanish nor the start of a well-known place.
_ALL_STEMS: tuple[str, ...] = (
    "aeld", "aldren", "arvel", "askel", "averil", "bael", "balder", "bereth", "bervin", "bram",
    "brand", "breck", "brenn", "brisk", "brov", "brun", "cald", "caerl", "carrow",
    "cerren", "corv", "corrin", "crav", "cren", "cull", "dagna", "dervin", "dorn", "dorrin",
    "drack", "drav", "dreth", "drosk", "durn", "eber", "edrin", "eld", "elsin", "embry",
    "erd", "esk", "ethel", "evar", "fael", "fald", "farrow", "feld", "fenn", "ferrin", "fjor",
    "frey", "frost", "gald", "garrick", "gelt", "gorm", "grav", "greth", "grum", "gund", "gwen",
    "hadrin", "hald", "harl", "hask", "heddin", "helm", "hesk", "holv", "horst", "hroth",
    "hulm", "ildren", "ingar", "isen", "jarl", "jorv", "jost", "kael", "karsk", "kell", "kerrin",
    "keth", "kolv", "korrin", "krag", "kyr", "lann", "larn", "leof", "lerrin", "lind", "lod",
    "lorn", "lund", "lyr", "maer", "marrow", "meld", "merrin", "mord", "morv", "myr", "nael",
    "narv", "neth", "norl", "nyr", "odrin", "olm", "orm", "orrin", "osk", "pell",
    "perrin", "quell", "quor", "raeld", "ragn", "rand", "rask", "reth", "riven", "rold",
    "ronn", "rorik", "rusk", "saed", "sarn", "selk", "serrin", "sigr", "skald", "skarn", "skel",
    "soren", "stig", "storr", "strom", "sunder", "svar", "swen", "tarn", "tarrin", "tegn",
    "tharn", "thessel", "thorn", "thran", "thrum", "torv", "trell", "trev", "tusk", "tyr",
    "ulf", "urd", "vael", "vald", "vandrel", "vark", "veld", "verrin", "vesk", "vildren",
    "vorn", "vost", "warrin", "weft", "wendel", "wern", "wilm", "wroth", "wulf", "wyn", "yarl",
    "yarrow", "yorl", "yselt", "zarn", "zell", "zoren",
)  # fmt: skip

# Plain words that read as the first half of a name wherever the settlement is.
NEUTRAL_PREFIXES = (
    "grey", "red", "white", "black", "gold", "silver", "high", "long", "fair", "bright",
    "old", "dark", "bronze", "amber",
)  # fmt: skip

MAX_LENGTH = 11

# Places that exist, which two plain words can spell (high + bury): never given as a name
_REAL_PLACES = frozenset(
    {"blackburn", "highbury", "longford", "oldbury", "oldham", "highworth", "longworth"}
    | {"highfield", "fairfield", "longfield", "oldfield", "redfield", "highwood", "longwood"}
    | {"midgard", "blackrock", "stargard", "stonewall", "whitehaven", "greyhaven", "darkhaven"}
    | {"highgate", "blackwater", "whitewater", "redbridge", "goldmine", "greyfriars"}
)
_VOWEL_LETTERS = "aeiou"
_BAD_SEAM = re.compile(r"(.)\1\1|[^aeiouy]{4}")


@dataclass(frozen=True)
class Theme:
    """Word parts that suggest one kind of place: ``prefixes`` go first, ``suffixes`` last."""

    prefixes: tuple[str, ...]
    suffixes: tuple[str, ...]


THEMES: dict[str, Theme] = {
    "coast": Theme(
        ("salt", "gull", "tide", "shell", "kelp", "spray", "drift", "wave"),
        ("mar", "haven", "port", "cove", "bay", "strand", "shore", "reach"),
    ),
    "harbor": Theme(
        ("anchor", "mast", "keel", "sail", "quay", "wharf", "tide", "gull"),
        ("port", "haven", "quay", "wharf", "mouth", "dock", "pier"),
    ),
    "island": Theme(
        ("mist", "gull", "tern", "spray", "wave", "kelp", "surf"),
        ("holm", "isle", "rock", "reef", "sound", "skerry", "stack"),
    ),
    "river": Theme(
        ("reed", "alder", "willow", "otter", "heron", "silt", "ripple", "trout"),
        ("ford", "brook", "burn", "beck", "water", "run", "bourne"),
    ),
    "river_crossing": Theme(
        ("reed", "heron", "stone", "otter", "alder", "plank", "willow"),
        ("ford", "bridge", "brig", "wade", "span"),
    ),
    "confluence": Theme(
        ("twin", "fork", "reed", "silt", "willow", "heron"),
        ("water", "fork", "meet", "bourne", "beck", "run", "forks"),
    ),
    "delta": Theme(
        ("reed", "silt", "heron", "sedge", "eel", "ripple"),
        ("mouth", "mere", "reach", "slough", "fen", "marsh"),
    ),
    "swamp": Theme(
        ("reed", "moss", "mist", "sedge", "gloam", "willow", "peat", "heron"),
        ("fen", "mire", "marsh", "bog", "mere", "slough"),
    ),
    "forest": Theme(
        ("oak", "pine", "elm", "ash", "yew", "birch", "fern", "moss", "bramble", "hazel"),
        ("wood", "holt", "grove", "glade", "hurst", "weald", "shaw", "thicket"),
    ),
    "mountain": Theme(
        ("stone", "iron", "granite", "cloud", "eagle", "snow", "raven", "slate"),
        ("peak", "crag", "tor", "fell", "horn", "crest", "spire", "ridge"),
    ),
    "pass": Theme(
        ("wind", "stone", "raven", "eagle", "iron", "snow", "high"),
        ("gate", "gap", "pass", "ridge", "crest", "saddle"),
    ),
    "plain": Theme(
        ("wheat", "barley", "clover", "lark", "flax", "rye", "hay", "meadow"),
        ("field", "mead", "wold", "lea", "acre", "plain", "heath", "croft"),
    ),
    "valley": Theme(
        ("green", "deep", "fern", "mist", "lark", "shade", "hazel", "linden"),
        ("dale", "vale", "dell", "combe", "glen", "den", "hollow"),
    ),
    "desert": Theme(
        ("sun", "sand", "ember", "dust", "amber", "cinder", "brass", "saffron"),
        ("dune", "sands", "waste", "reach", "rock", "scar", "mesa"),
    ),
    "tundra": Theme(
        ("snow", "ice", "white", "hoar", "north", "wolf", "elk", "rime"),
        ("frost", "rime", "drift", "barrow", "fell", "cairn"),
    ),
    "underground": Theme(
        ("deep", "gloam", "echo", "lantern", "umber", "shale", "slate"),
        ("deep", "delve", "hollow", "vault", "burrow", "warren", "gloam"),
    ),
    "crossroads": Theme(
        ("four", "mid", "star", "mile", "wend", "bright"),
        ("cross", "ways", "gate", "mark", "wend", "fork"),
    ),
    "border": Theme(
        ("far", "edge", "bound", "march", "thorn", "flint"),
        ("march", "mark", "ward", "edge", "bound", "wall", "reach"),
    ),
}

# Every label of the six location tables (tables.py) and the theme that fits it
LOCATION_THEMES: dict[str, str] = {
    "Coast": "coast",
    "Coastal Harbor": "harbor",
    "Coastal Defense": "coast",
    "Island": "island",
    "Island Fortress": "island",
    "River": "river",
    "River Crossing": "river_crossing",
    "Confluence": "confluence",
    "Delta": "delta",
    "Swamp": "swamp",
    "Forest": "forest",
    "Forest Outpost": "forest",
    "Mountains": "mountain",
    "Mountain Pass": "pass",
    "Plains": "plain",
    "Great Plains": "plain",
    "Plains Fort": "plain",
    "Valley": "valley",
    "Central Valley": "valley",
    "Desert": "desert",
    "Desert Stronghold": "desert",
    "Tundra": "tundra",
    "Underground": "underground",
    "Crossroads": "crossroads",
    "Border Control": "border",
}

# Endings that say what kind of settlement it is, whatever the place
TYPE_SUFFIXES: dict[SettlementType, tuple[str, ...]] = {
    SettlementType.TRADING_POST: (
        "wick", "rest", "halt", "toll", "fair", "mart", "stand", "lodge",
    ),
    SettlementType.VILLAGE: ("ton", "stead", "by", "thorpe", "ham", "worth", "cot", "ley"),
    SettlementType.VILLA: ("ton", "bury", "stow", "ham", "worth", "borough", "ley", "by"),
    SettlementType.CITY: ("burg", "minster", "caster", "borough", "gard", "heim", "wall", "court"),
    SettlementType.CAPITAL: ("ia", "ora", "ara", "enor", "alis", "onia", "crown"),
    SettlementType.FORTIFICATION: (
        "hold", "keep", "ward", "guard", "watch", "wall", "garth", "fast", "gard", "burg", "hall",
    ),
}  # fmt: skip

# Plain words that go with a trading post and with a fortification, in place of NEUTRAL_PREFIXES
TYPE_PREFIXES: dict[SettlementType, tuple[str, ...]] = {
    SettlementType.TRADING_POST: (
        "copper", "silver", "brass", "tally", "penny", "cart", "pack", "bale", "amber", "ledger",
    ),
    SettlementType.FORTIFICATION: (
        "iron", "grey", "black", "steel", "shield", "spear", "grim", "stern", "oath", "flint",
        "bronze",
    ),
}  # fmt: skip

# How a name is built, by type: (weight, left part, right part). Parts: stem, neutral (plain
# word), place_pre / place_suf (the theme's), type_suf (the type's ending). A fortification
# always ends in a word of its own kind, a trading post mostly; the others as often in the place.
PATTERNS: dict[SettlementType, tuple[tuple[int, str, str], ...]] = {
    SettlementType.TRADING_POST: (
        (3, "stem", "place_suf"),
        (8, "stem", "type_suf"),
        (3, "place_pre", "type_suf"),
        (1, "neutral", "type_suf"),
    ),
    SettlementType.VILLAGE: (
        (5, "stem", "place_suf"),
        (5, "stem", "type_suf"),
        (3, "place_pre", "type_suf"),
        (1, "neutral", "place_suf"),
    ),
    SettlementType.VILLA: (
        (5, "stem", "place_suf"),
        (5, "stem", "type_suf"),
        (3, "place_pre", "type_suf"),
        (1, "neutral", "place_suf"),
        (1, "neutral", "type_suf"),
    ),
    SettlementType.CITY: (
        (5, "stem", "place_suf"),
        (5, "stem", "type_suf"),
        (3, "place_pre", "type_suf"),
        (1, "neutral", "place_suf"),
        (1, "neutral", "type_suf"),
    ),
    SettlementType.CAPITAL: (
        (3, "stem", "place_suf"),
        (6, "stem", "type_suf"),
        (2, "neutral", "place_suf"),
    ),
    SettlementType.FORTIFICATION: (
        (8, "stem", "type_suf"),
        (3, "place_pre", "type_suf"),
        (1, "neutral", "type_suf"),
    ),
}


# Sounds no root may hold: they are words that offend in English or Spanish
_OFFENSIVE = (
    "pedo", "pene", "puta", "puto", "culo", "caca", "sida", "sexo", "mierd", "polla", "cono",
    "tonto", "negr", "nazi", "fuck", "shit", "cunt", "dick", "cock", "porn", "rape", "slut",
    "anus", "arse", "tits", "coon", "kkk", "pipi",
)  # fmt: skip

# Other words a root must not start or end with: they would suggest a place as well
_EVOCATIVE = ("brine", "sea", "ocean", "river", "lake", "stream", "mount", "hill", "sand", "snow")


def _real_words(version: int) -> set[str]:
    """Every plain word and ending that content ``version`` uses (three letters or more)."""
    words = {*NEUTRAL_PREFIXES, *_EVOCATIVE}
    for theme in THEMES.values():
        words |= {*theme.prefixes, *theme.suffixes}
    for group in (*TYPE_SUFFIXES.values(), *TYPE_PREFIXES.values()):
        words |= {*group}
    return {w for w in words if len(w) >= 3 and since(w) <= version}


# A root that starts or ends like one of those words would suggest a place by chance
# ("rimel" and a coast) and is left out. It is judged with the words of the version that added
# the root, never with later ones, so a word added later never removes a root of an older version.
_WORDS = {v: _real_words(v) for v in range(1, max((since(s) for s in _ALL_STEMS), default=1) + 1)}
STEMS = tuple(
    stem
    for stem in _ALL_STEMS
    if not any(stem.startswith(w) or stem.endswith(w) for w in _WORDS[since(stem)])
    and not any(bad in stem for bad in _OFFENSIVE)
)
_STEM_SINCE = {stem: since(stem) for stem in reversed(STEMS)}  # the first to add a root wins


def _parts(settlement_type: SettlementType, theme: Theme) -> dict[str, Sequence[str]]:
    """The lists a pattern can draw from, for a type and a place theme."""
    return {
        "stem": visible(STEMS),
        "neutral": visible(TYPE_PREFIXES.get(settlement_type, NEUTRAL_PREFIXES)),
        "place_pre": visible(theme.prefixes),
        "place_suf": visible(theme.suffixes),
        "type_suf": visible(TYPE_SUFFIXES[settlement_type]),
    }


def join_parts(left: str, right: str) -> str | None:
    """Join two parts into one capitalised word, or ``None`` when the seam would read badly.

    A final vowel of an invented stem is dropped before a vowel ("Vela" + "ia" is "Velia"). A
    seam with two vowels between words, a doubled letter or four consonants in a row is refused.
    """
    if left[-1] in _VOWEL_LETTERS and right[0] in _VOWEL_LETTERS:
        if _STEM_SINCE.get(left, 0) == 0 or _STEM_SINCE[left] > current():
            return None
        left = left[:-1]
    word = left + right
    if left[-1] == right[0] or len(word) > MAX_LENGTH:
        return None
    if word in _REAL_PLACES or _BAD_SEAM.search(word):
        return None
    return word.capitalize()


def theme_for(location_label: str) -> Theme:
    """The theme of a location label; a label without one has a plain, placeless name."""
    key = LOCATION_THEMES.get(location_label)
    return THEMES[key] if key else Theme((), ())


def _usable_patterns(
    settlement_type: SettlementType, location_label: str
) -> list[tuple[int, Sequence[str], Sequence[str]]]:
    """Patterns with both of their parts available, as (weight, left list, right list)."""
    parts = _parts(settlement_type, theme_for(location_label))
    return [
        (weight, parts[left], parts[right])
        for weight, left, right in visible(PATTERNS[settlement_type])
        if parts[left] and parts[right]
    ]


def generate_name(settlement_type: SettlementType, location_label: str, seed: int) -> str:
    """The proper name of the settlement of this type, place and seed (always the same one)."""
    rng: random.Random = derived_rng(seed, f"names:{settlement_type.value}")
    patterns = _usable_patterns(settlement_type, location_label)
    _, lefts, rights = rng.choices(patterns, weights=[p[0] for p in patterns])[0]
    # A left part with no good seam is replaced by the next draw: still the stream's choice
    while True:
        left = rng.choice(lefts)
        names = [name for right in rights if (name := join_parts(left, right))]
        if names:
            return rng.choice(names)


def all_names(settlement_type: SettlementType, location_label: str) -> set[str]:
    """Every name ``generate_name`` can give for a type and a location (used by the tests)."""
    joined = {
        join_parts(left, right)
        for _, lefts, rights in _usable_patterns(settlement_type, location_label)
        for left in lefts
        for right in rights
    }
    return {name for name in joined if name}
