"""One short paragraph per district, in English and Spanish, for every settlement type.

Only what is stored is told: the name, the type, the wealth (``character``), the size
(``population``) and the exact ``inhabitants`` when the district comes from a city profile.
The type and the wealth give generic colour, never specific facts. Districts that were rolled
have no type: their flavour comes from their name through ``ROLLED`` (which also stores the
Spanish article and the number), and they are named with an article ("The Harbor", "El
Puerto"). Names of a map are proper names: never translated, never used to infer anything.

Every flavour and wealth has its own complete sentences (``BODIES``, English and Spanish side
by side, so index ``k`` says the same in both). A sentence has a ``{name}`` slot and one slot
for the population: ``{app}`` (an aside after the name, ", with 545 inhabitants,") or
``{tail}`` (a closing clause, "; 545 people live there"). The variant is chosen without dice,
by counting what the settlement already used, so no two districts read the same while variants
remain and neighbours do not take the same shape.
"""

import hashlib
import re
from collections.abc import Sequence
from dataclasses import dataclass

from .city_profile import DISTRICT_TYPES
from .content import added, current, since, visible
from .district_lore_10 import MODERATE_10
from .district_lore_12 import MORE_12
from .i18n import Language, district_name
from .models import District

# Flavours: the types of a profile plus two that rolled names can name outright
FLAVOURS = (*DISTRICT_TYPES, "harbor", "military")

# Rolled districts have no type: name -> (flavour, Spanish article, plural)
ROLLED = {
    "Noble Quarter": ("noble", "El", False),
    "Merchant District": ("merchant", "El", False),
    "Common District": ("residential", "El", False),
    "Harbor": ("harbor", "El", False),
    "Temple Quarter": ("temple", "El", False),
    "Craftsman District": ("craftsman", "El", False),
    "Market Square": ("merchant", "La", False),
    "Slums": ("residential", "Los", True),
    "Administrative Center": ("administrative", "El", False),
    "Military Quarter": ("military", "El", False),
}
ROLLED_FLAVOUR = {name: flavour for name, (flavour, _, _) in ROLLED.items()}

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
    "harbor": ("a harbor district", "harbor district"),
    "military": ("a military district", "military district"),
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
    "harbor": ("un distrito portuario", "distrito portuario"),
    "military": ("un distrito militar", "distrito militar"),
}

# Complete sentences per (flavour, wealth), as (English, Spanish) pairs. "[is|are]" agrees with
# a plural name ("The Slums"); only the residential sentences need it.
BODIES: dict[tuple[str, str], list[tuple[str, str]]] = {
    ("noble", "Rich"): [
        (
            "{name}{app} lives in the shadow of old titles, and money shows plainly.",
            "{name}{app} vive a la sombra de sus títulos, y el dinero se nota por todas partes.",
        ),
        (
            "{name} is where rank and fortune meet{tail}.",
            "{name} es donde se dan la mano el rango y la fortuna{tail}.",
        ),
        (
            "{name}{app} carries its rank lightly, with plenty of money behind it.",
            "{name}{app} lleva su rango con soltura, con mucho dinero detrás.",
        ),
    ],
    ("noble", "Moderate"): [
        (
            "{name}{app} holds on to its titles, though the money is only moderate.",
            "{name}{app} conserva sus títulos, aunque el dinero es solo moderado.",
        ),
        (
            "{name} is a place of rank, though not of great riches{tail}.",
            "{name} es un lugar de rango, aunque no de grandes riquezas{tail}.",
        ),
        (
            "{name}{app} keeps up the manners of rank on an ordinary income.",
            "{name}{app} mantiene los modales del rango con unos ingresos corrientes.",
        ),
    ],
    ("noble", "Poor"): [
        (
            "{name}{app} still has its titles, but little money to go with them.",
            "{name}{app} conserva sus títulos, pero con poco dinero que los acompañe.",
        ),
        (
            "{name} is a seat of rank fallen on hard times{tail}.",
            "{name} es un lugar de rango venido a menos{tail}.",
        ),
        (
            "{name}{app} clings to old privilege while its purse runs thin.",
            "{name}{app} se aferra a los viejos privilegios mientras la bolsa se vacía.",
        ),
    ],
    ("merchant", "Rich"): [
        (
            "{name}{app} lives by trade and has grown rich on it.",
            "{name}{app} vive del comercio y ha hecho fortuna con él.",
        ),
        (
            "{name} has prospered on trade, and it shows{tail}.",
            "{name} ha prosperado con el comercio, y se nota{tail}.",
        ),
        (
            "{name}{app} is a place of brisk, profitable business.",
            "{name}{app} es un lugar de negocios ágiles y provechosos.",
        ),
    ],
    ("merchant", "Moderate"): [
        (
            "{name}{app} lives by trade and earns enough to keep going.",
            "{name}{app} vive pendiente del comercio y saca de él lo justo para mantenerse.",
        ),
        (
            "{name} makes its living from buying and selling, without getting rich{tail}.",
            "{name} se gana la vida comprando y vendiendo, sin enriquecerse{tail}.",
        ),
        (
            "{name}{app} does steady business and keeps its head above water.",
            "{name}{app} hace negocios sin sobresaltos y se mantiene a flote.",
        ),
        (
            "{name} buys and sells for a fair return{tail}.",
            "{name} compra y vende por un beneficio razonable{tail}.",
        ),
        (
            "{name} lives on commerce and ordinary profits{tail}.",
            "{name} vive del comercio y de beneficios corrientes{tail}.",
        ),
        (
            "{name}{app} trades steadily and lives comfortably enough on it.",
            "{name}{app} comercia con regularidad y vive de ello sin apuros.",
        ),
    ],
    ("merchant", "Poor"): [
        (
            "{name}{app} depends on trade, but there is little profit in it.",
            "{name}{app} depende del comercio, que le deja poco beneficio.",
        ),
        (
            "{name} trades hard for small returns{tail}.",
            "{name} comercia con esfuerzo para ganar poco{tail}.",
        ),
        (
            "{name}{app} gets by on small deals and thin margins.",
            "{name}{app} sobrevive a base de pequeños tratos y márgenes escasos.",
        ),
    ],
    ("craftsman", "Rich"): [
        (
            "{name}{app} is a place of skilled hands, and good work has made it prosperous.",
            "{name}{app} es un lugar de manos hábiles, y el buen oficio lo ha hecho próspero.",
        ),
        (
            "{name} is prized for its skilled trades and paid well for them{tail}.",
            "{name} es apreciado por sus oficios y cobra bien por ellos{tail}.",
        ),
        (
            "{name}{app} turns craft into comfortable wealth.",
            "{name}{app} convierte el oficio en una riqueza holgada.",
        ),
    ],
    ("craftsman", "Moderate"): [
        (
            "{name}{app} lives by skilled work and makes a fair living at it.",
            "{name}{app} vive de los oficios y se gana con ellos un sustento digno.",
        ),
        (
            "{name} works with its hands and earns a modest, steady wage{tail}.",
            "{name} trabaja con las manos y cobra un jornal modesto pero seguro{tail}.",
        ),
        (
            "{name}{app} is a place of workshops and ordinary means.",
            "{name}{app} es un lugar de talleres y medios corrientes.",
        ),
        (
            "{name} earns its bread with skilled hands{tail}.",
            "{name} se gana el pan con manos hábiles{tail}.",
        ),
    ],
    ("craftsman", "Poor"): [
        (
            "{name}{app} has good craftsmen, but their work pays little.",
            "{name}{app} tiene buenos artesanos, pero su trabajo se paga poco.",
        ),
        (
            "{name} works hard at its crafts for very little money{tail}.",
            "{name} trabaja duro en sus oficios por muy poco dinero{tail}.",
        ),
        (
            "{name}{app} makes things well and sells them cheap.",
            "{name}{app} hace las cosas bien y las vende baratas.",
        ),
    ],
    ("residential", "Rich"): [
        (
            "{name}{app} [is|are] a place of fine homes and quiet comfort.",
            "{name}{app} [es|son] un lugar de buenas casas y comodidad tranquila.",
        ),
        (
            "{name} [offers|offer] comfortable living to those who can afford it{tail}.",
            "{name} [ofrece|ofrecen] una vida cómoda a quien puede pagarla{tail}.",
        ),
        (
            "{name}{app} [is|are] almost all well-kept homes.",
            "{name}{app} apenas [tiene|tienen] otra cosa que viviendas bien cuidadas.",
        ),
    ],
    ("residential", "Moderate"): [
        (
            "{name}{app} [is|are] mostly homes, lived in without fuss.",
            "{name}{app} [es|son] ante todo un lugar de viviendas, donde se vive sin sobresaltos.",
        ),
        (
            "{name} [houses|house] ordinary households on ordinary means{tail}.",
            "{name} [alberga|albergan] hogares corrientes con medios corrientes{tail}.",
        ),
        (
            "{name}{app} [is|are] a quiet place to live, with just enough to go round.",
            "{name}{app} [es|son] un lugar tranquilo donde vivir, con lo justo para todos.",
        ),
        (
            "{name}{app} [is|are] a place to live rather than to work, and [gets|get] by without worry.",
            "{name}{app} [es|son] más un lugar donde vivir que donde trabajar, y [sale|salen] adelante sin apuros.",
        ),
    ],
    ("residential", "Poor"): [
        (
            "{name}{app} [gives|give] shelter to people with very little money.",
            "{name}{app} [da|dan] techo a gente con muy poco dinero.",
        ),
        (
            "{name} [is|are] all homes and hard times{tail}.",
            "{name} [reúne|reúnen] viviendas humildes y muchas estrecheces{tail}.",
        ),
        (
            "{name}{app} [makes|make] do with very little.",
            "{name}{app} [se las arregla|se las arreglan] con muy poco.",
        ),
    ],
    ("mixed", "Rich"): [
        (
            "{name}{app} mixes homes, trade and craft, and all of it pays well.",
            "{name}{app} mezcla viviendas, comercio y oficios, y todo ello rinde bien.",
        ),
        (
            "{name} has a bit of everything and money to spare{tail}.",
            "{name} tiene de todo un poco y dinero de sobra{tail}.",
        ),
        ("{name}{app} is varied and well off.", "{name}{app} es variado y acomodado."),
    ],
    ("mixed", "Moderate"): [
        (
            "{name}{app} mixes homes, workshops and trade without any of them standing out.",
            "{name}{app} mezcla viviendas, talleres y comercio sin que nada destaque.",
        ),
        ("{name} has a little of everything{tail}.", "{name} tiene un poco de todo{tail}."),
        (
            "{name}{app} is neither one thing nor another, and gets by.",
            "{name}{app} no es ni una cosa ni la otra, y va tirando.",
        ),
        (
            "{name} answers to no single trade{tail}.",
            "{name} no depende de un solo oficio{tail}.",
        ),
        (
            "{name}{app} gives ordinary people ordinary work.",
            "{name}{app} da trabajo corriente a gente corriente.",
        ),
        (
            "{name}{app} is a patchwork of uses where life is plain but bearable.",
            "{name}{app} es un mosaico de usos donde la vida es sencilla pero llevadera.",
        ),
        ("{name} lives off a little of everything{tail}.", "{name} vive de un poco de todo{tail}."),
        (
            "{name}{app} is plain and busy, with enough to live on.",
            "{name}{app} es sencillo y trajinado, con lo suficiente para vivir.",
        ),
        (
            "{name} ticks along, neither rich nor poor{tail}.",
            "{name} sigue su curso, ni rico ni pobre{tail}.",
        ),
        (
            "{name}{app} earns its keep from whatever comes along.",
            "{name}{app} se gana el pan con lo que va saliendo.",
        ),
    ],
    ("mixed", "Poor"): [
        (
            "{name}{app} mixes homes and work, and neither pays much.",
            "{name}{app} mezcla viviendas y trabajo, y nada de ello da mucho dinero.",
        ),
        (
            "{name} has a little of everything and not much money{tail}.",
            "{name} tiene de todo un poco y poco dinero{tail}.",
        ),
        ("{name}{app} is varied and hard up.", "{name}{app} es variado y anda escaso de dinero."),
    ],
    ("industrial", "Rich"): [
        (
            "{name}{app} runs on industry, and industry has paid it well.",
            "{name}{app} funciona a base de industria, y la industria le ha pagado bien.",
        ),
        (
            "{name} makes things in bulk and makes money doing it{tail}.",
            "{name} produce en cantidad y gana dinero con ello{tail}.",
        ),
        (
            "{name}{app} is a prosperous place of heavy work.",
            "{name}{app} es un lugar próspero de trabajo duro.",
        ),
    ],
    ("industrial", "Moderate"): [
        (
            "{name}{app} lives by industry and earns a fair wage from it.",
            "{name}{app} vive de la industria y saca de ella un jornal razonable.",
        ),
        (
            "{name} is given over to production, on ordinary means{tail}.",
            "{name} se dedica a producir, con medios corrientes{tail}.",
        ),
        (
            "{name}{app} works steadily and is paid steadily.",
            "{name}{app} trabaja con constancia y cobra con regularidad.",
        ),
    ],
    ("industrial", "Poor"): [
        (
            "{name}{app} labours hard in industry for little pay.",
            "{name}{app} trabaja duro en la industria por poca paga.",
        ),
        (
            "{name} lives by hard industrial work and has little to show for it{tail}.",
            "{name} vive del duro trabajo industrial y apenas saca nada de él{tail}.",
        ),
        (
            "{name}{app} works a great deal and is short of money.",
            "{name}{app} trabaja mucho y anda escaso de dinero.",
        ),
    ],
    ("temple", "Rich"): [
        (
            "{name}{app} lives for its faith, and faith has made it rich.",
            "{name}{app} vive para su fe, y la fe lo ha enriquecido.",
        ),
        (
            "{name} is a wealthy place of worship{tail}.",
            "{name} es un próspero lugar de culto{tail}.",
        ),
        (
            "{name}{app} keeps its devotion in comfort.",
            "{name}{app} vive su devoción con holgura.",
        ),
    ],
    ("temple", "Moderate"): [
        (
            "{name}{app} lives by its faith, on modest means.",
            "{name}{app} vive de su fe, con medios modestos.",
        ),
        (
            "{name} turns on its faith, and there is enough to go round{tail}.",
            "{name} gira en torno a su fe, y hay lo suficiente para todos{tail}.",
        ),
        (
            "{name}{app} is quiet, devout and comfortable enough.",
            "{name}{app} es tranquilo y devoto, y vive sin apuros.",
        ),
    ],
    ("temple", "Poor"): [
        (
            "{name}{app} has its faith and little else.",
            "{name}{app} tiene su fe y poco más.",
        ),
        ("{name} is devout and poor{tail}.", "{name} es devoto y pobre{tail}."),
        (
            "{name}{app} gives its faith more than it can afford.",
            "{name}{app} da a su fe más de lo que puede permitirse.",
        ),
    ],
    ("administrative", "Rich"): [
        (
            "{name}{app} lives by offices and procedure, and offices are well paid.",
            "{name}{app} vive de los cargos y los trámites, y los cargos se pagan bien.",
        ),
        (
            "{name} is a well-funded seat of administration{tail}.",
            "{name} es una sede administrativa bien dotada{tail}.",
        ),
        (
            "{name}{app} governs from comfort.",
            "{name}{app} administra desde la holgura.",
        ),
    ],
    ("administrative", "Moderate"): [
        (
            "{name}{app} lives by administration and official business, on a steady salary.",
            "{name}{app} vive de la administración y los asuntos oficiales, con sueldo fijo.",
        ),
        (
            "{name} is where the paperwork gets done{tail}.",
            "{name} es donde se despacha el papeleo{tail}.",
        ),
        (
            "{name}{app} keeps the machinery of government running, for ordinary pay.",
            "{name}{app} mantiene en marcha la maquinaria del gobierno, por un sueldo corriente.",
        ),
    ],
    ("administrative", "Poor"): [
        (
            "{name}{app} handles official business on a poor budget.",
            "{name}{app} despacha los asuntos oficiales con un presupuesto escaso.",
        ),
        (
            "{name} is an administrative district short of funds{tail}.",
            "{name} es un distrito administrativo escaso de fondos{tail}.",
        ),
        (
            "{name}{app} shuffles papers for poor wages.",
            "{name}{app} mueve papeles por sueldos míseros.",
        ),
    ],
    ("harbor", "Rich"): [
        (
            "{name}{app} lives from the sea and the trade it brings, and prospers.",
            "{name}{app} vive del mar y del comercio que trae, y prospera.",
        ),
        (
            "{name} has grown rich on seagoing trade{tail}.",
            "{name} se ha enriquecido con el comercio marítimo{tail}.",
        ),
        (
            "{name}{app} faces the sea and does well by it.",
            "{name}{app} mira al mar y le saca buen provecho.",
        ),
    ],
    ("harbor", "Moderate"): [
        (
            "{name}{app} lives from the sea and the trade it brings, without getting rich.",
            "{name}{app} vive del mar y del comercio que trae, sin enriquecerse.",
        ),
        (
            "{name} makes a fair living from the sea and what it brings{tail}.",
            "{name} se gana un sustento digno con el mar y lo que trae{tail}.",
        ),
        (
            "{name}{app} follows the sea and earns an ordinary living.",
            "{name}{app} vive con la vista en el mar y gana un sustento corriente.",
        ),
    ],
    ("harbor", "Poor"): [
        (
            "{name}{app} lives from the sea, and the sea pays little.",
            "{name}{app} vive del mar, y el mar paga poco.",
        ),
        (
            "{name} is a seafaring district with little money{tail}.",
            "{name} es un distrito marinero con poco dinero{tail}.",
        ),
        (
            "{name}{app} scrapes a living from the sea and the trade it brings.",
            "{name}{app} se saca el sustento del mar y del comercio que trae.",
        ),
    ],
    ("military", "Rich"): [
        (
            "{name}{app} is a place of military life, and a well-funded one.",
            "{name}{app} es un lugar de vida militar, bien dotado.",
        ),
        (
            "{name} keeps military order, and has the money to pay for it{tail}.",
            "{name} guarda el orden militar, y tiene dinero para pagarlo{tail}.",
        ),
        (
            "{name}{app} lives by discipline and has the funds for it.",
            "{name}{app} vive de la disciplina y tiene fondos para ella.",
        ),
    ],
    ("military", "Moderate"): [
        (
            "{name}{app} lives by discipline and duty, on ordinary pay.",
            "{name}{app} vive de la disciplina y el deber, con una paga corriente.",
        ),
        (
            "{name} is shaped by military life and kept on a steady budget{tail}.",
            "{name} se rige por la vida militar, con un presupuesto regular{tail}.",
        ),
        (
            "{name}{app} keeps order on ordinary means.",
            "{name}{app} mantiene el orden con medios corrientes.",
        ),
    ],
    ("military", "Poor"): [
        (
            "{name}{app} lives by duty on short pay.",
            "{name}{app} vive del deber con paga escasa.",
        ),
        (
            "{name} is a military district with a lean purse{tail}.",
            "{name} es un distrito militar de bolsa flaca{tail}.",
        ),
        (
            "{name}{app} keeps discipline despite the lack of money.",
            "{name}{app} mantiene la disciplina pese a la falta de dinero.",
        ),
    ],
}

# A district nobody lives in: ({name}, {mid} = name inside a sentence, {desc} = kind and wealth)
EMPTY_EN = [
    "Nobody lives in {mid}, {desc}, which stands empty.",
    "{name} is {desc} that nobody calls home.",
    "{name}, {desc}, has no inhabitants.",
    "{name} stands empty: {desc}, with nobody living in it.",
]
EMPTY_ES = [
    "Nadie vive en {mid}, {desc}, que permanece vacío.",
    "{name} es {desc} en el que no vive nadie.",
    "{name}, {desc}, no tiene habitantes.",
    "{name} está vacío: {desc} sin un solo habitante.",
]

# Content version 10 tells no wealth for a district of moderate wealth (see ``district_lore_10``)
for _flavour, _pairs in MODERATE_10.items():
    BODIES[_flavour, "Moderate"] += [added(10, pair) for pair in _pairs]

# Content version 12 adds sentences to every rich and poor pool and to the moderate ones of version 10
for _key, _pairs in MORE_12.items():
    BODIES[_key] += _pairs

EMPTY_WORDS_EN = {"Rich": "wealthy", "Moderate": "modest means", "Poor": "poor"}
EMPTY_WORDS_ES = {"Rich": "acomodado", "Moderate": "medios modestos", "Poor": "pobre"}

SIZE_WORD_EN = {"Small": "small", "Medium": "middling", "Large": "large"}
SIZE_WORD_ES = {"Small": "pequeña", "Medium": "mediana", "Large": "numerosa"}

_PLACEHOLDER = re.compile(r"\{\w+\}|\[[^|\]]*\|[^\]]*\]")


def matches(template: str, text: str) -> bool:
    """Whether ``text`` was written from ``template`` (slots stand for any text)."""
    parts = []
    last = 0
    for found in _PLACEHOLDER.finditer(template):
        parts.append(re.escape(template[last : found.start()]))
        token = found.group()
        if token.startswith("{"):
            parts.append(".+?")
        else:
            parts.append("(?:" + "|".join(re.escape(x) for x in token[1:-1].split("|")) + ")")
        last = found.end()
    parts.append(re.escape(template[last:]))
    return re.fullmatch("".join(parts), text) is not None


def flavour_of(district: District) -> str:
    """The flavour of a district: its stored type, or the one its rolled name stands for."""
    if district.id is not None and district.type in FLAVOURS:
        return str(district.type)
    if district.id is None and district.name in ROLLED:
        return ROLLED[district.name][0]
    return "mixed"


def variants_of(key: tuple[str, str]) -> Sequence[tuple[str, str]]:
    """The sentences of a flavour and wealth that the content version may draw; from version 10
    a district of moderate wealth uses only the sentences that say nothing of its means."""
    variants = visible(BODIES[key])
    if key[1] == "Moderate" and current() >= 10:
        return [v for v in variants if since(v) >= 10]
    return variants


def tells_wealth(wealth: str) -> bool:
    """Whether the text names a wealth: always before content version 10, then only when it is
    rich or poor."""
    return wealth != "Moderate" or current() < 10


def _wealth(district: District) -> str:
    return district.character if district.character in WEALTHS else "Moderate"


def _start(names: str, key: tuple[str, str], size: int) -> int:
    """Where the sentences of a flavour and wealth start in this settlement: the first one before
    content version 12 (so the first district of a kind always read the same sentence), and from
    then on a stable hash of the district names, so the new sentences are read too."""
    if current() < 12:
        return 0
    digest = hashlib.sha256(f"{names}/{key[0]}/{key[1]}".encode()).digest()
    return int.from_bytes(digest[:8], "big") % size


def _is_tail(template: str) -> bool:
    return "{tail}" in template


@dataclass(frozen=True)
class Plan:
    """The variant indices of one paragraph, shared by both languages."""

    body: int  # sentence of its flavour and wealth
    app: int  # shape of the population aside
    tail: int  # shape of the population closing clause
    opening: int  # sentence of an empty district
    repeat: int  # how many districts before it share the name
    empty: bool


def plan_districts(districts: list[District]) -> list[Plan]:
    """Choose the variants without dice, by counting.

    The sentence is the first one of the flavour and wealth that this settlement has not used
    yet, starting from how many came before and preferring a different shape (aside or closing
    clause) than the previous district; the population wording and the empty openings rotate
    with the position.
    """
    plans = []
    names = "|".join(d.name for d in districts)
    used: dict[tuple[str, str], set[int]] = {}
    seen: dict[str, int] = {}
    previous_tail: bool | None = None
    for i, district in enumerate(districts):
        empty = district.inhabitants == 0
        key = (flavour_of(district), _wealth(district))
        taken = used.setdefault(key, set())
        variants = variants_of(key)
        body = 0
        if not empty:
            start = _start(names, key, len(variants)) + len(taken)
            order = [(start + k) % len(variants) for k in range(len(variants))]
            fresh = [k for k in order if k not in taken] or order
            body = next((k for k in fresh if _is_tail(variants[k][0]) != previous_tail), fresh[0])
            taken.add(body)
            previous_tail = _is_tail(variants[body][0])
        plans.append(
            Plan(
                body=body,
                app=i % 2,
                tail=i % 3,
                opening=i % len(visible(EMPTY_EN)),
                repeat=seen.get(district.name, 0),
                empty=empty,
            )
        )
        seen[district.name] = seen.get(district.name, 0) + 1
    return plans


def _size_phrases(district: District, language: Language, plan: Plan) -> tuple[str, str]:
    """(app, tail) wording of the inhabitants, or of the size of a rolled district."""
    n = district.inhabitants
    en = language is Language.EN
    if n is None:
        if en:
            size = SIZE_WORD_EN.get(district.population, "middling")
            apps = [f", with a {size} population,", f", of {size} size,"]
            tails = [
                f"; [its|their] population is {size}",
                f"; [it has|they have] a {size} population",
                f"; the population is {size}",
            ]
        else:
            size = SIZE_WORD_ES.get(district.population, "mediana")
            apps = [f", de población {size},", f", con una población {size},"]
            tails = [
                f"; su población es {size}",
                f"; [tiene|tienen] una población {size}",
                f"; la población es {size}",
            ]
    elif n == 1:
        if en:
            apps = [", with a single inhabitant,", ", home to one person,"]
            tails = [
                "; a single person lives there",
                "; it has a single inhabitant",
                "; it is home to one person",
            ]
        else:
            apps = [", de un único habitante,", ", donde vive una sola persona,"]
            tails = [
                "; allí vive una sola persona",
                "; tiene un único habitante",
                "; cuenta con un único habitante",
            ]
    elif en:
        apps = [f", with {n} inhabitants,", f", home to {n} people,"]
        tails = [
            f"; {n} people live there",
            f"; it has {n} inhabitants",
            f"; it is home to {n} people",
        ]
    else:
        apps = [f", de {n} habitantes,", f", donde viven {n} personas,"]
        tails = [
            f"; allí viven {n} personas",
            f"; tiene {n} habitantes",
            f"; cuenta con {n} habitantes",
        ]
    return apps[plan.app], tails[plan.tail]


def _names(district: District, plan: Plan, language: Language) -> tuple[str, str, bool]:
    """(name opening a sentence, name inside one, plural) of a district."""
    en = language is Language.EN
    name = district_name(district, language)
    if plan.repeat:
        if en:
            ordinal = {1: "A second", 2: "A third"}.get(plan.repeat, "Another")
            start = f"{ordinal} district called {name}"
        else:
            start = f"Otro distrito llamado {name}"
        return start, start[0].lower() + start[1:], False
    if district.id is None and district.name in ROLLED:
        _, article, plural = ROLLED[district.name]
        start = f"The {name}" if en else f"{article} {name}"
        return start, start[0].lower() + start[1:], plural
    return name, name, False


def _agree(text: str, plural: bool) -> str:
    return re.sub(r"\[([^|\]]*)\|([^\]]*)\]", lambda m: m[2] if plural else m[1], text)


def _empty_description(district: District, language: Language) -> str:
    kinds = KIND_EN if language is Language.EN else KIND_ES
    a_kind, kind = kinds[flavour_of(district)]
    wealth = _wealth(district)
    if not tells_wealth(wealth):
        return a_kind
    if language is Language.EN:
        return {
            "Rich": f"a wealthy {kind}",
            "Moderate": f"{a_kind} of modest means",
            "Poor": f"a poor {kind}",
        }[wealth]
    return {
        "Rich": f"{a_kind} y acomodado",
        "Moderate": f"{a_kind} de medios modestos",
        "Poor": f"{a_kind} y pobre",
    }[wealth]


def district_paragraph(district: District, plan: Plan, language: Language) -> str:
    """The paragraph of one district in ``language``."""
    en = language is Language.EN
    start, mid, plural = _names(district, plan, language)
    if plan.empty:
        template = visible(EMPTY_EN if en else EMPTY_ES)[plan.opening]
        return template.format(name=start, mid=mid, desc=_empty_description(district, language))
    app, tail = _size_phrases(district, language, plan)
    tail = _agree(tail, plural)
    pair = variants_of((flavour_of(district), _wealth(district)))[plan.body]
    template = _agree(pair[0 if en else 1], plural)
    return template.format(name=start, app=app, tail=tail)


def district_paragraphs(districts: list[District], language: Language) -> list[str]:
    """One paragraph per district, in the order of ``districts``."""
    plans = plan_districts(districts)
    return [district_paragraph(d, p, language) for d, p in zip(districts, plans, strict=True)]
