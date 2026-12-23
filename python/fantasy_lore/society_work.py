"""What the inhabitants of a village do for a living (step 4 of the society).

The trades of the shops, services and places of worship come from ``society_roles``; here are
the rest: the work of the land, by location and by what the village produces, the crafts, trade
and the humbler jobs, each in both genders and both languages. Everything draws from the
``random.Random`` it is given.
"""

import random

from .content import PROFESSIONS_FROM, added, stable_pick, visible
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


def _w(prof: Prof, weight: int) -> tuple[Prof, int]:
    """A job of the pools that content version 11 added, with its weight."""
    return added(PROFESSIONS_FROM, (prof, weight))


def _c(prof: Prof) -> Prof:
    return added(PROFESSIONS_FROM, prof)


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

# More jobs for the young (content version 11): see ``youth_job``
_MORE_YOUTH: tuple[Prof, ...] = tuple(
    _c(x)
    for x in (
        p("page", "paje"),
        p2("errand boy", "errand girl", "recadero", "recadera"),
        p("goose herder", "pastor de gansos", "pastora de gansos"),
        p("stable hand", "mozo de cuadra", "moza de cuadra"),
        p("kitchen hand", "pinche"),
        p("water fetcher", "acarreador de agua", "acarreadora de agua"),
        p("baker's apprentice", "aprendiz de panadero", "aprendiz de panadera"),
        p("smith's apprentice", "aprendiz de herrero", "aprendiz de herrera"),
        p("weaver's apprentice", "aprendiz de tejedor", "aprendiz de tejedora"),
    )
)

# Content version 11 appends jobs to the pools of the work of the place (the same location only:
# no coast job in a village that is not on the coast)
_MORE_LOCATION: dict[str, WorkPool] = {
    "Coast": [
        _w(p("shellfish gatherer", "marisquero", "marisquera"), 2),
        _w(p("boatwright", "carpintero de ribera", "carpintera de ribera"), 2),
        _w(p("fish salter", "salador de pescado", "saladora de pescado"), 2),
        _w(p("beacon keeper", "farero", "farera"), 1),
        _w(p("beachcomber", "rebuscador de playa"), 1),
        _w(p("harbour pilot", "práctico del puerto", "práctica del puerto"), 1),
    ],
    "Forest": [
        _w(p("forester", "guardabosques"), 2),
        _w(p("sawyer", "aserrador", "aserradora"), 3),
        _w(p("bark stripper", "descortezador", "descortezadora"), 2),
        _w(p("tar burner", "alquitranero", "alquitranera"), 2),
        _w(p("forest beekeeper", "apicultor del bosque", "apicultora del bosque"), 2),
        _w(p("mushroom gatherer", "recolector de setas", "recolectora de setas"), 2),
    ],
    "Mountains": [
        _w(p("quarrier", "picapedrero", "picapedrera"), 2),
        _w(p("goatherd", "cabrero", "cabrera"), 3),
        _w(p("mountain guide", "guía de montaña"), 2),
        _w(p("pass keeper", "guardián del paso", "guardiana del paso"), 1),
        _w(p("smelter", "fundidor", "fundidora"), 1),
    ],
    "Plains": [
        _w(p("ploughman", "arador", "aradora"), 3),
        _w(p("reaper", "segador", "segadora"), 3),
        _w(p("horse breeder", "criador de caballos", "criadora de caballos"), 2),
        _w(p("hay maker", "henificador", "henificadora"), 2),
        _w(p("windmill keeper", "molinero de viento", "molinera de viento"), 1),
    ],
    "River": [
        _w(p("ford keeper", "guardián del vado", "guardiana del vado"), 2),
        _w(p("bargeman", "gabarrero", "gabarrera"), 3),
        _w(p("launderer", "lavandero", "lavandera"), 2),
        _w(p("fish trapper", "pescador de nasas", "pescadora de nasas"), 2),
        _w(p("bridge keeper", "guardián del puente", "guardiana del puente"), 1),
    ],
    "Swamp": [
        _w(p("frog catcher", "cazador de ranas", "cazadora de ranas"), 2),
        _w(p("leech gatherer", "recolector de sanguijuelas", "recolectora de sanguijuelas"), 2),
        _w(p("marsh guide", "guía de las marismas"), 2),
        _w(p("willow weaver", "mimbrero", "mimbrera"), 3),
    ],
    "Underground": [
        _w(p("cave guide", "guía de cuevas"), 2),
        _w(p("crystal cutter", "tallador de cristales", "talladora de cristales"), 2),
        _w(p("guano gatherer", "recolector de guano", "recolectora de guano"), 2),
        _w(p("tunnel warden", "guardián de los túneles", "guardiana de los túneles"), 1),
        _w(p("lichen gatherer", "recolector de líquenes", "recolectora de líquenes"), 3),
    ],
    "Valley": [
        _w(p("orchardist", "fruticultor", "fruticultora"), 3),
        _w(p("vintner", "viñador", "viñadora"), 3),
        _w(p("beekeeper", "apicultor", "apicultora"), 2),
        _w(p("dairy hand", "lechero", "lechera"), 2),
        _w(p("flax grower", "cultivador de lino", "cultivadora de lino"), 2),
    ],
    "Tundra": [
        _w(p("furrier", "peletero", "peletera"), 2),
        _w(p("reindeer herder", "pastor de renos", "pastora de renos"), 3),
        _w(p("sled maker", "fabricante de trineos"), 1),
        _w(p("fur trader", "comerciante de pieles"), 2),
        _w(p("hide scraper", "raspador de pieles", "raspadora de pieles"), 2),
    ],
    "Desert": [
        _w(p("caravan guide", "guía de caravanas"), 2),
        _w(p("camel driver", "camellero", "camellera"), 3),
        _w(p("glassmaker", "vidriero", "vidriera"), 1),
        _w(p("tent maker", "fabricante de tiendas"), 2),
        _w(p("oasis keeper", "guardián del oasis", "guardiana del oasis"), 2),
        _w(p("water carrier", "aguador", "aguadora"), 2),
    ],
}
for _place, _jobs in _MORE_LOCATION.items():
    BY_LOCATION[_place].extend(_jobs)

# More jobs for what the village produces (only the specialties that say so)
_MORE_SPECIALTY: dict[str, WorkPool] = {
    "Agriculture": [
        _w(p("ploughman", "arador", "aradora"), 3),
        _w(p("reaper", "segador", "segadora"), 3),
        _w(p("thresher", "trillador", "trilladora"), 2),
        _w(p("orchard keeper", "cuidador de huertos", "cuidadora de huertos"), 2),
    ],
    "Livestock": [
        _w(p("cowherd", "vaquero", "vaquera"), 3),
        _w(p("swineherd", "porquero", "porquera"), 3),
        _w(p("sheep shearer", "esquilador", "esquiladora"), 3),
        _w(p("goatherd", "cabrero", "cabrera"), 2),
    ],
    "Mining": [
        _w(p("smelter", "fundidor", "fundidora"), 3),
        _w(p("ore sorter", "cribador de mineral", "cribadora de mineral"), 3),
        _w(p("ore hauler", "acarreador de mineral", "acarreadora de mineral"), 3),
        _w(p("assayer", "ensayador", "ensayadora"), 1),
    ],
    "Forestry": [
        _w(p("sawyer", "aserrador", "aserradora"), 3),
        _w(p("forester", "guardabosques"), 3),
        _w(p("bark stripper", "descortezador", "descortezadora"), 2),
    ],
    "Fishing": [
        _w(p("fish salter", "salador de pescado", "saladora de pescado"), 3),
        _w(p("oarsman", "remero", "remera"), 3),
        _w(p("fish seller", "pescadero", "pescadera"), 2),
    ],
}

# More crafts, trades and humble jobs (content version 11)
_MORE_CRAFTS: tuple[Prof, ...] = tuple(
    _c(x)
    for x in (
        p("glassblower", "soplador de vidrio", "sopladora de vidrio"),
        p("parchment maker", "pergaminero", "pergaminera"),
        p("soap maker", "jabonero", "jabonera"),
        p("lime burner", "calero", "calera"),
        p("turner", "tornero", "tornera"),
        p("cutler", "cuchillero", "cuchillera"),
        p("comb maker", "peinero", "peinera"),
        p("mead brewer", "hidromelero", "hidromelera"),
        p("vinegar maker", "vinagrero", "vinagrera"),
        p("oil presser", "aceitero", "aceitera"),
        p("bell founder", "fundidor de campanas", "fundidora de campanas"),
        p("stone carver", "tallista de piedra"),
        p("glazier", "vidriero de ventanas", "vidriera de ventanas"),
        p("spoon carver", "tallador de cucharas", "talladora de cucharas"),
        p("broom maker", "escobero", "escobera"),
        p("sieve maker", "cedacero", "cedacera"),
        p("felt maker", "fabricante de fieltro"),
        p("wheelwright", "carpintero de carros", "carpintera de carros"),
        p("saddler", "guarnicionero", "guarnicionera"),
        p("wool comber", "cardador", "cardadora"),
        p("fuller", "batanero", "batanera"),
        p("tinsmith", "hojalatero", "hojalatera"),
        p("bookbinder", "encuadernador", "encuadernadora"),
        p("hatter", "sombrerero", "sombrerera"),
        p("glover", "guantero", "guantera"),
        p("cooper", "tonelero", "tonelera"),
        p("potter", "alfarero", "alfarera"),
        p("tile maker", "tejero", "tejera"),
        p("bowyer", "fabricante de arcos"),
        p("fletcher", "fabricante de flechas"),
    )
)
CRAFTS += _MORE_CRAFTS

_MORE_MERCHANT: WorkPool = [
    _w(p("cloth merchant", "mercader de telas"), 2),
    _w(p("spice merchant", "especiero", "especiera"), 1),
    _w(p("wool merchant", "lanero", "lanera"), 2),
    _w(p("horse dealer", "tratante de caballos"), 1),
    _w(p("timber merchant", "maderero", "maderera"), 1),
    _w(p("salt merchant", "mercader de sal"), 1),
    _w(p("grocer", "tendero", "tendera"), 3),
    _w(p("pawnbroker", "prendero", "prendera"), 1),
    _w(p("factor", "factor", "factora"), 1),
    _w(p("broker", "corredor", "corredora"), 2),
    _w(p("tax farmer", "recaudador de impuestos", "recaudadora de impuestos"), 1),
    _w(p("market stallholder", "puestero", "puestera"), 2),
]
_MORE_NOBLE: WorkPool = [
    _w(p2("knight", "dame", "caballero", "dama"), 1),
    _w(p("landed gentry", "hidalgo", "hidalga"), 1),
    _w(p("estate steward", "administrador de la hacienda", "administradora de la hacienda"), 1),
    _w(p2("retired knight", "retired dame", "caballero retirado", "dama retirada"), 1),
    _w(p("heir to the estate", "heredero", "heredera"), 1),
]
_MORE_POOR: WorkPool = [
    _w(p("beggar", "mendigo", "mendiga"), 2),
    _w(p("ragpicker", "trapero", "trapera"), 2),
    _w(p("firewood gatherer", "recolector de leña", "recolectora de leña"), 2),
    _w(p("gleaner", "espigador", "espigadora"), 2),
    _w(p("day labourer", "bracero", "bracera"), 3),
    _w(p("scullion", "pinche"), 2),
    _w(p("chimney sweep", "deshollinador", "deshollinadora"), 1),
    _w(p("errand runner", "recadero", "recadera"), 2),
    _w(p("gravedigger", "sepulturero", "sepulturera"), 1),
    _w(p("rat catcher", "cazador de ratas", "cazadora de ratas"), 1),
    _w(p("street singer", "cantor callejero", "cantora callejera"), 1),
]
_MORE_COMMON: WorkPool = [
    _w(p("thresher", "trillador", "trilladora"), 1),
    _w(p("hedger", "podador de setos", "podadora de setos"), 1),
    _w(p("beekeeper", "apicultor", "apicultora"), 1),
    _w(p("poultry keeper", "criador de aves", "criadora de aves"), 1),
    _w(p("pig keeper", "porquero", "porquera"), 1),
    _w(p("ditch digger", "cavador de zanjas", "cavadora de zanjas"), 1),
    _w(p("road mender", "reparador de caminos", "reparadora de caminos"), 1),
    _w(p("miller", "molinero", "molinera"), 1),
]


def pool_for(standing: str, location: str, specialty: str) -> WorkPool:
    """The jobs a household of ``standing`` has, with their weights."""
    local = visible(BY_LOCATION.get(location, [(FARMER, 4)]))
    special = BY_SPECIALTY.get(specialty)
    extra = visible(_MORE_SPECIALTY.get(specialty, []))
    if standing == "noble":
        return [(LANDOWNER, 1), *visible(_MORE_NOBLE)]
    if standing == "merchant":
        return [(MERCHANT, 6), (PEDDLER, 2), (GRAIN_DEALER, 2), *visible(_MORE_MERCHANT)]
    if standing == "craft":
        bonus = 3 if specialty == "Crafting" else 1
        crafts: WorkPool = [(c, bonus) for c in visible(CRAFTS)]
        return crafts + [(special, 2), *extra] if special is not None else crafts
    if standing == "poor":
        return (
            [(LABOURER, 5), (FARM_HAND, 5), (SERVANT, 3), (FORAGER, 2)]
            + [(w, 1) for w, _ in local]
            + list(visible(_MORE_POOR))
        )
    pool: WorkPool = [(FARMER, 6), (CARTER, 1)] + [(w, n) for w, n in local]
    if special is not None:
        pool.append((special, 6))
        pool += extra
    return pool + list(visible(_MORE_COMMON))


def youth_job(job: Prof, key: str) -> Prof:
    """The job of a young person: ``job`` (drawn with the dice of every version) or, from content
    version 11, in half of the cases one of the more jobs of the young, by a stable hash of
    ``key``; an older version has none to choose and keeps ``job``."""
    more = visible(_MORE_YOUTH)
    if not more:
        return job
    return stable_pick([job] * len(more) + list(more), key)


def choose(pool: WorkPool, rng: random.Random) -> Prof:
    return rng.choices([w for w, _ in pool], [n for _, n in pool])[0]
