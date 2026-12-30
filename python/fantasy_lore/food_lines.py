"""The drinks, the names of the taverns, who drinks in them and the customs at table (content
version 22). Conditions are as in ``food_pieces``; all text is original.
"""

from __future__ import annotations

from dataclasses import dataclass

from .food_pieces import Line, lines


def _words(text: str) -> tuple[str, ...]:
    return tuple(x for x in text.split(",") if x)


@dataclass(frozen=True)
class Drink:
    key: str
    en: str
    es: str
    family: str  # "ale" and "wine" have a price in the price list; "" the others
    need: tuple[str, ...]
    avoid: tuple[str, ...]
    goods: tuple[str, ...]
    what_en: str
    what_es: str


# key | English | Spanish | family | one of these tags | none of these | goods | what it is | es
_DRINKS = """
table_ale|brown ale|cerveza tostada|ale||desert,tundra,underground|Beer,Grain|Malty and a little cloudy|Con sabor a malta y algo turbia
small_beer|small beer|cerveza floja|ale||desert,tundra,underground|Beer,Grain|Weak enough for children and safer than the well|Tan floja que la beben los niños, y más segura que el pozo
dark_ale|black ale|cerveza negra|ale|cold,mountain,highland,forest|desert,underground|Beer|Heavy and bitter, a meal in itself|Espesa y amarga, casi una comida
heather_ale|heather ale|cerveza de brezo|ale|highland,mountain|desert,tundra,underground||Flavoured with flowering heather|Aromatizada con brezo en flor
wheat_beer|cloudy wheat beer|cerveza de trigo|ale|farm,plains|desert,tundra,underground,cold||Pale, sharp and best drunk fresh|Pálida, ácida y mejor recién hecha
ginger_beer|spiced root beer|cerveza de raíces|ale|forest,swamp,wet|desert,tundra||Fizzy, peppery and barely alcoholic|Burbujeante, picante y casi sin alcohol
red_wine|red wine|vino tinto|wine|valley|cold,tundra,underground|Wine|Rough when young, kinder after a year|Áspero de joven, más amable al cabo de un año
white_wine|white wine|vino blanco|wine|valley|tundra,desert,underground|Wine|Dry and pale, cooled in the well when possible|Seco y claro, refrescado en el pozo cuando se puede
mulled|mulled wine|vino caliente con especias|wine|valley,cold|desert,hot|Wine|Warmed with peel and whatever spice can be found|Templado con cortezas y la especia que haya
watered|watered wine|vino aguado|wine|valley|cold,tundra|Wine|Cut with water so that it lasts the afternoon|Rebajado con agua para que dure la tarde
perry|perry|sidra de pera|ale|valley,farm|desert,tundra,underground||Sweet, still and easy to drink too fast|Dulce, sin burbujas y fácil de beber demasiado deprisa
cider|cider|sidra|ale|valley,farm,forest,village|desert,tundra,underground|Fruit|Sour and sharp, poured from a height|Ácida y seca, escanciada desde lo alto
mead|mead|hidromiel||forest,cold,farm,valley,village|desert,underground|Honey|Honey left to work through the winter|Miel que ha fermentado todo el invierno
birch_wine|birch sap wine|vino de abedul||cold,tundra,forest|hot,desert||Tapped in early spring, clear and faintly sweet|Sangrado al empezar la primavera, claro y apenas dulce
date_wine|date wine|vino de dátiles||desert|cold,tundra|Dates|Thick, sweet and stronger than it tastes|Espeso, dulce y más fuerte de lo que parece
palm_toddy|palm toddy|savia de palma fermentada||hot,desert,swamp|cold,tundra,mountain||Fresh at dawn and sour by noon|Fresca al alba y agria a mediodía
rice_wine|rice wine|vino de arroz||wet,swamp,hot|cold,tundra,desert,mountain||Milky, mild and served in shallow cups|Lechoso, suave y servido en cuencos bajos
kumis|fermented mare's milk|leche de yegua fermentada||nomad,grass,plains|underground|Horses|Sour, fizzy and offered to every guest|Agria, con algo de gas y ofrecida a todo invitado
kefir|sour milk|leche agria||herd,highland,mountain,desert,nomad|underground|Cheese,Cattle|Thick and cool, drunk with a pinch of salt|Espesa y fresca, se bebe con una pizca de sal
buttermilk|buttermilk|suero de mantequilla||herd,farm,village|desert,underground|Cheese|What is left in the churn, nothing wasted|Lo que queda en la mantequera, que aquí nada se tira
spirit_grain|grain spirit|aguardiente de grano||cold,tundra,mine,fort,highland|desert,underground|Liquor,Grain|Clear, fierce and measured in small cups|Claro, bravo y medido en vasos pequeños
spirit_fruit|fruit brandy|aguardiente de fruta||valley,mountain,village|desert,tundra,underground|Liquor,Fruit|Distilled quietly in somebody's shed|Destilado con discreción en el cobertizo de alguien
spirit_root|root spirit|aguardiente de raíces||underground,cold,swamp|hot||Earthy and harsh, an acquired taste|Terroso y áspero, hay que acostumbrarse
cave_beer|mushroom beer|cerveza de hongos||underground|||Dark, flat and grown in the deep cellars|Oscura, sin espuma y criada en las bodegas hondas
black_tea|black tea|té negro||hot,desert,court,port,trade||Tea|Strong, sweetened by those who can|Fuerte, y endulzado por quien puede
herb_tea|herb infusion|infusión de hierbas||||Herbs|Whatever grows nearby, steeped in boiling water|Lo que crezca cerca, echado en agua hirviendo
mint_tea|mint infusion|infusión de hierbabuena||hot,desert,valley|tundra,cold,underground||Poured from high up to make it foam|Se sirve desde lo alto para que haga espuma
pine_tea|pine needle tea|infusión de pino||cold,mountain,forest,tundra|hot,desert||Resinous and said to keep sickness away|Resinosa, y dicen que aleja las enfermedades
moss_tea|moss broth|caldo de musgo||underground,tundra|hot||Bitter, warming and cheap|Amargo, reconfortante y barato
cactus_water|cactus juice|agua de cactus||desert|cold,tundra||Green, sharp and drunk before the heat of the day|Verde, ácida y se toma antes del calor fuerte
barley_water|barley water|agua de cebada||farm,hot,village,urban|tundra,underground|Grain|Cool, plain and kind to a sore head|Fresca, sencilla y buena para la resaca
apple_must|fresh must|mosto||valley|cold,tundra|Fruit,Wine|Pressed that week, before it turns|Recién prensado, antes de que se pique
berry_water|berry cordial|refresco de bayas||forest,cold,village,wet|desert,underground||Red, sour and stored in stoppered jars|Rojo, ácido y guardado en tarros tapados
vinegar_water|vinegar water|agua con vinagre||fort,hot,desert||Vinegar|The drink of those who march or dig|La bebida de quien marcha o cava
honey_water|honey water|aguamiel||desert,hot,village,plains|tundra,underground|Honey|Water and honey, a treat for children and the sick|Agua con miel, un lujo para niños y enfermos
smoke_tea|smoked leaf tea|infusión ahumada||highland,nomad,swamp,tundra,wet|||Leaves dried over the fire and boiled long|Hojas secadas al fuego y hervidas largo rato
"""


def _drink(line: str) -> Drink:
    key, en, es, family, need, avoid, goods, what_en, what_es = line.split("|")
    return Drink(key, en, es, family, _words(need), _words(avoid), _words(goods), what_en, what_es)


DRINKS = tuple(_drink(x) for x in _DRINKS.strip().splitlines())

IMPORTED = lines(
    """
 || it comes from elsewhere, so it is not cheap || llega de fuera, así que no sale barato
 || it is brought in from outside and priced to match || hay que traerlo de fuera, y el precio lo dice
 || none is made here, and every cask has paid a carrier || aquí no se hace, y cada tonel ha pagado porte
"""
)

DRINK_WHEN = lines(
    """
 || the usual drink with any meal || es lo que se bebe con cualquier comida
 || poured when a bargain is struck || se sirve al cerrar un trato
 || drunk late, when the day's work is over || se bebe tarde, acabada la jornada
 || shared from one jug at the table || se comparte de una sola jarra en la mesa
 || kept by for visitors || se guarda para las visitas
 || what people order without looking at the board || es lo que la gente pide sin mirar la pizarra
 cold || drunk warm through the long evenings || se bebe tibio en las veladas largas
 hot || taken in the shade at midday || se toma a la sombra a mediodía
 port || the sailors' first order ashore || es lo primero que piden los marineros al bajar a tierra
 mine || the miners swear it clears the dust || los mineros juran que limpia el polvo
 farm || carried to the fields in clay jugs || se lleva al campo en cántaros de barro
 fort || the watch is allowed one measure a night || la guardia tiene permitida una medida por noche
"""
)

# -- the names of the taverns ----------------------------------------------------------------------

# English | Spanish | gender | English plural | Spanish plural
_NOUNS = """
Stag|Ciervo|m|Stags|Ciervos
Boar|Jabalí|m|Boars|Jabalíes
Heron|Garza|f|Herons|Garzas
Fox|Zorro|m|Foxes|Zorros
Otter|Nutria|f|Otters|Nutrias
Crow|Cuervo|m|Crows|Cuervos
Owl|Lechuza|f|Owls|Lechuzas
Goat|Cabra|f|Goats|Cabras
Ram|Carnero|m|Rams|Carneros
Mule|Mula|f|Mules|Mulas
Hound|Sabueso|m|Hounds|Sabuesos
Cat|Gato|m|Cats|Gatos
Rooster|Gallo|m|Roosters|Gallos
Toad|Sapo|m|Toads|Sapos
Eel|Anguila|f|Eels|Anguilas
Barrel|Tonel|m|Barrels|Toneles
Kettle|Caldero|m|Kettles|Calderos
Lantern|Farol|m|Lanterns|Faroles
Ladle|Cucharón|m|Ladles|Cucharones
Candle|Vela|f|Candles|Velas
Bell|Campana|f|Bells|Campanas
Anchor|Ancla|f|Anchors|Anclas
Oar|Remo|m|Oars|Remos
Wheel|Rueda|f|Wheels|Ruedas
Anvil|Yunque|m|Anvils|Yunques
Pick|Pico|m|Picks|Picos
Sickle|Hoz|f|Sickles|Hoces
Sheaf|Gavilla|f|Sheaves|Gavillas
Acorn|Bellota|f|Acorns|Bellotas
Thistle|Cardo|m|Thistles|Cardos
Rose|Rosa|f|Roses|Rosas
Oak|Roble|m|Oaks|Robles
Willow|Sauce|m|Willows|Sauces
Pine|Pino|m|Pines|Pinos
Moon|Luna|f|Moons|Lunas
Star|Estrella|f|Stars|Estrellas
Spur|Espuela|f|Spurs|Espuelas
Boot|Bota|f|Boots|Botas
Hat|Sombrero|m|Hats|Sombreros
Crown|Corona|f|Crowns|Coronas
Shield|Escudo|m|Shields|Escudos
Key|Llave|f|Keys|Llaves
Coin|Moneda|f|Coins|Monedas
Jug|Jarra|f|Jugs|Jarras
Spoon|Cuchara|f|Spoons|Cucharas
Hearth|Hogar|m|Hearths|Hogares
Bridge|Puente|m|Bridges|Puentes
Well|Pozo|m|Wells|Pozos
"""

# English | Spanish masculine | Spanish feminine
_ADJECTIVES = """
Drunken|Borracho|Borracha
Sleepy|Dormilón|Dormilona
Crooked|Torcido|Torcida
Golden|Dorado|Dorada
Red|Rojo|Roja
Black|Negro|Negra
White|Blanco|Blanca
Green|Verde|Verde
Blue|Azul|Azul
Merry|Alegre|Alegre
Old|Viejo|Vieja
Lucky|Afortunado|Afortunada
Lame|Cojo|Coja
Fat|Gordo|Gorda
Thirsty|Sediento|Sedienta
Hungry|Hambriento|Hambrienta
Silver|Plateado|Plateada
Iron|Herrado|Herrada
Laughing|Risueño|Risueña
Silent|Callado|Callada
Wandering|Errante|Errante
Patient|Paciente|Paciente
Honest|Honrado|Honrada
Broken|Roto|Rota
Hidden|Escondido|Escondida
Painted|Pintado|Pintada
Smoky|Ahumado|Ahumada
Salty|Salado|Salada
Frozen|Helado|Helada
Sunburnt|Tostado|Tostada
Whistling|Silbador|Silbadora
Stubborn|Terco|Terca
Generous|Generoso|Generosa
Crowned|Coronado|Coronada
Tipsy|Achispado|Achispada
Warm|Templado|Templada
Little|Pequeño|Pequeña
Great|Grande|Grande
"""

# English | Spanish | gender
_HOUSES = """
Cellar|Bodega|f
Table|Mesa|f
Hearth|Lumbre|f
House|Casa|f
Porch|Zaguán|m
Rest|Reposo|m
Corner|Rincón|m
Kitchen|Cocina|f
Den|Guarida|f
Yard|Corral|m
Loft|Altillo|m
Door|Portal|m
"""

OWNERS = (
    "Ysolt", "Brannoc", "Mirela", "Odran", "Teska", "Harl", "Ivet", "Corvin", "Nella", "Ruben",
    "Sabeth", "Dunmar", "Ela", "Fenric", "Gilda", "Orsolo", "Petra", "Quim", "Rosenda", "Tobiel",
    "Ulla", "Vasco", "Wenna", "Ximo", "Yara", "Zacarel", "Alda", "Bertran", "Celia", "Doro",
    "Elvan", "Fosca", "Garo", "Hilde", "Iver", "Jacoba", "Lisandro", "Maruxa", "Nuño", "Otil",
)  # fmt: skip

_nouns = [tuple(x.split("|")) for x in _NOUNS.strip().splitlines()]
NOUNS = tuple(_nouns)
ADJECTIVES = tuple(tuple(x.split("|")) for x in _ADJECTIVES.strip().splitlines())
HOUSES = tuple(tuple(x.split("|")) for x in _HOUSES.strip().splitlines())
NUMBERS = (("Two", "Dos"), ("Three", "Tres"), ("Four", "Cuatro"), ("Five", "Cinco"),
           ("Seven", "Siete"), ("Nine", "Nueve"))  # fmt: skip

# Patterns: English || Spanish. Slots: N a thing, M another, A an adjective, H a kind of house,
# O a person. In Spanish {el}/{a} agree with N, {elm} with M, {As} and {Ns} are plural, {deN} is
# "del Ciervo" or "de la Garza", {elH}/{aH} agree with H.
_PATTERNS = """
The {A} {N} || {el} {N} {a}
The {A} {N} Inn || Posada {del} {N} {a}
The {N} and {M} || {el} {N} y {elm} {M}
The {Num} {Ns} || {els} {Num} {Ns}
The {Num} {A} {Ns} || {els} {Num} {Ns} {as}
The {N}'s {H} || {elH} {H} {deN}
The {A} {H} || {elH} {H} {aH}
{O}'s {H} || {elH} {H} de {O}
The {H} of the {N} || {elH} {H} {deN}
The {H} of the {A} {N} || {elH} {H} {deN} {a}
{O} and the {N} || {O} y {elm2} {N}
The {N} at the {H} || {el} {N} {delH} {H}
The {N} under the {M} || {el} {N} bajo {elm} {M}
The {N} on the {M} || {el} {N} sobre {elm} {M}
The {A} {N} of {O} || {el} {N} {a} de {O}
Old {O}'s {H} || {elH} {Old} {H} de {O}
The {A} {N} Tap || Taberna {del} {N} {a}
The Sign of the {A} {N} || La Enseña {deN} {a}
The Sign of the {N} || La Enseña {deN}
The {N}'s Welcome || La Acogida {deN}
The {N}'s Thirst || La Sed {deN}
The {N}'s Supper || La Cena {deN}
{O}'s {A} {N} || {el} {N} {a} de {O}
The Last {H} || {elH} {Last} {H}
The {H} Below || {elH} {H} de Abajo
The {H} on the Corner || {elH} {H} de la Esquina
The {N} and the Empty Jug || {el} {N} y la Jarra Vacía
The {N} Without a Name || {el} {N} sin Nombre
The {A} {N} by the Well || {el} {N} {a} junto al Pozo
The {Num} {Ns} and a {M} || {els} {Num} {Ns} y {unm} {M}
The {N} that Sings || {el} {N} que Canta
The {N} that Waits || {el} {N} que Espera
The Traveller's {N} || {el} {N} del Viajero
The Carter's {N} || {el} {N} del Carretero
The Widow's {N} || {el} {N} de la Viuda
The Miller's {N} || {el} {N} del Molinero
The Ferryman's {N} || {el} {N} del Barquero
The Shepherd's {N} || {el} {N} del Pastor
The {A} {N} Arms || El Blasón {deN} {a}
The {N}'s Lantern || El Farol {deN}
The {N}'s Ladle || El Cucharón {deN}
The {A} {H} of {O} || {elH} {H} {aH} de {O}
"""
PATTERNS = tuple(tuple(x.split(" || ")) for x in _PATTERNS.strip().splitlines())

# -- who drinks there --------------------------------------------------------------------------

CROWD = lines(
    """
 || Regulars who have sat in the same chairs for years || Parroquianos que llevan años en las mismas sillas
 || Neighbours who come for the news as much as the drink || Vecinos que vienen tanto por las noticias como por la bebida
 || Card players who take their time over every cup || Jugadores de cartas que estiran cada vaso
 || Travellers who did not mean to stay the night || Viajeros que no pensaban quedarse a dormir
 || Old friends arguing about the same things every week || Viejos amigos que discuten de lo mismo cada semana
 || A crowd that sings when it has had enough || Un gentío que rompe a cantar cuando ya ha bebido bastante
 || Young people out of earshot of their parents || Jóvenes lejos del oído de sus padres
 || Anyone with a coin and a story || Cualquiera con una moneda y algo que contar
 || Guards coming off duty, still in their boots || Guardias que salen de turno sin quitarse las botas
 || Scribes and clerks who speak in low voices || Escribanos y oficinistas que hablan en voz baja
 || A quiet, mixed lot who mind their own business || Gente variada y callada que va a lo suyo
 || Storytellers, and those who come to interrupt them || Cuentacuentos, y quienes vienen a interrumpirlos
 sea || Sailors spending their pay faster than they earned it || Marineros que gastan la paga más deprisa que la ganaron
 sea || Fishers smelling of the morning catch || Pescadores que huelen a la pesca de la mañana
 port || Dockhands and the clerks who count their loads || Estibadores y los escribientes que les cuentan los bultos
 mine || Miners washing down the dust of the shift || Mineros que se quitan el polvo del turno
 farm || Farmers who talk about rain and little else || Labradores que hablan de la lluvia y de poco más
 herd || Drovers who smell of the flock || Ganaderos que huelen a rebaño
 forest || Woodcutters and charcoal burners, sooty and hungry || Leñadores y carboneros, tiznados y hambrientos
 fort || Soldiers who have no other place to go off duty || Soldados que no tienen otro sitio adonde ir fuera de servicio
 post || Carters comparing the state of the roads || Carreteros que comparan el estado de los caminos
 trade || Merchants who seal their deals over the second jug || Mercaderes que cierran sus tratos a la segunda jarra
 craft || Journeymen showing off what they made that week || Oficiales que presumen de lo que han hecho esa semana
 learning || Students who run up a tab and pay in verse || Estudiantes que dejan deudas y pagan en verso
 court || Servants of great houses, repeating what they overheard || Criados de casas grandes que repiten lo que han oído
 faith || Pilgrims who fast by day and make up for it by night || Peregrinos que ayunan de día y lo compensan de noche
 rich || Well-dressed patrons who expect to be recognised || Clientes bien vestidos que esperan que los reconozcan
 rich || Merchant families at tables booked a week ahead || Familias de mercaderes en mesas apalabradas con una semana
 poor || Day labourers who pay when they are paid || Jornaleros que pagan cuando les pagan
 poor || People with nowhere warmer to be || Gente que no tiene un sitio más caliente donde estar
 crime || Men who keep their backs to the wall || Hombres que se sientan de espaldas a la pared
 nomad || Riders who leave their animals tied at the door || Jinetes que dejan las monturas atadas a la puerta
 river || Ferrymen waiting for someone to call from the far bank || Barqueros a la espera de que alguien llame desde la otra orilla
 cold || Trappers thawing their hands before they speak || Tramperos que se calientan las manos antes de abrir la boca
 hot || People who came for the shade and stayed for the cup || Gente que entró por la sombra y se quedó por el vaso
"""
)

# -- customs and taboos at table -----------------------------------------------------------------

# {rel} the faith, {x} a meat nobody on the menu uses, {c} the culture of the map, {f} a festival,
# {deity} the god of the map. The first tag may be "religion", "culture", "fest", "deity" or "grain".
CUSTOMS = lines(
    """
 religion || The faithful of {rel} do not eat {x}, and no cook in town would serve it to them knowingly || Los fieles {derel} no comen {xes}, y ningún cocinero del lugar se lo serviría a sabiendas
 religion || On the fast days of {rel} no fire is lit for cooking until sunset || En los días de ayuno {derel} no se enciende el fuego de la cocina hasta la puesta de sol
 religion,grain || The first loaf of each batch is left at the shrine for {rel} || La primera hogaza de cada hornada se deja en el santuario {derel}
 deity || The first cup of the evening is tipped on the floor for {deity} || La primera copa de la noche se derrama en el suelo para {deity}
 religion || Followers of {rel} say a few words over the food before anyone touches it || Los fieles {derel} dicen unas palabras sobre la comida antes de que nadie la toque
 culture || Among the {c}, the eldest is served first and nobody starts until they do || Entre la gente {c}, se sirve primero a los mayores y nadie empieza antes que ellos
 culture,nomad || Among the {c}, a guest is fed before being asked where they come from || Entre la gente {c}, al huésped se le da de comer antes de preguntarle de dónde viene
 culture,sea || The {c} never turn a fish over on the plate, for fear of sinking a boat || La gente {c} nunca da la vuelta al pescado en el plato, por miedo a hundir una barca
 culture,highland || The {c} eat from their own wooden bowl, which is carried everywhere || La gente {c} come en su propio cuenco de madera, que lleva a todas partes
 culture,hunter || When the {c} eat game, the first bite goes back to the forest || Cuando la gente {c} come caza, el primer bocado vuelve al bosque
 culture,river || The {c} will not eat the first catch of spring, which is returned to the water || La gente {c} no come la primera pesca de la primavera, que devuelve al agua
 culture || Any {c} host who is refused a second helping takes it as an insult || A un anfitrión {c} le ofende que le rechacen repetir
 fest || No one drinks before the first toast during {f} || Durante «{f}» nadie bebe antes del primer brindis
 fest || A place is left at the table during {f} for whoever could not come || Durante «{f}» se deja un sitio en la mesa para quien no pudo venir
 || Whoever breaks bread passes it on with the same hand || Quien parte el pan lo pasa con la misma mano
 || It is bad form to leave the table before the pot is empty || Está mal visto levantarse antes de que se vacíe la olla
 || Salt is never passed from hand to hand, only set down || La sal nunca se pasa de mano en mano, solo se deja sobre la mesa
 || Debts are never mentioned while anyone is eating || No se habla de deudas mientras alguien come
 || Whoever pours for others must not pour their own cup || Quien sirve a los demás no puede llenarse su propia copa
 || A knife pointed across the table is taken as a challenge || Un cuchillo apuntando al otro lado de la mesa se toma como un desafío
 || Strangers are offered the seat nearest the door, so they can leave when they like || A los forasteros se les ofrece el asiento junto a la puerta, para que se vayan cuando quieran
 cold || Refusing a hot drink in winter is thought very rude || Rechazar una bebida caliente en invierno se tiene por muy descortés
 hot || Water is offered to every visitor before a word is said || Se ofrece agua a toda visita antes de decir una palabra
 village || When a house kills an animal, the neighbours each get a share || Cuando una casa mata un animal, reparte una parte a cada vecino
 poor || Stale bread is never thrown away, and wasting it brings bad luck || El pan duro no se tira nunca, y desperdiciarlo trae mala suerte
 fort || The garrison eats in silence while the watch is changing || La guarnición come en silencio durante el relevo de la guardia
 sea || Nobody whistles at a table near the water || Junto al agua nadie silba en la mesa
 court || At formal meals, cups are raised only after the highest guest has drunk || En las comidas de gala, las copas se alzan solo cuando ha bebido el invitado principal
"""
)
__all__ = ["ADJECTIVES", "CROWD", "CUSTOMS", "DRINKS", "DRINK_WHEN", "HOUSES", "IMPORTED",
           "Line", "NOUNS", "NUMBERS", "OWNERS", "PATTERNS"]  # fmt: skip
