"""What each kind of faction wants and how it goes about it, in English and Spanish.

A goal is something that can be won or lost soon, an infinitive ("buy every stall before the
fair"); a method is a gerund ("lending small sums that nobody can repay"). Both are written to
follow "wants to" / "wants to ... by" and "quiere" / "lo intenta" without changing a word, and
none of them claims a building, a river or a trade that the data of a settlement could deny.

Every goal has a ``theme``: money, land, faith, order, secrets or folk. Two factions can be
rivals only when their goals share a theme, so that the rivalry has something to collide on.
"""

from .content import added, visible
from .faction_goals_6 import GOAL_BLOCKS, METHOD_BLOCKS
from .faction_goals_10 import GOALS_10, METHODS_10

# (theme, English, Spanish)
Goal = tuple[str, str, str]
# (English, Spanish)
Method = tuple[str, str]

GOALS: dict[str, list[Goal]] = {}
METHODS: dict[str, list[Method]] = {}

GOALS["guild"] = [
    (
        "money",
        "set one price for every workshop before the next fair",
        "fijar un precio único para todos los talleres antes de la próxima feria",
    ),
    (
        "money",
        "keep outsiders from selling cheap goods in the market",
        "impedir que los forasteros vendan género barato en el mercado",
    ),
    (
        "order",
        "pass a rule that only members may take on apprentices",
        "lograr una norma que reserve a los socios el tomar aprendices",
    ),
    (
        "land",
        "buy the sites of the workshops before their price rises",
        "comprar los solares de los talleres antes de que suban de precio",
    ),
    (
        "folk",
        "win a seat where the rules of the place are made",
        "conseguir un puesto donde se dictan las normas del lugar",
    ),
    (
        "money",
        "recover the tools that were seized for an old debt",
        "recuperar las herramientas embargadas por una vieja deuda",
    ),
    (
        "secrets",
        "learn how a rival workshop makes its best work",
        "averiguar cómo hace su mejor obra un taller rival",
    ),
    (
        "folk",
        "raise a hall for the guild before the year is out",
        "levantar una sede para el gremio antes de que acabe el año",
    ),
    (
        "faith",
        "make the guild's patron day a holiday for everybody",
        "lograr que el día del patrón del gremio sea fiesta para todos",
    ),
    (
        "money",
        "force the merchants to pay the old price for finished work",
        "obligar a los mercaderes a pagar el precio de siempre por la obra acabada",
    ),
]
METHODS["guild"] = [
    (
        "refusing to train or sell to anyone who undercuts the guild",
        "negándose a formar o a vender a quien rebaje los precios del gremio",
    ),
    (
        "paying a small fund to members in need and asking loyalty in return",
        "pagando un pequeño fondo a los socios en apuros y pidiendo lealtad a cambio",
    ),
    (
        "lending tools for nothing to whoever joins",
        "prestando herramientas sin cobrar a quien se une",
    ),
    (
        "stamping its work with a seal that buyers have learned to trust",
        "marcando su obra con un sello en el que los compradores confían",
    ),
    (
        "buying raw materials in bulk and rationing them among members",
        "comprando materia prima al por mayor y racionándola entre los socios",
    ),
    (
        "shaming rule-breakers in front of the whole market",
        "señalando ante todo el mercado a quien rompe las normas",
    ),
    (
        "slipping a coin to whoever checks the weights and measures",
        "untando a quien controla pesos y medidas",
    ),
    (
        "holding feasts that nobody in the trade can afford to miss",
        "dando banquetes a los que nadie del oficio puede faltar",
    ),
    (
        "sending its best apprentices to work for friendly houses",
        "enviando a sus mejores aprendices a trabajar para casas amigas",
    ),
    (
        "slowing every order of those who stand apart",
        "retrasando todos los encargos de quienes se mantienen aparte",
    ),
]

GOALS["merchants"] = [
    (
        "money",
        "buy up the whole stock of one trade before the season",
        "acaparar todo el género de un oficio antes de la temporada",
    ),
    (
        "money",
        "win the contract to supply the settlement through the winter",
        "conseguir el contrato de abastecer el lugar durante el invierno",
    ),
    (
        "land",
        "take over the best sites along the main road",
        "hacerse con los mejores solares junto al camino principal",
    ),
    (
        "order",
        "have the tolls lowered for its own caravans",
        "lograr que bajen los peajes para sus caravanas",
    ),
    (
        "money",
        "call in the debts of three smaller traders at once",
        "reclamar a la vez las deudas de tres comerciantes menores",
    ),
    (
        "secrets",
        "learn what a rival company has paid for its next cargo",
        "averiguar cuánto ha pagado una compañía rival por su próximo cargamento",
    ),
    (
        "folk",
        "see one of its own named to the body that rules the market",
        "ver a uno de los suyos en el cuerpo que manda en el mercado",
    ),
    (
        "money",
        "ruin a rival's good name before the next big sale",
        "arruinar el buen nombre de un rival antes de la próxima gran venta",
    ),
    ("land", "buy the warehouses that stand empty", "comprar los almacenes que están vacíos"),
    (
        "money",
        "agree one exchange rate for foreign coin and make it stick",
        "acordar un cambio único para la moneda extranjera e imponerlo",
    ),
]
METHODS["merchants"] = [
    (
        "lending small sums that nobody can repay in time",
        "prestando sumas pequeñas que nadie puede devolver a tiempo",
    ),
    ("buying a rival's debts and holding them", "comprando las deudas de un rival y guardándolas"),
    (
        "underselling the others until they give in",
        "vendiendo por debajo del precio hasta que los demás ceden",
    ),
    (
        "keeping a ledger of every favour owed in the market",
        "llevando un libro de todos los favores que se deben en el mercado",
    ),
    (
        "hiring the carters that nobody else can find",
        "contratando a los carreteros que nadie más encuentra",
    ),
    (
        "spreading word that a rival's goods are spoiled",
        "difundiendo que el género de un rival está estropeado",
    ),
    (
        "marrying its children into families with good roads",
        "casando a sus hijos con familias que tienen buenos caminos",
    ),
    (
        "paying the guards of the market to look elsewhere",
        "pagando a los vigilantes del mercado para que miren a otro lado",
    ),
    (
        "sharing its profits with whoever signs on for a year",
        "repartiendo beneficios con quien se compromete por un año",
    ),
    (
        "trading only through its own trusted agents",
        "comerciando solo a través de sus propios agentes de confianza",
    ),
]

GOALS["noble"] = [
    (
        "land",
        "win back the lands lost in an old lawsuit",
        "recuperar las tierras perdidas en un viejo pleito",
    ),
    (
        "order",
        "see an heir of the house confirmed before the year ends",
        "ver confirmado a un heredero de la casa antes de que acabe el año",
    ),
    (
        "folk",
        "arrange a marriage that brings the house a better name",
        "concertar un matrimonio que dé a la casa mejor nombre",
    ),
    ("order", "keep the ruling seat inside the family", "mantener el mando dentro de la familia"),
    (
        "money",
        "have the house's old tax exemption recognised again",
        "lograr que vuelva a reconocerse la antigua exención de impuestos de la casa",
    ),
    (
        "secrets",
        "find the papers that prove an old claim",
        "encontrar los papeles que prueban un viejo derecho",
    ),
    (
        "land",
        "close the common paths that cross the house's fields",
        "cerrar los caminos comunes que cruzan las tierras de la casa",
    ),
    (
        "faith",
        "have the house's founder honoured with a feast day",
        "conseguir que se honre al fundador de la casa con una fiesta",
    ),
    (
        "folk",
        "bring the best apprentices into the house's service",
        "llevar a los mejores aprendices al servicio de la casa",
    ),
    (
        "order",
        "put one of its own at the head of the guard",
        "poner a uno de los suyos al frente de la guardia",
    ),
]
METHODS["noble"] = [
    (
        "hosting dinners where no invitation can be refused",
        "ofreciendo cenas a las que no se puede rechazar la invitación",
    ),
    (
        "calling in favours that go back three generations",
        "cobrando favores que se remontan tres generaciones",
    ),
    (
        "sponsoring the young and then expecting their votes",
        "apadrinando a los jóvenes y esperando luego sus votos",
    ),
    (
        "lending the house's name to anyone who needs it, at a price",
        "prestando el nombre de la casa a quien lo necesita, a cambio de algo",
    ),
    (
        "letting old grievances be forgiven in public and kept in private",
        "perdonando los agravios en público y guardándolos en privado",
    ),
    (
        "sending gifts at every wedding and every funeral",
        "enviando regalos a cada boda y a cada entierro",
    ),
    (
        "threatening lawsuits that its rivals cannot afford",
        "amenazando con pleitos que sus rivales no pueden pagar",
    ),
    (
        "keeping a private list of who owes the house a kindness",
        "llevando una lista privada de quién debe un favor a la casa",
    ),
    (
        "planting its relatives in every office that is open",
        "colocando a sus parientes en todos los cargos que quedan libres",
    ),
    (
        "seeing that nothing is decided until the house has spoken",
        "procurando que nada se decida antes de que la casa hable",
    ),
]

GOALS["temple"] = [
    (
        "faith",
        "finish the new sanctuary before the feast of the dead",
        "terminar el nuevo santuario antes de la fiesta de los difuntos",
    ),
    (
        "faith",
        "bring back to worship the families who stopped coming",
        "devolver al culto a las familias que dejaron de venir",
    ),
    (
        "order",
        "have the order's calendar adopted for market days",
        "conseguir que el calendario de la orden rija los días de mercado",
    ),
    (
        "money",
        "collect the tithes that are three years overdue",
        "cobrar los diezmos atrasados desde hace tres años",
    ),
    (
        "land",
        "keep the order's fields out of the hands of lenders",
        "librar las tierras de la orden de los prestamistas",
    ),
    (
        "folk",
        "open a house for the sick and the old before winter",
        "abrir una casa para enfermos y ancianos antes del invierno",
    ),
    (
        "secrets",
        "recover a book that went missing in the last generation",
        "recuperar un libro que se perdió en la generación pasada",
    ),
    (
        "faith",
        "put down a preacher who teaches against the order",
        "acallar a un predicador que enseña contra la orden",
    ),
    (
        "order",
        "see the order's oaths accepted in the courts",
        "lograr que los tribunales admitan los juramentos de la orden",
    ),
    (
        "folk",
        "settle a feud between two families before the next feast",
        "poner fin a una enemistad entre dos familias antes de la próxima fiesta",
    ),
]
METHODS["temple"] = [
    (
        "giving alms to the poor and keeping count of them",
        "dando limosna a los pobres y llevando la cuenta",
    ),
    (
        "preaching on the day the market is fullest",
        "predicando el día en que el mercado está más lleno",
    ),
    ("hearing confessions and remembering them", "escuchando confesiones y recordándolas"),
    (
        "refusing the rites to those who defy the order",
        "negando los ritos a quienes desafían a la orden",
    ),
    (
        "sending its novices to teach the children to read",
        "enviando a sus novicios a enseñar a leer a los niños",
    ),
    (
        "blessing the work of those who are friendly to it",
        "bendiciendo el trabajo de quienes le son favorables",
    ),
    (
        "keeping the only record of births and burials",
        "guardando el único registro de nacimientos y entierros",
    ),
    (
        "fasting in public until its demands are heard",
        "ayunando en público hasta que se oigan sus peticiones",
    ),
    (
        "lending the order's silver at low interest",
        "prestando la plata de la orden con poco interés",
    ),
    (
        "hiding the persecuted and asking for their loyalty",
        "ocultando a los perseguidos y pidiéndoles lealtad",
    ),
]

GOALS["criminal"] = [
    (
        "money",
        "control every game of chance before the next fair",
        "controlar todos los juegos de azar antes de la próxima feria",
    ),
    (
        "order",
        "get one of its own out of the cells before the trial",
        "sacar a uno de los suyos del calabozo antes del juicio",
    ),
    (
        "money",
        "take the protection money of the market stalls",
        "quedarse con el dinero de la protección de los puestos del mercado",
    ),
    (
        "secrets",
        "find out who has been informing on its shipments",
        "descubrir quién ha estado delatando sus cargamentos",
    ),
    (
        "land",
        "take over the empty houses at the edge of the settlement",
        "ocupar las casas vacías de las afueras",
    ),
    (
        "money",
        "move a cargo of stolen goods before it can be traced",
        "dar salida a un cargamento robado antes de que lo rastreen",
    ),
    (
        "folk",
        "win the poor of one street away from the watch",
        "ganarse a los pobres de una calle frente a la guardia",
    ),
    ("order", "put one of the watch on its payroll", "meter a uno de la guardia en su nómina"),
    (
        "secrets",
        "get hold of a ledger that names its friends",
        "hacerse con un libro de cuentas que nombra a sus amigos",
    ),
    (
        "money",
        "force a rival band out of the night trade",
        "echar a una banda rival del negocio de la noche",
    ),
]
METHODS["criminal"] = [
    (
        "paying small debts for the desperate and collecting later",
        "pagando pequeñas deudas a los desesperados y cobrando después",
    ),
    (
        "leaving a sign on the door of whoever refuses",
        "dejando una marca en la puerta de quien se niega",
    ),
    (
        "lending money at an interest nobody can pay",
        "prestando dinero a un interés que nadie puede pagar",
    ),
    (
        "passing messages through children and beggars",
        "pasando mensajes por medio de niños y mendigos",
    ),
    (
        "keeping the favour of the people nobody else helps",
        "ganándose el favor de la gente a la que nadie más ayuda",
    ),
    (
        "leaving the stubborn a warning they cannot ignore",
        "dejando a los tercos un aviso que no pueden ignorar",
    ),
    (
        "selling silence to the people it has seen",
        "vendiendo silencio a quienes ha visto hacer algo",
    ),
    (
        "burying its goods in places that look innocent",
        "enterrando sus cosas en lugares de aspecto inocente",
    ),
    (
        "never taking more from one house than it can bear",
        "no sacando nunca a una casa más de lo que puede soportar",
    ),
    (
        "dressing its people as carters and washers",
        "disfrazando a los suyos de carreteros y lavanderos",
    ),
]

GOALS["guard"] = [
    (
        "order",
        "stop the thefts that began this season",
        "acabar con los robos que empezaron esta temporada",
    ),
    (
        "order",
        "have the night patrols doubled before the fair",
        "lograr que se doblen las rondas de noche antes de la feria",
    ),
    (
        "money",
        "win back the pay that was cut last year",
        "recuperar la paga que se recortó el año pasado",
    ),
    (
        "order",
        "catch whoever has been breaking the locks of the stores",
        "dar con quien ha estado forzando las cerraduras de los almacenes",
    ),
    (
        "folk",
        "make the settlement trust the watch again",
        "lograr que el lugar vuelva a fiarse de la guardia",
    ),
    (
        "secrets",
        "find out who sells the watch's rounds to outsiders",
        "averiguar quién vende a forasteros las rondas de la guardia",
    ),
    (
        "land",
        "get a proper barracks built at the edge of the settlement",
        "conseguir que se construya un cuartel digno en las afueras",
    ),
    (
        "order",
        "keep armed strangers out of the market",
        "mantener a los forasteros armados fuera del mercado",
    ),
    (
        "faith",
        "have the watch's fallen honoured every year",
        "conseguir que se honre cada año a los caídos de la guardia",
    ),
    (
        "order",
        "arrest somebody whom everyone knows and nobody names",
        "detener a alguien a quien todos conocen y nadie nombra",
    ),
]
METHODS["guard"] = [
    (
        "walking the same streets at different hours",
        "recorriendo las mismas calles a horas distintas",
    ),
    ("paying informers out of its own pockets", "pagando a los confidentes de su propio bolsillo"),
    ("searching carts at the gates without notice", "registrando carros en las puertas sin avisar"),
    (
        "turning a blind eye to small sins in return for news",
        "haciendo la vista gorda ante pecados menores a cambio de noticias",
    ),
    (
        "training the young men of the settlement for nothing",
        "adiestrando gratis a los jóvenes del lugar",
    ),
    (
        "holding every suspect until the next market day",
        "reteniendo a todo sospechoso hasta el siguiente día de mercado",
    ),
    (
        "keeping a list of who has been seen where",
        "llevando una lista de quién ha sido visto dónde",
    ),
    (
        "sharing the watch's meals with the poor",
        "compartiendo las comidas de la guardia con los pobres",
    ),
    (
        "posting its own men at the doors of its friends",
        "apostando a los suyos a la puerta de sus amigos",
    ),
    (
        "answering to the captain and to nobody else",
        "respondiendo ante el capitán y ante nadie más",
    ),
]

GOALS["scholars"] = [
    (
        "secrets",
        "decipher a text that nobody here has been able to read",
        "descifrar un texto que nadie de aquí ha podido leer",
    ),
    (
        "secrets",
        "copy a book before its owner takes it away",
        "copiar un libro antes de que su dueño se lo lleve",
    ),
    (
        "folk",
        "open a school for the children of the poor",
        "abrir una escuela para los hijos de los pobres",
    ),
    (
        "money",
        "obtain a patron who will pay for one more year of study",
        "conseguir un mecenas que pague otro año de estudio",
    ),
    (
        "faith",
        "prove that an old miracle had a natural cause",
        "demostrar que un viejo milagro tuvo una causa natural",
    ),
    (
        "land",
        "keep the site of its work from being sold",
        "evitar que se venda el lugar donde trabaja",
    ),
    (
        "secrets",
        "recover the notes of a master who died without heirs",
        "recuperar los apuntes de un maestro que murió sin herederos",
    ),
    (
        "order",
        "be allowed to advise on the rules that the settlement makes",
        "que se le permita aconsejar sobre las normas que dicta el lugar",
    ),
    (
        "secrets",
        "learn who has been tearing pages out of the records",
        "descubrir quién arranca páginas de los registros",
    ),
    (
        "money",
        "sell its maps and almanacs to every traveller",
        "vender sus mapas y almanaques a todo viajero",
    ),
]
METHODS["scholars"] = [
    (
        "trading copies of rare pages with distant colleagues",
        "intercambiando copias de páginas raras con colegas lejanos",
    ),
    (
        "teaching in exchange for favours rather than fees",
        "enseñando a cambio de favores y no de tasas",
    ),
    ("keeping the best sources to itself", "guardándose las mejores fuentes"),
    (
        "quarrelling in public about trifles to hide what matters",
        "disputando en público por nimiedades para ocultar lo importante",
    ),
    (
        "lending books to those who will owe a debt for them",
        "prestando libros a quienes quedarán en deuda por ellos",
    ),
    ("writing letters on behalf of those who cannot", "escribiendo cartas por quienes no saben"),
    ("noting down what is said in its presence", "anotando lo que se dice en su presencia"),
    (
        "offering its learning to both sides of a quarrel",
        "ofreciendo su saber a ambos lados de una disputa",
    ),
    (
        "meeting at night to read what is not meant for all",
        "reuniéndose de noche para leer lo que no es para todos",
    ),
    (
        "testing newcomers with questions that have no good answer",
        "poniendo a prueba a los recién llegados con preguntas sin buena respuesta",
    ),
]

GOALS["popular"] = [
    (
        "money",
        "force the price of bread down before winter",
        "bajar el precio del pan antes del invierno",
    ),
    (
        "land",
        "open the closed common land to everyone again",
        "volver a abrir a todos las tierras comunales cerradas",
    ),
    (
        "order",
        "get the unfair fines of the last year cancelled",
        "lograr que se anulen las multas injustas del año pasado",
    ),
    (
        "folk",
        "choose one of its own to speak for the poor",
        "elegir a uno de los suyos para hablar en nombre de los pobres",
    ),
    (
        "money",
        "have the rents of the poorest houses lowered",
        "lograr que bajen los alquileres de las casas más pobres",
    ),
    (
        "order",
        "free the people who were jailed after the last protest",
        "liberar a los encarcelados tras la última protesta",
    ),
    (
        "secrets",
        "make public how the settlement's money is spent",
        "hacer público en qué se gasta el dinero del lugar",
    ),
    (
        "folk",
        "set up a common kitchen before the cold comes",
        "montar una cocina común antes de que llegue el frío",
    ),
    ("faith", "stop the rich from ending a festival", "evitar que los ricos acaben con una fiesta"),
    (
        "land",
        "stop the eviction of the families on one street",
        "detener el desahucio de las familias de una calle",
    ),
]
METHODS["popular"] = [
    (
        "gathering in the square whenever a rule is announced",
        "reuniéndose en la plaza cada vez que se anuncia una norma",
    ),
    (
        "refusing to work until its demands are heard",
        "negándose a trabajar hasta que se oigan sus demandas",
    ),
    (
        "writing its demands on the walls at night",
        "escribiendo sus demandas en las paredes por la noche",
    ),
    (
        "sharing what little it has with the neediest first",
        "compartiendo lo poco que tiene empezando por los más necesitados",
    ),
    (
        "passing the word by song from door to door",
        "pasando la voz con canciones de puerta en puerta",
    ),
    (
        "hiding a speaker whom the watch is looking for",
        "escondiendo a un orador al que busca la guardia",
    ),
    (
        "boycotting the shops that mistreat their workers",
        "boicoteando las tiendas que maltratan a sus empleados",
    ),
    (
        "sending the children to say what the adults cannot",
        "enviando a los niños a decir lo que los adultos no pueden",
    ),
    ("turning every funeral into a meeting", "convirtiendo cada entierro en una asamblea"),
    (
        "asking the same question at every public meeting",
        "haciendo la misma pregunta en cada reunión pública",
    ),
]

GOALS["farmers"] = [
    ("land", "keep the common pasture from being fenced", "evitar que cierren el pasto comunal"),
    (
        "money",
        "agree a fair price for the next harvest before the buyers arrive",
        "pactar un precio justo para la próxima cosecha antes de que lleguen los compradores",
    ),
    (
        "land",
        "settle a boundary quarrel that has lasted two generations",
        "zanjar una disputa de lindes que dura dos generaciones",
    ),
    ("folk", "build a shared store for the winter", "construir un almacén común para el invierno"),
    (
        "order",
        "have the village's old rule on water use obeyed again",
        "lograr que vuelva a cumplirse la vieja norma sobre el uso del agua",
    ),
    (
        "money",
        "pay off the debt that all the families owe to one lender",
        "saldar la deuda que todas las familias tienen con un mismo prestamista",
    ),
    (
        "faith",
        "hold the harvest feast on the old day, not the new one",
        "celebrar la fiesta de la cosecha en el día de siempre y no en el nuevo",
    ),
    (
        "folk",
        "take on newcomers without losing the village's customs",
        "acoger a los recién llegados sin perder las costumbres del pueblo",
    ),
    (
        "land",
        "buy the field that its owner wants to sell to a stranger",
        "comprar el campo que su dueño quiere vender a un forastero",
    ),
    (
        "secrets",
        "find out who has been moving the boundary stones",
        "descubrir quién mueve los mojones",
    ),
]
METHODS["farmers"] = [
    (
        "meeting at the end of the working day to vote with raised hands",
        "reuniéndose al acabar la jornada para votar a mano alzada",
    ),
    ("lending seed and tools to those who join", "prestando semillas y aperos a quien se une"),
    (
        "refusing to sell to any buyer who cheats one of them",
        "negándose a vender a quien estafe a uno de ellos",
    ),
    (
        "working the fields of a sick neighbour by turns",
        "trabajando por turnos los campos de un vecino enfermo",
    ),
    (
        "keeping the old boundary records in the memory of its eldest",
        "guardando los registros de lindes en la memoria de sus mayores",
    ),
    (
        "sharing the oxen and the labour at the busy times",
        "compartiendo bueyes y brazos en las épocas de más trabajo",
    ),
    (
        "answering insults with silence and the seasons with patience",
        "respondiendo a los insultos con silencio y a las estaciones con paciencia",
    ),
    (
        "sending the young to the fairs to learn the prices",
        "enviando a los jóvenes a las ferias a aprender los precios",
    ),
    (
        "shunning anyone who breaks a promise about the water",
        "dando de lado a quien rompe una promesa sobre el agua",
    ),
    (
        "settling every dispute at the long table after the feast",
        "resolviendo cada disputa en la mesa larga tras la fiesta",
    ),
]

GOALS["caravaneers"] = [
    (
        "money",
        "win the right to unload first at the market",
        "ganar el derecho a descargar primero en el mercado",
    ),
    (
        "order",
        "have the tolls on the main road lowered",
        "lograr que bajen los peajes del camino principal",
    ),
    (
        "land",
        "get a safe camping ground near the post",
        "conseguir un lugar seguro para acampar junto al puesto",
    ),
    (
        "money",
        "keep the price of fodder from rising before the big caravans",
        "evitar que suba el forraje antes de las grandes caravanas",
    ),
    (
        "secrets",
        "learn which routes the bandits have been using",
        "averiguar qué rutas han usado los bandidos",
    ),
    (
        "order",
        "hire guards that will not run at the first arrow",
        "contratar guardias que no huyan a la primera flecha",
    ),
    (
        "money",
        "agree one rate for carrying goods and make every driver keep it",
        "acordar una tarifa única de transporte y hacer que todos la respeten",
    ),
    (
        "folk",
        "be paid fairly for the last three shipments",
        "cobrar lo justo por los tres últimos envíos",
    ),
    (
        "secrets",
        "find out who tells the bandits when a rich caravan leaves",
        "saber quién avisa a los bandidos cuando sale una caravana rica",
    ),
    (
        "land",
        "keep the best wells for those who drive the oldest routes",
        "reservar los mejores pozos para quienes recorren las rutas más antiguas",
    ),
]
METHODS["caravaneers"] = [
    (
        "sharing the news of the road before anyone else hears it",
        "compartiendo las noticias del camino antes de que nadie más las sepa",
    ),
    (
        "travelling together for safety and splitting the cost of guards",
        "viajando juntos por seguridad y repartiendo el coste de la escolta",
    ),
    (
        "marking the safe wells with signs that outsiders cannot read",
        "marcando los pozos seguros con señales que los forasteros no saben leer",
    ),
    (
        "refusing to carry goods for anyone who has cheated a driver",
        "negándose a llevar la carga de quien ha estafado a un conductor",
    ),
    (
        "trading mounts and wagons among its own at cost",
        "intercambiando monturas y carros entre los suyos a precio de coste",
    ),
    (
        "keeping a list of honest innkeepers along the road",
        "llevando una lista de posaderos honrados del camino",
    ),
    (
        "telling long stories that hide what it knows",
        "contando largas historias que ocultan lo que sabe",
    ),
    (
        "paying a share to whoever guides it through the hills",
        "pagando una parte a quien la guía por las colinas",
    ),
    (
        "arriving all at once to strain the market",
        "llegando todos a la vez para saturar el mercado",
    ),
    (
        "lending a spare wheel to anyone who will remember it",
        "prestando una rueda de repuesto a quien lo recuerde después",
    ),
]

GOALS["veterans"] = [
    (
        "money",
        "be paid the arrears that were promised after the last campaign",
        "cobrar los atrasos prometidos tras la última campaña",
    ),
    (
        "order",
        "have the oldest soldiers excused from the night watch",
        "lograr que los soldados más viejos queden libres de la guardia nocturna",
    ),
    (
        "folk",
        "get a pension for the widows of the fallen",
        "conseguir una pensión para las viudas de los caídos",
    ),
    (
        "order",
        "keep a young officer from changing the old drills",
        "evitar que un joven oficial cambie los viejos ejercicios",
    ),
    (
        "secrets",
        "find out who sold the garrison's orders to the other side",
        "averiguar quién vendió las órdenes de la guarnición al otro bando",
    ),
    (
        "faith",
        "raise a stone for the dead of the last siege",
        "levantar una piedra por los muertos del último asedio",
    ),
    (
        "land",
        "be granted the fields that were promised in lieu of pay",
        "recibir los campos prometidos en lugar de paga",
    ),
    (
        "order",
        "stop the newest recruits from being posted to the safest walls",
        "impedir que los reclutas más nuevos sean destinados a los muros más seguros",
    ),
    (
        "money",
        "recover the chest of pay that went missing on the road",
        "recuperar el cofre de la paga que desapareció en el camino",
    ),
    (
        "folk",
        "see a respected sergeant promoted at last",
        "ver por fin ascendido a un sargento respetado",
    ),
]
METHODS["veterans"] = [
    (
        "closing ranks whenever an outsider asks questions",
        "cerrando filas cuando un forastero hace preguntas",
    ),
    (
        "sharing rations and stories with the recruits",
        "compartiendo raciones e historias con los reclutas",
    ),
    (
        "drinking together every payday and settling debts there",
        "bebiendo juntos cada día de paga y saldando allí las deudas",
    ),
    (
        "keeping the garrison's old customs alive",
        "manteniendo vivas las viejas costumbres de la guarnición",
    ),
    (
        "passing orders by word of mouth before they are written",
        "pasando las órdenes de boca en boca antes de que se escriban",
    ),
    (
        "looking after the wounded without asking the officers",
        "cuidando de los heridos sin consultar a los oficiales",
    ),
    ("training the best recruits in secret", "adiestrando en secreto a los mejores reclutas"),
    (
        "putting its own men on every duty that matters",
        "poniendo a los suyos en todos los servicios que importan",
    ),
    (
        "speaking for the whole garrison at the commander's table",
        "hablando en nombre de toda la guarnición ante la mesa del mando",
    ),
    (
        "refusing to carry out orders it thinks are foolish, politely",
        "negándose, con buenos modales, a cumplir las órdenes que juzga necias",
    ),
]

GOALS["household"] = [
    (
        "order",
        "keep a favourite steward from being dismissed",
        "evitar que despidan a un mayordomo apreciado",
    ),
    (
        "money",
        "see the household's wages paid on time again",
        "conseguir que vuelvan a pagarse a tiempo los salarios de la casa",
    ),
    (
        "secrets",
        "find out who is copying the household's letters",
        "descubrir quién copia las cartas de la casa",
    ),
    (
        "folk",
        "arrange a marriage into a family of better standing",
        "concertar un matrimonio con una familia de mejor posición",
    ),
    (
        "land",
        "keep the best rooms of the house for its own",
        "conservar las mejores estancias de la casa para los suyos",
    ),
    (
        "order",
        "have a trusted cousin named to look after the accounts",
        "lograr que se nombre a un primo de confianza para llevar las cuentas",
    ),
    (
        "money",
        "stop the sale of the household's old silver",
        "impedir la venta de la vieja plata de la casa",
    ),
    (
        "faith",
        "keep the household's old rites from being dropped",
        "evitar que se abandonen los viejos ritos de la casa",
    ),
    (
        "secrets",
        "learn what the head of the house intends to do about the inheritance",
        "saber qué piensa hacer con la herencia quien manda en la casa",
    ),
    (
        "folk",
        "win the favour of the person who really decides",
        "ganarse el favor de quien de verdad decide",
    ),
]
METHODS["household"] = [
    (
        "serving the dinner that suits whoever is being flattered",
        "sirviendo la cena que conviene a quien se quiere halagar",
    ),
    (
        "whispering in the right ear at the right hour",
        "susurrando al oído oportuno a la hora oportuna",
    ),
    (
        "losing the letters that it would rather not deliver",
        "perdiendo las cartas que prefiere no entregar",
    ),
    ("remembering every name and every slight", "recordando cada nombre y cada desaire"),
    (
        "making itself needed in a hundred small ways",
        "haciéndose imprescindible de cien pequeñas maneras",
    ),
    (
        "sharing out the household's gossip in measured portions",
        "repartiendo los chismes de la casa en raciones medidas",
    ),
    (
        "keeping the keys of rooms that others forget",
        "guardando las llaves de estancias que los demás olvidan",
    ),
    (
        "spending the household's money slowly and in its own favour",
        "gastando el dinero de la casa despacio y en su provecho",
    ),
    (
        "turning visitors into friends or into enemies, as needed",
        "convirtiendo a las visitas en amigas o en enemigas, según convenga",
    ),
    (
        "never being seen to disagree with the head of the house",
        "no dejándose ver nunca en desacuerdo con quien manda en la casa",
    ),
]

GOALS["burghers"] = [
    (
        "money",
        "pay for new paving of the main streets before the rains",
        "pagar el nuevo empedrado de las calles principales antes de las lluvias",
    ),
    (
        "order",
        "have the city's rules written down where everyone can read them",
        "lograr que las normas de la ciudad se escriban donde todos puedan leerlas",
    ),
    (
        "money",
        "cut the taxes that fall on the workshops",
        "reducir los impuestos que pesan sobre los talleres",
    ),
    (
        "folk",
        "win a say in who is named to the city's offices",
        "tener voz a la hora de repartir los cargos de la ciudad",
    ),
    (
        "land",
        "stop the great houses from buying the whole of one street",
        "impedir que las grandes casas compren una calle entera",
    ),
    (
        "order",
        "have the watch answer to the burghers and not to the great houses",
        "hacer que la guardia responda ante los vecinos y no ante las grandes casas",
    ),
    (
        "secrets",
        "see the city's accounts opened to inspection",
        "lograr que se abran a inspección las cuentas de la ciudad",
    ),
    (
        "money",
        "build a shared market hall before the next fair",
        "construir una lonja común antes de la próxima feria",
    ),
    (
        "faith",
        "keep the city's old holidays from being shortened",
        "evitar que se acorten las viejas fiestas de la ciudad",
    ),
    (
        "folk",
        "raise a fund for the families ruined by the last fire",
        "reunir una colecta para las familias arruinadas por el último incendio",
    ),
]
METHODS["burghers"] = [
    (
        "petitioning in the same words every month",
        "presentando cada mes la misma petición con las mismas palabras",
    ),
    (
        "organising the neighbourhood watches itself",
        "organizando por su cuenta las rondas de vecinos",
    ),
    (
        "paying for the repairs that the city will not",
        "pagando las reparaciones que la ciudad no hace",
    ),
    (
        "publishing the names of those who dodge the taxes",
        "publicando los nombres de quienes eluden los impuestos",
    ),
    (
        "lending money to the city and watching how it is spent",
        "prestando dinero a la ciudad y vigilando cómo se gasta",
    ),
    (
        "meeting in a different house every week to avoid notice",
        "reuniéndose cada semana en una casa distinta para no llamar la atención",
    ),
    ("sending its young to learn the law", "enviando a sus jóvenes a aprender leyes"),
    (
        "withholding rent from the landlords of the great houses",
        "reteniendo el alquiler a los propietarios de las grandes casas",
    ),
    (
        "sharing out the work of the city's festivals",
        "repartiéndose el trabajo de las fiestas de la ciudad",
    ),
    (
        "praising the officials loudly and watching them quietly",
        "alabando a los cargos en voz alta y vigilándolos en voz baja",
    ),
]

GOALS["court"] = [
    (
        "order",
        "have its candidate named to the highest office before the year turns",
        "lograr que su candidato sea nombrado para el cargo más alto antes de que acabe el año",
    ),
    (
        "money",
        "take over the collection of the realm's taxes in one province",
        "hacerse con el cobro de los impuestos de una provincia",
    ),
    (
        "secrets",
        "learn what the other parties say in front of the sovereign",
        "saber qué dicen los otros bandos ante el soberano",
    ),
    (
        "folk",
        "see a marriage made that ties two great families together",
        "ver concertado un matrimonio que una a dos grandes familias",
    ),
    (
        "order",
        "keep a hated minister from being dismissed or promoted",
        "evitar que un ministro odiado sea destituido o ascendido",
    ),
    (
        "land",
        "be granted the lands of a family that has fallen from favour",
        "recibir las tierras de una familia caída en desgracia",
    ),
    (
        "faith",
        "see the court's chaplain named to the highest church seat",
        "ver a su capellán nombrado para la sede religiosa más alta",
    ),
    (
        "secrets",
        "uncover who has been writing the anonymous letters",
        "descubrir quién escribe las cartas anónimas",
    ),
    (
        "order",
        "get the army's pay approved without the other parties' help",
        "conseguir que se apruebe la paga del ejército sin ayuda de los demás bandos",
    ),
    (
        "money",
        "win the sole right to supply the court's table",
        "ganar el derecho exclusivo de abastecer la mesa de la corte",
    ),
]
METHODS["court"] = [
    (
        "praising the sovereign in every speech and the rivals in none",
        "elogiando al soberano en cada discurso y a los rivales en ninguno",
    ),
    ("trading appointments like coins", "negociando nombramientos como si fueran monedas"),
    ("holding the best seats at every ceremony", "ocupando los mejores asientos en cada ceremonia"),
    ("planting servants in every rival house", "colocando criados en todas las casas rivales"),
    (
        "granting pensions that must be earned again each year",
        "concediendo pensiones que hay que volver a ganar cada año",
    ),
    (
        "rewriting old precedents when it suits it",
        "reescribiendo los viejos precedentes cuando le conviene",
    ),
    (
        "hosting the foreign envoys before the others can",
        "recibiendo a los enviados extranjeros antes que los demás",
    ),
    (
        "spreading a witty rumour about each rival",
        "difundiendo un rumor ingenioso sobre cada rival",
    ),
    (
        "keeping the sovereign amused and well informed",
        "manteniendo al soberano entretenido y bien informado",
    ),
    (
        "offering shelter to the favourites of fallen ministers",
        "dando cobijo a los favoritos de los ministros caídos",
    ),
]

KINDS = tuple(GOALS)

# Goals that a faction would not say in public (spying, ruin, a cover-up): only a hidden faction
# has them, and the game master section tells them. Indexes into ``GOALS[kind]``.
PRIVATE: dict[str, frozenset[int]] = {
    "guild": frozenset({6}),
    "merchants": frozenset({0, 4, 5, 7}),
    "temple": frozenset({7}),
    "criminal": frozenset({3, 5, 7, 8}),
    "guard": frozenset({5, 9}),
    "scholars": frozenset({4}),
    "veterans": frozenset({4}),
    "household": frozenset({2, 8, 9}),
    "court": frozenset({2, 4}),
}

# Content version 6: 50 more goals and 50 more methods for every kind, after every earlier one so
# that no index of versions 1 to 5 moves; the new goals that only a hidden faction may have join
# ``PRIVATE`` under their own indexes.
for _kind in KINDS:
    _private = set(PRIVATE.get(_kind, frozenset()))
    for _is_private, _theme, _en, _es in GOAL_BLOCKS[_kind]:
        if _is_private:
            _private.add(len(GOALS[_kind]))
        GOALS[_kind].append(added(6, (_theme, _en, _es)))
    PRIVATE[_kind] = frozenset(_private)
    METHODS[_kind] += [added(6, method) for method in METHOD_BLOCKS[_kind]]

# Content version 10: sixteen more kinds of faction. Every option of a new kind is of version 10,
# so an older version has none of them (and ``society_factions`` never draws the kind there).
NEW_KINDS = tuple(GOALS_10)
for _kind in NEW_KINDS:
    _private = set()
    GOALS[_kind] = []
    for _is_private, _theme, _en, _es in GOALS_10[_kind]:
        if _is_private:
            _private.add(len(GOALS[_kind]))
        GOALS[_kind].append(added(10, (_theme, _en, _es)))
    PRIVATE[_kind] = frozenset(_private)
    METHODS[_kind] = [added(10, method) for method in METHODS_10[_kind]]
ALL_KINDS = KINDS + NEW_KINDS


def public_goals(kind: str) -> list[tuple[str, str, str]]:
    """The goals that a faction of this kind can state openly."""
    return [
        g for i, g in enumerate(visible(GOALS[kind])) if i not in PRIVATE.get(kind, frozenset())
    ]
