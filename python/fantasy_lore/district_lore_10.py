"""Sentences for a district of moderate wealth, content version 10.

From version 10 the text names a wealth only when it is rich or poor: a district that is neither
is told by what it does, with no word on its means. These are the (English, Spanish) sentences
of each flavour, in the same forms as ``district_lore.BODIES`` (``{name}``, ``{app}``, ``{tail}``
and the ``[is|are]`` marks), and a district of moderate wealth draws only from them.
"""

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
