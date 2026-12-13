"""One short paragraph per district, in English and Spanish, for every settlement type.

Only what is stored is told: the name, the type, the wealth (``character``), the size
(``population``) and the exact ``inhabitants`` when the district comes from a city profile.
The type gives generic colour ("trade sets its pace"), never specific facts. Districts that
were rolled have no type: their flavour comes from their name through ``ROLLED_FLAVOUR``.
Names of a map are proper names and are never translated or used to infer anything.

A paragraph is an identity sentence (opening, rotating), a colour sentence from the type and a
wealth sentence. The variant of each is chosen without dice: how many districts of this
settlement already used the same type and wealth picks the colour and wealth variant, and the
opening rotates so that neighbours never begin alike. English and Spanish share the indices,
so both languages say the same thing.
"""

from dataclasses import dataclass

from .city_profile import DISTRICT_TYPES
from .i18n import Language, district_name
from .models import District

# Flavours: the types of a profile plus two that rolled names can name outright
FLAVOURS = (*DISTRICT_TYPES, "harbor", "military")

# Rolled districts have no type: the flavour comes from the name of CITY_DISTRICT_TYPES
ROLLED_FLAVOUR = {
    "Noble Quarter": "noble",
    "Merchant District": "merchant",
    "Common District": "residential",
    "Harbor": "harbor",
    "Temple Quarter": "temple",
    "Craftsman District": "craftsman",
    "Market Square": "merchant",
    "Slums": "residential",
    "Administrative Center": "administrative",
    "Military Quarter": "military",
}

WEALTHS = ("Rich", "Moderate", "Poor")

# "a noble district": with article, and without
KIND_EN = {
    "noble": ("a noble district", "noble district"),
    "merchant": ("a merchant district", "merchant district"),
    "craftsman": ("a craftsmen's district", "craftsmen's district"),
    "residential": ("a residential district", "residential district"),
    "mixed": ("a mixed district", "mixed district"),
    "industrial": ("an industrial district", "industrial district"),
    "temple": ("a temple district", "temple district"),
    "administrative": ("an administrative district", "administrative district"),
}
KIND_ES = {
    "noble": ("un distrito noble", "distrito noble"),
    "merchant": ("un distrito mercantil", "distrito mercantil"),
    "craftsman": ("un distrito de artesanos", "distrito de artesanos"),
    "residential": ("un distrito residencial", "distrito residencial"),
    "mixed": ("un distrito mixto", "distrito mixto"),
    "industrial": ("un distrito industrial", "distrito industrial"),
    "temple": ("un distrito de templos", "distrito de templos"),
    "administrative": ("un distrito administrativo", "distrito administrativo"),
}
GENERIC_KIND = {Language.EN: ("a district", "district"), Language.ES: ("un distrito", "distrito")}

# Colour of each flavour: wealth-neutral and free of specific facts (3 variants each)
COLOUR_EN = {
    "noble": [
        "Titles and old privilege set its tone.",
        "It is where rank counts for most.",
        "Rank and lineage matter more here than elsewhere.",
    ],
    "merchant": [
        "Trade sets its pace.",
        "Buying and selling drive its days.",
        "Commerce is the business of the district.",
    ],
    "craftsman": [
        "Skilled trades give it its character.",
        "Crafts are the district's stock in trade.",
        "Work done by hand defines it.",
    ],
    "residential": [
        "Its streets are given over mostly to homes.",
        "It is a place to live rather than to trade or toil.",
        "Everyday home life defines it.",
    ],
    "mixed": [
        "Homes, trade and work share its streets.",
        "No single activity dominates it.",
        "It has a little of everything.",
    ],
    "industrial": [
        "Industry sets its rhythm.",
        "Work and production define it.",
        "It is built around labor and output.",
    ],
    "temple": [
        "Faith is at the heart of its life.",
        "Worship and religious life give it its character.",
        "Devotion shapes its days.",
    ],
    "administrative": [
        "Administration and official business set its tone.",
        "The business of governing is done here.",
        "Order and procedure rule its days.",
    ],
    "harbor": [
        "The sea and the trade it brings shape its days.",
        "Life here follows the rhythm of the water.",
        "It is a district turned toward the water.",
    ],
    "military": [
        "Discipline and order set its tone.",
        "Soldiers and their duties shape its days.",
        "It is a district organized around defense.",
    ],
}
COLOUR_ES = {
    "noble": [
        "Los títulos y los viejos privilegios marcan su tono.",
        "Es donde más cuenta el rango.",
        "El rango y el linaje pesan aquí más que en otras partes.",
    ],
    "merchant": [
        "El comercio marca su ritmo.",
        "Comprar y vender mueven sus días.",
        "El comercio es el negocio del distrito.",
    ],
    "craftsman": [
        "Los oficios le dan su carácter.",
        "La artesanía es el pan de cada día del distrito.",
        "El trabajo hecho a mano lo define.",
    ],
    "residential": [
        "Sus calles se dedican sobre todo a viviendas.",
        "Es un lugar para vivir más que para comerciar o trabajar.",
        "La vida doméstica de cada día lo define.",
    ],
    "mixed": [
        "Viviendas, comercio y trabajo comparten sus calles.",
        "Ninguna actividad domina sobre las demás.",
        "Tiene un poco de todo.",
    ],
    "industrial": [
        "La industria marca su ritmo.",
        "El trabajo y la producción lo definen.",
        "Se organiza en torno al trabajo y la producción.",
    ],
    "temple": [
        "La fe está en el corazón de su vida.",
        "El culto y la vida religiosa le dan su carácter.",
        "La devoción marca sus días.",
    ],
    "administrative": [
        "La administración y los asuntos oficiales marcan su tono.",
        "Aquí se despachan los asuntos de gobierno.",
        "El orden y los trámites gobiernan sus días.",
    ],
    "harbor": [
        "El mar y el comercio que trae marcan sus días.",
        "La vida aquí sigue el ritmo del agua.",
        "Es un distrito vuelto hacia el agua.",
    ],
    "military": [
        "La disciplina y el orden marcan su tono.",
        "Los soldados y sus deberes marcan sus días.",
        "Es un distrito organizado en torno a la defensa.",
    ],
}

# Wealth sentences (5 variants each); they say nothing about how many people live there
WEALTH_EN = {
    "Rich": [
        "Money is plentiful.",
        "Wealth is plain to see.",
        "The district is well off.",
        "Coin flows freely.",
        "Prosperity marks the place.",
    ],
    "Moderate": [
        "Means are modest but steady.",
        "Life is neither lavish nor desperate.",
        "There is enough money to get by.",
        "The district gets by on ordinary means.",
        "Fortunes here are ordinary.",
    ],
    "Poor": [
        "Money is scarce.",
        "Times are lean in these streets.",
        "Coin is hard to come by.",
        "Poverty marks the place.",
        "Little money changes hands.",
    ],
}
WEALTH_ES = {
    "Rich": [
        "El dinero abunda.",
        "La riqueza salta a la vista.",
        "El distrito vive con holgura.",
        "El dinero corre con libertad.",
        "La prosperidad marca el lugar.",
    ],
    "Moderate": [
        "Los medios son modestos pero estables.",
        "La vida no es ni lujosa ni desesperada.",
        "Hay dinero suficiente para ir tirando.",
        "El distrito se las arregla con medios corrientes.",
        "Las fortunas son corrientes.",
    ],
    "Poor": [
        "El dinero escasea.",
        "Los tiempos son duros en estas calles.",
        "Cuesta conseguir dinero.",
        "La pobreza marca el lugar.",
        "Apenas circula dinero.",
    ],
}

# Wealth of a district where nobody lives: told of the district, never of its residents
WEALTH_EMPTY_EN = {
    "Rich": [
        "It is classed as a wealthy district.",
        "It ranks as a wealthy district.",
        "Its standing is wealthy.",
    ],
    "Moderate": [
        "It is classed as a district of moderate means.",
        "It ranks as a district of moderate means.",
        "Its standing is that of moderate means.",
    ],
    "Poor": [
        "It is classed as a poor district.",
        "It ranks as a poor district.",
        "Its standing is poor.",
    ],
}
WEALTH_EMPTY_ES = {
    "Rich": [
        "Está clasificado como un distrito acomodado.",
        "Figura entre los distritos acomodados.",
        "Su posición es la de un distrito acomodado.",
    ],
    "Moderate": [
        "Está clasificado como un distrito de recursos moderados.",
        "Figura entre los distritos de recursos moderados.",
        "Su posición es la de un distrito de recursos moderados.",
    ],
    "Poor": [
        "Está clasificado como un distrito humilde.",
        "Figura entre los distritos humildes.",
        "Su posición es la de un distrito humilde.",
    ],
}

OPENINGS = 4  # identity-sentence templates per language (indices are shared)
COLOURS = 3
WEALTH_VARIANTS = 5
EMPTY_WEALTH_VARIANTS = 3

# Identity sentences. Placeholders: {name}, {a_kind}, {kind}, {tail}, {lead}, {has}
OPENING_EN = [
    "{name} is {a_kind}, {tail}.",
    "{lead}, {name} is {a_kind}.",
    "{name}, {a_kind}, {has}.",
    "The {kind} of {name} {has}.",
]
OPENING_ES = [
    "{name} es {a_kind}, {tail}.",
    "{lead}, {name} es {a_kind}.",
    "{name}, {a_kind}, {has}.",
    "El {kind} de {name} {has}.",
]
# the same, for a district whose name an earlier district of the settlement already has
OPENING_REPEAT_EN = [
    "Another district is also called {name}: {a_kind}, {tail}.",
    "{lead}, another district called {name} is {a_kind}.",
    "Another district called {name}, {a_kind}, {has}.",
    "Another {kind} also goes by the name {name} and {has}.",
]
OPENING_REPEAT_ES = [
    "Otro distrito se llama también {name}: es {a_kind}, {tail}.",
    "{lead}, otro distrito llamado {name} es {a_kind}.",
    "Otro distrito llamado {name}, {a_kind}, {has}.",
    "Otro {kind} más lleva el nombre de {name} y {has}.",
]
# districts where nobody lives
EMPTY_EN = [
    "{name} is {a_kind} where nobody lives.",
    "Nobody lives in {name}, {a_kind}.",
    "{name}, {a_kind}, has no inhabitants.",
    "The {kind} of {name} is home to no one.",
]
EMPTY_ES = [
    "{name} es {a_kind} donde no vive nadie.",
    "En {name}, {a_kind}, no vive nadie.",
    "{name}, {a_kind}, no tiene habitantes.",
    "El {kind} de {name} no cuenta con habitantes.",
]
EMPTY_REPEAT_EN = [
    "Another district called {name} is {a_kind} where nobody lives.",
    "Nobody lives in another district called {name}, {a_kind}.",
    "Another district called {name}, {a_kind}, has no inhabitants.",
    "Another {kind} also goes by the name {name} and is home to no one.",
]
EMPTY_REPEAT_ES = [
    "Otro distrito llamado {name} es {a_kind} donde no vive nadie.",
    "En otro distrito llamado {name}, {a_kind}, no vive nadie.",
    "Otro distrito llamado {name}, {a_kind}, no tiene habitantes.",
    "Otro {kind} más lleva el nombre de {name} y no cuenta con habitantes.",
]

# Size words of rolled districts: (tail, lead, has)
SIZE_EN = {
    "Small": ("with a small population", "With a small population", "has a small population"),
    "Medium": (
        "with a middling population",
        "With a middling population",
        "has a middling population",
    ),
    "Large": ("with a large population", "With a large population", "has a large population"),
}
SIZE_ES = {
    "Small": ("de población pequeña", "Con una población pequeña", "tiene una población pequeña"),
    "Medium": ("de población mediana", "Con una población mediana", "tiene una población mediana"),
    "Large": (
        "de población numerosa",
        "Con una población numerosa",
        "tiene una población numerosa",
    ),
}


def flavour_of(district: District) -> str:
    """The flavour of a district: its stored type, or the one its rolled name stands for."""
    if district.id is not None and district.type in FLAVOURS:
        return str(district.type)
    return ROLLED_FLAVOUR.get(district.name, "mixed")


def _wealth(district: District) -> str:
    return district.character if district.character in WEALTHS else "Moderate"


@dataclass(frozen=True)
class Plan:
    """The variant indices of one paragraph, shared by both languages."""

    opening: int
    colour: int
    wealth: int
    repeated_name: bool
    empty: bool


def plan_districts(districts: list[District]) -> list[Plan]:
    """Choose the variants without dice, by counting.

    The opening follows the position, the colour how many districts of the same type and wealth
    came before, the wealth sentence how many of the same wealth; so districts that share
    a type and a wealth differ in at least one of them while variants remain.
    """
    plans = []
    by_key: dict[tuple[str, str], int] = {}
    by_wealth: dict[tuple[bool, str], int] = {}
    names: set[str] = set()
    for i, district in enumerate(districts):
        empty = district.inhabitants == 0
        wealth = _wealth(district)
        key = ("empty" if empty else flavour_of(district), wealth)
        n_key = by_key.get(key, 0)
        n_wealth = by_wealth.get((empty, wealth), 0)
        by_key[key] = n_key + 1
        by_wealth[(empty, wealth)] = n_wealth + 1
        plans.append(
            Plan(
                opening=i % OPENINGS,  # consecutive districts never open alike
                colour=n_key % COLOURS,
                wealth=n_wealth % (EMPTY_WEALTH_VARIANTS if empty else WEALTH_VARIANTS),
                repeated_name=district.name in names,
                empty=empty,
            )
        )
        names.add(district.name)
    return plans


def _population(district: District, language: Language) -> tuple[str, str, str]:
    """(tail, lead, has) phrases for the inhabitants, or for the size of a rolled district."""
    n = district.inhabitants
    if n is None:
        sizes = SIZE_EN if language is Language.EN else SIZE_ES
        return sizes.get(district.population, sizes["Medium"])
    if language is Language.EN:
        if n == 1:
            return (
                "home to a single person",
                "With a single inhabitant",
                "has a single inhabitant",
            )
        return (f"home to {n} people", f"With {n} inhabitants", f"has {n} inhabitants")
    if n == 1:
        return ("donde vive una sola persona", "Con un único habitante", "tiene un único habitante")
    return (f"donde viven {n} personas", f"Con {n} habitantes", f"tiene {n} habitantes")


def district_paragraph(district: District, plan: Plan, language: Language) -> str:
    """The paragraph of one district in ``language``."""
    en = language is Language.EN
    flavour = flavour_of(district)
    name = district_name(district, language)
    if not en and district.id is None:
        name = f"«{name}»"  # a rolled Spanish name is a common noun: «Barrios bajos»
    if district.id is None:
        a_kind, kind = GENERIC_KIND[language]
    else:
        a_kind, kind = (KIND_EN if en else KIND_ES).get(flavour, GENERIC_KIND[language])
    tail, lead, has = _population(district, language)
    wealth = _wealth(district)

    if plan.empty:
        templates = (
            (EMPTY_REPEAT_EN if en else EMPTY_REPEAT_ES)
            if plan.repeated_name
            else (EMPTY_EN if en else EMPTY_ES)
        )
        wealth_sentence = (WEALTH_EMPTY_EN if en else WEALTH_EMPTY_ES)[wealth][plan.wealth]
        first = templates[plan.opening].format(name=name, a_kind=a_kind, kind=kind)
        return f"{first} {wealth_sentence}"

    templates = (
        (OPENING_REPEAT_EN if en else OPENING_REPEAT_ES)
        if plan.repeated_name
        else (OPENING_EN if en else OPENING_ES)
    )
    first = templates[plan.opening].format(
        name=name, a_kind=a_kind, kind=kind, tail=tail, lead=lead, has=has
    )
    colour = (COLOUR_EN if en else COLOUR_ES)[flavour][plan.colour]
    wealth_sentence = (WEALTH_EN if en else WEALTH_ES)[wealth][plan.wealth]
    return f"{first} {colour} {wealth_sentence}"


def district_paragraphs(districts: list[District], language: Language) -> list[str]:
    """One paragraph per district, in the order of ``districts``."""
    plans = plan_districts(districts)
    return [district_paragraph(d, p, language) for d, p in zip(districts, plans, strict=True)]
