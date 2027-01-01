"""The roads within a day. The rows are written as in ``day``; a row is for the surface unless it
asks for ``underground`` (a tunnel) or says ``both``."""

ROAD = """
h both || A pedlar sits mending a strap and sells news of the next bend for a bite of bread. || Un buhonero remienda una correa y vende noticias de la próxima curva por un bocado de pan.
h both || A cart has lost a wheel, and its owner will share the load's value with whoever helps. || Un carro ha perdido una rueda y su dueño ofrece parte de la carga a quien le ayude.
h both || A family on the move with all their goods asks how they will be received in {town}. || Una familia que se muda con todo encima pregunta cómo la recibirán en {town}.
h both || A messenger with blistered feet begs someone else to carry his letter the last stretch. || Un mensajero con los pies llagados suplica que otro lleve su carta el último trecho.
o both || A single good boot stands in the middle of the way, laced and warm. || Una sola bota, atada y aún tibia, está en mitad del camino.
o both || A stranger walks the same way as the characters, always the same distance behind. || Un desconocido sigue el mismo rumbo que los personajes, siempre a la misma distancia.
o both || A way stone has been turned so that both its arrows point back to {town}. || Han girado una piedra miliar y sus dos flechas señalan de vuelta hacia {town}.
t both || Armed strangers ask for a toll on a stretch that has never had one. || Unos desconocidos armados cobran peaje en un tramo que nunca lo tuvo.
t both || A man lies groaning by the way. He may be hurt, or he may be the bait. || Un hombre gime al borde del camino. Puede que esté herido o puede que sea el cebo.
d both lawless || Bandits have felled a barrier ahead and another behind. || Unos bandoleros cortan el paso por delante y por detrás.
d both || The ground gives way at the edge of the road and takes a fellow traveller with it. || El borde del camino se hunde y arrastra a un compañero de viaje.
d both || A pack of feral dogs, thin and unafraid, closes in on anyone carrying food. || Una jauría de perros asilvestrados, flacos y sin miedo, cerca a quien lleve comida.
h !desert || Shepherds share a fire and ask for a song or a story in return. || Unos pastores comparten el fuego y piden a cambio una canción o un cuento.
h - || A woman with a forked stick is looking for water and wants someone to mark the spot. || Una mujer con una vara ahorquillada busca agua y quiere que alguien señale el sitio.
h - || Two young people walking the other way ask the characters not to say they saw them. || Dos jóvenes que van en sentido contrario piden que nadie diga que los han visto.
h !snowy || A beekeeper moving hives asks everyone to pass slowly and quietly. || Un colmenero que traslada sus colmenas pide que pasen despacio y en silencio.
o - || A scarecrow far from any field wears a coat much too fine. || Un espantapájaros lejos de todo campo lleva un abrigo demasiado bueno.
o - || Ravens follow the group from post to post as if they expect something. || Los cuervos siguen al grupo de poste en poste, como quien espera algo.
o - || A milestone has fresh flowers and a plate of food, and no grave in sight. || Un mojón tiene flores frescas y un plato de comida, sin tumba a la vista.
t - || A drover's beasts fill the road, and their owner is in no hurry and no mood to be passed. || El ganado de un arriero llena el camino, y el hombre no tiene prisa ni ganas de que lo adelanten.
d - || Wild dogs or something larger howl on both sides as the light goes. || Aúllan perros salvajes, o algo mayor, a ambos lados según cae la luz.
h farm || Reapers beside the road trade cider for the latest gossip from {town}. || Unos segadores al borde del camino cambian sidra por los últimos chismes de {town}.
t farm || A farmer with a fork accuses passers-by of trampling his seedlings. || Un labrador con la horca en la mano acusa a quien pasa de pisarle los brotes.
h herd || A herder counts his flock twice and asks if anyone has seen a black-faced ewe. || Un pastor cuenta dos veces su rebaño y pregunta si han visto una oveja de cara negra.
o herd || Sheep stand in a ring facing outward, and their dog will not go near. || Las ovejas forman un círculo mirando hacia fuera y el perro no quiere acercarse.
h mine || Ore wagons creep downhill and a driver wants someone to work the brake. || Bajan despacio carros de mineral y un carretero busca quien lleve el freno.
t mine || Men from an abandoned working offer to sell a claim, with a map and some haste. || Unos hombres de una mina abandonada quieren vender la concesión, con plano y mucha prisa.
h forest || Woodcutters warn which side a great tree will fall and ask for hands on the rope. || Unos leñadores avisan hacia dónde caerá un árbol enorme y piden manos para la soga.
o forest || The path goes round a tree that the map, and the characters' memory, put on the other side. || El sendero rodea un árbol que el mapa, y la memoria, ponían al otro lado.
t forest || A charcoal burner's clearing is deserted, with the stack still smoking and in need of care. || Una carbonera está abandonada y el horno sigue humeando sin nadie que lo cuide.
d forest !hot || Wolves keep pace among the trunks and grow bolder toward evening. || Los lobos caminan a la par entre los troncos y se envalentonan al atardecer.
d forest || A sow with young charges out of the undergrowth. || Una jabalina con crías carga desde la maleza.
d forest hot || A snake as thick as a wrist hangs from the branch over the path. || Una serpiente gruesa como una muñeca cuelga de la rama sobre la senda.
o forest hot || Monkeys have taken a traveller's satchel into the canopy and are opening it. || Unos monos se han llevado a las copas el zurrón de un viajero y lo están abriendo.
t forest wet || Leeches and deep leaf litter slow everyone, and a porter sits down and refuses to go on. || Las sanguijuelas y la hojarasca honda frenan a todos, y un porteador se sienta y no quiere seguir.
h grass|plains || Riders breaking in young horses offer a mount to anyone who dares. || Unos jinetes que doman potros ofrecen montura a quien se atreva.
o grass|plains || A ring of trampled grass the size of a house, with no tracks leading to it. || Un círculo de hierba aplastada del tamaño de una casa, sin huellas que lleguen hasta él.
t grass|plains || A dust cloud on the horizon turns out to be a loose herd coming straight on. || La polvareda del horizonte resulta ser una manada suelta que viene de frente.
d grass|plains !snowy || A grass fire runs before the wind toward the road. || Un fuego de pastos avanza con el viento hacia el camino.
d grass hot || Lions lie near the only water hole, and the water is needed. || Unos leones sestean junto a la única charca, y el agua hace falta.
h desert || Camel drivers rest in the shade of a rock and offer tea to those who can name a well. || Unos camelleros descansan a la sombra de una peña y ofrecen té a quien sepa nombrar un pozo.
o desert || The wind uncovers the top of a doorway that was not there last week. || El viento destapa el dintel de una puerta que la semana pasada no estaba.
t desert || A well marked on every map holds only sand, and others are counting on it. || Un pozo que sale en todos los mapas solo tiene arena, y otros contaban con él.
d desert || A wall of sand rises in the distance, coming fast. || A lo lejos se levanta un muro de arena que avanza deprisa.
d desert || A traveller half mad with thirst draws a blade for a waterskin. || Un viajero medio loco de sed saca un cuchillo por un odre.
h swamp || A punt man ferries people between hummocks and charges by the weight. || Un barquero de batea cruza a la gente entre islotes y cobra al peso.
o swamp || Pale lights move over the reeds, and a local says they are looking for someone. || Unas luces pálidas recorren los juncos, y un lugareño dice que buscan a alguien.
t swamp || The causeway has sunk in one place, and a loaded ox stands up to its belly. || La calzada se ha hundido en un punto y un buey cargado está metido hasta la panza.
d swamp !cold || Something long and armoured lies exactly where the ford should be. || Algo largo y acorazado yace justo donde debería estar el vado.
h tundra || Hunters with sledges offer dried meat for news and a hand with a stuck runner. || Unos cazadores con trineos ofrecen carne seca por noticias y por ayuda con un patín atascado.
d tundra|snowy !desert || A starving bear has followed the smell of supper. || Un oso hambriento ha seguido el olor de la cena.
t snowy !desert || Snow has buried the marker poles, and two travellers disagree about the way. || La nieve ha tapado las estacas que marcan la ruta, y dos viajeros no se ponen de acuerdo.
d snowy mountain !desert || A crack like a whip above, and the slope of snow begins to move. || Un chasquido como un latigazo, y la ladera nevada empieza a moverse.
h cold !desert || A trapper offers a fur in exchange for help checking a long line of snares. || Un trampero ofrece una piel a cambio de ayuda para revisar sus lazos.
h mountain || A porter who climbs bent double under a load offers to show a higher, shorter way. || Una porteadora doblada bajo su carga se ofrece a enseñar un atajo por arriba.
o mountain || An echo answers the characters with one word more than they said. || El eco devuelve a los personajes una palabra más de las que dijeron.
t mountain || A rope bridge is missing two planks, and someone on the far side needs to cross. || A un puente colgante le faltan dos tablas, y alguien al otro lado necesita pasar.
d mountain || Stones rattle down the slope, and something above dislodged them. || Caen piedras por la ladera, y algo de arriba las ha soltado.
h river || A ferrywoman is short of a hand on the rope and waives the fare for one. || A una barquera le falta quien tire de la maroma y perdona el pasaje a quien ayude.
o river || Floating downstream comes a table, laid for supper. || Río abajo llega flotando una mesa puesta para cenar.
t river !desert || The ford is higher than it looks, and a merchant offers pay to get her bales over dry. || El vado es más hondo de lo que parece y una mercader paga por pasar sus fardos en seco.
d river || A raft breaks up in the rapids with people still aboard. || Una balsa se deshace en los rápidos con gente encima.
h coast|port || Salt rakers ask for help to get the heaps covered before the weather turns. || Unos salineros piden ayuda para cubrir los montones antes de que cambie el tiempo.
o coast || A boat lies on the shingle with oars shipped, a meal half eaten and no footprints. || Una barca varada en los guijarros tiene los remos recogidos, la comida a medias y ni una huella.
t coast || Wreckers argue over a chest the tide left, and want a fourth to make the vote. || Unos raqueros discuten por un cofre que dejó la marea y quieren un cuarto voto.
d coast || The tide cuts the coast path behind the group, faster than anyone warned. || La marea corta por detrás el paso de la costa, más deprisa de lo que nadie avisó.
h valley || Millers on the valley floor let travellers sleep in the loft if they help dress a stone. || Unos molineros del fondo del valle dejan dormir en el altillo a quien ayude a picar una muela.
h village|villa|post || Children run a good way out to meet the characters and ask if they bring a fiddler. || Unos niños salen a buen trecho del lugar y preguntan si traen un violinista.
h city|capital || A queue of carts waits to enter, and places near the front are for sale. || Una fila de carros espera para entrar y se venden los primeros puestos.
t city|capital || Toll clerks on the approach open every sack, including one that its owner would rather keep shut. || Los cobradores abren todos los sacos a la entrada, incluido uno que su dueño prefiere cerrado.
h post|trade || A long string of pack beasts halts, and the master hires guards for the night. || Una larga recua hace alto y el capataz contrata guardas para la noche.
t trade || A caravan has been held two days by a quarrel over whose turn it is to lead. || Una caravana lleva dos días parada porque no se decide a quién toca ir delante.
h crossroads|travel || At a fork, a crowd of travellers swaps warnings, and no two agree. || En una bifurcación, varios viajeros cambian advertencias y no hay dos que coincidan.
t border || A boundary post has been moved overnight, and folk from both sides want a witness. || Un mojón de la linde ha amanecido en otro sitio, y gente de ambos lados quiere un testigo.
h fort || A patrol of the garrison asks to see what the characters carry and then asks for a light. || Una patrulla de la guarnición pide ver lo que llevan los personajes y luego pide lumbre.
t fort || Foragers of the garrison are requisitioning a cart over its owner's protests. || Unos forrajeadores de la guarnición requisan un carro pese a las protestas del dueño.
t war_now || A column of refugees fills the road and asks whether it is still safe ahead. || Una columna de refugiados llena el camino y pregunta si más adelante aún hay paz.
d war_now || Outriders of an enemy force are watering their horses just off the road. || Unos jinetes enemigos abrevan sus caballos a un paso del camino.
h worship || Pilgrims walking barefoot ask for water and offer to pray for a name. || Unos peregrinos descalzos piden agua y ofrecen rezar por quien les digan.
o worship || A lone penitent drags a bell along the road and begs nobody to help. || Un penitente arrastra una campana por el camino y ruega que nadie le ayude.
h feast || Players on their way to a festival rehearse in the road and need someone to be the villain. || Unos cómicos camino de una fiesta ensayan en mitad de la vía y necesitan un villano.
h underground || A mushroom picker with a basket and a lamp shows which side galleries are sound. || Un buscador de setas con cesta y candil enseña qué galerías laterales son seguras.
h underground || Haulers rest at a widening of the tunnel and share oil with whoever runs low. || Unos acarreadores descansan en un ensanche del túnel y reparten aceite a quien anda escaso.
h underground || A stair keeper charges a pebble for passage and tallies them with great care. || El guardián de una escalera cobra un guijarro por pasar y los cuenta con gran esmero.
o underground || Chalk arrows lead down a side tunnel, and the newest one is still damp. || Unas flechas de tiza bajan por un túnel lateral, y la última aún está húmeda.
o underground || A draught smells of fresh grass where no shaft is known. || Una corriente de aire huele a hierba fresca donde no se conoce ningún respiradero.
t underground || A fall has half blocked the way, and voices ask from the other side which way is out. || Un desprendimiento cierra medio paso, y unas voces preguntan desde el otro lado por dónde se sale.
t underground || Carriers dispute the right of way in a tunnel too narrow for two loads. || Dos cargadores se disputan el paso en un túnel donde no caben dos fardos.
d underground || Bad air has put a traveller to sleep in the low stretch ahead. || El aire viciado ha dormido a un viajero en el tramo bajo de delante.
d underground || Something many-legged has spun across the gallery. || Algo de muchas patas ha tejido de lado a lado la galería.
d underground || Black water is rising fast in the lower passage. || Sube deprisa un agua negra por el pasadizo bajo.
h - || A tinker sets up by a spring and mends anything for a meal and company. || Un calderero acampa junto a un manantial y arregla lo que sea por comida y compañía.
h - || An old soldier walking home asks to travel along as far as the next roof. || Un soldado viejo que vuelve a casa pide acompañarlos hasta el próximo techo.
h - || A couple with a handcart of beehives, cheeses and one grandmother ask for a push up the slope. || Una pareja con una carretilla llena de quesos, trastos y una abuela pide un empujón en la cuesta.
o - || A line of small cairns has appeared beside the way, one more at each bend. || Junto al camino ha aparecido una hilera de montoncitos de piedra, uno más en cada curva.
o - || A traveller asks how long the characters have been walking, and insists it has been a day longer. || Un caminante pregunta cuánto llevan andando e insiste en que ha sido un día más.
o - || A saddled mule waits alone, its saddlebags still buckled. || Una mula ensillada espera sola, con las alforjas aún cerradas.
t !desert || A footbridge keeper will not lower the plank until someone settles a wager he has lost. || El guarda de una pasarela no baja el tablón hasta que alguien le arregle una apuesta que ha perdido.
t - || Two parties claim the same camp site, and both have already unpacked. || Dos grupos reclaman el mismo sitio de acampada y los dos han deshecho ya el equipaje.
t lawless || A friendly guide offers a short cut with rather too much enthusiasm. || Un guía muy amable ofrece un atajo con demasiado entusiasmo.
d lawless || Slingers in the rocks open fire on the beasts of burden first. || Unos honderos apostados entre las rocas disparan primero a las bestias de carga.
h !desert || A woman gathering herbs names what the characters should not have touched. || Una mujer que recoge hierbas les dice qué es lo que no debían haber tocado.
t !desert || A sudden hailstorm sends everyone to the one shelter, which is already taken. || Un granizo repentino manda a todo el mundo al único refugio, que ya está ocupado.
h island|coast || A fisher walking inland with a creel trades a meal of smoked fish for directions. || Un pescador que va tierra adentro con su nasa cambia pescado ahumado por indicaciones.
o hot desert || Vultures circle a spot where nothing at all can be seen. || Los buitres dan vueltas sobre un punto donde no se ve nada.
"""
