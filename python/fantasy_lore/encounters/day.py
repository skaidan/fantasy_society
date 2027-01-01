"""Streets by day. A row is ``tone conditions || English || Spanish``.

The tone is ``h`` (harmless), ``o`` (odd), ``t`` (trouble) or ``d`` (danger). A condition is a tag
of the place (``a|b`` is either, ``!a`` is not); ``d:<flavour or wealth>`` asks for one district
that has all such tags, which ``{in_d}`` names. ``both`` is only read by the roads.
"""

DAY = """
h - || Two porters argue over who dropped a crate that now leaks something sweet. Both want a witness. || Dos mozos discuten quién dejó caer un cajón que ahora gotea algo dulce. Los dos quieren un testigo.
h - || A child asks the characters to fetch a ball from a roof before a grandfather notices. || Un niño pide a los personajes que bajen una pelota de un tejado antes de que su abuelo se entere.
h - || A barber shaves a customer in the open and tells him every neighbour's business. Do they stop to listen? || Un barbero afeita a un cliente en plena calle y le cuenta la vida de todos los vecinos. ¿Se paran a escuchar?
h - || A wedding party blocks the lane and will not let anyone pass without a toast. || Un cortejo de boda corta el paso y no deja cruzar a nadie sin brindar.
h - || A woman with an armful of firewood offers a coin to whoever carries half of it home. || Una mujer cargada de leña ofrece una moneda a quien le lleve la mitad a casa.
h - || A stray dog adopts the group and follows them from door to door. Someone may be looking for it. || Un perro sin dueño adopta al grupo y lo sigue de puerta en puerta. Puede que alguien lo esté buscando.
h - || A juggler drops a knife at the characters' feet and asks, with a bow, for an assistant. || Un malabarista deja caer un cuchillo a los pies de los personajes y pide, con una reverencia, un ayudante.
h - || Washerwomen call the group over to settle which of two stories about last night is true. || Unas lavanderas llaman al grupo para decidir cuál de dos versiones sobre anoche es la buena.
h - || An old scribe offers to write a letter for half price, if the characters tell him something worth writing down. || Un viejo escribiente ofrece redactar una carta a mitad de precio si los personajes le cuentan algo que merezca quedar por escrito.
h !desert !underground || A sudden shower drives a dozen strangers under one awning, and one of them talks too much. || Un chaparrón mete a una docena de desconocidos bajo el mismo toldo, y uno de ellos habla demasiado.
h - || Apprentices carry a long beam round a corner and call for someone to stop the traffic. || Unos aprendices doblan una esquina con una viga larga y piden a alguien que detenga el paso.
h - || A blind singer asks what colour the characters are wearing and puts them into the next verse. || Un cantor ciego pregunta de qué color van vestidos los personajes y los mete en la siguiente estrofa.
h - || Someone is giving away kittens from a basket and will not take no for an answer. || Alguien regala gatitos de una cesta y no acepta un no.
h - || A lost traveller with a useless map asks for directions to a house that burned years ago. || Un viajero perdido, con un plano inútil, pregunta por una casa que ardió hace años.
h !underground || Neighbours raise a new roof beam together and shout for one more pair of arms. || Los vecinos levantan entre todos la viga de un tejado y piden a gritos otro par de brazos.
h market || A market crier has lost his voice and pays someone with good lungs to shout the prices. || Un pregonero del mercado se ha quedado sin voz y paga a quien tenga buenos pulmones para cantar los precios.
h market || Two stallholders sell the same pot and undercut each other coin by coin. A patient buyer gets it almost free. || Dos tenderos venden el mismo puchero y se rebajan el precio moneda a moneda. Un comprador paciente se lo lleva casi regalado.
t market || A scale at a stall is a thumb short, and only the characters seem to have noticed. || La balanza de un puesto pesa de menos y solo los personajes parecen haberlo notado.
o market || A seller offers a locked box at a low price and swears he has never opened it. || Un vendedor ofrece barata una caja cerrada y jura que nunca la ha abierto.
t market lawless || Boys upset a stall on purpose while their friend empties the takings. Catch which one? || Unos chavales vuelcan un puesto a propósito mientras un compinche se lleva la recaudación. ¿A cuál atrapan?
h tavern || An innkeeper rolls a barrel uphill and offers a free jug for help. || Un tabernero empuja un barril cuesta arriba y ofrece una jarra gratis a quien le ayude.
o tavern || A drinker at a morning table bets that nobody can guess what is in his bag. The bag moves. || Un parroquiano de primera hora apuesta que nadie adivina qué lleva en el saco. El saco se mueve.
h worship || A sexton needs two people to steady a ladder while a bell rope is changed. || Un sacristán necesita a dos personas que sujeten la escalera mientras cambia la cuerda de la campana.
o worship || A worshipper leaves the same offering for the third time and it comes back to her door each night. || Una devota deja por tercera vez la misma ofrenda, que cada noche vuelve a su puerta.
h worship || Alms are being shared at the temple door, and the queue takes the characters for latecomers. || Reparten limosna a la puerta del templo y la cola toma a los personajes por rezagados.
t worship || A preacher nobody invited names one passer-by a sinner. The crowd waits to see the answer. || Un predicador al que nadie llamó señala a un transeúnte como pecador. El corro espera la respuesta.
h rural !urban || Geese take over the only lane, and their keeper is nowhere to be seen. || Los gansos toman la única calle y no se ve a quien los guarda por ninguna parte.
h rural || Women shelling beans on a doorstep ask each stranger who their mother was. || Unas mujeres que desgranan judías en un umbral preguntan a cada forastero quién fue su madre.
o rural || Every shutter on one side of the lane is closed at noon, and nobody will say why. || A mediodía, todos los postigos de un lado de la calle están cerrados y nadie quiere decir por qué.
t rural || Two families pull at the same goat from both ends and want an outsider to judge. || Dos familias tiran de la misma cabra, una de cada extremo, y quieren que juzgue alguien de fuera.
h village|post || The whole place comes out to look at the strangers and to guess their trade aloud. || Medio lugar sale a mirar a los forasteros y a adivinar en voz alta a qué se dedican.
h farm || Harvest carts clog the way and a driver offers a ride to whoever helps unload. || Los carros de la cosecha atascan el paso y un carretero ofrece llevar a quien le ayude a descargar.
t farm || A farmer shows a sack of blighted grain and asks who sold him the seed. || Un labrador enseña un saco de grano enfermo y pregunta quién le vendió la simiente.
h herd || A flock is driven through the middle of the street, and one ram decides to stay. || Un rebaño cruza por mitad de la calle y un carnero decide quedarse.
t herd || A butcher and a herder quarrel over a cut ear mark. Whose beast is on the hook? || Un carnicero y un pastor riñen por una marca de oreja recortada. ¿De quién es la res colgada?
o mine || A miner comes up the street grey with dust, saying he heard knocking behind a sealed gallery. || Un minero sube la calle gris de polvo y dice haber oído golpes tras una galería tapiada.
h mine || Ore carts rumble past, and a lump falls that glitters more than it should. || Pasan carros de mineral con gran estruendo y cae un pedrusco que brilla más de la cuenta.
h wood !desert || Sawyers stack fresh planks across a doorway while the owner shouts from inside. || Unos aserradores apilan tablones delante de una puerta mientras el dueño grita desde dentro.
h fish water || Net menders ask for a knife and pay in the morning's catch. || Unos remendadores de redes piden un cuchillo prestado y pagan con la pesca de la mañana.
t fish water || Fishers haul up something in a net that none of them wants to name. || Unos pescadores sacan en la red algo que ninguno quiere nombrar.
h craft || A master throws an apprentice's work into the street. The apprentice asks passers-by to judge it. || Un maestro tira a la calle la pieza de un aprendiz. El muchacho pide a quien pasa que la juzgue.
o craft || A craftsman receives an order for seven identical keys and no lock. || Un artesano recibe el encargo de siete llaves iguales y ninguna cerradura.
h trade || A factor counts bales aloud, loses his place and offers pay for a second pair of eyes. || Un factor cuenta fardos en voz alta, pierde la cuenta y ofrece paga a unos segundos ojos.
t trade || Two buyers each hold a receipt for the same load. One receipt is forged. || Dos compradores tienen un recibo cada uno por la misma carga. Uno de los dos es falso.
h post || A mule train waters at the trough, and its drivers trade news from down the road for a drink. || Una recua bebe en el abrevadero y los arrieros cambian noticias del camino por un trago.
t post || A traveller cannot pay for fodder and offers a sealed satchel as pledge. || Un viajero no puede pagar el pienso y deja en prenda un morral sellado.
h fort || Recruits drill badly in the yard while a sergeant looks for volunteers to show them how. || Unos reclutas hacen mal la instrucción en el patio y un sargento busca voluntarios que les enseñen.
t fort || A soldier is searching every pack for a missing buckle that seems far too important. || Un soldado registra todos los bultos en busca de una hebilla perdida que parece demasiado importante.
o fort || The same sentry salutes an empty road at the same hour every day. || El mismo centinela saluda cada día, a la misma hora, a un camino vacío.
h fort || Cooks of the garrison sell yesterday's bread at the side gate, against orders. || Los cocineros de la guarnición venden el pan de ayer por la poterna, contra las órdenes.
t walls|fort || The gate is held shut for a count of the people inside, and someone near the characters must not be counted. || La puerta se cierra para contar a quienes están dentro, y alguien junto a los personajes no debe ser contado.
h walls || Masons patching the wall drop a stone with old writing on its hidden face. || Unos canteros que remiendan la muralla dejan caer una piedra con letras antiguas en la cara oculta.
h watch || A watchman with a sore foot asks the characters to take a message to his wife. || Un guardia con un pie dolorido pide a los personajes que lleven un recado a su mujer.
t watch || The watch is moving a beggar along, roughly, and looks round to see who objects. || La guardia echa de mala manera a un mendigo y mira a ver quién protesta.
t watch lawless || A watchman names a small fee for walking this street. Others are paying it. || Un guardia pone precio a pasar por la calle. Otros lo están pagando.
t noenf || With no watch to call, a shopkeeper asks the characters to hold a thief until the neighbours decide. || Sin guardia a la que llamar, un tendero pide a los personajes que retengan a un ladrón hasta que decidan los vecinos.
t lawless || A quick hand goes for a purse in the crush, and the thief cannot be much past ten. || Una mano rápida busca una bolsa entre el gentío, y quien roba no pasa de los diez años.
t lawless || A gang of young toughs claims a toll for crossing their corner. || Una cuadrilla de matones jóvenes cobra peaje por cruzar su esquina.
d lawless || Knives come out between two crews over a debt, right across the characters' path. || Dos bandas sacan los cuchillos por una deuda justo en el camino de los personajes.
t lawless || A man sells the characters their own belongings, lifted a moment before. || Un hombre ofrece a los personajes sus propias cosas, que les acaban de quitar.
h quiet || Doors stand open, and an old man sleeps beside a full purse that nobody touches. || Las puertas están abiertas y un anciano duerme junto a una bolsa llena que nadie toca.
h quiet || A lost glove has been hung on a post with a note asking its owner to call for soup. || Alguien ha colgado en un poste un guante perdido con una nota que invita a su dueño a tomar sopa.
h rich || A servant in fine livery asks where to buy one particular ribbon before his mistress loses patience. || Un criado de buena librea pregunta dónde comprar cierta cinta antes de que su señora pierda la paciencia.
t poor || A bailiff's men carry a family's bed into the street while the neighbours gather. || Los hombres de un alguacil sacan a la calle la cama de una familia mientras se juntan los vecinos.
h poor || Children sell bundles of kindling and know every short cut in exchange for a crust. || Unos niños venden astillas y por un mendrugo enseñan todos los atajos.
d !underground || A loose slate and then a whole gutter come down over the crowd. Who is quick enough? || Se desprende una teja y tras ella todo un canalón sobre la gente. ¿Quién es lo bastante rápido?
d - || A frightened horse bolts with a cart down a narrow street, with a child in the back. || Un caballo espantado se desboca por una calle estrecha con un carro en el que va un niño.
d - || Smoke pours from an upper window and someone inside is still calling. || Sale humo de una ventana alta y dentro alguien sigue llamando.
d - || A dog with a frothing mouth comes trotting round the corner. || Un perro con espuma en la boca dobla la esquina al trote.
d - || An old wall bulges and cracks beside a line of people waiting their turn. || Una pared vieja se comba y cruje junto a una fila de gente que espera turno.
d big || A crowd waiting for bread turns ugly and presses the characters against the shutters. || La cola del pan se agria y aplasta a los personajes contra los postigos.
d - || A drunk with a woodcutter's axe has decided that one of the characters owes him money. || Un borracho con un hacha de leñador ha decidido que uno de los personajes le debe dinero.
o - || A man pays a stranger to stand on one spot until noon and say nothing of it. || Un hombre paga a un desconocido por quedarse quieto en un sitio hasta mediodía y no decir nada.
o - || Every third doorpost along the street has a fresh chalk mark. A householder asks what it means. || Una de cada tres puertas de la calle tiene una marca de tiza reciente. Un vecino pregunta qué significa.
o - || Someone greets a character warmly by a name that is not theirs and hands over a parcel. || Alguien saluda con cariño a un personaje por un nombre que no es el suyo y le entrega un paquete.
o - || A funeral passes with only the bearers, and they are arguing about the weight. || Pasa un entierro sin más compañía que los porteadores, que discuten sobre el peso.
o !underground || Birds settle in a ring on one roof and will not be shooed. The owner wants them explained. || Los pájaros se posan en círculo en un tejado y no hay quien los espante. El dueño quiere una explicación.
o - || A very old woman says she remembers the characters from her girlhood, and describes their clothes. || Una mujer muy anciana dice recordar a los personajes de su niñez y describe la ropa que llevan.
o urban || Small coins lie along the gutter in a trail that ends at a closed cellar. || Un reguero de calderilla por la cuneta acaba ante la puerta cerrada de un sótano.
o - || A boy has been paid to follow the group and is very bad at it. Who hired him? || Un muchacho cobra por seguir al grupo y lo hace fatal. ¿Quién le paga?
o underground || The lamps along one passage lean the same way, though no door is open. || Los candiles de un pasadizo se inclinan todos hacia el mismo lado sin que haya puerta abierta.
h underground || A lamp seller trims wicks and charges less to those who bring news from the upper stairs. || Un vendedor de candiles recorta mechas y cobra menos a quien trae noticias de las escaleras de arriba.
t underground || Water is seeping into a storeroom, and its owner wants it bailed before anyone official hears. || Entra agua en un almacén y su dueño quiere achicarla antes de que se entere alguna autoridad.
d underground || A prop groans overhead and grit sifts down on the passage. || Un puntal cruje sobre sus cabezas y cae arenilla en el pasadizo.
h water|underground || A water carrier offers a ladle and warns against one particular well. || Una aguadora ofrece un cazo y previene contra cierto pozo.
h water || Boats unload in haste, and the master pays by the crate, no questions asked. || Descargan barcas con prisa y el patrón paga por cajón sin hacer preguntas.
o river || The river has left a carved chair on the bank, dry and in good repair. || El río ha dejado en la orilla una silla tallada, seca y entera.
d river || A child slips off the landing stage where the current runs fastest. || Un niño resbala del embarcadero donde más tira la corriente.
h coast || Gulls rob a stall and the seller hires anyone who can keep them off until noon. || Las gaviotas asaltan un puesto y el dueño contrata a quien las mantenga a raya hasta mediodía.
o port|coast || A sailor offers a caged creature for the price of a passage home. || Un marinero ofrece un bicho enjaulado por lo que cuesta un pasaje a casa.
h hot !underground || At the hottest hour the street sleeps, and only one door offers shade and talk. || En la hora de más calor la calle duerme y solo una puerta ofrece sombra y charla.
t desert || A water seller's jars are cracked in the night, and the price of a cup doubles by noon. || Las tinajas de un aguador amanecen rajadas y a mediodía el vaso cuesta el doble.
h desert || Sand has drifted against a door and the family inside pays to be dug out. || La arena ha tapado una puerta y la familia de dentro paga por que la desentierren.
h snowy !desert !underground || Neighbours clear snow from the doors and recruit every idle hand. || Los vecinos quitan nieve de las puertas y reclutan a todo el que está ocioso.
t cold|tundra !underground || A woodpile has shrunk in the night and its owner suspects the house opposite. || Un montón de leña ha menguado durante la noche y su dueño sospecha de la casa de enfrente.
h forest || Foragers spread their baskets and ask someone to tell the good mushrooms from the bad. || Unos recolectores extienden sus cestas y piden que alguien separe las setas buenas de las malas.
t swamp || Planks laid over the mud have been taken up, and a lame man cannot get home. || Han quitado los tablones que cruzan el barro y un cojo no puede volver a casa.
h mountain !underground || A mule refuses the steep street and its owner offers pay to push. || Una mula se niega a subir la cuesta y su dueño paga a quien empuje.
h d:noble || {In_d}, a steward looks for presentable strangers to fill the empty seats at a dull luncheon. || {In_d}, un mayordomo busca forasteros presentables para llenar las sillas vacías de un almuerzo aburrido.
o d:noble || {In_d}, a house displays its portraits in the street for airing, and one looks like a character. || {In_d}, una casa saca sus retratos a orear y uno se parece a un personaje.
t d:noble || {In_d}, a carriage will not give way to another, and both households start calling for help. || {In_d}, dos carruajes se niegan a cederse el paso y las dos casas empiezan a pedir refuerzos.
h d:merchant || {In_d}, a broker offers a share in a cargo to anyone who can sign their name. || {In_d}, un corredor ofrece parte de un cargamento a cualquiera que sepa firmar.
t d:merchant || {In_d}, a ruined trader sells his stock for nothing while his creditors run to stop him. || {In_d}, un mercader arruinado liquida su género por nada mientras los acreedores corren a impedirlo.
o d:merchant || {In_d}, a clerk burns ledgers in a brazier in broad daylight. || {In_d}, un contable quema libros de cuentas en un brasero a plena luz.
h d:craftsman || {In_d}, two workshops compete to hang the larger sign and ask which can be read from farther off. || {In_d}, dos talleres compiten por el rótulo más grande y preguntan cuál se lee desde más lejos.
t d:craftsman || {In_d}, a forge spits sparks into a neighbour's drying cloth, and the neighbour comes out armed with a paddle. || {In_d}, las chispas de una fragua saltan a la ropa tendida y el vecino sale armado con una pala.
d d:craftsman|d:industrial || {In_d}, a hoist rope parts with a load swinging over the street. || {In_d}, se parte la soga de una polea con la carga balanceándose sobre la calle.
h d:residential || {In_d}, a grandmother shouts down from a window for someone to catch her key and feed the cat. || {In_d}, una abuela pide desde la ventana que alguien atrape su llave y dé de comer al gato.
t d:residential || {In_d}, a quarrel between floors has reached the stage of emptying pots from above. || {In_d}, una riña entre pisos ha llegado ya a vaciar orinales desde arriba.
h d:mixed || {In_d}, a stall, a school and a smithy share one door, and all three want the doorway first. || {In_d}, un puesto, una escuela y una herrería comparten puerta, y los tres la quieren primero.
t d:industrial || {In_d}, workers stand idle at a yard gate and stop anyone who looks hired to replace them. || {In_d}, unos jornaleros parados a la puerta de un patio cortan el paso a quien tenga pinta de venir a sustituirlos.
o d:industrial || {In_d}, the smoke has come out green since morning, and the foreman swears it is nothing. || {In_d}, el humo sale verde desde la mañana y el capataz jura que no es nada.
h d:temple || {In_d}, novices hunt for a runaway goose meant for a blessing. || {In_d}, unos novicios persiguen a un ganso fugado que esperaba su bendición.
o d:temple || {In_d}, a pilgrim asks for help to walk backwards to the shrine, as promised. || {In_d}, un peregrino pide ayuda para ir andando de espaldas hasta el santuario, como prometió.
h d:administrative || {In_d}, a petitioner who has queued three days sells his place to the highest bidder. || {In_d}, un solicitante que lleva tres días en la cola vende su turno al mejor postor.
t d:administrative || {In_d}, a clerk refuses a paper for lack of a seal, and its bearer looks ready to make one. || {In_d}, un oficial rechaza un papel por falta de sello y el interesado parece dispuesto a fabricarlo.
h d:harbor || {In_d}, a loading gang is one short and offers a day's pay for a morning. || {In_d}, a una cuadrilla de carga le falta uno y ofrece el jornal entero por una mañana.
t d:harbor water || {In_d}, a boatman holds a passenger's chest until a fare nobody agreed to is paid. || {In_d}, un barquero retiene el arcón de un pasajero hasta cobrar un precio que nadie pactó.
h d:military || {In_d}, off-duty soldiers want a stranger to referee an arm wrestle with money on it. || {In_d}, unos soldados de permiso quieren un árbitro de fuera para un pulso con dinero en juego.
t d:military || {In_d}, a patrol takes the characters for the deserters they were told to find. || {In_d}, una patrulla toma a los personajes por los desertores que le mandaron buscar.
t d:poor lawless || {In_d}, a cutpurse runs into a doorway and half the street closes ranks in front of it. || {In_d}, un ladronzuelo se mete en un portal y media calle cierra filas delante.
h d:poor || {In_d}, one pot feeds a whole yard, and whoever adds an onion gets a bowl. || {In_d}, una sola olla da de comer a todo un patio, y quien pone una cebolla se lleva un cuenco.
t d:poor || {In_d}, a woman asks for help because the man who lends to the street has taken her tools. || {In_d}, una mujer pide ayuda porque el prestamista de la calle se ha llevado sus herramientas.
h d:rich || {In_d}, a lady's small dog escapes with a ring on its collar, and the reward is shouted twice. || {In_d}, el perrillo de una dama escapa con un anillo al cuello y la recompensa se pregona dos veces.
t d:rich || {In_d}, a doorman asks the characters their business and does not care for the answer. || {In_d}, un portero pregunta a los personajes a qué vienen y no le gusta la respuesta.
"""
