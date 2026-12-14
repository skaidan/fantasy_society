"""Names of factions, as (English, Spanish) pairs built with their grammar.

Like the names of the notable places they are common words: the noun carries its gender and
the adjective its two Spanish forms, so the article and the agreement are always right ("The
Grey Ledger" / "El Libro Gris", "The Red Door" / "La Puerta Roja"). Pair ``k`` of a pool is
the same name in both languages.
"""

from .places_names import Adj, Noun, _a, adjective_names, numbered_names

ADJECTIVES: list[Adj] = [
    _a("Grey", "Gris"),
    _a("Red", "Rojo"),
    _a("Black", "Negro"),
    _a("White", "Blanco"),
    _a("Golden", "Dorado"),
    _a("Silver", "Plateado"),
    _a("Green", "Verde"),
    _a("Old", "Viejo"),
    _a("Steady", "Firme"),
    _a("Patient", "Paciente"),
    _a("Quiet", "Callado"),
    _a("Faithful", "Fiel"),
]

NOUNS: dict[str, list[Noun]] = {
    "guild": [
        ("Hammer", "Martillo", "m"), ("Anvil", "Yunque", "m"), ("Shuttle", "Lanzadera", "f"),
        ("Chisel", "Cincel", "m"), ("Loom", "Telar", "m"), ("Plane", "Cepillo", "m"),
        ("Awl", "Lezna", "f"),
    ],
    "merchants": [
        ("Scale", "Balanza", "f"), ("Ledger", "Libro", "m"), ("Coin", "Moneda", "f"),
        ("Key", "Llave", "f"), ("Wagon", "Carreta", "f"), ("Seal", "Sello", "m"),
        ("Purse", "Bolsa", "f"),
    ],
    "noble": [
        ("Crown", "Corona", "f"), ("Banner", "Estandarte", "m"), ("Rose", "Rosa", "f"),
        ("Tower", "Torre", "f"), ("Lion", "León", "m"), ("Oak", "Roble", "m"),
        ("Sword", "Espada", "f"),
    ],
    "temple": [
        ("Candle", "Vela", "f"), ("Lamp", "Lámpara", "f"), ("Bell", "Campana", "f"),
        ("Door", "Puerta", "f"), ("Star", "Estrella", "f"), ("Flame", "Llama", "f"),
        ("Book", "Libro", "m"),
    ],
    "criminal": [
        ("Raven", "Cuervo", "m"), ("Shadow", "Sombra", "f"), ("Dagger", "Daga", "f"),
        ("Mask", "Máscara", "f"), ("Rat", "Rata", "f"), ("Moth", "Polilla", "f"),
        ("Fox", "Zorro", "m"),
    ],
    "guard": [
        ("Shield", "Escudo", "m"), ("Horn", "Cuerno", "m"), ("Spear", "Lanza", "f"),
        ("Hound", "Perro", "m"), ("Wall", "Muro", "m"), ("Lantern", "Linterna", "f"),
        ("Gate", "Portón", "m"),
    ],
    "scholars": [
        ("Quill", "Pluma", "f"), ("Inkwell", "Tintero", "m"), ("Owl", "Lechuza", "f"),
        ("Page", "Página", "f"), ("Compass", "Compás", "m"), ("Scroll", "Pergamino", "m"),
        ("Lens", "Lente", "f"),
    ],
    "popular": [
        ("Torch", "Antorcha", "f"), ("Loaf", "Hogaza", "f"), ("Fist", "Puño", "m"),
        ("Voice", "Voz", "f"), ("Hearth", "Hogar", "m"), ("Spark", "Chispa", "f"),
        ("Drum", "Tambor", "m"),
    ],
    "farmers": [
        ("Sheaf", "Gavilla", "f"), ("Plough", "Arado", "m"), ("Well", "Pozo", "m"),
        ("Scythe", "Hoz", "f"), ("Barn", "Granero", "m"), ("Furrow", "Surco", "m"),
        ("Ox", "Buey", "m"),
    ],
    "caravaneers": [
        ("Wheel", "Rueda", "f"), ("Road", "Camino", "m"), ("Mule", "Mula", "f"),
        ("Yoke", "Yugo", "m"), ("Milestone", "Hito", "m"), ("Compass", "Brújula", "f"),
        ("Tent", "Tienda", "f"),
    ],
    "veterans": [
        ("Scar", "Cicatriz", "f"), ("Drum", "Tambor", "m"), ("Helm", "Yelmo", "m"),
        ("Boot", "Bota", "f"), ("Standard", "Insignia", "f"), ("Pike", "Pica", "f"),
        ("Brazier", "Brasero", "m"),
    ],
    "household": [
        ("Key", "Llave", "f"), ("Candlestick", "Candelero", "m"), ("Table", "Mesa", "f"),
        ("Hearth", "Hogar", "m"), ("Broom", "Escoba", "f"), ("Chair", "Silla", "f"),
        ("Pantry", "Despensa", "f"),
    ],
    "burghers": [
        ("Bridge", "Puente", "m"), ("Clock", "Reloj", "m"), ("Keystone", "Clave", "f"),
        ("Weathervane", "Veleta", "f"), ("Fountain", "Fuente", "f"), ("Cobblestone", "Adoquín", "m"),
        ("Roof", "Tejado", "m"),
    ],
    "court": [
        ("Mirror", "Espejo", "m"), ("Plume", "Pluma", "f"), ("Fan", "Abanico", "m"),
        ("Sceptre", "Cetro", "m"), ("Ring", "Anillo", "m"), ("Curtain", "Cortina", "f"),
        ("Swan", "Cisne", "m"),
    ],
}  # fmt: skip

PLURALS: dict[str, list[Noun]] = {
    "guild": [("Hammers", "Martillos", "m")],
    "merchants": [("Keys", "Llaves", "f")],
    "noble": [("Roses", "Rosas", "f")],
    "temple": [("Candles", "Velas", "f")],
    "criminal": [("Ravens", "Cuervos", "m")],
    "guard": [("Lanterns", "Linternas", "f")],
    "scholars": [("Pages", "Páginas", "f")],
    "popular": [("Torches", "Antorchas", "f")],
    "farmers": [("Sheaves", "Gavillas", "f")],
    "caravaneers": [("Wheels", "Ruedas", "f")],
    "veterans": [("Scars", "Cicatrices", "f")],
    "household": [("Keys", "Llaves", "f")],
    "burghers": [("Bridges", "Puentes", "m")],
    "court": [("Mirrors", "Espejos", "m")],
}

NAMES: dict[str, list[tuple[str, str]]] = {
    kind: adjective_names(nouns, ADJECTIVES) + numbered_names(PLURALS[kind])
    for kind, nouns in NOUNS.items()
}
