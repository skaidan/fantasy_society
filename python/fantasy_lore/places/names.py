"""Names of notable places, as (English, Spanish) pairs built with their grammar.

Nouns carry their gender and adjectives their masculine and feminine forms, so the Spanish
article and agreement are always right ("El Yunque Frío", "La Jarra Afortunada"). Pair ``k``
of a pool is the same name in both languages.
"""

from ..i18n import NUMBERS_EN, NUMBERS_ES, article_es

# noun: (English, Spanish, gender); a plural noun: (English plural, Spanish plural, gender)
Noun = tuple[str, str, str]

# adjective: (English, Spanish masculine, Spanish feminine)
Adj = tuple[str, str, str]

NUMBERS = [(NUMBERS_EN[n].capitalize(), NUMBERS_ES[n].capitalize()) for n in (2, 3, 7, 9)]


def _a(en: str, es: str, es_f: str | None = None) -> Adj:
    if es_f is None:
        es_f = es[:-1] + "a" if es.endswith("o") else es
    return (en, es, es_f)


def _of_article(gender: str, plural: bool = False) -> str:
    if gender == "m" and not plural:
        return "del"
    return f"de {article_es(gender, plural=plural)}"


def adjective_names(nouns: list[Noun], adjectives: list[Adj]) -> list[tuple[str, str]]:
    """ "The Drunken Stag" / "El Ciervo Borracho" for every noun and adjective."""
    names = []
    for noun_en, noun_es, gender in nouns:
        for adj_en, adj_m, adj_f in adjectives:
            adj_es = adj_m if gender == "m" else adj_f
            names.append(
                (
                    f"The {adj_en} {noun_en}",
                    f"{article_es(gender, capital=True)} {noun_es} {adj_es}",
                )
            )
    return names


def numbered_names(plurals: list[Noun]) -> list[tuple[str, str]]:
    """ "The Three Candles" / "Las Tres Velas"."""
    return [
        (
            f"The {num_en} {noun_en}",
            f"{article_es(gender, plural=True, capital=True)} {num_es} {noun_es}",
        )
        for noun_en, noun_es, gender in plurals
        for num_en, num_es in NUMBERS
    ]


def tails(nouns: list[Noun], adjectives: list[Adj], plurals: list[Noun]) -> list[tuple[str, str]]:
    """The end of "Shrine of the Quiet Candle" / "Santuario de la Vela Callada"."""
    result = []
    for noun_en, noun_es, gender in nouns:
        for adj_en, adj_m, adj_f in adjectives:
            adj_es = adj_m if gender == "m" else adj_f
            result.append(
                (
                    f"the {adj_en} {noun_en}",
                    f"{_of_article(gender)} {noun_es} {adj_es}",
                )
            )
    for noun_en, noun_es, gender in plurals:
        for num_en, num_es in NUMBERS:
            result.append(
                (
                    f"the {num_en} {noun_en}",
                    f"{_of_article(gender, True)} {num_es} {noun_es}",
                )
            )
    return result


COMMON_ADJECTIVES: list[Adj] = [
    _a("Quiet", "Callado"),
    _a("Patient", "Paciente"),
    _a("Open", "Abierto"),
    _a("Forgotten", "Olvidado"),
    _a("Gentle", "Suave"),
    _a("Faithful", "Fiel"),
    _a("Humble", "Humilde"),
    _a("Hidden", "Oculto"),
    _a("Bright", "Luminoso"),
]

# -- pools per family --------------------------------------------------------------------

NAMES: dict[str, list[tuple[str, str]]] = {}

NAMES["tavern"] = adjective_names(
    [
        ("Stag", "Ciervo", "m"),
        ("Barrel", "Barril", "m"),
        ("Boar", "Jabalí", "m"),
        ("Crow", "Cuervo", "m"),
        ("Lantern", "Linterna", "f"),
        ("Goat", "Cabra", "f"),
        ("Kettle", "Caldero", "m"),
        ("Fox", "Zorro", "m"),
        ("Owl", "Lechuza", "f"),
        ("Mug", "Jarra", "f"),
    ],
    [
        _a("Drunken", "Borracho"),
        _a("Laughing", "Risueño"),
        _a("Crooked", "Torcido"),
        _a("Hungry", "Hambriento"),
        _a("Gilded", "Dorado"),
        _a("Sleepy", "Dormilón", "Dormilona"),
        _a("Lucky", "Afortunado"),
        _a("Rusty", "Oxidado"),
    ],
) + numbered_names(
    [
        ("Barrels", "Barriles", "m"),
        ("Mugs", "Jarras", "f"),
        ("Crows", "Cuervos", "m"),
        ("Lanterns", "Linternas", "f"),
        ("Goats", "Cabras", "f"),
    ]
)

NAMES["inn"] = adjective_names(
    [
        ("Lamp", "Lámpara", "f"),
        ("Pillow", "Almohada", "f"),
        ("Key", "Llave", "f"),
        ("Hearth", "Hogar", "m"),
        ("Candle", "Vela", "f"),
        ("Door", "Puerta", "f"),
        ("Moon", "Luna", "f"),
        ("Bell", "Campana", "f"),
        ("Roof", "Tejado", "m"),
        ("Wagon", "Carreta", "f"),
        ("Heron", "Garza", "f"),
        ("Swan", "Cisne", "m"),
    ],
    [
        _a("Open", "Abierto"),
        _a("Quiet", "Tranquilo"),
        _a("Warm", "Cálido"),
        _a("Weary", "Cansado"),
        _a("Last", "Último"),
        _a("Green", "Verde"),
        _a("Faithful", "Fiel"),
        _a("Wandering", "Errante"),
        _a("Silver", "Plateado"),
        _a("Late", "Tardío"),
    ],
) + numbered_names(
    [
        ("Lamps", "Lámparas", "f"),
        ("Keys", "Llaves", "f"),
        ("Doors", "Puertas", "f"),
        ("Candles", "Velas", "f"),
    ]
)

NAMES["smith"] = adjective_names(
    [
        ("Anvil", "Yunque", "m"),
        ("Hammer", "Martillo", "m"),
        ("Bellows", "Fuelle", "m"),
        ("Horseshoe", "Herradura", "f"),
        ("Spark", "Chispa", "f"),
        ("Ember", "Brasa", "f"),
        ("Crucible", "Crisol", "m"),
        ("Chain", "Cadena", "f"),
        ("Nail", "Clavo", "m"),
        ("Flame", "Llama", "f"),
        ("File", "Lima", "f"),
    ],
    [
        _a("Cold", "Frío"),
        _a("Black", "Negro"),
        _a("Patient", "Paciente"),
        _a("Ringing", "Sonoro"),
        _a("Heavy", "Pesado"),
        _a("Bent", "Torcido"),
        _a("Red", "Rojo"),
        _a("Honest", "Honrado"),
        _a("Stubborn", "Terco"),
        _a("Silent", "Silencioso"),
    ],
) + numbered_names(
    [
        ("Anvils", "Yunques", "m"),
        ("Hammers", "Martillos", "m"),
        ("Horseshoes", "Herraduras", "f"),
        ("Nails", "Clavos", "m"),
    ]
)

NAMES["healer"] = adjective_names(
    [
        ("Mortar", "Mortero", "m"),
        ("Willow", "Sauce", "m"),
        ("Poppy", "Amapola", "f"),
        ("Thistle", "Cardo", "m"),
        ("Dove", "Paloma", "f"),
        ("Bandage", "Venda", "f"),
        ("Herb", "Hierba", "f"),
        ("Sprig", "Ramita", "f"),
        ("Bowl", "Cuenco", "m"),
        ("Needle", "Aguja", "f"),
        ("Fern", "Helecho", "m"),
        ("Honey", "Miel", "f"),
    ],
    [
        _a("Gentle", "Suave"),
        _a("Patient", "Paciente"),
        _a("Green", "Verde"),
        _a("White", "Blanco"),
        _a("Quiet", "Callado"),
        _a("Kind", "Amable"),
        _a("Steady", "Firme"),
        _a("Sweet", "Dulce"),
        _a("Calm", "Sereno"),
        _a("Open", "Abierto"),
    ],
) + numbered_names(
    [
        ("Herbs", "Hierbas", "f"),
        ("Doves", "Palomas", "f"),
        ("Bowls", "Cuencos", "m"),
        ("Needles", "Agujas", "f"),
    ]
)

_RITE_NOUNS: list[Noun] = [
    ("Dawn", "Aurora", "f"),
    ("Bell", "Campana", "f"),
    ("Lamp", "Lámpara", "f"),
    ("Candle", "Vela", "f"),
    ("Flame", "Llama", "f"),
    ("Door", "Puerta", "f"),
    ("Stone", "Piedra", "f"),
    ("Star", "Estrella", "f"),
    ("Harvest", "Cosecha", "f"),
    ("Lantern", "Linterna", "f"),
    ("Rain", "Lluvia", "f"),
    ("Seed", "Semilla", "f"),
    ("Oak", "Roble", "m"),
    ("Hand", "Mano", "f"),
    ("Veil", "Velo", "m"),
]

_RITE_PLURALS: list[Noun] = [
    ("Candles", "Velas", "f"),
    ("Bells", "Campanas", "f"),
    ("Lamps", "Lámparas", "f"),
    ("Stones", "Piedras", "f"),
    ("Stars", "Estrellas", "f"),
]

NAMES["temple"] = tails(_RITE_NOUNS, COMMON_ADJECTIVES[:6], _RITE_PLURALS)

NAMES["shrine"] = tails(_RITE_NOUNS[3:], COMMON_ADJECTIVES[2:], _RITE_PLURALS)

NAMES["grove"] = adjective_names(
    [
        ("Oak", "Roble", "m"),
        ("Willow", "Sauce", "m"),
        ("Ash", "Fresno", "m"),
        ("Birch", "Abedul", "m"),
        ("Yew", "Tejo", "m"),
        ("Elm", "Olmo", "m"),
        ("Hawthorn", "Espino", "m"),
        ("Pine", "Pino", "m"),
        ("Cedar", "Cedro", "m"),
        ("Maple", "Arce", "m"),
        ("Linden", "Tilo", "m"),
        ("Rowan", "Serbal", "m"),
    ],
    [
        _a("Whispering", "Susurrante"),
        _a("Old", "Viejo"),
        _a("Silent", "Silencioso"),
        _a("Green", "Verde"),
        _a("Leaning", "Inclinado"),
        _a("Hollow", "Hueco"),
        _a("Tall", "Alto"),
        _a("Patient", "Paciente"),
    ],
)

NAMES["bank"] = adjective_names(
    [
        ("Scale", "Balanza", "f"),
        ("Coin", "Moneda", "f"),
        ("Key", "Llave", "f"),
        ("Ledger", "Libro", "m"),
        ("Vault", "Cámara", "f"),
        ("Purse", "Bolsa", "f"),
        ("Seal", "Sello", "m"),
        ("Lock", "Cerradura", "f"),
        ("Abacus", "Ábaco", "m"),
        ("Chest", "Cofre", "m"),
    ],
    [
        _a("Honest", "Honrado"),
        _a("Patient", "Paciente"),
        _a("Heavy", "Pesado"),
        _a("Golden", "Dorado"),
        _a("Careful", "Cuidadoso"),
        _a("Silver", "Plateado"),
        _a("Steady", "Firme"),
    ],
)

NAMES["scribe"] = adjective_names(
    [
        ("Quill", "Pluma", "f"),
        ("Inkwell", "Tintero", "m"),
        ("Scroll", "Rollo", "m"),
        ("Page", "Página", "f"),
        ("Margin", "Margen", "m"),
        ("Seal", "Sello", "m"),
        ("Candle", "Vela", "f"),
        ("Raven", "Cuervo", "m"),
        ("Letter", "Carta", "f"),
    ],
    [
        _a("Careful", "Cuidadoso"),
        _a("Patient", "Paciente"),
        _a("Blue", "Azul"),
        _a("Faithful", "Fiel"),
        _a("Dry", "Seco"),
        _a("Clear", "Claro"),
        _a("Quiet", "Callado"),
    ],
)

NAMES["library"] = adjective_names(
    [
        ("Shelf", "Estante", "m"),
        ("Lamp", "Lámpara", "f"),
        ("Ladder", "Escalera", "f"),
        ("Bookmark", "Marcapáginas", "m"),
        ("Page", "Página", "f"),
        ("Candle", "Vela", "f"),
        ("Owl", "Lechuza", "f"),
        ("Spine", "Lomo", "m"),
        ("Volume", "Volumen", "m"),
    ],
    [
        _a("Patient", "Paciente"),
        _a("Dusty", "Polvoriento"),
        _a("Open", "Abierto"),
        _a("Quiet", "Callado"),
        _a("Lost", "Perdido"),
        _a("Faithful", "Fiel"),
        _a("Long", "Largo"),
    ],
)

NAMES["mage"] = adjective_names(
    [
        ("Star", "Estrella", "f"),
        ("Mirror", "Espejo", "m"),
        ("Prism", "Prisma", "m"),
        ("Crystal", "Cristal", "m"),
        ("Lantern", "Linterna", "f"),
        ("Compass", "Brújula", "f"),
        ("Moth", "Polilla", "f"),
        ("Key", "Llave", "f"),
        ("Cauldron", "Caldero", "m"),
        ("Comet", "Cometa", "m"),
    ],
    [
        _a("Curious", "Curioso"),
        _a("Silver", "Plateado"),
        _a("Hidden", "Oculto"),
        _a("Restless", "Inquieto"),
        _a("Quiet", "Callado"),
        _a("Blue", "Azul"),
        _a("Wandering", "Errante"),
    ],
)

NAMES["stables"] = adjective_names(
    [
        ("Horseshoe", "Herradura", "f"),
        ("Mule", "Mula", "f"),
        ("Saddle", "Silla", "f"),
        ("Bridle", "Brida", "f"),
        ("Hoof", "Casco", "m"),
        ("Stirrup", "Estribo", "m"),
        ("Pony", "Poni", "m"),
        ("Mare", "Yegua", "f"),
        ("Colt", "Potro", "m"),
    ],
    [
        _a("Stubborn", "Terco"),
        _a("Patient", "Paciente"),
        _a("Sure", "Seguro"),
        _a("Early", "Temprano"),
        _a("Dusty", "Polvoriento"),
        _a("Faithful", "Fiel"),
        _a("Proud", "Orgulloso"),
    ],
)

NAMES["travel"] = adjective_names(
    [
        ("Wheel", "Rueda", "f"),
        ("Milestone", "Mojón", "m"),
        ("Lantern", "Linterna", "f"),
        ("Compass", "Brújula", "f"),
        ("Wagon", "Carreta", "f"),
        ("Boot", "Bota", "f"),
        ("Staff", "Bastón", "m"),
        ("Signpost", "Poste", "m"),
        ("Satchel", "Zurrón", "m"),
    ],
    [
        _a("Long", "Largo"),
        _a("Faithful", "Fiel"),
        _a("Dusty", "Polvoriento"),
        _a("Patient", "Paciente"),
        _a("Sure", "Seguro"),
        _a("Early", "Temprano"),
        _a("Wandering", "Errante"),
    ],
)

NAMES["food"] = adjective_names(
    [
        ("Loaf", "Hogaza", "f"),
        ("Sack", "Saco", "m"),
        ("Ladle", "Cucharón", "m"),
        ("Larder", "Despensa", "f"),
        ("Basket", "Cesta", "f"),
        ("Sheaf", "Gavilla", "f"),
        ("Millstone", "Muela", "f"),
        ("Oven", "Horno", "m"),
        ("Barrel", "Barril", "m"),
    ],
    [
        _a("Full", "Lleno"),
        _a("Warm", "Cálido"),
        _a("Honest", "Honrado"),
        _a("Fair", "Justo"),
        _a("Early", "Temprano"),
        _a("Golden", "Dorado"),
        _a("Generous", "Generoso"),
    ],
)

NAMES["stores"] = adjective_names(
    [
        ("Ledger", "Registro", "m"),
        ("Lantern", "Linterna", "f"),
        ("Crate", "Cajón", "m"),
        ("Scale", "Balanza", "f"),
        ("Key", "Llave", "f"),
        ("Ruler", "Regla", "f"),
        ("Cart", "Carro", "m"),
        ("Sack", "Saco", "m"),
        ("Shelf", "Estante", "m"),
    ],
    [
        _a("Careful", "Cuidadoso"),
        _a("Full", "Lleno"),
        _a("Steady", "Firme"),
        _a("Fair", "Justo"),
        _a("Honest", "Honrado"),
        _a("Patient", "Paciente"),
        _a("Prudent", "Prudente"),
    ],
)

NAMES["craft"] = adjective_names(
    [
        ("Thread", "Hilo", "m"),
        ("Chisel", "Cincel", "m"),
        ("Needle", "Aguja", "f"),
        ("Thimble", "Dedal", "m"),
        ("Plane", "Cepillo", "m"),
        ("Loom", "Telar", "m"),
        ("Awl", "Lezna", "f"),
        ("Mallet", "Mazo", "m"),
        ("Shuttle", "Lanzadera", "f"),
        ("Spindle", "Huso", "m"),
    ],
    [
        _a("Patient", "Paciente"),
        _a("Steady", "Firme"),
        _a("Fine", "Fino"),
        _a("Clever", "Ingenioso"),
        _a("Sharp", "Afilado"),
        _a("Careful", "Cuidadoso"),
        _a("Proud", "Orgulloso"),
    ],
)

NAMES["guards"] = adjective_names(
    [
        ("Shield", "Escudo", "m"),
        ("Spear", "Lanza", "f"),
        ("Lantern", "Linterna", "f"),
        ("Bell", "Campana", "f"),
        ("Wolf", "Lobo", "m"),
        ("Hound", "Sabueso", "m"),
        ("Banner", "Estandarte", "m"),
        ("Helm", "Yelmo", "m"),
        ("Torch", "Antorcha", "f"),
    ],
    [
        _a("Steady", "Firme"),
        _a("Faithful", "Fiel"),
        _a("Grey", "Gris"),
        _a("Patient", "Paciente"),
        _a("Watchful", "Vigilante"),
        _a("Stern", "Severo"),
        _a("Loyal", "Leal"),
    ],
)

NAMES["intrigue"] = adjective_names(
    [
        ("Whisper", "Susurro", "m"),
        ("Mask", "Máscara", "f"),
        ("Lock", "Cerradura", "f"),
        ("Shadow", "Sombra", "f"),
        ("Key", "Llave", "f"),
        ("Cat", "Gato", "m"),
        ("Glove", "Guante", "m"),
        ("Cloak", "Capa", "f"),
        ("Moth", "Polilla", "f"),
    ],
    [
        _a("Silent", "Silencioso"),
        _a("Grey", "Gris"),
        _a("Hooded", "Encapuchado"),
        _a("Crooked", "Torcido"),
        _a("Velvet", "Aterciopelado"),
        _a("Quiet", "Callado"),
        _a("Black", "Negro"),
    ],
)
