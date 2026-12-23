"""More wordings for the sentences of the world and of the map (content version 12).

Every sentence slot of ``world_lore``, ``map_lore`` and ``world_sheet_lore`` has its old wording
and, from content version 12, two more that say the same thing in other words (same placeholders,
same grammar of the slot, the English and the Spanish on one line so that both stay on the same
position). Which of the three a settlement uses is a stable hash of the settlement (or of the
burg of its world) and of the ID of the slot, so it is the same in both languages and no random
stream is used. Before version 12 only the old wording is used, byte for byte.

One block a slot: ``[module:CONSTANT_OR_FUNCTION:n]``, then ``= old English || old Spanish`` and
the two new lines ``English || Español``. A fragment (no capital, no final stop) stays a fragment:
the code that builds the sentence adds what comes before and after it. Skipped on purpose, because
they are data and not a sentence: names, numbers and lists, the heraldry tables, headings and
labels, ``BUILDING_NAMES``, the words of ``name_meaning`` and ``world_lore.faction_kind``.
"""

from __future__ import annotations

from .content import added, stable_pick, visible
from .i18n import Language

TEXT = """
[world_lore:_state_sentence:1]
= {name} is the capital of the {full}. || {name} es la capital del estado de {full}.
{name} serves as the capital of the {full}. || {name} hace de capital del estado de {full}.
The {full} has its capital in {name}. || El estado de {full} tiene su capital en {name}.

[world_lore:_state_sentence:2]
= {name} belongs to the {full}. || {name} pertenece al estado de {full}.
{name} is part of the {full}. || {name} forma parte del estado de {full}.
{name} answers to the {full}. || {name} depende del estado de {full}.

[world_lore:_land_sentence:1]
= It lies in {full} || Se halla en {full}
It is found in {full} || Se encuentra en {full}
It sits in {full} || Está en {full}

[world_lore:_land_sentence:2]
= the country around it is {biome} || el paisaje de alrededor es de {biome}
the land around it is {biome} || la tierra de alrededor es de {biome}
the lands about it are {biome} || las tierras de su entorno son de {biome}

[world_lore:_people_sentence:1]
= Its people are of the {culture} culture || Su gente pertenece a la cultura {culture}
Its people belong to the {culture} culture || Su gente es de cultura {culture}
The folk here are of the {culture} culture || La gente de aquí pertenece a la cultura {culture}

[world_lore:_people_sentence:2]
= the faith here is {religion} || la fe de aquí es {religion}
the local faith is {religion} || la fe del lugar es {religion}
worship here is that of {religion} || aquí se rinde culto a {religion}

[world_lore:_people_sentence:3]
= , which honours {deity} || , que venera a {deity}
, which reveres {deity} || , que reverencia a {deity}
, in which {deity} is honoured || , en la que se honra a {deity}

[world_lore:relations_clauses:Ally]
= allied with || mantiene una alianza con
in alliance with || está en alianza con
in league with || va de la mano de

[world_lore:relations_clauses:Friendly]
= on friendly terms with || tiene buenas relaciones con
on good terms with || se lleva bien con
friendly toward || mantiene un trato cordial con

[world_lore:relations_clauses:Suspicion]
= wary of || desconfía de
distrustful of || recela de
suspicious of || no se fía de

[world_lore:relations_clauses:Rival]
= a rival of || es rival de
in rivalry with || rivaliza con
vying with || compite con

[world_lore:relations_clauses:Enemy]
= at war with || está en guerra con
in open war with || está en guerra abierta con
waging war on || hace la guerra a

[world_lore:relations_clauses:Vassal]
= a vassal of || rinde vasallaje a
sworn in vassalage to || ha jurado vasallaje a
bound in vassalage to || debe vasallaje a

[world_lore:relations_clauses:Suzerain]
= suzerain over || ejerce el señorío sobre
overlord of || ostenta el señorío sobre
the overlord of || tiene bajo su señorío a

[world_lore:_neighbours_sentence:1]
= {state} is {clauses}. || {state} {clauses}.
As for its neighbours, {state} is {clauses}. || En cuanto a sus vecinos, {state} {clauses}.
In its dealings with its neighbours, {state} is {clauses}. || En sus tratos con los vecinos, {state} {clauses}.

[world_lore:_nearby_sentence:1]
= The nearest place is || El lugar más cercano es
The closest place is || El lugar más próximo es
Not far off is || A poca distancia está

[world_lore:_nearby_sentence:2]
= The nearest places are || Los lugares más cercanos son
The closest places are || Los lugares más próximos son
Not far off are || A poca distancia están

[world_lore:faith_sentence:1]
= Its keepers follow {religion} || Sus guardianes siguen {religion}
Those who keep it follow {religion} || Quienes lo guardan siguen {religion}
Its keepers hold to {religion} || Sus guardianes se atienen a {religion}

[world_lore:faith_sentence:2]
= , which honours {deity} || , que venera a {deity}
, which reveres {deity} || , que reverencia a {deity}
, in which {deity} is honoured || , en la que se honra a {deity}

[map_lore:map_paragraph:walled0]
= A wall rings {name}. || Una muralla rodea {name}.
{name} lies behind a wall. || {name} se alza tras una muralla.
A wall girdles {name}. || Una muralla ciñe {name}.

[map_lore:map_paragraph:walled1]
= Walls enclose the settlement. || Unas murallas cierran el recinto.
The settlement stands within walls. || El lugar se levanta entre murallas.
A ring of walls closes the place off. || Un anillo de murallas cierra el lugar.

[map_lore:map_paragraph:walled2]
= It is a walled place. || Es un lugar amurallado.
The place is walled. || El lugar está amurallado.
It stands behind walls. || Se levanta tras unas murallas.

[map_lore:map_paragraph:open0]
= It has no walls. || No tiene murallas.
It lacks walls. || Carece de murallas.
There are no walls here. || Aquí no hay murallas.

[map_lore:map_paragraph:open1]
= No wall encloses the settlement. || Ninguna muralla cierra el recinto.
The settlement stands without a wall around it. || El lugar se levanta sin muralla alguna.
No wall closes the place in. || Ninguna muralla ciñe el lugar.

[map_lore:map_paragraph:open2]
= It is an open place, with no walls. || Es un lugar abierto, sin murallas.
It stands open to the world, without walls. || Se alza abierto al mundo, sin murallas.
The place lies open, with no wall to close it. || El lugar queda abierto, sin muralla que lo cierre.

[map_lore:map_paragraph:prefix0]
= Besides, || Además,
Also, || También,
On top of that, || Por añadidura,

[map_lore:map_paragraph:prefix1]
= Beyond that, || Por lo demás,
As for the rest, || En cuanto al resto,
Apart from that, || Aparte de eso,

[map_lore:clause:1]
= {prefix}it has {have} || {prefix}{has} {have}
{prefix}it holds {have} || {prefix}dispone de {have}
{prefix}one finds {have} || {prefix}hay {have}

[map_lore:clause:2]
= {prefix}it has no {none} || {prefix}no {has} {none}
{prefix}it lacks any {none} || {prefix}no dispone de {none}
{prefix}there is no {none} || {prefix}no hay {none}

[map_lore:clause:3]
= , but no {none} || , pero sin {none}
, though with no {none} || , aunque sin {none}
, yet with no {none} || , si bien sin {none}

[map_lore:NO_MAP_SENTENCE:1]
= No map of its streets and buildings exists, so they are left to the storyteller. || No existe un mapa de sus calles y edificios, así que quedan en manos del narrador.
Its streets and buildings have no map, so they are left to the storyteller. || Sus calles y edificios no tienen mapa, así que quedan en manos del narrador.
There is no map of its streets and buildings, so the storyteller shapes them. || No hay mapa de sus calles y edificios, así que el narrador los dibuja a su gusto.

[map_lore:PHRASES:market:0]
= markets few and far between || mercados muy escasos
hardly a market to be found || apenas un mercado a la vista
only the odd market || algún que otro mercado

[map_lore:PHRASES:market:1]
= a handful of markets || un puñado de mercados
some markets here and there || mercados aquí y allá
markets in a few quarters || mercados en unos pocos barrios

[map_lore:PHRASES:market:2]
= markets in most quarters || mercados en casi todos los barrios
markets in all but a few quarters || mercados en la mayor parte de los barrios
plenty of markets || mercados en abundancia

[map_lore:PHRASES:market:3]
= markets on every side || mercados por todas partes
markets at every turn || mercados a cada paso
a market round every corner || un mercado a la vuelta de cada esquina

[map_lore:PHRASES:guardhouse:0]
= hardly a guardhouse for its size || apenas un puesto de guardia para su tamaño
too few guardhouses for its size || muy pocos puestos de guardia para su tamaño
scarcely a guardhouse to be seen || casi ningún puesto de guardia a la vista

[map_lore:PHRASES:guardhouse:1]
= a few guardhouses || unos pocos puestos de guardia
a small number of guardhouses || un reducido número de puestos de guardia
guardhouses here and there || puestos de guardia de trecho en trecho

[map_lore:PHRASES:guardhouse:2]
= guardhouses at many corners || puestos de guardia en muchas esquinas
a good many guardhouses || no pocos puestos de guardia
guardhouses along many streets || puestos de guardia en muchas calles

[map_lore:PHRASES:guardhouse:3]
= a guardhouse at every turn || un puesto de guardia a cada paso
guardhouses on all sides || puestos de guardia por doquier
a guardhouse round every bend || un puesto de guardia tras cada recodo

[map_lore:PHRASES:noble_estate:0]
= a few noble estates scattered about || unas pocas casas señoriales dispersas
the odd noble estate here and there || alguna que otra casa señorial por aquí y por allá
noble estates few in number || casas señoriales en escaso número

[map_lore:PHRASES:noble_estate:1]
= a handful of noble estates || un puñado de casas señoriales
several noble estates || varias casas señoriales
a small number of noble estates || un pequeño número de casas señoriales

[map_lore:PHRASES:noble_estate:2]
= quite a few noble estates || no pocas casas señoriales
a good many noble estates || bastantes casas señoriales
noble estates in many quarters || casas señoriales en muchos barrios

[map_lore:PHRASES:noble_estate:3]
= noble estates in every quarter || casas señoriales en todos los barrios
noble estates on every hand || casas señoriales por doquier
noble estates in quarter after quarter || casas señoriales barrio tras barrio

[map_lore:PHRASES:merchant_house:0]
= scarcely any merchant houses || casi ninguna casa mercantil
very few merchant houses || muy pocas casas mercantiles
merchant houses all but absent || casas mercantiles casi ausentes

[map_lore:PHRASES:merchant_house:1]
= a few merchant houses || unas pocas casas mercantiles
some merchant houses || algunas casas mercantiles
a handful of merchant houses || un puñado de casas mercantiles

[map_lore:PHRASES:merchant_house:2]
= merchant houses along the main streets || casas mercantiles a lo largo de las calles principales
merchant houses lining the main streets || casas mercantiles bordeando las calles principales
merchant houses on the busier streets || casas mercantiles en las calles más concurridas

[map_lore:PHRASES:merchant_house:3]
= merchant houses on every other street || casas mercantiles en una de cada dos calles
merchant houses all over the place || casas mercantiles por todos lados
merchant houses cheek by jowl || casas mercantiles codo con codo

[map_lore:PHRASES:craftsman_workshop:0]
= hardly a workshop to speak of || apenas un taller digno de ese nombre
next to no workshops || casi ningún taller
only a workshop or two || apenas un taller o dos

[map_lore:PHRASES:craftsman_workshop:1]
= a few workshops || unos pocos talleres
some workshops || algunos talleres
workshops here and there || talleres aquí y allá

[map_lore:PHRASES:craftsman_workshop:2]
= workshops in most streets || talleres en casi todas las calles
workshops along many streets || talleres en buena parte de las calles
a good many workshops || no pocos talleres

[map_lore:PHRASES:craftsman_workshop:3]
= workshops on every side || talleres por todas partes
workshops at every turn || talleres a cada paso
workshops thick on the ground || talleres a puñados

[map_lore:PHRASES:administrative:0]
= hardly an office of government || apenas una oficina de gobierno
next to no offices of government || casi ninguna oficina de gobierno
scarcely an administrative office || apenas una oficina administrativa

[map_lore:PHRASES:administrative:1]
= a few offices of government || unas pocas oficinas de gobierno
some offices of government || algunas oficinas de gobierno
a small number of administrative offices || un pequeño número de oficinas administrativas

[map_lore:PHRASES:administrative:2]
= a fair number of administrative buildings || un buen número de edificios administrativos
a good many administrative buildings || bastantes edificios administrativos
administrative buildings in many quarters || edificios administrativos en muchos barrios

[map_lore:PHRASES:administrative:3]
= administrative buildings in every district || edificios administrativos en todos los distritos
administrative buildings on every hand || edificios administrativos por doquier
an office of government in every district || una oficina de gobierno en cada distrito

[world_sheet_lore:sheet_sentences:1]
= Its coat of arms is blazoned {blazon}. || Su escudo se blasona {blazon}.
The blazon of its coat of arms is {blazon}. || El blasón de su escudo es {blazon}.
The place bears arms blazoned {blazon}. || El lugar lleva un escudo que se blasona {blazon}.

[world_sheet_lore:sheet_sentences:2]
= The name {name} means "{meaning}". || El nombre {name} significa "{meaning}".
The name {name} translates as "{meaning}". || El nombre {name} se traduce como "{meaning}".
{name} is a name that means "{meaning}". || {name} es un nombre que significa "{meaning}".

[world_sheet_lore:sheet_sentences:3]
= The world map marks {markers} here. || El mapa del mundo señala aquí {markers}.
The world map shows {markers} here. || El mapa del mundo muestra aquí {markers}.
The world map places {markers} here. || El mapa del mundo sitúa aquí {markers}.

[world_sheet_lore:sheet_sentences:4]
= The chronicle records a battle here: {listed}. || La crónica recoge una batalla aquí: {listed}.
The chronicle tells of a battle fought here: {listed}. || La crónica habla de una batalla librada aquí: {listed}.
A battle is recorded here in the chronicle: {listed}. || La crónica anota aquí una batalla: {listed}.

[world_sheet_lore:sheet_sentences:5]
= The chronicle records battles here: {listed}. || La crónica recoge batallas aquí: {listed}.
The chronicle tells of battles fought here: {listed}. || La crónica habla de batallas libradas aquí: {listed}.
Battles are recorded here in the chronicle: {listed}. || La crónica anota aquí varias batallas: {listed}.
"""


def _load() -> dict[str, list[tuple[str, str]]]:
    options: dict[str, list[tuple[str, str]]] = {}
    for chunk in TEXT.split("\n\n"):
        lines = [line for line in chunk.strip().splitlines() if line.strip()]
        if not lines:
            continue
        slot = lines[0].strip()[1:-1]
        pairs = []
        for number, line in enumerate(lines[1:]):
            en, es = (part.strip() for part in line.removeprefix("= ").split(" || "))
            pairs.append((en, es) if number == 0 else added(12, (en, es)))
        options[slot] = pairs
    return options


OPTIONS = _load()


def say(slot: str, key: str, language: Language, **fields: object) -> str:
    """The wording of ``slot`` for the settlement ``key`` in ``language``, its slots filled."""
    options = visible(OPTIONS[slot])
    pair = stable_pick(options, f"{key}/{slot}")
    return pair[0 if language is Language.EN else 1].format(**fields)


def world_key(world: object) -> str:
    """What tells one burg of a world from another, for a sentence that has no settlement."""
    state = getattr(world, "state", None)
    return f"world/{getattr(world, 'id', None)}/{getattr(state, 'name', '')}/{getattr(world, 'culture', '')}"
