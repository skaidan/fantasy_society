"""How each of the first kinds of faction goes about its goals (see ``goals``)."""


# What each kind of faction wants and how it goes about it, in English and Spanish.
#
# A goal is something that can be won or lost soon, an infinitive ("buy every stall before the
# fair"); a method is a gerund ("lending small sums that nobody can repay"). Both are written to
# follow "wants to" / "wants to ... by" and "quiere" / "lo intenta" without changing a word, and
# none of them claims a building, a river or a trade that the data of a settlement could deny.
#
# Every goal has a ``theme``: money, land, faith, order, secrets or folk. Two factions can be
# rivals only when their goals share a theme, so that the rivalry has something to collide on.

# (English, Spanish)
Method = tuple[str, str]

METHODS: dict[str, list[Method]] = {}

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


# More faction goals and methods: 50 of each for every kind.
#
# One option a line, English and Spanish apart by `` || ``, in a block that starts with the header
# ``[kind]``; ``#`` lines name a theme and are skipped. A goal line starts with its theme and a
# bar (``money | ...``); a ``!`` before the theme (``!secrets | ...``) marks a goal that a faction
# would not say in public (spying, the ruin of a rival, a cover-up, a crime), which only a hidden
# faction has. ``factions.goals`` appends each block to its first list, and the private goals of a
# block are added to ``PRIVATE``. ``tests/test_faction_goals_more.py`` holds every line to the rules.
#
# A goal is an infinitive read after "wants to" / "Quiere", "Its declared aim is to" / "Su objetivo
# declarado es" and "For now it is working to" / "Por ahora trabaja para"; a method is a gerund
# read after "works by" / "Actúa" and "it goes about it by".

# (English, Spanish)
NewMethod = tuple[str, str]

METHODS_TEXT = """
[burghers]
drafting its own rules and asking the authorities to approve them || redactando sus propias normas y pidiendo a las autoridades que las aprueben
paying the lawyers who argue its case before the officials || pagando a los abogados que defienden su causa ante los funcionarios
voting on every expense of the common chest || votando cada gasto de la caja común
keeping the standard weights in a house that nobody else may enter || guardando las pesas patrón en una casa donde no entra nadie más
joining together to refuse a tax that was never agreed || uniéndose para rechazar un impuesto que nunca se acordó
buying influence on the council one favour at a time || comprando influencia en el consejo, favor a favor
sending a delegation to the sovereign with gifts and grievances || enviando al soberano una comisión con regalos y quejas
sponsoring a clock or a statue with its name on it || costeando un reloj o una estatua con su nombre
calling every public meeting in the name of order || convocando cada reunión pública en nombre del orden
speaking for the whole community in a voice that nobody elected || hablando por toda la comunidad con una voz que nadie eligió
pooling money to hire a lawyer against the greatest landowners || juntando dinero para contratar a un abogado contra los grandes terratenientes
reviewing the books of every office it distrusts || revisando las cuentas de cada oficina de la que desconfía
paying the neighbourhood watch from its own funds and expecting favours || pagando la ronda vecinal con sus fondos y esperando favores
wearing the same fine cloth to every public occasion || vistiendo el mismo buen paño en cada acto público
buying the debts of a noble house, quietly || adquiriendo en silencio las deudas de una casa noble
asking the clergy to bless its undertakings, and its dues || pidiendo al clero que bendiga sus empresas y sus cuotas
opening its doors to a visiting delegation before the council can || abriendo sus puertas a una delegación visitante antes que el consejo
hosting dinners at which the powerful meet the useful || ofreciendo cenas donde los poderosos conocen a los útiles
trading its vote for a road repaired in its own district || cambiando su voto por un camino arreglado en su propio barrio
recording, in a neat hand, every promise a candidate makes || anotando con letra pulcra cada promesa de un candidato
sponsoring an annual feast at which its own are served first || patrocinando una fiesta anual en la que los suyos son servidos primero
making sure the best apprenticeships go to its own offspring || procurando que las mejores plazas de aprendiz vayan a su descendencia
lending to the artisans at a rate they can bear and no more || prestando a los artesanos a un interés soportable y nada más
founding a company of volunteers to keep order || fundando una compañía de voluntarios para mantener el orden
choosing its own representatives in a vote nobody else may watch || eligiendo a sus representantes en una votación que nadie más puede presenciar
remembering, at every renewal, who supported whom || recordando, en cada renovación, quién apoyó a quién
funding a public notice that praises the generosity of its donors || costeando un anuncio público que alaba la generosidad de sus donantes
buying up the houses that stand where the council means to build || comprando las casas donde el consejo piensa edificar
asking each member for a quarterly sum and a monthly favour || pidiendo a cada miembro una suma trimestral y un favor mensual
cultivating a reputation for fair dealing and strict bargains || cultivando fama de tratos justos y negocios estrictos
publishing the accounts of every project the council starts || publicando las cuentas de cada obra que el consejo emprende
naming a street, a lane or a bench after a generous donor || dando a una calle, un callejón o un banco el nombre de un donante generoso
working in small groups so that nothing can be pinned on all || trabajando en pequeños grupos para que no se pueda culpar a todos
turning every complaint against the powerful into a formal petition || convirtiendo cada queja contra los poderosos en una petición formal
inviting the council's clerks to dinner || invitando a cenar a los escribanos del consejo
dressing its offspring as if they were already rich || vistiendo a su descendencia como si ya fuera rica
pushing the authorities to adopt its measures and its fashions || empujando a las autoridades a adoptar sus medidas y sus modas
asking the guilds for a loan and a signature || pidiendo a los gremios un préstamo y una firma
refusing to pay for a festival it does not control || negándose a pagar una fiesta que no controla
sharing the cost of a lawsuit against negligent landlords || repartiendo el coste de un pleito contra propietarios negligentes
insisting that every contract be written down and witnessed || insistiendo en que cada contrato se escriba y se testifique
making a show of thrift in public and of splendour at home || haciendo gala de ahorro en público y de esplendor en casa
settling its dues to the church as loudly as it can || pagando sus diezmos a la iglesia con todo el ruido posible
lobbying the officials with small gifts at every turn || agasajando a los funcionarios con pequeños regalos a cada paso
holding its meetings in the same room so that all know where to find it || reuniéndose siempre en la misma sala para que todos sepan dónde encontrar a sus miembros
recommending its own for every opening in the public service || recomendando a los suyos para cada vacante del servicio público
selling its endorsement to the highest bidder || vendiendo su aval al mejor postor
keeping the poor in its debt and the powerful in its dinners || manteniendo a los pobres en deuda y a los poderosos en sus cenas
building a name for good sense by always taking its time to speak || ganando fama de sensatez por tardar siempre en hablar
making a pamphlet against a rival appear without a trace || haciendo aparecer un panfleto contra un rival sin dejar rastro
[caravaneers]
travelling in a long column so that thieves count the guards, not the loads || viajando en larga columna para que los ladrones cuenten los guardias y no las cargas
leaving a coded mark at every crossing for the caravans behind || dejando una marca cifrada en cada cruce para las caravanas que vienen detrás
rotating the lead wagon so that no one carries all the risk || turnando el carro delantero para que nadie cargue con todo el riesgo
selling news of the road to anyone with a coin || vendiendo noticias del camino a quien tenga una moneda
trading the same bale three times between camps || cambiando el mismo fardo tres veces entre campamentos
pitching camp in a ring and charging for the shelter within || montando el campamento en círculo y cobrando por el abrigo del interior
hiring guides from the places it crosses || contratando guías de los lugares que atraviesa
tasting the water before the beasts drink || probando el agua antes de que beban las bestias
bribing the toll collectors with the goods they like best || sobornando a los cobradores de peaje con las mercancías que más les gustan
swapping drivers with other caravans to confuse the pursuers || intercambiando conductores con otras caravanas para despistar a los perseguidores
keeping a written record of every well, ford and safe camp || llevando un registro escrito de cada pozo, vado y campamento seguro
selling a map of the road and a different one to its rival || vendiendo un mapa del camino y otro distinto a su rival
travelling by night when the patrols are few || viajando de noche cuando hay pocas patrullas
hiding its richest cargo under a pile of cheap goods || ocultando la carga más valiosa bajo un montón de mercancía barata
ferrying messages for anyone and reading them first || transportando mensajes para cualquiera y leyéndolos antes
splitting the profits of each trip by the weight of the share || repartiendo el beneficio de cada viaje según el peso de cada parte
leaving the sick and the lame at the nearest safe camp || dejando a los enfermos y cojos en el campamento seguro más cercano
shortening the route for a price and lengthening it for another || acortando la ruta por un precio y alargándola por otro
spreading tales of bandits ahead of its own approach || difundiendo cuentos de bandoleros antes de su llegada
paying a tithe to the road's holy places and a bribe to its thieves || pagando un diezmo a los lugares santos del camino y un soborno a sus ladrones
disguising a fine caravan as a poor one || disfrazando una buena caravana de pobre
hailing every other caravan by name at a distance || saludando a cada caravana por su nombre desde lejos
scattering coin at the edge of each settlement for its luck || esparciendo monedas a la entrada de cada lugar para tener suerte
breeding its own beasts and letting nobody else buy them || criando sus propias bestias y sin vender ninguna a nadie
switching the order of its wagons every night to confuse thieves || cambiando cada noche el orden de sus carros para confundir a los ladrones
learning a phrase of every language of the road || aprendiendo una frase de cada lengua del camino
carrying gifts for every settlement on the route and bringing small debts back || llevando regalos para cada lugar de la ruta y trayendo pequeñas deudas
sharing a cup of strong drink with every new traveller || compartiendo un trago fuerte con cada viajero nuevo
setting the order of the march by who paid for what || fijando el orden de marcha según quién ha pagado qué
trading cargo for secrets when a bargain is poor || trocando carga por secretos cuando un trato es malo
timing its arrival for the day before a feast || calculando su llegada para el día antes de una fiesta
towing an empty spare cart on every route || arrastrando un carro de repuesto vacío por cada ruta
taking the long way round to avoid a guard's attention || dando un rodeo largo para esquivar la atención de la guardia
telling every stranger the same stories about the last stop || contando a cada forastero las mismas historias sobre la última parada
changing the sign on its wagons at each border of the region || cambiando el emblema de sus carros en cada frontera de la región
leaving crates in the care of local friends for later || dejando cajas al cuidado de amigos locales para más adelante
trading in its own debts, which circulate like coin || comerciando con sus propias deudas, que circulan como monedas
waiting at a crossroads until a better offer arrives || esperando en una encrucijada hasta que llegue una oferta mejor
hauling the post of the great houses and marking who sends what || transportando el correo de las casas grandes y anotando quién envía qué
hiring the idle to carry what the beasts cannot || contratando a los ociosos para cargar lo que las bestias no pueden
sorting its cargo by how soon it spoils || ordenando la carga según lo que antes se estropea
keeping its drivers sober in the morning and happy at night || manteniendo a los conductores sobrios por la mañana y contentos por la noche
sending an advance rider to tell lies about its arrival || adelantando a un jinete que cuente mentiras sobre su llegada
naming a price at the start of a journey and a higher one at its end || fijando un precio al empezar el viaje y uno mayor al terminarlo
guiding fugitives across the hills for a modest fee || guiando a fugitivos por los montes por una tarifa módica
dividing the cargo into small lots so a single loss is not ruin || dividiendo la carga en pequeños lotes para que una pérdida no sea la ruina
telling fortunes at the campfire to learn about the people nearby || echando la buenaventura junto a la hoguera para enterarse de lo que pasa cerca
refusing to carry anything that cannot be burned, buried or sold quickly || evitando llevar nada que no pueda quemarse, enterrarse o venderse deprisa
meeting its rivals at a neutral camp to agree the prices || reuniéndose con sus rivales en un campamento neutral para acordar los precios
singing at the head of the column so that everyone ahead knows it is coming || cantando a la cabeza de la columna para que todos los de delante sepan que llega
[court]
whispering to the sovereign at the moment that matters most || susurrando al soberano en el momento que más importa
seeing that every petition crosses its desk before it reaches the throne || procurando que cada petición pase por su mesa antes de llegar al trono
dropping a name into conversation until it sounds like destiny || soltando un nombre en la conversación hasta que parece cosa del destino
arranging the order of precedence so that rivals face each other || ordenando las precedencias para que los rivales queden frente a frente
granting small honours to turn critics into allies || concediendo pequeños honores para convertir a los críticos en aliados
leaking an official decision a day before it is announced || filtrando una decisión oficial un día antes de anunciarla
wearing the sovereign's colours at every possible occasion || vistiendo los colores del soberano en cuanta ocasión se presenta
calling the sovereign's attention to a rival's failures || llamando la atención del soberano sobre los fracasos de un rival
buying the loyalty of the sovereign's guards with wine and promises || comprando la lealtad de la guardia del soberano con vino y promesas
sharing the sovereign's confidence with no one who might repeat it || confiando lo que dice el soberano solo a quien no pueda repetirlo
hiding an embarrassing report under a pile of good news || enterrando un informe embarazoso bajo una pila de buenas noticias
pushing its favourites forward at every public occasion || poniendo a sus favoritos en primera fila en cada acto público
trading office for votes at the next council || trocando cargos por votos en el próximo consejo
paying poets to sing its praises and scribes to ridicule its rivals || pagando a poetas para que le canten alabanzas y a escribas para que ridiculicen a sus rivales
accusing a rival of plotting, with no proof but plenty of witnesses || acusando a un rival de conspirar sin pruebas pero con muchos testigos
taking up a cause the sovereign has not yet noticed || adoptando una causa que el soberano aún no ha advertido
sending a fine gift to the household of a rival's patron || enviando un buen regalo a la casa del protector de un rival
filling the antechamber with its petitioners || llenando la antesala con sus peticionarios
inventing a ceremony whose rules favour its own || inventando una ceremonia cuyas reglas favorecen a los suyos
letting a rival's mistake speak for itself, and loudly || dejando que el error de un rival hable por sí solo, y alto
rewarding the messengers who bring it news first || recompensando a los mensajeros que le traen antes las noticias
offering its advice only when failure is almost certain || ofreciendo su consejo solo cuando el fracaso es casi seguro
quoting the sovereign's own words back to the sovereign || citando al soberano sus propias palabras
turning the formal rules of the court against those who ignore them || volviendo las reglas formales de la corte contra quienes las ignoran
dividing the sovereign's advisers by feeding each a different truth || dividiendo a los consejeros del soberano dando a cada uno una verdad distinta
keeping a ledger of slights, large and small, to be repaid in season || llevando un libro de agravios, grandes y pequeños, para saldarlos a su tiempo
sponsoring a feast and counting who does not come || patrocinando una fiesta y contando a quienes no acuden
weaving a rumour so gently that it seems to have no author || tejiendo un rumor con tanta suavidad que parece no tener autor
choosing what the sovereign hears first each day || escogiendo lo primero que oye el soberano cada día
presenting every defeat as a triumph of principle || presentando cada derrota como un triunfo de los principios
exchanging promises with every other party, and keeping few || intercambiando promesas con todos los demás bandos y cumpliendo pocas
raising a toast to the absent so that they are not forgotten, or blamed || brindando por los ausentes para que no los olviden, ni los culpen
calling in old favours at the exact moment they hurt most || cobrando favores antiguos en el instante en que más duelen
appointing its own in every minor office || nombrando a los suyos en cada cargo menor
making a public show of its piety before the sovereign || haciendo ostentación pública de su piedad ante el soberano
inviting the sovereign's relatives to dine and then sit in judgement || invitando a los parientes del soberano a cenar y luego a juzgar
pleading poverty in public and counting its gold in private || alegando pobreza en público y contando su oro en privado
learning every court custom better than those who invented it || aprendiendo cada costumbre de la corte mejor que quienes la inventaron
signing its letters with a flourish that only the sovereign knows || firmando sus cartas con un trazo que solo el soberano reconoce
taking the blame for a small mistake to avoid a large one || cargando con la culpa de un error pequeño para evitar uno grande
claiming a hero's welcome for every minor victory || reclamando una acogida de héroes por cada victoria menor
hiring the sovereign's favourite jesters || contratando a los bufones favoritos del soberano
praising the sovereign's choices until they cannot be undone || elogiando las decisiones del soberano hasta que ya no se pueden deshacer
following the sovereign's moods like the weather || siguiendo los humores del soberano como quien sigue el tiempo
selling access to the sovereign's ear for a gift || vendiendo por un obsequio el acceso al oído del soberano
lending money to the courtiers who are sure to be dismissed || prestando dinero a los cortesanos a los que seguro van a destituir
hosting readings and plays whose villains resemble its rivals || organizando lecturas y comedias cuyos villanos se parecen a sus rivales
forgetting, at convenient moments, to pass on a summons || olvidándose, en momentos convenientes, de transmitir una citación
letting the sovereign win every game of chance and skill || dejando ganar al soberano todas las partidas de azar y destreza
smoothing a quarrel between powerful houses and taking the credit || zanjando una disputa entre casas poderosas y llevándose el mérito
[criminal]
buying stolen goods at a fraction of their worth and reselling them far away || comprando géneros robados a una fracción de su valor y revendiéndolos lejos
lifting purses at every crowded gathering || robando bolsas en cada multitud
leaning on shopkeepers to pay for protection nobody asked for || presionando a los tenderos para que paguen una protección que nadie pidió
forging seals and permits that pass at a glance || falsificando sellos y permisos que pasan a primera vista
paying a regular sum to a clerk who loses records || pagando una suma fija a un escribano que pierde registros
leaving a favour owed in every house of influence || dejando un favor pendiente en cada casa de influencia
running dice and cards where the watch will not look || montando juegos de dados y cartas donde la guardia no mira
smuggling goods past the tax collectors in loads of firewood || pasando mercancía ante los recaudadores entre cargas de leña
sending whispers to a debtor's creditors before it collects || susurrando a los acreedores de un deudor antes de cobrar
making sure a witness remembers nothing || procurando que un testigo no recuerde nada
hawking forged relics and fake remedies to travellers || ofreciendo falsas reliquias y remedios falsos a los viajeros
paying beggars to watch the streets and report what they see || pagando a mendigos para que vigilen las calles y cuenten lo que ven
hiding stolen goods in the property of people who owe it || escondiendo lo robado en las propiedades de quienes le deben algo
marking the houses worth robbing with chalk and rags || marcando con tiza y trapos las casas que merece la pena robar
keeping an honest-looking trade as a front || manteniendo un oficio de aspecto honrado como pantalla
letting a rival's goods go missing on the road || dejando que se pierda por el camino la mercancía de un rival
buying the silence of those who have seen too much || comprando el silencio de quienes han visto demasiado
planting evidence on those who cross it || colocando pruebas falsas a quienes se le cruzan
drawing up debts in names that cannot be traced || extendiendo pagarés a nombre de personas imposibles de rastrear
sharing a little loot with the poor so they will warn it of the watch || repartiendo parte del botín entre los pobres para que le avisen de la guardia
training children in the arts of the light finger || enseñando a los niños las artes de la mano ligera
making the honest suspicious of one another || sembrando la desconfianza entre las gentes honradas
hiring people to start a quarrel in a crowd and then picking pockets || contratando a gente para armar una riña entre la multitud y robar en el revuelo
renting out hiding places by the night || alquilando escondites por noches
keeping the keys to doors that should be locked || guardando las llaves de puertas que deberían estar cerradas
tipping off the watch about its own rivals || avisando a la guardia sobre sus propios rivales
setting prices for crimes and keeping to them || fijando precios para los delitos y respetándolos
collecting dues from every thief who works on its ground || cobrando tributo a todo ladrón que trabaje en su territorio
giving a spare bed to anyone running from the law || ofreciendo una cama a quien huye de la ley
selling warnings of raids to those who can pay || vendiendo avisos de redadas a quienes pueden pagar
faking an accident to ruin a stubborn creditor || fingiendo un accidente para arruinar a un acreedor terco
trading information about the rich for the favour of the poor || cambiando información sobre los ricos por el favor de los pobres
watering the wine of those who owe it money || aguando el vino de quienes le deben dinero
pretending to be a lost cause until the day it strikes || haciéndose pasar por una causa perdida hasta el día en que ataca
using a trusted old trade as a place to hand over messages || usando un viejo oficio de confianza para pasar mensajes
blackmailing a minor official over a small, old shame || chantajeando a un funcionario menor por una vieja vergüenza sin importancia
insisting that every theft was done by someone else || insistiendo en que todos los robos los hizo otro
spreading false alarms to draw guards away from a job || difundiendo falsas alarmas para alejar a los guardias de un golpe
carving its sign in the doorframes of those it protects || tallando su marca en los marcos de las puertas de quienes protege
choosing its victims among those who dare not complain || eligiendo a sus víctimas entre quienes no se atreven a quejarse
lending out knives, picks and ladders for a share of the take || prestando cuchillos, ganzúas y escaleras a cambio de una parte del botín
passing an old debt to a stranger who will collect it harshly || pasando una vieja deuda a un desconocido que la cobrará con dureza
striking only when a whistle, a song or a shout gives the sign || golpeando solo cuando un silbido, una canción o un grito dan la señal
holding a secret hearing whenever a quarrel breaks out among its own || celebrando un juicio secreto cuando estalla una riña entre los suyos
paying for the freedom of a faithful member and for the silence of a weak one || pagando la libertad de un miembro fiel y el silencio de uno débil
keeping a spare identity ready for every member || teniendo preparada una identidad de repuesto para cada miembro
meeting on the holy days, when everyone is at prayer || reuniéndose en los días santos, cuando todos están rezando
making a gift of its silence to those who will owe it later || regalando su silencio a quienes se lo deberán después
finding the buried savings of the careless || encontrando los ahorros enterrados de los descuidados
recruiting the clever poor before honest work can || reclutando a los pobres ingeniosos antes de que lo haga el trabajo honrado
[farmers]
sowing and reaping together so that no one is left behind || sembrando y cosechando entre todos para que nadie se quede atrás
rotating who guards the barns at harvest || turnándose para vigilar los graneros durante la cosecha
storing seed in common against a bad year || guardando semilla en común para un mal año
marking each plot with stones that every neighbour knows || señalando cada parcela con piedras que conocen todos los vecinos
bargaining as one with every buyer who comes through || regateando a una sola voz con todo comprador que pasa
holding back the first of the harvest for the lean months || reservando lo primero de la cosecha para los meses flacos
trading labour for tools and tools for labour || cambiando trabajo por herramientas y herramientas por trabajo
passing on the weather lore of the old to the young || transmitiendo a los jóvenes el saber de los viejos sobre el tiempo
drawing lots for the best plots each spring || sorteando cada primavera las mejores parcelas
refusing the tithe in coin and paying it in kind || rechazando pagar el diezmo en moneda y entregándolo en especie
shunning anyone who lets another's animals go hungry || haciendo el vacío a quien deja pasar hambre al ganado ajeno
keeping the old measures of grain alive against new ones || conservando las viejas medidas de grano frente a las nuevas
lending a draught animal to a neighbour who has lost their own || prestando una bestia de tiro a quien ha perdido la suya
telling the buyers that the harvest is worse than it is || diciendo a los compradores que la cosecha es peor de lo que es
keeping a ledger of work owed and work repaid || llevando la cuenta del trabajo debido y del trabajo devuelto
sending the quickest young to learn from far-off fields || enviando a los jóvenes más listos a aprender en campos lejanos
cooking for all at the end of each harvest || cocinando para todos al final de cada cosecha
deciding where to sow by common vote || decidiendo por voto común dónde sembrar
leaving a share of the crop to the poorest households || dejando una parte de la cosecha a las casas más pobres
keeping the best seed for its own and selling the rest || guardando la mejor semilla para sí y vendiendo el resto
hiding part of the yield from the collectors || ocultando parte de la cosecha a los recaudadores
walking the boundaries together every spring || recorriendo los lindes entre todos cada primavera
settling disputes over straying animals at a shared meal || zanjando las disputas por animales sueltos en una comida compartida
clearing the ditches at the same time each year || limpiando las acequias a la misma hora cada año
tracking the phases of the moon to time every task || siguiendo las fases de la luna para fijar cada faena
marking the first furrow with a small ceremony || marcando el primer surco con una pequeña ceremonia
watching one another's fields during a wedding or a funeral || vigilando los campos ajenos durante una boda o un entierro
exchanging recipes, remedies and rumours at every meeting || intercambiando recetas, remedios y rumores en cada reunión
raising a scarecrow that looks like the tax collector || levantando un espantapájaros que se parece al recaudador
calling a meeting whenever a stranger asks about the land || convocando una reunión cada vez que un forastero pregunta por la tierra
holding back from selling until the price rises || aguantando sin vender hasta que suba el precio
cutting hay together on the first dry day || segando el heno entre todos el primer día seco
mending the tools of the poorest before its own || arreglando las herramientas de los más pobres antes que las propias
choosing a few trusted people to carry the grain to buyers || eligiendo a unas pocas personas de confianza para llevar el grano a los compradores
refusing outsiders any water, grain or shelter while a feud lasts || negando a los forasteros agua, grano y cobijo mientras dura una disputa
teaching the children to tell weeds from crops before letters || enseñando a los niños a distinguir la maleza del cultivo antes que las letras
counting the days between frosts and passing the tally on || contando los días entre heladas y transmitiendo la cuenta
sowing a field for the whole community every few years || sembrando un campo para toda la comunidad cada pocos años
wagering a few coins on the weather every spring || apostando unas monedas al tiempo cada primavera
slaughtering the fattest pig for the feast and sharing the meat || sacrificando el cerdo más gordo para la fiesta y repartiendo la carne
meeting by the fire to hear the oldest recall former years || reuniéndose junto al fuego para oír a los mayores recordar otros años
lending hands to the neighbour who is behind with the work || echando una mano al vecino que va atrasado con las faenas
reckoning the worth of a field in days of labour || calculando lo que vale un campo en jornadas de trabajo
leaving nothing written and remembering everything || evitando escribir nada y recordándolo todo
swearing an oath on a handful of soil || jurando sobre un puñado de tierra
protecting the harvest from thieves by turns || protegiendo la cosecha de los ladrones por turnos
letting the land lie fallow in a pattern that nobody explains || dejando la tierra en barbecho según un orden que nadie explica
paying the labourers in produce they prefer to coin || pagando a los jornaleros en el género que prefieren a la moneda
saving a jar of the best preserves for the day of triumph || reservando un tarro de las mejores conservas para el día del triunfo
sharing the news of every sale, good or bad, within the hour || compartiendo la noticia de cada venta, buena o mala, en menos de una hora
[guard]
questioning every stranger before they have found a bed || interrogando a todo forastero antes de que encuentre alojamiento
patrolling in pairs so that each watches the other || patrullando por parejas para que cada uno vigile al otro
fining the careless for what could have been a warning || multando a los descuidados por lo que pudo ser un aviso
keeping a ledger of every complaint, true or false || llevando un registro de cada queja, sea verdadera o falsa
sharing a drink with those who can tell it things || compartiendo bebida con quienes pueden contarle cosas
forbidding open knives and loud quarrels after dark || prohibiendo las armas a la vista y las riñas a voces después del anochecer
learning the habits of every house on its round || aprendiendo las costumbres de cada casa de su ronda
turning up at a crime before it has been reported || presentándose en el lugar de un delito antes de que lo denuncien
setting a curfew that it lifts for its friends || imponiendo un toque de queda que levanta para sus amigos
whistling to one another across the dark streets || silbándose unos a otros por las calles oscuras
knocking on doors at night and writing down who answers || llamando a las puertas de noche y anotando quién responde
taking witnesses aside before the story can be shared || apartando a los testigos antes de que se comparta la historia
turning the culprit over to the injured party for settlement || entregando al culpable a la parte agraviada para un arreglo
taking a coin from every bargain it overlooks || cobrando una moneda por cada trato al que hace la vista gorda
walking the same round at the same hour until nobody notices it || haciendo la misma ronda a la misma hora hasta que nadie repara en la ronda
making an example of the first offender of each season || escarmentando al primer infractor de cada temporada
keeping prisoners just long enough to learn their friends || reteniendo a los presos lo justo para conocer a sus amigos
letting the small thieves work and watching where they sell || dejando trabajar a los ladronzuelos y vigilando dónde venden
looking the other way whenever the right houses are involved || mirando hacia otro lado cuando intervienen las casas oportunas
dressing in plain clothes to listen in the crowd || vistiendo de paisano para escuchar entre la multitud
doubling the watch on days when money changes hands || duplicando la guardia los días en que cambia dinero de manos
checking the weights on the carts of anybody who annoys it || revisando las pesas de los carros de cualquiera que le moleste
sending a report to the powerful each evening || enviando cada tarde un informe a los poderosos
taking the side of the first neighbour who calls for help || tomando partido por el primer vecino que pide ayuda
making a point of knowing all the children by name || empeñándose en conocer por su nombre a todos los niños
shielding its own members from every complaint || protegiendo a los suyos de toda queja
beating the drum for a fine before the day is out || tocando el tambor para anunciar una multa antes de que acabe el día
lighting the torches early and putting them out late || encendiendo las antorchas pronto y apagándolas tarde
marking in chalk the houses it has searched || marcando con tiza las casas que ha registrado
trading the freedom of a thief for the name of a bigger one || cambiando la libertad de un ladrón por el nombre de otro mayor
stopping every cart at dusk and every traveller at dawn || deteniendo cada carro al anochecer y a cada viajero al amanecer
asking each newcomer to swear to keep the peace || pidiendo a cada recién llegado que jure mantener la paz
posting a notice for every wanted person, and for some who are not || colocando un cartel por cada buscado, y por algunos que no lo son
walking the sick home before they can be robbed || acompañando a casa a los enfermos antes de que los roben
refusing to arrest anyone on a feast day || negándose a detener a nadie en día de fiesta
training its dogs to know the usual offenders || adiestrando a sus perros para que reconozcan a los infractores habituales
trading favours for the right to be left alone || cambiando favores por el derecho a que se le deje en paz
promising the frightened that nothing will happen, and meaning it for some || prometiendo a los asustados que no pasará nada, y cumpliéndolo con unos pocos
holding drills where all can watch || haciendo ejercicios a la vista de todos
making the loudest troublemakers into its informants || convirtiendo en confidentes a los alborotadores más ruidosos
reporting only half of what it sees to the council || informando al consejo de solo la mitad de lo que ve
looking after the lost and the drunk, and charging their families || cuidando de los perdidos y los borrachos, y cobrando a sus familias
appointing a trusted member to every important household || destinando a un miembro de confianza a cada casa importante
choosing which law to enforce according to the season || escogiendo qué ley aplicar según la temporada
spreading word of its successes and burying its failures || difundiendo sus éxitos y enterrando sus fracasos
leaving a burning lamp in the windows of the houses it guards || dejando una lámpara encendida en las ventanas de las casas que vigila
keeping peace by quietly arranging who owes whom || manteniendo la paz mediante acuerdos discretos sobre quién debe a quién
reading the letters of suspects before they receive them || leyendo las cartas de los sospechosos antes de que las reciban
treating strangers sternly and friends gently || tratando con rigor a los forasteros y con indulgencia a los amigos
making an arrest to show it still can || haciendo una detención de vez en cuando para demostrar que aún puede
[guild]
inspecting every workshop's output and condemning the shoddy || inspeccionando lo que sale de cada taller y condenando lo chapucero
guarding the secrets of the craft among sworn members only || guardando los secretos del oficio solo entre socios juramentados
setting a test piece that every newcomer must finish || fijando una pieza de examen que todo recién llegado debe terminar
fining members who work on the holy days || multando a los socios que trabajan en días santos
pooling dues to bury members and feed the families they leave || juntando cuotas para enterrar a los socios y dar de comer a sus familias
sharing the cost of a lawsuit among all the members || repartiendo entre todos los socios el coste de un pleito
blacklisting suppliers who sell to those outside the guild || vetando a los proveedores que venden a quien no es del gremio
sealing every apprentice's contract with the guild's mark || sellando con la marca del gremio el contrato de cada aprendiz
sending a delegation to complain at every rise in prices || mandando una comisión a quejarse con cada subida de precios
lending out the guild's seal for a share of the profit || alquilando el sello del gremio a cambio de parte del beneficio
offering better pay to the best workers of a rival house || ofreciendo mejor paga a los mejores obreros de una casa rival
keeping a black book of every member's debts || llevando un libro negro con las deudas de cada socio
checking scales and measures on its own authority || revisando pesas y medidas por su propia autoridad
meeting behind closed doors before every public vote || reuniéndose a puerta cerrada antes de cada votación pública
teaching the trade slowly and only a little at a time || enseñando el oficio despacio y solo un poco cada vez
drawing lots for the biggest orders || echando a suertes los encargos más grandes
starving a defiant workshop of materials and customers || dejando sin materiales ni clientes a un taller rebelde
seating the most useful guests at the best table of its feasts || sentando a los invitados más útiles en la mejor mesa de sus banquetes
hiding its members' mistakes from the authorities || ocultando a las autoridades los errores de sus socios
forbidding members to talk prices with outsiders || prohibiendo a los socios hablar de precios con gente de fuera
raising its favourites to the top rank before they have earned it || subiendo de categoría a sus favoritos antes de que lo merezcan
auditing the accounts of each member without warning || revisando sin aviso las cuentas de cada socio
trading discounts for the loyalty of the largest customers || cambiando descuentos por la lealtad de los mayores clientes
passing the best commissions only to those who pay their dues || reservando los mejores encargos para quien paga sus cuotas
raising a banner at every public procession || alzando su estandarte en cada procesión pública
taking in the families of ruined members as its own || acogiendo como propias a las familias de los socios arruinados
lodging complaints against every new competitor || presentando quejas contra cada nuevo competidor
ordering members to buy only from one another || ordenando a los socios comprar solo entre sí
copying a rival's patterns and selling them cheaper || copiando los modelos de un rival y vendiéndolos más baratos
holding the keys to the shared stores of tools and stock || custodiando las llaves de los almacenes comunes de herramientas y género
writing the rules of the trade in a language few can read || redactando las normas del oficio en un lenguaje que pocos entienden
paying for the schooling of the children of members || costeando la instrucción de los niños de los socios
sending inspectors to arrive at the busiest hour || enviando inspectores a la hora de más trabajo
awarding a yearly prize that always goes to a friend || concediendo un premio anual que siempre cae en un amigo
making outsiders wait a year before they may sell a thing || haciendo esperar un año a los forasteros antes de dejarles vender nada
buying up the debts of the workshops that refuse to join || comprando las deudas de los talleres que no quieren unirse
pricing its work exactly like the dearest rival || fijando para su obra el precio exacto del rival más caro
lending money to young workshops and taking a share || prestando dinero a talleres jóvenes a cambio de una parte
making each member swear on the tools of the trade || haciendo jurar a cada socio sobre las herramientas del oficio
keeping the best patterns locked away from the apprentices || encerrando los mejores modelos lejos de los aprendices
mocking shoddy goods in public until their makers leave || ridiculizando en público el género malo hasta que su autor se va
trading in favours with the officials who grant permits || comerciando favores con los cargos que dan los permisos
letting a few members take the blame for all of them || dejando que unos pocos socios carguen con la culpa de todos
holding a yearly count of every tool and every debt || haciendo cada año un recuento de cada herramienta y cada deuda
sharing the news of every commission that goes astray || avisando de cada encargo que se tuerce
asking the customers of a rival to try its work for free || pidiendo a los clientes de un rival que prueben su obra gratis
promising work for life to those who keep silent || prometiendo trabajo de por vida a quienes callan
dividing the trade into districts and keeping to them || dividiendo el oficio en zonas y respetándolas
sending its oldest members to settle every dispute || enviando a sus socios más viejos a resolver cada disputa
turning away good workers who will not take the oath || rechazando a buenos obreros que no quieren prestar juramento
[household]
reading every letter that arrives before it is carried upstairs || leyendo cada carta que llega antes de subirla a los aposentos
learning the household's habits better than the household does || aprendiendo las costumbres de la casa mejor que la propia casa
arranging the seating so that rivals sit side by side || colocando a los invitados para que los rivales queden codo con codo
slowing the cleaning of rooms that hold secrets worth finding || retrasando la limpieza de las estancias que guardan secretos valiosos
pouring the wine a little more slowly for those who talk less || sirviendo el vino más despacio a quienes hablan menos
taking an extra loaf from every batch for its own table || apartando una hogaza de más de cada hornada para su mesa
telling visitors what the household would like them to think || diciendo a los visitantes lo que la casa quiere que piensen
listening at doors when the family argues || escuchando tras las puertas cuando la familia discute
letting the household's best linen go missing and turn up in the right place || dejando que la mejor ropa de cama desaparezca y aparezca donde conviene
trading favours with the servants of every great house nearby || intercambiando favores con el servicio de las casas grandes de la zona
arranging the guests' arrival so that rivals never meet || escalonando la llegada de los invitados para que los rivales no coincidan
carrying messages that do not appear in any letter || llevando mensajes que no aparecen en ninguna carta
saying at the right moment that whoever heads the house is unwell || diciendo en el momento justo que quien manda en la casa no se encuentra bien
keeping a secret stock of the household's best food || guardando una reserva secreta de lo mejor de la despensa
knowing which doors stay unlocked at night || sabiendo qué puertas quedan sin cerrar por la noche
hiding a spare key in the folds of the laundry || ocultando una llave de repuesto entre los pliegues de la colada
letting the family believe that it is indispensable || haciendo creer a la familia que es imprescindible
teaching the children of the house to ask for what they need || enseñando a los niños de la casa a pedir lo que necesitan
reporting the family's moods to the right visitors || contando el humor de la familia a las visitas adecuadas
ensuring that the candles last longer than the quarrels || procurando que las velas duren más que las discusiones
serving a poor wine to guests who are overstaying || sirviendo un vino malo a los invitados que se alargan
replacing a letter's seal and sending it on its way || cambiando el sello de una carta y despachándola
warming the house for the guests it favours and chilling it for the rest || caldeando la casa para los invitados que prefiere y enfriándola para los demás
mending the household's worn clothes with a hidden pocket || remendando la ropa gastada de la casa con un bolsillo escondido
sending the children of the household on errands that take them away || mandando a los niños de la casa a recados que los alejan
recording who comes and goes at what hour || anotando quién entra y sale a cada hora
planting rumours in the kitchen that reach the dining room || sembrando rumores en la cocina que llegan hasta el comedor
rationing the household's patience, which is always short || racionando la paciencia de la casa, que siempre escasea
asking for small raises, never large ones || pidiendo pequeñas subidas de paga, nunca grandes
sharing out the tasks so that no one sees the whole picture || repartiendo las tareas para que nadie vea el cuadro completo
withholding a reminder of a dull appointment || omitiendo el recordatorio de una cita aburrida
helping visitors find the way, in the wrong direction || ayudando a las visitas a encontrar el camino, en la dirección equivocada
making sure the best gossip reaches the household first || cuidando de que los mejores chismes lleguen primero a la casa
trading old clothes of the family for news from outside || cambiando ropas viejas de la familia por noticias de fuera
telling every guest a different version of the family's history || contando a cada invitado una versión distinta de la historia de la familia
keeping a list of every promise made at the table || llevando una lista de cada promesa hecha en la mesa
writing small notes in the margins of the household's accounts || escribiendo pequeñas notas al margen de las cuentas de la casa
leaving the doors ajar when a conversation is worth hearing || dejando las puertas entornadas cuando una conversación merece oírse
managing the household's debts and its tempers alike || administrando las deudas de la casa y también sus humores
timing the most important news for just after dinner || escogiendo para después de la cena las noticias más importantes
whispering a name into the right ear before a decision || susurrando un nombre al oído oportuno antes de una decisión
keeping the family's feuds fresh with a few quiet words || manteniendo vivas las rencillas de la familia con unas pocas palabras discretas
making the family's guests feel at home, and a little in debt || haciendo que los invitados de la familia se sientan en casa y algo en deuda
standing aside whenever it has not been asked to speak || apartándose siempre que no le piden hablar
turning a blind eye to small thefts that suit it || haciendo la vista gorda ante los hurtos que le convienen
watching the family's friends for signs of betrayal || vigilando a los amigos de la familia por si traicionan
hiding those who were dismissed until the storm passes || ocultando a los despedidos hasta que pase la tormenta
offering the right dish at the right moment || ofreciendo el plato adecuado en el momento adecuado
guarding the family's reputation with the household's silence || protegiendo la reputación de la familia con el silencio del servicio
recalling to the family, at tax time, how much it has done for them || recordando a la familia, a la hora de pagar, cuánto ha hecho por la casa
[merchants]
buying grain cheap in the plenty and selling it dear in the lean || comprando grano barato en la abundancia y vendiéndolo caro en la escasez
signing exclusive contracts with every supplier worth having || firmando contratos de exclusividad con cada proveedor que valga la pena
keeping two sets of accounts, one for the tax collector || llevando dos juegos de cuentas, uno para el recaudador
delaying its payments until its creditors grow desperate || retrasando sus pagos hasta que los acreedores se desesperan
rushing cargoes in early to flood a rival's customers || adelantando cargamentos para inundar a los clientes de un rival
offering credit to the careless and collecting from their families || dando crédito a los descuidados y cobrándoselo a sus familias
bribing the weighers to read a little light || sobornando a los pesadores para que marquen de menos
hoarding salt, oil and candles before a shortage || acaparando sal, aceite y velas antes de una escasez
paying farmers early and cheaply for the harvest to come || pagando pronto y poco a los campesinos por la cosecha futura
taking over a partner's share in a bad year || adquiriendo la parte de un socio en un mal año
spreading orders among many hands so that none can bargain || repartiendo los pedidos entre muchas manos para que ninguna pueda regatear
splitting the cost of a convoy with its competitors, then undercutting them || compartiendo con la competencia el coste de una escolta y rebajándola después
sealing every deal with a gift that must be returned || sellando cada trato con un regalo que obliga a devolver otro
cornering the supply of a single thing that everyone needs || acaparando la oferta de lo único que todos necesitan
selling on the strength of samples that the cargo never matches || vendiendo con muestras a las que la mercancía nunca se parece
telling each buyer that the last of the stock is kept for them || diciendo a cada comprador que le guarda lo último que queda
taking a cut from every deal it brokers || cobrando una parte de cada trato que media
letting its debtors work off what they owe in service || dejando que sus deudores paguen con trabajo lo que deben
reading the letters of rivals before the seals are mended || leyendo las cartas de los rivales antes de rehacer los sellos
raising prices a little each week until nobody notices || subiendo los precios un poco cada semana hasta que nadie lo nota
rescuing a failing business only to close it down || rescatando un negocio en quiebra solo para cerrarlo
sending cheap samples to the great houses and waiting for orders || enviando muestras baratas a las casas grandes y esperando pedidos
marking its goods up in lean years and down in fat ones || encareciendo el género en los años flacos y abaratándolo en los gordos
trading on a rumour before the rumour is spread || comerciando con un rumor antes de que se difunda
bidding for the same contract through three different names || pujando por el mismo contrato bajo tres nombres distintos
lending to the carters who work for its rivals || prestando a los carreteros que trabajan para sus rivales
guaranteeing a loan for a friend and calling it in at the worst moment || avalando el préstamo de un amigo y reclamándolo en el peor momento
pricing a bad batch as a bargain and a good one as a favour || vendiendo la partida mala como ganga y la buena como favor
refusing to sell on credit to anyone who has dealt with a rival || negándose a vender a crédito a quien ha tratado con un rival
learning what a business owes before offering to buy it || averiguando lo que debe un negocio antes de ofrecerse a comprarlo
sharing its profits with the officials who write the rules of trade || compartiendo ganancias con los cargos que dictan las normas del comercio
making a loss on purpose to drive a competitor out || perdiendo dinero a propósito para echar a un competidor
swapping goods for land when the owners are in need || cambiando mercancía por tierras cuando los dueños están apurados
paying its own debts in coin that has lost its weight || pagando sus deudas con moneda que ha perdido peso
sending a trusted agent to every important wedding and funeral || enviando a un agente de confianza a cada boda y entierro importante
promising to buy everything the nearby farms can produce for one season || prometiendo comprar todo lo que produzcan las granjas cercanas durante una temporada
giving long credit to those who will need more later || dando largo crédito a quienes necesitarán más después
keeping its warehouses full when others run low || manteniendo llenos sus almacenes cuando los demás los tienen vacíos
writing contracts in terms that only its own clerks understand || redactando contratos en términos que solo entienden sus propios escribanos
sitting on a debt until the debtor is worth more || guardando una deuda hasta que el deudor valga más
sinking a rival's name in whispers about late deliveries || hundiendo el nombre de un rival con murmuraciones sobre entregas tardías
joining a rival's venture and slowing it from within || uniéndose a la empresa de un rival para frenarla desde dentro
paying wages in goods rather than in coin || pagando los salarios en mercancía y no en moneda
slipping a favourable clause into every contract it drafts || colando una cláusula favorable en cada contrato que redacta
offering a just price to the first buyer and a high one to the rest || ofreciendo un precio justo al primer comprador y uno alto a los demás
holding its stock back to make a shortage out of nothing || reteniendo el género para crear una escasez de la nada
lending its name to small traders who need a guarantor || prestando su nombre a pequeños comerciantes que necesitan un fiador
taking what the desperate must sell and selling it back to them later || quedándose con lo que los desesperados deben vender y vendiéndoselo luego
remembering to be generous exactly where it will be seen || recordando mostrar generosidad justo donde se verá
timing every sale to the festival that makes people careless || ajustando cada venta a la fiesta que vuelve descuidada a la gente
[noble]
lending money to the great houses and taking their land as pledge || prestando dinero a las grandes casas y tomando sus tierras en prenda
arranging marriages years before the betrothed can object || concertando bodas años antes de que los prometidos puedan oponerse
keeping a family tree that proves whatever the house needs || guardando un árbol genealógico que prueba lo que la casa necesite
sending heirs to be raised in rival houses || enviando a los herederos a criarse en casas rivales
wearing the house's colours at every public gathering || luciendo los colores de la casa en cada acto público
granting ancient privileges to those who flatter them || concediendo antiguos privilegios a quienes los halagan
letting a feud sleep until it is useful again || dejando dormir una vieja querella hasta que vuelva a ser útil
carrying every quarrel before the judges, where its name counts || llevando cada disputa ante los jueces, donde su apellido pesa
holding a hunt each season and deciding the guest list with care || organizando una cacería cada temporada y cuidando la lista de invitados
passing off the house's debts as an honour owed to its friends || presentando las deudas de la casa como un honor que se debe a sus amigos
paying tenants in favours instead of in coin || pagando a los arrendatarios con favores y no con moneda
paying for masses so that the house is remembered in prayer || pagando oraciones para que la casa sea recordada en las oraciones
trading titles and honours with other families like cards || intercambiando títulos y honores con otras familias como si fueran naipes
speaking of the family's ancient glory whenever its fortune is questioned || hablando de la antigua gloria familiar cada vez que se cuestiona su fortuna
buying the loyalty of the household guard with promises of land || comprando la lealtad de la guardia doméstica con promesas de tierras
snubbing newcomers until they pay for admission || despreciando a los recién llegados hasta que pagan la entrada
buying up the notes of ruined cousins || adquiriendo con discreción los pagarés de primos arruinados
settling its quarrels within the family and parading its triumphs || zanjando sus riñas en familia y exhibiendo sus triunfos ante todos
lending its patronage to artists and its opinions to nobody || dando su mecenazgo a los artistas y sus opiniones a nadie
raising its tenants' rents just before each festival || subiendo la renta a los arrendatarios justo antes de cada fiesta
reminding the poorer families of their obligations at every meeting || recordando a las familias más pobres sus obligaciones en cada reunión
claiming old rights of way, hunting and grazing || reclamando viejos derechos de paso, de caza y de pasto
refusing to sit below a rival at any table || negándose a sentarse por debajo de un rival en ninguna mesa
spreading the house's emblem on everything it pays for || estampando el emblema de la casa en todo lo que paga
leaving its enemies out of the guest lists for a decade || dejando a sus enemigos fuera de las listas de invitados durante una década
marrying below itself when the family's money runs short || casándose por debajo de su rango cuando escasea el dinero de la familia
exchanging letters with every house of note, answering none quickly || escribiéndose con cada casa notable sin responder deprisa a ninguna
dressing its servants better than its rivals dress their guests || vistiendo a sus sirvientes mejor que los rivales a sus invitados
sponsoring tournaments that its own champions will win || patrocinando torneos que sus propios campeones ganarán
retaining the best lawyers so that no rival can hire them || reteniendo a los mejores abogados a sueldo para que nadie más los contrate
telling stories of its ancestors that grow with each telling || contando historias de sus antepasados que crecen cada vez que se cuentan
quarrelling with the church over the house's burial rights || disputando con la iglesia los derechos de enterramiento de la casa
making a show of charity at the door of every great house || haciendo ostentación de caridad a la puerta de cada casa grande
presenting a stranger of promise as a long-lost cousin || presentando a un forastero prometedor como primo largamente perdido
speaking for the interests of the land and meaning its own || hablando en nombre de la tierra y refiriéndose a la suya
hiding bad harvests from the creditors, and good ones from the tenants || ocultando las malas cosechas a los acreedores y las buenas a los arrendatarios
mortgaging the family silver for a single splendid feast || hipotecando la plata de la familia por un único banquete espléndido
making the most of every rumour about a rival's heirs || sacando partido de cada rumor sobre los herederos de un rival
keeping the household's oldest servants, who know every secret and say none || conservando a los sirvientes más antiguos, que saben todos los secretos y no dicen ninguno
swearing oaths of friendship in the morning and breaking them by dusk || jurando amistad por la mañana y rompiéndola al anochecer
insisting on the forms of address that are its due || exigiendo el trato que se le debe por rango
paying for a rival's feast and spoiling it with a quiet insult || pagando el banquete de un rival y estropeándolo con un insulto discreto
making sure a vacant office goes to a cousin's friend || procurando que un cargo vacante recaiga en el amigo de un primo
taking in the orphaned children of lesser houses as wards || acogiendo como pupilos a los huérfanos de casas menores
sending fine gifts to those who will soon need a favour || enviando buenos regalos a quienes pronto necesitarán un favor
delaying a debt of honour until the creditor is dead || aplazando una deuda de honor hasta que el acreedor muera
founding a charity named after the house and run by its relatives || fundando una obra de caridad con el nombre de la casa y dirigida por sus parientes
laughing loudest at the jokes of whoever holds the purse || riendo más fuerte los chistes de quien guarda la bolsa
hosting a rival's ruined heirs until they are grateful || hospedando a los herederos arruinados de un rival hasta que se muestren agradecidos
treating every public office as the family's due || tratando cada cargo público como un derecho de la familia
[popular]
drawing up a petition and gathering signs and thumbprints || redactando una petición y reuniendo firmas y huellas
meeting after dark where the watch does not pass || reuniéndose de noche donde no pasa la guardia
mocking the powerful in songs that everyone knows || burlándose de los poderosos con canciones que todos conocen
walking out of the workshops all on the same morning || saliendo de los talleres todos la misma mañana
pinning verses to doors that the officials must read || clavando versos en las puertas que los funcionarios deben leer
choosing a spokesperson who can be replaced overnight || eligiendo a una voz cantante que pueda ser sustituida de la noche a la mañana
asking each household for one coin to fund a lawyer || pidiendo una moneda a cada casa para pagar a un abogado
making a scene at every public ceremony || armando un escándalo en cada ceremonia pública
sharing news among neighbours before the authorities hear || pasando las noticias entre vecinos antes de que se enteren las autoridades
taking food to the families of those who are locked up || llevando comida a las familias de los encarcelados
shouting down a speaker who is not liked || abucheando a cualquier orador que no cae bien
leaving a black cloth on every door when a neighbour is wronged || colgando un paño negro en cada puerta cuando se agravia a un vecino
asking every official the same question until it is answered || repitiendo a cada funcionario la misma pregunta hasta que la contesta
spreading a rumour of strikes to frighten the employers || difundiendo el rumor de una huelga para asustar a los patronos
keeping a store of food for the day of need || guardando una reserva de comida para el día de la necesidad
watching the collectors and counting what they take || vigilando a los recaudadores y contando lo que se llevan
inviting the discontented to a meal and a song || invitando a los descontentos a una comida y una canción
turning a rejected plea into a rallying cry || convirtiendo una súplica rechazada en grito de guerra
wearing a coloured ribbon so that the like-minded know one another || llevando una cinta de color para reconocerse entre afines
making rude noises outside the house of an unpopular official || armando ruido ante la casa de un cargo impopular
refusing to buy from sellers who cheat the poor || negándose a comprar a los vendedores que estafan a los pobres
keeping a list of every wrong done to the common people || llevando una lista de cada agravio sufrido por el común
sending a few brave voices to speak before the council || mandando a unas pocas voces valientes a hablar ante el consejo
telling the same story in every house until it becomes the truth || contando la misma historia en cada casa hasta que se vuelve verdad
passing the hat for those who have lost a roof or a harvest || pasando la gorra por quienes han perdido su techo o su cosecha
dragging out a festival into a protest || alargando una fiesta hasta convertirla en protesta
teaching one another letters so that fewer are deceived || enseñándose unos a otros las letras para que no los engañen tanto
sharing tools and labour with whoever is in a fix || compartiendo herramientas y trabajo con quien está en apuros
forming a long line to block a road at a chosen hour || formando una larga fila para cortar un camino a una hora fijada
whispering the name of a hated official wherever it goes || susurrando el nombre de un cargo odiado allí por donde pasa
bringing a shared pot of stew to every gathering || trayendo una olla de guiso común a cada reunión
winning over a weary guard with a kind word || ganándose a un guardia cansado con una palabra amable
hiding in plain sight among the crowd at fairs and feasts || ocultándose a plena vista entre la multitud de ferias y fiestas
passing every rule through the mouth of the oldest person present || pasando cada norma por boca de la persona más anciana presente
sending a delegation to the seat of power, singing || enviando una delegación a la sede del poder, cantando
holding a mock trial of the official it despises || celebrando un juicio de burla contra el cargo al que desprecia
sewing banners at night for the next gathering || cosiendo estandartes de noche para la próxima reunión
asking each tradesperson to display a sign in the window || pidiendo a cada artesano que muestre una señal en la ventana
taking turns to guard a threatened neighbour's house || turnándose para vigilar la casa de un vecino amenazado
refusing to pay a new levy until it is explained || negándose a pagar un nuevo gravamen hasta que se explique
organising a feast that nobody is allowed to pay for || organizando un festín que nadie puede pagar
reciting the names of the dead at every meeting || recitando los nombres de los muertos en cada reunión
slowing the work of an unfair employer with endless questions || entorpeciendo el trabajo de un patrono injusto con preguntas interminables
making a hero of any who stands up to a bully || haciendo un héroe de quien planta cara a un abusón
forming a chain of messengers across the whole district || formando una cadena de mensajeros por toda la comarca
pointing out loudly that the rich eat while the poor wait || señalando en voz alta que los ricos comen mientras los pobres esperan
singing the same refrain when a door is closed in their faces || cantando el mismo estribillo cuando les cierran una puerta en las narices
avoiding anything in writing and trusting only the spoken word || evitando firmar nada y fiándose solo de la palabra dada
keeping a list of friendly officials, and of the others || llevando una lista de los cargos amigos y de los demás
befriending the children of the powerful || ganándose la amistad de los niños de los poderosos
[scholars]
copying a rare book by night and returning the original by day || copiando de noche un libro raro y devolviendo el original de día
settling an old argument with a new citation that nobody can check || zanjando una vieja discusión con una cita nueva que nadie puede comprobar
sending letters of introduction to every learned house in reach || enviando cartas de presentación a cada casa sabia a su alcance
publishing only the conclusions and never the proofs || publicando solo las conclusiones y nunca las pruebas
trading a lesson for a fragment of a lost text || cambiando una lección por un fragmento de un texto perdido
setting questions for the examinations that only its pupils can answer || planteando preguntas de examen que solo sus alumnos pueden responder
keeping the best star charts under lock and key || guardando bajo llave las mejores cartas del cielo
correcting the errors of rivals in public and its own in private || corrigiendo en público los errores de otros y en privado los propios
borrowing a rival's notes and returning them a little changed || tomando prestados los apuntes de un rival y devolviéndolos algo cambiados
asking a famous scholar to endorse an unfinished work || pidiendo a una celebridad del saber que avale una obra inacabada
paying copyists to write faster than they should || pagando a los copistas para que escriban más deprisa de lo debido
ranking every member by how many books they have read || clasificando a cada miembro según los libros que ha leído
collecting rumours of buried libraries and sunken cities || recopilando rumores de bibliotecas enterradas y ciudades hundidas
proving that the oldest account is the wrong one || demostrando que el relato más antiguo es el equivocado
asking pupils to bring one secret to each lesson || pidiendo a los alumnos que lleven un secreto a cada lección
trading in dead languages that nobody else dares to read || comerciando con lenguas muertas que nadie más se atreve a leer
refusing to teach what its patrons would not like to hear || negándose a enseñar lo que no gustaría oír a sus mecenas
giving prizes for ingenious proofs and for clever flattery alike || otorgando premios a las pruebas ingeniosas y a la adulación hábil por igual
sharing a poem or a riddle at every meeting so that the dull stay away || compartiendo un poema o un acertijo en cada reunión para ahuyentar a los torpes
mapping the roads and fields for anyone who will pay || trazando mapas de caminos y campos para quien pague
renaming old customs after the scholars who first described them || rebautizando viejas costumbres con el nombre de quienes las describieron
inviting travellers to tell their stories in return for a meal || invitando a los viajeros a contar sus historias a cambio de una comida
casting horoscopes that are kinder to its patrons || levantando horóscopos más amables con sus protectores
tracing the lineages of the great houses for a fee || rastreando los linajes de las casas grandes por un precio
selling the explanation of every strange event || vendiendo la explicación de cada suceso extraño
sorting every scrap and report into a catalogue only it can read || ordenando cada nota e informe en un catálogo que nadie más sabe leer
debating at length until the dull go home and the sharp remain || debatiendo largamente hasta que los torpes se van y quedan los agudos
vetting the work of those who apply to join || examinando con discreción la obra de quienes piden entrar
promising to find a cure and making notes while the patient waits || prometiendo hallar un remedio y tomando notas mientras el enfermo espera
building a name for accuracy by printing small corrections || labrándose fama de exactitud con pequeñas correcciones
shelving the dangerous books where only the trusted can reach || colocando los libros peligrosos donde solo llegan los de confianza
adding a handsome preface to someone else's discovery || añadiendo un prólogo vistoso al descubrimiento de otro
taking in a strange mind that is probably right || acogiendo a una mente extraña que probablemente acierta
exchanging gifts of ink and parchment with its allies || intercambiando regalos de tinta y pergamino con sus aliados
listing the mistakes of past leaders in its lessons || enumerando en sus lecciones los errores de los gobernantes pasados
exploring a ruin and publishing only the first chapter || explorando unas ruinas y publicando solo el primer capítulo
walking visitors through its collection with every wonder behind glass || guiando a los visitantes por su colección con cada maravilla tras un cristal
setting out a hard puzzle and rewarding the one who brings the better question || planteando un enigma difícil y premiando a quien traiga la mejor pregunta
finding a flaw in every sacred text without saying where it lies || encontrando un fallo en cada texto sagrado sin decir dónde está
writing a history in which the right people are remembered || escribiendo una historia en la que se recuerde a la gente adecuada
measuring everything and trusting only its own measurements || midiéndolo todo y fiándose solo de sus propias medidas
placing tutors in rich households to report on them || colocando preceptores en casas ricas para que informen sobre esas casas
leaving gaps in a record that only it can fill || dejando huecos en un registro que solo los suyos pueden llenar
translating every foreign letter that crosses the district || traduciendo cada carta extranjera que cruza la comarca
using the vocabulary of the trade to keep out the curious || usando la jerga del oficio para mantener fuera a los curiosos
sharing a discovery just late enough to be safe || compartiendo un descubrimiento justo lo bastante tarde para estar a salvo
testing unusual herbs on volunteers who do not quite volunteer || probando hierbas extrañas en voluntarios que no lo son del todo
sitting in on the trials of the lawyers to learn their craft || asistiendo a los pleitos de los abogados para aprender su arte
offering opinions on every matter, whether or not it was asked || opinando sobre todo, se lo pidan o no
lending its name to a book that it has not read || prestando su nombre a un libro que no ha leído
[temple]
ringing the faithful to prayer at an hour that suits its purposes || convocando a los fieles a la oración a la hora que más le conviene
lending the order's grain to those who will pledge their loyalty || prestando el grano de la orden a quienes juren lealtad
reading the holy texts in a tongue the faithful half understand || leyendo los textos sagrados en una lengua que los fieles entienden a medias
blessing the fields of those who give a tenth, and only those || bendiciendo los campos de quienes dan el diezmo, y solo esos
noting the sins that each family has confessed || anotando los pecados que ha confesado cada familia
offering the sick a place to die in peace, for a gift || ofreciendo a los enfermos un lugar donde morir en paz, a cambio de una dádiva
telling dreams of the faith's saints that the faithful are glad to hear || contando sueños de los santos de la fe que los fieles se alegran de oír
selling blessed trinkets to the grieving || vendiendo amuletos bendecidos a los afligidos
sending pilgrims home with stories that spread its fame || enviando a los peregrinos de vuelta con relatos que extienden su fama
copying holy writings by night and keeping some of them back || copiando escritos sagrados de noche y reservándose algunos
declaring a fast on the days that the rich can best afford || decretando ayuno en los días que a los ricos más les convienen
sheltering the weary who will later speak well of the faith || dando refugio a los cansados que luego hablarán bien de la fe
asking the dying to leave their land to the order || pidiendo a los moribundos que dejen sus tierras a la orden
weighing every grave wrong and every gift on the same scale || pesando en la misma balanza cada falta grave y cada ofrenda
telling the guilty that penance is cheaper than the law || diciendo a los culpables que la penitencia sale más barata que la ley
holding vigils that end with a collection || celebrando vigilias que terminan con una colecta
teaching the young the faith's songs before any other song || enseñando a los jóvenes los cantos de la fe antes que ningún otro
healing the sick with remedies that it will not describe || curando a los enfermos con remedios que no describe
keeping the holy days exactly as the order sets them || guardando las fiestas sagradas exactamente como las fija la orden
making peace between families and keeping a little of every fine || haciendo la paz entre familias y quedándose con parte de cada multa
preaching on one vice each season and neglecting the others || predicando sobre un vicio cada estación y descuidando los demás
bringing a relic to every great occasion || llevando una reliquia a cada gran ocasión
hearing grievances at the door and forgetting none || atendiendo agravios en la puerta y sin olvidar ninguno
granting sanctuary to the guilty and charging the pursuers || dando asilo a los culpables y cobrando a quienes los persiguen
visiting every sickbed with a prayer and a question || visitando cada lecho de enfermo con una oración y una pregunta
placing its novices as helpers in the great households || colocando a sus novicios como ayudantes en las casas grandes
sending out collectors of alms who ask for more than alms || mandando recolectores de limosnas que piden algo más que limosnas
turning the festivals of old gods into days of its own faith || convirtiendo las fiestas de los viejos dioses en días de su fe
praising the poor in every sermon and the generous more || alabando a los pobres en cada sermón y a los generosos más aún
promising rest to the departed in return for lasting gifts || prometiendo descanso a los difuntos a cambio de dones duraderos
reading out the names of those who gave, and of those who did not || leyendo en voz alta los nombres de quienes dieron y de quienes no
refusing to bless a marriage until old quarrels are mended || negándose a bendecir una boda hasta que se arreglen las viejas riñas
watching closely the doubts of the faithful || vigilando de cerca las dudas de los fieles
foretelling hard winters and good harvests, always hedged || vaticinando inviernos duros y buenas cosechas, siempre con reservas
inviting the wealthy to build in its name and be remembered || invitando a los ricos a edificar en su nombre y ser recordados
calling the doubters to a trial of faith with no way to pass || llamando a los escépticos a una prueba de fe que no se puede superar
answering every misfortune with a sermon and a bill || respondiendo a cada desgracia con un sermón y una factura
guarding the burial customs that bring it fees and respect || velando por las costumbres funerarias que le dan ingresos y respeto
confessing the dying and passing their secrets to the order || confesando a los moribundos y pasando sus secretos a la orden
setting penances that suit the needs of the order || imponiendo penitencias que convienen a las necesidades de la orden
healing the wounded after every brawl, asking nothing and remembering all || curando a los heridos tras cada pelea, sin preguntar nada y recordándolo todo
fasting before a feast so that the feast seems a miracle || ayunando antes de cada fiesta para que el banquete parezca un milagro
opening its doors to travellers who bring news || abriendo sus puertas a viajeros que traen noticias
lighting candles for a price at every altar of the faith || encendiendo velas, previo pago, en cada altar de la fe
exhorting the rich to give and the poor to wait || exhortando a los ricos a dar y a los pobres a esperar
reading omens in everyday trifles and telling the powerful || leyendo presagios en menudencias y contándoselos a los poderosos
visiting the condemned and offering them the faith's last comfort || visitando a los condenados y ofreciéndoles el último consuelo de la fe
making a saint of whoever the order finds useful || haciendo santo a quien la orden encuentra útil
singing at the funerals of the rich as loudly as it can || cantando en los funerales de los ricos lo más alto que puede
keeping the poor fed and the rich grateful || manteniendo alimentados a los pobres y agradecidos a los ricos
[veterans]
retelling old battles until the officers are tired of hearing them || contando viejas batallas hasta que a los oficiales les cansa oírlas
wearing its old badges in every public place || luciendo sus viejas insignias en cualquier lugar público
sharing the pay of the dead with their families || compartiendo la paga de los caídos con sus familias
taking the best seats at every muster || ocupando los mejores sitios en cada revista
refusing to serve under anyone who never faced the enemy || negándose a servir a las órdenes de quien nunca ha visto al enemigo
sending a deputation to the commander whenever pay is late || mandando una comisión al mando siempre que se retrasa la paga
drilling the young on the quiet, to the old tunes || adiestrando en silencio a los jóvenes con las viejas tonadas
saluting only those who have earned it || saludando solo a quien se lo ha ganado
speaking of the fallen in a way that shames the living || hablando de los caídos de un modo que avergüenza a los vivos
asking a favour of every comrade who has risen high || pidiendo un favor a cada camarada que ha ascendido
guarding the old weapons and the stories that go with them || custodiando las viejas armas y los relatos que las acompañan
keeping the sick comrades fed through the winter || manteniendo bien alimentados durante el invierno a los camaradas enfermos
giving one another nicknames that no outsider may use || poniéndose apodos que ningún forastero puede usar
settling grudges with fists behind closed doors and handshakes in public || zanjando rencillas a puñetazos a puerta cerrada y con apretones de manos en público
offering to take the hardest watch for the sake of a favour later || ofreciéndose a la guardia más dura a cambio de un favor después
lending a hand to anyone who served, whatever their side || echando una mano a cualquiera que sirvió, cualquiera que fuese su bando
keeping a map of the old camps and the people buried near them || guardando un mapa de los antiguos campamentos y de quienes yacen cerca
marching the long way round so that all can see the colours || desfilando por el camino largo para que todos vean los colores
exchanging a secret signal that only veterans know || intercambiando una señal secreta que solo los veteranos conocen
sharing out a hard-won loot according to old rules || repartiendo un botín duramente ganado según las reglas antiguas
inspecting new recruits before the officers can || examinando a los nuevos reclutas antes que los oficiales
telling the bored that nothing in peace compares to war || diciendo a los aburridos que nada en la paz se compara con la guerra
asking to be paid in stories as much as in coin || pidiendo que se les pague tanto en historias como en moneda
organising a mock battle every year, always won by the same side || organizando cada año una batalla fingida que gana siempre el mismo bando
cutting a notch in a post for each comrade lost || haciendo una muesca en un poste por cada camarada perdido
taking in the wounded of another campaign without questions || acogiendo sin preguntas a los heridos de otra campaña
drinking the health of those who cannot drink || brindando por la salud de quienes ya no pueden beber
making the most of every scar when asking for a favour || sacando partido de cada cicatriz al pedir un favor
handing down its tricks for surviving a siege || transmitiendo sus trucos para sobrevivir a un asedio
letting a few fierce members speak for all of them || dejando que unos pocos miembros fieros hablen por todos
refusing to discuss the worst days with outsiders || negándose a hablar de los peores días con ajenos
remembering every officer who left the ranks to save their own skin || recordando a cada oficial que abandonó las filas para salvarse
singing the old marching songs at the loudest hour || cantando las viejas marchas a la hora más ruidosa
rewarding those who share a hardship with a place at the table || premiando con un sitio a la mesa a quienes compartieron una penuria
guarding its own pensions more fiercely than the common good || defendiendo sus pensiones con más fiereza que el bien común
doing small repairs for its neighbours as a form of recruiting || haciendo pequeños arreglos a los vecinos como forma de reclutar
sharing the cost of a proper burial for any of its own || compartiendo el coste de un entierro digno para cualquiera de los suyos
hiding the weapons of its comrades when the law comes looking || escondiendo las armas de los camaradas cuando llega la ley
bringing a veteran forward to speak at each important meeting || llevando a un veterano a hablar en cada reunión importante
spreading tales of an old foe that might return || difundiendo cuentos de un viejo enemigo que podría volver
sleeping in the open once a year to keep in practice || durmiendo a la intemperie una vez al año para no perder la práctica
settling its quarrels with a wrestling match || resolviendo sus disputas con un combate de lucha
noting on a muster roll those who owe it a favour || anotando en una lista a quienes le deben un favor
guarding the doors of its friends during their festivals || guardando las puertas de sus amigos durante sus fiestas
making the soft recruits carry the loads of the hardened || haciendo que los reclutas blandos carguen con lo de los curtidos
hosting a feast for the anniversary of every victory || dando un banquete por cada aniversario de victoria
demanding a share in the choice of every new captain || exigiendo voz en la elección de cada nuevo capitán
holding a quiet vote on whether to obey the next order || votando en silencio si obedecer la próxima orden
spending its pensions on drink and generosity in equal parts || gastando sus pensiones en bebida y generosidad a partes iguales
swearing never to speak of a certain night || jurando no hablar jamás de cierta noche
"""


def _split(text: str) -> dict[str, list[str]]:
    """The lines of ``text`` by the kind of the block they are in."""
    blocks: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("["):
            current = blocks.setdefault(line.strip("[] "), [])
        elif line and not line.startswith("#") and current is not None:
            current.append(line)
    return blocks


def _pair(line: str) -> tuple[str, str]:
    english, spanish = line.split(" || ")
    return english.strip(), spanish.strip()


METHOD_BLOCKS: dict[str, list[NewMethod]] = {
    kind: [_pair(line) for line in lines] for kind, lines in _split(METHODS_TEXT).items()
}
