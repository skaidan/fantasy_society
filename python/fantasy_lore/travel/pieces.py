"""The texts of travel between burgs: what a road or a crossing is like, borders, inns and the
season that closes the way. Every row is ``key || English || Spanish``; all of it is original.
"""

# What a road or a trail is like, by the land it mostly crosses ("kind ground")
ROADS = """
road open || The road runs broad and rutted between fields, with a milestone every so often. || El camino avanza ancho y lleno de rodadas entre campos, con un mojón cada cierto trecho.
road open || Carts meet here all day and someone has to pull onto the verge. || Los carros se cruzan aquí todo el día y siempre alguien tiene que salirse a la cuneta.
road open || Poplars mark the way, and the dust hangs long behind every rider. || Los chopos marcan el trazado y el polvo tarda en posarse detrás de cada jinete.
road open || Old paving shows through the earth in places, worn smooth and slippery when wet. || El viejo empedrado asoma a trozos, pulido y resbaladizo cuando llueve.
road forest || The road is cut straight through the trees, dim even at noon. || El camino corta el bosque en línea recta y va en penumbra incluso a mediodía.
road forest || Charcoal burners sell bread and news from clearings beside the way. || Los carboneros venden pan y noticias en los claros junto al camino.
road forest || Roots have lifted the surface, and wheels complain from one end to the other. || Las raíces han levantado el firme y las ruedas protestan de un extremo a otro.
road forest || Felled trunks are stacked at intervals, which some travellers take for ambush posts. || Hay troncos apilados cada tanto, que más de un viajero toma por puestos de emboscada.
road mountain || The road climbs in long turns, and the beasts need resting at every second one. || El camino sube en largas revueltas y las bestias piden descanso cada dos.
road mountain || Stone huts stand at the worst bends for whoever the weather catches. || En las peores curvas hay casetas de piedra para quien sorprenda el mal tiempo.
road mountain || A low wall is all that stands between the wheels and the drop. || Entre las ruedas y el precipicio no hay más que un murete.
road mountain || The air thins near the top and conversation dies on its own. || El aire se adelgaza cerca de lo alto y las conversaciones se apagan solas.
road swamp || The road rides on a causeway of logs and rubble above black water. || El camino va sobre un terraplén de troncos y cascajo por encima del agua negra.
road swamp || Posts with rags show where the firm ground ends. || Unos postes con trapos señalan dónde se acaba el suelo firme.
road swamp || Midges follow the column and no scarf keeps them out. || Los mosquitos siguen a la comitiva y no hay pañuelo que los pare.
road swamp || Planks thump under the carts, and a few are missing. || Los tablones retumban bajo los carros, y alguno falta.
road desert || The road is a line of swept gravel between cairns, with wells a long day apart. || El camino es una franja de grava entre hitos de piedra, con pozos separados por una larga jornada.
road desert || Travellers set out before dawn and lie up through the worst of the heat. || Los viajeros salen antes del alba y aguardan a la sombra las horas de más calor.
road desert || Sand drifts across the paving and gangs are paid to shovel it off. || La arena cubre el firme y se paga a cuadrillas para retirarla a paladas.
road desert || Bleached bones of pack beasts are left where they fell, as a warning. || Los huesos blanqueados de las bestias de carga quedan donde cayeron, a modo de aviso.
road cold || The road is marked by tall poles, for snow buries everything else. || Unas pértigas altas marcan el camino, porque la nieve entierra todo lo demás.
road cold || Wind crosses the open ground with nothing to stop it. || El viento cruza el llano sin nada que lo frene.
road cold || The ground freezes iron hard, which at least makes for firm wheels. || El suelo se hiela como el hierro, lo que al menos da firmeza a las ruedas.
road cold || Shelters stocked with peat wait at wide intervals along the way. || Cada mucho trecho espera un refugio con turba para el fuego.
trail open || The trail wanders across pasture, and gates must be shut behind you. || La senda serpentea entre pastos y hay que cerrar las cancelas al pasar.
trail open || Drovers use it more than anyone, and it shows underfoot. || La usan sobre todo los pastores, y se nota al pisar.
trail open || The path is clear enough in grass until two sheep tracks cross it. || La senda se distingue bien en la hierba hasta que la cruzan dos veredas de ovejas.
trail open || Boundary stones are the only company for long stretches. || Durante largos tramos no hay más compañía que las piedras de deslinde.
trail forest || The trail ducks under boughs, so riders spend much of the way bent low. || La senda pasa bajo las ramas y los jinetes van encorvados buena parte del viaje.
trail forest || Notches cut in the bark are the only signposts. || Las muescas en la corteza son las únicas señales.
trail forest || Leaf fall hides the holes, and a lame horse is a common tale. || La hojarasca esconde los hoyos y abundan las historias de caballos cojos.
trail forest || Hunters know shorter ways and will not share them for free. || Los cazadores conocen atajos y no los enseñan de balde.
trail mountain || The trail is a goat path that has been talked into carrying people. || La senda es una trocha de cabras a la que han convencido de cargar con gente.
trail mountain || Mules manage it; carts do not even try. || Las mulas pueden con ella; los carros ni lo intentan.
trail mountain || Steps hacked into the rock take over where the slope grows too steep. || Donde la pendiente aprieta siguen unos peldaños tallados en la roca.
trail mountain || Each crossing of the stream is a little different after every storm. || Cada vado del arroyo cambia un poco después de cada tormenta.
trail swamp || The trail hops from tussock to tussock and wants a guide. || La senda salta de mata en mata y pide un guía.
trail swamp || Boots come off more than once on the way, pulled by the mud. || El barro arranca las botas más de una vez en el trayecto.
trail swamp || Reeds close over your head, and voices carry strangely. || Los juncos se cierran sobre la cabeza y las voces llegan raras.
trail swamp || Flat boats ferry the worst reaches when somebody is there to pole them. || En los peores tramos hay barcas planas, cuando hay quien las empuje con la pértiga.
trail desert || The trail is whatever the last caravan left, until the wind has had it. || La senda es lo que dejó la última caravana, hasta que el viento se la lleva.
trail desert || Guides steer by the stars and charge accordingly. || Los guías se orientan por las estrellas y cobran en consecuencia.
trail desert || Dry gullies make the going slow and the shade precious. || Las ramblas secas frenan la marcha y la sombra vale oro.
trail desert || Waterskins are counted at every halt. || En cada alto se cuentan los odres de agua.
trail cold || The trail follows reindeer tracks over frozen moss. || La senda sigue las huellas de los renos sobre el musgo helado.
trail cold || Sledges go where wheels would sink or shatter. || Los trineos pasan por donde las ruedas se hundirían o se partirían.
trail cold || Nobody sets out alone, and wise parties rope themselves together in a white wind. || Nadie sale en solitario, y con ventisca las partidas prudentes van atadas con una cuerda.
trail cold || Cairns with a scrap of red cloth are the way to the next hearth. || Los montones de piedras con un trapo rojo llevan hasta el siguiente hogar.
"""

# What a crossing by ship is like
SEA = """
sea || Coasting boats hug the shore and put in whenever the sky looks doubtful. || Los barcos de cabotaje no pierden de vista la costa y atracan en cuanto el cielo se tuerce.
sea || The passage is open water for a good part, and landlubbers feel it. || Buena parte de la travesía es mar abierto, y la gente de tierra lo nota.
sea || Passengers sleep on deck among bales and hen coops. || El pasaje duerme en cubierta entre fardos y jaulas de gallinas.
sea || Masters wait for the wind and no coin will hurry them. || Los patrones esperan el viento y no hay moneda que les meta prisa.
sea || The ship calls at fishing coves where bread and gossip come aboard. || La nave toca en calas de pescadores donde suben pan y chismes.
sea || Gulls follow the wake most of the way. || Las gaviotas siguen la estela casi todo el camino.
sea || Cargo goes first and travellers fit wherever it leaves room. || La carga va primero y los viajeros se acomodan en el hueco que quede.
sea || A lamp on a headland marks the turn that every pilot fears. || Un fanal en un cabo señala el viraje que temen todos los pilotos.
sea || The crew sing to keep time at the oars when the sail hangs slack. || La tripulación canta para acompasar los remos cuando la vela cuelga floja.
sea || Hard biscuit and salt fish are included; anything better is not. || Van incluidos el bizcocho y el pescado salado; nada mejor.
sea || Customs men row out to count heads before anyone may land. || Los aduaneros salen en bote a contar cabezas antes de que nadie desembarque.
sea || Beasts travel in slings and complain from the first swell. || Las bestias viajan en cinchas y protestan desde la primera ola.
sea || Sailors pour a little wine over the side before leaving harbour. || La marinería derrama un poco de vino por la borda antes de dejar el puerto.
sea || The crossing is dull in fair weather, which is the best thing to say of it. || Con buen tiempo la travesía aburre, y eso es lo mejor que se puede decir de ella.
sea || Merchants strike bargains on board, there being nothing else to do. || Los mercaderes cierran tratos a bordo, pues no hay otra cosa que hacer.
sea || Old hands bring their own blanket and a sealed jug. || Quien ya conoce el viaje trae manta propia y una jarra sellada.
sea || Reefs lie off the shortest line, so ships take the long way round. || Los arrecifes cierran el rumbo más corto y los barcos dan un rodeo.
sea || Dolphins sometimes run beside the bow, and everyone calls it luck. || A veces los delfines corren junto a la proa y todos lo llaman buena suerte.
sea || The hold smells of tar, wool and yesterday's catch. || La bodega huele a brea, a lana y a la pesca de ayer.
sea || Departures are cried along the quay the evening before. || Las salidas se pregonan por el muelle la tarde anterior.
"""

# A border on the way; rows with {de_state} or {state} need the destination's state
BORDERS = """
state || Guards of {state} ask every traveller's business at the crossing. || Los guardias {de_state} preguntan a cada viajero qué le trae al cruzar.
state || A painted post shows where the law of {state} begins. || Un poste pintado indica dónde empieza la ley {de_state}.
state || The toll house flies the colours of {state} and charges by the wheel. || La casa de portazgo luce los colores {de_state} y cobra por rueda.
state || Money changers wait just inside {state}, with rates that favour themselves. || Nada más entrar en tierras {de_state} esperan los cambistas, con un cambio que les favorece.
state || Bales bound for {state} are opened and prodded at the line. || Los fardos con destino a tierras {de_state} se abren y se tantean en la raya.
state || Talk changes beyond the line: the news is all of {state} and its quarrels. || Pasada la raya cambia la conversación: todo son noticias {de_state} y sus pleitos.
state || Sealed letters of safe passage spare a long wait at the edge of {state}. || Un salvoconducto sellado ahorra una larga espera en la linde {de_state}.
state || The first inn past the line serves the dishes of {state}, not those of home. || La primera venta pasada la raya sirve los platos {de_state}, no los de casa.
state || Patrols of {state} ride the last stretch and like to see papers. || Las patrullas {de_state} recorren el último tramo y gustan de ver papeles.
state || A stamped chit from the border clerk is needed to sell anything in {state}. || Hace falta una cédula sellada del escribano de la frontera para vender en tierras {de_state}.
any || The way leaves the realm, and with it the protection of its sheriffs. || El trayecto sale del reino, y con él queda atrás el amparo de sus alguaciles.
any || Somewhere on the way a boundary is crossed, marked by a cairn and a bored sentry. || En algún punto se cruza una frontera, señalada por un montón de piedras y un centinela aburrido.
any || Smugglers know the hours when the border post sleeps. || Los contrabandistas saben a qué horas duerme el puesto fronterizo.
any || Expect a toll at the boundary, and a second one if the first clerk is out. || Conviene contar con un peaje en la linde, y con otro si el primer cobrador no está.
any || Foreign coin is eyed and weighed past the boundary. || Más allá de la linde la moneda forastera se mira y se pesa.
any || The line between realms runs across the way, and quarrels run along it. || La raya entre reinos corta el camino, y por ella corren las disputas.
any || Weapons are to be wrapped and tied when crossing the boundary. || Al cruzar la linde las armas han de ir envueltas y atadas.
any || Twice the same bags get searched, once by each side. || Los mismos sacos se registran dos veces, una a cada lado.
any || Families on both sides of the line are cousins and do not care who rules. || Las familias de un lado y otro de la raya son parientes y les da igual quién mande.
any || The border stone has been moved more than once, depending on who is asked. || La piedra de la frontera se ha movido más de una vez, según a quién se pregunte.
"""

# An inn of the map on the way
INNS = """
inn || The usual night's halt is {inn}. || El alto habitual para pasar la noche es {inn}.
inn || Halfway talk turns to supper at {inn}. || A medio camino solo se habla de la cena en {inn}.
inn || Carriers swear by the stew at {inn}. || Los arrieros ponen por las nubes el guiso de {inn}.
inn || A lantern at {inn} stays lit for late arrivals. || En {inn} dejan un farol encendido para quien llega tarde.
inn || Messages can be left at {inn} for whoever comes after. || En {inn} se pueden dejar recados para quien venga detrás.
inn || Fresh beasts may be had at {inn}, if the price is right. || En {inn} se consiguen bestias de refresco, si el precio convence.
inn || Beds go early at {inn} on market weeks. || En semana de mercado las camas de {inn} vuelan.
inn || The keeper of {inn} knows what has passed along the way this month. || En {inn} saben todo lo que ha pasado por el camino este mes.
"""

# A season that closes or spoils the way, by the hazard of the weather
SEASONS = """
snow || Snow can close the way for days in {season}. || En {season} la nieve puede cerrar el paso durante días.
snow || In {season} drifts and ice stop all but the desperate. || En {season} los neveros y el hielo detienen a todos menos a los desesperados.
snow || Nobody promises an arrival date in {season}, when the white falls. || En {season}, cuando nieva, nadie promete fecha de llegada.
water || Floods take the fords in {season} and parties wait on the bank. || En {season} las riadas se llevan los vados y las partidas esperan en la orilla.
water || In {season} the mud swallows axles and the trip can double. || En {season} el barro se traga los ejes y el viaje puede durar el doble.
water || Rains of {season} leave the low stretches under water. || Las lluvias de {season} dejan bajo el agua los tramos bajos.
sand || Sandstorms in {season} pin travellers down for a day or more. || En {season} las tormentas de arena clavan a los viajeros un día o más.
sand || In {season} the wind can wipe out the way within an hour. || En {season} el viento puede borrar el camino en una hora.
sand || Caravans do not travel in {season} if they can help it, for the blowing sand. || Las caravanas, si pueden, no viajan en {season}, por la arena que vuela.
sea || Gales keep the ships in harbour through much of {season}. || En {season} los temporales tienen los barcos amarrados buena parte del tiempo.
sea || In {season} fog and heavy seas make sailing dates a guess. || En {season} la niebla y la marejada convierten la fecha de zarpar en una adivinanza.
sea || No prudent master books passengers firmly for {season}. || Ningún patrón prudente compromete pasaje en firme para el {season}.
rock || Rockfalls in {season} block the cuttings until gangs clear them. || En {season} los desprendimientos ciegan los desmontes hasta que llegan las cuadrillas.
rock || In {season} loose slopes slide, and the detour adds a day. || En {season} las laderas sueltas se vienen abajo y el rodeo añade un día.
rock || The stones come down in {season}, so wise people look up as they walk. || En {season} caen piedras, así que la gente sensata camina mirando hacia arriba.
"""


def rows(block: str) -> tuple[tuple[str, str, str], ...]:
    """(key, English, Spanish) of each row of a block."""
    found = []
    for row in block.strip().splitlines():
        key, en, es = (part.strip() for part in row.split(" || "))
        found.append((key, en, es))
    return tuple(found)
