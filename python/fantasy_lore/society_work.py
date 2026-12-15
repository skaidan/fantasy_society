"""What the inhabitants of a village do for a living (step 4 of the society).

The trades of the shops, services and places of worship come from ``society_roles``; here are
the rest: the work of the land, by location and by what the village produces, the crafts, trade
and the humbler jobs, each in both genders and both languages. Everything draws from the
``random.Random`` it is given.
"""

import random

from .society_roles import Prof, p, p2

LABOURER = p2("labourer", "labourer", "peón", "peona")
FARM_HAND = p2("farm hand", "farm hand", "jornalero", "jornalera")
SERVANT = p2("servant", "servant", "criado", "criada")
FORAGER = p2("forager", "forager", "recolector", "recolectora")
FARMER = p2("farmer", "farmer", "labrador", "labradora")
CARTER = p2("carter", "carter", "carretero", "carretera")
HERDER = p2("herder", "herder", "pastor", "pastora")
APPRENTICE = p("apprentice", "aprendiz")
MERCHANT = p("merchant", "comerciante")
PEDDLER = p2("peddler", "peddler", "buhonero", "buhonera")
GRAIN_DEALER = p("grain dealer", "tratante de grano")
LANDOWNER = p("landowner", "terrateniente")
RETIRED = p2("retired", "retired", "retirado", "retirada")

WorkPool = list[tuple[Prof, int]]

# Work of the place, by the label of the location
BY_LOCATION: dict[str, WorkPool] = {
    "Coast": [
        (p2("fisher", "fisher", "pescador", "pescadora"), 5),
        (p2("sailor", "sailor", "marinero", "marinera"), 3),
        (p2("net mender", "net mender", "remendón de redes", "remendona de redes"), 2),
        (p2("salt worker", "salt worker", "salinero", "salinera"), 2),
    ],
    "Forest": [
        (p2("woodcutter", "woodcutter", "leñador", "leñadora"), 5),
        (p2("charcoal burner", "charcoal burner", "carbonero", "carbonera"), 3),
        (p2("hunter", "hunter", "cazador", "cazadora"), 3),
    ],
    "Mountains": [
        (HERDER, 5),
        (p2("miner", "miner", "minero", "minera"), 4),
        (p2("stonecutter", "stonecutter", "cantero", "cantera"), 2),
    ],
    "Plains": [(FARMER, 4), (HERDER, 2), (FARM_HAND, 2)],
    "River": [
        (p2("fisher", "fisher", "pescador", "pescadora"), 4),
        (p2("ferryman", "ferrywoman", "barquero", "barquera"), 3),
        (FARMER, 2),
    ],
    "Swamp": [
        (p2("reed cutter", "reed cutter", "cortador de juncos", "cortadora de juncos"), 4),
        (p2("peat cutter", "peat cutter", "turbero", "turbera"), 3),
        (p2("eel catcher", "eel catcher", "pescador de anguilas", "pescadora de anguilas"), 3),
    ],
    "Underground": [
        (p2("mushroom grower", "mushroom grower", "cultivador de setas", "cultivadora de setas"), 5),
        (p2("miner", "miner", "minero", "minera"), 4),
        (p2("lamp tender", "lamp tender", "encargado de las lámparas", "encargada de las lámparas"), 2),
    ],
    "Valley": [
        (FARMER, 4),
        (p2("gardener", "gardener", "hortelano", "hortelana"), 3),
        (HERDER, 2),
    ],
    "Tundra": [
        (p2("hunter", "hunter", "cazador", "cazadora"), 4),
        (HERDER, 4),
        (p2("trapper", "trapper", "trampero", "trampera"), 3),
    ],
    "Desert": [
        (HERDER, 5),
        (p2("well digger", "well digger", "pocero", "pocera"), 3),
        (p2("date grower", "date grower", "cultivador de dátiles", "cultivadora de dátiles"), 2),
    ],
}  # fmt: skip

# Work that what the village produces asks for, by the label of the specialty
BY_SPECIALTY: dict[str, Prof] = {
    "Agriculture": FARMER,
    "Livestock": HERDER,
    "Mining": p2("miner", "miner", "minero", "minera"),
    "Forestry": p2("woodcutter", "woodcutter", "leñador", "leñadora"),
    "Fishing": p2("fisher", "fisher", "pescador", "pescadora"),
}

CRAFTS: tuple[Prof, ...] = (
    p2("cobbler", "cobbler", "zapatero", "zapatera"),
    p2("rope maker", "rope maker", "cordelero", "cordelera"),
    p2("dyer", "dyer", "tintorero", "tintorera"),
    p2("spinner", "spinner", "hilandero", "hilandera"),
    p2("thatcher", "thatcher", "techador", "techadora"),
    p2("brewer", "brewer", "cervecero", "cervecera"),
    p2("cheesemaker", "cheesemaker", "quesero", "quesera"),
    p2("tanner", "tanner", "curtidor", "curtidora"),
    p2("basket maker", "basket maker", "cestero", "cestera"),
    p2("candle maker", "candle maker", "cerero", "cerera"),
)

YOUTH: tuple[Prof, ...] = (APPRENTICE, SERVANT, HERDER, FARM_HAND)


def pool_for(standing: str, location: str, specialty: str) -> WorkPool:
    """The jobs a household of ``standing`` has, with their weights."""
    local = BY_LOCATION.get(location, [(FARMER, 4)])
    special = BY_SPECIALTY.get(specialty)
    if standing == "noble":
        return [(LANDOWNER, 1)]
    if standing == "merchant":
        return [(MERCHANT, 6), (PEDDLER, 2), (GRAIN_DEALER, 2)]
    if standing == "craft":
        bonus = 3 if specialty == "Crafting" else 1
        crafts: WorkPool = [(c, bonus) for c in CRAFTS]
        return crafts + [(special, 2)] if special is not None else crafts
    if standing == "poor":
        return [(LABOURER, 5), (FARM_HAND, 5), (SERVANT, 3), (FORAGER, 2)] + [
            (w, 1) for w, _ in local
        ]
    pool: WorkPool = [(FARMER, 6), (CARTER, 1)] + [(w, n) for w, n in local]
    if special is not None:
        pool.append((special, 6))
    return pool


def choose(pool: WorkPool, rng: random.Random) -> Prof:
    return rng.choices([w for w, _ in pool], [n for _, n in pool])[0]
