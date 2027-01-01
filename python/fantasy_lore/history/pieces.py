"""The pieces of a settlement's history: original texts in English and Spanish.

One piece a line, fields separated by `` || ``. The conditions are tokens of ``history.tags_of``
(those of ``laws.law_tags`` and ``young`` and ``old``), separated by spaces (all must hold);
``a|b`` holds when either does, ``!a`` when ``a`` does not, and ``-`` means always.
``docs/HISTORY.md`` tells the rest.

The marks are ``{town}``, ``{deity}``, ``{fac}``, ``{family}``, ``{person}``; the Spanish also has
``{de_town}``, ``{a_town}``, ``{de_fac}`` and ``{a_fac}``. ``<f:one|many>`` agrees with the number
of the founder and ``<f:m|f|mp|fp>`` with its gender and number (see ``factions.agreement``).
"""

from __future__ import annotations

# number|gender  conditions || English || Spanish
FOUNDERS = """
ms - || a drover called {name} || un boyero llamado {name}
fs - || a widow called {name} || una viuda llamada {name}
ms - || an old soldier called {name} || un viejo soldado llamado {name}
fs - || a healer called {name} || una curandera llamada {name}
ms - || a pedlar called {name} || un buhonero llamado {name}
fs - || a midwife called {name} || una partera llamada {name}
ms - || one {name}, of whom little else is known, || un tal {name}, del que poco más se sabe,
fs - || one {name}, of whom little else is known, || una tal {name}, de la que poco más se sabe,
mp - || three brothers of the {family} family || tres hermanos de la familia {family}
fp - || the {family} sisters || las hermanas {family}
fs - || the {family} family || la familia {family}
fs - || the house of {family}, then small and in debt, || la casa {family}, entonces pequeña y endeudada,
mp - || a band of settlers led by {name} || unos colonos guiados por {name}
fp - || a few dozen families from the lowlands || unas cuantas decenas de familias de las tierras bajas
mp - || some twenty households that had lost their land || unos veinte hogares que habían perdido sus tierras
mp - || the survivors of a burned village || los supervivientes de una aldea quemada
mp - || the veterans of a disbanded company || los veteranos de una compañía disuelta
mp faith|temple || the brothers of a small religious order || los hermanos de una pequeña orden religiosa
fp faith|temple || the sisters of a wandering order || las hermanas de una orden errante
fs faith|temple || a hermit called {name} || una ermitaña llamada {name}
ms faith|temple || a preacher called {name} || un predicador llamado {name}
ms noble|crown|lord|court || a minor knight, {name}, || un caballero de poca monta, {name},
fs noble|crown|lord|court || a lady of the {family} line || una dama del linaje {family}
ms crown|lord|court|border || a steward of the crown || un mayordomo de la corona
mp trade|crossroads|port || some merchants in partnership || unos mercaderes asociados
fs trade|inn|travel || an innkeeper called {name} || una posadera llamada {name}
ms mine || a prospector called {name} || un buscador de vetas llamado {name}
mp mine || a few miners working as one || unos mineros asociados
fp fish|port|coast || the crews of four fishing boats || las tripulaciones de cuatro barcas
ms fish|port|river || a ferryman called {name} || un barquero llamado {name}
mp herd|grass|mountain || the herders of the high pastures || los pastores de los pastos altos
fp farm|plains|valley || a few farming families || unas pocas familias campesinas
ms wood|forest || a charcoal burner called {name} || un carbonero llamado {name}
ms fort|war || a captain called {name} || un capitán llamado {name}
fs fort|war || a captain called {name} || una capitana llamada {name}
mp crime|underground || some fugitives who wanted to be left alone || unos fugitivos que querían que los dejaran en paz
"""

# conditions || English predicate || Spanish predicate
REASONS = """
river || stopped at the only safe ford for a day's walk and never moved on || <f:se detuvo|se detuvieron> en el único vado seguro en una jornada y ya no <f:se marchó|se marcharon>
river || built a landing where the river slowed || <f:levantó|levantaron> un embarcadero donde el río se amansaba
river || threw a timber bridge over the water and lived off the toll || <f:tendió|tendieron> un puente de madera sobre el agua y <f:vivió|vivieron> del peaje
water|plains|forest|mountain || found a spring that did not fail in a dry year and marked it with stones || <f:halló|hallaron> una fuente que no se secaba ni en año malo y la <f:marcó|marcaron> con piedras
desert|hot || dug down until the sand turned damp and stayed by the well || <f:cavó|cavaron> hasta que la arena salió húmeda y <f:se quedó|se quedaron> junto al pozo
desert|hot || raised a shelter where the caravans had to rest || <f:alzó|alzaron> un refugio donde las caravanas tenían que descansar
faith|temple || raised a shrine after a dream and settled beside it || <f:alzó|alzaron> una ermita tras un sueño y <f:se quedó|se quedaron> a su lado
faith|temple || settled where pilgrims already left ribbons on a tree || <f:se asentó|se asentaron> donde los peregrinos ya dejaban cintas en un árbol
grove || took charge of an old grove that nobody else dared to cut || <f:se hizo|se hicieron> cargo de una arboleda antigua que nadie más se atrevía a talar
mine || followed a seam of ore into the hillside and built at its mouth || <f:siguió|siguieron> una veta hasta dentro de la ladera y <f:construyó|construyeron> junto a la boca
mine || found metal in a stream bed and tried to keep it quiet || <f:encontró|encontraron> metal en el lecho de un arroyo e <f:intentó|intentaron> callarlo
crossroads|travel || opened a house where two roads crossed || <f:abrió|abrieron> una casa donde se cruzaban dos caminos
crossroads|travel|trade || set up stalls at the meeting of the roads, and the stalls became streets || <f:puso|pusieron> puestos en el cruce de caminos, y los puestos acabaron siendo calles
trade || won the right to hold a weekly market there || <f:consiguió|consiguieron> permiso para celebrar allí un mercado semanal
trade|port || built the first warehouse where goods changed hands || <f:construyó|construyeron> el primer almacén donde las mercancías cambiaban de manos
port|coast || beached in a storm and decided that the bay was good enough || <f:encalló|encallaron> en una tormenta y <f:decidió|decidieron> que la bahía era bastante buena
port|coast || found deep water close to the shore and built a quay || <f:halló|hallaron> aguas hondas junto a la orilla y <f:levantó|levantaron> un muelle
coast|fish || followed the shoals and set up drying racks on the beach || <f:siguió|siguieron> a los bancos de peces y <f:montó|montaron> secaderos en la playa
fish || learned that the fish came back to this water every spring || <f:supo|supieron> que los peces volvían a estas aguas cada primavera
farm|plains|valley || cleared the land and took in the first harvest || <f:roturó|roturaron> la tierra y <f:recogió|recogieron> la primera cosecha
farm|valley || <f:was|were> given the valley floor in payment of an old debt || <f:recibió|recibieron> el fondo del valle en pago de una vieja deuda
herd|grass|mountain || built winter folds where the flocks could be kept from the wind || <f:levantó|levantaron> rediles de invierno donde guardar el ganado del viento
wood|forest || came for the timber and stayed for the game || <f:vino|vinieron> por la madera y <f:se quedó|se quedaron> por la caza
forest || cleared a ring in the trees and kept a fire burning there || <f:abrió|abrieron> un claro entre los árboles y allí <f:mantuvo|mantuvieron> un fuego encendido
mountain || took shelter from a snowstorm under the crag and built there in spring || <f:se refugió|se refugiaron> de una nevada bajo el risco y <f:construyó|construyeron> allí en primavera
mountain|border || watched over the only way through the hills || <f:vigiló|vigilaron> el único paso entre las montañas
swamp|wet || raised houses on stakes where no tax collector would follow || <f:alzó|alzaron> casas sobre estacas adonde ningún recaudador les seguiría
underground || moved into old workings that somebody else had abandoned || <f:ocupó|ocuparon> unas galerías antiguas que otros habían abandonado
cold|tundra || made camp by a warm spring in a frozen country || <f:acampó|acamparon> junto a un manantial templado en una tierra helada
war|fort || <f:was|were> ordered to hold the ground after the last war and built in stone || <f:recibió|recibieron> orden de guardar el terreno tras la última guerra y <f:construyó|construyeron> en piedra
war|fort|border || raised a watchtower against raiders, and families came to live in its shadow || <f:alzó|alzaron> una atalaya contra los saqueadores, y a su sombra se fueron a vivir familias
war || fled a war elsewhere and stopped at the first quiet place || <f:huyó|huyeron> de una guerra ajena y <f:se detuvo|se detuvieron> en el primer lugar tranquilo
fort|noble|crown|lord|court || built at the foot of a lord's keep to sell him bread and horseshoes || <f:construyó|construyeron> al pie de la torre de un señor para venderle pan y herraduras
court|crown|lord|capital || obtained a charter granting land to whoever would build on it || <f:obtuvo|obtuvieron> una carta que daba tierra a quien construyera en ella
court|capital|city || <f:was|were> settled there by decree, and not willingly at first || <f:fue|fueron> <f:asentado|asentada|asentados|asentadas> allí por decreto, y al principio a disgusto
- || refused to pay a new due and walked until nobody asked for it || <f:se negó|se negaron> a pagar un tributo nuevo y <f:anduvo|anduvieron> hasta que nadie se lo pidió
- || lost a wheel on the road and, for want of another, stayed the winter || <f:perdió|perdieron> una rueda en el camino y, a falta de otra, <f:pasó|pasaron> allí el invierno
- || had a quarrel with the neighbours and moved one valley along || <f:riñó|riñeron> con los vecinos y <f:se mudó|se mudaron> un poco más allá
- || bought the ground for a sack of salt, as the deed still says || <f:compró|compraron> el terreno por un saco de sal, como todavía dice la escritura
- || came after a plague and took the empty houses of those who had died || <f:llegó|llegaron> tras una peste y <f:ocupó|ocuparon> las casas vacías de los muertos
- || <f:was|were> turned away from two other places before finding room here || <f:fue|fueron> <f:rechazado|rechazada|rechazados|rechazadas> en otros dos lugares antes de hallar sitio aquí
- || lit a fire for one night and never quite put it out || <f:encendió|encendieron> un fuego para una noche y nunca <f:llegó|llegaron> a apagarlo
crime|underground || needed a place where no one would ask questions || <f:necesitaba|necesitaban> un sitio donde nadie hiciera preguntas
food|inn || started serving hot food to travellers and could not stop || <f:empezó|empezaron> a dar comida caliente a los viajeros y ya no <f:pudo|pudieron> parar
craft || found clay, sand and fuel within a stone's throw of each other || <f:halló|hallaron> arcilla, arena y leña a un tiro de piedra unas de otras
learning|art || opened a school that drew more people than the fields did || <f:abrió|abrieron> una escuela que atrajo a más gente que los campos
"""

# A second line of the founding, now and then. conditions || English || Spanish
FIRSTS = """
- || The first roof was of turf. || El primer tejado fue de tepe.
- || The first thing built was an oven that everyone shared. || Lo primero que se construyó fue un horno para todos.
- || Nothing is left of those first houses but a line of stones. || De aquellas primeras casas no queda más que una hilera de piedras.
- || The first winter took a third of them. || El primer invierno se llevó a uno de cada tres.
- || For years there were more goats than people. || Durante años hubo más cabras que gente.
- || The first child born there was named after the place. || La primera criatura que nació allí recibió el nombre del lugar.
- || The boundary was walked with a plough, and the furrow is still pointed out. || El lindero se trazó con un arado, y aún hay quien señala el surco.
- || A single cart carried all they owned. || Todo lo que tenían cabía en un carro.
- || The oldest beam in {town} is said to come from that first house. || Dicen que la viga más vieja {de_town} salió de aquella primera casa.
- || The name came later, after an argument that lasted a whole night. || El nombre vino después, tras una discusión que duró una noche entera.
- || Nobody thought then that it would last ten years. || Nadie creyó entonces que aquello duraría diez años.
- forest|wood || They built everything from the trees they had felled to make room. || Construyeron todo con los árboles que talaron para hacer sitio.
- river|coast || The first houses stood so close to the water that fish were caught from the doors. || Las primeras casas estaban tan cerca del agua que se pescaba desde la puerta.
- mountain || The stones for the first wall were carried up on their backs. || Las piedras del primer muro las subieron a la espalda.
- desert|hot || Water was measured out by the cup that first year. || Aquel primer año el agua se medía por vasos.
- cold|tundra || The huts were dug half into the ground against the wind. || Las chozas se cavaron medio bajo tierra contra el viento.
- temple|worship || An altar of loose stones went up before any house did. || Antes que ninguna casa se levantó un altar de piedras sueltas.
- trade|crossroads || The first debt of the place was written down that very week. || La primera deuda del lugar se anotó esa misma semana.
- fort|war || A ditch was dug before a single bed was made. || Se cavó un foso antes de hacer una sola cama.
- farm || The first seed was borrowed and paid back double. || La primera simiente fue prestada y se devolvió doblada.
"""

# key theme conditions || English || Spanish || the event as a name (EN) || (ES)
EVENTS = """
great_fire fire - || A fire started in a bakery and took a whole row of houses with it. || Un incendio nacido en una tahona se llevó una hilera entera de casas. || the bakery fire || el incendio de la tahona
night_fire fire urban || A fire in the night burned the oldest quarter to the sills, and it was rebuilt wider. || Un fuego nocturno dejó el barrio más viejo en los cimientos, y se rehízo con calles más anchas. || the night of the fire || la noche del fuego
granary_fire fire farm|plains|valley|rural || The common granary burned after a dry summer. || El granero común ardió tras un verano seco. || the burning of the granary || la quema del granero
forest_fire fire forest || The woods burned for eight days, and the flames stopped just short of the first houses. || El bosque ardió ocho días, y las llamas se detuvieron a pocos pasos de las primeras casas. || the eight days of smoke || los ocho días de humo
chapel_fire fire temple || The temple caught fire from its own lamps and was built again with the offerings of one hard year. || El templo ardió por sus propias lámparas y se volvió a levantar con las ofrendas de un año duro. || the temple fire || el incendio del templo
great_flood flood river || The river came over its banks at night and carried off the lower houses. || El río se desbordó de noche y se llevó las casas bajas. || the great flood || la gran riada
spring_thaw flood river cold|mountain|snow || The thaw came all at once, and the water stood knee-deep in the streets for a week. || El deshielo llegó de golpe, y el agua estuvo una semana a la altura de la rodilla en las calles. || the year of the thaw || el año del deshielo
sea_surge flood coast || A surge of the sea broke through the front street and left boats among the houses. || Una subida del mar reventó la calle de la orilla y dejó barcas entre las casas. || the night the sea came in || la noche en que entró el mar
marsh_rise flood swamp|wet || The marsh rose for a whole season, and people went about on planks. || La marisma subió toda una estación, y la gente andaba sobre tablones. || the season of the planks || la estación de los tablones
new_dike water river|coast|wet !young || A dike was raised by the work of every household, one day in seven. || Se levantó un dique con el trabajo de todas las casas, un día de cada siete. || the raising of the dike || la obra del dique
red_fever plague - || A red fever went from house to house, and the dead were buried outside the old bounds. || Unas fiebres rojas pasaron de casa en casa, y a los muertos se les enterró fuera de los límites. || the red fever || las fiebres rojas
sweating_sickness plague urban|port|trade|crossroads || A sickness came in with travellers, and the gates of the inns stayed shut for a whole season. || Una enfermedad entró con los viajeros, y las posadas cerraron durante una temporada entera. || the travellers' sickness || el mal de los viajeros
cattle_murrain plague herd|farm|rural || A murrain killed most of the cattle, and some families never owned a beast again. || Una peste del ganado mató casi todas las reses, y hubo familias que no volvieron a tener ninguna. || the murrain || la peste del ganado
bad_water plague water|river|desert|hot || The water turned foul, and many fell ill before a new well was found. || El agua se corrompió, y muchos enfermaron antes de que se hallara otro pozo. || the foul water || el año del agua mala
hungry_winter famine - || After two bad harvests came a winter in which people boiled leather. || Tras dos malas cosechas vino un invierno en el que se llegó a cocer cuero. || the hungry winter || el invierno del hambre
blight famine farm || A blight took the crop in the ear, and seed had to be bought on credit for years. || Un tizón arruinó la mies en la espiga, y durante años hubo que comprar simiente fiada. || the year of the blight || el año del tizón
empty_nets famine fish || The shoals did not come for two springs, and half the boats were sold. || Los bancos de peces faltaron dos primaveras, y se vendió la mitad de las barcas. || the springs of the empty nets || las primaveras de las redes vacías
road_cut famine trade|travel|crossroads|post || The road was closed for a season, and nothing came in that had not been grown at home. || El camino estuvo cortado una temporada, y no entró nada que no se cultivara en casa. || the closed road || el cierre del camino
new_wall wall walls !young || A wall was raised after years of argument over who should pay for it. || Se levantó una muralla tras años de discusiones sobre quién la pagaba. || the raising of the wall || la obra de la muralla
wall_extended wall walls !young || The wall was taken down on one side and built again farther out, to take in the new houses. || Se derribó un lienzo de la muralla y se rehízo más afuera, para meter dentro las casas nuevas. || the widening of the wall || la ampliación de la muralla
gate_tower wall walls || A second tower was raised over the main gate, with a bell to warn of strangers. || Se alzó una segunda torre sobre la puerta principal, con una campana para avisar de forasteros. || the gate tower || la torre de la puerta
palisade wall !walls war|border|rural|fort !young || A ditch and a palisade were put up in one summer, after raiders were seen on the hills. || En un solo verano se abrió un foso y se clavó una empalizada, tras verse saqueadores en los montes. || the summer of the palisade || el verano de la empalizada
siege siege walls !young || Armed men camped outside the wall for two months and left when their own food ran out. || Hombres de armas acamparon dos meses ante la muralla y se fueron cuando se les acabó la comida. || the siege || el asedio
night_assault siege walls war|border|fort || The wall was rushed one moonless night, and the baker's ladder is still shown as the one that held them off. || Una noche sin luna asaltaron la muralla, y todavía se enseña la escalera del panadero con la que se les rechazó. || the night assault || el asalto de la noche sin luna
raiders war rural|border|coast|post|herd || Raiders drove off the flocks and burned two farms before anyone could arm. || Unos saqueadores se llevaron los rebaños y quemaron dos alquerías antes de que nadie tomara las armas. || the raid || la correría
pirate_raid war coast|port || Pirates came in under fog and left with the harbour's strongbox. || Unos piratas entraron con la niebla y se marcharon con el arca del puerto. || the fog raid || el asalto de la niebla
levy war war|fort|crown|lord|border || Every third man was called to a distant war, and fewer than half came home. || Llamaron a una guerra lejana a uno de cada tres hombres, y no volvió ni la mitad. || the great levy || la gran leva
mutiny war fort|war || The garrison mutinied over unpaid wages and held the storehouse for nine days. || La guarnición se amotinó por las pagas atrasadas y retuvo el almacén nueve días. || the mutiny || el motín
bandit_end war crossroads|travel|trade|mountain|forest || A band that had lived off the road for years was hunted down to the last man. || Una banda que llevaba años viviendo del camino fue perseguida hasta el último hombre. || the hunting of the band || la caza de la banda
new_temple faith temple !young || A new temple was consecrated, larger than anyone thought the place needed. || Se consagró un templo nuevo, mayor de lo que nadie creía que el lugar necesitaba. || the consecration || la consagración
first_shrine faith !temple || A small shrine was put up by the road, and it has not lacked a candle since. || Se puso una ermita junto al camino, y desde entonces no le ha faltado una vela. || the building of the shrine || la obra de la ermita
schism faith temple|faith || A quarrel over the rite split the faithful, and for years two bells rang at different hours. || Una disputa sobre el rito partió a los fieles, y durante años sonaron dos campanas a horas distintas. || the time of the two bells || los años de las dos campanas
relic faith temple|worship deity || A relic of {deity} was carried in, and pilgrims began to take the long way round to see it. || Trajeron una reliquia de {deity}, y los peregrinos empezaron a dar un rodeo para verla. || the coming of the relic || la llegada de la reliquia
relic_stolen faith temple|worship !young || The most precious thing in the temple vanished, and no one was ever tried for it. || Lo más preciado del templo desapareció, y nunca se juzgó a nadie por ello. || the theft at the temple || el robo del templo
holy_woman faith faith|temple|grove || A woman who healed by touch lived here for a year, and people still argue about her. || Aquí vivió un año una mujer que curaba con las manos, y todavía se discute sobre ella. || the healer's year || el año de la sanadora
charter court - !young || A charter granted the place its own court and its own market day. || Una carta concedió al lugar tribunal propio y día de mercado. || the granting of the charter || la concesión de la carta
charter_lost court !young court|crown|lord|urban || The old privileges were revoked, and it took a long lawsuit to win back half of them. || Se revocaron los antiguos privilegios, y hizo falta un largo pleito para recuperar la mitad. || the lost privileges || la pérdida de los privilegios
tax_revolt court - || The people refused a new tax and threw the collector's ledgers into the mud. || La gente se negó a pagar un impuesto nuevo y tiró al barro los libros del recaudador. || the day of the ledgers || el día de los libros
ruler_visit court - || A ruler passed through, slept one night and left a debt that is still remembered. || Un soberano pasó por aquí, durmió una noche y dejó una deuda que aún se recuerda. || the royal night || la noche del soberano
council_born court council|republic|urban !young || The householders won the right to choose who would speak for them. || Los vecinos ganaron el derecho a elegir quién hablaría por ellos. || the first election || la primera elección
new_lord court noble|crown|lord|court|villa|fort || The lordship passed by marriage to people nobody here had ever seen. || El señorío pasó por matrimonio a unos a quienes aquí nadie había visto. || the change of lords || el cambio de señores
house_fall noble noble !young || The {family} family, which had held the best houses, lost everything in a single year. || La familia {family}, que tenía las mejores casas, lo perdió todo en un solo año. || the fall of the {family} family || la ruina de los {family}
house_rise noble trade|rich|noble || The {family} family bought its way into the gentry, and not everyone has forgiven it. || La familia {family} se compró un sitio entre la nobleza, y no todos se lo han perdonado. || the rise of the {family} family || el ascenso de los {family}
duel noble noble|court|war || Two heirs fought at dawn over a boundary, and both houses were lamed by it. || Dos herederos se batieron al alba por un lindero, y las dos casas quedaron marcadas. || the duel at dawn || el duelo del alba
guild_rise guild fac:guild|craft|urban !young || The craftsmen swore a common oath and from then on set their own prices. || Los artesanos hicieron un juramento común y desde entonces fijan sus precios. || the oath of the craftsmen || el juramento de los artesanos
guild_strike guild craft|urban|mine|port || The workshops shut for a month until the masters gave way. || Los talleres cerraron un mes hasta que los patronos cedieron. || the month of shut doors || el mes de las puertas cerradas
faction_founded guild fac:guild|fac:merchants|fac:order|fac:criminal|fac:smugglers || {fac} was formed in a back room by a handful of people with a shared grievance. || En una trastienda, un puñado de gente con un agravio común dio origen {a_fac}. || the oath in the back room || el juramento de la trastienda
great_fair market trade|plaza|crossroads|port || A great fair was held for the first time and drew traders from far away. || Se celebró por primera vez una gran feria que atrajo a tratantes de muy lejos. || the first great fair || la primera gran feria
market_moved market urban|plaza|trade !young || The market was moved to the other end of the place, and fortunes moved with it. || Se trasladó el mercado al otro extremo, y con él se mudaron las fortunas. || the moving of the market || el traslado del mercado
false_coin market trade|crime|urban || A batch of false coin passed through every purse before anyone noticed. || Una partida de moneda falsa pasó por todas las bolsas antes de que nadie lo notara. || the false coin || la moneda falsa
rich_caravan market crossroads|travel|desert|post || A caravan stayed the whole winter, and the place learned what silk and pepper cost. || Una caravana se quedó todo el invierno, y aquí se supo lo que costaban la seda y la pimienta. || the winter of the caravan || el invierno de la caravana
salt_rights market coast|trade|desert || The right to sell salt was won after a journey to plead for it. || Se consiguió el derecho a vender sal tras un largo viaje para pedirlo. || the salt right || el privilegio de la sal
new_mill water river|farm || A mill was built on the stream, and the first sack of flour was carried round the houses. || Se construyó un molino en el arroyo, y el primer saco de harina se paseó por las casas. || the first mill || el primer molino
new_well water desert|hot|plains !river || A deep well was sunk after three summers of carrying water from afar. || Se abrió un pozo hondo tras tres veranos acarreando agua desde lejos. || the digging of the well || la apertura del pozo
dry_years water desert|hot|farm|grass|plains || Three dry years emptied a third of the houses. || Tres años secos dejaron vacía una casa de cada tres. || the three dry years || los tres años secos
aqueduct water city|capital !young || Water was brought in along a stone channel that still runs. || Se trajo el agua por un canal de piedra que sigue corriendo. || the coming of the water || la llegada del agua
mine_collapse mine mine || A gallery fell with the day shift inside, and only some were dug out. || Una galería se hundió con el turno de día dentro, y solo a algunos se les pudo sacar. || the collapse || el derrumbe
rich_seam work mine || A new seam was struck, and strangers came faster than roofs could be raised. || Apareció una veta nueva, y llegaban forasteros más deprisa de lo que se ponían tejados. || the year of the rich seam || el año de la veta rica
mine_closed work mine !young || The old workings were sealed, with tools still inside. || Se tapiaron las galerías viejas, con herramientas todavía dentro. || the sealing of the workings || el cierre de las galerías
great_storm sea coast|port || A storm took a dozen boats in one evening. || Una tormenta se llevó una docena de barcas en una sola tarde. || the night of the lost boats || la noche de las barcas perdidas
new_quay harbour port|coast !young || A stone quay replaced the old timbers, and bigger ships began to call. || Un muelle de piedra sustituyó a las viejas tablas, y empezaron a atracar barcos mayores. || the building of the stone quay || la obra del muelle de piedra
lighthouse harbour coast|port || A light was set up on the point, fed by a tax on every catch. || Se puso un fanal en la punta, mantenido con un tributo sobre cada captura. || the lighting of the point || el primer fanal
stone_bridge bridge river !young || A stone bridge was finished after two that the water had taken. || Se terminó un puente de piedra después de dos que se llevó el agua. || the stone bridge || el puente de piedra
new_road road - || A better road was laid to the nearest market, and the young began to leave by it. || Se abrió un camino mejor hasta el mercado más cercano, y por él empezaron a irse los jóvenes. || the new road || el camino nuevo
road_moved road trade|travel|post|crossroads !young || The great road was moved, and two inns closed for want of custom. || Desviaron el camino principal, y dos posadas cerraron por falta de clientes. || the loss of the road || el desvío del camino
newcomers road - || Families from far off arrived in numbers, and their names are now as common as any. || Llegaron muchas familias de lejos, y sus apellidos son hoy tan corrientes como cualquiera. || the arrival of the newcomers || la llegada de las familias forasteras
exodus leaving - !young || A third of the households left in one spring for better land. || Una primavera se marchó un hogar de cada tres en busca de mejores tierras. || the great leaving || la gran marcha
lost_children loss forest|mountain|swamp|coast || Three children went missing in one night, and two came back. || Tres criaturas desaparecieron una noche, y volvieron dos. || the night of the search || la noche de la búsqueda
great_snow loss cold|mountain|tundra || Snow cut the place off until late spring, and roofs broke under it. || La nieve dejó el lugar aislado hasta bien entrada la primavera, y los tejados cedían bajo su peso. || the great snow || la gran nevada
landslip loss mountain|valley|mine || Half a hillside came down after the rains and buried the upper fields. || Media ladera se vino abajo tras las lluvias y sepultó los campos de arriba. || the fall of the hillside || el desprendimiento
quake loss - !young || The ground shook before dawn and left no chimney standing. || La tierra tembló antes del alba y no dejó una chimenea en pie. || the night of the quake || la noche del temblor
wind_storm loss plains|grass|coast|island || A wind like nothing before stripped the roofs from end to end. || Un viento como nunca se había visto arrancó los tejados de punta a punta. || the great wind || el gran viento
wolves loss forest|mountain|tundra|herd || A hungry winter brought wolves into the streets, and a hunt of a month followed. || Un invierno de hambre trajo lobos hasta las calles, y siguió una batida de un mes. || the winter of the wolves || el invierno de los lobos
locusts loss farm|desert|hot|plains || Locusts came in a cloud and left the fields bare in an afternoon. || La langosta llegó en nube y en una tarde dejó los campos pelados. || the locusts || la plaga de langosta
falling_star wonder - || A light fell from the sky into a field, and the stone is still pointed at. || Una luz cayó del cielo en un campo, y todavía se señala la piedra. || the fallen star || la estrella caída
dark_day wonder - || The sun went dark at noon, and many promises were made that day. || El sol se apagó a mediodía, y aquel día se hicieron muchas promesas. || the dark noon || el mediodía oscuro
great_beast wonder forest|mountain|swamp|coast || A beast larger than any known was killed, and its skull hung for years over a door. || Cayó una bestia mayor que ninguna conocida, y su cráneo colgó años sobre una puerta. || the killing of the beast || la caza de la bestia
great_wedding wonder - || Two rival families married their children, and the feast lasted five days. || Dos familias enfrentadas casaron a sus hijos, y el banquete duró cinco días. || the five-day wedding || la boda de los cinco días
school wonder urban|learning|temple|big !young || A school was opened with seven pupils and one borrowed book. || Se abrió una escuela con siete alumnos y un libro prestado. || the opening of the school || la apertura de la escuela
trial_famous court urban|post|fort|crime || A trial for poisoning drew crowds, and the verdict is disputed to this day. || Un juicio por envenenamiento llenó las calles, y la sentencia se discute hasta hoy. || the poisoning trial || el juicio del veneno
hanging_oak court rural|crime|post || A wrong man was hanged, and the truth came out within the month. || Ahorcaron a quien no era, y antes de un mes se supo la verdad. || the wrong hanging || la horca del inocente
smugglers_taken market port|border|fac:smugglers|crime || A cellar full of untaxed goods was found, and three respected people left in a hurry. || Apareció un sótano lleno de género sin tributar, y tres personas respetadas se marcharon con prisa. || the cellar affair || el asunto del sótano
grove_saved faith forest|grove|wood || The people stood among the old trees until the axes went home. || La gente se plantó entre los árboles viejos hasta que las hachas se volvieron a casa. || the standing among the trees || la defensa de los árboles
harvest_record wonder farm|valley|herd || A harvest came so heavy that barns had to be borrowed. || Vino una cosecha tan abundante que hubo que pedir graneros prestados. || the year of plenty || el año de la abundancia
ice_crossing wonder cold|tundra river|coast || The water froze so hard that carts crossed it until spring. || El agua se heló tanto que los carros la cruzaron hasta la primavera. || the year of the ice || el año del hielo
caravan_lost loss desert|travel || A caravan with many local people in it never arrived. || Una caravana en la que iba mucha gente del lugar nunca llegó. || the lost caravan || la caravana perdida
"""

# themes conditions || English || Spanish
MEMORIES = """
* fest || Every year at {feast}, somebody tells the story of {ref} to whoever will listen. || Cada año, en {feast}, alguien cuenta {ref} a quien quiera oírlo.
fire|flood|plague|famine|loss|war|sea|mine fest || At {feast} a candle is lit for those lost in {ref}. || En {feast} se enciende una vela por quienes se perdieron en {ref}.
market|water|bridge|court|faith|guild|harbour|work fest || Part of {feast} was added to mark {ref}, though the young have forgotten it. || Se añadió {a_feast} una parte para recordar {ref}, aunque los jóvenes ya no lo saben.
fire|plague|war|mine|sea|flood|siege - || A plain stone by the road bears the names of those who died in {ref}. || Una piedra sin adornos junto al camino lleva los nombres de quienes murieron en {ref}.
flood - || A notch cut in a doorpost shows how high the water came. || Una muesca en la jamba de una puerta marca hasta dónde llegó el agua.
fire - || The blackened beam from {ref} is still in use, and nobody will replace it. || La viga ennegrecida por {ref} sigue en su sitio, y nadie quiere cambiarla.
wall|siege walls || The stretch of wall tied to {ref} is called by the name of the woman who paid for it. || El tramo de muralla ligado {a_ref} lleva el nombre de la mujer que lo pagó.
* - || There is a song about {ref}; it has nine verses and only three are sung. || Hay una canción sobre {ref}: tiene nueve estrofas y solo se cantan tres.
* - || Parents still say "not since {ref}" when something is very bad. || Los padres todavía dicen «desde {ref} no se veía algo así» cuando algo va muy mal.
* - || The old people date everything from {ref}, as if the years before did not count. || Los viejos lo fechan todo a partir {de_ref}, como si los años de antes no contaran.
* - || Children play at {ref} in the street and quarrel over who must be the villain. || Los niños juegan en la calle {a_ref} y riñen por quién hace de malo.
* temple || The temple keeps the only written account of {ref}, and lends it to nobody. || El templo guarda el único relato escrito {de_ref}, y no lo presta a nadie.
* inn|trade|post || A painting of {ref} hangs in an alehouse, wrong in almost every detail. || En una taberna cuelga un cuadro {de_ref} equivocado en casi todo.
* big|urban || A street is named for {ref}, though most who live on it could not say why. || Una calle lleva el nombre {de_ref}, aunque casi ninguno de sus vecinos sabría decir por qué.
* - || Two families still disagree about who behaved well during {ref}. || Dos familias siguen sin ponerse de acuerdo sobre quién se portó bien durante {ref}.
* - || Nobody talks about {ref} in front of strangers. || {De_ref} no se habla delante de forasteros.
* - || A newcomer is told about {ref} before being told where the well is. || Al recién llegado se le cuenta {ref} antes de decirle dónde está el pozo.
* - || The date is scratched inside the door of the oldest alehouse, with {ref} under it. || La fecha está rayada por dentro de la puerta de la taberna más vieja, y debajo pone {ref}.
* temple|worship || Once a year the priest reads out what the temple wrote about {ref}, and the old ones correct him. || Una vez al año se lee en el templo lo que allí se escribió sobre {ref}, y los viejos corrigen al que lee.
* - || Those who tell of {ref} always begin by saying where their own grandmother was standing. || Quien cuenta algo sobre {ref} empieza siempre por decir dónde estaba su abuela.
* - || There is a board of names in the meeting room, and nobody can say for certain what it has to do with {ref}. || En la sala de reuniones hay una tabla con nombres, y nadie sabe decir con certeza qué tiene que ver con {ref}.
market|guild|court - || A dinner is given each year by those who profited from {ref}. || Quienes salieron ganando con {ref} siguen dando una cena cada año.
famine - || Bread is never thrown away here, and everyone will tell you why: {ref}. || Aquí no se tira el pan, y cualquiera dirá por qué: {ref}.
plague - || Doors are still marked with chalk on the anniversary of {ref}. || En el aniversario {de_ref} aún se marcan las puertas con tiza.
faith temple|worship || Offerings left in thanks after {ref} still cover one wall of the shrine. || Los exvotos que se dejaron tras {ref} todavía cubren una pared del santuario.
war|siege - || A rusty blade from {ref} hangs over more than one hearth, not always honestly come by. || Sobre más de un hogar cuelga un hierro oxidado {de_ref}, no siempre conseguido limpiamente.
"""

# A grudge against a neighbour town. conditions || English || Spanish
GRUDGES = """
- || People here have never forgiven {rival} for turning them away in a bad year. || Aquí nunca se le ha perdonado a {rival} que les cerrara las puertas en un año malo.
- || To call someone a friend of {rival} is still an insult. || Llamar a alguien amigo de {rival} sigue siendo un insulto.
- trade || They say that {rival} stole the market, and they say it on every market day. || Dicen que {rival} les robó el mercado, y lo repiten cada día de mercado.
- - || The saying goes that a promise from {rival} lasts until noon. || Aquí se dice que una promesa de {rival} dura hasta mediodía.
- - || No bride from {rival} is welcomed without a joke about the old quarrel. || A ninguna novia de {rival} se la recibe sin alguna broma sobre la vieja riña.
"""

# A grudge against a state of the other side of a war. conditions || English || Spanish
STATE_GRUDGES = """
- || The people have not forgiven {foe}, and a trader from there pays a little more for everything. || La gente no ha perdonado a {foe}, y el mercader que viene de allí lo paga todo un poco más caro.
- || "Worse than a soldier of {foe}" is what one says of a bad neighbour. || De un mal vecino se dice que es «peor que un soldado de {foe}».
- || Old women still spit when somebody names {foe}. || Las ancianas todavía escupen cuando alguien nombra a {foe}.
- || Few will admit to having kin in {foe}, though several do. || Pocos reconocen tener parientes en {foe}, aunque más de uno los tiene.
- || A song about {foe} is sung with words that change according to who is listening. || Hay una copla sobre {foe} cuya letra cambia según quién esté escuchando.
"""

# What really happened, for the game master. themes conditions || English || Spanish
TRUTHS = """
founding - || The founding tale leaves out that the ground already had owners, who were driven off. || El relato de la fundación calla que aquella tierra ya tenía dueños, a los que se echó.
founding - || The founder's name was chosen much later to flatter a family that paid for the telling. || El nombre de quien fundó el lugar se eligió mucho después, para halagar a una familia que pagó por el relato.
founding - || The first settlers were running from a crime, and one of their descendants has the proof. || Los primeros pobladores huían de un delito, y uno de sus descendientes tiene la prueba.
founding - || The place is older than anyone says; the foundations under the oldest house are of another people. || El lugar es más viejo de lo que se dice: los cimientos de la casa más antigua son de otra gente.
founding noble|court || The deed that grants the land is a later forgery, and a good one. || La escritura que concede la tierra es una falsificación posterior, y muy buena.
fire - || The fire was set on purpose to clear ground that someone then bought cheaply. || El fuego se prendió a propósito para despejar un solar que alguien compró después por nada.
flood - || Somebody opened the sluice that night to save their own fields. || Aquella noche alguien abrió la compuerta para salvar sus propios campos.
plague - || The sickness came in goods that a well-known family had been warned not to unload. || El mal llegó en un género que a una familia conocida le habían advertido que no descargara.
famine - || There was grain all along, held back in a cellar until the price was right. || Grano hubo todo el tiempo, guardado en un sótano hasta que subiera el precio.
war|siege - || The defence that is celebrated was in fact bought with silver passed over the wall at night. || La defensa que se celebra se compró en realidad con plata pasada de noche por encima del muro.
faith - || The wonder that drew the pilgrims was arranged by two people, one of whom is still remembered as holy. || El prodigio que atrajo a los peregrinos lo prepararon entre dos, y a una de esas personas aún se la tiene por santa.
court|noble - || The verdict had been agreed before the hearing began, and the paper that shows it survives. || La sentencia estaba pactada antes de la vista, y se conserva el papel que lo demuestra.
market|guild - || The oath came with a second, secret clause that still binds a few families. || El juramento llevaba una segunda cláusula secreta que todavía obliga a unas cuantas familias.
mine - || The overseer had been told the roof would not hold, and sent the shift down anyway. || Al capataz le habían avisado de que el techo no aguantaría, y aun así mandó bajar al turno.
wall - || Much of the money for the wall never reached the masons, and one stretch is rubble inside. || Buena parte del dinero de la muralla no llegó a los canteros, y hay un tramo que por dentro es puro cascote.
loss|wonder|water|bridge|road|sea - || One person saw what really happened, wrote it down and hid the page in a wall. || Hubo quien vio lo que pasó de verdad, lo escribió y escondió la hoja en un muro.
"""

# How a law of the history's theme points at it. conditions || English || Spanish
LAW_LINKS = """
- || It is said to date from {ref}. || Dicen que viene {de_ref}.
- || Nobody who remembers {ref} argues with it. || Quien recuerda {ref} no lo discute.
- || It was agreed after {ref}. || Se acordó después {de_ref}.
- || The rule is as old as the memory of {ref}. || La norma es tan vieja como el recuerdo {de_ref}.
"""
