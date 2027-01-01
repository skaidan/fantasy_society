"""Traits and stories of notable places, per family, as (English, Spanish) pairs.

A trait is what you notice on arriving; a story is what is told about the place. Both are
written about the place itself and never state anything about the settlement it stands in (its
size, wealth, water, walls, war, age, roads, other establishments or number of guards), and
they name people only by role, so any trait goes with any story of its family and any
settlement. Pair ``k`` says the same in both languages.
"""

from ..lore_blocks import pairs

# More traits and stories of the notable places.
#
# One block of lines a family and a pool, ``English || Spanish`` each, in the form that
# ``lore_blocks.pairs`` reads; ``places.traits`` appends them after its own lists.

TRAITS_8: dict[str, str] = {}

TRAITS_8["tavern"] = """
Bunches of hops hang over the bar, and the whole room smells of green bitterness. || Sobre la barra cuelgan racimos de lúpulo y toda la sala huele a amargor verde.
A drum under the bar is struck once at closing time, and the regulars obey it as if it were law. || Bajo la barra hay un tambor que suena una vez al cerrar, y los habituales lo obedecen como si fuera ley.
Fresh straw covers the floor every dawn, and the old straw is burned in the hearth with a pinch of salt. || Cada alba se extiende paja fresca por el suelo, y la vieja se quema en el hogar con un pellizco de sal.
A single tune is ever played on the fiddle, but it comes out differently every night. || En el violín suena una única melodía, pero cada noche es distinta.
The smoke from the chimney smells of cherrywood, which the keeper burns for the comfort of the regulars. || El humo de la chimenea huele a cerezo, que quien atiende quema para consuelo de los habituales.
A pot of mulled cider simmers all day by the fire, and the spices can be smelled before the door is opened. || Una olla de sidra con especias hierve todo el día junto al fuego, y se huele antes de abrir la puerta.
The floorboards sing a different note under each step, and the drinkers hum along without noticing. || Las tablas del suelo cantan una nota distinta a cada paso, y quienes beben tararean sin darse cuenta.
The hinges of the door have never been oiled, and the keeper says the squeal tells the cellar who has arrived. || Los goznes de la puerta nunca se han engrasado, y quien atiende dice que el chirrido avisa a la bodega de quién llega.
A faint smell of burnt sugar hangs over everything, because every drink ends with a spoonful set alight. || Un leve olor a azúcar quemado lo envuelve todo, porque cada bebida termina con una cucharada prendida en llamas.
Wind, hail and thunder are all announced by the shutters, each with its own rattle. || El viento, el granizo y el trueno los anuncian los postigos, cada uno con su propio traqueteo.
Tankards hang by the handle on rows of pegs, each carved with the face of a drinker long gone. || Las jarras cuelgan del asa en filas de clavijas, cada una tallada con el rostro de alguien que ya no viene.
A barrel serves as the table by the window, and the rings of a thousand cups are burned into its lid. || Un barril hace de mesa junto a la ventana, y en la tapa se han quemado los cercos de mil jarras.
The ceiling is so low that tall guests duck at one spot, and a smear of grease shows where heads have rubbed. || El techo es tan bajo que quien es alto se agacha en un punto, y una mancha de grasa muestra dónde han rozado las cabezas.
Wooden tokens, each stamped with a different animal, are handed out instead of receipts. || En vez de recibos se entregan fichas de madera, cada una sellada con un animal distinto.
From the top of a shelf, a stuffed owl glares, and nobody plays cards in its sight. || Desde lo alto de una estantería mira fija una lechuza disecada, y nadie juega a las cartas ante sus ojos.
Wet cloaks steam on a rail above the hearth, each with a tag of knotted string. || Las capas mojadas humean en una barra sobre el hogar, cada una con una etiqueta de cuerda anudada.
The bar top is cut from a single slab of oak, and the keeper reads its rings like a calendar. || La barra está hecha con una única losa de roble, y quien atiende lee sus anillos como un calendario.
A lantern of green glass hangs outside, and its sickly light is, the regulars swear, entirely on purpose. || Fuera cuelga un farol de cristal verde cuya luz enfermiza es, juran los habituales, totalmente a propósito.
The only window is round and glassless, closed at night by a shutter cut in the shape of a moon. || La única ventana es redonda y no tiene cristal; de noche se cierra con un postigo en forma de luna.
On the bar sits a jar of pickled eggs, and nobody has ever seen one bought or the jar emptied. || En la barra reposa un frasco de huevos en vinagre, y nadie ha visto nunca comprar uno ni vaciar el frasco.
By the door stands a jar of odd buttons, and anyone who lost one on the premises can reclaim it. || Junto a la puerta hay un tarro de botones sueltos, y quien haya perdido uno en el local puede recuperarlo.
Every toast is marked by a little brass gong that stands on the bar. || Cada brindis se marca con un gongo de latón que hay sobre la barra.
A barrel stands upright by the fire with a pair of boots on top, and no one will say whose they are. || Junto al fuego hay un barril de pie con un par de botas encima, y nadie quiere decir de quién son.
Logs are turned with a long iron hook, and only the keeper may touch it. || Los leños se mueven con un largo gancho de hierro, y solo quien atiende puede tocarlo.
Each barrel in the cellar has a name painted in white, and the keeper greets them aloud when tapping one. || Cada barril de la bodega lleva un nombre pintado en blanco, y quien atiende los saluda en voz alta al abrir uno.
Cheap tin plates hang from the walls, each one dented by a different thrown object. || De las paredes cuelgan platos de estaño baratos, cada uno abollado por un objeto distinto.
A framed tankard hangs above the door, and the regulars touch the rim for luck on the way out. || Sobre la puerta cuelga una jarra enmarcada, y los habituales tocan el borde para tener suerte al salir.
A bellows as tall as a barrel feeds the fire, and the keeper pumps it with a foot while pouring. || Un fuelle tan alto como un barril alimenta el fuego, y quien atiende lo acciona con un pie mientras sirve.
The shelves behind the bar hold bottles of every shape, and not one of them is for sale. || Las baldas tras la barra guardan botellas de todas las formas, y ninguna está a la venta.
A mounted antler holds the keys of the rooms upstairs, though nobody has ever seen a guest sleep there. || De una cornamenta colgada de la pared cuelgan las llaves de las habitaciones de arriba, aunque nadie ha visto dormir ahí a nadie.
Coins are tossed at a ring hung from the rafters, and whoever lands one drinks the next cup free. || Se lanzan monedas a una argolla que cuelga de las vigas, y quien acierta bebe gratis la siguiente jarra.
A bench is kept for whoever told the best lie that week, and it is fiercely contested. || Hay un banco reservado para quien haya contado la mejor mentira de la semana, y se disputa con ferocidad.
Chalk lines on the floor mark where each group may stand during a toast. || Unas líneas de tiza en el suelo marcan dónde puede ponerse cada grupo durante un brindis.
Anyone who forgets the reply to a toast buys the next round, and the replies change with the season. || Quien olvida la respuesta a un brindis paga la siguiente ronda, y las respuestas cambian con la estación.
Weapons go into a barrel by the door, and the barrel is always sorted by length. || Las armas se dejan en un barril junto a la puerta, y el barril siempre está ordenado por longitud.
The first drink of the evening is poured on the floor, with no explanation, and nobody asks for one. || La primera bebida de la noche se vierte en el suelo sin explicación, y nadie la pide.
A heavy chain across the doorway is lowered at sunset and raised at dawn, though it keeps nothing out. || Una cadena gruesa cruza la puerta, se baja al ponerse el sol y se sube al alba, aunque no deja fuera a nadie.
Hot stew is served in hollowed loaves, and the loaf is eaten last, with ceremony. || El guiso caliente se sirve en hogazas ahuecadas, y la hogaza se come al final, con ceremonia.
Stories are not told before dusk, and a hand-lettered sign says so in three languages. || No se cuentan historias antes del anochecer, y un cartel pintado a mano lo dice en tres lenguas.
Every cup is topped with a sprig of mint, and an order without it is taken as an insult to the house. || Cada jarra lleva una ramita de menta, y un pedido sin ella se toma como un insulto a la casa.
Hats are not allowed at the long table, and a basket of spares waits for those who forget. || En la mesa larga no se admiten sombreros, y una cesta de repuesto espera a quien lo olvide.
The beer comes at three temperatures, each marked by the colour of the mug. || La cerveza se sirve a tres temperaturas, cada una señalada por el color de la jarra.
Anyone who sings off key must finish the verse while standing on a stool. || Quien desafina tiene que acabar el verso subido a un taburete.
A boot is passed around at the end of the night, and whatever lands in it pays for the cleaning. || Al final de la noche se pasa una bota, y lo que cae dentro paga la limpieza.
Bread is broken by hand and never cut, and the knife on each table is only for show. || El pan se parte con la mano y nunca se corta, y el cuchillo de cada mesa es solo de adorno.
Newcomers are asked to name their favourite drink, and the answer decides which stool they are given. || A quien llega por primera vez le preguntan su bebida favorita, y la respuesta decide qué taburete le dan.
Closing is announced by lowering a lamp on a rope, and the room must be empty before the flame touches the floor. || El cierre se anuncia bajando una lámpara con una cuerda, y la sala debe estar vacía antes de que la llama toque el suelo.
Spilled drink is blessed, not mopped: the keeper says a word over it and only then fetches the rag. || La bebida derramada se bendice y no se friega: quien atiende le dice unas palabras y solo después trae el trapo.
At the same corner every evening, a weaver mends a single sock that never seems to be finished. || Cada tarde, en el mismo rincón, alguien que teje remienda un calcetín que nunca parece acabado.
A retired drover tells the same tale nightly, and each night it ends in a different place. || Alguien que antes conducía recuas cuenta cada noche el mismo cuento, y cada noche acaba en un sitio distinto.
A beekeeper always arrives with a jar of honey and trades it for a single mug, no more. || Alguien que cría abejas llega siempre con un tarro de miel y lo cambia por una jarra, ni una más.
A cooper sits near the cellar door and taps each barrel as it is carried past, shaking a head at some. || Alguien que hace toneles se sienta junto a la puerta de la bodega y golpea cada barril que pasa, y menea la cabeza ante algunos.
Two retired carters play an endless game of draughts on a board scarred with burns. || Dos personas que antaño llevaron carros juegan una interminable partida de damas en un tablero lleno de quemaduras.
A grey-haired fiddler plays for supper and never accepts a coin. || Alguien de pelo gris toca el violín a cambio de la cena y nunca acepta moneda.
A hooded stranger has taken the same corner for years, and the keeper has stopped asking who pays for it. || Alguien con capucha ocupa el mismo rincón desde hace años, y quien atiende ha dejado de preguntar quién lo paga.
A stonecutter comes every evening and measures the room with a knotted cord, then sighs and orders a drink. || Alguien que trabaja la piedra llega cada tarde, mide la sala con una cuerda anudada, suspira y pide una copa.
A dog with a limp collects a scrap from each table in turn, and the regulars rank themselves by how early it visits. || Un perro cojo recoge un resto de cada mesa por turno, y los habituales se ordenan según lo pronto que los visita.
A shepherd plays a reed pipe at dusk and expects the sheep to be paid for, too. || Alguien que pastorea toca un caramillo al anochecer y espera que también se pague por las ovejas.
A tinker with a bag of broken clocks mends one a night, and none of them ever keeps time. || Alguien que arregla calderos y lleva un saco de relojes rotos repara uno cada noche, y ninguno llega a dar bien la hora.
A glass-eyed regular wins at dice so often that the keeper keeps a separate pair for them. || Alguien de ojo de cristal gana tantas veces a los dados que quien atiende le reserva un par aparte.
The ale foam always settles into a small spiral, whatever the cup, and the regulars call it the house's blessing. || La espuma de la cerveza siempre forma una pequeña espiral, sea cual sea la jarra, y los habituales la llaman la bendición de la casa.
A trapdoor behind the bar is opened at midnight, and the keeper goes down with a plate of bread. || A medianoche se abre una trampilla tras la barra, y quien atiende baja con un plato de pan.
A draught from nowhere stirs the candles in a perfect circle whenever someone lies aloud. || Una corriente de aire sin origen mece las velas en círculo cada vez que alguien miente en voz alta.
Tankards left on the table at closing are always found refilled, but only with water. || Las jarras que quedan en la mesa al cerrar aparecen siempre rellenas, pero solo de agua.
A chair by the hearth is never occupied, and the cushion on it is renewed every season. || Una silla junto al hogar nunca está ocupada, y su cojín se renueva cada estación.
The fire changes colour when a visitor tells the truth, which the regulars find extremely inconvenient. || El fuego cambia de color cuando quien visita dice la verdad, y a los habituales les resulta sumamente incómodo.
One mug on the shelf is always warm, however long it has been since anyone used it. || Una jarra de la estantería está siempre tibia, por mucho que haga que nadie la usa.
Every evening at the same hour a moth lands on the keeper's shoulder, and service stops until it leaves. || Cada tarde a la misma hora una polilla se posa en el hombro de quien atiende, y el servicio se detiene hasta que se va.
"""

TRAITS_8["inn"] = """
Each room is named after a bird instead of numbered, and the names are painted on the doors in a hand that gets worse down the corridor. || Cada habitación lleva el nombre de un ave en vez de un número, pintado en la puerta con una letra que empeora a lo largo del pasillo.
Beds are hung from the ceiling on chains, and guests sway gently until they learn to sleep with it. || Las camas cuelgan del techo con cadenas, y quien se aloja se mece suavemente hasta que aprende a dormir así.
The mattresses are stuffed with dried lavender, and a faint purple haze rises when they are shaken out. || Los colchones están rellenos de lavanda seca, y al sacudirlos se levanta una neblina violeta.
Every blanket is a different patchwork, and guests are asked to leave a patch of their own cloak when they go. || Cada manta es un retal distinto, y a quien se aloja le piden que deje un trozo de su capa al marcharse.
A single enormous bed fills the largest room, and the innkeeper insists it has never once been empty. || Una cama inmensa llena la habitación mayor, y quien lleva la posada insiste en que nunca ha estado vacía.
The pillows are hard as bread loaves, and each comes with a small card apologising for it. || Las almohadas son duras como hogazas, y cada una trae una tarjetita que se disculpa por ello.
The top floor is reached by a ladder that is pulled up at night, and guests are given a bell to be let down again. || Al piso de arriba se sube por una escalera de mano que se retira por la noche, y se da una campanilla para que la bajen de nuevo.
Mirrors in the rooms are all covered with a cloth, and guests are asked not to lift it until dawn. || Los espejos de las habitaciones están cubiertos con un paño, y se pide a quien se aloja que no lo levante hasta el alba.
A warm brick wrapped in flannel is slipped into every bed at dusk, and nobody has ever seen who does it. || Al anochecer se mete en cada cama un ladrillo caliente envuelto en franela, y nadie ha visto nunca quién lo hace.
The washbasins are set into the wall, and the water is poured from above through a hole by someone unseen. || Los lavabos están empotrados en la pared, y alguien a quien nadie ve vierte el agua desde arriba por un agujero.
The room at the front has a window that opens on nothing, only a brick wall, but guests claim to sleep better for it. || La habitación de la fachada tiene una ventana que da a un muro de ladrillo, pero quien duerme allí asegura descansar mejor.
Each door has two latches, one for the guest and one for the night, and the second is never to be used. || Cada puerta tiene dos cerrojos, uno para quien se aloja y otro para la noche, y el segundo no debe usarse nunca.
A huge copper kettle is always on the boil in the common room, and anyone may help themselves. || En la sala común hay siempre una enorme tetera de cobre hirviendo, y cualquiera puede servirse.
Porridge is served at dawn in wooden bowls that have names burned into the rim, and each guest is handed one at random. || Las gachas se sirven al alba en cuencos de madera con un nombre quemado en el borde, y a cada huésped le toca uno al azar.
The common room has a fireplace at each end, and the two groups that sit by them are not expected to speak. || La sala común tiene una chimenea en cada extremo, y a quienes se sientan junto a ellas no se les pide que hablen entre sí.
The breakfast table is set with a place too many, and the extra bowl is cleared untouched. || A la mesa del desayuno se pone un cubierto de más, y el cuenco sobrante se retira intacto.
A chalkboard in the hall lists the day's guests by the colour of their cloaks, and a few add jokes. || Una pizarra del vestíbulo enumera a los huéspedes del día según el color de su capa, y algunos añaden bromas.
Supper is served on one long board, and a guest who arrives late is fed from whatever the others left. || La cena se sirve en una única tabla larga, y quien llega tarde come de lo que dejaron los demás.
Smoked fish hangs from hooks above the stairs, and the whole upper floor smells faintly of campfire. || De unos ganchos sobre la escalera cuelga pescado ahumado, y todo el piso de arriba huele levemente a hoguera.
A cider press stands in the corner of the common room, and each guest is asked to take one turn at the lever. || En un rincón de la sala común hay una prensa de sidra, y a cada huésped se le pide que dé una vuelta a la palanca.
The kitchen door is half a door, with the upper half always open so the cook's voice can reach the whole hall. || La puerta de la cocina es media puerta, con la mitad de arriba siempre abierta para que la voz de quien cocina llegue a todo el salón.
Salted butter is churned in the cellar every morning, and the thud of the churn is the inn's alarm clock. || Cada mañana se bate mantequilla salada en la bodega, y el golpeteo de la mantequera es el despertador de la posada.
Travellers are asked to say where they are going, never where they have been, and the answer is chalked by the door. || A quien llega se le pregunta adónde va, nunca de dónde viene, y la respuesta se escribe con tiza junto a la puerta.
Guests sign the ledger with a drawing instead of a name, and the innkeeper claims to remember every one. || Quien se aloja firma el libro con un dibujo en vez de un nombre, y quien lleva la posada asegura recordarlos todos.
Boots are sniffed at the door by an old hound, which decides whether the wearer may pass. || Un viejo sabueso olfatea las botas en la puerta y decide si quien las lleva puede pasar.
No guest may refuse a second helping, and a refused bowl is taken as a sign of illness and treated accordingly. || Ningún huésped puede rechazar un segundo plato, y un cuenco rechazado se toma por síntoma de enfermedad y se trata como tal.
A candle stub is handed to each guest, and the length of what remains in the morning is noted in the ledger. || A cada huésped se le entrega un cabo de vela, y por la mañana se anota en el libro cuánto queda.
Swords may be worn in the common room only if their sheaths are tied with a ribbon, and ribbons are provided. || En la sala común solo se pueden llevar espadas si las vainas están atadas con una cinta, y la casa las proporciona.
Everyone must pay for the night in advance, but any who leave before dawn are refunded in full, no questions asked. || Todo el mundo paga la noche por adelantado, pero quien se marcha antes del alba recibe el dinero íntegro, sin preguntas.
Shouting is permitted only in the cellar, where a barrel with a lid is set aside for the purpose. || Solo se puede gritar en la bodega, donde hay un barril con tapa reservado para ello.
The hearth is never allowed to be lit twice in a day with the same flame: the innkeeper snuffs and relights it with a fresh taper at noon. || El hogar nunca se enciende dos veces al día con la misma llama: al mediodía quien lleva la posada la apaga y la vuelve a prender con una candela nueva.
Muddy boots are left in a trough of straw by the door, and the innkeeper reads the straw the next morning to know who has been where. || Las botas embarradas se dejan en un cajón de paja junto a la puerta, y quien lleva la posada examina la paja por la mañana para saber quién ha estado dónde.
Guests are woken by a different song every day, sung by someone in the yard whose face nobody knows. || A los huéspedes los despierta cada día una canción distinta, que canta en el patio alguien cuya cara nadie conoce.
At supper a seat is left empty on purpose, and the first guest to speak of it is given a cup of wine. || En la cena se deja un asiento vacío a propósito, y quien primero lo menciona recibe una copa de vino.
The stairs are so steep that a rope has been strung from the top for guests to hold, and it is polished by hands. || La escalera es tan empinada que de lo alto cuelga una cuerda a la que agarrarse, pulida por las manos.
The roof beams are carved with initials left by long-gone guests, and the oldest are worn almost smooth. || Las vigas del techo llevan grabadas las iniciales de huéspedes de otros tiempos, y las más antiguas están casi lisas.
A weathervane shaped like a sleeping cat tops the roof, and it points toward whichever direction the wind is not coming from. || Una veleta con forma de gato dormido remata el tejado y señala siempre a la dirección de la que no viene el viento.
The courtyard is paved with stones from many places, and guests are invited to add a pebble of their own. || El patio está empedrado con piedras de muchos lugares, y se invita a quien se aloja a añadir un guijarro propio.
A narrow hatch in the common-room floor leads, the innkeeper says, to a cellar that nobody has ever fully explored. || Una trampilla estrecha en el suelo de la sala común lleva, según quien lleva la posada, a una bodega que nadie ha explorado del todo.
The inn is built around a huge old tree, and its branches pass through the roof of two rooms. || La posada está construida en torno a un árbol enorme, y sus ramas atraviesan el tejado de dos habitaciones.
A brass ring is set into the lintel of every door, and guests are told it is there to keep luck from leaving. || En el dintel de cada puerta hay una argolla de latón, y se dice a los huéspedes que está para que la suerte no se vaya.
All the windows face east, and the common room fills with golden light at dawn whether anyone is up or not. || Todas las ventanas dan al este, y la sala común se llena de luz dorada al amanecer, haya alguien despierto o no.
The roof is covered in moss so thick that sparrows nest in it, and their chatter is part of every morning. || El tejado está cubierto de un musgo tan espeso que anidan gorriones en él, y su parloteo forma parte de cada mañana.
A bell tower the size of a chimney rises above the porch, and its bell is rung only when someone arrives in the dark. || Sobre el porche se alza una torrecilla del tamaño de una chimenea, y su campana solo suena cuando alguien llega a oscuras.
Flagstones in the hallway are worn into a winding path by countless feet, and guests find themselves following it. || Las losas del pasillo están gastadas en un sendero sinuoso por incontables pasos, y quien entra se descubre siguiéndolo.
A pedlar rents the same room every season and leaves it exactly as it was found, down to the dust. || Quien vende de puerta en puerta alquila la misma habitación cada temporada y la deja exactamente como la encontró, hasta el polvo.
A silent guest has taken a corner of the common room for months and pays for each meal with a single, perfect pearl. || Un huésped silencioso ocupa desde hace meses un rincón de la sala común y paga cada comida con una perla perfecta.
A guest who never shows their face wears a veil at table and has been known to dictate letters through the keyhole. || Quien se aloja con un velo nunca enseña la cara a la mesa y dicta cartas a través del ojo de la cerradura.
A caged raven in the common room recites the names of guests who have stayed before, and gets them mostly right. || Un cuervo enjaulado en la sala común recita los nombres de los huéspedes que estuvieron antes, y acierta casi siempre.
A woodcutter sleeps by the door on a bench and refuses any bed, though always pays for one. || Alguien que corta leña duerme en un banco junto a la puerta y rechaza cualquier cama, aunque paga siempre una.
A travelling healer keeps a room all year, and the corridor shelves are full of unlabelled jars. || Alguien que sana a quienes viajan conserva una habitación todo el año, y las baldas del pasillo están llenas de frascos sin etiqueta.
Someone who once led caravans tells tales of far-off lands to guests who never left home, and nobody has the heart to correct the maps. || Alguien que dirigió caravanas cuenta historias de tierras lejanas a huéspedes que nunca salieron de casa, y a nadie le da por corregirle los mapas.
A trio on a pilgrimage always asks for the room with the best view of the sunset and never looks out of the window. || Tres personas en peregrinación piden siempre la habitación con mejor vista al ocaso y nunca miran por la ventana.
A cook with a thick accent sings in the kitchen, and the guests have long since stopped asking what the words mean. || Alguien con un acento marcado canta en la cocina, y los huéspedes han dejado de preguntar qué significa la letra.
Cats of every colour doze on the beds in the empty rooms, and a guest is expected to ask politely before moving one. || Gatos de todos los colores dormitan en las camas de las habitaciones vacías, y quien llega debe pedir permiso con cortesía antes de mover a uno.
A small shrine to the god of travellers stands by the front door, and each guest is expected to touch it on arrival. || Junto a la puerta principal hay un pequeño altar a la divinidad de quienes viajan, y cada huésped debe tocarlo al llegar.
A clock in the hall keeps its own time and is always seven minutes fast, and the innkeeper insists this is intentional. || Un reloj del vestíbulo lleva su propia hora y adelanta siempre siete minutos, y quien lleva la posada asegura que es a propósito.
The best chair in the common room is left empty each evening and given to whoever has travelled farthest. || La mejor silla de la sala común se deja vacía cada tarde y se cede a quien haya viajado más lejos.
The scent of fresh-baked bread drifts through the house at the same hour every night, though no oven is lit. || El olor a pan recién horneado recorre la casa a la misma hora cada noche, aunque ningún horno esté encendido.
Hot water for baths is carried up in buckets with the name of the guest chalked on each, and nobody has ever mixed them. || El agua caliente para el baño se sube en cubos con el nombre de cada huésped escrito con tiza, y nunca se ha confundido ninguno.
The wine cellar is entered through a wardrobe in the corridor, and guests are told to knock first. || A la bodega de vinos se entra por un armario del pasillo, y se advierte a los huéspedes que llamen antes.
A silver spoon is placed on each tray, and the guest who returns it unwashed is said to have bad luck for a day. || En cada bandeja se pone una cuchara de plata, y se dice que quien la devuelve sin lavar tendrá mala suerte un día.
A bell with no clapper hangs over the bar, and its silence is said to calm the room. || Una campana sin badajo cuelga sobre la barra, y se dice que su silencio calma la sala.
The innkeeper remembers every guest's name for exactly a year and a day, then claims to have forgotten them. || Quien lleva la posada recuerda el nombre de cada huésped exactamente un año y un día, y después afirma haberlo olvidado.
Windows open by themselves at dusk, and the house airs for an hour with every shutter creaking. || Al anochecer las ventanas se abren por sí mismas, y la casa se ventila una hora con todos los postigos crujiendo.
"""

TRAITS_8["smith"] = """
The ring of the hammer changes pitch as the metal cools, and passers-by can tell when a piece is nearly done. || El tañido del martillo cambia de tono a medida que el metal se enfría, y quien pasa sabe cuándo una pieza está casi lista.
The air smells of hot iron and burnt hair, because horse hooves are trimmed at the door. || El aire huele a hierro candente y a pelo quemado, porque los cascos de los caballos se recortan en la puerta.
A fan of sparks rises each time the bellows sighs, and the sparrows on the roof have learned not to be startled. || Un abanico de chispas sube cada vez que suspira el fuelle, y los gorriones del tejado han aprendido a no asustarse.
Heat shimmers in the doorway even on cold days, and the doorstep is always dry. || El calor ondula en la puerta incluso los días fríos, y el umbral siempre está seco.
A low red glow fills the room at all hours, and the smith works without a lamp. || Un resplandor rojizo llena la sala a todas horas, y quien forja trabaja sin lámpara.
The quench trough hisses like a snake, and the cat sleeping beside it does not stir. || La artesa del agua sisea como una serpiente, y el gato que duerme a su lado no se inmuta.
Three different hammers sing from the forge, and the smith can tell which by the key of the ring. || Tres martillos distintos cantan en la fragua, y quien forja sabe cuál es por el tono del golpe.
The smell of oiled leather and wet slate hangs in the dark corners, where the bellows sleeps under its hood. || En los rincones oscuros flota un olor a cuero engrasado y a pizarra mojada, donde el fuelle duerme bajo su caperuza.
The door is never shut, and a column of smoke leans out of it like someone resting on a doorpost. || La puerta nunca se cierra, y una columna de humo se apoya en ella como quien descansa en un quicio.
Tongs of every length hang in a row by size, and the shortest is no bigger than a spoon. || Tenazas de todos los largos cuelgan en fila por tamaños, y la más corta no es mayor que una cuchara.
A dented breastplate hangs over the door, and the smith says it is the only piece ever returned for a refund. || Un peto abollado cuelga sobre la puerta, y quien forja dice que es la única pieza que se devolvió pidiendo el dinero.
An anvil with a crack down the middle stands in the corner, still used for the one task nobody else would trust it with. || En el rincón hay un yunque con una grieta en el centro, que aún se usa para la única tarea que nadie más le confiaría.
Rows of half-finished horseshoes line the shelves, each waiting for a hoof that has not yet arrived. || Hileras de herraduras a medio hacer llenan las estanterías, cada una esperando un casco que aún no ha llegado.
A bucket of rusty nails stands by the entrance, and anyone may take one for luck. || Junto a la entrada hay un cubo de clavos oxidados, y cualquiera puede llevarse uno de suerte.
A grindstone as tall as a person is turned by a pedal, and the whine of it sets the dogs howling. || Una muela de afilar tan alta como una persona gira con un pedal, y su chirrido hace aullar a los perros.
A chart of iron colours, from straw-yellow to blue, hangs by the forge, with notes in a cramped hand. || Junto a la fragua cuelga una tabla de los colores del hierro, del amarillo pajizo al azul, con notas escritas en letra apretada.
An old leather apron hangs on a hook and is never worn, because it is said to belong to the forge. || Un viejo delantal de cuero cuelga de un gancho y nunca se usa, porque se dice que pertenece a la fragua.
A magnet the size of a fist sits on the windowsill, and pins and nails cling to it like moths. || Un imán del tamaño de un puño reposa en el alféizar, y alfileres y clavos se le pegan como polillas.
A rack of finished knives gleams along one wall, each wrapped in cloth of a different colour. || Un estante de cuchillos acabados reluce a lo largo de una pared, cada uno envuelto en una tela de distinto color.
The workbench is scarred with burns, each one with a date scratched beside it. || El banco de trabajo está lleno de quemaduras, cada una con una fecha rayada al lado.
A cart wheel without a rim leans against the wall, and the smith has promised to fix it for a decade. || Una rueda de carro sin llanta está apoyada en la pared, y quien forja lleva diez años prometiendo arreglarla.
A bell with no tongue hangs from the beam; it is struck with a hammer to announce that a job is done. || Una campana sin badajo cuelga de la viga; se golpea con un martillo para anunciar que un trabajo está terminado.
Mounds of cold slag, glassy and green, are heaped outside and carted away by anyone who wants them. || Fuera se amontonan escorias frías, vidriosas y verdes, que se lleva quien las quiera.
Customers wait outside until the smith nods, and nobody crosses the threshold before. || Los clientes esperan fuera hasta que quien forja asiente, y nadie cruza el umbral antes.
Every sword is tested by cutting a hanging rope, and the stump of rope on the beam has a hundred frayed ends. || Cada espada se prueba cortando una cuerda colgada, y el cabo que queda en la viga tiene cien extremos deshilachados.
Orders are marked with a nail driven into a board, one per job, and the board is nearly all nails. || Los encargos se marcan con un clavo hincado en un tablón, uno por trabajo, y el tablón es casi todo clavos.
A rule is painted over the door: no one touches an iron that is still glowing, and no one asks why it glows. || Sobre la puerta hay una norma pintada: nadie toca un hierro todavía al rojo, y nadie pregunta por qué brilla.
The smith never works on the first day of the week and spends it polishing the same single bar. || Quien forja nunca trabaja el primer día de la semana y lo dedica a pulir siempre la misma barra.
Each finished piece is passed through the smoke of a pine twig before being handed over. || Cada pieza acabada se pasa por el humo de una ramita de pino antes de entregarla.
Prices are scratched in chalk on the anvil's face, and the numbers rise whenever the smith is in a bad mood. || Los precios se escriben con tiza en la cara del yunque, y las cifras suben cuando quien forja está de mal humor.
Visitors are asked to leave their rings and charms in a dish by the door, and the dish is always full. || A quien visita se le pide que deje anillos y amuletos en un plato junto a la puerta, y el plato siempre está lleno.
Every customer is asked to strike the work once, with a hammer too heavy for most. || A cada cliente se le pide que dé un golpe a la pieza con un martillo demasiado pesado para casi todos.
Broken tools are never thrown away: they hang from the rafters as a lesson, each with a story tag. || Las herramientas rotas no se tiran nunca: cuelgan de las vigas como lección, cada una con una etiqueta que cuenta su historia.
The forge is lit at the same hour every morning by the same match, struck against the same stone. || La fragua se enciende cada mañana a la misma hora con la misma cerilla, frotada contra la misma piedra.
A blessing is murmured over every blade before it leaves, and every blade is guaranteed against a particular kind of rust. || Sobre cada hoja se murmura una bendición antes de entregarla, y todas están garantizadas contra un tipo concreto de óxido.
The smith whistles through gritted teeth and stops if anyone mentions the price of coal. || Quien forja silba entre dientes y para si alguien menciona el precio del carbón.
Farmers queue patiently at the door with plough-shares, and the smith greets each plough by name. || Quienes labran la tierra hacen cola con las rejas del arado, y quien forja saluda a cada reja por su nombre.
A carter drops in daily to argue about axle grease, and the argument has been going for years. || Alguien que lleva carros pasa a diario a discutir sobre la grasa de los ejes, y la discusión dura ya años.
A cobbler sits on an upturned bucket and gossips with the smith, both of them working without looking up. || Alguien que arregla zapatos se sienta en un cubo vuelto y charla con quien forja, ambos trabajando sin levantar la vista.
Someone who once served in arms sits on a stool in the sun and runs a thumb along each blade, nodding or frowning. || Alguien que sirvió con las armas se sienta en un taburete al sol y pasa el pulgar por cada hoja, asintiendo o frunciendo el ceño.
A pedlar's mule stands patiently in the yard, and the smith slips it a carrot every time. || La mula de quien vende de puerta en puerta espera con paciencia en el patio, y quien forja le da una zanahoria cada vez.
Two young ones loiter at the door, waiting for the shower of sparks that always comes. || Dos criaturas rondan la puerta, esperando la lluvia de chispas que siempre llega.
The smith's hands are scarred and the nails black, and the shop's best swords are rumoured to be made without them looking. || Las manos de quien forja están llenas de cicatrices y tienen las uñas negras, y se rumorea que las mejores espadas del taller se hacen sin mirarlas.
A fiddler sometimes plays by the door while the smith hammers, and the two set their pace to each other. || A veces alguien toca el violín junto a la puerta mientras quien forja martillea, y cada uno adapta su ritmo al del otro.
A hawk sits on the roof ridge and flies off at the first blow of the hammer each morning. || Un halcón se posa en la cumbrera y echa a volar al primer martillazo de cada mañana.
Each piece is stamped with a tiny crow, and customers swear the crow turns to watch them leave. || Cada pieza lleva sellado un cuervo diminuto, y los clientes juran que el cuervo gira la cabeza para verlos marchar.
A horseshoe is hung with the open end up on the door, and the smith swears it has never needed to be repaired. || Una herradura cuelga en la puerta con los extremos hacia arriba, y quien forja jura que nunca ha necesitado un arreglo.
The metal sings softly when it is plunged into the trough, a note different for every kind of steel. || El metal canta suavemente al hundirse en la artesa, una nota distinta para cada tipo de acero.
The quench water is changed only once a year, on the longest day, and the old water is poured on the roots of the oak. || El agua de la artesa se cambia solo una vez al año, el día más largo, y la vieja se vierte en las raíces del roble.
A sliver of meteoric iron is kept in a wooden box, and the smith brings it out only for the most special orders. || Una esquirla de hierro caído del cielo se guarda en una caja de madera, y quien forja la saca solo para los encargos más especiales.
Blades come out of the forge faintly blue, and customers are warned not to touch them until the colour fades. || Las hojas salen de la fragua con un leve tono azul, y se advierte a los clientes que no las toquen hasta que se apague.
The anvil rings on its own once a day, at noon, and the smith lets it. || El yunque suena solo una vez al día, a mediodía, y quien forja lo deja.
A faint hum comes from the largest hammer when no one touches it, and the smith will not store it in the shop at night. || Del martillo mayor sale un zumbido leve cuando nadie lo toca, y quien forja no lo deja en el taller por la noche.
Sparks drift to the ceiling and do not fall, and the beams above the forge are studded with tiny black points. || Las chispas flotan hasta el techo y no caen, y las vigas sobre la fragua están salpicadas de diminutos puntos negros.
A knife left overnight on the sill is found with a different edge by morning, and the smith will say only that it was improved. || Un cuchillo dejado en el alféizar por la noche aparece al alba con otro filo, y quien forja solo dice que lo han mejorado.
Coals are sorted into three heaps by the colour of their flame, and nobody mixes them. || Los carbones se reparten en tres montones según el color de su llama, y nadie los mezcla.
A row of tiny anvils, no bigger than a thumb, sits on the windowsill, each made as practice by a different hand. || En el alféizar hay una hilera de yunques diminutos, del tamaño de un pulgar, cada uno hecho como práctica por una mano distinta.
Names of dead hammers are scratched into the handle of the oldest one, so that it carries them all. || En el mango del martillo más viejo están rayados los nombres de martillos muertos, de modo que los lleva todos.
Chain links hang from the rafters in loops, and visitors are dared to count them before the smith says stop. || De las vigas cuelgan eslabones en lazos, y se reta a quien visita a contarlos antes de que quien forja diga basta.
The walls are black to the height of a hand, and above that line they are as white as the day they were limed. || Las paredes están negras hasta la altura de una mano, y por encima de esa línea son tan blancas como el día en que las encalaron.
Odd keys of every size are strung on a ring at the door, none of which has ever opened a lock in the house. || De una argolla en la puerta cuelgan llaves de todos los tamaños, y ninguna ha abierto nunca una cerradura de la casa.
A saw blade is bent into the shape of a smile above the door, and it is said to be there on purpose. || Sobre la puerta hay una hoja de sierra doblada en forma de sonrisa, y se dice que está así a propósito.
A fine layer of iron dust coats everything, and every visitor leaves with a faint rust-coloured outline of their hand on the doorpost. || Una fina capa de limaduras de hierro lo cubre todo, y cada visitante deja en el quicio un leve contorno de su mano color óxido.
A basket of ruined horseshoes is sold by weight as luck-charms, and the smith refuses to say what is lucky about them. || Una cesta de herraduras estropeadas se vende por peso como amuletos de suerte, y quien forja se niega a decir qué tienen de afortunadas.
Candle ends stuck on a ledge light the dark corners, because the smith distrusts anything brighter than the fire. || Cabos de vela pegados en una repisa alumbran los rincones oscuros, porque quien forja desconfía de cualquier luz más viva que el fuego.
Sunlight enters through one round hole in the roof at noon and lands exactly on the anvil. || A mediodía la luz del sol entra por un agujero redondo en el techo y cae exactamente sobre el yunque.
"""

TRAITS_8["healer"] = """
The air tastes of mint and boiled willow bark, and visitors are said to feel better before they have said a word. || El aire sabe a menta y a corteza de sauce hervida, y se dice que quien llega se siente mejor antes de abrir la boca.
A kettle always murmurs on the stove, and the keeper refills it with a different herb each hour. || Una tetera murmura siempre sobre la estufa, y quien atiende la rellena cada hora con una hierba distinta.
Wind chimes of small bones and glass hang in the doorway, and their note changes when someone is feverish. || En la puerta cuelgan campanillas de huesecillos y vidrio, y su nota cambia cuando alguien tiene fiebre.
Dried flowers rustle in bundles overhead, and the whole house smells of summer even on the coldest day. || Sobre las cabezas crujen manojos de flores secas, y toda la casa huele a verano incluso el día más frío.
A low hum comes from the back room, where something is always being ground in a mortar. || De la trastienda sale un zumbido grave, donde siempre se está moliendo algo en un mortero.
The floor is strewn with fresh rushes, and a trace of rosemary rises with each footstep. || El suelo está cubierto de juncos frescos, y a cada paso sube un rastro de romero.
A faint smell of vinegar clings to every cloth, and the bandages are rolled in tight, even coils. || Un leve olor a vinagre se pega a cada paño, y las vendas están enrolladas en espirales prietas y regulares.
Candles of beeswax are burned all day, because the keeper says the smoke of tallow is bad for the lungs. || Se queman velas de cera todo el día, porque quien atiende dice que el humo del sebo es malo para los pulmones.
A cool draught comes from the cellar door, carrying the smell of damp stone and drying mushrooms. || Una corriente fresca sale de la puerta de la bodega, trayendo olor a piedra húmeda y a setas secándose.
Honey and ginger simmer in a copper pot by the door, and a small cup is pressed on every newcomer. || Miel y jengibre hierven en una olla de cobre junto a la puerta, y a cada recién llegado se le pone una tacita en la mano.
Hundreds of tiny drawers line the back wall, each marked with a symbol that only the keeper can read. || Cientos de cajoncitos cubren la pared del fondo, cada uno marcado con un símbolo que solo quien atiende sabe leer.
A skeleton of a bird hangs from the ceiling, and the keeper uses it to explain where the pain is. || Del techo cuelga el esqueleto de un ave, y quien atiende lo usa para explicar dónde está el dolor.
Glass jars of leeches line a shelf in the window, and the more restless ones are said to predict the weather. || Frascos de cristal con sanguijuelas llenan una balda de la ventana, y se dice que las más inquietas anuncian el tiempo.
A long table is scrubbed raw every morning with sand, and nothing is ever put on it that has not been boiled. || Una mesa larga se frota hasta el hueso con arena cada mañana, y nada se pone en ella que no haya sido hervido.
A dressed mannequin in the corner is used to show where to bind a sprain, and visitors are dared to say hello to it. || Un maniquí vestido en un rincón sirve para mostrar dónde vendar un esguince, y se reta a quien visita a saludarlo.
A row of cups with cracked rims waits by the door, and no one is allowed to drink from the same one twice. || Una hilera de tazas con el borde saltado espera junto a la puerta, y nadie puede beber dos veces de la misma.
A small scale for weighing powders sits under a glass bell, and the keeper's hand never trembles over it. || Una pequeña balanza para pesar polvos reposa bajo una campana de cristal, y la mano de quien atiende nunca tiembla sobre ella.
A wall of pressed leaves hangs behind glass, each labelled with a place and a date in a slanting hand. || Una pared de hojas prensadas cuelga tras un cristal, cada una con un lugar y una fecha escritos en letra inclinada.
Patients lie on cots with hand-embroidered pillows, and every pillow is stitched with a different flower. || Quienes reposan lo hacen en catres con almohadas bordadas a mano, y cada almohada lleva una flor distinta.
An old sundial on the sill measures the hour of each dose, and the shadows are marked with tiny notches. || Un viejo reloj de sol en el alféizar mide la hora de cada dosis, y las sombras están marcadas con muescas diminutas.
A large book, opened on a lectern, lists every remedy the house has tried and has "failed" written in red beside the ones that did not work. || Un libro grande abierto en un atril enumera cada remedio que ha probado la casa y lleva escrito «fallido» en rojo junto a los que no funcionaron.
Every patient is asked to name three things that make them laugh, and the keeper writes the answers on a slate. || A cada paciente se le pide que nombre tres cosas que le hacen reír, y quien atiende anota las respuestas en una pizarra.
Remedies are always handed over with a spoon of honey, said to make the medicine and the news go down. || Los remedios se entregan siempre con una cucharada de miel, que según dicen ayuda a tragar la medicina y las noticias.
Payment may be made in song, and a few regulars sing for a month instead of paying. || Se puede pagar con una canción, y unos cuantos habituales cantan durante un mes en lugar de pagar.
The keeper never says "you will be fine," only "let us see," and people trust that more. || Quien atiende nunca dice «te pondrás bien», solo «veamos», y la gente confía más en eso.
Visitors must wash their hands in a basin of herb-water before crossing the second doorway. || Quien visita debe lavarse las manos en una jofaina de agua con hierbas antes de cruzar la segunda puerta.
Shoes are left outside, and cloth slippers are lent, a custom the keeper claims is the best remedy for impatience. || Los zapatos se dejan fuera y se prestan zapatillas de tela, una costumbre que quien atiende asegura que es el mejor remedio para la impaciencia.
Anyone who sneezes three times in a row is given a sprig of thyme and told to hold it under their tongue. || A quien estornuda tres veces seguidas se le da una ramita de tomillo y se le dice que la sostenga bajo la lengua.
Herbs picked at dawn are placed on a special tray and not touched until the sun reaches the window. || Las hierbas cogidas al alba se ponen en una bandeja especial y no se tocan hasta que el sol llega a la ventana.
No bad news is told on an empty stomach, and a plate of bread is set down before every diagnosis. || Ninguna mala noticia se da con el estómago vacío, y se pone un plato de pan antes de cada diagnóstico.
The keeper insists that every patient walk out of the door, even if they must be carried to it. || Quien atiende exige que cada paciente salga por su propio pie, aunque haya que llevarlo hasta la puerta.
Silence is observed from dusk to dawn in the sickroom, broken only by a clock that the keeper has muffled with felt. || En la sala de enfermos se guarda silencio del anochecer al alba, solo roto por un reloj que quien atiende ha amortiguado con fieltro.
A beekeeper brings a fresh comb of honey each week and trades it for a poultice, with a haggling that has become a ritual. || Quien cría abejas trae cada semana un panal fresco y lo cambia por un emplasto, con un regateo que se ha vuelto ritual.
Someone who once built carts comes only to talk, and always leaves with a small bottle they claim never to use. || Alguien que antes construía carros viene solo a charlar, y siempre se va con un frasquito que asegura no usar nunca.
Two people who study herbs visit to compare notes on the same ailment, and never agree. || Dos personas que estudian hierbas vienen a comparar notas sobre una misma dolencia, y nunca coinciden.
A midwife leaves a bag on the table while taking tea, and the keeper never touches it. || Quien asiste en los partos deja la bolsa sobre la mesa mientras toma té, y quien atiende nunca la toca.
A raven sits on the sill and croaks when someone is about to ask a question that has no answer. || Un cuervo se posa en el alféizar y grazna cuando alguien va a hacer una pregunta sin respuesta.
A dog with three legs lies by the stove and is said to know who will recover. || Un perro con tres patas yace junto a la estufa y se dice que sabe quién se curará.
A tinker comes each season with salves mixed from unknown ingredients, and the keeper tests them on a rat first. || Alguien que arregla calderos viene cada temporada con ungüentos de ingredientes desconocidos, y quien atiende los prueba antes en una rata.
A drover who limps pays once a year with a lamb and gets the same foot treated each time. || Alguien que conduce ganado y cojea paga una vez al año con un cordero y le tratan siempre el mismo pie.
The bandages are said never to fray, however many times they are washed, and the keeper will not say where they came from. || Se dice que las vendas nunca se deshilachan por muchas veces que se laven, y quien atiende no dice de dónde vinieron.
A plant on the windowsill droops when someone in the room is lying and perks up when someone tells the truth. || Una planta del alféizar se marchita cuando alguien en la sala miente y se alza cuando alguien dice la verdad.
Whoever sleeps in the back cot dreams of a green meadow and wakes up hungry, which the keeper calls a good sign. || Quien duerme en el catre del fondo sueña con un prado verde y despierta con hambre, lo cual quien atiende llama buena señal.
The jars on the top shelf are said to hold things that have no name, and the keeper reaches for them only at dawn. || Se dice que los tarros de la balda más alta contienen cosas sin nombre, y quien atiende solo los alcanza al alba.
A small brass bell rings when someone is truly ill, and stays silent for those who only want company. || Una campanilla de latón suena cuando alguien está de verdad enfermo y calla ante quien solo busca compañía.
A thin trail of cold air runs along the floor to the bed of whoever will leave soonest. || Un hilo de aire frío recorre el suelo hasta la cama de quien se irá antes.
The tea always arrives at exactly the temperature the drinker needs, though nobody has seen it measured. || El té llega siempre exactamente a la temperatura que necesita quien lo bebe, aunque nadie lo haya visto medir.
A cracked bowl of cold water stands by every cot, and the water is renewed each time the bell on the door rings. || Junto a cada catre hay un cuenco desportillado con agua fría, y el agua se renueva cada vez que suena la campanilla de la puerta.
A neat coil of green ribbon hangs over the door, and the keeper tugs it before every visit, as though asking permission. || Un rollo de cinta verde cuelga sobre la puerta, y quien atiende tira de él antes de cada visita, como pidiendo permiso.
The shutters are painted the colour of lavender, and moths flutter around the lamp as if they were patients too. || Los postigos están pintados del color de la lavanda, y las polillas revolotean junto a la lámpara como si fueran pacientes también.
An hourglass of green sand is turned for each new patient, and the time it measures is never explained. || Un reloj de arena verde se da la vuelta con cada paciente nuevo, y nunca se explica qué tiempo mide.
The house keeps a tray of sweets for those who are not ill and only need cheering up. || La casa guarda una bandeja de dulces para quienes no están enfermos y solo necesitan animarse.
Old walking sticks stand in a barrel by the door, each left by someone who no longer needs it, and the barrel is never full. || Viejos bastones se alinean en un barril junto a la puerta, cada uno dejado por alguien que ya no lo necesita, y el barril nunca está lleno.
Moss grows on the north wall by design, and is plucked in handfuls for the wounds that will not close. || En el muro norte crece musgo a propósito, y se arranca a puñados para las heridas que no cierran.
Slips of paper with one word on each are pinned to the rafters, and the keeper reads one aloud at dawn. || De las vigas cuelgan papelitos con una palabra cada uno, y quien atiende lee uno en voz alta al amanecer.
The mortar is chipped from years of use and has a name carved into the bowl, which is said to be the name of the plant it was first used for. || El mortero está desportillado por los años de uso y lleva un nombre tallado en el cuenco, que se dice que es el de la planta para la que se usó primero.
A hum rises from the beehives at the back, and the keeper listens to them before choosing a remedy. || Un zumbido sube de las colmenas del fondo, y quien atiende las escucha antes de elegir un remedio.
A gentle bell is rung at the start of every treatment so that the patient knows it has begun, and again at the end, to say it is over. || Una campana suave suena al empezar cada tratamiento para que el paciente sepa que ha comenzado, y de nuevo al final, para decir que ha terminado.
Dried poppies hang by the window, and a small sign says they are for sleep and not for sale to anyone who asks twice. || Amapolas secas cuelgan junto a la ventana, y un rótulo pequeño dice que son para dormir y que no se venden a quien las pide dos veces.
A blue glass lamp is lit in the evening, and the keeper claims the colour makes fevers fall faster. || Al anochecer se enciende una lámpara de cristal azul, y quien atiende asegura que el color hace bajar antes las fiebres.
A garden of nettles grows by the back door, and the keeper cooks with them and offers the soup to anyone who stays. || Un jardín de ortigas crece junto a la puerta trasera, y quien atiende cocina con ellas y ofrece la sopa a quien se quede.
"""

TRAITS_8["temple"] = """
The incense is made of juniper and something sweeter, and the smell follows worshippers home on their clothes. || El incienso es de enebro y de algo más dulce, y el olor acompaña a quienes rezan hasta casa, pegado a la ropa.
A great bronze bowl hums softly whenever the doors are opened, as though it were greeting the day. || Un gran cuenco de bronce zumba suavemente cada vez que se abren las puertas, como si saludara al día.
A single shaft of light enters through a small round window at noon and falls exactly on the altar. || A mediodía un único rayo de luz entra por una pequeña ventana redonda y cae justo sobre el altar.
The pews are carved with initials, and the oldest are so deep that a finger fits inside them. || Los bancos están tallados con iniciales, y las más antiguas son tan hondas que cabe un dedo en ellas.
Candle stubs are collected in a basket and melted down each season into one great taper. || Los cabos de vela se recogen en una cesta y cada estación se funden en un gran cirio.
Flowers of the season are laid on the step, and the priest never says who may bring them. || Las flores de la estación se dejan en el escalón, y quien oficia nunca dice quién puede traerlas.
The floor tiles form a pattern of interlocking circles, and the faithful pace it slowly while thinking. || Las baldosas del suelo forman un dibujo de círculos entrelazados, y quienes rezan lo recorren despacio mientras piensan.
A small gong is struck three times at dawn, and the third note is allowed to die away completely. || Un pequeño gong suena tres veces al alba, y la tercera nota se deja morir del todo.
Hanging lamps are lowered every evening by a chain and lit one by one in an order that never changes. || Cada tarde se bajan con una cadena las lámparas colgantes y se encienden una a una en un orden que nunca cambia.
Cloth banners embroidered with seasonal symbols hang from the rafters and are swapped on the first day of each month. || De las vigas cuelgan estandartes bordados con símbolos de la estación, que se cambian el primer día de cada mes.
A bowl of clean water by the door is used to touch the forehead, and the water is changed every hour. || Junto a la puerta hay un cuenco de agua limpia para tocarse la frente, y el agua se cambia cada hora.
The statue of the patron has been rubbed bright at the knee by the hands of countless visitors. || La estatua de la figura protectora tiene la rodilla pulida por las manos de incontables visitantes.
A dried palm leaf is nailed above the main door and replaced each year in a short, quiet ceremony. || Una hoja de palma seca está clavada sobre la puerta principal y se sustituye cada año en una breve ceremonia silenciosa.
The sacred text lies open on a stand, and a different page is turned each day by whoever came first. || El texto sagrado reposa abierto en un atril, y quien llega primero pasa una página distinta cada día.
Prayer slips are tied to a cord that runs the length of the hall, and the cord sags with the weight of them. || Las plegarias escritas se atan a una cuerda que recorre la nave, y la cuerda se comba con su peso.
A rope hangs from the bell loft, and on a feast day everyone is allowed one pull. || Una soga cuelga del campanario, y en día de fiesta se permite un tirón a cada persona.
A faint echo answers every step, and the faithful have learned to walk in time with it. || Un leve eco responde a cada paso, y quienes rezan han aprendido a caminar a su compás.
The altar cloth is washed by hand every week, and the water is poured onto the roots of a pear tree. || El mantel del altar se lava a mano cada semana, y el agua se vierte en las raíces de un peral.
Small niches in the walls hold clay figures of local saints, each with a tiny offering of seeds. || En nichos de las paredes hay figuras de barro de santos locales, cada una con una pequeña ofrenda de semillas.
A stone basin catches the rain from a spout shaped like a lion, and the sound of it fills the quiet hours. || Una pila de piedra recoge el agua de un caño con forma de león, y su sonido llena las horas de silencio.
The door handle is a ring in the shape of a snake biting its own tail, and it is cold even in summer. || La manilla de la puerta es un aro en forma de serpiente que se muerde la cola, y está fría incluso en verano.
Visitors are offered a piece of bread and a sip of wine at the threshold, and nobody is asked to believe anything. || A quien llega se le ofrece un trozo de pan y un sorbo de vino en el umbral, y a nadie se le pide que crea en nada.
Four pillars hold up the roof, each carved from a different wood, and each has its own faint smell. || Cuatro pilares sostienen el techo, cada uno tallado en una madera distinta, y cada uno tiene su propio olor tenue.
Dust motes drift in the light of the high windows, and the faithful say they are the souls of unborn prayers. || Motas de polvo flotan en la luz de las ventanas altas, y quienes rezan dicen que son las almas de plegarias aún sin decir.
The cloth hung before the inner shrine is changed with the moon, and the old cloth is cut up and given away in pieces. || El paño que cuelga ante el santuario interior se cambia con la luna, y el viejo se corta y se regala a trozos.
A drum is beaten very slowly during the hour of prayer, one stroke for each person present. || Durante la hora de oración se toca un tambor muy despacio, un golpe por cada persona presente.
A broom stands in every corner, and anyone who sees dust is expected to use one. || En cada rincón hay una escoba, y quien vea polvo debe usarla.
A fig tree grows in the courtyard and its fruit is shared on one day of the year, among anyone who passes. || En el patio crece una higuera, y su fruta se reparte un día del año entre quien pase.
The priest's chair is a plain stool, and the visitors' benches are padded with the finest wool. || La silla de quien oficia es un simple taburete, y los bancos de las visitas están acolchados con la mejor lana.
A silver lamp, never extinguished, hangs before the altar, and a boy is paid a copper each week to trim it. || Una lámpara de plata, nunca apagada, cuelga ante el altar, y se paga una moneda de cobre semanal a quien la despabila.
The hymn book is so old that its pages have to be turned with a thin bone spoon. || El libro de himnos es tan viejo que sus páginas deben pasarse con una fina cuchara de hueso.
Anyone who enters is asked to light a candle for someone and to say no more about it. || A quien entra se le pide que encienda una vela por alguien y que no diga nada más.
The temple bell has a flat note, and the faithful insist they would not have it any other way. || La campana tiene una nota desafinada, y quienes rezan insisten en que no la querrían de otro modo.
Moss grows between the paving stones by the door, and the faithful tread around it. || Entre las losas junto a la puerta crece musgo, y quienes rezan lo rodean al pasar.
A wooden gate within the hall divides the sacred space from the ordinary, and it is only opened on holy days. || Una verja de madera dentro de la nave separa el espacio sagrado del corriente, y solo se abre en los días santos.
Wax drippings from centuries of candles form a hill at the foot of the altar, as high as a seated person. || La cera caída de siglos de velas forma una colina al pie del altar, tan alta como una persona sentada.
A white cloth covers the altar on feast days, and a black one on days of mourning, and they are never mistaken. || Un paño blanco cubre el altar los días de fiesta y uno negro los de duelo, y nunca se confunden.
A sparrow has built a nest in the carved lintel, and nobody disturbs it. || Un gorrión ha hecho el nido en el dintel tallado, y nadie lo molesta.
The faithful stand to sing and kneel to listen, a reversal that visitors find charming and then, oddly, sensible. || Quienes rezan cantan de pie y escuchan de rodillas, una inversión que a las visitas les parece encantadora y luego, curiosamente, razonable.
A small pool of dark water in the floor reflects the ceiling, and the faithful say it shows the sky of another day. || Un pequeño estanque de agua oscura en el suelo refleja el techo, y quienes rezan dicen que muestra el cielo de otro día.
Offerings of grain are heaped in a stone trough, and sparrows are allowed to take their share. || Las ofrendas de grano se amontonan en una artesa de piedra, y se deja que los gorriones tomen su parte.
The pulpit is carved with the faces of beasts, and visitors are told each one is a sin that has been tamed. || El púlpito está tallado con rostros de bestias, y se cuenta a quien visita que cada una es un pecado domesticado.
The priest sweeps the porch each dawn and greets by name those who have already passed. || Quien oficia barre el pórtico cada alba y saluda por su nombre a quienes ya han pasado.
A rack by the door holds long staffs for those who walk with difficulty, each topped with a carved bird. || En un soporte junto a la puerta hay largos bastones para quienes caminan con dificultad, cada uno rematado con un pájaro tallado.
The sacristy smells of camphor and old silk, and a faint rustle comes from the vestments hung there. || La sacristía huele a alcanfor y a seda vieja, y de las vestiduras colgadas sale un leve crujido.
Offerings of fruit decay slowly on the altar and are replaced only when the last one has gone. || Las ofrendas de fruta se pudren despacio sobre el altar y solo se reponen cuando se ha ido la última.
A great painted eye looks down from the dome, and the faithful say that it blinks when a lie is told. || Un gran ojo pintado mira desde la cúpula, y quienes rezan dicen que parpadea cuando se miente.
Not a single hymn is ever sung twice in the same month, and the choir keeps a notebook so no one forgets. || Ningún himno se canta dos veces en el mismo mes, y el coro lleva un cuaderno para que nadie lo olvide.
A bench by the door is polished by sleeves, because the faithful sit there to put on their shoes after prayers. || Un banco junto a la puerta está pulido por las mangas, porque allí se sientan quienes rezan para calzarse al terminar.
Behind a curtain stands a large unlit lamp, kept ready for the day when the faithful are all present at once. || Tras una cortina hay una gran lámpara apagada, preparada para el día en que estén presentes todos a la vez.
The fire in the small brazier is fed with olive wood only, and the ash is given out in pinches on the first morning of spring. || El fuego del pequeño brasero se alimenta solo con olivo, y la ceniza se reparte en pellizcos la primera mañana de primavera.
A dried garland of wheat hangs from the dome, and the chaff drifts down onto visitors' shoulders like a blessing. || Una guirnalda de trigo seco cuelga de la cúpula, y la paja cae sobre los hombros de las visitas como una bendición.
Each pillar bears a ring of iron at the height of a hand, and the faithful hold on while they pray, one palm to each. || Cada pilar lleva una argolla de hierro a la altura de una mano, y quienes rezan se agarran a ella mientras oran.
Voices carry oddly in the nave, so that a whisper at one end is heard clearly at the other and nowhere between. || Las voces viajan de forma extraña por la nave, de modo que un susurro en un extremo se oye con claridad en el otro y en ningún punto intermedio.
A basket of clean white cloths stands near the font so that anyone can dry their face without a word. || Cerca de la pila hay una cesta de paños blancos limpios para que cualquiera se seque la cara sin decir nada.
An old woodcut of the patron's life is pinned up, and the corners of it are blackened by the thumbs of countless readers. || Un viejo grabado de la vida de la figura protectora está clavado en la pared, con las esquinas ennegrecidas por los pulgares de incontables lectores.
"""

TRAITS_8["shrine"] = """
A cairn of pebbles rises beside it, and each visitor adds one and takes none. || Junto a él se alza un montón de guijarros, y cada visitante añade uno y no se lleva ninguno.
The grass around it is always greener than elsewhere, and the keeper insists no one waters it. || La hierba a su alrededor es siempre más verde que en otras partes, y quien lo cuida insiste en que nadie la riega.
Small bells hang from a low branch and ring when no wind blows, which visitors find either comforting or alarming. || De una rama baja cuelgan campanillas que suenan sin viento, lo que a las visitas les parece reconfortante o inquietante.
A thin thread of smoke rises from a dish of embers that is never allowed to go out. || Un hilo de humo sube de un plato de brasas que nunca se deja apagar.
Offerings of bread are left on a flat stone and are gone by morning, whatever the weather. || Las ofrendas de pan se dejan sobre una piedra plana y han desaparecido por la mañana, haga el tiempo que haga.
A circle of white pebbles marks the ground around it, and nobody steps inside except to leave a gift. || Un círculo de guijarros blancos marca el suelo a su alrededor, y nadie entra en él salvo para dejar un regalo.
A tiny roof of thatch shelters it, patched each year with straw tied in a different knot. || Un pequeño tejado de paja lo resguarda, remendado cada año con paja atada con un nudo distinto.
Wooden tablets painted with a single wish each are nailed to a post beside it, and the oldest have gone silver. || En un poste a su lado hay tablillas de madera con un deseo pintado cada una, y las más antiguas se han vuelto plateadas.
A single iron ring is set into the base, and the faithful press their palm to it for a moment before leaving. || Una argolla de hierro está empotrada en la base, y quienes acuden apoyan en ella la palma un momento antes de irse.
Everything near it is covered in a fine moss the colour of old copper, even the stones that have been moved. || Todo a su alrededor está cubierto de un fino musgo del color del cobre viejo, incluso las piedras que han cambiado de sitio.
A broken pot is placed in front of it, and each visitor puts a flower in the crack. || Delante hay una vasija rota, y cada visitante pone una flor en la grieta.
A path of flat stones leads to it, and each stone bears the name of someone who gave a coin for it. || Un sendero de piedras planas lleva hasta él, y cada piedra lleva el nombre de quien dio una moneda por ella.
Dried herbs are tucked into every crevice, and their smell is stronger on days when no one is watching. || En cada hendidura hay hierbas secas, y su olor es más fuerte los días en que nadie mira.
Faded cloth strips flutter from a pole, and the wind is said to read the wishes written on them. || Tiras de tela desteñida ondean en un mástil, y se dice que el viento lee los deseos escritos en ellas.
A shallow dish of oil burns in a niche, and passers-by top it up from small bottles they carry for the purpose. || Un plato de aceite arde en un nicho, y quienes pasan lo rellenan con botellitas que llevan para eso.
The surface of the stone is warm to the touch even on the coldest morning. || La superficie de la piedra está tibia al tacto incluso en la mañana más fría.
Two carved eyes watch from the top, and those who linger find they cannot look away for a few moments. || Dos ojos tallados vigilan desde lo alto, y quien se demora descubre que no puede apartar la vista unos instantes.
A tiny stool stands before it, too small for any adult, and visitors are asked not to sit on it. || Delante hay un taburete diminuto, demasiado pequeño para una persona adulta, y se pide a las visitas que no se sienten en él.
A handful of grain is scattered on the ground each dawn, and the birds that eat it do not fly away when people pass. || Cada alba se esparce un puñado de grano por el suelo, y los pájaros que lo comen no huyen al pasar la gente.
A hollow in the stone holds rainwater that never goes stale, and the faithful dab it on their eyelids. || En una oquedad de la piedra se acumula agua de lluvia que nunca se estanca, y quienes acuden se la ponen en los párpados.
A string of small shells hangs at the entrance, and each one clinks with a different note. || Una ristra de conchitas cuelga en la entrada, y cada una tintinea con una nota distinta.
An old ladder leans against it, and it is not clear whether it is for climbing or for offerings. || Una vieja escalera está apoyada en él, y no está claro si sirve para subir o para dejar ofrendas.
A ring of low stones around it is said to be the footprint of something that stood here before the shrine, and nobody has ever put a foot inside it. || Un anillo de piedras bajas a su alrededor se dice que es la huella de algo que estuvo aquí antes del santuario, y nadie ha puesto nunca un pie dentro.
A bowl of milk is set out every evening, and by dawn the bowl is dry and a stray cat looks innocent. || Cada tarde se pone un cuenco de leche, y al alba el cuenco está seco y un gato callejero parece inocente.
Rows of little paper boats are left on a ledge, and each one is folded exactly like the one beside it. || Hileras de barquitos de papel se dejan en una repisa, y cada uno está doblado exactamente como el que tiene al lado.
The ground in front is bare of weeds, though nobody sweeps it, and the faithful do not ask why. || El suelo de delante está libre de malas hierbas sin que nadie lo barra, y quienes acuden no preguntan por qué.
A very old tree leans over it, and its roots have grown around the base so tightly they seem to hold it up. || Un árbol muy viejo se inclina sobre él, y sus raíces rodean tanto la base que parecen sostenerlo.
A pair of worn sandals lies on the step, and they are always facing the shrine, however often they are moved. || Un par de sandalias gastadas reposa en el escalón, y siempre miran al santuario por mucho que las muevan.
Night after night, a faint light glows beneath the base, and the keeper puts a clay cover over it each dawn. || Noche tras noche brilla una luz tenue bajo la base, y quien lo cuida la tapa con una cubierta de barro cada alba.
Hand-sized stones painted with eyes are stacked in a pile, and visitors turn them face down if they feel watched. || Piedras del tamaño de una mano pintadas con ojos se amontonan en un lado, y quien visita las vuelve boca abajo si se siente observado.
A rope barrier made of braided grass encircles it, and it is renewed at the turn of each season. || Una cuerda de hierba trenzada lo rodea, y se renueva al cambiar cada estación.
Songbirds nest in the carved hollow of the roof, and the keeper counts the eggs aloud every spring. || Los pájaros cantores anidan en el hueco tallado del tejado, y quien lo cuida cuenta los huevos en voz alta cada primavera.
The stone is the colour of dried blood in the morning and of pale milk at dusk. || La piedra es del color de la sangre seca por la mañana y de leche pálida al anochecer.
A bundle of reeds tied with red wool leans against it, and no one can say who ties a fresh one each week. || Un haz de juncos atado con lana roja se apoya en él, y nadie sabe quién ata uno nuevo cada semana.
Coins of every age are pressed into a crack that has been widened by the years into a smile. || Monedas de todas las épocas están hundidas en una grieta que los años han ensanchado hasta convertirla en sonrisa.
A pair of cups sits side by side on the ledge, one filled with wine and the other with water, and both are refilled daily. || Dos copas reposan juntas en la repisa, una con vino y otra con agua, y ambas se rellenan a diario.
Little mounds of ash mark each place a visitor has knelt, and the keeper rakes them smooth at night. || Pequeños montones de ceniza marcan cada lugar donde alguien se ha arrodillado, y quien lo cuida los alisa por la noche.
A faint smell of rain surrounds it even on cloudless days. || Un leve olor a lluvia lo rodea incluso en días sin nubes.
Offerings are tied up in knotted cloth and hung from the branches, and the wind makes them knock together like slow clocks. || Las ofrendas se atan en telas anudadas y se cuelgan de las ramas, y el viento las hace chocar como relojes lentos.
A weathered signpost beside it points in a direction that has nothing in it, and pilgrims touch it for luck. || Un poste desgastado junto a él señala una dirección en la que no hay nada, y quienes peregrinan lo tocan para dar suerte.
Dozens of tiny stones are balanced in a tall stack, and the stack stands in all weathers, though it is rebuilt each spring. || Decenas de piedrecitas se equilibran en una pila alta, y la pila resiste todo tiempo, aunque se reconstruye cada primavera.
"""

TRAITS_8["grove"] = """
Every trunk is ringed with a band of pale paint, renewed each spring by whoever keeps the grove. || Cada tronco lleva un anillo de pintura pálida, que renueva cada primavera quien cuida la arboleda.
The canopy is so thick that the light underneath is green, and faces look faintly underwater. || El follaje es tan espeso que la luz de abajo es verde y las caras parecen estar bajo el agua.
One tree has leaves that turn red a month before all the others and drop in a single night. || Un árbol tiene hojas que se enrojecen un mes antes que las demás y caen todas en una sola noche.
Sunbeams reach the ground in only three places, and each is marked with a flat stone. || Los rayos de sol solo llegan al suelo en tres sitios, y cada uno está señalado con una piedra plana.
The oaks are so old that their lowest branches rest on the ground and have taken root again. || Los robles son tan viejos que sus ramas más bajas descansan en el suelo y han vuelto a echar raíces.
Shade falls in the shape of a hand at noon, and visitors like to place their own palm in it. || A mediodía la sombra cae con forma de mano, y a los visitantes les gusta poner la palma en ella.
Mist gathers between the trunks at dawn and stays exactly as high as a person's chest. || Al amanecer la niebla se junta entre los troncos y se queda justo a la altura del pecho.
A single beech stands among the oaks, and every leaf on it is a little too large. || Un solo haya se alza entre los robles, y todas sus hojas son un poco demasiado grandes.
The bark of the eldest tree is worn smooth at shoulder height by generations of leaning. || La corteza del árbol más viejo está lisa a la altura del hombro de tanto apoyarse en ella.
Fallen leaves are raked into a long ridge each autumn and never burned, only left to sink. || Las hojas caídas se rastrillan cada otoño en un largo caballón y nunca se queman, solo se dejan hundir.
The air smells of resin and wet earth, and a faint sweetness that comes and goes with no flower in sight. || El aire huele a resina y tierra mojada, con un dulzor que va y viene sin flor alguna a la vista.
A low hum runs through the grove on windless days, and the bees swear it is not theirs. || Un zumbido grave recorre la arboleda los días sin viento, y las abejas juran que no es suyo.
Wind chimes of hollow bone hang from one branch and ring only when nobody is speaking. || De una rama cuelgan campanillas de hueso hueco que suenan solo cuando nadie habla.
Footsteps are swallowed by the moss, so visitors tend to whisper without being told. || El musgo se traga los pasos, y los visitantes acaban susurrando sin que nadie se lo pida.
An owl answers whoever whistles at dusk, always with the same two notes. || Un búho responde a quien silba al atardecer, siempre con las mismas dos notas.
The leaves rustle a moment before the wind arrives, as though the trees had been warned. || Las hojas susurran un instante antes de que llegue el viento, como si hubieran avisado a los árboles.
A woodpecker taps out the same rhythm all day, and the regulars say it is counting something. || Un pájaro carpintero repite todo el día el mismo ritmo, y los habituales dicen que está contando algo.
Mushrooms grow in a perfect circle around one trunk and are never picked. || Alrededor de un tronco crecen setas en un círculo perfecto, y nadie las recoge.
The smell of woodsmoke clings to the place even though fires are forbidden. || El olor a leña quemada impregna el lugar aunque los fuegos están prohibidos.
Crickets fall silent as a group whenever someone steps over a certain root. || Los grillos callan todos a la vez cuando alguien pisa cierta raíz.
A small bell hangs at the entrance, and it is rung once on coming in and twice on leaving. || A la entrada cuelga una campanilla, que se toca una vez al entrar y dos al salir.
Visitors leave a stone on a cairn at the edge, and the cairn is never allowed to grow taller than a standing person. || Los visitantes dejan una piedra en un montón al borde, y el montón nunca puede crecer más que una persona de pie.
A row of hooks by the entrance holds hats, because it is rude to keep one on beneath the branches. || Una hilera de ganchos a la entrada sostiene sombreros, porque bajo las ramas es de mala educación llevarlo puesto.
Names are carved into a long plank of wood, and the plank is replaced whenever the last gap fills. || Los nombres se tallan en un largo tablón, y se cambia el tablón cuando se llena el último hueco.
Lanterns are hung from the branches at dusk, each of a different colour of glass. || Al caer la tarde se cuelgan de las ramas faroles, cada uno de un color de vidrio distinto.
A wooden bowl at the foot of the biggest tree is filled with fresh milk each morning and found empty by noon. || Un cuenco de madera a los pies del árbol más grande se llena de leche fresca cada mañana y a mediodía está vacío.
A ladder of rope hangs from a high bough, and only those who have asked leave may climb it. || Una escala de cuerda cuelga de una rama alta, y solo puede subirla quien haya pedido permiso.
Little carved faces are hidden in the bark, and finding all twelve is a challenge for visitors. || En la corteza hay caritas talladas, y encontrar las doce es un reto para los visitantes.
A stone bench faces a stump instead of a view, and everyone sits there at least once. || Un banco de piedra mira a un tocón en vez de a un paisaje, y todo el mundo se sienta ahí al menos una vez.
Garlands of dried berries are strung across the paths and are replaced every full moon. || Guirnaldas de bayas secas cruzan los senderos y se renuevan cada luna llena.
Visitors tie a thread to a twig and take another in exchange, and no thread is ever the same colour twice. || Los visitantes atan un hilo a una ramita y se llevan otro a cambio, y nunca se repite el color de un hilo.
A hand-lettered board lists which fruits may be gathered this week, and it is always right. || Un letrero escrito a mano indica qué frutos se pueden coger esta semana, y siempre acierta.
Wooden figures of animals stand between the trunks, each worn pale by the touch of hands. || Entre los troncos se alzan figuras de animales de madera, desgastadas y claras por el roce de las manos.
A barefoot path of soft moss is kept clear, and shoes must be left in a row at its start. || Se mantiene despejado un sendero de musgo blando para ir descalzo, y los zapatos se dejan en fila al comienzo.
A tall pole with feathers tied to it marks where the grove begins, and it leans a little further each year. || Un poste alto con plumas atadas señala dónde empieza la arboleda, y cada año se inclina un poco más.
Squirrels here are bold enough to take nuts straight from a hand, and they do not take them from strangers. || Las ardillas son tan atrevidas que cogen nueces de la mano, pero no las de los desconocidos.
A white deer is sometimes glimpsed between the trunks, and it is never seen on the same day by two groups. || A veces se entrevé un ciervo blanco entre los troncos, y nunca lo ven dos grupos el mismo día.
A fat toad lives under the entrance stone, and visitors greet it before they greet anyone else. || Un sapo gordo vive bajo la piedra de entrada, y los visitantes lo saludan antes que a nadie.
Ravens sit in the highest branches and fall silent whenever a lie is spoken beneath them. || Los cuervos se posan en las ramas más altas y callan cuando alguien miente debajo de ellos.
Fireflies appear in the same clearing every midsummer night, in exactly the same pattern. || Cada noche de pleno verano aparecen luciérnagas en el mismo claro, siempre con el mismo dibujo.
A hedgehog shuffles along the path at dusk, and walkers step aside as for a guest of honour. || Un erizo recorre el sendero al anochecer, y los paseantes se apartan como ante alguien importante.
Moths as big as hands drift between the lanterns and are never swatted away. || Polillas grandes como manos revolotean entre los faroles y nadie las espanta.
The jays here mimic the squeak of the gate and the cough of the one who keeps the place. || Los arrendajos imitan el chirrido de la verja y la tos de quien cuida el lugar.
It is easy to lose count of the trees, and visitors who leave always count one fewer than they entered. || Es fácil perder la cuenta de los árboles, y quienes salen cuentan siempre uno menos que al entrar.
No shadow falls under the largest tree, whatever the hour, and the ground there is oddly warm. || Bajo el árbol mayor no cae sombra a ninguna hora, y el suelo está raramente templado.
The paths loop back on themselves so gently that it takes a long while to notice. || Los senderos vuelven sobre sí mismos con tanta suavidad que tardas en darte cuenta.
Pressing an ear to the oldest trunk, some hear a slow heartbeat and others only their own. || Al pegar la oreja al tronco más viejo, unos oyen un latido lento y otros solo el suyo.
Berries on one bush are plump and red, and everyone is told kindly not to eat them. || Las bayas de un arbusto son gordas y rojas, y a todo el mundo se le pide con amabilidad que no las coma.
A rope is strung at knee height around a hollow, and nobody has explained what lies inside. || Una cuerda a la altura de la rodilla rodea una hondonada, y nadie ha explicado qué hay dentro.
The grove feels smaller from within than it looks from outside, and nobody has measured it. || La arboleda parece más pequeña por dentro que por fuera, y nadie la ha medido.
Twigs arranged in arrows on the path point to a spot that is different each morning. || Unas ramitas dispuestas en flecha sobre el sendero señalan cada mañana un sitio distinto.
Dew collects on the spiderwebs in such neat spirals that some visitors swear they are woven on purpose. || El rocío se posa sobre las telarañas en espirales tan limpias que algunos juran que están tejidas a propósito.
Coins are pressed into the bark of one old trunk, and the tree is gradually swallowing them. || En la corteza de un tronco viejo hay monedas incrustadas, y el árbol las va tragando poco a poco.
Pruning is done with a bronze knife by moonlight, and the cuttings are given away as charms. || La poda se hace con cuchillo de bronce a la luz de la luna, y los recortes se regalan como amuletos.
Each spring a single leaf of the first tree to bud is pressed in a book kept in a trunk. || Cada primavera se prensa en un libro, guardado en un tronco hueco, una hoja del primer árbol que brota.
Fallen nuts are gathered in a net slung between two trees, and anyone may take a handful. || Las nueces caídas se recogen en una red tendida entre dos árboles, y cualquiera puede llevarse un puñado.
In winter the bare branches are wrapped in straw, and the grove looks like a crowd of sleepers. || En invierno las ramas desnudas se envuelven en paja, y la arboleda parece una multitud de durmientes.
A scarecrow with a crown of leaves stands at the centre and is dressed anew every solstice. || Un espantapájaros con corona de hojas se alza en el centro y se viste de nuevo cada solsticio.
Honey from the wild hives is sold in small jars with a leaf pressed under the wax. || La miel de las colmenas silvestres se vende en tarros pequeños con una hoja prensada bajo la cera.
Saplings are sold in clay pots, along with a card that says how to talk to them. || Los retoños se venden en macetas de barro, con una tarjeta que explica cómo hablarles.
A beehive of woven straw sits in a hollow stump, and everyone is asked to greet it politely. || Una colmena de paja trenzada reposa en un tocón hueco, y a todo el mundo se le pide que la salude con cortesía.
The leaf-litter is turned over each morning, and what is found underneath is sorted into jars. || La hojarasca se remueve cada mañana, y lo que aparece debajo se clasifica en tarros.
A hand-woven roof of branches shelters a single table where visitors may sit and say nothing. || Un tejado trenzado de ramas cubre una única mesa donde los visitantes pueden sentarse y no decir nada.
Acorns are strung on cords and sold as luck for the coming year, and they run out each autumn. || Las bellotas se ensartan en cordones y se venden como suerte para el año, y cada otoño se agotan.
Roots break through the path in knots, and each knot has a name known only to the regulars. || Las raíces afloran en nudos sobre el sendero, y cada nudo tiene un nombre que solo conocen los habituales.
Strangers are asked to walk the outer ring once before they are allowed deeper in. || A los desconocidos se les pide dar una vuelta al círculo exterior antes de adentrarse.
A circle of mirrors on the lowest boughs throws moving flecks of light across the ground. || Un círculo de espejitos en las ramas bajas lanza manchas de luz que se mueven por el suelo.
The grove has a single door of woven willow, and it opens inward only for those who say please. || La arboleda tiene una sola puerta de mimbre trenzado, y solo se abre hacia dentro para quien dice por favor.
Heaps of fallen petals are swept into a pattern each evening, and the wind undoes it by morning. || Cada tarde se barren los pétalos caídos hasta formar un dibujo, y el viento lo deshace antes del alba.
A single tree is hung with tiny paper boats, though nothing here floats. || De un solo árbol cuelgan barquitos de papel diminutos, aunque aquí no flota nada.
Tracks of strange hooves cross the soft earth at dawn and are raked over before visitors arrive. || Al amanecer, rastros de pezuñas extrañas cruzan la tierra blanda, y se rastrillan antes de que lleguen visitantes.
"""

TRAITS_8["bank"] = """
The counter is a single slab of black stone, and coins ring on it with a note nobody can forget. || El mostrador es una sola losa de piedra negra, y las monedas suenan en ella con una nota que nadie olvida.
Brass grilles divide the room into narrow lanes, and a different clerk waits at the end of each. || Rejas de latón dividen la sala en pasillos estrechos, y al final de cada uno espera alguien distinto.
A great set of scales hangs from the ceiling and is polished every morning though it is never used. || Una gran balanza cuelga del techo y se pule cada mañana, aunque nunca se usa.
Every drawer of the long cabinet has a different lock, and the keys hang from one iron ring. || Cada cajón del largo armario tiene una cerradura distinta, y las llaves cuelgan de un mismo aro de hierro.
The vault door is painted with a pattern of coins that glint when a lamp passes over them. || La puerta de la cámara acorazada está pintada con un dibujo de monedas que brillan cuando pasa una lámpara.
Pens are tied to the desks with short chains, so that nobody walks off with one by accident. || Las plumas están atadas a los pupitres con cadenas cortas, para que nadie se lleve una sin querer.
A framed coin the size of a plate hangs behind the counter and is said never to have been minted. || Detrás del mostrador cuelga enmarcada una moneda del tamaño de un plato que, según dicen, jamás se acuñó.
There is a window in the ceiling directly above the counter, so that coins are always counted in daylight. || Hay un tragaluz en el techo justo sobre el mostrador, para que las monedas se cuenten siempre a la luz del día.
Heavy curtains hide a row of small booths where private matters are discussed in whispers. || Pesadas cortinas ocultan una hilera de cabinas donde se tratan los asuntos privados en voz baja.
A bench of polished oak runs along one wall, worn smooth by those waiting to be told no. || Un banco de roble pulido recorre una pared, gastado por quienes esperan que les digan que no.
Candle stubs are collected in a box by the door, and each is melted again into a fresh taper. || Los cabos de vela se juntan en una caja junto a la puerta, y cada uno se funde de nuevo en una vela nueva.
Strongboxes of every size are stacked to the roof, each labelled with a number and never a name. || Cofres de todos los tamaños se apilan hasta el techo, cada uno marcado con un número y nunca con un nombre.
A great ledger lies open on a lectern, and its pages are turned each noon with a flourish. || Un gran libro de cuentas descansa abierto sobre un atril, y sus páginas se pasan cada mediodía con gran ceremonia.
Sand is used in place of blotting paper, and a small silver pot of it sits at each desk. || En lugar de papel secante se usa arena, y en cada pupitre hay una tarrita de plata con ella.
The floor is laid in black and white tiles, and clerks are said to step only on the white ones. || El suelo es de baldosas blancas y negras, y se dice que el personal solo pisa las blancas.
A small bronze bell on the counter is rung by anyone who wants to be served, and only once. || Una campanilla de bronce sobre el mostrador la toca quien quiere ser atendido, y solo una vez.
A chalkboard lists the day's rates in a tidy hand, and the numbers are wiped away at dusk. || Una pizarra lista las tasas del día con letra pulcra, y los números se borran al anochecer.
Wax seals of different colours are lined up on a shelf, each for a different kind of promise. || En una balda hay sellos de cera de distintos colores, cada uno para una clase de promesa.
A thick rope barrier keeps visitors a full pace from the counter, and everyone respects it. || Un grueso cordón mantiene a los visitantes a un paso del mostrador, y todo el mundo lo respeta.
The door is so heavy that it takes two hands, and the hinges are oiled with perfumed oil. || La puerta pesa tanto que hacen falta dos manos, y las bisagras se untan con aceite perfumado.
The place smells of beeswax, ink and cold metal, and it is never warm, even in summer. || El lugar huele a cera de abeja, tinta y metal frío, y nunca hace calor, ni siquiera en verano.
Nobody raises their voice, and the loudest sound is the scratching of pens. || Nadie alza la voz, y el sonido más fuerte es el rasgueo de las plumas.
A faint chime sounds every time a coin is deposited, from a small glass bell hidden beneath the counter. || Un tintineo leve suena cada vez que se deposita una moneda, de una campanita de cristal escondida bajo el mostrador.
Clerks work with their sleeves tied back and a sprig of mint in the lapel for luck. || El personal trabaja con las mangas atadas y una ramita de menta en la solapa, por la suerte.
Everyone who enters is asked the same polite question about the weather, and the answer is written down. || A todo el que entra se le hace la misma pregunta cortés sobre el tiempo, y la respuesta se anota.
A silver coin is nailed to the threshold, and each visitor steps over it with a nod. || Una moneda de plata está clavada en el umbral, y cada visitante la salva con un gesto de cabeza.
Counting is done in pairs, one person calling the sum and another repeating it softly. || Se cuenta en parejas: una persona dice la suma y otra la repite en voz baja.
Anyone waiting is given a small card with a number and a proverb about patience. || A quien espera se le da una tarjeta con un número y un refrán sobre la paciencia.
A hush falls whenever the vault door is opened, and the hush lasts a little too long. || Un silencio cae cada vez que se abre la cámara acorazada, y dura un poco más de lo debido.
A rule is posted that forbids coughing during a transaction, and it is strictly enforced. || Hay un cartel que prohíbe toser durante una operación, y se hace cumplir con rigor.
Coins are never handed over, only slid across the counter, and catching them is the customer's job. || Las monedas nunca se entregan en mano, solo se deslizan sobre el mostrador, y cogerlas es cosa de cada cual.
At noon everyone stops for a minute of silence, and the clerks are not allowed to look at the vault. || A mediodía todos se detienen un minuto en silencio, y al personal no se le permite mirar hacia la cámara acorazada.
The door is locked behind each visitor and unlocked again only when they are ready to leave. || La puerta se cierra con llave tras cada visitante y solo se abre cuando está listo para marcharse.
Customers are served in the order of the colour of their cloaks, a rule nobody can explain. || A los clientes se les atiende por el color de sus capas, una regla que nadie sabe explicar.
There is a small altar to a god of fair weights in the corner, and a coin is left there for luck. || En un rincón hay un pequeño altar a un dios de los pesos justos, y se deja una moneda por la suerte.
Documents are tied with green ribbon when they are in order and red when they are not. || Los documentos se atan con cinta verde si están en regla y roja si no lo están.
A tame magpie sits on a perch above the door, and it is said to recognise every bad debt by sight. || Una urraca domesticada se posa sobre la puerta, y se dice que reconoce de vista toda mala deuda.
The air is scented with a spiced oil that is rubbed on the coins, and customers leave smelling of it. || El aire huele al aceite especiado con que se frotan las monedas, y los clientes salen impregnados de él.
Big ink-stained blotters lie on every desk, and some have been framed for the quality of their accidents. || Grandes secantes manchados de tinta cubren cada pupitre, y algunos están enmarcados por la calidad de sus accidentes.
A sign over the door says only 'We keep what is entrusted', and an older sign beneath it has been painted over. || Un letrero sobre la puerta dice solo 'Guardamos lo confiado', y bajo él hay otro más viejo, tapado con pintura.
Customers must sign their name in a book with their left hand, and the clerks say it is for security. || Los clientes deben firmar un libro con la mano izquierda, y el personal dice que es por seguridad.
Interest is called a courtesy here, and the word never appears in writing. || Aquí al interés se le llama cortesía, y la palabra nunca aparece por escrito.
A bowl of candied nuts sits on the counter, and a debtor who takes one is asked to pay a bit sooner. || Un cuenco de frutos secos confitados espera sobre el mostrador, y a quien toma uno se le pide que pague un poco antes.
Each customer's name is written in a different alphabet in the ledger, and nobody knows why. || El nombre de cada cliente se escribe en el libro con un alfabeto distinto, y nadie sabe por qué.
The clerks wear grey, except on the first day of each month, when they wear blue. || El personal viste de gris, salvo el primer día de cada mes, cuando va de azul.
Visitors are asked to hold out their open hands before entering, for reasons never given. || A los visitantes se les pide que muestren las manos abiertas antes de entrar, sin dar razones.
Small gifts are refused with great courtesy, and a framed list shows everything that has been returned. || Los regalos pequeños se rechazan con gran cortesía, y una lista enmarcada muestra todo lo que se ha devuelto.
Every transaction ends with the clerk repeating the sum aloud and then in a whisper. || Toda operación termina con quien atiende repitiendo la suma en voz alta y luego en un susurro.
A large map of faraway markets hangs on the wall, and a ribbon marks each place where coin has gone. || Un gran mapa de mercados lejanos cuelga de la pared, y una cinta marca cada lugar adonde ha ido moneda.
The oldest customers have their own chair with a plaque, and no one else sits in it. || Los clientes más antiguos tienen su silla propia con una placa, y nadie más se sienta en ella.
Interest rates are posted in Roman numerals, which almost nobody reads. || Las tasas de interés se anuncian en números romanos, que casi nadie sabe leer.
Papers are never thrown away but folded into boats and stacked in the cellar. || Los papeles nunca se tiran, sino que se doblan en forma de barquito y se apilan en el sótano.
Anyone who drops a coin is made to pick it up while the whole room waits. || A quien se le cae una moneda se le hace recogerla mientras toda la sala espera.
A mechanical bird sings a short tune each time the vault is locked, and a slightly different one when it is unlocked. || Un pájaro mecánico canta una melodía corta cada vez que se cierra la cámara y otra algo distinta cuando se abre.
A hole in the floor is covered with a pane of glass, through which the lower strongroom glows faintly. || Un agujero del suelo está cubierto con un cristal, a través del cual brilla débilmente la cámara inferior.
A hand-cranked machine sorts coins by weight with a rattle that fills the whole hall. || Una máquina de manivela clasifica las monedas por peso con un traqueteo que llena toda la sala.
The ink is a deep red that dries to black over the course of a single day. || La tinta es de un rojo intenso que se vuelve negro a lo largo de un solo día.
A faded painting of the founder hangs above the desk, and its eyes follow only those who owe. || Un cuadro desvaído de quien fundó el lugar cuelga sobre el escritorio, y sus ojos solo siguen a quien debe.
Gloves are lent at the door to anyone who wishes to handle the larger coins. || En la puerta se prestan guantes a quien quiera manejar las monedas más grandes.
A thick book of blank pages sits on a shelf, and clerks claim it is for debts that have not happened yet. || Un grueso libro de páginas en blanco reposa en una estantería, y el personal dice que es para deudas que aún no han ocurrido.
A tiny coin is embedded in the floor in front of the counter, and it is bad luck to step on it. || Una monedita incrustada en el suelo ante el mostrador da mala suerte si se pisa.
The vault has a second, smaller door beside the large one, and nobody has ever seen it opened. || La cámara tiene una segunda puerta, más pequeña, junto a la grande, y nadie la ha visto abrir nunca.
A single lamp burns in the window all night, and no one ever sees it lit or put out. || Una sola lámpara arde toda la noche en la ventana, y nadie la ve nunca encenderse ni apagarse.
A basket of lost buttons sits by the door, and clerks say each one is a loan that was never repaid. || Un cesto de botones perdidos reposa junto a la puerta, y el personal dice que cada uno es un préstamo sin devolver.
Everything inside is labelled, including the labels, which carry the date of their own writing. || Todo está etiquetado, incluso las etiquetas, que llevan la fecha en que se escribieron.
The ceiling is painted with the signs of the year, and a clerk touches up one a week. || El techo está pintado con los signos del año, y cada semana se retoca uno.
A cat sleeps on the account books and is never moved, because the books are always warm. || Un gato duerme sobre los libros de cuentas y nunca lo mueven, porque los libros siempre están tibios.
"""

TRAITS_8["scribe"] = """
Sheets of every colour of paper hang from lines across the ceiling like laundry, drying slowly. || De cuerdas colgadas del techo penden hojas de papel de todos los colores, como ropa puesta a secar.
Ink is mixed fresh each morning from oak galls and iron, and the whole room smells faintly of rust. || La tinta se prepara cada mañana con agallas de roble y hierro, y toda la sala huele un poco a óxido.
A rack of seals hangs on the wall, and each hangs from a ribbon of a different colour. || De la pared cuelga un expositor de sellos, y cada uno pende de una cinta de distinto color.
A heavy wooden press holds yesterday's letters flat, and its screw squeals whenever it is turned. || Una pesada prensa de madera aplana las cartas de ayer, y su tornillo chirría cada vez que se gira.
A shelf of blotting sand in tiny jars is arranged by colour, from white to coppery red. || Una estantería de arena secante en tarritos está ordenada por color, del blanco al rojo cobrizo.
Quills lie in a bowl of water to keep them supple, and the bowl needs refilling by noon. || Las plumas reposan en un cuenco con agua para que no se resequen, y a mediodía hay que rellenarlo.
The writing desk slopes at a steep angle, and the lamp over it swings on a long chain. || El pupitre de escribir tiene una inclinación pronunciada, y la lámpara sobre él se balancea de una larga cadena.
A set of tiny brass weights keeps the paper flat, each one shaped like a different animal. || Un juego de pesitas de latón sujeta el papel, cada una con forma de un animal distinto.
Rolls of parchment stand in a barrel like umbrellas, and customers pick them by touch. || Rollos de pergamino se alzan en un barril como paraguas, y los clientes los eligen al tacto.
A window of thick green glass lights the desk, and everything written there seems a little underwater. || Una ventana de vidrio grueso y verde ilumina el pupitre, y todo lo que se escribe parece un poco sumergido.
Wax is heated in a small copper pan that is never allowed to cool entirely. || La cera se calienta en un pequeño cazo de cobre que nunca se deja enfriar del todo.
The floor is strewn with paper scraps that crackle underfoot like leaves. || El suelo está sembrado de recortes de papel que crujen al pisarlos como hojas secas.
Letters lie in pigeonholes marked with pictures instead of names, for the benefit of those who cannot read. || Las cartas esperan en casilleros marcados con dibujos en vez de nombres, para quienes no saben leer.
A glass jar of ink-stained thumbs of cork sits on the desk, each used once to test a nib. || Sobre el escritorio hay un tarro de cristal con deditos de corcho manchados de tinta, cada uno usado una vez para probar una plumilla.
Every document is read aloud once before it is sealed, and the room is asked to object now or never. || Todo documento se lee en voz alta una vez antes de sellarlo, y a la sala se le pide que se oponga ahora o nunca.
Quiet scratching continues all through the day, and when it stops, everyone looks up. || El rasgueo suave dura todo el día, y cuando se interrumpe todo el mundo levanta la vista.
Customers dictate in whispers, and the scribe repeats each word back at exactly the same volume. || Los clientes dictan en susurros, y quien escribe repite cada palabra con exactamente el mismo volumen.
The price of a letter is counted in lines, and the scribe's handwriting is suspiciously large. || El precio de una carta se cuenta por líneas, y la letra de quien escribe es sospechosamente grande.
Drafts are burned in the stove at dusk, and the room fills with the smell of scorched sentences. || Los borradores se queman en la estufa al anochecer, y la sala se llena de olor a frases chamuscadas.
A small stack of free postcards lies near the door for those who cannot afford a letter. || Junto a la puerta hay un montoncito de tarjetas gratis para quienes no pueden pagar una carta.
Anyone who drops a pen has to pick it up with the other hand, and everyone watches. || A quien se le cae una pluma le toca recogerla con la otra mano, y todo el mundo mira.
The scribe wears a visor of green silk and is never seen without it, even in the dark. || Quien escribe lleva una visera de seda verde y nunca se la quita, ni siquiera a oscuras.
Orders are taken on a long scroll that unwinds across the whole floor and is rolled up at night. || Los encargos se anotan en un largo rollo que se desenrolla por todo el suelo y se enrolla por la noche.
Before beginning a letter, the scribe asks the customer to describe the person it is for. || Antes de empezar una carta, quien escribe pide a quien encarga que describa a la persona a quien va dirigida.
Corrections are made with a tiny knife and a dab of chalk, never with a crossing-out. || Las correcciones se hacen con un cuchillito y un toque de tiza, nunca con un tachón.
The sign on the desk reads 'Mistakes are free, but only the first one'. || El cartel del escritorio dice: 'Los errores son gratis, pero solo el primero'.
Visitors must place their hands flat on the table before giving a name, and the scribe says it is for honesty. || Los visitantes han de apoyar las manos planas en la mesa antes de dar su nombre, y quien escribe dice que es por honradez.
Every letter is signed twice, once with the customer's name and once with a tiny drawing of the scribe's hand. || Cada carta se firma dos veces, una con el nombre de quien encarga y otra con un dibujito de la mano de quien escribe.
Whistling is allowed, but only the tune the scribe is humming at the time. || Se puede silbar, pero solo la melodía que esté tarareando quien escribe en ese momento.
The walls are papered with discarded drafts, and some of them are lovely. || Las paredes están empapeladas con borradores descartados, y algunos son preciosos.
A framed alphabet in a dozen scripts hangs by the door, and visitors like to guess the last one. || Junto a la puerta cuelga enmarcado un alfabeto en una docena de escrituras, y a los visitantes les gusta adivinar la última.
The smell of paste and warm paper is so homely that people ask for a pen before they know whom to write to. || El olor a engrudo y a papel tibio es tan hogareño que la gente pide una pluma antes de saber a quién escribir.
A cabinet of tiny drawers holds nibs, pounce, pins and, according to the label, 'odds and promises'. || Un armario de cajoncitos guarda plumillas, polvo de sandáraca, alfileres y, según la etiqueta, 'cabos sueltos y promesas'.
Dried flowers are pressed between pages in a great book on the counter, each one dated. || Entre las páginas de un gran libro sobre el mostrador hay flores secas prensadas, cada una con su fecha.
A line of glass vials holds every kind of ink, and a few of them are labelled with unsettling colours. || Una fila de frascos de cristal contiene todas las tintas, y algunos llevan etiquetas de colores inquietantes.
A great quill as long as a forearm stands in a stand, the gift of someone who wrote a famous letter here. || Una pluma enorme, tan larga como un antebrazo, reposa en un soporte, regalo de alguien que escribió aquí una carta famosa.
The door has a letter slot with a little brass lid, and it clacks all day. || La puerta tiene una ranura para cartas con tapita de latón, y chasquea todo el día.
Postcards of faraway places are pinned in rows above the desk, each addressed to nobody. || Sobre el pupitre hay postales de lugares lejanos clavadas en hileras, todas dirigidas a nadie.
Candles of different heights stand along the desk, and each is lit for a different kind of message. || A lo largo del pupitre hay velas de diferentes alturas, y cada una se enciende para una clase de mensaje.
A faded map of imaginary lands hangs on the wall, drawn in idle moments by whoever works here. || En la pared hay un mapa desvaído de tierras imaginarias, dibujado en ratos libres por quien trabaja aquí.
A stuffed raven stands on the counter with a quill in its beak, and nobody explains why. || Un cuervo disecado sobre el mostrador sostiene una pluma en el pico, y nadie explica por qué.
The lamp over the desk flickers whenever a sentence is false, and the scribe pretends not to notice. || La lámpara sobre el escritorio titila cuando una frase es falsa, y quien escribe finge no notarlo.
One ink bottle is kept sealed with wax and is never used, and it is dusted every morning. || Un tintero se mantiene sellado con cera y nunca se usa, y se le quita el polvo cada mañana.
A small brass bell on the desk is rung whenever a letter is finished, and a dog outside barks in answer. || Una campanilla de latón sobre el escritorio se toca cada vez que se termina una carta, y un perro de fuera ladra en respuesta.
The clock on the wall runs backwards, and the scribe uses it to date the letters of the past. || El reloj de la pared va hacia atrás, y quien escribe lo usa para fechar las cartas del pasado.
Lines of tiny writing run along the baseboards, in an alphabet nobody here can read. || Líneas de escritura diminuta recorren los zócalos, en un alfabeto que nadie aquí sabe leer.
The ink dries so fast here that customers have to be warned not to hesitate mid-word. || La tinta se seca aquí tan deprisa que se avisa a los clientes de que no duden en mitad de una palabra.
A stack of blank envelopes is kept for people who just want to hold a letter that no one has written. || Una pila de sobres en blanco espera a quienes solo desean sostener una carta que nadie ha escrito.
A small chest is locked with three keys, and customers say it holds the letters nobody dared send. || Un arcón pequeño se cierra con tres llaves, y los clientes dicen que guarda las cartas que nadie se atrevió a enviar.
The desk has a drawer that never opens in the morning, and then opens by itself in the evening. || El escritorio tiene un cajón que nunca se abre por la mañana y se abre solo por la tarde.
A single feather floats in a jar of ink, and it has not sunk in all the years it has been there. || Una pluma flota en un tarro de tinta, y no se ha hundido en todos los años que lleva ahí.
A bundle of letters tied with string hangs from a hook, marked 'ask me tomorrow'. || De un gancho cuelga un haz de cartas atado con cordel, rotulado 'pregúntame mañana'.
A long strip of ruled paper runs along the wall like a measuring tape, and customers are measured against it for amusement. || Una larga tira de papel pautado corre por la pared como una cinta métrica, y se mide a los clientes con ella por diversión.
The scribe keeps a pot of tea at the left hand and a pot of ink at the right, and never confuses them. || Quien escribe tiene una tetera a la izquierda y un tintero a la derecha, y jamás los confunde.
A brass lamp throws a circle of warm light exactly the size of a sheet of paper. || Una lámpara de latón proyecta un círculo de luz cálida del tamaño exacto de una hoja de papel.
A wooden box of scraps bears the label 'sentences not yet used', and customers are invited to borrow one. || Una caja de madera con recortes lleva la etiqueta 'frases aún sin usar', y se invita a los clientes a tomar prestada una.
A neat row of stamps on the counter is labelled in a language that is mostly flourish. || Una pulcra hilera de sellos sobre el mostrador está rotulada en una lengua que es sobre todo adorno.
A pile of blotted pages is kept to dry in the sun on the windowsill, and the cat is forbidden to lie on it. || Un montón de páginas manchadas se seca al sol en el alféizar, y se prohíbe al gato tumbarse en él.
A tiny hourglass beside the inkwell measures how long a customer may hesitate before the price goes up. || Un reloj de arena diminuto junto al tintero mide cuánto puede dudar quien encarga antes de que suba el precio.
"""

TRAITS_8["library"] = """
A spiral staircase of iron winds up through the middle of the room, and each step creaks a different note. || Una escalera de caracol de hierro sube por el centro de la sala, y cada peldaño cruje con una nota distinta.
Ladders hang from brass rails on every wall, and a good hand can cross the whole room without touching the floor. || De rieles de latón cuelgan escaleras por todas las paredes, y quien tenga buen pulso puede cruzar la sala sin pisar el suelo.
The shelves are labelled with small enamel plaques that use no numbers, only drawings of animals. || Los estantes llevan placas de esmalte sin números, solo con dibujos de animales.
A great globe stands in the middle, so worn at the equator that the oceans have been repainted twice. || Un gran globo terráqueo ocupa el centro, tan gastado en el ecuador que se han repintado dos veces los océanos.
Reading desks are fitted with tiny sloped lecterns that tilt, and each one is carved with a different bird. || Los pupitres de lectura tienen atriles inclinables, y cada uno está tallado con un pájaro distinto.
Heavy curtains cover every window, and they are drawn open only for an hour, at noon, to let the dust be seen. || Pesadas cortinas cubren las ventanas, y solo se abren una hora, a mediodía, para que se vea el polvo.
Armchairs have been worn into the shapes of the people who sit in them most, and visitors are shy of sitting there. || Los sillones han tomado la forma de quienes más se sientan en ellos, y los visitantes se muestran tímidos para ocuparlos.
A long table of dark wood bears hundreds of tiny scratches, and a magnifying glass is chained to it for reading them. || Una larga mesa de madera oscura lleva cientos de arañazos diminutos, y una lupa atada con cadena sirve para leerlos.
Below the lamp on each desk there is a little brass dish, and visitors are asked to leave a pressed leaf in it. || Bajo la lámpara de cada pupitre hay un platito de latón, y se pide a los visitantes que dejen en él una hoja prensada.
An old harp stands unused in one corner, and the librarian says it is there to keep the books company. || Un arpa vieja descansa en un rincón sin usarse, y quien lleva la biblioteca dice que está para hacer compañía a los libros.
A rolling cart carries tomorrow's returned books through the rooms, and its squeak is the only clock anyone trusts. || Un carrito va llevando por las salas los libros devueltos, y su chirrido es el único reloj en que se confía.
A fireplace takes up one wall but has never been lit, and a sign explains why in only one word. || Una chimenea ocupa una pared pero nunca se ha encendido, y un cartel explica por qué con una sola palabra.
The air smells of paper, wax and dust, and in the corner of the room it smells of a faraway spice. || El aire huele a papel, cera y polvo, y en un rincón de la sala huele a una especia lejana.
Light falls through a high window in a single golden shaft that crosses the room and slowly climbs the shelves. || La luz entra por una ventana alta en un único rayo dorado que cruza la sala y trepa despacio por los estantes.
The silence is so thick that some visitors cough just to prove that the place is real. || El silencio es tan espeso que algunos visitantes tosen solo para comprobar que el lugar es real.
Pages whisper faintly when nobody is reading, and the librarian insists it is the draught. || Las páginas susurran un poco cuando nadie lee, y quien lleva la biblioteca insiste en que es la corriente.
The lamps are all lit from a single flame, passed from wick to wick, and put out in the same order. || Las lámparas se encienden todas de una sola llama, que pasa de mecha en mecha, y se apagan en el mismo orden.
An hourglass on the desk turns itself each evening, and the librarian turns it back before closing. || Un reloj de arena del escritorio se da la vuelta solo cada tarde, y quien lleva la biblioteca lo devuelve a su sitio antes de cerrar.
A soft ticking runs through the walls, though there are no clocks, and visitors learn to tell the hour by it. || Un tictac suave recorre las paredes, aunque no hay relojes, y los visitantes aprenden a saber la hora por él.
A faint scent of vanilla rises from the oldest books, which the librarian calls the sweetness of age. || Un leve aroma a vainilla sube de los libros más viejos, que quien lleva la biblioteca llama la dulzura de los años.
Candles are forbidden, and the glass lanterns are all scented with something that keeps moths away. || Las velas están prohibidas, y los faroles de cristal huelen a algo que mantiene lejos a las polillas.
The floorboards are covered with felt, so that the only footsteps are the librarian's. || El suelo está cubierto de fieltro, de modo que los únicos pasos que se oyen son los de quien lleva la biblioteca.
Visitors are asked to wash their hands in a basin by the door and to dry them on a cloth that smells of lavender. || Se pide a los visitantes que se laven las manos en una jofaina junto a la puerta y las sequen con un paño que huele a lavanda.
Reading aloud is permitted only in the corner by the stove, and the corner is always full. || Solo se puede leer en voz alta en el rincón de la estufa, y el rincón siempre está lleno.
A visitor who brings a book is asked to leave another in exchange, and a shelf is kept for these swaps. || A quien trae un libro se le pide que deje otro a cambio, y hay un estante reservado para esos trueques.
Every returned book is passed through the librarian's hands and given a small pat on the spine. || Cada libro devuelto pasa por las manos de quien lleva la biblioteca y recibe una palmadita en el lomo.
A sign says that a book may be borrowed for a week, a month or a lifetime, and the last is the most popular. || Un cartel dice que un libro puede prestarse por una semana, un mes o una vida, y la última es la más popular.
No one may carry more than three volumes at a time, and a small tray is provided for those who try. || Nadie puede llevar más de tres volúmenes a la vez, y hay una bandeja para quienes lo intentan.
Visitors sign their names on a long roll, and the roll is stored behind the oldest shelf. || Los visitantes firman en un largo rollo, que se guarda tras el estante más antiguo.
The librarian greets every newcomer with a short test of their favourite subject and rewards the right answers with a sweet. || Quien lleva la biblioteca recibe a cada recién llegado con una pregunta breve sobre su tema favorito y premia las respuestas acertadas con un dulce.
A box of spectacles stands by the door for anyone who forgot their own, and each pair is slightly wrong. || Una caja de gafas junto a la puerta sirve a quien olvidó las suyas, y cada par está un poco desajustado.
Bookmarks of coloured silk are lent out freely, and those that are not returned are said to turn up inside other books. || Se prestan marcapáginas de seda de colores, y los que no se devuelven aparecen, dicen, dentro de otros libros.
Anyone found asleep over a book is covered with a blanket and left to finish the chapter in dreams. || A quien se duerme sobre un libro se le echa una manta y se le deja terminar el capítulo en sueños.
Speaking aloud is allowed only to ask a question, and every answer is given in a whisper. || Solo se puede hablar en voz alta para hacer una pregunta, y toda respuesta se da en un susurro.
A glass case holds the library's smallest book, which is read with a lens and is rumoured to be a single poem. || Una vitrina guarda el libro más pequeño de la biblioteca, que se lee con lupa y se rumorea que es un solo poema.
A whole shelf is given over to books that have lost their last pages, and visitors are encouraged to write the endings. || Un estante entero está dedicado a libros a los que les faltan las últimas páginas, y se anima a los visitantes a escribir los finales.
Maps hang from rods in a back room, and each one is shown only on the day of the week it was drawn. || En una sala del fondo cuelgan mapas de varillas, y cada uno se muestra solo el día de la semana en que se dibujó.
A cabinet of pressed flowers and insects sits beside a cabinet of pressed poems, and nobody has asked why. || Un armario de flores e insectos prensados está junto a otro de poemas prensados, y nadie ha preguntado por qué.
There is a shelf of books whose titles are written in different inks that change colour with the season. || Hay un estante de libros cuyos títulos están escritos en tintas que cambian de color con la estación.
A tiny room behind a sliding panel holds only picture books, and a low chair for anyone who has forgotten how to read. || Tras un panel corredizo hay una salita con solo libros ilustrados, y una silla baja para quien ha olvidado cómo se lee.
An enormous atlas lies open on a table of its own, and pages are turned only at sunrise. || Un enorme atlas yace abierto en una mesa propia, y sus páginas solo se pasan al amanecer.
The catalogue is a chest of tiny drawers, and each card is written in a different hand. || El catálogo es un cofre de cajoncitos, y cada ficha está escrita con una letra distinta.
A collection of pocket almanacs from past years covers a whole wall, and people consult them for weather that has already happened. || Una colección de almanaques de bolsillo de años pasados cubre una pared, y se consultan para saber el tiempo que ya hizo.
A shelf of handwritten recipes sits beside the poetry, and no one will say which is the more dangerous. || Un estante de recetas manuscritas está junto a la poesía, y nadie dice cuál de las dos es más peligrosa.
A stuffed owl on the highest shelf is said to have read every book below it, and is dusted accordingly. || Una lechuza disecada en el estante más alto ha leído, se dice, todos los libros de abajo, y se le quita el polvo en consecuencia.
A velvet rope encloses a single chair, and the librarian says it is for a reader who is late. || Un cordón de terciopelo rodea una sola silla, y quien lleva la biblioteca dice que es para alguien que llega tarde.
One shelf is always slightly warm to the touch, and the books on it are the ones people ask for most. || Un estante siempre está un poco tibio al tacto, y sus libros son los que más se piden.
A bookworm made of brass crawls along a groove in the counter and is wound up each morning. || Un gusano de latón repta por una ranura del mostrador y se le da cuerda cada mañana.
The back wall is a mirror that shows the library as it will look in a hundred years, with more shelves. || La pared del fondo es un espejo que muestra la biblioteca como será dentro de cien años, con más estantes.
The ceiling is painted with a night sky that slowly rotates, and visitors are warned not to stare for too long. || El techo está pintado con un cielo nocturno que gira despacio, y se advierte a los visitantes que no lo miren demasiado.
A polite sign asks that the books not be read in the corner by the window, since they have been known to read back. || Un cartel cortés pide que no se lean libros en el rincón de la ventana, porque se sabe que responden leyendo.
A tame crow carries slips of paper between desks, and readers say it never loses one. || Un cuervo manso lleva papelitos de pupitre en pupitre, y los lectores dicen que nunca pierde ninguno.
A door at the end of the longest aisle is always locked, and a bowl of fresh apples is left in front of it. || Una puerta al final del pasillo más largo está siempre cerrada con llave, y ante ella se deja un cuenco de manzanas frescas.
Shelves of green glass hold the oldest scrolls, and the reflections of passers-by drift across them like fish. || En estantes de vidrio verde reposan los rollos más antiguos, y los reflejos de quienes pasan se deslizan sobre ellos como peces.
An old book sits chained to a lectern in the hall, and it falls open on a different page for every visitor. || Un libro viejo está encadenado a un atril en el vestíbulo, y se abre por una página distinta para cada visitante.
"""

TRAITS_8["mage"] = """
The lamps burn with a pale blue flame that gives off no heat and no smoke. || Las lámparas arden con una llama azul pálida que no da calor ni humo.
A cloud of tiny sparks drifts lazily near the ceiling, and it parts politely when anyone enters. || Una nube de chispitas flota perezosa junto al techo, y se aparta con cortesía cuando alguien entra.
The air hums faintly, like a plucked string that never quite stops, and visitors feel it in their teeth. || El aire zumba débilmente, como una cuerda pulsada que nunca termina de callar, y los visitantes lo sienten en los dientes.
It smells of thunderstorm and cinnamon, and the smell grows stronger whenever a question is asked. || Huele a tormenta y a canela, y el olor se intensifica cada vez que alguien hace una pregunta.
Every candle burns a different colour, and visitors are warned that none of them is for decoration. || Cada vela arde de un color distinto, y se avisa a los visitantes de que ninguna es de adorno.
A soft chime sounds in the walls each time a door opens, and the pitch depends on who has entered. || Un tañido suave suena en las paredes cada vez que se abre una puerta, y el tono depende de quien haya entrado.
Dust motes hang in the air without falling and form slowly turning patterns near the windows. || Las motas de polvo quedan suspendidas sin caer y dibujan figuras que giran despacio junto a las ventanas.
Small flashes of coloured light flicker behind the shutters at night, always in the same order. || Por la noche pequeños destellos de colores parpadean tras los postigos, siempre en el mismo orden.
A faint smell of ozone and burnt hair lingers on the stairs, and nobody remarks on it any more. || Un leve olor a ozono y pelo quemado persiste en la escalera, y ya nadie lo comenta.
Whispers can sometimes be heard from the walls, saying numbers, until someone shushes them. || A veces se oyen en las paredes susurros que dicen números, hasta que alguien los manda callar.
Shelves of bottled lightning, each in a jar with a cork stopper, hum faintly in a row. || Estantes con rayos embotellados, cada uno en un tarro con tapón de corcho, zumban débilmente en hilera.
A long table is covered in half-finished devices, each labelled 'do not touch' in a different hand. || Una larga mesa está cubierta de artefactos a medio terminar, cada uno con la etiqueta 'no tocar' en una letra distinta.
A glass dome in the middle of the room holds a small thundercloud that is fed with a spoonful of water each morning. || Una campana de cristal en medio de la sala encierra una pequeña nube de tormenta que se alimenta con una cucharada de agua cada mañana.
A suit of armour stands in the corner and is said to turn its head a little when someone speaks of the weather. || Una armadura se alza en un rincón y, según dicen, vuelve un poco la cabeza cuando alguien habla del tiempo.
The staircase has seven steps on the way up and nine on the way down, and visitors learn to count both. || La escalera tiene siete peldaños al subir y nueve al bajar, y los visitantes aprenden a contar ambos.
A grand brass astrolabe takes up an entire table, and it is turned each noon by a hand that nobody sees. || Un gran astrolabio de latón ocupa una mesa entera, y cada mediodía lo gira una mano que nadie ve.
A tall mirror shows the room slightly differently from how it is: the chairs are always better arranged. || Un alto espejo muestra la sala algo distinta de como es: las sillas siempre están mejor colocadas.
Chalk diagrams cover every floor tile, and visitors are asked to walk on the grey tiles only. || Diagramas de tiza cubren cada baldosa del suelo, y se pide a los visitantes que pisen solo las grises.
The desk is made of a single piece of black glass, and a visitor's reflection in it is seen a moment late. || El escritorio es de una sola pieza de cristal negro, y el reflejo de quien se asoma se ve un instante tarde.
A stuffed lizard with six legs sits on a cushion, and the head of the house calls it a mistake of nature. || Un lagarto disecado de seis patas descansa en un cojín, y quien dirige la casa lo llama un error de la naturaleza.
A heavy wooden chest stands against the wall, tied with three ribbons, and no one has seen it opened. || Un pesado arcón de madera se apoya en la pared, atado con tres cintas, y nadie lo ha visto abrir.
A cabinet full of tiny bottles is labelled by the feeling they bring, rather than by what is inside. || Un armario lleno de frasquitos está etiquetado por el sentimiento que producen, no por lo que contienen.
A row of small brass bells hangs from the ceiling, and they ring whenever someone tells a lie nearby. || Una hilera de campanillas de latón cuelga del techo y suena cuando alguien miente cerca.
An old broom leans in the corner and sweeps the floor whenever the room has been quiet too long. || Una escoba vieja se apoya en un rincón y barre el suelo cuando la sala ha estado callada demasiado tiempo.
Visitors are asked to say their name aloud at the threshold, and the door will not open until they do. || Se pide a los visitantes que digan su nombre en voz alta en el umbral, y la puerta no se abre hasta que lo hacen.
Anyone entering must leave their shadow on a hook, and it is returned, slightly wrinkled, on the way out. || Quien entra debe dejar su sombra en un gancho, y se la devuelven, algo arrugada, al salir.
Tea is served in cups that refill themselves once, and exactly once, per visit. || El té se sirve en tazas que se rellenan solas una vez, y solo una, por visita.
Questions are written on slips of paper and fed to a brass mouth in the wall, and answers come back an hour later. || Las preguntas se escriben en papelitos y se echan a una boca de latón en la pared, y las respuestas vuelven una hora después.
Pointing is considered rude, and a small mechanical hand slaps the wrists of those who do it. || Señalar se considera de mala educación, y una manita mecánica da un cachete a quien lo hace.
The head of the house wears gloves of a different colour for each topic of conversation. || Quien dirige la casa lleva guantes de distinto color para cada tema de conversación.
A small hand-lettered sign requests that no one thank the house aloud, as it tends to take it personally. || Un cartelito escrito a mano pide que nadie dé las gracias en voz alta a la casa, porque tiende a tomárselo a pecho.
Prices are quoted in a mix of coins and favours, and the favours are the part to read carefully. || Los precios se dan en una mezcla de monedas y favores, y lo que hay que leer con atención son los favores.
At sunset, all the lamps are dimmed, and the head of the house recites a short poem to the stairs. || Al ponerse el sol se atenúan todas las lámparas, y quien dirige la casa recita un poema corto a la escalera.
A rule is posted that no spell may be cast on the premises that cannot be undone before supper. || Un cartel dice que no se puede lanzar en la casa ningún hechizo que no pueda deshacerse antes de la cena.
Customers are asked to switch off their own luck before entering, by turning their pockets inside out. || Se pide a los clientes que apaguen su propia suerte antes de entrar, dando la vuelta a los bolsillos.
Everything is labelled in two languages, one of which is nobody's. || Todo está rotulado en dos lenguas, una de las cuales no es de nadie.
Doors lead to slightly different rooms depending on the time of day, and the head of the house never explains. || Las puertas llevan a salas ligeramente distintas según la hora del día, y quien dirige la casa nunca lo explica.
A little rain falls in one corner of the ceiling and the carpet beneath is always dry. || Una lluvia fina cae en un rincón del techo, y la alfombra de debajo siempre está seca.
The floor sometimes tilts a degree or so, and everyone is trained to ignore it. || El suelo se inclina a veces un grado, y todo el mundo está entrenado para ignorarlo.
A drawer of unsent letters slowly fills up and, some mornings, quietly empties itself. || Un cajón de cartas sin enviar se va llenando y, algunas mañanas, se vacía por sí mismo, en silencio.
Small objects left on the table wander a few inches overnight, and bets are placed on where they will end up. || Los objetos pequeños dejados en la mesa vagan unos dedos durante la noche, y se apuesta por dónde acabarán.
The temperature drops sharply for a moment each time the head of the house says 'perhaps'. || La temperatura baja de golpe un momento cada vez que quien dirige la casa dice 'quizá'.
Shadows in the corners do not quite match the objects that cast them, and one of them waves. || Las sombras de los rincones no coinciden del todo con los objetos que las proyectan, y una de ellas saluda.
Every clock in the house tells a different hour, and the head of the house says the right one is the average. || Cada reloj de la casa marca una hora distinta, y quien dirige la casa dice que la correcta es el promedio.
A feather falls from the ceiling at the exact moment someone makes a promise, and is always collected. || Una pluma cae del techo en el instante en que alguien hace una promesa, y siempre se recoge.
An empty birdcage hangs near the window, and every so often it sings. || Una jaula vacía cuelga junto a la ventana, y de vez en cuando canta.
The ink in the pens changes colour according to the mood of the writer. || La tinta de las plumas cambia de color según el ánimo de quien escribe.
A single coin sits on a velvet cloth, and everyone who looks at it sees heads, regardless of the angle. || Una moneda reposa sobre un paño de terciopelo, y todo el que la mira ve cara, desde cualquier ángulo.
A bowl of clear water on the table shows the face of whoever is thinking hardest in the room. || Un cuenco de agua clara sobre la mesa muestra el rostro de quien piensa con más fuerza en la sala.
The portrait over the hearth is blank except on days when someone interesting is due to arrive. || El retrato sobre la chimenea está en blanco, salvo los días en que está por llegar alguien interesante.
Little paper stars drift down from the ceiling now and then and burn out an inch above the floor. || De vez en cuando caen del techo estrellitas de papel que se consumen a un palmo del suelo.
The hearth burns green on certain days, and the head of the house refuses to say which. || La chimenea arde en verde ciertos días, y quien dirige la casa se niega a decir cuáles.
Visitors are handed a small lantern that glows only when its holder tells the truth. || A los visitantes se les entrega un farolillo que solo brilla cuando quien lo lleva dice la verdad.
A tall hat hangs on a hook, and every visitor feels an urge to try it on and then thinks better of it. || Un sombrero alto cuelga de un gancho, y todo visitante siente ganas de probárselo y luego lo piensa mejor.
Spare keys for rooms that do not exist are kept on a ring by the door, and sold by the dozen. || Junto a la puerta hay un aro con llaves de cuartos que no existen, y se venden por docenas.
The staircase handrail is warm, and it feels as though it holds your hand a moment longer than necessary. || El pasamanos de la escalera está tibio, y da la impresión de que sujeta la mano un momento más de lo necesario.
A shelf of potions is arranged by smell, and a hand-lettered card warns that the lavender one is not for drinking. || Un estante de pociones está ordenado por olor, y una tarjeta escrita a mano advierte que la de lavanda no se bebe.
A pair of spectacles on a stand is lent to anyone who wishes to see the room as it really is, and few ask twice. || Unas gafas sobre un soporte se prestan a quien quiera ver la sala como es de verdad, y pocos las piden dos veces.
A cat with a faint glow in its fur sleeps on the warmest shelf and is never disturbed. || Un gato con un leve resplandor en el pelo duerme en el estante más cálido y nadie lo molesta.
The doorbell plays a different tune for each visitor, and none of them has ever been the same. || El timbre toca una melodía distinta para cada visitante, y ninguna se ha repetido.
The windowpanes frost over in patterns of ferns at midsummer, and are wiped clean at dusk. || Los cristales se cubren de escarcha en dibujos de helechos en pleno verano, y se limpian al atardecer.
Every spoon is bent in a slightly different direction, which the head of the house calls hospitality. || Cada cuchara está doblada en una dirección distinta, lo que quien dirige la casa llama hospitalidad.
"""

TRAITS_8["stables"] = """
The horses stand with their heads turned toward the door, as if they were waiting for a particular guest. || Los caballos están con la cabeza vuelta hacia la puerta, como si esperaran a alguien en particular.
Every stall has a little brass lamp that is lit when the animal is unwell, and a glance down the row shows which. || Cada cuadra tiene una lamparita de latón que se enciende cuando el animal está mal, y de un vistazo se ve cuál.
A blind old donkey stands at the end of the row and is greeted by every visitor with a pat. || Un burro viejo y ciego se planta al final de la fila, y todo visitante lo saluda con una palmada.
Ponies are kept in a separate yard and are, the ostler says, far too intelligent to be trusted. || Los ponis se guardan en un patio aparte y, según quien cuida las cuadras, son demasiado listos para fiarse.
A piebald mule watches every newcomer from the loft window and looks away if stared at. || Una mula pinta observa a todo recién llegado desde la ventana del pajar y aparta la vista si se la mira.
The water in the troughs is always warm, so that the animals drink willingly in winter. || El agua de los abrevaderos siempre está tibia, para que los animales beban a gusto en invierno.
Three barn cats stalk the rafters, each tolerated by a different horse. || Tres gatos de granja merodean por las vigas, cada uno tolerado por un caballo distinto.
A pair of geese guard the yard and honk once at everyone who enters, and never again. || Un par de gansos vigila el patio y grazna una vez a cada persona que entra, y nunca más.
Each animal has a ribbon in its mane, and the colour tells which feed it prefers. || Cada animal lleva una cinta en la crin, y el color indica qué pienso prefiere.
Bits and bridles hang in neat rows by size, and each is polished until it reflects a lantern flame. || Bocados y bridas cuelgan en hileras ordenadas por tamaño, y cada uno está pulido hasta reflejar la llama de un farol.
A small flock of doves lives in the rafters and rises as one whenever a horse is led out. || Una pequeña bandada de palomas vive en las vigas y se alza a una cuando sacan a un caballo.
The smell of hay, leather and horse sweat is so strong that it follows visitors home. || El olor a heno, cuero y sudor de caballo es tan fuerte que sigue a los visitantes hasta su casa.
A soft chorus of snorts and stamping rises at feeding time and falls silent when the bucket is set down. || A la hora de la comida se alza un coro suave de resoplidos y patadas que calla cuando se posa el cubo.
Horseshoes ring on the cobbles of the yard in a rhythm that the ostler can read like a letter. || Las herraduras suenan sobre los adoquines del patio con un ritmo que quien cuida las cuadras lee como una carta.
A fresh scent of cut grass drifts from the loft, where the hay is stacked in neat blocks. || Un olor fresco a hierba cortada baja del pajar, donde el heno se apila en bloques ordenados.
A deep warmth fills the barn on cold mornings, and the rafters drip with the breath of the animals. || Un calor profundo llena el establo las mañanas frías, y las vigas gotean con el aliento de los animales.
The ostler sings a low lullaby to the foals each evening, and the older horses sway along. || Quien cuida las cuadras canta una nana grave a los potros cada tarde, y los caballos mayores se mecen al compás.
The clatter of a pail on a stone floor is answered by every horse in the building. || El estruendo de un cubo sobre el suelo de piedra lo responden todos los caballos del edificio.
A long row of saddles rests on wooden frames, each tagged with a name and a day of the week. || Una larga hilera de sillas reposa en soportes de madera, cada una con una etiqueta de nombre y de día de la semana.
The stall doors are painted in bright stripes, and each pattern was chosen by the horse inside, or so it is claimed. || Las puertas de las cuadras están pintadas con franjas vivas, y cada dibujo lo eligió el caballo de dentro, o eso se dice.
A great wheel of iron stands in the yard for testing the strength of harness, and visitors like to spin it. || Una gran rueda de hierro en el patio sirve para probar la fuerza de los arreos, y a los visitantes les gusta hacerla girar.
A chalkboard lists which animals are fed, watered and walked, with a tick for each task. || Una pizarra anota qué animales han comido, bebido y paseado, con una marca por cada tarea.
A brass bell hangs by every door and is rung by the animal itself, on a rope, when it wants to go out. || Una campanilla de latón cuelga junto a cada puerta, y el propio animal la toca con una cuerda cuando quiere salir.
Blankets are stacked on a high shelf, each stitched with the initials of the horse it belongs to. || Las mantas se apilan en un estante alto, cada una bordada con las iniciales del caballo al que pertenece.
Horse brasses of many designs gleam on a board by the door, each given by a rider who went on. || Adornos de latón con distintos dibujos brillan en un tablero junto a la puerta, cada uno regalo de alguien que montaba y siguió viaje.
Straw is laid fresh in the stalls every morning and the old straw is carried out in a procession of barrows. || La paja se cambia cada mañana en las cuadras, y la vieja sale en una procesión de carretillas.
A hay loft ladder is worn into a gentle curve by decades of boots. || La escalera del pajar está curvada suavemente por décadas de botas.
A saddle-maker's bench stands in a corner, strewn with awls, needles and unfinished straps. || En un rincón hay un banco de guarnicionería, sembrado de leznas, agujas y correas a medio hacer.
A sign says that horses are treated as guests and guests are treated as horses, and nobody objects. || Un cartel dice que los caballos se tratan como huéspedes y los huéspedes como caballos, y nadie protesta.
Visitors are asked to offer an apple to the first horse they meet, who is called 'the doorman'. || Se pide a los visitantes que ofrezcan una manzana al primer caballo que encuentren, al que llaman 'portero'.
An animal that is unhappy is allowed to walk out into the yard for a day, and no one will stop it. || Un animal descontento puede salir al patio un día entero, y nadie se lo impide.
A line is chalked across the yard, and nobody crosses it with a whip in hand. || Una línea de tiza cruza el patio, y nadie la pasa con un látigo en la mano.
Every animal is brushed to the same tune, and the tune changes with the season. || Todo animal se cepilla con la misma melodía, y la melodía cambia con la estación.
Boots must be wiped on a straw mat before entering the tack room, and the mat is replaced weekly. || Hay que limpiarse las botas en una estera de paja antes de entrar en la guarnicionería, y la estera se cambia cada semana.
Foals are named after a plant of the season in which they were born, and the board of names goes back a century. || Los potros reciben el nombre de una planta de la estación en que nacieron, y el tablero de nombres se remonta a un siglo.
A strict rule forbids shouting inside the barn, and even the dogs are said to whisper. || Una regla estricta prohíbe gritar en el establo, y se dice que hasta los perros susurran.
Carrots are sold at the door in bundles tied with ribbon, for visitors to feed to any horse that asks. || En la puerta se venden zanahorias en manojos atados con cinta, para dárselas al caballo que las pida.
The gate to the yard has two latches, one high and one low, and horses can open only the high one. || La puerta del patio tiene dos pestillos, uno alto y uno bajo, y los caballos solo saben abrir el alto.
A horse made of painted wood stands in the yard and is saddled each morning, in case a ghost wishes to ride. || En el patio hay un caballo de madera pintada que se ensilla cada mañana, por si un fantasma quiere montar.
A hay bale in the corner is never moved, and moss grows on it. || Una paca de heno en un rincón nunca se mueve, y le crece musgo.
An ancient saddle hangs on a peg, too small for any horse that lives here and too large for any pony. || Una silla muy antigua cuelga de una percha, demasiado pequeña para cualquier caballo de aquí y demasiado grande para un poni.
A single white horse is kept in the last stall and is never ridden, only talked to. || Un caballo blanco ocupa la última cuadra y nunca se monta, solo se le habla.
A stone mounting block carved with strange runes stands in the yard, and the runes seem to change with the weather. || Un poyo de piedra para montar, tallado con runas extrañas, se alza en el patio, y las runas parecen cambiar con el tiempo.
A brass horseshoe nailed above the door is said to keep any horse from being startled by anything under it. || Una herradura de latón clavada sobre la puerta evita, se dice, que cualquier caballo se espante bajo ella.
A pair of old boots stands by the door, always polished, never claimed. || Un par de botas viejas aguarda junto a la puerta, siempre lustradas y nunca reclamadas.
Dust never settles on the central beam, whatever the weather. || El polvo nunca se posa en la viga central, haga el tiempo que haga.
A tame crow sits on the weather vane and calls out the name of every horse that arrives. || Un cuervo manso se posa en la veleta y canta el nombre de cada caballo que llega.
The horses seem to line up by size whenever a stranger enters, and nobody has ever seen it done. || Los caballos parecen alinearse por tamaño cuando entra alguien desconocido, y nadie lo ha visto hacer.
A very old ram wanders the yard with a bell on his neck and is treated as the unofficial overseer. || Un carnero muy viejo con campanilla al cuello vaga por el patio y se le trata como capataz oficioso.
Each stall door carries a small chalk drawing that the horse is said to have chosen for itself. || Cada puerta de cuadra lleva un dibujo de tiza que, según dicen, eligió el propio caballo.
A rack of old horseshoes by the door is labelled with the dates and destinations of every journey they made. || Un colgador de herraduras viejas junto a la puerta está rotulado con las fechas y los destinos de cada viaje que hicieron.
The ostler talks to the animals in a low rumble that sounds like no language, and they seem to understand. || Quien cuida las cuadras habla a los animales con un rumor grave que no suena a ninguna lengua, y parecen entenderlo.
A small brass plaque on every post records the names of those who have paid for the straw that winter. || Una pequeña placa de latón en cada poste recoge los nombres de quienes han pagado la paja de ese invierno.
A big iron ring in the yard wall is polished by hands and used to tie nothing at all. || Una gran argolla de hierro en la pared del patio la pulen las manos y no sirve para atar nada.
Horse blankets drying on a line across the yard look like a row of bright, patient flags. || Las mantas de los caballos, puestas a secar en una cuerda a lo ancho del patio, parecen una hilera de banderas vivas y pacientes.
A great stone trough is carved with a horse's head at one end and a very smug fish at the other. || Un gran abrevadero de piedra está tallado con una cabeza de caballo en un extremo y un pez muy engreído en el otro.
Horses here are fed in order of age, and the oldest is served by hand. || Aquí se da de comer a los caballos por orden de edad, y al más viejo se le sirve a mano.
A battered brass trumpet hangs by the door, blown once at dawn to wake the animals, who rarely need it. || Una trompeta de latón abollada cuelga junto a la puerta, y se toca una vez al alba para despertar a los animales, que apenas la necesitan.
A narrow window high in the wall lets in one shaft of light that falls on the same stall every morning. || Una ventana estrecha y alta deja pasar un único rayo de luz que cae sobre la misma cuadra cada mañana.
An assortment of bells in different sizes is hung by the exit, and each rider is given the one that suits their mount. || Una colección de campanillas de distintos tamaños cuelga junto a la salida, y a cada jinete se le da la que va con su montura.
"""

TRAITS_8["travel"] = """
A rack of walking staffs stands by the door, each notched once for every journey it has finished. || Junto a la puerta hay un soporte de bastones, cada uno con una muesca por cada viaje que ha terminado.
Dried mud from a hundred journeys has been scraped off boots into a bucket, and the bucket is never emptied. || El barro seco de cien viajes, rascado de las botas, se amontona en un cubo que nunca se vacía.
A wooden compass the size of a cartwheel is nailed to the ceiling, and its needle points at the door. || Una brújula de madera del tamaño de una rueda de carro está clavada en el techo, y su aguja apunta a la puerta.
Postcards, pressed leaves and scraps of foreign coin are pinned to every beam, sent back by travellers who left. || De cada viga cuelgan postales, hojas secas y monedas extranjeras que enviaron quienes se marcharon.
A tall shelf of waxed route scrolls is sorted by colour of ribbon, and only the guide knows what the colours mean. || Una estantería alta guarda rollos de rutas encerados, ordenados por el color de la cinta, y solo quien guía sabe qué significan.
Every window has a different view painted on its shutters, and travellers choose which one to wake up to. || Cada ventana tiene pintado un paisaje distinto en los postigos, y cada viajero elige con cuál despertar.
A water barrel by the door is topped up for anyone leaving, and a tin cup chained to it is never stolen. || Junto a la puerta hay un barril de agua que se rellena para quien parte, y nadie roba la taza de lata atada a él.
Spare bootlaces, string and needles hang in bundles from the rafters, free to anyone who has the sense to ask. || De las vigas cuelgan atados de cordones, cuerda y agujas, gratis para quien tenga el juicio de pedirlos.
A long bench along the front is worn smooth in the shape of waiting, and nobody sits in the middle. || Un banco largo en la fachada está pulido por la espera, y nadie se sienta en el centro.
The counter is a single slab of wood with a map burned into its surface, and the clerk points with a hot iron rod. || El mostrador es un único tablón con un mapa marcado a fuego, y quien atiende señala con una varilla de hierro.
A coat of oilcloth hangs ready on a peg for each of the four weathers, and visitors are dressed before they are told the price. || Un impermeable de lona encerada cuelga listo en una percha para cada uno de los cuatro tiempos, y se viste al visitante antes de hablar de precio.
A stuffed pack mule with glass eyes stands in the hall, and travellers pat it for luck on the way out. || En el vestíbulo hay una mula de carga disecada con ojos de cristal, y los viajeros le dan una palmada de suerte al salir.
A shelf of small jars holds a pinch of soil from every place the guides have been, each labelled in a careful hand. || Una balda guarda frascos con un puñado de tierra de cada lugar al que han ido los guías, rotulados con cuidado.
Hand-drawn warnings cover the notice board: one about a ford, one about a bridge, one about a particular innkeeper's soup. || El tablón se llena de avisos dibujados a mano: uno sobre un vado, otro sobre un puente y otro sobre la sopa de cierta posada.
A hourglass as tall as a milk churn stands on the counter, and the clerk flips it whenever a quote is given. || Un reloj de arena alto como una mantequera se alza en el mostrador, y quien atiende lo da la vuelta cada vez que da un presupuesto.
The smell of wax, wet wool and cold lamp oil hangs in the doorway like a curtain. || El olor a cera, lana mojada y aceite de lámpara frío cuelga en la entrada como una cortina.
A loud brass bell waits beside the entrance, and ringing it means the traveller has chosen to leave at once. || Una campana de latón espera junto a la entrada, y tocarla significa que el viajero ha decidido partir en ese momento.
Each guide's lantern is hung on its own hook, and an empty hook means the guide is out and the lamp is lit somewhere. || La linterna de cada guía cuelga de su gancho, y un gancho vacío significa que quien guía está fuera con la luz encendida.
Chalk arrows on the floorboards lead from the door to the desk, then to the back, then oddly to a cupboard. || Unas flechas de tiza en el suelo llevan de la puerta al mostrador, luego al fondo y, por extraño que parezca, a un armario.
A sleepy dog is tied outside with a sign saying it knows the way home and nothing else. || Fuera hay un perro dormilón atado con un cartel que dice que sabe el camino a casa y ninguno más.
A broad table is kept clear for spreading maps, and the corners are held down by a mismatched set of smooth stones. || Una mesa ancha se mantiene despejada para extender mapas, y sus esquinas se sujetan con piedras de forma distinta.
A curtain of bone beads in the doorway clicks loudly, so that nobody enters unannounced. || Una cortina de cuentas de hueso en la puerta tintinea con fuerza, de modo que nadie entra sin anunciarse.
Tickets are cut from thin slate and kept in a wooden trough, and a broken one is considered a bad omen. || Los pasajes se cortan en pizarra fina y se guardan en un cajón de madera, y uno roto se tiene por mal augurio.
A battered trunk by the stairs holds spare maps, and the top one is always the wrong one. || Un baúl maltrecho junto a la escalera guarda mapas de repuesto, y el de encima siempre es el equivocado.
Nobody leaves without being asked to name one thing they hope to see and one thing they hope to avoid. || Nadie parte sin que le pregunten qué espera ver y qué espera evitar.
The clerk never says how long a journey will take, only how many meals it will cost. || Quien atiende nunca dice cuánto dura un viaje, solo cuántas comidas costará.
Customers are weighed, along with their luggage, and the figure is read aloud with no commentary at all. || Se pesa a los clientes junto con su equipaje, y la cifra se lee en voz alta sin comentario alguno.
A journey is not sold until the traveller has walked once round the building, to test their boots. || No se vende un viaje hasta que el viajero ha dado una vuelta al edificio para probar el calzado.
All departures are announced by a flag on the roof: white for good weather, grey for doubt and red for none at all. || Las salidas se anuncian con una bandera en el tejado: blanca si hace buen tiempo, gris si hay dudas y roja si no hay salida.
A guide will always ask what you plan to eat before agreeing to take you anywhere. || Quien guía siempre pregunta qué piensas comer antes de aceptar llevarte a ninguna parte.
Maps here are drawn fresh for each client and burned when the journey is over, for fear of copies. || Aquí los mapas se dibujan nuevos para cada cliente y se queman al acabar el viaje, por temor a las copias.
Prices are quoted in loaves, and the clerk keeps a stale one on the counter as a reference. || Los precios se dan en hogazas, y quien atiende guarda una dura en el mostrador como referencia.
Groups are assembled by height, because the pace of the shortest sets the pace of everyone. || Los grupos se forman por estatura, porque el paso del más bajo marca el de todos.
Travellers sign the register in their own language, and the clerk is proud of never having needed a translator. || Los viajeros firman el registro en su propia lengua, y a quien atiende le enorgullece no haber necesitado nunca un intérprete.
Anyone asking about the quickest route is shown the slowest one first, with a patient explanation. || A quien pregunta por la ruta más rápida le enseñan primero la más lenta, con una explicación paciente.
Bad news is given in a rhyme, so that travellers can remember it on the way. || Las malas noticias se dan en verso, para que los viajeros las recuerden por el camino.
Anyone who returns early is given a free meal, and the clerk asks only that they tell the whole story. || A quien vuelve antes de tiempo se le invita a comer, y quien atiende solo pide que cuente la historia entera.
Only dry boots are allowed past the threshold, and a basket of old cloth is kept for wiping them. || Solo se pasa el umbral con botas secas, y hay un cesto de trapos viejos para limpiarlas.
Every traveller leaves with a pebble in the pocket, to be dropped on the trail and not picked up again. || Cada viajero se marcha con un guijarro en el bolsillo para dejarlo en el camino y no recogerlo.
Somebody is always rolling or unrolling a map in the back, and the rustle carries through the whole house. || En la trastienda siempre hay alguien enrollando o desenrollando un mapa, y el crujido recorre toda la casa.
The air smells of tarred rope and hot tea, and a kettle on the stove is never allowed to go cold. || El aire huele a cuerda alquitranada y a té caliente, y la tetera del fogón nunca se deja enfriar.
A set of small bells on the door is tuned to a tune that, once heard, travellers hum for days. || Unas campanillas en la puerta están afinadas con una melodía que los viajeros tararean durante días.
The floor creaks in a pattern of three long steps and one short, and the guides cross it carefully so as not to play it. || El suelo cruje en un compás de tres pasos largos y uno corto, y los guías lo cruzan con cuidado para no tocarlo.
A faint smell of horse and cedar clings to every cloak in the cupboard, however long it has been left. || Un leve olor a caballo y cedro se pega a cada capa del armario, por mucho que lleve guardada.
Faint singing drifts from the yard at dusk, where guides practise the marching songs of the routes they know best. || Al anochecer sale del patio un canto suave: los guías ensayan las canciones de marcha de las rutas que mejor conocen.
Every footstep on the porch is answered by a cough from the back, as if the building itself were checking. || Cada paso en el porche recibe una tos desde el fondo, como si el propio edificio comprobara quién llega.
A rough green door has been painted over so often that it no longer closes, and nobody has the heart to plane it. || Una puerta verde se ha repintado tantas veces que ya no cierra, y a nadie le da el corazón para cepillarla.
A retired guide sits by the stove all day and corrects the maps of everyone who comes to compare. || Un guía retirado se sienta junto a la estufa todo el día y corrige los mapas de quien viene a compararlos.
A pilgrim asks the same question every morning and is given a different answer by each guide in turn. || Alguien en peregrinación hace la misma pregunta cada mañana y cada guía le da, por turnos, una respuesta distinta.
A parrot that knows every departure time repeats them at random, and the clerk lets it. || Un loro que conoce todas las horas de salida las repite al azar, y quien atiende se lo permite.
Merchants wait in the same chairs year after year and have named each chair after a place they have never reached. || Los mercaderes esperan en las mismas sillas año tras año y han puesto a cada una el nombre de un lugar al que nunca llegaron.
A courier sleeps on the bench most nights, always half packed and never quite leaving. || Un correo duerme casi todas las noches en el banco, con el equipaje a medio hacer y sin acabar de partir.
Guides who are between jobs are paid to sit by the window and give honest opinions about the weather. || A los guías sin trabajo se les paga por sentarse junto a la ventana y opinar con franqueza sobre el tiempo.
An elderly cartographer comes by weekly to sketch the same corner of the room and never finishes. || Una persona anciana que dibuja mapas pasa cada semana a dibujar el mismo rincón de la sala y nunca lo termina.
"""

TRAITS_8["food"] = """
The smell of yeast and burnt sugar reaches the end of the lane before the shop itself comes into view. || El olor a levadura y azúcar quemado llega al final del callejón antes de que se vea la tienda.
Loaves are slid out of the oven to a rhythm, and neighbours say they can set their meals by the knock of the peel. || Las hogazas salen del horno a un ritmo, y los vecinos dicen que ajustan sus comidas al golpe de la pala.
A pot of something dark and sticky is always simmering at the back, and nobody has ever been told what it is. || Al fondo siempre hay una olla de algo oscuro y pegajoso cociéndose, y a nadie le han dicho nunca qué es.
The sound of a cleaver on a block starts at dawn and keeps a steady beat all day. || El golpe de un cuchillo grande sobre el tajo empieza al alba y marca un compás constante todo el día.
A wheel of cheese is cut with a wire every noon, and the click of the wire is a signal for regulars to arrive. || Cada mediodía se corta una rueda de queso con un hilo, y el chasquido del hilo avisa a los habituales de que ya pueden venir.
The whole place smells of cinnamon, pepper and wet stone, and a stranger's first sneeze is a kind of welcome. || Todo el local huele a canela, pimienta y piedra mojada, y el primer estornudo de un forastero es una forma de bienvenida.
Steam rolls out of the door whenever it opens, carrying a smell of onions that follows you down the street. || El vapor sale a bocanadas cada vez que se abre la puerta, con un olor a cebolla que te sigue calle abajo.
A great copper kettle hisses on the hearth, and customers are expected to answer it when it whistles. || Una gran tetera de cobre silba en el hogar, y se espera que los clientes le contesten cuando pita.
Rows of jars hold pickles in every shade from pale green to a deep, suspicious purple. || Hileras de tarros guardan encurtidos de todos los tonos, del verde pálido a un morado intenso y sospechoso.
Cheeses are ranked on a high shelf by age, and the oldest has a little chair of its own and a hand-written label. || Los quesos se ordenan en un estante alto por edad, y el más viejo tiene su propia sillita y una etiqueta escrita a mano.
A huge wooden spoon hangs above the door, worn thin and smooth by years of stirring. || Una enorme cuchara de madera cuelga sobre la puerta, desgastada y pulida de tanto remover.
Sausages are hung from a rafter like bunting, and customers are asked to choose by length with a pointed stick. || Las salchichas cuelgan de una viga como banderines, y el cliente elige por longitud señalando con una vara.
A big iron scale balances loaves against a set of stones of different sizes, and the customer is allowed to check. || Una gran balanza de hierro compara las hogazas con piedras de distintos tamaños, y el cliente puede comprobarlo.
A stone mortar the size of a small barrel sits on the counter, and a pestle as tall as a door leans nearby. || Sobre el mostrador hay un mortero de piedra del tamaño de un barrilete, y a su lado se apoya una mano de mortero tan alta como una puerta.
The shop window is stacked with pastries in a tiny model of a castle, and each day one turret is quietly eaten. || El escaparate lleva un diminuto castillo de pasteles, y cada día alguien se come discretamente una de sus torres.
A shelf of well-thumbed recipe cards is nailed behind the counter, each with a thumbprint of flour. || Tras el mostrador hay una balda de fichas de recetas manoseadas, cada una con la huella de un pulgar enharinado.
A rusty bread peel as long as a rowing oar leans in the corner, still used every morning. || En un rincón se apoya una pala de pan oxidada, larga como un remo, que todavía se usa cada mañana.
Strings of garlic and chilli peppers frame the door, and a smell of smoke rises from a cask of hams. || Ristras de ajos y guindillas enmarcan la puerta, y de un tonel de jamones sube un olor a humo.
A salting tub as big as a bath stands in the back, and the lid is weighed down with a very old anvil. || Al fondo hay una artesa de salazón grande como una bañera, con la tapa sujeta por un yunque muy viejo.
A shallow glass case of honeycomb is kept by the window, and a bee or two always seems to be inside. || Una vitrina baja de panales de miel está junto a la ventana, y siempre parece haber una abeja o dos dentro.
A wide-bellied clay oven fills the corner, with a crack along one side that is patched with a plaster of ash and egg. || Un horno de barro panzudo ocupa el rincón, con una grieta en un costado tapada con una argamasa de ceniza y huevo.
Customers are asked to bring their own bowl, and a shelf of lent bowls is kept for those who forget. || Se pide a los clientes que traigan su propio cuenco, y hay una balda de cuencos prestados para quien lo olvida.
The first loaf of the day is always broken and given away at the door, whoever happens to be passing. || La primera hogaza del día siempre se parte y se regala en la puerta, a quien pase por allí.
The shop's best produce is sold only until noon, after which a sign is turned and nothing will change that. || Lo mejor de la casa se vende solo hasta el mediodía, y luego se da la vuelta a un cartel y nada lo cambia.
Orders are shouted from the street, and the reply shouted back is part of the price. || Los pedidos se gritan desde la calle, y la respuesta a voces forma parte del precio.
Nobody is allowed to talk about the weather while buying bread, a rule that is enforced by a very stern look. || Nadie puede hablar del tiempo mientras compra pan, una norma que se hace cumplir con una mirada muy severa.
Tastings are given on the tip of a knife, and the cook watches the customer's face before saying what it costs. || Las catas se dan en la punta de un cuchillo, y quien cocina observa la cara del cliente antes de decir el precio.
A basket of bruised fruit is left by the door every evening for anyone who needs it, and is always empty by morning. || Cada tarde se deja a la puerta un cesto de fruta magullada para quien la necesite, y por la mañana siempre está vacío.
A bell must be rung three times to call for service, and the cook insists that fewer than three is a rude whisper. || Hay que tocar tres veces una campanilla para pedir atención, y quien cocina sostiene que menos de tres es un cuchicheo grosero.
Every customer's name is chalked on the bread they ordered, and the chalk is wiped away when it is eaten. || El nombre de cada cliente se escribe con tiza en el pan que encargó, y se borra al comerlo.
A loaf is always left on the sill overnight, and by morning it has either vanished or gained a crust. || Siempre se deja una hogaza en el alféizar por la noche, y por la mañana ha desaparecido o tiene una corteza nueva.
Someone stirs a bucket of dough with both arms and a song, and refuses to say whether it matters. || Alguien remueve un cubo de masa con ambos brazos y una canción, y se niega a decir si importa.
Customers who admire a dish are handed a spoon, whether they were hungry or not. || A los clientes que elogian un plato se les da una cuchara, tuvieran hambre o no.
Spices are measured with a thimble and pinched, never poured, and a heavy hand is soon corrected. || Las especias se miden con un dedal y se toman con los dedos, nunca se echan, y una mano pesada se corrige enseguida.
A grey cat guards the sacks of flour with great seriousness and has never once been seen to nap. || Un gato gris vigila los sacos de harina con gran seriedad y nunca se le ha visto dormir.
A group of old friends sit at the same bench every morning, take the same roll and argue about the same thing. || Un grupo de viejos amigos se sienta cada mañana en el mismo banco, toma el mismo panecillo y discute sobre lo mismo.
A tin of dried herbs by the door is open to anyone who wants to smell it, and many do, without buying. || Una lata de hierbas secas junto a la puerta está abierta para quien quiera olerla, y muchos lo hacen sin comprar.
A goose wanders in and out of the shop, and no one has ever persuaded it to stay out. || Una oca entra y sale de la tienda, y nadie ha logrado convencerla de que se quede fuera.
A single battered stool in the corner is reserved for whoever has eaten here the longest. || Un único taburete maltrecho del rincón está reservado a quien lleva más tiempo comiendo aquí.
A shy dog sits under the counter and receives a heel of bread from every customer who notices. || Un perro tímido se sienta bajo el mostrador y recibe un mendrugo de cada cliente que repara en él.
The window sill holds a row of pots of herbs, each marked with the name of a dish and watered with an exact pinch of care. || En el alféizar hay una fila de macetas de hierbas, cada una con el nombre de un plato y regada con cuidado exacto.
A chalk line on the floor marks how close to the oven a customer may stand, and the line has been moved only once. || Una raya de tiza en el suelo marca lo cerca del horno que puede ponerse un cliente, y solo se ha movido una vez.
Flour dust settles on every surface, and a faint white print marks the path from the oven to the counter. || El polvo de harina se posa en todo, y una huella blanca y tenue marca el camino del horno al mostrador.
A line of dough balls rests under a damp cloth, and the cloth is lifted and replaced with the care of a tucked-in blanket. || Una hilera de bolas de masa reposa bajo un paño húmedo, y el paño se levanta y se repone con el cuidado de arropar a alguien.
A wooden sign shaped like a loaf creaks above the door and has been mended so often that it is more patch than wood. || Una enseña de madera con forma de hogaza cruje sobre la puerta y se ha remendado tantas veces que es más parche que madera.
Hams hang in rows from the ceiling, each wrapped in a cloth that bears a date written in a very fine hand. || Del techo cuelgan jamones en hileras, cada uno envuelto en un paño con una fecha escrita con letra finísima.
A mill-stone leans by the door as a doorstep, worn into a shallow bowl that holds rain and a very small frog. || Una piedra de molino apoyada junto a la puerta hace de escalón, gastada como un cuenco poco hondo que guarda agua de lluvia y una rana muy pequeña.
Scales of every size stand on a shelf, and customers are encouraged to weigh their purchase against any of them. || En una balda hay balanzas de todos los tamaños, y se anima a los clientes a pesar su compra en cualquiera de ellas.
A tray of warm rolls sits on the counter with a sign saying 'one each, and that means you'. || Una bandeja de panecillos calientes descansa en el mostrador con un cartel que dice «uno por cabeza, y eso te incluye».
A long table in the middle is scrubbed to a pale gold and set for twelve, although nobody has ever sat at it. || Una mesa larga en el centro está fregada hasta quedar dorada y puesta para doce, aunque nadie se ha sentado nunca a ella.
Small glass bottles of vinegar, oil and honey line the window, and the afternoon light turns them into a row of lamps. || Botellitas de vinagre, aceite y miel alinean la ventana, y la luz de la tarde las convierte en una hilera de lámparas.
A dried gourd hangs from a hook as a ladle, and the regulars insist that soup from it tastes better than from any other spoon. || De un gancho cuelga una calabaza seca que hace de cucharón, y los habituales insisten en que la sopa sabe mejor con ella que con cualquier otra cuchara.
The shop floor is laid with flagstones, each worn into a shallow dip by the standing of the queue. || El suelo del local es de losas, cada una desgastada en una leve hondonada por la cola de clientes.
A tub of live crabs and eels clatters in the corner, and the cook speaks to them in a low, regretful voice. || En el rincón repiquetea una tina de cangrejos y anguilas vivas, y quien cocina les habla en voz baja y con pesar.
"""

TRAITS_8["stores"] = """
Rope, lamp oil and sacking give the air a dry, tarry smell that sticks to clothes for hours. || La cuerda, el aceite de lámpara y los sacos dan al aire un olor seco y alquitranado que se pega a la ropa durante horas.
Shelves reach the ceiling, and a ladder on a rail slides along them with a squeal that announces every trip. || Las estanterías llegan al techo, y una escalera sobre un riel se desliza a lo largo con un chirrido que anuncia cada subida.
Each crate is stencilled with a number, a date and a single word of warning such as 'damp' or 'ask'. || Cada cajón lleva estarcidos un número, una fecha y una sola palabra de aviso como «húmedo» o «pregunta».
A heavy ledger lies open on a stand, and its pages are turned only by the quartermaster's index finger. || Un pesado libro de cuentas descansa abierto en un atril, y solo se le dan las páginas con el dedo índice de quien lleva el almacén.
Neat pyramids of tin plates, buckets and lanterns are built each morning and demolished each night. || Cada mañana se levantan pirámides ordenadas de platos de lata, cubos y faroles, y cada noche se deshacen.
A single oil lamp burns all night in the middle of the floor, set in a bucket of sand. || Una lámpara de aceite arde toda la noche en medio del suelo, dentro de un cubo de arena.
A cat sleeps on a sack of grain and is the only one permitted to sit on the stock. || Un gato duerme sobre un saco de grano y es el único al que se permite sentarse sobre las existencias.
A chalk grid on the floor marks where every barrel stands, and any barrel out of place is noticed at once. || Una cuadrícula de tiza en el suelo marca dónde va cada barril, y cualquiera que esté fuera de sitio se nota enseguida.
Canvas is stacked in bolts of different colours, and the quartermaster can tell the age of a bolt by its smell. || La lona se apila en rollos de varios colores, y quien lleva el almacén sabe la edad de un rollo por el olor.
Coils of chain hang from the rafters like grey vines, and they clink faintly whenever a cart passes outside. || Rollos de cadena cuelgan de las vigas como lianas grises y tintinean levemente cada vez que pasa un carro fuera.
A row of numbered hooks along the back wall holds a keyring for every door in the building, and each hook is checked at dusk. || Una hilera de ganchos numerados en la pared del fondo guarda un llavero para cada puerta del edificio, y cada gancho se revisa al anochecer.
A little brass bell on the counter must be rung before any request, and the quartermaster answers it with a slow nod. || Una campanilla de latón en el mostrador debe tocarse antes de cualquier petición, y quien lleva el almacén contesta con un lento gesto de cabeza.
Barrels of nails, pegs and rivets are sorted by size, and each has a hand-written label in a different pen. || Los barriles de clavos, estacas y remaches están ordenados por tamaño, y cada uno lleva una etiqueta escrita a mano con una pluma distinta.
The floor is swept after every customer, and the sweepings are sifted in case something valuable has dropped. || El suelo se barre tras cada cliente, y lo barrido se criba por si se ha caído algo valioso.
A plank on trestles serves as a counter, and it has been replaced so often that the stains are the only thing that has stayed the same. || Un tablón sobre caballetes hace de mostrador, y se ha cambiado tantas veces que lo único que no cambia son las manchas.
Weights of every size sit in a tray by the door, and customers are invited to lift them to see what they might be carrying. || En una bandeja junto a la puerta hay pesas de todos los tamaños, y se invita a los clientes a levantarlas para saber qué cargarán.
Bundles of candles are tied by the dozen with red thread, and the red thread is saved and reused for everything else. || Los haces de velas se atan por docenas con hilo rojo, y el hilo se guarda y se reutiliza para todo lo demás.
A notice reads 'no goods without a mark', and the quartermaster has a stamp for every kind of mark. || Un letrero reza «ninguna mercancía sin marca», y quien lleva el almacén tiene un sello para cada clase de marca.
Sacks of salt are stacked against the door in the damp season and are the best seat in the store. || En la estación húmeda se apilan sacos de sal contra la puerta, y son el mejor asiento del almacén.
Spare wheels, axle-pins and harness hang from the walls like a museum of every cart that has ever broken. || Ruedas de repuesto, pasadores y arneses cuelgan de las paredes como un museo de todos los carros que alguna vez se averiaron.
The strongest smell is of cold iron and old leather, and the quartermaster claims it helps with counting. || El olor más fuerte es el del hierro frío y el cuero viejo, y quien lleva el almacén asegura que ayuda a contar.
A board by the door lists every item in stock, with the price rubbed out and rewritten so often that it is hard to read. || Un tablero junto a la puerta enumera todo lo que hay, con los precios borrados y reescritos tantas veces que casi no se leen.
Every drawer is locked, every key is on a ring, and every ring is on the same hip. || Cada cajón tiene su cerradura, cada llave está en un aro y cada aro cuelga de la misma cadera.
A stove glows in the corner, and wet gear is hung to dry by it with a tag marking who will collect it. || Una estufa brilla en el rincón, y el equipo mojado se cuelga a secar junto a ella con una etiqueta que dice quién vendrá por él.
Hundreds of tiny drawers line one wall, each with a brass pull and a faded label for something nobody has asked for in years. || Cientos de cajoncitos cubren una pared, cada uno con su tirador de latón y una etiqueta desvaída de algo que nadie pide desde hace años.
Boxes of dried food are stacked to the ceiling, and a sign warns that anyone who removes the bottom one will be asked to explain. || Las cajas de comida seca se apilan hasta el techo, y un cartel avisa de que a quien retire la de abajo se le pedirán explicaciones.
Stock is numbered in a neat upright hand, and the quartermaster refuses to use any other numbers on principle. || Las existencias se numeran con una letra recta y limpia, y quien lleva el almacén se niega por principio a usar otras cifras.
Dozens of packed saddlebags are lined up by the door, labelled with a date by which they must be collected. || Docenas de alforjas preparadas se alinean junto a la puerta, con una fecha límite para recogerlas.
An enormous scale hangs from the roof beam, and a rope ladder beside it is for the poor soul who must read it. || Una balanza enorme cuelga de la viga del techo, y una escalera de cuerda a su lado es para quien tenga que leerla.
Spare uniforms of an old cut are folded in neat stacks, and there is a rule that nobody may be seen wearing them on the street. || Hay uniformes de repuesto de un corte antiguo, doblados en pilas, y hay una norma que prohíbe que nadie los lleve por la calle.
A small window at the counter slides open exactly at the hour, and a stern face appears behind it. || Una ventanilla del mostrador se desliza justo a la hora en punto, y tras ella aparece un rostro severo.
Boxes of buttons, buckles and hooks are sorted by shape, and the quartermaster can find the right one in the dark. || Las cajas de botones, hebillas y ganchos están ordenadas por forma, y quien lleva el almacén encuentra la adecuada a oscuras.
The place smells of dust and tallow, and the quartermaster says that if it ever smells of anything else, it is time to worry. || El lugar huele a polvo y sebo, y quien lleva el almacén dice que si algún día huele a otra cosa, es hora de preocuparse.
A trap door in the floor leads to a cellar that nobody is allowed to go into except at the turn of each season. || Una trampilla en el suelo lleva a un sótano en el que nadie puede entrar salvo al cambiar cada estación.
Crates are marked with a small drawn eye if their contents are not to be spoken of, and there are rather a lot of eyes. || Los cajones se marcan con un pequeño ojo dibujado si no se debe hablar de su contenido, y hay bastantes ojos.
Tags tied to every item say what it is, who ordered it and who is to blame if it goes missing. || Las etiquetas atadas a cada artículo dicen qué es, quién lo pidió y a quién culpar si se pierde.
A sloped ramp leads up to the loading door, rubbed so smooth by barrels that visitors slip on it in good weather. || Una rampa inclinada sube a la puerta de carga, tan pulida por los barriles que los visitantes resbalan incluso con buen tiempo.
Every shelf has a small card with a pressed flower, said to mark the day the shelf was last cleaned. || Cada estante lleva una tarjeta con una flor prensada, que según se dice marca el día de su última limpieza.
A great set of iron weights is kept in a locked cabinet and brought out on solemn occasions, such as arguments over cheese. || Un gran juego de pesas de hierro se guarda en un armario cerrado y se saca en ocasiones solemnes, como las discusiones sobre queso.
The wall behind the counter is covered with receipts pinned to the plaster, layer upon layer, like the leaves of a dry book. || La pared tras el mostrador está cubierta de recibos clavados en el yeso, capa sobre capa, como las hojas de un libro seco.
A sturdy scale dish hangs from the door frame, and every customer must stand on it at least once, whether or not they are buying. || Un sólido platillo de balanza cuelga del marco de la puerta, y todo cliente debe subirse a él al menos una vez, compre o no.
The mouse that lives in the grain bin has a name and a record in the ledger, and no one has ever been permitted to trap it. || El ratón que vive en el silo de grano tiene nombre y registro en el libro, y nunca se ha permitido atraparlo.
A sprig of rosemary is tucked into every crate that holds linen, and the place smells quietly of a garden. || En cada cajón que guarda lencería se mete una ramita de romero, y el lugar huele discretamente a jardín.
A long mirror hangs at the end of the aisle, and the quartermaster claims it is there to let the stock see itself. || Un largo espejo cuelga al final del pasillo, y quien lleva el almacén asegura que está para que las existencias se vean a sí mismas.
Mismatched bits of rope, cloth and leather are hung on pegs by the door, and anyone may take a piece in exchange for an honest word. || De unas perchas junto a la puerta cuelgan retales dispares de cuerda, tela y cuero, y cualquiera puede llevarse un trozo a cambio de una palabra sincera.
"""

TRAITS_8["craft"] = """
Shavings, sawdust and clippings drift across the floor, and the maker steps through them as through leaves. || Virutas, serrín y recortes se arremolinan por el suelo, y quien trabaja pasa entre ellos como entre hojas secas.
A half-finished piece stands on the bench under a cloth, and the maker says it is shy. || Una pieza a medio hacer descansa sobre el banco bajo un paño, y quien la hace dice que es tímida.
Every tool has a name scratched into its handle, and the maker introduces them in order to new visitors. || Cada herramienta lleva un nombre grabado en el mango, y quien trabaja las presenta por orden a los visitantes nuevos.
A wall of moulds, patterns and templates hangs in perfect order, and any gap is a matter for investigation. || Una pared de moldes, patrones y plantillas cuelga en perfecto orden, y cualquier hueco es motivo de investigación.
The workshop is filled with a low humming, and the maker admits to singing to the work whenever the work goes badly. || El taller está lleno de un zumbido grave, y quien trabaja admite que le canta a la pieza cuando algo sale mal.
A pot of glue simmers permanently in the corner, and its smell is the first thing a visitor remembers. || Un puchero de cola hierve sin parar en el rincón, y su olor es lo primero que recuerda quien visita.
Finished goods hang from the ceiling like fruit, each tagged with the name of the customer who has not yet come to collect it. || Las piezas terminadas cuelgan del techo como fruta, cada una con el nombre del cliente que aún no ha venido a recogerla.
A bench is polished to a mirror shine by years of elbows, and the maker works only on one end of it. || Un banco está pulido como un espejo por años de codos, y quien trabaja solo usa uno de sus extremos.
The door is propped open with a block of unfinished wood that the maker swears will become something wonderful. || La puerta se mantiene abierta con un bloque de madera sin acabar que quien trabaja jura que será algo maravilloso.
Dust motes catch the light through the skylight and turn the whole shop gold at midday. || Las motas de polvo atrapan la luz del tragaluz y vuelven dorado todo el taller a mediodía.
A small forge or kiln glows in the corner, and the maker always seems to be waiting on it with great patience. || Una pequeña fragua o un horno brilla en el rincón, y quien trabaja siempre parece esperarlo con gran paciencia.
The window is stacked with samples in order of difficulty, and the hardest, at the top, has never been sold. || La ventana está llena de muestras ordenadas por dificultad, y la más difícil, arriba del todo, nunca se ha vendido.
Offcuts of fabric, leather, wood and metal are kept in separate baskets, and nothing ever seems to be thrown away. || Los recortes de tela, cuero, madera y metal se guardan en cestos separados, y parece que nada se tira nunca.
A line of finished goods waits to be collected, each with a label that says either 'paid' or 'promised'. || Una fila de piezas terminadas espera a que las recojan, cada una con una etiqueta que dice «pagado» o «prometido».
A water barrel stands by the door and a rag soaked in oil hangs from a nail, and the smell of both is the shop's signature. || Junto a la puerta hay un barril de agua y de un clavo cuelga un trapo empapado en aceite, y el olor de ambos es la firma del taller.
A large board of sketches, rejected and approved, covers a wall; a cross in red marks the ones that were wrong. || Un gran tablero de bocetos, rechazados y aprobados, cubre una pared; una cruz roja marca los equivocados.
Measuring rods, callipers and compasses lie in an open case, polished so bright that customers are asked not to look directly at them. || Varas de medir, calibres y compases yacen en un estuche abierto, tan pulidos que se pide a los clientes que no los miren directamente.
The maker works standing, on a stool, kneeling and sometimes on the floor, depending on what the piece demands. || Quien trabaja lo hace de pie, en un taburete, de rodillas y a veces en el suelo, según lo que pida la pieza.
A bell rope hangs outside, and the maker answers it only after finishing whatever cut is in hand. || Fuera cuelga una cuerda de campana, y quien trabaja la atiende solo cuando termina el corte que tiene entre manos.
A bin of rejects stands by the door, and anything in it may be taken for the cost of a thank-you. || Junto a la puerta hay un cubo de descartes, y se puede llevar cualquier cosa por el precio de un gracias.
There is a stack of unclaimed commissions in a corner, and a rule that each is held for exactly one year and a day. || En un rincón se apilan encargos sin reclamar, y hay una regla: cada uno se guarda exactamente un año y un día.
Even the stools have been made here, each a slightly different height, and each is known by the customer who prefers it. || Hasta los taburetes se han hecho aquí, cada uno de una altura algo distinta, y cada uno se conoce por el cliente que lo prefiere.
The air tastes faintly of metal filings, linseed oil and warm wax, depending on the hour of the day. || El aire sabe levemente a limaduras, aceite de linaza y cera tibia, según la hora del día.
A sample of the finest work in the trade is kept in a locked glass case, and visitors are not allowed to compliment it. || Una muestra de lo mejor del oficio se guarda en una vitrina cerrada, y a los visitantes no se les permite elogiarla.
A hand-lettered sign says 'no haste', and underneath, in a different hand, 'except in fire'. || Un cartel rotulado a mano dice «sin prisas», y debajo, con otra letra, «salvo en caso de incendio».
The pieces are always carried out of the shop wrapped in cloth, and the maker will not say why. || Las piezas siempre salen del taller envueltas en tela, y quien trabaja no dice por qué.
A tray of tiny parts is covered with a handkerchief, and the maker lifts it as if uncovering a sleeping bird. || Una bandeja de piezas diminutas está cubierta con un pañuelo, y quien trabaja lo levanta como si destapara un pájaro dormido.
A pile of shavings by the door is swept out each night and, by morning, is there again. || Un montón de virutas junto a la puerta se barre cada noche y, por la mañana, vuelve a estar ahí.
The last customer's commission is kept on a hook until the next arrives, and the hook is never empty. || El encargo del último cliente cuelga de un gancho hasta que llega el siguiente, y el gancho nunca está vacío.
A great apron of stained canvas hangs on the door, and visitors are expected to put it on before stepping inside. || Un gran delantal de lona manchada cuelga en la puerta, y se espera que los visitantes se lo pongan antes de entrar.
A chorus of ticking, tapping and filing is audible long before the shop comes into sight. || Un coro de tictacs, golpecitos y limas se oye mucho antes de ver el taller.
A tiny pair of spectacles rests on the bench, said to be for examining the finest work, and no one has seen the maker wear them. || Un diminuto par de lentes descansa en el banco, y se dice que sirven para examinar la obra más fina, aunque nadie ha visto a quien trabaja ponérselos.
A strip of leather is nailed along the bench edge, worn through at the exact spot where the maker rests a wrist. || Una tira de cuero clavada en el borde del banco está gastada justo donde quien trabaja apoya la muñeca.
Dozens of identical boxes are stacked in a corner, and the maker explains that each holds one failed attempt at the same thing. || Docenas de cajas idénticas se apilan en un rincón, y quien trabaja explica que cada una guarda un intento fallido de lo mismo.
A bright hand-painted board by the door announces what the maker is willing to make, and a fainter one underneath lists what they refuse. || Un cartel pintado a mano junto a la puerta anuncia lo que quien trabaja está dispuesto a hacer, y otro más tenue debajo enumera lo que rechaza.
A pot of tea goes cold on the bench each afternoon because the maker always forgets it, and a new one is brought each morning. || Cada tarde se enfría en el banco una tetera olvidada, y cada mañana se trae otra nueva.
Samples of grain, thread and clay are laid out on a tray, and visitors are asked to feel each before asking for anything. || Muestras de grano, hilo y barro están dispuestas en una bandeja, y se pide a los visitantes que toquen cada una antes de pedir nada.
A faded stool stands by the bench, and in the shop it is a tradition that nobody sits on it. || Un taburete descolorido espera junto al banco, y en el taller es costumbre que nadie se siente en él.
"""

TRAITS_8["guards"] = """
A long bench by the door holds a row of hired hands, all sitting in the same posture and all looking at you the same way. || Un banco largo junto a la puerta aloja una fila de guardias a sueldo, todos sentados igual y todos mirándote de la misma manera.
Spears, cudgels and a few old swords stand in racks, and each weapon has a tag with the date it was last cleaned. || Lanzas, porras y alguna espada vieja descansan en armeros, y cada arma lleva una etiqueta con la fecha de su última limpieza.
A gaming board is set up on the counter, and the hired hands play without ever looking at the pieces. || En el mostrador hay un tablero de juego, y los guardias a sueldo juegan sin mirar nunca las fichas.
Every contract is read aloud, in full, to every party, in a flat and weary voice that nobody dares interrupt. || Cada contrato se lee en voz alta, entero, a todas las partes, con una voz plana y cansada que nadie se atreve a interrumpir.
The air smells of oiled leather, lamp smoke and boiled barley, and the stove is never allowed to go out. || El aire huele a cuero engrasado, humo de lámpara y cebada cocida, y la estufa nunca se deja apagar.
A dented helmet hangs on a nail by the door, and every new recruit is asked to put it on, once, for luck. || Un casco abollado cuelga de un clavo junto a la puerta, y a cada recluta se le pide que se lo ponga una vez, por suerte.
A long, narrow table is covered with a map of the hired hands' postings, marked with pins and bits of coloured thread. || Una mesa larga y estrecha está cubierta por un mapa de los destinos de los guardias, marcado con alfileres e hilos de colores.
The recruiter's chair has no back, so that nobody leans while talking business. || La silla de quien recluta no tiene respaldo, para que nadie se recueste mientras habla de negocios.
A line of cloaks in the company's colour hangs by the stove, and a badly dried one is a mark of disgrace. || Una fila de capas del color de la compañía cuelga junto a la estufa, y una mal secada es motivo de deshonra.
Each hired hand has a nickname chalked on a slate over the door, and the slate is wiped on the day they leave. || Cada guardia tiene un apodo escrito con tiza en una pizarra sobre la puerta, y se borra el día en que se va.
A heavy chain hangs across the entrance and is lowered, politely, only for those who have an appointment. || Una cadena gruesa cuelga atravesada en la entrada y se baja, con cortesía, solo para quien tiene cita.
A barrel of sand stands in one corner, and a hired hand is always at it, thrusting a practice blade into the same spot. || En un rincón hay un barril de arena, y siempre hay un guardia hundiendo en el mismo punto una espada de práctica.
The firm keeps a big book of faces, and a customer's likeness is sketched on arrival. || La casa guarda un gran libro de rostros, y al llegar se dibuja el parecido de cada cliente.
Uniforms are brushed daily by hand, and nobody is excused, however high the rank. || Los uniformes se cepillan a diario a mano, y nadie se libra, sea cual sea su rango.
A shield is nailed above the door with a deep notch in the rim, and the recruiter touches the notch on every entry. || Un escudo está clavado sobre la puerta con una muesca profunda en el borde, y quien recluta la toca cada vez que entra.
A door at the back opens only from the inside, and there is a standing joke about who last tried it from the other side. || Una puerta del fondo solo se abre desde dentro, y hay una broma constante sobre quién la intentó por última vez desde el otro lado.
Boots stand in rows along the wall, always facing the door, and the hired hands claim that this is for good luck. || Las botas se alinean junto a la pared, siempre de cara a la puerta, y los guardias dicen que da buena suerte.
A drill is heard at dawn each day, a steady stamp and shout that rises over the roofs and wakes the neighbours. || Cada día al alba se oye un ejercicio, un pisotón y un grito constantes que suben sobre los tejados y despiertan a los vecinos.
A tally of the company's contracts is carved into a beam, with a small notch for each job completed and a larger one for each refused. || En una viga está tallado el recuento de los contratos de la compañía, con una muesca pequeña por cada trabajo hecho y una mayor por cada rechazado.
A signpost outside gives the day's fees on a slate, and the numbers change with the weather. || Un poste en la puerta da las tarifas del día en una pizarra, y las cifras cambian según el tiempo.
The recruiter shakes hands with a firm grip, then examines the palm for a moment before saying anything else. || Quien recluta aprieta la mano con firmeza y luego examina un momento la palma antes de decir nada más.
Each hired hand carries a whistle on a cord, and the chorus of whistles at change of shift is known to curdle milk. || Cada guardia lleva un silbato colgado de un cordón, y el coro de silbatos al cambiar el turno es famoso por cortar la leche.
Old, cracked practice dummies line the yard, each given a name and a rank, and promoted as the straw is replaced. || Muñecos de práctica viejos y agrietados se alinean en el patio, cada uno con nombre y rango, y se ascienden al cambiar la paja.
A hat rack by the door holds every hat in the company, and a bare peg means somebody is out on a job. || Un perchero junto a la puerta guarda todos los sombreros de la compañía, y una percha vacía significa que alguien está de servicio.
A bell on a bracket is rung to announce each new contract, and the number of rings tells how many hands will be needed. || Una campana en una ménsula se toca para anunciar cada contrato nuevo, y el número de toques dice cuántos guardias harán falta.
A plain sign hangs over the counter: 'we guard what we are told to guard, and nothing else'. || Sobre el mostrador cuelga un cartel sencillo: «guardamos lo que se nos dice que guardemos, y nada más».
A well-polished oak counter has a scorch mark where, it is said, a client once tried to argue the price. || Un mostrador de roble bien pulido tiene una marca de quemadura donde, según se cuenta, un cliente intentó regatear.
Hired hands exchange a silent nod when passing in the doorway, and an unreturned nod is remembered for a week. || Los guardias se saludan con un cabeceo mudo al cruzarse en la puerta, y un cabeceo sin respuesta se recuerda durante una semana.
A great pot of porridge bubbles at the back at all hours, and any hired hand coming off a shift is handed a bowl without a word. || Una gran olla de gachas hierve al fondo a todas horas, y a cada guardia que sale de turno le dan un cuenco sin una palabra.
Training swords of wood are kept in a barrel by the door, and visitors are invited to try one, to their lasting embarrassment. || Las espadas de madera de entrenamiento se guardan en un barril junto a la puerta, y se invita a los visitantes a probar una, para su vergüenza duradera.
A neat stack of references from past clients is kept in a box, and only the oldest is ever shown to a new one. || Una pila ordenada de referencias de antiguos clientes se guarda en una caja, y solo la más vieja se enseña a un cliente nuevo.
A black cat is kept in the barracks as the only creature allowed to refuse an order. || En el cuartel vive un gato negro, la única criatura a la que se permite desobedecer una orden.
Each hired hand has a pair of boots they refuse to replace, and the recruiter says this is the one rule that will never be enforced. || Cada guardia tiene un par de botas que se niega a cambiar, y quien recluta dice que esa es la única norma que nunca se hará cumplir.
A battered table is carved all over with initials and the recruiter says nothing about it, on the grounds that every initial was paid for. || Una mesa maltrecha está cubierta de iniciales talladas y quien recluta no dice nada, pues cada inicial se pagó.
A single candle is left lit on the sill at all hours, and the hired hands take it in turns to keep it alive. || Una sola vela se deja siempre encendida en el alféizar, y los guardias se turnan para mantenerla viva.
A hired hand is posted in the doorway at all hours, and the only greeting they have ever been heard to give is 'state your business'. || Un guardia está de pie en la puerta a todas horas, y el único saludo que se le ha oído es «diga a qué viene».
A stack of letters tied in ribbon is kept in a drawer, and the recruiter says each was sent by someone who wished to say thank you and did not know how. || En un cajón hay una pila de cartas atadas con cinta, y quien recluta dice que cada una la mandó alguien que quería dar las gracias y no sabía cómo.
A faded banner of the company hangs from the rafters, patched so many times that the original colours are guesswork. || Un estandarte desvaído de la compañía cuelga de las vigas, remendado tantas veces que sus colores originales son una conjetura.
"""

TRAITS_8["intrigue"] = """
The only light comes from a single shaded lamp, and the visitor's face is always in its shadow. || La única luz viene de una lámpara con pantalla, y el rostro del visitante siempre queda en su sombra.
A heavy curtain hangs behind the counter, and every few minutes it moves slightly, as if someone behind it were breathing. || Una cortina pesada cuelga tras el mostrador, y cada pocos minutos se mueve apenas, como si alguien respirara detrás.
The door has three locks, and a fourth keyhole that has been filled with wax. || La puerta tiene tres cerraduras y un cuarto ojo de llave relleno de cera.
Everybody who enters is offered a seat and a cup, and everybody who leaves is thanked in a different language. || A todo el que entra se le ofrece asiento y taza, y a todo el que sale se le agradece en una lengua distinta.
A small brass bell sits on the table, and nobody has ever been heard to ring it. || Sobre la mesa hay una campanilla de latón, y nadie ha oído nunca que la toquen.
A bowl of walnuts stands on the counter, and the cracking of each shell seems to mark a pause in the conversation. || Un cuenco de nueces está en el mostrador, y cada cáscara que se rompe parece marcar una pausa en la conversación.
The back room is lined with thick felt, and sound seems to vanish a few steps inside. || El cuarto trasero está forrado de fieltro grueso, y el sonido parece desaparecer unos pasos más adentro.
Shelves of unlabelled bottles stand in tidy rows, and the answer to every question about them is a courteous change of subject. || Estantes de botellas sin etiqueta se alinean ordenados, y a toda pregunta sobre ellas se responde con un cortés cambio de tema.
A faint smell of lavender and old paper hangs about the place, over something else that has been scrubbed away. || Un leve olor a lavanda y papel viejo flota en el lugar, sobre algo distinto que se ha fregado hasta quitarlo.
A mirror is set at an angle behind the counter, so that the person serving can see the door without turning. || Un espejo está colocado en ángulo tras el mostrador, de modo que quien atiende ve la puerta sin volverse.
A chessboard with a game in progress stands by the window, and no one has been seen to move a piece. || Junto a la ventana hay un tablero de ajedrez con una partida en curso, y nadie ha visto mover una pieza.
Customers are asked to leave their hats, and the hats are returned exchanged, which the hosts regard as a courtesy. || Se pide a los clientes que dejen el sombrero, y se les devuelve cambiado, lo cual los anfitriones consideran una cortesía.
There is a second, smaller door beside the first, and which one a visitor is shown to depends on a glance and a nod. || Hay una segunda puerta más pequeña junto a la primera, y a cuál conducen al visitante depende de una mirada y un cabeceo.
A rack of identical grey cloaks hangs by the door, and visitors are encouraged to take one for the evening. || Un perchero de capas grises idénticas cuelga junto a la puerta, y se anima a los visitantes a tomar una para la velada.
A bowl of coins from many lands sits on the shelf, and the hosts never explain whose they were. || Un cuenco de monedas de muchas tierras descansa en una balda, y los anfitriones nunca explican de quién fueron.
Visitors are greeted by name before they have said it, and then politely asked to forget how. || A los visitantes se les saluda por su nombre antes de que lo hayan dicho, y luego se les pide con educación que olviden cómo.
A ledger is kept open on a stand, and any attempt to read it is met with a quiet cough and a closed page. || Un libro de cuentas permanece abierto en un atril, y cualquier intento de leerlo se contesta con una tos discreta y una página que se cierra.
The windows are painted over to head height, and the lamp on the sill has never been lit by day. || Las ventanas están pintadas hasta la altura de la cabeza, y la lámpara del alféizar no se ha encendido nunca de día.
A faded playing card is stuck into the doorframe, and a new one replaces it each season. || Una carta de baraja desvaída está clavada en el marco de la puerta, y cada estación la sustituye una nueva.
A rug in the middle of the floor hides a trap door, or so the regulars say, and no one has wished to check. || Una alfombra en medio del suelo oculta una trampilla, o eso dicen los habituales, y a nadie le han dado ganas de comprobarlo.
Visitors who come twice are given the same chair, and visitors who come three times are given a different one. || A quien viene dos veces se le da la misma silla, y a quien viene tres se le da otra distinta.
A tray of tea is brought in before anything is asked, and the tea is always precisely the temperature at which people talk. || Antes de preguntar nada se trae una bandeja de té, y el té siempre está justo a la temperatura a la que la gente habla.
Small knots of coloured thread are tied to the rafters, and there is a rumour that each one stands for a debt. || Pequeños nudos de hilo de colores penden de las vigas, y corre el rumor de que cada uno representa una deuda.
A faint tapping travels along the wall, and the hosts say it is the pipes. || Un leve golpeteo recorre la pared, y los anfitriones dicen que son las tuberías.
Every shadow in the room seems to lean a little towards the door, as if listening for someone who has not yet arrived. || Cada sombra de la sala parece inclinarse un poco hacia la puerta, como si esperara a alguien que aún no ha llegado.
A bell wired to the door gives a single note that is nothing like any ordinary bell, and it is changed every few weeks. || Una campana unida a la puerta da una sola nota que no se parece a ninguna campana corriente, y se cambia cada pocas semanas.
A pot of black ink and a stack of blank slips are on the table, and a visitor who writes on one is not expected to say what. || Un tintero y una pila de papeletas en blanco están sobre la mesa, y quien escribe en una no tiene que decir qué.
A tidy row of keys on hooks has had every label scratched off, and the hosts can still name each at a glance. || Una hilera ordenada de llaves en ganchos tiene todas las etiquetas rascadas, y los anfitriones aún saben nombrar cada una de un vistazo.
A pair of spectacles hangs on a chain from the ceiling, and customers are asked to look through them before speaking. || Un par de anteojos cuelga de una cadena del techo, y se pide a los clientes que miren a través de ellos antes de hablar.
A voice in the next room is always reading a list of numbers, and it has never been the same list twice. || Una voz en la sala contigua lee siempre una lista de números, y nunca ha sido dos veces la misma lista.
A stuffed owl on a shelf has one eye that seems to be following visitors, and nobody has been brave enough to turn it round. || Una lechuza disecada en un estante tiene un ojo que parece seguir a los visitantes, y nadie ha sido tan valiente como para girarla.
A thin line of salt runs across the threshold, and it is renewed each morning with a ceremony that guests are discouraged from watching. || Una fina línea de sal cruza el umbral y se renueva cada mañana con un ritual que se desaconseja observar.
A scatter of papers covers the table, and every visitor is asked to leave their glove on one, to prove they are not the type to pry. || Un montón de papeles cubre la mesa, y a cada visitante se le pide que deje un guante sobre uno, para demostrar que no es de los que fisgonean.
A long corridor is lined with identical doors, and only the last is real. || Un largo pasillo está flanqueado por puertas idénticas, y solo la última es de verdad.
A little brass plate by the entrance bears a different name each week, and the hosts do not remember any of them. || Una placa de latón junto a la entrada lleva cada semana un nombre distinto, y los anfitriones no recuerdan ninguno.
A tattered map of the very house hangs on the wall, with several rooms marked in the wrong place on purpose. || Un mapa raído de la propia casa cuelga de la pared, con varias salas marcadas a propósito en el sitio equivocado.
A hand-lettered sign says 'no names, no promises', and the lettering is clearly a copy of a much older sign. || Un cartel rotulado a mano dice «sin nombres, sin promesas», y las letras son claramente la copia de un cartel mucho más viejo.
"""


TRAITS: dict[str, list[tuple[str, str]]] = {}

TRAITS["tavern"] = [
    (
        "Every chair has legs of a different length, and the regulars know which to take.",
        "Cada silla tiene las patas de un largo distinto, y los habituales saben cuál elegir.",
    ),
    (
        "The tavern keeper rings a cracked bell once for every stranger who walks in.",
        "Quien atiende la taberna toca una campana rajada una vez por cada forastero que entra.",
    ),
    (
        "Nobody drinks standing: a stool is pushed under you before you can order.",
        "Aquí nadie bebe de pie: te empujan un taburete antes de que pidas.",
    ),
    (
        "The only soup is whatever the day's first customer brings in a pot.",
        "La única sopa es la que trae en una olla el primer cliente del día.",
    ),
    (
        "Coins go into a clay jar by the door instead of into a hand, and nobody counts them.",
        "Las monedas se echan en una jarra de barro junto a la puerta en vez de entregarse, y nadie las cuenta.",
    ),
    (
        "The walls are covered in chalk tallies left by drinkers who swear they will settle up by spring.",
        "Las paredes están cubiertas de rayas de tiza de bebedores que juran saldar la cuenta en primavera.",
    ),
    (
        "Dice are forbidden, but there is always a game of knucklebones going in the corner.",
        "Los dados están prohibidos, pero en el rincón siempre hay una partida de tabas.",
    ),
    (
        "A one-eyed cat sleeps on the best seat by the fire, and nobody moves it.",
        "Un gato tuerto duerme en el mejor asiento junto al fuego, y nadie lo mueve.",
    ),
    (
        "The ale comes in mismatched mugs, and each regular has one that nobody else may touch.",
        "La cerveza llega en jarras desparejadas, y cada habitual tiene una que nadie más puede tocar.",
    ),
    (
        "Singing is welcome, but the last verse must be a rude one or the room falls silent.",
        "Se puede cantar, pero el último verso tiene que ser grosero o la sala enmudece.",
    ),
    (
        "A single cloak hangs on a hook by the fire, and nobody has ever claimed it.",
        "Una única capa cuelga de un gancho junto al fuego, y nadie la ha reclamado nunca.",
    ),
    (
        "The tavern keeper greets strangers with a question instead of a drink and writes the answer on a slate.",
        "Quien atiende la taberna recibe a los forasteros con una pregunta en vez de una bebida y anota la respuesta en una pizarra.",
    ),
]

TRAITS["inn"] = [
    (
        "The innkeeper never rents the room at the end of the corridor, and charges double to anyone who asks why.",
        "Quien lleva la posada nunca alquila la habitación del fondo del pasillo, y cobra el doble a quien pregunta por qué.",
    ),
    (
        "Every guest finds a candle and a pinch of salt on the pillow, and the house insists they be left untouched until morning.",
        "Cada huésped encuentra una vela y una pizca de sal sobre la almohada, y la casa pide que no se toquen hasta la mañana.",
    ),
    (
        "The stairs creak in a fixed order, so the regulars can tell who is coming up by the tune.",
        "Los escalones crujen siempre en el mismo orden, y los habituales saben quién sube por la melodía.",
    ),
    (
        "Boots are left at the door in a long row, and the innkeeper knows whose is whose without looking.",
        "Las botas se dejan en la puerta en una larga hilera, y quien lleva la posada sabe de quién es cada par sin mirar.",
    ),
    (
        "A lamp burns in the window all night, and the innkeeper refuses to say who it is for.",
        "Una lámpara arde toda la noche en la ventana, y quien lleva la posada se niega a decir para quién.",
    ),
    (
        "Beds are priced by how close they sit to the hearth, and the cheapest is under the stairs.",
        "Las camas se pagan según su cercanía al hogar, y la más barata está bajo la escalera.",
    ),
    (
        "A shelf in the common room holds odd belongings left behind by guests, each with a ribbon and a date.",
        "Un estante de la sala común guarda objetos olvidados por los huéspedes, cada uno con una cinta y una fecha.",
    ),
    (
        "Breakfast is served on a single long table, and sitting anywhere but the end is thought rude.",
        "El desayuno se sirve en una sola mesa larga, y sentarse en cualquier sitio que no sea la cabecera se considera una descortesía.",
    ),
    (
        "The doors have no locks, only a small brass bell that rings if they are opened in the night.",
        "Las puertas no tienen cerradura, solo una campanilla de latón que suena si se abren de noche.",
    ),
    (
        "The beams are hung with dried herbs and old keys, and guests are asked to add one of their own.",
        "De las vigas cuelgan hierbas secas y llaves viejas, y se pide a los huéspedes que añadan una propia.",
    ),
    (
        "Quiet falls at the stroke of the third hour past dusk, and the innkeeper counts it by tapping a spoon on a jug.",
        "El silencio llega a la tercera hora tras el anochecer, y quien lleva la posada lo marca golpeando una cuchara contra una jarra.",
    ),
    (
        "The innkeeper keeps a guest book in which the last page is always left blank on purpose.",
        "Quien lleva la posada guarda un libro de huéspedes cuya última página siempre se deja en blanco a propósito.",
    ),
]

TRAITS["smith"] = [
    (
        "The hammer falls in a slow, uneven rhythm that the neighbours say is a tune.",
        "El martillo cae con un ritmo lento e irregular que los vecinos aseguran que es una melodía.",
    ),
    (
        "A horseshoe nailed above the door is worn smooth, because every customer touches it on the way in.",
        "Una herradura clavada sobre la puerta está lisa de desgaste, porque todo el que entra la toca.",
    ),
    (
        "The smith works with the shutters open and answers questions only between two strikes.",
        "Quien lleva la forja trabaja con las contraventanas abiertas y solo responde entre dos golpes.",
    ),
    (
        "Finished pieces are quenched in a trough that smells faintly of apples.",
        "Las piezas terminadas se templan en un abrevadero que huele ligeramente a manzana.",
    ),
    (
        "Every blade leaves the forge with a tiny mark hidden near the hilt, and the smith will not say what it means.",
        "Cada hoja sale de la forja con una marca diminuta escondida junto a la empuñadura, y quien lleva la forja no quiere decir qué significa.",
    ),
    (
        "An anvil older than the building sits in the yard, and children are dared to lift its rusted chain.",
        "En el patio hay un yunque más viejo que el edificio, y a los niños los retan a levantar su cadena oxidada.",
    ),
    (
        "Charcoal is stacked to the rafters, and the smith sorts it by size in a ritual nobody else may help with.",
        "El carbón se apila hasta las vigas, y quien lleva la forja lo clasifica por tamaños en un rito en el que nadie más puede ayudar.",
    ),
    (
        "The apprentice sweeps the same patch of floor every hour, and the smith insists it is not for cleanliness.",
        "El aprendiz barre el mismo trozo de suelo cada hora, y quien lleva la forja insiste en que no es por limpieza.",
    ),
    (
        "A row of bent nails hangs by the door, each labelled with the name of the mistake that made it.",
        "Junto a la puerta cuelga una hilera de clavos torcidos, cada uno con una etiqueta que nombra el error que lo torció.",
    ),
    (
        "No order is taken after dusk, and the forge is banked with a prayer-like muttering.",
        "No se acepta ningún encargo tras el anochecer, y la forja se cubre de ceniza entre murmullos casi de oración.",
    ),
    (
        "The smith charges by weight for iron and by silence for repairs, giving a discount to customers who do not complain.",
        "Quien lleva la forja cobra el hierro por peso y las reparaciones por silencio, y hace descuento a quien no se queja.",
    ),
    (
        "Every tool in the shop hangs from its own carved peg, and a missing one is noticed before the customer is.",
        "Cada herramienta del taller cuelga de su propia clavija tallada, y quien lleva la forja nota si falta una antes que al cliente.",
    ),
]

TRAITS["healer"] = [
    (
        "Bundles of drying herbs hang from every beam, and the smell reaches the street before the door does.",
        "De cada viga cuelgan manojos de hierbas secándose, y el olor llega a la calle antes que la puerta.",
    ),
    (
        "Patients wait on a bench carved with the names of the ailments the house has cured, and a few are crossed out.",
        "Los pacientes esperan en un banco grabado con los nombres de los males que la casa ha curado, y algunos están tachados.",
    ),
    (
        "The keeper washes both hands in a bowl of vinegar before saying a single word.",
        "Quien atiende la casa se lava las dos manos en un cuenco de vinagre antes de pronunciar una sola palabra.",
    ),
    (
        "A jar of honey sits on the counter, and every visitor is made to taste a spoonful whether they are ill or not.",
        "Un tarro de miel descansa en el mostrador, y todo visitante debe probar una cucharada esté enfermo o no.",
    ),
    (
        "The windows are covered in paper cut into small stars, so the light falls in speckles on the floor.",
        "Las ventanas están cubiertas de papel recortado en pequeñas estrellas, de modo que la luz cae en motas sobre el suelo.",
    ),
    (
        "Bills are paid in whatever the patient can spare: a basket of eggs, a mended roof, a day of company.",
        "Las cuentas se pagan con lo que el paciente pueda dar: una cesta de huevos, un tejado arreglado, un día de compañía.",
    ),
    (
        "A small garden grows by the door, with each bed fenced and labelled in a hand too neat to be rushed.",
        "Junto a la puerta crece un huertecillo cuyos bancales están vallados y rotulados con una letra demasiado cuidada para ser apresurada.",
    ),
    (
        "A brass scale on the counter weighs everything, even the keeper's tea, down to the last grain.",
        "Una balanza de latón sobre el mostrador pesa todo, hasta el té de quien atiende la casa, hasta el último grano.",
    ),
    (
        "The keeper hums while working and stops only when the news is bad.",
        "Quien atiende la casa tararea mientras trabaja y solo se detiene cuando las noticias son malas.",
    ),
    (
        "Shelves of unlabelled jars line the walls, and the keeper finds the right one in the dark without hesitation.",
        "Las paredes están cubiertas de estantes con tarros sin etiqueta, y quien atiende la casa encuentra el correcto a oscuras sin dudar.",
    ),
    (
        "No one is turned away at night, but a bell must be rung three times, and the keeper answers only the third.",
        "Nadie es rechazado de noche, pero hay que tocar la campana tres veces, y quien atiende la casa solo responde a la tercera.",
    ),
    (
        "A cot always stands ready by the stove, made up with fresh linen that has never been used.",
        "Junto a la estufa siempre hay un catre preparado, con ropa blanca limpia que nunca ha sido usada.",
    ),
]

TRAITS["temple"] = [
    (
        "A single bell hangs in the hall, and it is rung only by whoever arrives first each morning.",
        "En el salón cuelga una única campana, que solo toca quien llega primero cada mañana.",
    ),
    (
        "Worshippers leave their shoes in neat pairs at the threshold, and the pairs are never mixed up.",
        "Los fieles dejan los zapatos en pares ordenados en el umbral, y los pares nunca se mezclan.",
    ),
    (
        "The floor is worn into two shallow grooves where generations have walked to the same spot.",
        "El suelo está gastado en dos surcos poco profundos por donde generaciones han caminado hasta el mismo punto.",
    ),
    (
        "The air smells of beeswax and cold stone, and the priest speaks softly even outside the hours of service.",
        "El aire huele a cera de abeja y a piedra fría, y quien oficia habla en voz baja incluso fuera de las horas del culto.",
    ),
    (
        "Candles are lit in rows, one for each person the congregation has promised to remember, and the rows grow longer each year.",
        "Las velas se encienden en filas, una por cada persona a la que la comunidad ha prometido recordar, y las filas se alargan cada año.",
    ),
    (
        "A wooden chest by the door takes offerings of any kind, and the priest records each one in a small book.",
        "Un cofre de madera junto a la puerta recibe ofrendas de cualquier clase, y quien oficia anota cada una en un librito.",
    ),
    (
        "The windows are filled with panes of different colours, none matching, mended over the years with whatever glass could be found.",
        "Las ventanas están llenas de cristales de colores distintos que no combinan, remendados con los años con el vidrio que se ha podido conseguir.",
    ),
    (
        "Visitors are asked to say one true thing aloud before entering, and the priest never comments on it.",
        "Se pide a los visitantes que digan en voz alta una cosa verdadera antes de entrar, y quien oficia nunca la comenta.",
    ),
    (
        "A stone bench along the wall is kept free for the weary, and no one is asked why they are there.",
        "Un banco de piedra a lo largo del muro se guarda libre para los cansados, y a nadie se le pregunta por qué está allí.",
    ),
    (
        "The doors stand open from dawn until the last light, and no one remembers them ever being barred.",
        "Las puertas están abiertas desde el alba hasta la última luz, y nadie recuerda que se hayan atrancado nunca.",
    ),
    (
        "An old tapestry covers one wall, so faded that the faithful tell three different versions of what it shows.",
        "Un viejo tapiz cubre un muro, tan desvaído que los fieles cuentan tres versiones distintas de lo que representa.",
    ),
    (
        "Hymns are sung without instruments, and a dropped note is greeted with a gentle laugh rather than a frown.",
        "Los himnos se cantan sin instrumentos, y una nota fallida se recibe con una risa suave en vez de un ceño fruncido.",
    ),
]

TRAITS["shrine"] = [
    (
        "A ring of smooth stones surrounds it, each left by a visitor and each, they say, carrying a wish.",
        "Lo rodea un círculo de piedras lisas, cada una dejada por un visitante y cada una, dicen, con un deseo.",
    ),
    (
        "Ribbons of every colour are tied to a nearby branch, and the oldest have faded to the colour of ash.",
        "En una rama cercana hay atadas cintas de todos los colores, y las más viejas han palidecido hasta el color de la ceniza.",
    ),
    (
        "A small bowl of water is always full, and no one has ever been seen filling it.",
        "Un pequeño cuenco de agua siempre está lleno, y nunca se ha visto a nadie llenarlo.",
    ),
    (
        "Visitors touch the stone with two fingers and then their lips, a gesture so old nobody knows its meaning.",
        "Los visitantes tocan la piedra con dos dedos y luego se los llevan a los labios, un gesto tan antiguo que nadie sabe qué significa.",
    ),
    (
        "A single candle burns in a niche, sheltered from the wind by a clay hood blackened with soot.",
        "Una sola vela arde en un nicho, protegida del viento por una caperuza de barro ennegrecida de hollín.",
    ),
    (
        "Fresh flowers appear every morning, and everyone is certain somebody else is leaving them.",
        "Cada mañana aparecen flores frescas, y todos están seguros de que las deja otro.",
    ),
    (
        "A carved face, worn almost smooth by hands, looks out from the stone, and children claim it changes expression.",
        "Un rostro tallado, casi liso por el roce de las manos, mira desde la piedra, y los niños aseguran que cambia de expresión.",
    ),
    (
        "Coins are pressed into the cracks of the base, and the oldest are so worn their faces cannot be told.",
        "Las monedas se hunden en las grietas de la base, y las más viejas están tan gastadas que no se distingue su cara.",
    ),
    (
        "A faded cloth, tied around it each year, forms a thick band the colour of the seasons.",
        "Una tela desvaída, atada cada año a su alrededor, forma una gruesa banda del color de las estaciones.",
    ),
    (
        "The ground in front is worn bare in the shape of a kneeling figure.",
        "El suelo delante está desgastado hasta quedar pelado con la forma de una figura arrodillada.",
    ),
    (
        "Nobody speaks aloud within a few paces of it, and even the dogs seem to lower their voices.",
        "Nadie habla en voz alta a pocos pasos de allí, y hasta los perros parecen bajar la voz.",
    ),
    (
        "Small figures of clay, no bigger than a thumb, are left in rows on a ledge, each one a little different.",
        "Figuritas de barro, no mayores que un pulgar, se dejan en hilera en una repisa, cada una un poco distinta.",
    ),
]

TRAITS["grove"] = [
    (
        "The trees lean slightly toward a clearing at the centre, as if listening.",
        "Los árboles se inclinan ligeramente hacia un claro central, como si escucharan.",
    ),
    (
        "Strips of cloth hang from the low branches, each knotted in a pattern that belongs to one family.",
        "De las ramas bajas cuelgan tiras de tela, cada una anudada con un dibujo propio de una familia.",
    ),
    (
        "No axe, knife or saw is allowed beyond the first oak, and a basket of fallen wood stands there for those who need it.",
        "Más allá del primer roble no se permite hacha, cuchillo ni sierra, y allí hay una cesta de leña caída para quien la necesite.",
    ),
    (
        "A ring of moss-covered stones lies at the centre, and nothing grows inside it but grass.",
        "En el centro hay un círculo de piedras cubiertas de musgo, y dentro de él no crece más que hierba.",
    ),
    (
        "Birds are strangely quiet near the oldest trunk, and loud everywhere else.",
        "Los pájaros callan de forma extraña junto al tronco más viejo, y arman jaleo en todas partes menos ahí.",
    ),
    (
        "A path of pale stepping stones winds in, laid so that it can only be walked slowly.",
        "Un sendero de losas claras serpentea hacia dentro, colocado de modo que solo se puede recorrer despacio.",
    ),
    (
        "Visitors bring a small gift of seed or grain and scatter it at the roots before saying anything.",
        "Los visitantes traen un pequeño regalo de semilla o grano y lo esparcen entre las raíces antes de decir nada.",
    ),
    (
        "A hollow trunk serves as a cupboard for candle stubs, flints and folded notes, and nobody has ever stolen from it.",
        "Un tronco hueco hace de alacena para cabos de vela, pedernales y notas dobladas, y nadie ha robado nunca de él.",
    ),
]

TRAITS["bank"] = [
    (
        "Coins are counted aloud in a dull voice, and everyone in the room is expected to count along silently.",
        "Las monedas se cuentan en voz alta con voz monótona, y se espera que todos en la sala cuenten en silencio.",
    ),
    (
        "A heavy iron door stands propped open all day, with a brass plate on it that has been polished past legibility.",
        "Una pesada puerta de hierro permanece abierta todo el día, con una placa de latón pulida hasta no poder leerse.",
    ),
    (
        "Every clerk wears a pair of cotton gloves, and the ledger is never touched with bare hands.",
        "Cada empleado lleva guantes de algodón, y el libro de cuentas nunca se toca con las manos desnudas.",
    ),
    (
        "A scale stands at the counter, and visitors are weighed in coin only after they have been weighed up in the eye.",
        "Una balanza preside el mostrador, y a los visitantes se les pesa en moneda solo tras haberlos pesado con la mirada.",
    ),
    (
        "A tall clock ticks loudly in the hall, and customers say it is set five minutes slow so that no one feels rushed.",
        "Un reloj alto marca con fuerza el tiempo en el vestíbulo, y los clientes dicen que va cinco minutos atrasado para que nadie se sienta apurado.",
    ),
    (
        "Tea is offered before any business, and refusing it is thought to be a small insult.",
        "Se ofrece té antes de cualquier asunto, y rechazarlo se considera una pequeña ofensa.",
    ),
    (
        "Receipts are written in two colours of ink, and the owner is proud of knowing which shade belongs to which year.",
        "Los recibos se escriben con dos colores de tinta, y quien lleva el banco se enorgullece de saber qué tono corresponde a cada año.",
    ),
    (
        "A single stool is placed before the counter, and it is the owner's quiet way of telling borrowers to sit down.",
        "Un único taburete se coloca ante el mostrador, y es la manera discreta de quien lleva el banco de decir a los deudores que se sienten.",
    ),
]

TRAITS["scribe"] = [
    (
        "Every surface is covered in sheets of paper held down by stones, and the scribe can find any of them without looking up.",
        "Todas las superficies están cubiertas de hojas sujetas con piedras, y quien lleva el despacho encuentra cualquiera sin levantar la vista.",
    ),
    (
        "The scribe writes with a left hand stained blue to the wrist and refuses to explain why.",
        "Quien lleva el despacho escribe con la mano izquierda teñida de azul hasta la muñeca y se niega a explicar por qué.",
    ),
    (
        "A jar of quills, each trimmed differently, stands by the door, and each customer is invited to choose one.",
        "Un tarro de plumas, cada una cortada de manera distinta, está junto a la puerta, y se invita a cada cliente a elegir una.",
    ),
    (
        "The room smells of lamp oil and damp paper, and a thin cat patrols the shelves for mice.",
        "La sala huele a aceite de lámpara y a papel húmedo, y un gato flaco patrulla los estantes en busca de ratones.",
    ),
    (
        "Letters are read aloud to those who cannot read, and the scribe never repeats what was said once the door has closed.",
        "Las cartas se leen en voz alta a quien no sabe leer, y quien lleva el despacho nunca repite lo dicho una vez cerrada la puerta.",
    ),
    (
        "Charges depend on the length of the message and on whether it is good news; bad news costs a little more.",
        "El precio depende de la longitud del mensaje y de si es buena noticia; las malas cuestan un poco más.",
    ),
    (
        "A small wooden hand on the wall points at a clock that is always a few minutes wrong.",
        "Una pequeña mano de madera en la pared señala un reloj que siempre anda unos minutos desacertado.",
    ),
    (
        "Quiet is enforced with a raised finger, and a crooked sign says that coughing is allowed only in the margins.",
        "El silencio se impone con un dedo alzado, y un cartel torcido dice que solo se puede toser en los márgenes.",
    ),
]

TRAITS["library"] = [
    (
        "Shelves climb to the ceiling, and a single ladder on wheels is shared by everyone who comes in.",
        "Los estantes suben hasta el techo, y una única escalera con ruedas la comparten todos los que entran.",
    ),
    (
        "Readers must sign a slate before taking a book down, and wipe it clean when they put it back.",
        "Los lectores deben firmar una pizarra antes de bajar un libro, y borrarla al devolverlo.",
    ),
    (
        "A reading table is carved with the initials of everyone who has fallen asleep at it.",
        "Una mesa de lectura lleva grabadas las iniciales de todos los que se han quedado dormidos en ella.",
    ),
    (
        "The air is dry and smells of old leather, and a small stove is lit only for the hour before dusk.",
        "El aire es seco y huele a cuero viejo, y una pequeña estufa solo se enciende la hora previa al anochecer.",
    ),
    (
        "Books are chained to the shelves in one corner and freely lent in another, and the librarian will not explain the difference.",
        "En un rincón los libros están encadenados a los estantes y en otro se prestan libremente, y quien lleva la biblioteca no explica la diferencia.",
    ),
    (
        "A hand-drawn map of the shelves hangs by the door, and half of it is crossed out and redrawn.",
        "Un mapa dibujado a mano de los estantes cuelga junto a la puerta, y la mitad está tachada y vuelta a dibujar.",
    ),
    (
        "Whispering is permitted, but each whisper is answered by the creak of a particular floorboard.",
        "Se permite susurrar, pero cada susurro recibe como respuesta el crujido de una tabla concreta del suelo.",
    ),
    (
        "A bowl of dried flowers sits at the desk, each one pressed from a day when a book was returned late.",
        "Un cuenco de flores secas descansa en el mostrador, cada una prensada de un día en que se devolvió un libro con retraso.",
    ),
]

TRAITS["mage"] = [
    (
        "Jars of coloured powder line the windowsill, and the head of the house forbids anyone from shaking them.",
        "Tarros de polvos de colores alinean el alféizar, y quien dirige la casa prohíbe que nadie los agite.",
    ),
    (
        "A faint smell of burnt sugar hangs in the air, and the candles burn a slightly different colour each hour.",
        "En el aire flota un leve olor a azúcar quemado, y las velas arden con un color ligeramente distinto cada hora.",
    ),
    (
        "A brass instrument with too many dials ticks on a shelf, and its readings are written daily on a slate.",
        "En un estante tictaquea un instrumento de latón con demasiados diales, y sus lecturas se anotan cada día en una pizarra.",
    ),
    (
        "The door has three different handles, and only one of them opens it.",
        "La puerta tiene tres tiradores distintos, y solo uno de ellos la abre.",
    ),
    (
        "Visitors are asked to leave their rings at the door, in a dish that is never emptied.",
        "Se pide a los visitantes que dejen los anillos en la puerta, en un plato que nunca se vacía.",
    ),
    (
        "A stuffed owl in the corner has a slightly different expression every day, and the head of the house says it is a coincidence.",
        "Una lechuza disecada en el rincón tiene cada día una expresión algo distinta, y quien dirige la casa dice que es casualidad.",
    ),
    (
        "A chalk circle is drawn on the floor each morning and scrubbed away each night, and nobody may step inside it.",
        "Cada mañana se traza un círculo de tiza en el suelo y cada noche se borra, y nadie puede pisar dentro.",
    ),
    (
        "Questions are answered with a question, and the head of the house keeps a tally of how many were truly useful.",
        "Las preguntas se responden con otra pregunta, y quien dirige la casa lleva la cuenta de cuántas fueron realmente útiles.",
    ),
]

TRAITS["stables"] = [
    (
        "Each stall has a name board, and the names are the horses' own as well as the previous tenants'.",
        "Cada cuadra tiene una tablilla con nombre, y los nombres son los de los caballos y también los de los inquilinos anteriores.",
    ),
    (
        "The air smells of hay and warm leather, and the ostler hums a different tune to every animal.",
        "El aire huele a heno y a cuero tibio, y quien cuida las cuadras canturrea una melodía distinta a cada animal.",
    ),
    (
        "A battered saddle hangs by the door and is never for sale, however much is offered.",
        "Una silla de montar maltrecha cuelga junto a la puerta y nunca está en venta, por mucho que se ofrezca.",
    ),
    (
        "Every animal is groomed before being fed, and the ostler says that anyone who rushes the order will be refused service.",
        "A cada animal se le cepilla antes de darle de comer, y quien cuida las cuadras dice que a quien altere el orden se le negará el servicio.",
    ),
    (
        "A line of horseshoes nailed along the beam records every beast that has died here of old age.",
        "Una hilera de herraduras clavadas en la viga recuerda a cada animal que ha muerto aquí de viejo.",
    ),
    (
        "A scruffy goat roams the yard and calms the nervous horses, and is treated with the greatest respect.",
        "Una cabra desaliñada deambula por el patio y calma a los caballos nerviosos, y se la trata con el mayor respeto.",
    ),
    (
        "A water trough carved from a single block of stone stands in the yard, and nobody remembers how it got there.",
        "En el patio hay un abrevadero tallado en un solo bloque de piedra, y nadie recuerda cómo llegó allí.",
    ),
    (
        "The ostler knows each animal by its footfall alone and calls its name before it comes through the gate.",
        "Quien cuida las cuadras reconoce a cada animal solo por sus pasos y dice su nombre antes de que cruce la puerta.",
    ),
]

TRAITS["travel"] = [
    (
        "A great map of rubbed leather covers one wall, with pins of many colours and a few holes where pins have been lost.",
        "Un gran mapa de cuero gastado cubre una pared, con alfileres de muchos colores y algunos agujeros donde se han perdido.",
    ),
    (
        "A row of worn packs sits by the door, each labelled with the name of its former owner and the date it was left.",
        "Una fila de mochilas gastadas descansa junto a la puerta, cada una con el nombre de su antiguo dueño y la fecha en que se dejó.",
    ),
    (
        "A bell hangs by the door and is rung once at every departure, whatever the hour.",
        "Una campana cuelga junto a la puerta y se toca una vez en cada partida, a cualquier hora.",
    ),
    (
        "The guide's boots, resoled so many times that nobody knows their original leather, sit on a shelf like a trophy.",
        "Las botas de quien guía a los viajeros, remontadas tantas veces que nadie conoce su cuero original, descansan en un estante como un trofeo.",
    ),
    (
        "A chalkboard lists the day's departures, and a thick line is drawn under the one that is never allowed to leave late.",
        "Una pizarra enumera las salidas del día, y una línea gruesa subraya la que nunca puede salir con retraso.",
    ),
    (
        "A chest of lost gloves, hats and umbrellas stands in the hall, and any traveller is welcome to borrow one.",
        "En el vestíbulo hay un arcón de guantes, sombreros y paraguas perdidos, y cualquier viajero puede tomar uno prestado.",
    ),
    (
        "Charges are quoted in days rather than coin, and the clerk adjusts them with a wink according to the traveller's patience.",
        "Los precios se dan en días en vez de en monedas, y el empleado los ajusta con un guiño según la paciencia del viajero.",
    ),
    (
        "A small shrine to lost travellers sits on the counter: a lamp, a cup and a folded scrap of cloth.",
        "En el mostrador hay un pequeño altar a los viajeros perdidos: una lámpara, una copa y un trozo de tela doblado.",
    ),
]

TRAITS["food"] = [
    (
        "The day's first batch is set on the sill, and the neighbours say they can tell the hour by the smell.",
        "La primera hornada del día se pone en el alféizar, y los vecinos dicen que saben la hora por el olor.",
    ),
    (
        "A chalkboard lists today's goods in a hand that wobbles whenever the owner is in a good mood.",
        "Una pizarra enumera los productos del día con una letra que tiembla cada vez que quien lleva el negocio está de buen humor.",
    ),
    (
        "Every customer is given a taste of something before being asked what they want.",
        "A cada cliente se le da a probar algo antes de preguntarle qué quiere.",
    ),
    (
        "Hooks, hams, braids of onions and strings of dried peppers hang so thickly that tall visitors must duck.",
        "De los ganchos cuelgan jamones, trenzas de cebolla y ristras de pimientos secos tan apretados que los visitantes altos deben agacharse.",
    ),
    (
        "The owner weighs everything twice, once for the customer and once, quietly, for the house.",
        "Quien lleva el negocio lo pesa todo dos veces, una para el cliente y otra, discretamente, para la casa.",
    ),
    (
        "A bench by the door is reserved for anyone who has nothing to pay, and they are served last but never least.",
        "Un banco junto a la puerta se reserva para quien no tiene con qué pagar, a quien se sirve el último pero nunca el peor.",
    ),
    (
        "The floor is dusted with flour or sawdust, depending on the day of the week, and customers learn to read it.",
        "El suelo se espolvorea con harina o serrín según el día de la semana, y los clientes aprenden a interpretarlo.",
    ),
    (
        "A small iron bell announces fresh goods, and a rival bell somewhere nearby always answers a moment later.",
        "Una pequeña campana de hierro anuncia lo recién hecho, y una campana rival, en algún lugar cercano, siempre responde un instante después.",
    ),
]

TRAITS["stores"] = [
    (
        "Every shelf is labelled in two hands, and the quartermaster notes the difference as a matter of pride.",
        "Cada estante está rotulado con dos letras distintas, y quien lleva el almacén señala la diferencia con orgullo.",
    ),
    (
        "Goods are signed out in a thick book, and the quartermaster reads the previous entry aloud before writing a new one.",
        "Los pertrechos se entregan contra firma en un libro grueso, y quien lleva el almacén lee en voz alta la entrada anterior antes de escribir una nueva.",
    ),
    (
        "The air smells of oiled leather and tallow, and lanterns hang from every beam in orderly rows.",
        "El aire huele a cuero engrasado y a sebo, y de cada viga cuelgan farolillos en filas ordenadas.",
    ),
    (
        "A brass scale and a notched ruler hang at the door, and no one is exempt from being measured.",
        "Una balanza de latón y una regla con muescas cuelgan en la puerta, y nadie se libra de ser medido.",
    ),
    (
        "A tin of boiled sweets sits by the counter and is refilled only for those who return their equipment clean.",
        "Una lata de caramelos descansa junto al mostrador y solo se rellena para quienes devuelven su equipo limpio.",
    ),
    (
        "A battered cart is parked in the corner, and nobody is allowed to say what it is waiting for.",
        "Un carro maltrecho está aparcado en un rincón, y nadie puede decir qué espera.",
    ),
    (
        "The quartermaster counts everything twice and never trusts a number that came out the same way both times.",
        "Quien lleva el almacén lo cuenta todo dos veces y nunca se fía de un número que haya salido igual en ambas.",
    ),
    (
        "A chart on the wall shows where each item is stored, and the quartermaster is the only one who understands it.",
        "Un cuadro en la pared muestra dónde está cada cosa, y quien lleva el almacén es el único que lo entiende.",
    ),
]

TRAITS["craft"] = [
    (
        "Half-finished work covers the benches, and every piece wears a tag with the name of the person who asked for it.",
        "Trabajos a medias cubren los bancos, y cada pieza lleva una etiqueta con el nombre de quien la encargó.",
    ),
    (
        "The maker works with the door open and talks to the work as if it could answer.",
        "Quien lleva el taller trabaja con la puerta abierta y habla a la obra como si pudiera responder.",
    ),
    (
        "A shelf of rejected pieces stands above the bench, kept as a reminder, and every one of them is better than most things for sale elsewhere.",
        "Sobre el banco hay un estante de piezas rechazadas, guardadas como recordatorio, y cada una es mejor que la mayoría de lo que se vende en otras partes.",
    ),
    (
        "Tools hang on a board in the exact shape of their own outline, so that a missing one leaves a plain gap.",
        "Las herramientas cuelgan de un tablero con el contorno dibujado de cada una, de modo que si falta alguna queda un hueco evidente.",
    ),
    (
        "The maker will not take a commission without first being told who it is for and what they are like.",
        "Quien lleva el taller no acepta un encargo sin que antes le digan para quién es y cómo es esa persona.",
    ),
    (
        "A wall of samples is kept at eye level, and each is labelled with the year and the mistake that taught the most.",
        "Una pared de muestras se mantiene a la altura de los ojos, cada una rotulada con el año y el error del que más se aprendió.",
    ),
    (
        "The workshop smells of shavings, wax and a faint hint of burnt toast that nobody can explain.",
        "El taller huele a virutas, cera y un ligero aroma a tostada quemada que nadie sabe explicar.",
    ),
    (
        "Customers are asked to sit and watch the work for a moment before they speak, and many leave without asking anything.",
        "Se pide a los clientes que se sienten a mirar el trabajo un momento antes de hablar, y muchos se marchan sin preguntar nada.",
    ),
]

TRAITS["guards"] = [
    (
        "A row of cloaks in one colour hangs by the door, and the hired hands change them only when the cloth wears through.",
        "Una hilera de capas de un mismo color cuelga junto a la puerta, y los contratados solo las cambian cuando la tela se gasta.",
    ),
    (
        "The recruiter asks every client three questions and writes down only the answer to the third.",
        "Quien dirige la compañía hace tres preguntas a cada cliente y solo anota la respuesta a la tercera.",
    ),
    (
        "A battered drum stands in the corner and is struck once at the start of every contract.",
        "Un tambor abollado reposa en un rincón y se toca una vez al comienzo de cada contrato.",
    ),
    (
        "Each hired hand carries a small wooden token with a number, and the recruiter knows every token by weight.",
        "Cada contratado lleva una pequeña ficha de madera con un número, y quien dirige la compañía reconoce cada ficha por el peso.",
    ),
    (
        "Boots are polished to a shine in the entrance, and the polish is applied in full view of every customer.",
        "Las botas se lustran hasta brillar en la entrada, y se hace a la vista de todos los clientes.",
    ),
    (
        "A chart of rotations covers one wall, and the recruiter will only discuss it with clients who have read it first.",
        "Un cuadro de turnos cubre una pared, y quien dirige la compañía solo lo comenta con los clientes que lo han leído antes.",
    ),
    (
        "A list of rules hangs by the counter, and the first of them is that no job is ever started on an empty stomach.",
        "Junto al mostrador cuelga una lista de reglas, y la primera es que nunca se empieza un trabajo con el estómago vacío.",
    ),
    (
        "A tin cup sits on the counter for tips, and the recruiter swears every coin in it goes to a different cause each week.",
        "Una taza de hojalata está sobre el mostrador para las propinas, y quien dirige la compañía jura que cada moneda va a una causa distinta cada semana.",
    ),
]

TRAITS["intrigue"] = [
    (
        "The door has no sign, only a small chalk mark that changes position every few days.",
        "La puerta no tiene letrero, solo una pequeña marca de tiza que cambia de sitio cada pocos días.",
    ),
    (
        "A single candle burns in the window of a room otherwise kept dark, and visitors are expected to ask no questions about it.",
        "Una sola vela arde en la ventana de una sala que por lo demás se mantiene a oscuras, y no se espera que los visitantes pregunten por ella.",
    ),
    (
        "Visitors are asked to sit with their backs to the wall, and the chairs are arranged so that there is no other way to sit.",
        "Se pide a los visitantes que se sienten de espaldas a la pared, y las sillas están dispuestas de modo que no hay otra manera de sentarse.",
    ),
    (
        "The conversation begins with a remark about the weather, and the whole thing is over by the time the second remark is made.",
        "La conversación empieza con un comentario sobre el tiempo, y todo ha terminado cuando se hace el segundo.",
    ),
    (
        "A deck of cards lies on the table, and no one ever deals them.",
        "Sobre la mesa hay una baraja, y nadie reparte nunca.",
    ),
    (
        "Anyone who enters is offered a drink they did not ask for, and what they do with it is noted.",
        "A quien entra se le ofrece una bebida que no pidió, y lo que haga con ella se anota.",
    ),
    (
        "A tidy shelf of identical grey books stands by the door, and the owner says each one is blank.",
        "Junto a la puerta hay un estante ordenado de libros grises idénticos, y quien regenta el local dice que todos están en blanco.",
    ),
    (
        "The owner wears gloves indoors and out, and keeps a cat that is said to know all the secrets of the house.",
        "Quien regenta el local usa guantes dentro y fuera, y tiene un gato que, según se dice, conoce todos los secretos de la casa.",
    ),
]

# Many more traits and stories for every family, after the first lists
for _family, _block in TRAITS_8.items():
    TRAITS[_family] += pairs(_block)
