"""The words of heraldry, in English and Spanish: tinctures, field patterns, divisions, lines of
division and ordinaries (see ``heraldry.charges`` for the charges).

Every key is Azgaar's own name for the thing (``docs/AZGAAR_STUDY.md``, section 4). A name that
is not here has no words and is left out by ``heraldry``.
"""

# tincture -> (English, Spanish; Spanish is the word after "de")
TINCTURES: dict[str, tuple[str, str]] = {
    "argent": ("argent", "plata"),
    "or": ("or", "oro"),
    "gules": ("gules", "gules"),
    "azure": ("azure", "azur"),
    "sable": ("sable", "sable"),
    "vert": ("vert", "sinople"),
    "purpure": ("purpure", "púrpura"),
    "murrey": ("murrey", "morado"),
    "sanguine": ("sanguine", "sanguina"),
    "tenné": ("tenné", "naranja"),
    "carnation": ("carnation", "encarnado"),
    "celeste": ("celeste", "celeste"),
    "cendrée": ("cendrée", "cenizo"),
}

# field pattern -> (English, Spanish) of the word that goes before the two tinctures
# ("chequy or and purpure" / "ajedrezado de oro y púrpura"); None: no Spanish word
PATTERNS: dict[str, tuple[str, str | None]] = {
    "ermine": ("ermine", "armiños"),
    "vair": ("vair", "veros"),
    "counterVair": ("counter-vair", "contraveros"),
    "vairInPale": ("vair in pale", "veros en palo"),
    "vairEnPointe": ("vair en pointe", "veros en punta"),
    "vairAncien": ("vair ancien", "veros antiguos"),
    "potent": ("potent", "potenzado"),
    "counterPotent": ("counter-potent", "contrapotenzado"),
    "potentInPale": ("potent in pale", "potenzado en palo"),
    "potentEnPointe": ("potent en pointe", "potenzado en punta"),
    "chequy": ("chequy", "ajedrezado"),
    "lozengy": ("lozengy", "losanjado"),
    "fusily": ("fusily", "fuselado"),
    "pally": ("paly", "palado"),
    "barry": ("barry", "fajado"),
    "gemelles": ("gemelles", None),
    "bendy": ("bendy", "bandado"),
    "bendySinister": ("bendy sinister", "barrado"),
    "palyBendy": ("paly bendy", "palado-bandado"),
    "barryBendy": ("barry bendy", "fajado-bandado"),
    "pappellony": ("papellony", "papelonado"),
    "pappellony2": ("papellony", "papelonado"),
    "scaly": ("scaly", "escamado"),
    "plumetty": ("plumetty", "plumeteado"),
    "masoned": ("masoned", "mazonado"),
    "fretty": ("fretty", "fretado"),
    "grillage": ("grillage", "enrejado"),
    "chainy": ("chainy", "encadenado"),
    "maily": ("maily", "mallado"),
    "honeycombed": ("honeycombed", "en panal"),
}

# the size words Azgaar adds to a pattern (`-small`), which say nothing the blazon keeps
PATTERN_SIZES = ("smallest", "smaller", "small", "big", "bigger", "biggest")

# division -> (English, Spanish) of the word before the two tinctures
DIVISIONS: dict[str, tuple[str, str]] = {
    "perPale": ("per pale", "partido"),
    "perFess": ("per fess", "cortado"),
    "perBend": ("per bend", "tronchado"),
    "perBendSinister": ("per bend sinister", "tajado"),
    "perChevron": ("per chevron", "partido en cabrio"),
    "perChevronReversed": ("per chevron reversed", "partido en cabrio invertido"),
    "perCross": ("quarterly", "cuartelado"),
    "perPile": ("per pile", "partido en pila"),
    "perSaltire": ("per saltire", "cuartelado en aspa"),
    "gyronny": ("gyronny", "jironado"),
    "chevronny": ("chevronny", "cheurronado"),
}

# line of a division or an ordinary -> (English, Spanish masculine form: the feminine ends in -a)
LINES: dict[str, tuple[str, str]] = {
    "straight": ("", ""),
    "wavy": ("wavy", "ondado"),
    "engrailed": ("engrailed", "engrelado"),
    "invecked": ("invected", "invectado"),
    "rayonne": ("rayonny", "rayonado"),
    "embattled": ("embattled", "almenado"),
    "raguly": ("raguly", "ragulado"),
    "urdy": ("urdy", "ondeado"),
    "dancetty": ("dancetty", "dancetado"),
    "indented": ("indented", "dentado"),
    "dentilly": ("dentilly", "dentellado"),
    "bevilled": ("bevilled", "biselado"),
    "nowy": ("nowy", "anudado"),
    "nebuly": ("nebuly", "nebuloso"),
    "arched": ("arched", "arqueado"),
    "potenty": ("potenty", "potenzado"),
}

# ordinary -> (English, Spanish, gender of the Spanish word)
ORDINARIES: dict[str, tuple[str, str, str]] = {
    "pale": ("pale", "palo", "m"),
    "fess": ("fess", "faja", "f"),
    "bend": ("bend", "banda", "f"),
    "bendSinister": ("bend sinister", "barra", "f"),
    "chief": ("chief", "jefe", "m"),
    "bar": ("bar", "burel", "m"),
    "gemelle": ("gemelle", "gemela", "f"),
    "fessCotissed": ("fess cotised", "faja cotizada", "f"),
    "fessDoubleCotissed": ("fess doubly cotised", "faja doblemente cotizada", "f"),
    "bendlet": ("bendlet", "cinta", "f"),
    "bendletSinister": ("bendlet sinister", "vira", "f"),
    "terrace": ("terrace", "terraza", "f"),
    "cross": ("cross", "cruz", "f"),
    "crossParted": ("cross parted", "cruz partida", "f"),
    "saltire": ("saltire", "aspa", "f"),
    "saltireParted": ("saltire parted", "aspa partida", "f"),
    "bordure": ("bordure", "bordura", "f"),
    "orle": ("orle", "orla", "f"),
    "mount": ("mount", "monte", "m"),
    "point": ("point", "punta", "f"),
    "flaunches": ("pair of flaunches", "par de flancos", "m"),
    "gyron": ("gyron", "jirón", "m"),
    "quarter": ("quarter", "cuartel", "m"),
    "canton": ("canton", "cantón", "m"),
    "pall": ("pall", "horquilla", "f"),
    "pallReversed": ("pall reversed", "horquilla invertida", "f"),
    "chevron": ("chevron", "cabrio", "m"),
    "chevronReversed": ("chevron reversed", "cabrio invertido", "m"),
    "pile": ("pile", "pila", "f"),
    "pileInBend": ("pile in bend", "pila en banda", "f"),
    "pileInBendSinister": ("pile in bend sinister", "pila en barra", "f"),
    "piles": ("pair of piles", "par de pilas", "m"),
    "pilesInPoint": ("pair of piles in point", "par de pilas en punta", "m"),
    "label": ("label", "lambel", "m"),
}

NUMBERS_EN = (
    "", "a", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten", "eleven",
    "twelve", "thirteen", "fourteen", "fifteen", "sixteen",
)  # fmt: skip

NUMBERS_ES = (
    "", "un", "dos", "tres", "cuatro", "cinco", "seis", "siete", "ocho", "nueve", "diez", "once",
    "doce", "trece", "catorce", "quince", "dieciséis",
)  # fmt: skip
