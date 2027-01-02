"""The texts of the page of a province (``world.provinces``): original, in English and Spanish.

One line, ``case || English || Spanish``. The marks are ``{province}``, ``{state}``, ``{seat}``,
``{town}``, ``{name}`` (the governor), ``{title}`` (the governor's title), ``{other}`` (a hostile
state), ``{biome}``, ``{culture}`` and ``{religion}``; Spanish also has ``{de_x}`` and ``{a_x}``.
Every line names the province, a town or the governor, so that no two pages say the same one.
A province keeps the name the map gives it, with no article and no adjective agreeing with it,
and no Spanish line says the gender of the governor.
"""

# The introduction: how many towns, the land around them and the people
SIZES = """
one || {province} is a small province with a single town of any note. || {province} es una provincia pequeña, con una sola población que merezca el nombre.
one || Everything that matters in {province} happens within sight of one set of roofs. || Todo lo que importa en {province} ocurre a la vista de unos mismos tejados.
one || On the rolls of the realm {province} is one town and the fields that feed it. || En los padrones del reino, {province} es una población y los campos que la alimentan.
one || Travellers cross {province} and remember a single place to sleep. || Los viajeros cruzan {province} y recuerdan un solo sitio donde dormir.
one || To ride through {province} is to pass one town and a great deal of weather. || Recorrer {province} es pasar por una población y por mucha intemperie.
few || {province} is held together by a handful of towns that know each other too well. || {province} se sostiene sobre un puñado de poblaciones que se conocen demasiado.
few || A few towns share {province}, and they count each other's carts. || Unas pocas poblaciones se reparten {province} y se cuentan los carros unas a otras.
few || {province} is a modest province: a few market days, a few quarrels. || {province} es una provincia modesta: unos cuantos días de mercado y unos cuantos pleitos.
few || Between the towns of {province} the news travels faster than the post. || Entre las poblaciones de {province} las noticias viajan más deprisa que el correo.
few || The towns of {province} are near enough to trade and far enough to grumble. || Las poblaciones {de_province} están lo bastante cerca para comerciar y lo bastante lejos para rezongar.
many || {province} is a crowded province, with towns along every decent road. || {province} es una provincia concurrida, con poblaciones en cada camino decente.
many || So many towns answer for {province} that no single one can speak for it. || Tantas poblaciones forman {province} que ninguna puede hablar por todas.
many || {province} weighs heavily in the accounts of the realm, town after town. || {province} pesa mucho en las cuentas del reino, una población tras otra.
many || A traveller can sleep in a different town of {province} every night for many days. || En {province} se puede dormir cada noche en una población distinta durante muchos días.
"""

LAND = """
biome || The country around {province} is mostly {biome}, and the towns are built to suit it. || El paisaje {de_province} es sobre todo de {biome}, y las casas se levantan en consecuencia.
biome || {province} lies in {biome}, which decides what is sown, cut or hunted. || {province} se extiende por tierras de {biome}, que deciden qué se siembra, se corta o se caza.
biome || Most of {province} is {biome}; the old people read the year in it. || Casi todo {province} es tierra de {biome}, y los viejos leen en ella cómo vendrá el año.
biome || Whoever governs {province} must reckon with {biome} on every side. || Quien gobierne {province} tiene que contar con tierras de {biome} por los cuatro costados.
biome || The {biome} of {province} gives a living, though not a generous one every year. || La tierra de {biome} {de_province} da para vivir, aunque no todos los años con holgura.
biome || Maps show {province} as {biome}, and for once the maps are right. || Los mapas pintan {province} como tierra de {biome}, y por una vez aciertan.
coast || {province} looks to the sea, and salt gets into everything, prices included. || {province} mira al mar, y la sal se mete en todo, precios incluidos.
coast || The coast gives {province} its fish, its strangers and its storms. || La costa da a {province} su pescado, sus forasteros y sus temporales.
coast || Boats matter in {province} as much as carts do. || En {province} las barcas importan tanto como los carros.
river || Rivers stitch {province} together and flood it when they please. || Los ríos cosen {province} y la inundan cuando quieren.
river || In {province} one gives directions by the water: upstream, downstream, across. || En {province} las señas se dan por el agua: río arriba, río abajo o al otro lado.
river || Mills and fords set the rhythm of {province}. || Molinos y vados marcan el paso en {province}.
land || {province} is plain working country, with fields, woodlots and long lanes. || {province} es tierra de labor sin adornos, con sembrados, leñeras y caminos largos.
land || Nothing in the landscape of {province} is famous, and its people like it so. || Nada del paisaje {de_province} es famoso, y a su gente le gusta que así sea.
land || The ground of {province} is worked hard and praised little. || La tierra {de_province} se trabaja mucho y se alaba poco.
"""

PEOPLE = """
culture || Most people in {province} follow {culture} custom, from weddings to debts. || En {province} casi todos siguen la costumbre {culture}, de las bodas a las deudas.
culture || The {culture} way of doing things sets the calendar in {province}. || La manera {culture} de hacer las cosas marca el calendario en {province}.
culture || Speech and table in {province} are {culture} through and through. || El habla y la mesa {de_province} son {culture} de cabo a rabo.
culture || A stranger in {province} is forgiven much until he offends {culture} manners. || Al forastero se le perdona mucho en {province} hasta que falta a los modales {culture}.
religion || The shrines of {province} are kept for {religion}. || Los santuarios {de_province} se cuidan para {religion}.
religion || Feast days in {province} follow {religion}, and work stops accordingly. || Las fiestas {de_province} siguen {a_religion}, y el trabajo para cuando toca.
religion || Oaths in {province} are sworn before {religion}. || En {province} se jura ante {religion}.
religion || Whatever else divides them, most households of {province} hold to {religion}. || Aunque discrepen en lo demás, casi todas las casas {de_province} se acogen {a_religion}.
both || {province} keeps {culture} customs and honours {religion}. || {province} guarda costumbres {culture} y honra {a_religion}.
both || A child born in {province} learns {culture} manners and the prayers of {religion}. || Quien nace en {province} aprende modales {culture} y las oraciones de {religion}.
both || Between {culture} habit and the rites of {religion}, the year in {province} is well filled. || Entre las costumbres {culture} y los ritos de {religion}, el año en {province} va bien lleno.
"""

# The governor, by the family of the form of the province
GOVERNORS = """
noble || {name}, {title}, holds {province} from the hall at {seat} and expects rents on time. || {name}, {title}, tiene {province} desde la casona de {seat} y espera las rentas a su hora.
noble || {province} answers to {name}, {title}, whose seal is kept under two locks in {seat}. || {province} responde ante {name}, {title}, cuyo sello se guarda con dos llaves en {seat}.
noble || From {seat}, {name}, {title}, hunts, judges and collects for {province}. || Desde {seat}, {name}, {title}, caza, juzga y recauda en {province}.
noble || The great house of {province} is that of {name}, {title}, and its doors in {seat} open late. || La casa grande {de_province} es la de {name}, {title}, y sus puertas en {seat} se abren tarde.
noble || {name}, {title}, renders homage for {province} and receives it again at {seat}. || {name}, {title}, rinde homenaje por {province} y lo recibe a su vez en {seat}.
noble || Petitions from all {province} pile up before {name}, {title}, at {seat}. || Las peticiones de todo {province} se amontonan ante {name}, {title}, en {seat}.
civil || {name}, {title}, runs {province} out of an office in {seat} full of ledgers. || {name}, {title}, lleva {province} desde un despacho de {seat} lleno de libros de cuentas.
civil || The affairs of {province} pass across the desk of {name}, {title}, in {seat}. || Los asuntos {de_province} pasan por la mesa de {name}, {title}, en {seat}.
civil || {name}, {title}, answers to the capital for every road and granary of {province}. || {name}, {title}, responde ante la capital por cada camino y cada granero {de_province}.
civil || In {seat}, {name}, {title}, signs the orders that {province} then argues about. || En {seat}, {name}, {title}, firma las órdenes que luego se discuten en {province}.
civil || {province} is administered by {name}, {title}, who keeps a clerk awake at {seat}. || {province} la administra {name}, {title}, que mantiene en vela a un escribano en {seat}.
civil || Twice a year {name}, {title}, reads the accounts of {province} aloud in {seat}. || Dos veces al año, {name}, {title}, lee en voz alta en {seat} las cuentas {de_province}.
church || {name}, {title}, looks after the altars and the quarrels of {province} from {seat}. || {name}, {title}, cuida los altares y las riñas {de_province} desde {seat}.
church || The tithes of {province} go to {seat}, where {name}, {title}, counts them. || Los diezmos {de_province} van a parar a {seat}, donde {name}, {title}, los cuenta.
church || {name}, {title}, preaches at {seat} and is obeyed, mostly, across {province}. || {name}, {title}, predica en {seat} y casi siempre se le obedece en {province}.
church || In {province} the last word belongs to {name}, {title}, and it is usually spoken softly at {seat}. || En {province} la última palabra es de {name}, {title}, y suele decirse en voz baja en {seat}.
church || {name}, {title}, rides from {seat} to bless the sowing all over {province}. || {name}, {title}, sale de {seat} a bendecir la siembra por todo {province}.
communal || The people of {province} heed {name}, {title}, who hears them out at {seat}. || La gente {de_province} hace caso {a_name}, {title}, que la escucha en {seat}.
communal || {name}, {title}, speaks for {province} as long as the assembly at {seat} allows it. || {name}, {title}, habla por {province} mientras la asamblea de {seat} lo consienta.
communal || Nothing binds {province} until {name}, {title}, has sat with the elders at {seat}. || Nada obliga a {province} hasta que {name}, {title}, se sienta con los mayores en {seat}.
communal || {name}, {title}, settles the common business of {province} over a long table in {seat}. || {name}, {title}, resuelve los asuntos comunes {de_province} en una mesa larga de {seat}.
communal || Authority in {province} is whatever {name}, {title}, can talk the neighbours of {seat} into. || La autoridad en {province} llega hasta donde {name}, {title}, convenza a los vecinos de {seat}.
wild || {name}, {title}, keeps what order there is in {province}, starting from {seat}. || {name}, {title}, mantiene el orden que haya en {province}, empezando por {seat}.
wild || Beyond {seat} the writ of {name}, {title}, grows thin, as all {province} knows. || Más allá de {seat}, los mandatos de {name}, {title}, pierden fuerza, como sabe todo {province}.
wild || {province} is entrusted to {name}, {title}, with few soldiers and one roof at {seat}. || {province} queda en manos de {name}, {title}, con pocos soldados y un techo en {seat}.
wild || {name}, {title}, has charge of {province} and sends short reports from {seat}. || {name}, {title}, tiene a su cargo {province} y manda informes breves desde {seat}.
wild || Whoever needs a ruling in {province} goes looking for {name}, {title}, at {seat}. || Quien necesita un fallo en {province} va a buscar {a_name}, {title}, a {seat}.
"""

# One line for each town
TOWNS = """
seat || {town} is the seat, where the province keeps its records and its gallows. || {town} es la sede, donde la provincia guarda sus archivos y su horca.
seat || Anyone with a grievance ends up on a bench in {town}. || Quien tiene un agravio acaba esperando en un banco de {town}.
seat || {town} sets the weights and measures that its neighbours dispute. || {town} fija las pesas y medidas que discuten los pueblos vecinos.
capital || {town} is also the capital of the state, and behaves like it. || {town} es además la capital del estado, y se comporta como tal.
capital || The court sits at {town}, so every rumour passes through. || La corte está en {town}, así que por allí pasa cualquier rumor.
port || Ships tie up at {town} and unload more gossip than cargo. || En {town} atracan barcos que descargan más habladurías que mercancía.
port || {town} lives by its quay and by the fees charged on it. || {town} vive de su muelle y de lo que se cobra por usarlo.
river || {town} watches the river and charges whoever crosses it. || {town} vigila el río y cobra a quien lo cruza.
river || The water at {town} turns wheels by day and carries secrets by night. || El agua de {town} mueve ruedas de día y se lleva secretos de noche.
coast || Nets dry on the fences of {town} all year round. || En las cercas de {town} hay redes secándose todo el año.
coast || {town} smells of tar and smoked fish, and is not ashamed of it. || {town} huele a brea y a pescado ahumado, y no se avergüenza.
island || {town} counts itself apart, with water between it and most arguments. || {town} se tiene por cosa aparte, con agua de por medio en casi cualquier disputa.
walls || {town} shuts its gates at dusk and does not reopen them for excuses. || {town} cierra sus puertas al anochecer y no las reabre por excusas.
walls || The walls of {town} are patched with whatever stone was cheapest. || Los muros de {town} están remendados con la piedra más barata que hubo.
citadel || The keep above {town} reminds everyone who holds the keys. || La fortaleza sobre {town} recuerda a todos quién tiene las llaves.
market || Market day in {town} draws sellers from every lane around. || El día de mercado, {town} atrae vendedores de todos los caminos.
market || Prices set in the square of {town} are quoted for weeks. || Los precios que se cierran en la plaza de {town} se citan durante semanas.
temple || The bells of {town} can be heard before its roofs are seen. || Las campanas de {town} se oyen antes de que se vean sus tejados.
temple || Pilgrims stop at {town} and leave coins and questions. || Los peregrinos paran en {town} y dejan monedas y preguntas.
shanty || Outside {town} a second, poorer town of planks keeps growing. || A las afueras de {town} crece un segundo pueblo, de tablas y más pobre.
rich || {town} has good glass in its windows and opinions about taxes. || {town} tiene buenos cristales en las ventanas y opiniones sobre los impuestos.
rich || Money is not mentioned in {town}; it is displayed. || En {town} del dinero no se habla: se enseña.
poor || {town} mends its roofs one beam at a time. || {town} arregla sus tejados viga a viga.
poor || Young people leave {town} at harvest and not all of them come back. || Los jóvenes se van de {town} tras la cosecha y no todos vuelven.
crime || Doors in {town} carry two bolts, and the watch carries excuses. || En {town} las puertas llevan dos cerrojos, y la ronda lleva excusas.
crime || After dark {town} belongs to people who give no names. || De noche, {town} es de gente que no da su nombre.
big || {town} is loud, crowded and certain that it feeds the rest. || {town} es ruidosa, está abarrotada y cree alimentar a todos los demás.
small || In {town} a stranger is news for three days. || En {town} un forastero es noticia durante tres días.
small || {town} is small enough that every debt has witnesses. || {town} es tan pequeña que toda deuda tiene testigos.
any || {town} keeps to its work and asks to be left alone. || {town} atiende a lo suyo y pide que la dejen en paz.
any || The road through {town} is better kept than its reputation. || El camino que cruza {town} está mejor cuidado que su fama.
any || {town} is known among neighbours for stubborn mules and stubborner people. || {town} es famosa en los alrededores por sus mulas tercas y su gente más terca aún.
any || Old families run {town}, and new ones run its errands. || En {town} mandan las familias viejas y las nuevas hacen los recados.
any || {town} has one good well and a long argument about who owns it. || {town} tiene un buen pozo y una larga discusión sobre de quién es.
any || Carters like {town}: the beer is honest and the stables are dry. || A los carreteros les gusta {town}: la cerveza es honrada y las cuadras, secas.
any || {town} sends grain, labour and complaints up the road in that order. || {town} manda grano, brazos y quejas camino arriba, por ese orden.
"""

# How the province feels about its state and its governor
MOODS = """
restless || {province} is restless: people speak of {state} as something that happens to them. || {province} anda revuelta: la gente habla {de_state} como de algo que le cae encima.
restless || In {province} the name of {name} now draws a silence that was not there before. || En {province}, el nombre {de_name} provoca ya un silencio que antes no había.
restless || The mood of {province} is short-tempered, and {state} gets most of the blame. || En {province} hay poca paciencia, y casi toda la culpa se la lleva {state}.
restless || {province} obeys {state} for now, and says "for now" out loud. || {province} obedece {a_state} por ahora, y dice «por ahora» en voz alta.
restless || Meetings that {name} did not call are being held all over {province}. || Por todo {province} hay reuniones que {name} no ha convocado.
oppressed || {province} keeps its head down; {state} taught it how, not long ago. || {province} agacha la cabeza; {state} le enseñó a hacerlo no hace tanto.
oppressed || People in {province} praise {name} in public and lower their voices afterwards. || En {province} se alaba {a_name} en público y después se baja la voz.
oppressed || {province} pays what {state} asks and has stopped asking what it is for. || {province} paga lo que pide {state} y ha dejado de preguntar para qué.
oppressed || Quiet has returned to {province}, the sort that soldiers of {state} leave behind. || La calma ha vuelto a {province}, esa calma que dejan los soldados {de_state}.
oppressed || Nobody in {province} wishes to be the next name on a list read by {name}. || Nadie en {province} quiere ser el próximo nombre de una lista que lea {name}.
scarred || {province} is weary: the last fighting took more than {state} has given back. || {province} está cansada: la última guerra se llevó más de lo que {state} ha devuelto.
scarred || War is still counted in {province} by empty places at the table, and {name} knows it. || En {province} la guerra aún se cuenta por sitios vacíos en la mesa, y {name} lo sabe.
scarred || {province} wants no more banners, not even those of {state}. || En {province} no quieren más banderas, ni siquiera las {de_state}.
scarred || The people of {province} ask {name} for seed and timber before speeches. || La gente {de_province} pide {a_name} simiente y madera antes que discursos.
scarred || Loyalty in {province} is tired: it stood for {state} and was left to rebuild alone. || La lealtad en {province} está fatigada: dio la cara por {state} y tuvo que reconstruir sola.
fearful || {province} is uneasy, and asks what {name} does all day while thieves work all night. || En {province} hay desasosiego, y se pregunta qué hace {name} de día mientras los ladrones trabajan de noche.
fearful || Folk in {province} trust their own cudgels more than any officer of {state}. || En {province} se fían más de sus garrotes que de cualquier oficial {de_state}.
fearful || Crime has taught {province} to expect little from {name}. || El delito ha enseñado a {province} a esperar poco {de_name}.
fearful || Travel in {province} is arranged in groups, a quiet vote against {state}. || En {province} se viaja en grupo, que es un voto callado contra {state}.
fearful || {province} would welcome a firm hand, whether or not it belongs to {name}. || {province} agradecería una mano firme, sea o no la {de_name}.
neglected || {province} feels forgotten: {state} remembers it when the levy is due. || {province} se siente olvidada: {state} se acuerda de ella cuando toca cobrar.
neglected || In {province} it is said that {name} has seen the province mostly from a window. || En {province} se dice que {name} ha visto la provincia sobre todo desde una ventana.
neglected || Promises made to {province} by {state} have become a local joke. || Las promesas {de_state} a {province} se han vuelto chiste local.
neglected || {province} no longer sends petitions to {name}; paper costs money. || {province} ya no manda peticiones {a_name}: el papel cuesta dinero.
neglected || Resentment in {province} is slow and patient, and it is aimed at {state}. || El resentimiento en {province} es lento y paciente, y apunta {a_state}.
wary || {province} watches the frontier with {other} and wants {state} to watch it too. || {province} vigila la frontera con {other} y quiere que {state} la vigile también.
wary || With {other} so near, {province} judges {name} by walls and patrols. || Con {other} tan cerca, {province} juzga {a_name} por sus muros y sus rondas.
wary || {province} is loyal to {state} with one eye on the road from {other}. || {province} es leal {a_state} con un ojo puesto en el camino {de_other}.
wary || Every stranger in {province} is asked whether he comes from {other}, and {name} approves. || En {province} a todo forastero le preguntan si viene {de_other}, y {name} lo aprueba.
wary || The people of {province} would forgive {name} high taxes if {other} stayed out. || La gente {de_province} perdonaría {a_name} los impuestos con tal de que {other} no entre.
proud || {province} is proud of being unlike the rest of {state}, and says so at length. || {province} presume de no parecerse al resto {de_state}, y lo explica largo y tendido.
proud || Orders from {state} are translated in {province} into local custom before anyone obeys. || Las órdenes {de_state} se traducen en {province} a la costumbre local antes de cumplirlas.
proud || {province} accepts {name} to the extent that {name} learns how things are done there. || {province} acepta {a_name} en la medida en que {name} aprenda cómo se hacen allí las cosas.
proud || To be called a subject of {state} is taken in {province} as only half the story. || En {province}, que te llamen súbdito {de_state} se considera contar solo media historia.
proud || {province} guards its own ways and suspects {name} of wanting to tidy them. || {province} defiende sus usos y sospecha que {name} quiere ordenarlos.
prosperous || {province} is doing well and credits itself, not {state}. || A {province} le va bien y se lo atribuye a sí misma, no {a_state}.
prosperous || Business is good in {province}; {name} is wise enough not to touch it. || El negocio marcha en {province}, y {name} tiene el buen juicio de no tocarlo.
prosperous || {province} grumbles about the taxes of {state} from behind full tables. || En {province} se protesta contra los impuestos {de_state} con la mesa bien puesta.
prosperous || Contentment in {province} is solid: it has much to lose, and {name} reminds it. || El contento en {province} es firme: hay mucho que perder, y {name} lo recuerda.
prosperous || {province} lends money to its neighbours and advice to {name}. || {province} presta dinero a los vecinos y consejos {a_name}.
loyal || {province} is quietly loyal to {state} and sees no reason to announce it. || {province} es leal {a_state} sin aspavientos y no ve motivo para pregonarlo.
loyal || There is little quarrel in {province} with {name}, beyond the usual ones. || En {province} apenas hay queja {de_name}, fuera de las de siempre.
loyal || When {state} calls, {province} answers after a decent pause. || Cuando {state} llama, {province} responde tras una pausa decorosa.
loyal || {province} drinks to {state} on feast days and means it about half the time. || En {province} se brinda por {state} en las fiestas, y la mitad de las veces de corazón.
loyal || {name} could walk the lanes of {province} unguarded, and now and then does. || {name} podría pasear sin escolta por {province}, y alguna vez lo hace.
"""

# One or two concrete signs of the mood
SIGNS = """
restless || At {town} the tax collector now travels with two hired men. || En {town}, el recaudador viaja ahora con dos hombres a sueldo.
restless || Someone in {town} keeps painting an old banner on the granary door. || Alguien en {town} pinta una y otra vez una enseña vieja en la puerta del granero.
restless || Smiths in {town} are busy with orders nobody will explain. || Los herreros de {town} no paran con encargos que nadie explica.
restless || The songs sung late in {town} would have earned a fine last year. || Las coplas que se cantan tarde en {town} habrían costado multa el año pasado.
restless || Half the summons sent to {town} come back unopened. || La mitad de las citaciones enviadas a {town} vuelven sin abrir.
oppressed || A gibbet at the gate of {town} has not been taken down. || La horca de la puerta de {town} sigue sin desmontarse.
oppressed || Soldiers are still billeted in the houses of {town}, and eat first. || En las casas de {town} siguen alojados soldados, que comen los primeros.
oppressed || In {town} shutters close when riders in the state's colours appear. || En {town} se cierran los postigos cuando asoman jinetes con los colores del estado.
oppressed || Families in {town} still do not say where some of their men went. || En {town} hay familias que aún no dicen adónde fueron algunos de los suyos.
oppressed || The old meeting hall of {town} is now a barracks. || La antigua casa de juntas de {town} es ahora un cuartel.
scarred || Fields near {town} still turn up rusted iron at ploughing time. || En los campos junto a {town} el arado todavía saca hierros oxidados.
scarred || Several houses of {town} stand roofless since the fighting. || Varias casas de {town} siguen sin tejado desde los combates.
scarred || {town} has more crutches at market than it used to. || En el mercado de {town} se ven más muletas que antes.
scarred || The children of {town} play at sieges and know the rules too well. || Los niños de {town} juegan a los asedios y se saben las reglas demasiado bien.
scarred || A new wall of names is being cut beside the well in {town}. || Junto al pozo de {town} están tallando una pared de nombres.
fearful || Merchants leaving {town} pool their coin to pay for guards. || Los mercaderes que salen de {town} juntan monedas para pagar escolta.
fearful || Dogs have become expensive in {town}. || Los perros se han puesto caros en {town}.
fearful || The night watch of {town} was doubled, then quietly bribed. || La ronda nocturna de {town} se dobló, y después alguien la sobornó sin ruido.
fearful || Shops in {town} shut an hour before sunset. || Las tiendas de {town} cierran una hora antes de que se ponga el sol.
fearful || Notices of stolen mules cover the church door at {town}. || Los avisos de mulas robadas tapan la puerta del templo de {town}.
neglected || The bridge outside {town} has waited three winters for timber. || El puente a la salida de {town} lleva tres inviernos esperando madera.
neglected || Weeds grow in the toll house of {town}, and nobody claims the post. || En la casa del peaje de {town} crecen hierbajos y nadie reclama el puesto.
neglected || The school of {town} closed when the last stipend failed to arrive. || La escuela de {town} cerró cuando dejó de llegar el último estipendio.
neglected || At {town} they barter, since little coin comes that way. || En {town} se practica el trueque, porque por allí pasa poca moneda.
neglected || The milestones near {town} have been reused as doorsteps. || Los mojones cercanos a {town} sirven ahora de umbrales.
wary || {town} has laid in stones and pitch by the gate. || {town} ha acopiado piedras y brea junto a la puerta.
wary || Beacons are kept dry on the hill above {town}. || En el cerro sobre {town} mantienen secas las almenaras.
wary || Traders from over the border sleep outside {town}, not in it. || Los tratantes del otro lado de la frontera duermen fuera de {town}, no dentro.
wary || Men of {town} drill on rest days with borrowed pikes. || Los hombres de {town} se ejercitan los días de fiesta con picas prestadas.
wary || Maps are no longer sold openly in {town}. || En {town} ya no se venden mapas a la vista.
proud || In {town} the official proclamations are read twice, once in local speech. || En {town} los bandos oficiales se leen dos veces, una de ellas en el habla local.
proud || {town} keeps a feast that appears on no calendar of the capital. || {town} celebra una fiesta que no figura en ningún calendario de la capital.
proud || Weddings in {town} still follow rules the court considers quaint. || Las bodas de {town} siguen unas reglas que en la corte llaman pintorescas.
proud || The carved lintels of {town} show signs that no herald can read. || Los dinteles tallados de {town} lucen signos que ningún heraldo sabe leer.
proud || {town} buries its dead facing its own way and will not discuss it. || {town} entierra a sus muertos mirando hacia donde quiere y no admite discusión.
prosperous || New tiles shine on half the roofs of {town}. || Las tejas nuevas brillan en medio {town}.
prosperous || {town} is paying for a second well out of its own purse. || {town} paga un segundo pozo de su propia bolsa.
prosperous || Apprentices in {town} can choose between three masters. || En {town} los aprendices pueden elegir entre tres maestros.
prosperous || The inns of {town} turn travellers away for lack of beds. || Las posadas de {town} rechazan viajeros por falta de camas.
prosperous || Weddings in {town} now last three days. || Las bodas de {town} duran ya tres días.
loyal || The state's colours in {town} are washed and hung without being ordered. || En {town} lavan y cuelgan los colores del estado sin que nadie lo ordene.
loyal || {town} delivers its quota on time, give or take a cart. || {town} entrega su cupo a tiempo, carro más o menos.
loyal || Volunteers from {town} mend the high road each spring. || Cada primavera, voluntarios de {town} arreglan el camino real.
loyal || The toast to the ruler in {town} is short but not skipped. || En {town} el brindis por quien gobierna es breve, pero no se salta.
loyal || Quarrels in {town} go to the official court instead of to knives. || En {town} las disputas van al tribunal y no a las navajas.
"""

# Hooks for the game master, at the level of the province
HOOKS = """
any || The tax rolls of {province} list a village that nobody can find. || Los padrones {de_province} anotan una aldea que nadie encuentra.
any || Boundary stones in {province} have been moving at night, always the same way. || Los mojones {de_province} se mueven de noche, siempre en la misma dirección.
any || A courier carrying the accounts of {province} never reached the capital. || Un correo que llevaba las cuentas {de_province} nunca llegó a la capital.
any || Grain bought for the winter stores of {province} turns out to be sand under a top layer. || El grano comprado para el invierno en {province} resulta ser arena bajo una capa de trigo.
any || An old charter promises {province} a right that would ruin several powerful people. || Un fuero antiguo concede a {province} un derecho que arruinaría a varias personas poderosas.
any || Wells across {province} have turned bitter one after another, moving along a line. || Los pozos {de_province} se vuelven amargos uno tras otro, siguiendo una línea.
any || Someone is buying up every mill lease in {province} through borrowed names. || Alguien acapara con nombres prestados todos los molinos arrendados en {province}.
any || The heralds say two families both hold the right to bear the arms of {province}. || Según los heraldos, dos familias tienen derecho a usar las armas {de_province}.
any || A fair announced for {province} has sellers coming and no one who admits to calling it. || Se anuncia una feria en {province}: llegan vendedores y nadie admite haberla convocado.
any || The surveyors sent to measure {province} came back with two different maps. || Los agrimensores enviados a medir {province} volvieron con dos mapas distintos.
governor || {name} will pay well to learn who in {province} writes the unsigned letters. || {name} pagará bien por saber quién escribe en {province} las cartas sin firma.
governor || The accounts of {name} for {province} are short by a sum that would buy a ship. || A las cuentas de {province} que presenta {name} les falta con qué comprar un barco.
governor || A stranger in {province} claims to be the rightful holder of the office of {name}. || Un forastero en {province} dice ser quien de derecho debe ocupar el cargo {de_name}.
governor || {name} has not been seen for nine days, yet orders still go out across {province}. || Nadie ve {a_name} desde hace nueve días, pero siguen saliendo órdenes por {province}.
governor || The physician of {name} has fled {province} and wants an escort and no questions. || Quien curaba {a_name} ha huido {de_province} y pide escolta sin preguntas.
governor || {name} offers a pardon to anyone who clears the bandits from {province}, and means to break it. || {name} ofrece el perdón a quien limpie {province} de bandoleros, y no piensa cumplirlo.
town || At {town} a locked chest holds the proof of who really owns a third of {province}. || En {town} hay un arcón cerrado con la prueba de a quién pertenece de verdad un tercio {de_province}.
town || The elders of {town} want to leave {province} and have begun to bargain with outsiders. || Los mayores de {town} quieren separarse {de_province} y ya negocian con gente de fuera.
town || A fever at {town} is being hidden so that the markets of {province} stay open. || Ocultan unas fiebres en {town} para que no cierren los mercados {de_province}.
town || Every magistrate sent by {province} to {town} resigns within a month. || Cada juez que {province} envía a {town} dimite antes de un mes.
town || The bell of {town} rings on nights when somebody important in {province} is about to fall. || La campana de {town} suena las noches en que va a caer alguien importante {de_province}.
town || Carts leave {town} loaded and reach the edge of {province} empty, with unbroken seals. || Los carros salen cargados de {town} y llegan vacíos al límite {de_province}, con los sellos intactos.
rival || Agents of {other} are hiring guides who know the back paths of {province}. || Agentes {de_other} contratan guías que conozcan las veredas {de_province}.
rival || A deserter from {other} hides in {province} with a plan of the next campaign. || Un desertor {de_other} se esconde en {province} con los planes de la próxima campaña.
rival || Somebody in {province} is lighting signal fires that only {other} can see. || Alguien en {province} enciende hogueras que solo se ven desde {other}.
rival || A marriage between a family of {province} and one of {other} would suit almost no one. || Una boda entre una familia {de_province} y otra {de_other} no le conviene a casi nadie.
state || The capital has sent an inspector to {province} who travels under a false trade. || La capital ha enviado a {province} un inspector que viaja fingiendo otro oficio.
state || Rulers of {state} plan to split {province} in two, and the line is for sale. || En {state} planean partir {province} en dos, y el trazado está en venta.
state || A levy for {state} is due from {province}, and the money has vanished on the way. || {province} debe una leva {a_state}, y el dinero ha desaparecido por el camino.
state || {state} means to move the seat of {province}, and two towns are ready to fight for it. || {state} piensa mudar la sede {de_province}, y dos pueblos están dispuestos a pelearla.
"""
