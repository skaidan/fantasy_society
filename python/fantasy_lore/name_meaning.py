"""The meaning of a name in words: ``Lal'raz`` means "red meadow" / "prado rojo".

Azgaar gives the words of the meaning in English (``world_sheet.Meaning``: a pattern and its
plain words). English says them as they are. Spanish needs each word: ``TOKENS`` is the table of
the words of the live world and the common ones of Azgaar's lexicon; a meaning that has a word
this table does not know is not told in Spanish (and never half told). Nothing here draws dice.
"""

from dataclasses import dataclass

from .heraldry import plural_en, plural_es
from .i18n import Language
from .world_sheet import Meaning

# word = Spanish ; kind ; gender
#   kind: n (noun), a (adjective), d (a direction: "del norte"), u (a number)
#   gender (nouns): m, f, mp or fp (a plural noun)
TOKENS_TABLE = """
village = aldea ; n ; f
town = villa ; n ; f
city = ciudad ; n ; f
fort = fuerte ; n ; m
field = campo ; n ; m
meadow = prado ; n ; m
wood = bosque ; n ; m
farm = granja ; n ; f
heath = brezal ; n ; m
thorn = espino ; n ; m
bay = bahía ; n ; f
fox = zorro ; n ; m
rock = roca ; n ; f
salt = sal ; n ; f
hollow = hondonada ; n ; f
apple = manzano ; n ; m
grove = arboleda ; n ; f
horse = caballo ; n ; m
well = pozo ; n ; m
oak = roble ; n ; m
honey = miel ; n ; f
cape = cabo ; n ; m
camp = campamento ; n ; m
barrow = túmulo ; n ; m
island = isla ; n ; f
shore = orilla ; n ; f
cliff = acantilado ; n ; m
home = hogar ; n ; m
deer = ciervo ; n ; m
valley = valle ; n ; m
ox = buey ; n ; m
mouth = desembocadura ; n ; f
head = promontorio ; n ; m
sand = arena ; n ; f
sands = arenas ; n ; fp
harbour = puerto ; n ; m
bee = abeja ; n ; f
hawk = halcón ; n ; m
ash = fresno ; n ; m
priest = sacerdote ; n ; m
dune = duna ; n ; f
goose = ganso ; n ; m
shepherd = pastor ; n ; m
sheep = oveja ; n ; f
linden = tilo ; n ; m
garden = jardín ; n ; m
pasture = pastizal ; n ; m
crag = peñasco ; n ; m
castle = castillo ; n ; m
spring = manantial ; n ; m
market = mercado ; n ; m
mist = niebla ; n ; f
haven = refugio ; n ; m
den = guarida ; n ; f
glade = claro ; n ; m
eagle = águila ; n ; f
star = estrella ; n ; f
shadow = sombra ; n ; f
pear = peral ; n ; m
barley = cebada ; n ; f
ford = vado ; n ; m
god = dios ; n ; m
wolf = lobo ; n ; m
bear = oso ; n ; m
wall = muro ; n ; m
tower = torre ; n ; f
knight = caballero ; n ; m
hare = liebre ; n ; f
beech = haya ; n ; f
fish = pez ; n ; m
grass = hierba ; n ; f
summer = verano ; n ; m
mill = molino ; n ; m
pine = pino ; n ; m
bison = bisonte ; n ; m
ferry = barca ; n ; f
thunder = trueno ; n ; m
moss = musgo ; n ; m
lady = dama ; n ; f
yew = tejo ; n ; m
reef = arrecife ; n ; m
quarry = cantera ; n ; f
maple = arce ; n ; m
owl = búho ; n ; m
lynx = lince ; n ; m
smith = herrero ; n ; m
pearl = perla ; n ; f
mud = barro ; n ; m
hazel = avellano ; n ; m
horn = cuerno ; n ; m
glen = cañada ; n ; f
smoke = humo ; n ; m
shrine = santuario ; n ; m
berry = baya ; n ; f
inn = posada ; n ; f
wind = viento ; n ; m
pilgrim = peregrino ; n ; m
spear = lanza ; n ; f
cat = gato ; n ; m
lake = lago ; n ; m
pool = charca ; n ; f
holly = acebo ; n ; m
elm = olmo ; n ; m
tree = árbol ; n ; m
sailor = marinero ; n ; m
hop = lúpulo ; n ; m
heart = corazón ; n ; m
salmon = salmón ; n ; m
landing = embarcadero ; n ; m
hill = colina ; n ; f
hound = sabueso ; n ; m
poppy = amapola ; n ; f
hall = salón ; n ; m
poplar = álamo ; n ; m
hunter = cazador ; n ; m
frost = escarcha ; n ; f
elder = saúco ; n ; m
way = camino ; n ; m
raven = cuervo ; n ; m
dike = dique ; n ; m
rye = centeno ; n ; m
night = noche ; n ; f
sun = sol ; n ; m
stone = piedra ; n ; f
rooster = gallo ; n ; m
bone = hueso ; n ; m
barn = granero ; n ; m
nest = nido ; n ; m
gorge = garganta ; n ; f
wheat = trigo ; n ; m
fell = páramo ; n ; m
bridge = puente ; n ; m
ruin = ruina ; n ; f
temple = templo ; n ; m
church = iglesia ; n ; f
road = camino ; n ; m
river = río ; n ; m
sea = mar ; n ; m
mountain = montaña ; n ; f
stream = arroyo ; n ; m
forest = bosque ; n ; m
east = este ; d
west = oeste ; d
north = norte ; d
south = sur ; d
new = nuevo ; a
old = viejo ; a
low = bajo ; a
lower = inferior ; a
upper = superior ; a
little = pequeño ; a
broad = ancho ; a
long = largo ; a
black = negro ; a
green = verde ; a
red = rojo ; a
white = blanco ; a
grey = gris ; a
deep = profundo ; a
dark = oscuro ; a
fair = hermoso ; a
far = lejano ; a
broken = roto ; a
merry = alegre ; a
strong = fuerte ; a
yellow = amarillo ; a
great = grande ; a
bright = brillante ; a
golden = dorado ; a
burnt = quemado ; a
sweet = dulce ; a
sharp = afilado ; a
blue = azul ; a
quiet = tranquilo ; a
cold = frío ; a
lone = solitario ; a
wild = salvaje ; a
true = verdadero ; a
lost = perdido ; a
holy = sagrado ; a
dry = seco ; a
high = alto ; a
middle = medio ; a
two = dos ; u
three = tres ; u
five = cinco ; u
seven = siete ; u
nine = nueve ; u
"""


@dataclass(frozen=True)
class Token:
    word: str
    kind: str
    gender: str = "m"
    plural: bool = False


def _load() -> dict[str, Token]:
    table: dict[str, Token] = {}
    for line in TOKENS_TABLE.strip().splitlines():
        key, _, rest = line.partition("=")
        parts = [p.strip() for p in rest.split(";")]
        kind = parts[1]
        gender = parts[2] if len(parts) > 2 else "m"
        table[key.strip()] = Token(parts[0], kind, gender[0], gender.endswith("p"))
    return table


TOKENS = _load()
NUMBERS_EN = frozenset(word for word, token in TOKENS.items() if token.kind == "u")

_TONIC_A = frozenset(["águila", "haya"])


def _feminine(adjective: str) -> str:
    return adjective[:-1] + "a" if adjective.endswith("o") else adjective


def _agree(adjective: str, noun: Token) -> str:
    word = _feminine(adjective) if noun.gender == "f" else adjective
    return plural_es(word) if noun.plural else word


def _de(noun: Token) -> str:
    """``del``, ``de la``, ``de los`` or ``de las``: ``de`` and the article of the noun."""
    if noun.plural:
        return "de las" if noun.gender == "f" else "de los"
    return "de la" if noun.gender == "f" else "del"


def _the(noun: Token) -> str:
    if noun.plural:
        article = "las" if noun.gender == "f" else "los"
    else:
        article = "la" if noun.gender == "f" and noun.word not in _TONIC_A else "el"
    return f"{article} {noun.word}"


def _modified(modifier: Token, generic: Token) -> str | None:
    """``prado rojo``, ``aldea de la abeja``, ``campo del oeste``, ``nueve aldeas``."""
    if generic.kind != "n":
        return None
    if modifier.kind == "a":
        return f"{generic.word} {_agree(modifier.word, generic)}"
    if modifier.kind == "d":
        return f"{generic.word} del {modifier.word}"
    if modifier.kind == "u":
        plural = generic.word if generic.plural else plural_es(generic.word)
        return f"{modifier.word} {plural}"
    return f"{generic.word} {_de(modifier)} {modifier.word}"


def _spanish(meaning: Meaning) -> str | None:
    tokens = [TOKENS.get(word) for word in meaning.tokens]
    if any(token is None for token in tokens):
        return None
    found: list[Token] = [t for t in tokens if t is not None]
    if meaning.pattern == "feature":
        return _the(found[0]) if found[0].kind == "n" else None
    inner = _modified(found[0], found[1])
    if inner is None or meaning.pattern == "modifier-generic":
        return inner
    # compound: modifier, generic, settlement ("ciudad de la isla vieja")
    if found[2].kind != "n":
        return None
    if found[0].kind == "u":
        return f"{found[2].word} de {inner}"
    return f"{found[2].word} {_de(found[1])} {inner}"


def gloss(meaning: Meaning, language: Language) -> str | None:
    """The meaning as a phrase: ``red meadow`` / ``prado rojo``; ``None`` when Spanish lacks a word."""
    if language is Language.EN:
        if meaning.pattern == "feature":
            return f"the {meaning.tokens[0]}"
        words = list(meaning.tokens)
        if words[0] in NUMBERS_EN:  # "seven wells": the number says how many
            words[1] = plural_en(words[1])
        return " ".join(words)
    return _spanish(meaning)
