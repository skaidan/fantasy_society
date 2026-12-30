"""The pieces of the dishes (content version 22): ingredients, bases, ways of cooking and the
lines that say what is in a dish and who eats it.

A dish is a base (stew, pie, flatbread), a main ingredient and, sometimes, a way of cooking or the
name of a place. Every piece carries its conditions, so no dish needs what the place cannot have.

A condition is a list of tags of which one has to hold (empty: anywhere) and a list of tags none
of which may hold. An ingredient also lists the goods of trade that bring it: a place that makes
or buys one of them has the ingredient, whatever its land. The tags are those of the prices
(``prices.price_tags``) plus ``sea``, ``fresh`` and ``waters`` (see ``food``). All text is
original.

Spanish words that have to agree are marked: ``{lo}`` (lo, la, los, las), ``{n}`` (the n of a
plural verb) and ``{o}`` (o, a, os, as); ``{it}``, ``{is}`` and ``{s}`` agree in English.
"""

from __future__ import annotations

from dataclasses import dataclass


def _words(text: str) -> tuple[str, ...]:
    return tuple(x for x in text.split(",") if x)


@dataclass(frozen=True)
class Ingredient:
    key: str
    en: str
    es: str
    cat: str
    need: tuple[str, ...]
    avoid: tuple[str, ...]
    goods: tuple[str, ...]
    dear: bool = False  # for the tables of the rich
    cheap: bool = False  # for the poor quarter
    since: int = 1  # a later version appends with ``content.added``


# key | English | Spanish | category | one of these tags | none of these | goods | flags (r, p)
_INGREDIENTS = """
perch|perch|perca|fish|fresh|desert,underground||
trout|trout|trucha|fish|fresh|desert,hot,underground||r
pike|pike|lucio|fish|fresh|desert,underground||
carp|carp|carpa|fish|fresh|desert,tundra,underground||p
eel|eel|anguila|fish|fresh,sea|desert,tundra,underground||
crayfish|crayfish|cangrejo de río|fish|fresh|desert,tundra,underground||
herring|herring|arenque|fish|sea|||p
cod|cod|bacalao|fish|sea|hot||
mackerel|mackerel|caballa|fish|sea|||p
sardine|sardine|sardina|fish|sea|tundra||p
tuna|tuna|atún|fish|sea|tundra,cold||
sole|sole|lenguado|fish|sea|||r
monkfish|monkfish|rape|fish|sea|||
salmon|salmon|salmón|fish|fresh,sea|desert,hot||r
mussel|mussel|mejillones|fish|sea|desert||p
oyster|oyster|ostras|fish|sea|desert,tundra||r
crab|crab|cangrejo|fish|sea|||
octopus|octopus|pulpo|fish|sea|tundra,cold||
squid|squid|calamar|fish|sea|tundra||
saltfish|salt fish|pescado en salazón|fish|sea,fresh,waters||Fish|p
smoked_fish|smoked fish|pescado ahumado|fish|sea,fresh,waters||Fish|
mutton|mutton|carnero|meat|herd,highland,mountain,nomad,village|underground|Cattle,Wool|
lamb|lamb|cordero|meat|herd,highland,nomad,valley,plains|underground|Cattle,Wool|r
goat|goat|cabrito|meat|herd,mountain,desert,highland,nomad|underground||
beef|beef|ternera|meat|herd,plains,grass|desert,tundra,underground,mountain|Cattle|r
oxtail|oxtail|rabo de buey|meat|herd,plains,farm|desert,tundra,underground|Cattle|
pork|pork|cerdo|meat|farm,forest,village,urban,swamp|desert,tundra,nomad||
bacon|salt pork|tocino|meat|farm,forest,village,urban|desert,tundra,nomad|Preserved food|p
camel|camel|camello|meat|desert|cold,tundra|Camels|
horse|horsemeat|carne de caballo|meat|nomad,grass,plains|underground|Horses|p
tripe|tripe|callos|meat|herd,urban,village|underground|Cattle|p
marrow|marrowbone|tuétano|meat|herd,urban,fort|underground|Cattle|
chicken|chicken|pollo|meat|farm,village,urban,villa|tundra,underground||
duck|duck|pato|meat|swamp,fresh,farm|desert,tundra,underground||
goose|goose|ganso|meat|farm,fresh,wet|desert,underground||r
pigeon|pigeon|pichón|meat|urban,fort,villa|||
quail|quail|codorniz|meat|plains,grass,farm,valley|tundra,underground|Game|r
partridge|partridge|perdiz|meat|forest,valley,mountain,highland|underground|Game|r
venison|venison|venado|meat|forest,hunter|desert,underground|Game|r
boar|wild boar|jabalí|meat|forest,swamp,hunter|desert,tundra,underground|Game|
rabbit|rabbit|conejo|meat|forest,plains,grass,hunter,village|underground|Game|p
hare|hare|liebre|meat|plains,grass,tundra,hunter|underground|Game|
reindeer|reindeer|reno|meat|tundra|hot||
seal|seal|foca|meat|tundra|hot||
bear|bear|oso|meat|hunter,mountain,tundra|desert,hot,underground|Game|r
snail|snail|caracoles|meat|valley,swamp,wet|desert,tundra||p
frog|frog legs|ancas de rana|meat|swamp,wet|desert,tundra||
lizard|rock lizard|lagarto|meat|desert,underground|cold,tundra||p
locust|locust|langostas de campo|meat|desert,nomad|cold,tundra,sea||p
grub|cave grub|gusanos de cueva|meat|underground|||p
goose_egg|goose egg|huevos de ganso|egg|farm,fresh,wet|desert,underground||
egg|egg|huevos|egg|farm,village,urban,villa,fort,post|tundra||
seabird_egg|seabird egg|huevos de gaviota|egg|island,sea|desert||
wheat|wheat|trigo|grain|farm,plains,valley,urban,village,villa|desert,tundra,underground,mountain,cold,swamp|Grain|
barley|barley|cebada|grain||desert,tundra,underground|Grain|p
rye|rye|centeno|grain|cold,mountain,highland,forest|desert,hot,underground|Grain|p
oat|oat|avena|grain|cold,highland,mountain,wet,grass|desert,hot,underground|Grain|p
millet|millet|mijo|grain|hot,desert,grass|cold,tundra,underground|Grain|p
spelt|spelt|escanda|grain|mountain,valley,highland|desert,tundra,underground|Grain|
buckwheat|buckwheat|alforfón|grain|mountain,cold,highland|desert,hot,underground|Grain|p
rice|rice|arroz|grain|wet,swamp,hot|desert,cold,tundra,mountain,underground||
maize|maize|maíz|grain|hot,valley,farm|desert,cold,tundra,underground,mountain|Grain|
acorn|acorn meal|harina de bellota|grain|forest|desert,tundra,underground||p
chestnut_flour|chestnut flour|harina de castaña|grain|forest,mountain,valley|desert,tundra,underground||p
chickpea|chickpea|garbanzos|pulse|hot,desert,plains,valley,farm|tundra,underground|Vegetables|
lentil|lentil|lentejas|pulse|farm,plains,desert,village,urban|tundra,underground|Vegetables|p
bean|bean|alubias|pulse|farm,valley,village,urban,villa|desert,tundra,underground|Vegetables|p
pea|split pea|guisantes secos|pulse|farm,cold,village,urban,fort|desert,underground|Vegetables|p
broad_bean|broad bean|habas|pulse|farm,valley,swamp|desert,tundra,underground|Vegetables|p
turnip|turnip|nabos|root||desert,underground|Vegetables|p
carrot|carrot|zanahorias|root|farm,village,urban,valley,plains|desert,tundra,underground|Vegetables|
parsnip|parsnip|chirivías|root|cold,farm,forest,highland|desert,hot,underground|Vegetables|
beet|beet|remolacha|root|farm,plains,cold,village|desert,underground|Vegetables|p
tuber|marsh tuber|tubérculos de pantano|root|swamp,wet|desert,cold,tundra||p
desert_root|sand root|raíz de arena|root|desert|||p
cave_root|pale root|raíz pálida|root|underground|||p
onion|onion|cebolla|veg||tundra,underground|Vegetables|p
leek|leek|puerros|veg|farm,cold,valley,village,urban|desert,underground|Vegetables|
cabbage|cabbage|col|veg||desert,underground|Vegetables|p
garlic|garlic|ajo|veg||tundra,underground|Vegetables|
pumpkin|pumpkin|calabaza|veg|farm,valley,hot,village|cold,tundra,underground,desert|Vegetables|
chard|chard|acelgas|veg|farm,valley,village|desert,tundra,underground|Vegetables|p
nettle|nettle|ortigas|veg|forest,village,wet|desert,tundra,underground||p
seaweed|seaweed|algas|veg|sea|desert||p
samphire|samphire|hinojo marino|veg|sea|desert,tundra||
watercress|watercress|berros|veg|fresh|desert,tundra,underground||
cactus|cactus pad|pencas de cactus|veg|desert|cold,tundra||p
olive|olive|aceitunas|veg|hot,valley|cold,tundra,mountain,underground|Olives|
mushroom|mushroom|setas|fungus|forest,wet|desert,tundra||
cave_mushroom|cave mushroom|hongos de cueva|fungus|underground|||p
truffle|truffle|trufas|fungus|forest,valley|desert,tundra,underground||r
lichen|rock lichen|liquen de roca|fungus|tundra,mountain|hot||p
goat_milk|goat|cabra|milk|herd,mountain,desert,highland,nomad,village|underground||
sheep_milk|sheep's milk|oveja|milk|herd,highland,mountain,valley,nomad|underground|Cheese,Wool|
cow_milk|cow's milk|vaca|milk|herd,farm,plains,grass,village,urban|desert,tundra,underground|Cheese,Cattle|
camel_milk|camel milk|camella|milk|desert|cold,tundra|Camels|
mare_milk|mare's milk|yegua|milk|nomad,grass|underground|Horses|
reindeer_milk|reindeer milk|reno|milk|tundra|hot||
curd|curd cheese|requesón|dairy|herd,farm,village,urban|desert,underground|Cheese|p
cheese|cheese|queso|dairy|herd,farm,village,urban,mountain|underground|Cheese|
butter|butter|mantequilla|fat|herd,farm,highland|desert,hot,underground|Cheese|
lard|lard|manteca|fat|farm,forest,village,urban,cold|desert,nomad|Preserved food|p
oil|olive oil|aceite de oliva|fat|hot,valley|cold,tundra,underground|Olives,Oil|
tallow|mutton fat|sebo de carnero|fat|herd,mountain,nomad,tundra,underground||Cattle|p
apple|apple|manzana|fruit|valley,farm,forest,village|desert,tundra,underground|Fruit|p
pear|pear|pera|fruit|valley,farm,villa|desert,tundra,underground|Fruit|
plum|plum|ciruelas|fruit|valley,village,farm|desert,tundra,underground|Fruit|
cherry|cherry|cerezas|fruit|valley,mountain,villa|desert,tundra,underground|Fruit|r
fig|fig|higos|fruit|hot,valley|cold,tundra,underground|Fruit|
date|date|dátiles|fruit|desert|cold,tundra|Dates|
grape|grape|uvas|fruit|valley|cold,tundra,desert,underground||
quince|quince|membrillo|fruit|valley,farm|desert,tundra,underground|Fruit|
bramble|blackberry|moras|fruit|forest,village,wet|desert,tundra,underground||p
bilberry|bilberry|arándanos|fruit|forest,mountain,tundra,cold|desert,hot,underground|Fruit|
cloudberry|cloudberry|camemoros|fruit|tundra|hot||
pomegranate|pomegranate|granada|fruit|hot,desert|cold,tundra,underground|Fruit|r
orange|bitter orange|naranja amarga|fruit|hot,sea|cold,tundra,underground|Fruit|r
walnut|walnut|nueces|nut|forest,valley,farm,mountain|desert,tundra,underground||
hazelnut|hazelnut|avellanas|nut|forest,valley|desert,tundra,underground||
almond|almond|almendras|nut|hot,valley|cold,tundra,underground||r
pine_nut|pine nut|piñones|nut|forest,mountain,coast|tundra,underground||r
honey|honey|miel|sweet|forest,farm,valley,village,plains|tundra,underground|Honey|
sugar|sugar|azúcar|sweet|||Sugar|r
must|boiled grape must|arrope|sweet|valley|cold,tundra||
birch_syrup|birch syrup|savia de abedul|sweet|cold,forest,tundra|hot,desert||
thyme|thyme|tomillo|herb||tundra,underground||
rosemary|rosemary|romero|herb|hot,valley,mountain,coast|tundra,underground||
mint|mint|hierbabuena|herb|fresh,valley,village|tundra,underground||
sage|sage|salvia|herb|mountain,valley,village,urban|tundra,underground|Herbs|
dill|dill|eneldo|herb|cold,fresh,sea|desert,underground||
fennel|fennel|hinojo|herb|coast,plains,valley|tundra,underground||
juniper|juniper|enebro|herb|mountain,cold,forest,tundra|hot||
wild_herbs|hill herbs|hierbas del monte|herb|forest,mountain,highland|underground|Herbs|
cave_moss|bitter moss|musgo amargo|herb|underground|||
salt|coarse salt|sal gorda|spice|||Salt|p
pepper|black pepper|pimienta negra|spice|||Spices|r
saffron|saffron|azafrán|spice|||Spices|r
cinnamon|cinnamon|canela|spice|||Spices|r
cumin|cumin|comino|spice|hot,desert,plains||Spices|
mustard|mustard seed|mostaza en grano|spice|farm,plains,valley,village|desert,tundra,underground||
paprika|dried red pepper|pimentón|spice|hot,valley,farm|cold,tundra,underground|Spices|
vinegar|vinegar|vinagre|spice|valley||Vinegar|
"""


def _ingredient(line: str) -> Ingredient:
    key, en, es, cat, need, avoid, goods, flags = line.split("|")
    return Ingredient(
        key, en, es, cat, _words(need), _words(avoid), _words(goods), "r" in flags, "p" in flags
    )


INGREDIENTS = tuple(_ingredient(x) for x in _INGREDIENTS.strip().splitlines())


@dataclass(frozen=True)
class Base:
    key: str
    en: str
    es: str
    gender: str  # of the Spanish noun
    plural: bool  # in English
    plural_es: bool
    takes: tuple[str, ...]  # categories of the main ingredient
    group: str  # pot, oven, griddle, boil, fire, cured or cold
    sweet: bool = False
    since: int = 1


# key | English (* plural) | Spanish | gender (p: plural) | main categories | group | flags (s)
_BASES = """
stew|stew|guiso|m|fish,meat,pulse,root,fungus|pot|
broth|broth|caldo|m|fish,meat,veg,fungus|pot|
soup|soup|sopa|f|fish,veg,pulse,root,fungus|pot|
pottage|pottage|potaje|m|pulse,veg,root,grain|pot|
hotpot|hotpot|puchero|m|meat,pulse,root|pot|
porridge|porridge|gachas|fp|grain|pot|
gruel|gruel|papilla|f|grain,root|pot|p
chowder|chowder|cazuela|f|fish|pot|
ragout|ragout|estofado|m|meat,fungus,veg|pot|
mash|mash|puré|m|root,pulse,veg|pot|
mess|mess of boiled|hervido|m|root,veg,pulse,meat|pot|
jam_pot|compote|compota|f|fruit|pot|s
cream|cream pudding|natillas|fp|fruit,nut|pot|s
pie|pie|empanada|f|fish,meat,veg,fungus,dairy|oven|
pasty|pasties*|empanadillas|fp|fish,meat,veg,fungus,dairy|oven|
tart|tart|tarta|f|fruit,nut,dairy,veg|oven|
bake|bake|gratinado|m|root,veg,fish,dairy|oven|
casserole|casserole|cazuelada|f|meat,pulse,veg|oven|
loaf|loaf|hogaza|f|grain|oven|
bun|buns*|bollos|mp|grain,fruit,nut|oven|
cake|cake|bizcocho|m|fruit,nut,grain|oven|s
biscuit|biscuits*|galletas|fp|grain,nut|oven|s
flatbread|flatbread|torta|f|grain,pulse|griddle|
pancake|pancakes*|tortitas|fp|grain,pulse,root|griddle|
oatcake|griddle cakes*|tortas fritas|fp|grain,root|griddle|
omelette|omelette|tortilla|f|egg|griddle|
fritter|fritters*|buñuelos|mp|fish,veg,root,fruit,fungus|griddle|
croquette|croquettes*|croquetas|fp|fish,meat,dairy,fungus|griddle|
scramble|scramble|revuelto|m|egg,fungus,veg|griddle|
dumpling|dumplings*|albóndigas|fp|meat,fish|boil|
filled|filled pockets*|saquitos rellenos|mp|meat,fungus,dairy,veg|boil|
noodle|noodles*|fideos|mp|grain,pulse|boil|
pudding|pudding|budín|m|grain,fruit,meat|boil|
roast|roast|asado|m|meat,fish,root|fire|
skewer|skewers*|brochetas|fp|meat,fish,fungus|fire|
grill|fillets*|filetes|mp|fish,meat|fire|
chop|chops*|chuletas|fp|meat|fire|
haunch|haunch|pierna|f|meat|fire|
embers|ember-baked parcels*|envueltos a la ceniza|mp|fish,root,fungus|fire|
sausage|sausages*|salchichas|fp|meat,fish|cured|
cured|cured strips of|cecina|f|meat|cured|
pickle|pickles*|encurtidos|mp|veg,root,fish|cured|
cheese|cheese|queso|m|milk|cured|
terrine|potted paste of|paté|m|meat,fish,fungus|cured|
jerky|dried|tasajo|m|meat,fish|cured|
jam|preserve|confitura|f|fruit|cured|s
salad|salad|ensalada|f|veg,root,fruit,egg|cold|
spread|spread|pasta para untar|f|pulse,dairy,fish,nut|cold|
sweetmeat|sweetmeats*|dulces|mp|nut,fruit|cold|s
"""


def _base(line: str) -> Base:
    key, en, es, grammar, takes, group, flags = line.split("|")
    return Base(
        key,
        en.rstrip("*"),
        es,
        grammar[0],
        en.endswith("*"),
        grammar.endswith("p"),
        _words(takes),
        group,
        "s" in flags,
    )


BASES = tuple(_base(x) for x in _BASES.strip().splitlines())


@dataclass(frozen=True)
class Method:
    """A way of cooking. An adjective goes before the noun in English and right after it in
    Spanish, agreeing with it; a phrase goes after the whole name in both."""

    key: str
    groups: tuple[str, ...]
    en: str
    es: str  # masculine singular of an adjective, or the whole phrase
    es_f: str = ""  # feminine of an adjective; a phrase has none
    since: int = 1

    @property
    def adjective(self) -> bool:
        return bool(self.es_f) and " " not in self.en


# key | groups | English | Spanish (masculine) | Spanish feminine (empty: a phrase after)
_METHODS = """
smoked|cured,fire,pot|smoked|ahumado|ahumada
spiced|pot,oven,fire,cured,boil,griddle|spiced|especiado|especiada
peppered|pot,oven,fire,cured|peppery|picante|picante
slow|pot,oven|slow-cooked|meloso|melosa
thick|pot,boil|thick|espeso|espesa
sour|pot,cured,cold|sour|agrio|agria
sweetsour|pot,cold,cured,fire|sweet-and-sour|agridulce|agridulce
crisp|griddle,oven,fire|crisp|crujiente|crujiente
toasted|oven,griddle|toasted|tostado|tostada
golden|griddle,oven|golden|dorado|dorada
stuffed|oven,boil,fire,griddle|stuffed|relleno|rellena
braised|pot,oven|braised|guisado|guisada
cured_salt|cured|salt-cured|curado|curada
marinated|fire,cold,cured|marinated|adobado|adobada
rustic|pot,oven,griddle,boil,fire,cured,cold|rough-cut|rústico|rústica
aged|cured|long-aged|añejo|añeja
fresh|cold,cured|fresh|tierno|tierna
glazed|fire,oven|glazed|glaseado|glaseada
oven|oven,fire,pot|from the bread oven|al horno de leña|
embers|fire,oven,griddle|cooked in the embers|al rescoldo|
spit|fire|on the spit|al espetón|
slate|fire,griddle|seared on a hot slate|a la piedra|
clay|pot,oven,fire|sealed in clay|en olla de barro|
saltcrust|fire|in a salt crust|a la sal|
leaves|fire,oven,boil|wrapped in leaves|envuelto en hojas|envuelta en hojas
brine|cured,cold|in brine|en salmuera|
alebraise|pot,oven,fire|in ale|a la cerveza|
winebraise|pot,oven,fire|in wine|al vino|
milk|pot,oven|cooked in milk|en leche|
crock|cured|from the crock|de tinaja|
herbcrust|oven,fire|under a herb crust|con costra de hierbas|
peat|fire,cured|over a peat fire|al humo de turba|
double|oven,griddle,pot|twice-cooked|recocido|recocida
pan|griddle,fire|from the iron pan|a la sartén|
steam|boil|from the steam pot|al vapor|
"""


def _method(line: str) -> Method:
    key, groups, en, es, es_f = line.split("|")
    return Method(key, _words(groups), en, es, es_f)


METHODS = tuple(_method(x) for x in _METHODS.strip().splitlines())
# the goods a way of cooking needs: one of these tags, or a bought good
METHOD_NEEDS = {
    "alebraise": ("cerveza",),
    "winebraise": ("vino",),
    "milk": ("milk",),
    "peat": ("swamp", "wet", "tundra", "highland"),
}
# The meats that come in a whole leg or a chop, and the fish that can be cut into fillets
BIG_CUTS = frozenset(
    [
        "mutton",
        "lamb",
        "goat",
        "beef",
        "pork",
        "camel",
        "horse",
        "venison",
        "boar",
        "reindeer",
        "bear",
    ]
)
FILLET_FISH = frozenset(
    [
        "perch",
        "trout",
        "pike",
        "carp",
        "cod",
        "mackerel",
        "tuna",
        "sole",
        "monkfish",
        "salmon",
        "herring",
    ]
)
NOT_ON_FIRE = frozenset(
    ["tripe", "marrow", "oxtail", "snail", "frog", "locust", "grub", "saltfish", "smoked_fish"]
)
# The main things a base takes, when not every one of its categories will do
BASE_MAINS: dict[str, frozenset[str]] = {
    "mess": frozenset(
        [
            "turnip",
            "carrot",
            "parsnip",
            "beet",
            "tuber",
            "cabbage",
            "leek",
            "chard",
            "chickpea",
            "lentil",
            "bean",
            "pea",
            "broad_bean",
            "mutton",
            "beef",
            "pork",
            "tripe",
            "oxtail",
        ]
    ),
    "haunch": BIG_CUTS,
    "chop": BIG_CUTS - {"camel", "bear"},
    "grill": BIG_CUTS | FILLET_FISH | {"chicken", "duck", "goose"},
    "cured": BIG_CUTS,
    "jerky": BIG_CUTS | {"cod", "tuna", "mackerel", "herring", "pike", "salmon"},
    "sausage": BIG_CUTS | {"bacon", "duck", "pike", "cod", "salmon", "trout"},
}
FIRE_BASES = frozenset({"roast", "skewer"})


def takes(base: Base, main: Ingredient) -> bool:
    """Whether a dish of this base can be made with this main thing."""
    if main.cat not in base.takes:
        return False
    if base.key in FIRE_BASES and main.key in NOT_ON_FIRE:
        return False
    allowed = BASE_MAINS.get(base.key)
    return allowed is None or main.key in allowed


# Ways that would repeat the ingredient ("smoked smoked fish")
METHOD_SKIPS = {"smoked": ("smoked_fish",), "peat": ("smoked_fish",), "cured_salt": ("saltfish",)}

# What goes with the main thing: the categories of a savoury dish and of a sweet one
SAVOURY_SIDES = ("root", "veg", "herb", "spice", "fat", "fungus", "pulse")
SWEET_SIDES = ("sweet", "nut", "spice", "fat", "fruit")
SWEET_SPICES = ("cinnamon", "saffron")


@dataclass(frozen=True)
class Line:
    need: tuple[str, ...]
    en: str
    es: str
    since: int = 1


def lines(text: str) -> tuple[Line, ...]:
    """``tags || English || Spanish``, one a row."""
    found = []
    for row in text.strip().splitlines():
        need, en, es = (x.strip() for x in row.split("||"))
        found.append(Line(_words(need), en, es))
    return tuple(found)


# What is in it: {a} and {b} are the two other things
CONTENTS = lines(
    """
 || With {a} and {b} || Lleva{n} {a} y {b}
 || Made with {a} and a little {b} || Se hace{n} con {a} y un poco de {b}
 || {A} and plenty of {b} go into {them} || Lleva{n} {a} y {b} a manos llenas
 || Flavoured with {a}, finished with {b} || Se prepara{n} con {a} y se remata{n} con {b}
 || Seasoned with {a} and {b} || Se adereza{n} con {a} y {b}
 || Nothing but {a}, {b} and patience || No lleva{n} más que {a}, {b} y paciencia
 || The secret, they say, is the {a} and the {b} || Dicen que el secreto está en añadir {a} y {b}
 || Served with {a} and {b} on the side || Se sirve{n} con {a} y {b} aparte
"""
)

# Who eats it and when; {it} agrees with the dish
STAPLE = lines(
    """
 || eaten at noon by those who work outdoors || {lo} come a mediodía quien trabaja al aire libre
 || what most households put on the table at dusk || es lo que casi todas las casas ponen a la mesa al anochecer
 || a breakfast that lasts until midday || un desayuno que aguanta hasta el mediodía
 || made in one big batch at the start of the week || se hace{n} en gran cantidad al empezar la semana
 || sold hot from doorways on cold mornings || se vende{n} en las puertas las mañanas frías, recién hech{o}
 || nobody here grows tired of {it}, or admits to it || aquí nadie se cansa de {el}, o nadie lo confiesa
 || the first thing offered to a traveller || es lo primero que se ofrece a quien llega de viaje
 || children learn to make {it} before they learn their letters || los niños aprenden a hacer{lo} antes que las letras
 || eaten standing up, between one job and the next || se come{n} de pie, entre una faena y la siguiente
 || every family swears its own way is the right one || cada familia jura que su receta es la buena
 || a supper for the days when there is no time to cook || cena para los días en que no hay tiempo de cocinar
 port || the dockhands buy {it} by the bowl at the quay || los estibadores {lo} compran a pie de muelle
 sea || the boat crews take {it} with them when they put out || las tripulaciones se {lo} llevan al hacerse a la mar
 mine || the miners carry {it} down in a cloth bundle || los mineros {lo} bajan al pozo envueltos en un paño
 farm || eaten in the fields at harvest time || se come{n} en el campo en tiempo de siega
 herd || the shepherds take {it} up to the pastures || los pastores se {lo} suben a los pastos
 nomad || eaten from one shared dish on the ground || se come{n} de una fuente común puesta en el suelo
 forest || woodcutters warm {it} over their own small fires || los leñadores {lo} recalientan en sus propias hogueras
 fort || the soldiers of the watch get {it} twice a week || la guardia {lo} recibe dos veces por semana
 post || what the carters ask for when they unhitch || es lo que piden los carreteros en cuanto desenganchan
 big || sold from stalls until the lamps go out || se vende{n} en los puestos hasta que se apagan los faroles
 cold || eaten as hot as the mouth can bear || se come{n} quemando, según sale{n} del fuego
 hot || left to cool and eaten in the shade || se deja{n} enfriar y se come{n} a la sombra
 village || shared with the neighbours whenever there is enough || se comparte{n} con los vecinos cuando sobra{n}
"""
)

RICH = lines(
    """
 || a dish of the good houses, served on their best plates || plato de las casas acomodadas, que {lo} sirven en su mejor vajilla
 || what a wealthy host sets out to impress a guest || es lo que un anfitrión rico saca para impresionar
 || ordered days ahead by those who can pay || quien puede pagar{lo} {lo} encarga con días de antelación
 || served at the tables where nobody counts the coins || se sirve{n} en las mesas donde nadie cuenta las monedas
 || the cooks of the rich quarter compete over {it} || los cocineros del barrio rico compiten por hacer{lo} mejor
 || eaten late, by candlelight, after business is done || se come{n} tarde, a la luz de las velas, cerrados los tratos
 || a wedding in a fine family is not complete without {it} || no hay boda de buena familia sin {el}
 || merchants close their largest deals over {it} || los mercaderes cierran sus mayores tratos con {el} delante
"""
)

POOR = lines(
    """
 || cheap and filling, the food of the poor quarter || cuesta{n} poco y llena{n} mucho: es comida de barrio pobre
 || sold by the ladle where coins are few || se vende{n} por cazos donde escasean las monedas
 || made from whatever is left at the end of the day || se hace{n} con lo que queda al acabar el día
 || what a family eats in a lean week || es lo que come una familia en las semanas flacas
 || the poorest households stretch {it} over two days || las casas más pobres {lo} estiran dos días
 || day labourers buy {it} on credit until pay day || los jornaleros {lo} compran fiado hasta el día de cobro
 || nobody boasts of {it}, and many would miss {it} || nadie presume de {el} y muchos {lo} echarían de menos
 || cooked over a shared fire in the lanes || se hace{n} en un fuego compartido en los callejones
"""
)

FESTIVE = lines(
    """
 || eaten during {f} and seldom at any other time || se come{n} durante «{f}» y casi nunca fuera de esas fechas
 || no table goes without {it} during {f} || no falta{n} en ninguna mesa durante «{f}»
 || the whole street cooks {it} together for {f} || toda la calle {lo} prepara junta para «{f}»
 || saved up for, and eaten during {f} || se ahorra para poder comer{lo} en «{f}»
 || sold from trestles while {f} lasts || se vende{n} en tableros mientras dura «{f}»
 || the eldest at the table gets the first helping during {f} || durante «{f}» el primero en probar{lo} es el más viejo de la mesa
"""
)
