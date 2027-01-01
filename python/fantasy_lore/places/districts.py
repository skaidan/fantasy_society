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
from dataclasses import dataclass

from ..city_profile import DISTRICT_TYPES
from ..i18n import Language, district_name
from ..lore_blocks import pairs
from ..models import District

# Sentences for a district of moderate wealth.
#
# The text names a wealth only when it is rich or poor
# is told by what it does, with no word on its means. These are the (English, Spanish) sentences
# of each flavour, in the same forms as ``places.districts.BODIES`` (``{name}``, ``{app}``, ``{tail}``
# and the ``[is|are]`` marks), and a district of moderate wealth draws only from them.

MODERATE_10: dict[str, list[tuple[str, str]]] = {
    "noble": [
        (
            "{name}{app} keeps its old titles and the manners that go with them.",
            "{name}{app} conserva sus viejos títulos y los modales que los acompañan.",
        ),
        (
            "{name} is a place of rank, where families still count their ancestors{tail}.",
            "{name} es un lugar de rango, donde las familias aún cuentan a sus antepasados{tail}.",
        ),
        (
            "{name}{app} is a quiet corner of old names and closed doors.",
            "{name}{app} es un rincón tranquilo de apellidos antiguos y puertas cerradas.",
        ),
        (
            "{name} lives by etiquette and long memory{tail}.",
            "{name} vive de la etiqueta y de la memoria larga{tail}.",
        ),
    ],
    "merchant": [
        (
            "{name}{app} lives by trade, with counting-houses and warehouses at every turn.",
            "{name}{app} vive del comercio, con casas de cuentas y almacenes a cada paso.",
        ),
        (
            "{name} is a district of buyers, sellers and brokers{tail}.",
            "{name} es un distrito de compradores, vendedores y corredores{tail}.",
        ),
        (
            "{name}{app} wakes early for the deals of the day.",
            "{name}{app} madruga para los tratos del día.",
        ),
        (
            "{name} turns on the price of things and the word of those who set it{tail}.",
            "{name} gira en torno al precio de las cosas y a la palabra de quienes lo fijan{tail}.",
        ),
    ],
    "craftsman": [
        (
            "{name}{app} is a place of workshops, where the sound of tools never quite stops.",
            "{name}{app} es un lugar de talleres donde el sonido de las herramientas nunca cesa del todo.",
        ),
        (
            "{name} is full of benches, forges and apprentices{tail}.",
            "{name} está lleno de bancos de trabajo, fraguas y aprendices{tail}.",
        ),
        (
            "{name}{app} makes things by hand, and the signs above the doors say which.",
            "{name}{app} fabrica cosas a mano, y los rótulos sobre las puertas dicen cuáles.",
        ),
        (
            "{name} runs on the skill of its masters{tail}.",
            "{name} funciona gracias a la pericia de sus maestros{tail}.",
        ),
    ],
    "residential": [
        (
            "{name}{app} [is|are] mostly homes, with washing strung across the lanes.",
            "{name}{app} [es|son] sobre todo viviendas, con la colada tendida de lado a lado.",
        ),
        (
            "{name} [is|are] a place of doorsteps, neighbours and small gardens{tail}.",
            "{name} [es|son] un lugar de umbrales, vecinos y pequeños huertos{tail}.",
        ),
        (
            "{name}{app} [lives|live] by the daily round of house and street.",
            "{name}{app} [vive|viven] al ritmo diario de la casa y la calle.",
        ),
        (
            "{name} [is|are] a place where everyone knows everyone{tail}.",
            "{name} [es|son] un lugar donde todos se conocen{tail}.",
        ),
    ],
    "mixed": [
        (
            "{name}{app} mixes homes, stalls and workshops on the same streets.",
            "{name}{app} mezcla viviendas, puestos y talleres en las mismas calles.",
        ),
        (
            "{name} has a bit of everything, and nobody agrees what it is for{tail}.",
            "{name} tiene un poco de todo, y nadie se pone de acuerdo en para qué sirve{tail}.",
        ),
        (
            "{name}{app} is busy at every hour, with all sorts of people passing.",
            "{name}{app} bulle a cualquier hora, con gente de toda clase de paso.",
        ),
        (
            "{name} is hard to describe in a word{tail}.",
            "{name} es difícil de describir en una palabra{tail}.",
        ),
    ],
    "industrial": [
        (
            "{name}{app} is given over to production, and smells of it.",
            "{name}{app} se dedica a producir, y huele a ello.",
        ),
        (
            "{name} is all yards, kilns and loading carts{tail}.",
            "{name} es todo patios, hornos y carros de carga{tail}.",
        ),
        (
            "{name}{app} works in shifts, and the noise carries far.",
            "{name}{app} trabaja por turnos, y el ruido se oye de lejos.",
        ),
        (
            "{name} turns raw goods into finished ones{tail}.",
            "{name} convierte la materia prima en género acabado{tail}.",
        ),
    ],
    "temple": [
        (
            "{name}{app} lives by its faith, and the bells set its hours.",
            "{name}{app} vive de su fe, y las campanas marcan sus horas.",
        ),
        (
            "{name} keeps the slow pace of prayer, and pilgrims wear its stones{tail}.",
            "{name} lleva el ritmo lento de la oración, y los peregrinos gastan sus piedras{tail}.",
        ),
        (
            "{name}{app} is a place of vows, candles and long services.",
            "{name}{app} es un lugar de votos, velas y oficios largos.",
        ),
        (
            "{name} gathers the faithful at every hour of prayer{tail}.",
            "{name} reúne a los fieles a cada hora de oración{tail}.",
        ),
    ],
    "administrative": [
        (
            "{name}{app} keeps the machinery of government turning, one file at a time.",
            "{name}{app} mantiene en marcha la maquinaria del gobierno, un expediente tras otro.",
        ),
        (
            "{name} is a district of clerks, offices and queues{tail}.",
            "{name} es un distrito de escribientes, oficinas y colas{tail}.",
        ),
        (
            "{name}{app} is where decisions are stamped and sent on.",
            "{name}{app} es donde las decisiones se sellan y se envían.",
        ),
        (
            "{name} runs on seals, registers and patient officials{tail}.",
            "{name} funciona a base de sellos, registros y funcionarios pacientes{tail}.",
        ),
    ],
    "harbor": [
        (
            "{name}{app} follows the sea, and the tide sets its day.",
            "{name}{app} sigue al mar, y la marea marca su día.",
        ),
        (
            "{name} smells of salt, tar and cargo{tail}.",
            "{name} huele a sal, brea y carga{tail}.",
        ),
        (
            "{name}{app} is a place of ropes, crates and shouted orders.",
            "{name}{app} es un lugar de cuerdas, cajas y órdenes a gritos.",
        ),
        (
            "{name} keeps one eye on the water and one on the ships{tail}.",
            "{name} vigila el agua con un ojo y los barcos con el otro{tail}.",
        ),
    ],
    "military": [
        (
            "{name}{app} lives by drill and duty, and the watch changes at fixed hours.",
            "{name}{app} vive del adiestramiento y el deber, y la guardia se releva a horas fijas.",
        ),
        (
            "{name} is ruled by barracks life and the sound of boots{tail}.",
            "{name} se rige por la vida de cuartel y el ruido de las botas{tail}.",
        ),
        (
            "{name}{app} keeps order, and its people salute without thinking.",
            "{name}{app} mantiene el orden, y su gente saluda sin pensarlo.",
        ),
        (
            "{name} is a place of stores, drill yards and sentries{tail}.",
            "{name} es un lugar de pertrechos, patios de instrucción y centinelas{tail}.",
        ),
    ],
}

_MORE: dict[str, list[tuple[str, str]]] = {
    "noble": [
        (
            "{name}{app} still hangs its banners on feast days.",
            "{name}{app} aún cuelga sus estandartes los días de fiesta.",
        ),
        (
            "{name} guards its privileges behind carved doors{tail}.",
            "{name} guarda sus privilegios tras puertas talladas{tail}.",
        ),
    ],
    "merchant": [
        (
            "{name}{app} is loud with haggling from morning to dusk.",
            "{name}{app} resuena de regateos de la mañana al anochecer.",
        ),
        (
            "{name} keeps its ledgers and its secrets in the same drawers{tail}.",
            "{name} guarda sus libros de cuentas y sus secretos en los mismos cajones{tail}.",
        ),
    ],
    "craftsman": [
        (
            "{name}{app} smells of sawdust, hot iron and glue.",
            "{name}{app} huele a serrín, hierro candente y cola.",
        ),
        (
            "{name} hands its trades down from parent to child{tail}.",
            "{name} transmite sus oficios de padres a hijos{tail}.",
        ),
    ],
    "residential": [
        (
            "{name}{app} [is|are] all shutters, stoops and the smell of supper.",
            "{name}{app} [es|son] todo postigos, escalones y olor a cena.",
        ),
        (
            "{name} [is|are] a place where children play in the lanes until dark{tail}.",
            "{name} [es|son] un lugar donde los niños juegan en las callejas hasta el anochecer{tail}.",
        ),
        (
            "{name}{app} [wakes|wake] with the cocks and [sleeps|sleep] early.",
            "{name}{app} [despierta|despiertan] con los gallos y [se acuesta|se acuestan] temprano.",
        ),
        (
            "{name} [is|are] a quiet place by day and full of voices at dusk{tail}.",
            "{name} [es|son] un lugar tranquilo de día y lleno de voces al caer la tarde{tail}.",
        ),
    ],
    "mixed": [
        (
            "{name}{app} is where trades, homes and taverns share a wall.",
            "{name}{app} es donde oficios, casas y tabernas comparten pared.",
        ),
        (
            "{name} changes character from one street to the next{tail}.",
            "{name} cambia de carácter de una calle a otra{tail}.",
        ),
        (
            "{name}{app} has a crowd at every corner and a story behind every door.",
            "{name}{app} tiene gente en cada esquina y una historia tras cada puerta.",
        ),
        (
            "{name} is a place where you can buy a loaf, a blade and a prayer{tail}.",
            "{name} es un lugar donde se compra una hogaza, una espada y una oración{tail}.",
        ),
        (
            "{name}{app} sees carts and children pass at all hours.",
            "{name}{app} ve pasar carros y niños a todas horas.",
        ),
        (
            "{name} hums with talk from dawn until the lamps go out{tail}.",
            "{name} zumba de charla desde el alba hasta que se apagan los faroles{tail}.",
        ),
        (
            "{name}{app} is a patchwork of lanes, yards and shopfronts.",
            "{name}{app} es un mosaico de callejas, patios y fachadas de tienda.",
        ),
        (
            "{name} belongs to nobody in particular and to everybody{tail}.",
            "{name} no es de nadie en particular y es de todos{tail}.",
        ),
    ],
    "industrial": [
        (
            "{name}{app} lives among smoke and busy carts.",
            "{name}{app} vive entre humo y carros atareados.",
        ),
        (
            "{name} keeps its fires lit through the night{tail}.",
            "{name} mantiene sus fuegos encendidos toda la noche{tail}.",
        ),
    ],
    "temple": [
        (
            "{name}{app} is hushed, with incense drifting down every lane.",
            "{name}{app} guarda silencio, con el incienso flotando por cada calleja.",
        ),
        (
            "{name} counts its days by feasts and fasts{tail}.",
            "{name} cuenta los días por fiestas y ayunos{tail}.",
        ),
    ],
    "administrative": [
        (
            "{name}{app} is crowded with people waiting for a signature.",
            "{name}{app} rebosa de gente que espera una firma.",
        ),
        (
            "{name} files its days away, one ruling after another{tail}.",
            "{name} archiva sus días, un dictamen tras otro{tail}.",
        ),
    ],
    "harbor": [
        (
            "{name}{app} wakes to gulls and creaking timbers.",
            "{name}{app} despierta entre gaviotas y maderas que crujen.",
        ),
        (
            "{name} lives to the rhythm of arrivals and departures{tail}.",
            "{name} vive al ritmo de las llegadas y las salidas{tail}.",
        ),
    ],
    "military": [
        (
            "{name}{app} rises to the call of the horn.",
            "{name}{app} se levanta al toque del cuerno.",
        ),
        (
            "{name} drills at dawn and rests only by order{tail}.",
            "{name} se ejercita al alba y descansa solo por orden{tail}.",
        ),
    ],
}

for _flavour, _pairs in _MORE.items():
    MODERATE_10[_flavour] += _pairs


# More sentences for the districts.
#
# Every pair of a flavour and a wealth that the text names (rich and poor) and every pool of the
# districts of moderate wealth gets new sentences, in the same forms as
# ``places.districts.BODIES`` (``{name}``, ``{app}``, ``{tail}`` and the ``[is|are]`` marks) and with
# the English and the Spanish on one line, ``English || Español``. A sentence of a moderate district
# never names its means; a rich or poor one says it in other words. They are appended to the pools
# of ``places.districts``.
#
# One block a pool: ``[flavour Rich]``, ``[flavour Poor]`` or ``[flavour moderate10]``.

TEXT = """
[noble Rich]
{name}{app} keeps liveried servants and polished knockers on every door. || {name}{app} tiene criados de librea y aldabas bruñidas en cada puerta.
{name} sets the fashion for everyone else{tail}. || {name} marca la moda para todos los demás{tail}.
{name}{app} wears its wealth in silk, gilt and good horses. || {name}{app} luce su riqueza en sedas, dorados y buenos caballos.
{name} gives balls that everybody talks about for weeks{tail}. || {name} da bailes de los que todos hablan durante semanas{tail}.
{name}{app} has old families whose purses are as deep as their pedigrees. || {name}{app} tiene familias antiguas con bolsas tan hondas como sus linajes.
{name} lacks for nothing, and its families make sure everyone knows it{tail}. || {name} no echa nada en falta, y sus familias se aseguran de que todos lo sepan{tail}.
{name}{app} is all clipped hedges, gilded railings and unhurried leisure. || {name}{app} es un lugar de setos podados, verjas doradas y ocio sin prisa.
{name} lives on old fortune, carefully kept and freely spent{tail}. || {name} vive de una vieja fortuna, bien guardada y gastada sin reparo{tail}.
{name}{app} dines late, dresses well and never counts the cost. || {name}{app} cena tarde, viste bien y nunca cuenta lo que cuesta.

[noble Poor]
{name}{app} patches its finery and hopes nobody looks too closely. || {name}{app} remienda sus galas y espera que nadie se fije demasiado.
{name} keeps up appearances with an empty purse{tail}. || {name} mantiene las apariencias con la bolsa vacía{tail}.
{name}{app} sells off the family silver one spoon at a time. || {name}{app} vende la plata de la familia cuchara a cuchara.
{name} wears its coats of arms over faded paint and bare cupboards{tail}. || {name} luce sus escudos sobre pintura desvaída y alacenas vacías{tail}.
{name}{app} has proud names, draughty rooms and unpaid bills. || {name}{app} tiene apellidos orgullosos, salas con corrientes de aire y deudas sin pagar.
{name} has more ancestors than servants{tail}. || {name} tiene más antepasados que criados{tail}.
{name}{app} dresses for feast days and goes hungry on the others. || {name}{app} se viste de gala en las fiestas y pasa hambre el resto del año.
{name} lets the roofs sag rather than admit that the money is gone{tail}. || {name} deja que se hundan los tejados antes que admitir que el dinero se acabó{tail}.
{name}{app} lives on the memory of better days. || {name}{app} vive del recuerdo de tiempos mejores.

[merchant Rich]
{name}{app} has full counting-houses and fuller strongboxes. || {name}{app} tiene las casas de cuentas llenas y los arcones más llenos aún.
{name} sees silver change hands before breakfast{tail}. || {name} ve cambiar de manos la plata antes del desayuno{tail}.
{name}{app} deals in fine cloth, spice and good coin. || {name}{app} trata en paños finos, especias y buena moneda.
{name} has merchants who build their houses taller every year{tail}. || {name} tiene mercaderes que levantan sus casas más altas cada año{tail}.
{name}{app} counts its profits in heavy purses. || {name}{app} cuenta sus ganancias en bolsas pesadas.
{name} turns a good profit on every cart that arrives{tail}. || {name} saca buen beneficio de cada carro que llega{tail}.
{name}{app} overflows with well-dressed brokers and well-fed clerks. || {name}{app} rebosa de corredores bien vestidos y escribientes bien alimentados.
{name} lends to half the region and borrows from nobody{tail}. || {name} presta a media comarca y no pide a nadie{tail}.
{name}{app} pays its debts early and collects other people's with interest. || {name}{app} paga sus deudas por adelantado y cobra las ajenas con intereses.

[merchant Poor]
{name}{app} sells a great deal and keeps very little. || {name}{app} vende mucho y se queda con muy poco.
{name} has stalls full of goods and purses full of nothing{tail}. || {name} tiene puestos llenos de género y bolsas llenas de nada{tail}.
{name}{app} haggles over every copper. || {name}{app} regatea cada cobre.
{name} sells on credit and waits a long time to be paid{tail}. || {name} vende a crédito y espera mucho tiempo a que le paguen{tail}.
{name}{app} has more peddlers than customers. || {name}{app} tiene más buhoneros que clientes.
{name} lives from one small sale to the next{tail}. || {name} vive de una pequeña venta a la siguiente{tail}.
{name}{app} marks its prices low and its debts high. || {name}{app} pone los precios bajos y las deudas altas.
{name} lays out its wares at dawn and packs most of them away again at dusk{tail}. || {name} saca su género al alba y casi todo vuelve a guardarse al anochecer{tail}.
{name}{app} counts coppers where others count silver. || {name}{app} cuenta cobres donde otros cuentan plata.

[craftsman Rich]
{name}{app} has masters whose work is ordered years ahead. || {name}{app} tiene maestros cuyo trabajo se encarga con años de antelación.
{name} puts gold leaf and fine carving on everything it makes{tail}. || {name} pone pan de oro y fina talla en todo lo que hace{tail}.
{name}{app} holds workshops with polished tools and scrubbed floors. || {name}{app} alberga talleres de herramientas pulidas y suelos fregados.
{name} sells its work to people who never ask the price{tail}. || {name} vende su obra a gente que nunca pregunta el precio{tail}.
{name}{app} has more apprentices waiting than its masters can take. || {name}{app} tiene más aprendices esperando de los que sus maestros pueden admitir.
{name} makes pieces that people travel far to own{tail}. || {name} hace piezas que la gente viene de lejos a poseer{tail}.
{name}{app} lets nothing leave its benches unless it is fine. || {name}{app} no deja salir de sus bancos nada que no sea excelente.
{name} lives well on the finest work of the finest hands{tail}. || {name} vive bien del mejor trabajo de las mejores manos{tail}.
{name}{app} has masters who dine well and sleep soundly. || {name}{app} tiene maestros que cenan bien y duermen tranquilos.

[craftsman Poor]
{name}{app} works from dawn to dusk and still goes short. || {name}{app} trabaja del alba al anochecer y aun así pasa estrecheces.
{name} has skilled hands and empty shelves{tail}. || {name} tiene manos hábiles y estantes vacíos{tail}.
{name}{app} mends old tools because new ones cost too much. || {name}{app} arregla herramientas viejas porque las nuevas cuestan demasiado.
{name} turns out fine pieces that barely pay for the next load of wood{tail}. || {name} saca piezas excelentes que apenas dan para la próxima carga de leña{tail}.
{name}{app} has masters who work late by a single candle. || {name}{app} tiene maestros que trabajan hasta tarde con una sola vela.
{name} sells its best work for the price of its worst{tail}. || {name} vende su mejor obra al precio de la peor{tail}.
{name}{app} cannot afford the apprentices it would like to train. || {name}{app} no puede permitirse los aprendices que querría formar.
{name} has plenty of skill and nothing else to speak of{tail}. || {name} tiene destreza de sobra y nada más digno de mención{tail}.
{name}{app} makes beautiful things and cannot afford to keep any. || {name}{app} hace cosas hermosas y no puede permitirse conservar ninguna.

[residential Rich]
{name}{app} [has|have] broad gardens behind trimmed hedges. || {name}{app} [tiene|tienen] amplios jardines tras setos recortados.
{name} [is|are] a place of large houses and few neighbours{tail}. || {name} [es|son] un lugar de casas grandes y pocos vecinos{tail}.
{name}{app} [keeps|keep] a servant in nearly every house. || {name}{app} [mantiene|mantienen] un criado en casi cada casa.
{name} [keeps|keep] [its|their] quiet behind well-swept steps{tail}. || {name} [guarda|guardan] la calma tras escalones bien barridos{tail}.
{name}{app} [is|are] all glazed windows and painted shutters. || {name}{app} [es|son] todo ventanas con cristales y postigos pintados.
{name} [lives|live] in comfort, and [its|their] people never hurry{tail}. || {name} [vive|viven] con holgura, y su gente nunca tiene prisa{tail}.
{name}{app} [has|have] chimneys that smoke all winter and larders that never empty. || {name}{app} [tiene|tienen] chimeneas que humean todo el invierno y despensas que nunca se vacían.
{name} [is|are] where those who have done well go home at night{tail}. || {name} [es|son] el hogar de quienes han prosperado{tail}.
{name}{app} [is|are] home to carved lintels and well-fed cats. || {name}{app} [es|son] hogar de dinteles tallados y gatos bien alimentados.

[residential Poor]
{name}{app} [crowds|crowd] whole families into single rooms. || {name}{app} [amontona|amontonan] a familias enteras en una sola habitación.
{name} [is|are] a place of leaking roofs and patched doors{tail}. || {name} [es|son] un lugar de tejados con goteras y puertas remendadas{tail}.
{name}{app} [shares|share] a crust among many mouths. || {name}{app} [reparte|reparten] una hogaza entre muchas bocas.
{name} [feels|feel] the winter cold through every crack{tail}. || {name} [siente|sienten] el frío del invierno por cada rendija{tail}.
{name}{app} [hangs|hang] washing from every window and [owns|own] little else. || {name}{app} [cuelga|cuelgan] la colada de cada ventana y [tiene|tienen] poco más.
{name} [lives|live] on thin soup and long hours{tail}. || {name} [vive|viven] de sopa aguada y jornadas largas{tail}.
{name}{app} [has|have] doors that do not lock and nothing worth taking behind them. || {name}{app} [tiene|tienen] puertas que no cierran y nada que valga la pena llevarse tras ellas.
{name} [is|are] where the lamp oil runs out before the night does{tail}. || {name} [ve|ven] acabarse el aceite de las lámparas antes que la noche{tail}.
{name}{app} [counts|count] [its|their] blessings on one hand. || {name}{app} [cuenta|cuentan] sus alegrías con los dedos de una mano.

[mixed Rich]
{name}{app} has fine houses beside busy shops. || {name}{app} tiene casas elegantes junto a tiendas concurridas.
{name} sells, makes and lives well, all on the same street{tail}. || {name} vende, fabrica y vive bien, todo en la misma calle{tail}.
{name}{app} has something for every taste and the coin to buy it. || {name}{app} tiene algo para cada gusto y moneda para comprarlo.
{name} mixes workshops and large houses, and every door is freshly painted{tail}. || {name} mezcla talleres y casas grandes, y todas las puertas están recién pintadas{tail}.
{name}{app} thrives on a little of everything. || {name}{app} prospera con un poco de todo.
{name} has never needed to choose one trade, for all of them pay{tail}. || {name} nunca ha tenido que elegir un oficio, porque todos rinden{tail}.
{name}{app} buzzes with every sort of work, and everyone lives well. || {name}{app} bulle de todo tipo de trabajo, y todos viven bien.
{name} offers a bit of everything, and plenty of coin passes through its streets{tail}. || {name} ofrece de todo un poco, y por sus calles pasa mucha moneda{tail}.
{name}{app} puts shopfronts, workshops and fine parlours side by side. || {name}{app} pone fachadas de tienda, talleres y salones elegantes codo con codo.

[mixed Poor]
{name}{app} makes do with a bit of everything and enough of nothing. || {name}{app} se las arregla con un poco de todo y suficiente de nada.
{name} has a trade on every corner and a coin in no pocket{tail}. || {name} tiene un oficio en cada esquina y una moneda en ningún bolsillo{tail}.
{name}{app} takes any work going, and every kind pays badly. || {name}{app} acepta cualquier trabajo, y todos se pagan mal.
{name} crams shops, sheds and homes together, with few pennies among them{tail}. || {name} junta tiendas, cobertizos y viviendas, con pocas monedas entre todos{tail}.
{name}{app} is a hard place to earn a living at any one thing. || {name}{app} es un lugar duro para ganarse la vida con una sola cosa.
{name} patches its income together from small jobs{tail}. || {name} remienda sus ingresos con trabajitos{tail}.
{name}{app} has shacks beside shops and nothing to spare in either. || {name}{app} tiene chamizos junto a tiendas, y en ninguno sobra nada.
{name} lives hand to mouth, from whichever trade is busiest that week{tail}. || {name} vive al día, del oficio que tenga más trabajo esa semana{tail}.
{name}{app} swaps goods and favours because coin is scarce. || {name}{app} intercambia géneros y favores porque la moneda escasea.

[industrial Rich]
{name}{app} has furnaces that never cool and owners who never worry. || {name}{app} tiene hornos que nunca se enfrían y dueños que nunca se preocupan.
{name} turns out more goods than any place nearby{tail}. || {name} produce más género que cualquier otro lugar de los alrededores{tail}.
{name}{app} has foremen in good boots and owners in fine coats. || {name}{app} tiene capataces con buenas botas y dueños con abrigos finos.
{name} fills its sheds faster than it can empty them{tail}. || {name} llena sus naves más deprisa de lo que puede vaciarlas{tail}.
{name}{app} pays its workers on time, and its owners do better still. || {name}{app} paga a sus obreros a tiempo, y a sus dueños les va aún mejor.
{name} works day and night, and the profit shows in every yard{tail}. || {name} trabaja de día y de noche, y el beneficio se ve en cada patio{tail}.
{name}{app} gains with every load that leaves its yards. || {name}{app} gana con cada carga que sale de sus patios.
{name} has big yards, big kilns and big ledgers{tail}. || {name} tiene patios grandes, hornos grandes y libros de cuentas grandes{tail}.
{name}{app} makes a good deal of money out of a good deal of smoke. || {name}{app} saca mucho dinero de mucho humo.

[industrial Poor]
{name}{app} burns a great deal of fuel for very little pay. || {name}{app} quema mucho combustible por muy poca paga.
{name} has tired workers, worn tools and thin wages{tail}. || {name} tiene obreros cansados, herramientas gastadas y jornales flacos{tail}.
{name}{app} works long shifts for short coin. || {name}{app} hace turnos largos por moneda corta.
{name} coughs in its own smoke and has little to show for all the labour{tail}. || {name} tose en su propio humo y tiene poco que enseñar por tanto trabajo{tail}.
{name}{app} has owners who profit and workers who do not. || {name}{app} tiene dueños que se lucran y obreros que no.
{name} lives from one shift to the next{tail}. || {name} vive de un turno al siguiente{tail}.
{name}{app} uses its tools until they break and mends them with string. || {name}{app} usa sus herramientas hasta que se rompen y las arregla con cuerda.
{name} offers grime, noise and bad wages{tail}. || {name} ofrece mugre, ruido y malos jornales{tail}.
{name}{app} sends out good goods and takes home bad wages. || {name}{app} despacha buen género y se lleva a casa malos jornales.

[temple Rich]
{name}{app} has gilded icons and well-fed priests. || {name}{app} tiene imágenes doradas y sacerdotes bien alimentados.
{name} receives rich gifts and puts them to fine use{tail}. || {name} recibe ricas ofrendas y les da buen uso{tail}.
{name}{app} burns costly incense and never runs out of candles. || {name}{app} quema incienso caro y nunca se queda sin velas.
{name} holds festivals that pilgrims remember for years{tail}. || {name} celebra fiestas que los peregrinos recuerdan durante años{tail}.
{name}{app} shines with polished brass and fresh paint. || {name}{app} reluce con latón pulido y pintura fresca.
{name} gives generously to the poor and still has plenty left{tail}. || {name} da con generosidad a los pobres y aún le sobra mucho{tail}.
{name}{app} finds a donor for every repair and a patron for every feast. || {name}{app} encuentra un donante para cada arreglo y un mecenas para cada fiesta.
{name} keeps its robes fine and its chests full{tail}. || {name} mantiene finas sus túnicas y llenos sus cofres{tail}.
{name}{app} serves its god in comfort, and the offerings keep coming. || {name}{app} sirve a su dios con holgura, y las ofrendas no dejan de llegar.

[temple Poor]
{name}{app} prays hard and eats little. || {name}{app} reza mucho y come poco.
{name} lights one candle where it would like to light ten{tail}. || {name} enciende una vela donde querría encender diez{tail}.
{name}{app} has robes worn thin and offerings thinner still. || {name}{app} tiene túnicas desgastadas y ofrendas aún más escasas.
{name} shares its last loaf with the pilgrims who pass{tail}. || {name} reparte su última hogaza con los peregrinos que pasan{tail}.
{name}{app} mends its holy things with glue and patience. || {name}{app} repara sus cosas sagradas con cola y paciencia.
{name} keeps the feast days with bread and water{tail}. || {name} celebra las fiestas con pan y agua{tail}.
{name}{app} has more faith than coin. || {name}{app} tiene más fe que moneda.
{name} prays in bare rooms by borrowed candles{tail}. || {name} reza en salas desnudas con velas prestadas{tail}.
{name}{app} relies on alms to keep its lamps burning. || {name}{app} depende de las limosnas para mantener encendidas sus lámparas.

[administrative Rich]
{name}{app} pays its officials well and expects them to be prompt. || {name}{app} paga bien a sus funcionarios y espera de ellos puntualidad.
{name} has handsome offices and clerks in good coats{tail}. || {name} tiene oficinas vistosas y escribientes con buenas casacas{tail}.
{name}{app} signs, seals and stamps in comfort. || {name}{app} firma, sella y registra con comodidad.
{name} keeps its records in polished cabinets{tail}. || {name} guarda sus registros en armarios pulidos{tail}.
{name}{app} never runs short of ink, paper or wax. || {name}{app} nunca carece de tinta, papel ni lacre.
{name} has the best-paid scribes in the land{tail}. || {name} tiene a los escribas mejor pagados de la comarca{tail}.
{name}{app} rules from deep chairs and warm rooms. || {name}{app} gobierna desde sillones hondos y salas caldeadas.
{name} funds its offices from a full treasury{tail}. || {name} financia sus oficinas con una tesorería bien repleta{tail}.
{name}{app} gives its officials fine houses and fine salaries. || {name}{app} da a sus funcionarios buenas casas y buenos sueldos.

[administrative Poor]
{name}{app} has offices with cracked windows and clerks with worn shoes. || {name}{app} tiene oficinas con ventanas agrietadas y escribientes con zapatos gastados.
{name} rations its paper and its patience{tail}. || {name} raciona su papel y su paciencia{tail}.
{name}{app} pays its officials late, and sometimes in thanks. || {name}{app} paga tarde a sus funcionarios, y a veces con agradecimientos.
{name} writes on both sides of every sheet{tail}. || {name} escribe por las dos caras de cada hoja{tail}.
{name}{app} has the stamps and seals, but not the funds to put them to work. || {name}{app} tiene los sellos, pero no los fondos para ponerlos a trabajar.
{name} receives petitioners in a damp room with a cold stove{tail}. || {name} recibe a los peticionarios en una sala húmeda con la estufa apagada{tail}.
{name}{app} makes its clerks bring their own ink. || {name}{app} hace que sus escribientes traigan su propia tinta.
{name} puts off every ruling for lack of funds{tail}. || {name} aplaza cada dictamen por falta de fondos{tail}.
{name}{app} runs official business on a beggar's budget. || {name}{app} lleva los asuntos oficiales con un presupuesto de mendigo.

[harbor Rich]
{name}{app} sees full holds come in and full purses go home. || {name}{app} ve entrar bodegas llenas y volver a casa bolsas llenas.
{name} counts its cargo by the shipload and its coin by the chest{tail}. || {name} cuenta su carga por barcos y su moneda por cofres{tail}.
{name}{app} has shipowners with fine houses facing the water. || {name}{app} tiene armadores con casas elegantes frente al agua.
{name} is where the best ships dock and the best prices are paid{tail}. || {name} es donde atracan los mejores barcos y se pagan los mejores precios{tail}.
{name}{app} unloads silks, spices and wine, and grows fat on the dues. || {name}{app} descarga sedas, especias y vino, y engorda con los derechos.
{name} has captains who spend ashore what the voyage earned{tail}. || {name} tiene capitanes que gastan en tierra lo que ganó el viaje{tail}.
{name}{app} keeps its quays freshly tarred and its warehouses full. || {name}{app} mantiene sus muelles recién embreados y sus almacenes llenos.
{name} grows richer on every tide{tail}. || {name} se enriquece con cada marea{tail}.
{name}{app} keeps chandlers, shipwrights and brokers busy and well paid. || {name}{app} mantiene ocupados y bien pagados a proveedores, carpinteros de ribera y corredores.

[harbor Poor]
{name}{app} has leaky boats and threadbare nets. || {name}{app} tiene barcas con filtraciones y redes raídas.
{name} waits on ships that bring little{tail}. || {name} espera barcos que traen poco{tail}.
{name}{app} sews sails from scraps and caulks hulls with hope. || {name}{app} cose velas con retales y calafatea cascos con esperanza.
{name} lives on small catches and smaller wages{tail}. || {name} vive de capturas pequeñas y jornales menores{tail}.
{name}{app} has dockhands hired by the day and paid when the captain remembers. || {name}{app} tiene estibadores contratados por días y pagados cuando el capitán se acuerda.
{name} hauls cargo for others and keeps only the scraps{tail}. || {name} acarrea carga ajena y se queda solo con las migajas{tail}.
{name}{app} ties up old boats with older rope. || {name}{app} amarra barcas viejas con cuerdas más viejas.
{name} sells fish cheap and buys rope dear{tail}. || {name} vende el pescado barato y compra la cuerda cara{tail}.
{name}{app} watches richer ports take the good cargoes. || {name}{app} ve cómo otros puertos más ricos se llevan las buenas cargas.

[military Rich]
{name}{app} has polished armour and full barracks. || {name}{app} tiene armaduras bruñidas y cuarteles llenos.
{name} arms its soldiers with the best steel{tail}. || {name} arma a sus soldados con el mejor acero{tail}.
{name}{app} drills in new boots and under fresh banners. || {name}{app} se ejercita con botas nuevas y bajo estandartes recién bordados.
{name} pays its soldiers promptly, and they repay it in loyalty{tail}. || {name} paga puntualmente a sus soldados, y ellos se lo devuelven en lealtad{tail}.
{name}{app} feeds its garrison on meat and white bread. || {name}{app} alimenta a su guarnición con carne y pan blanco.
{name} keeps stables full of good horses and stores full of good grain{tail}. || {name} mantiene cuadras llenas de buenos caballos y despensas llenas de buen grano{tail}.
{name}{app} has officers in fine cloaks and sergeants in good leather. || {name}{app} tiene oficiales con capas finas y sargentos con buen cuero.
{name} never runs short of spears, saddles or drums{tail}. || {name} nunca se queda sin lanzas, sillas ni tambores{tail}.
{name}{app} keeps order with a well-fed, well-armed watch. || {name}{app} mantiene el orden con una guardia bien alimentada y bien armada.

[military Poor]
{name}{app} has soldiers in patched coats and rusted mail. || {name}{app} tiene soldados con casacas remendadas y cotas oxidadas.
{name} drills with borrowed spears{tail}. || {name} se ejercita con lanzas prestadas{tail}.
{name}{app} feeds its watch on thin soup and hard bread. || {name}{app} alimenta a su guardia con sopa aguada y pan duro.
{name} has barracks that need mending and pay that comes late{tail}. || {name} tiene cuarteles que necesitan arreglo y una paga que llega tarde{tail}.
{name}{app} stands its watch in worn boots. || {name}{app} hace guardia con botas gastadas.
{name} keeps one good sword among a dozen soldiers{tail}. || {name} guarda una espada buena entre una docena de soldados{tail}.
{name}{app} holds to its orders though the quartermaster has little to give. || {name}{app} cumple sus órdenes aunque el intendente tenga poco que dar.
{name} sells its old gear to buy new bread{tail}. || {name} vende su equipo viejo para comprar pan nuevo{tail}.
{name}{app} marches on empty stomachs and unbroken discipline. || {name}{app} marcha con el estómago vacío y la disciplina intacta.

[noble moderate10]
{name}{app} still bows to precedence at every doorway. || {name}{app} aún respeta la precedencia en cada umbral.
{name} hangs portraits of its ancestors in every hall{tail}. || {name} cuelga retratos de sus antepasados en todas las salas{tail}.
{name}{app} speaks softly, and everyone knows who is related to whom. || {name}{app} habla en voz baja, y todos saben quién es pariente de quién.
{name} keeps a strict order of who sits where{tail}. || {name} guarda un orden estricto de quién se sienta dónde{tail}.
{name}{app} is proud of its crests, its pedigrees and its dogs. || {name}{app} se enorgullece de sus blasones, sus linajes y sus perros.
{name} settles its quarrels with letters and long silences{tail}. || {name} resuelve sus disputas con cartas y largos silencios{tail}.

[merchant moderate10]
{name}{app} bustles with porters, scales and weights. || {name}{app} bulle de mozos de carga, balanzas y pesas.
{name} measures everything twice, once for the buyer and once for the seller{tail}. || {name} lo mide todo dos veces, una para el comprador y otra para el vendedor{tail}.
{name}{app} weighs and wraps goods at every counter. || {name}{app} pesa y envuelve género en cada mostrador.
{name} puts signs, scales and samples out on every doorstep{tail}. || {name} saca letreros, balanzas y muestras a cada puerta{tail}.
{name}{app} argues over weights and measures from dawn till dusk. || {name}{app} discute pesos y medidas del alba al anochecer.
{name} sends its carts out full and takes them back loaded again{tail}. || {name} despacha sus carros cargados y los recibe cargados de nuevo{tail}.

[craftsman moderate10]
{name}{app} rings with hammers and the rasp of saws. || {name}{app} resuena con martillos y el rechinar de las sierras.
{name} lines its streets with half-finished chairs, barrels and cartwheels{tail}. || {name} llena sus calles de sillas, barriles y ruedas de carro a medio hacer{tail}.
{name}{app} trains its apprentices from the age of ten. || {name}{app} forma a sus aprendices desde los diez años.
{name} judges a master by the fit of a joint{tail}. || {name} juzga a un maestro por el ajuste de una junta{tail}.
{name}{app} stamps its guild marks on every handle and hinge. || {name}{app} estampa su marca de gremio en cada mango y cada bisagra.
{name} swaps tools and tricks of the trade over fences{tail}. || {name} intercambia herramientas y trucos del oficio por encima de las vallas{tail}.

[residential moderate10]
{name}{app} [keeps|keep] a lamp lit in every window at dusk. || {name}{app} [mantiene|mantienen] una luz encendida en cada ventana al anochecer.
{name} [is|are] a place of cats on rooftops and bread left to cool on sills{tail}. || {name} [es|son] un lugar de gatos en los tejados y pan enfriándose en los alféizares{tail}.
{name}{app} [knows|know] every neighbour by the sound of a step. || {name}{app} [conoce|conocen] a cada vecino por el sonido de sus pasos.
{name} [fills|fill] with talk across the fences on summer evenings{tail}. || {name} [se llena|se llenan] de charlas por encima de las vallas en las tardes de verano{tail}.

[industrial moderate10]
{name}{app} coughs smoke from a dozen chimneys. || {name}{app} tose humo por una docena de chimeneas.
{name} sends its carts out at dawn, heavy with finished goods{tail}. || {name} manda sus carros al alba, pesados de género acabado{tail}.
{name}{app} keeps its fires fed and its tools sharp. || {name}{app} mantiene alimentados los fuegos y afilada la herramienta.
{name} wakes to the clang of the first shift{tail}. || {name} despierta con el estruendo del primer turno{tail}.
{name}{app} stacks timber, ore and sacks in every yard. || {name}{app} apila madera, mineral y sacos en cada patio.
{name} blackens every house front within a hundred paces{tail}. || {name} ennegrece cada fachada en cien pasos a la redonda{tail}.

[temple moderate10]
{name}{app} walks softly and speaks in whispers. || {name}{app} camina con paso suave y habla en susurros.
{name} keeps a hundred small shrines at its corners{tail}. || {name} guarda un centenar de pequeños altares en sus esquinas{tail}.
{name}{app} smells of wax, oil and old stone. || {name}{app} huele a cera, aceite y piedra vieja.
{name} halts its work for every call to prayer{tail}. || {name} detiene su trabajo a cada llamada a la oración{tail}.
{name}{app} marks the seasons with processions and vigils. || {name}{app} marca las estaciones con procesiones y vigilias.
{name} teaches its children the hymns before the letters{tail}. || {name} enseña a sus niños los himnos antes que las letras{tail}.

[administrative moderate10]
{name}{app} files, copies and countersigns from morning till dusk. || {name}{app} archiva, copia y refrenda de la mañana al anochecer.
{name} sends runners between offices with sealed bundles{tail}. || {name} manda mensajeros entre oficinas con fardos sellados{tail}.
{name}{app} has a form for every request and a clerk for every form. || {name}{app} tiene un impreso para cada petición y un escribiente para cada impreso.
{name} keeps its ledgers of births, deeds and wills in neat rows{tail}. || {name} guarda sus registros de nacimientos, escrituras y testamentos en filas ordenadas{tail}.
{name}{app} hushes its voices in the corridors. || {name}{app} baja la voz en los pasillos.
{name} answers every question with another document{tail}. || {name} responde a cada pregunta con otro documento{tail}.

[harbor moderate10]
{name}{app} listens for the bell of every arriving ship. || {name}{app} atiende a la campana de cada barco que llega.
{name} hauls nets, barrels and sailcloth along its quays{tail}. || {name} arrastra redes, barriles y lona por sus muelles{tail}.
{name}{app} speaks in sailors' words and sailors' oaths. || {name}{app} habla con palabras y juramentos de marineros.
{name} mends nets on every doorstep{tail}. || {name} repara redes en cada umbral{tail}.
{name}{app} reads the weather in the sky before it reads anything else. || {name}{app} lee el tiempo en el cielo antes que cualquier otra cosa.
{name} fills with strangers whenever a ship comes in{tail}. || {name} se llena de forasteros cada vez que atraca un barco{tail}.

[military moderate10]
{name}{app} turns out for roll call at first light. || {name}{app} pasa lista a primera hora.
{name} keeps its spears racked and its boots lined up{tail}. || {name} tiene las lanzas en su soporte y las botas alineadas{tail}.
{name}{app} is run by whistles, watchwords and the sergeant's voice. || {name}{app} se gobierna a golpe de silbatos, contraseñas y la voz del sargento.
{name} marches its recruits up and down until they step as one{tail}. || {name} hace marchar a sus reclutas de un lado a otro hasta que pisan a una{tail}.
{name}{app} salutes its officers, polishes its buckles and sharpens its blades. || {name}{app} saluda a sus oficiales, abrillanta sus hebillas y afila sus hojas.
{name} changes the sentries on the hour, every hour{tail}. || {name} releva a los centinelas a cada hora en punto{tail}.
"""


def _blocks() -> dict[tuple[str, str], list[tuple[str, str]]]:
    """The new sentences of each ``(flavour, wealth)`` pool of ``places.districts.BODIES``."""
    found: dict[tuple[str, str], list[tuple[str, str]]] = {}
    for chunk in TEXT.split("\n["):
        chunk = chunk.strip().removeprefix("[")
        if not chunk:
            continue
        head, _, body = chunk.partition("]")
        flavour, _, wealth = head.partition(" ")
        key = (flavour, "Moderate" if wealth == "moderate10" else wealth)
        found[key] = pairs(body)
    return found


MORE_12 = _blocks()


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

# A district of moderate wealth is told no wealth: it has its own sentences (``places.districts``)
for _flavour, _pairs in MODERATE_10.items():
    BODIES[_flavour, "Moderate"] = list(_pairs)

# More sentences for every pool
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


def tells_wealth(wealth: str) -> bool:
    """Whether the text names a wealth: only when it is rich or poor."""
    return wealth != "Moderate"


def _wealth(district: District) -> str:
    return district.character if district.character in WEALTHS else "Moderate"


def _start(names: str, key: tuple[str, str], size: int) -> int:
    """Where the sentences of a flavour and wealth start in this settlement: a stable hash of the
    district names."""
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
        variants = BODIES[key]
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
                opening=i % len(EMPTY_EN),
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
        template = (EMPTY_EN if en else EMPTY_ES)[plan.opening]
        return template.format(name=start, mid=mid, desc=_empty_description(district, language))
    app, tail = _size_phrases(district, language, plan)
    tail = _agree(tail, plural)
    pair = BODIES[(flavour_of(district), _wealth(district))][plan.body]
    template = _agree(pair[0 if en else 1], plural)
    return template.format(name=start, app=app, tail=tail)


def district_paragraphs(districts: list[District], language: Language) -> list[str]:
    """One paragraph per district, in the order of ``districts``."""
    plans = plan_districts(districts)
    return [district_paragraph(d, p, language) for d, p in zip(districts, plans, strict=True)]
