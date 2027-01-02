"""The texts of the page of a state (``history.state``): original, in English and Spanish.

One line, ``case || English || Spanish``. The marks are ``{state}``, ``{foe}`` (the other states),
``{allies}``, ``{name}`` (the name the Chronicle gives the event, in quotes), ``{town}``,
``{capital}``, ``{other}`` (a neighbour), ``{deity}``, ``{culture}``, ``{religion}`` and ``{end}``
(a year or how long ago). Spanish also has ``{a_state}``, ``{de_state}``, ``{a_foe}``,
``{de_foe}``, ``{a_other}``, ``{de_other}`` and ``{de_town}``. Every sentence names the state, so
no two pages can say the same one.
"""

# The events of the Chronicle, as a historian of the state would tell them
EVENTS = """
founding || {state} was born when it ceased to answer to {foe}. || {state} nació el día en que dejó de obedecer a {foe}.
founding || The story of {state} as a power of its own begins with its break from {foe}. || La historia {de_state} como poder propio empieza con su ruptura con {foe}.
founding || Lords and towns proclaimed {state} and sent {foe} a letter that admitted no reply. || Señores y pueblos proclamaron {state} y mandaron a {foe} una carta que no admitía respuesta.
founding || That year {state} raised its first banner, against the wishes of {foe}. || Ese año {state} izó su primera enseña, contra la voluntad {de_foe}.
split || {foe} split off from {state}, taking lands and revenue with it. || {foe} se separó {de_state} y se llevó consigo tierras y rentas.
split || {state} lost a part of itself when {foe} went its own way. || {state} perdió una parte de sí cuando {foe} tomó su propio camino.
split || The border of {state} was redrawn after {foe} declared itself free. || La frontera {de_state} se volvió a trazar cuando {foe} se declaró libre.
union || {state} joined {foe} to its own lands under a single seal. || {state} sumó {a_foe} a sus tierras bajo un solo sello.
union || With the annexation of {foe}, {state} grew and found itself with new quarrels to judge. || Con la anexión {de_foe}, {state} creció y se encontró con pleitos nuevos que juzgar.
union || {state} absorbed {foe}, whose officers had to swear again or leave. || {state} absorbió {a_foe}, y hubo oficiales que juraron de nuevo y otros que se marcharon.
absorbed || {state} was taken into {foe} and ceased to speak with its own voice. || {state} pasó a formar parte {de_foe} y dejó de hablar con voz propia.
absorbed || The rule of {state} was handed to {foe}, seals, archives and debts together. || El gobierno {de_state} pasó a {foe}, con sellos, archivos y deudas incluidos.
cession_lost || {state} signed away land to {foe}, and the maps had to be drawn again. || {state} cedió tierras a {foe}, y hubo que rehacer los mapas.
cession_lost || A province of {state} passed to {foe}, with its people and their lawsuits. || Una provincia {de_state} pasó a {foe}, con su gente y sus pleitos.
cession_lost || The treasury of {state} grew thinner when {foe} received one of its provinces. || Las arcas {de_state} menguaron cuando {foe} recibió una de sus provincias.
cession_gained || {state} received land from {foe} and sent surveyors before anybody could argue. || {state} recibió tierras {de_foe} y envió agrimensores antes de que nadie discutiera.
cession_gained || A province left {foe} for {state}, and its tax rolls changed hands overnight. || Una provincia pasó {de_foe} {a_state}, y los padrones cambiaron de manos de la noche a la mañana.
cession_gained || {state} widened its borders at the expense of {foe}. || {state} ensanchó sus fronteras a costa {de_foe}.
capital || {state} moved its seat of government, and clerks, carts and gossip followed. || {state} trasladó la sede del gobierno, y detrás fueron escribanos, carros y habladurías.
capital || The court of {state} packed its archives and settled in a new capital. || La corte {de_state} empaquetó sus archivos y se instaló en una capital nueva.
capital || A new capital was chosen for {state}; the old one has not forgotten it. || Se eligió una capital nueva para {state}; la antigua no lo ha olvidado.
form || {state} changed the way it is governed, and the old oaths had to be rewritten. || {state} cambió su forma de gobierno, y hubo que redactar de nuevo los viejos juramentos.
form || The government of {state} was remade from the top, to the relief of some and the alarm of others. || El gobierno {de_state} se rehízo desde arriba, para alivio de unos y alarma de otros.
form || After long argument {state} adopted a new order of rule. || Tras mucho discutir, {state} adoptó un orden de gobierno distinto.
dynasty || The ruling house of {state} changed, and portraits were carried down to the cellars. || Cambió la casa que gobernaba {state}, y los retratos bajaron a los sótanos.
dynasty || A new family took the head of {state}, with a new device and old debts to pay. || Una familia nueva se puso al frente {de_state}, con divisa nueva y deudas viejas.
dynasty || The line that had ruled {state} gave way to another. || El linaje que mandaba en {state} cedió el paso a otro.
war_attacker || {state} went to war against {foe} in what is recorded as {name}. || {state} declaró la guerra {a_foe} en lo que quedó anotado como {name}.
war_attacker || Armies of {state} marched on {foe} at the start of {name}. || Los ejércitos {de_state} marcharon contra {foe} al comenzar {name}.
war_attacker || With {name}, {state} carried the fight into the lands of {foe}. || Con {name}, {state} llevó la lucha a las tierras {de_foe}.
war_attacker || {state} picked the quarrel with {foe} that the records call {name}. || {state} buscó con {foe} la pendencia que los registros llaman {name}.
war_attacker || The levies of {state} were called up against {foe} for {name}. || Se llamó a las levas {de_state} contra {foe} para {name}.
war_attacker || {state} opened hostilities with {foe}, and the chroniclers named them {name}. || {state} rompió las hostilidades con {foe}, y los cronistas las llamaron {name}.
war_defender || {foe} fell upon {state}, and so began {name}. || {foe} cayó sobre {state}, y así empezó {name}.
war_defender || {state} had to defend itself from {foe} in {name}. || {state} tuvo que defenderse {de_foe} en {name}.
war_defender || The drums of {foe} reached the border of {state}: {name} had started. || Los tambores {de_foe} llegaron a la frontera {de_state}: había empezado {name}.
war_defender || {name} found {state} on the receiving end of the armies of {foe}. || En {name}, fue {state} quien recibió los ejércitos {de_foe}.
war_defender || Attacked by {foe}, {state} called every able hand to {name}. || Ante el ataque {de_foe}, {state} llamó a todo brazo útil para {name}.
war_defender || {state} was dragged by {foe} into {name}. || {foe} arrastró {a_state} a {name}.
campaign || {state} sent a long campaign against {foe}, remembered as {name}. || {state} mandó una larga campaña contra {foe}, recordada como {name}.
campaign || Season after season the columns of {state} campaigned against {foe} in {name}. || Temporada tras temporada, las columnas {de_state} batallaron contra {foe} en {name}.
campaign || {name} took the soldiers of {state} far from home to face {foe}. || {name} llevó a los soldados {de_state} lejos de casa para medirse con {foe}.
war_allies || {state} fought {foe} with {allies} at its side in {name}. || {state} combatió a {foe} con la ayuda de {allies} en {name}.
war_allies || In {name}, {state} did not stand alone against {foe}: {allies} marched too. || En {name}, {state} no luchó sin compañía frente a {foe}: también marchó {allies}.
war_ongoing || {state} is still fighting {foe} in {name}, and no end is in sight. || {state} sigue luchando contra {foe} en {name}, sin que se vea el final.
war_ongoing || {name} goes on: {state} and {foe} have not yet laid down their arms. || {name} continúa: {state} y {foe} aún no han soltado las armas.
war_ongoing || The war between {state} and {foe} known as {name} remains open. || La guerra entre {state} y {foe} que llaman {name} sigue abierta.
war_ongoing || Since that year {state} has been at war with {foe}; people call it {name}. || Desde aquel año {state} está en guerra con {foe}; la gente la llama {name}.
rebellion_put_down || {state} crushed the rising of {foe} that is remembered as {name}. || {state} aplastó el alzamiento {de_foe} que se recuerda como {name}.
rebellion_put_down || The rebels of {foe} rose in {name}, and {state} put them down. || Los rebeldes {de_foe} se levantaron en {name}, y {state} los sofocó.
rebellion_put_down || Order returned to {state} after {name}: the revolt of {foe} failed. || El orden volvió a {state} tras {name}: la revuelta {de_foe} fracasó.
rebellion_held || {state} tried to crush the rising of {foe} in {name} and could not. || {state} quiso aplastar el alzamiento {de_foe} en {name} y no pudo.
rebellion_held || In {name} the rebels of {foe} held out until {state} gave up. || En {name}, los rebeldes {de_foe} resistieron hasta que {state} desistió.
rebellion_held || {name} was a humiliation for {state}, which could not bring {foe} to heel. || {name} fue una humillación para {state}, que no logró someter {a_foe}.
rising_won || {state} rose against {foe} in {name} and had its way. || {state} se alzó contra {foe} en {name} y se salió con la suya.
rising_won || The revolt of {state} against {foe}, {name}, succeeded against all advice. || La revuelta {de_state} contra {foe}, {name}, triunfó contra todo pronóstico.
rising_won || With {name}, {state} shook off the hand of {foe}. || Con {name}, {state} se quitó de encima la mano {de_foe}.
rising_lost || {state} rose against {foe} in {name} and was put down. || {state} se alzó contra {foe} en {name} y no salió bien parado.
rising_lost || The revolt known as {name} ended badly for {state}, and {foe} remembered who had joined it. || La revuelta llamada {name} acabó mal para {state}, y {foe} recordó quién había participado.
rising_lost || {foe} broke the rising of {state} in {name}. || {foe} quebró el alzamiento {de_state} en {name}.
rebellion || Rebellion broke out between {state} and {foe}: {name}. || Estalló la rebelión entre {state} y {foe}: {name}.
rebellion || {name} set {state} and {foe} against each other, ruler against rebel. || {name} enfrentó a {state} y a {foe}, gobierno contra rebeldes.
rebellion || The unrest that the annals call {name} shook {state} in its dealings with {foe}. || Los desórdenes que los anales llaman {name} sacudieron {a_state} en su trato con {foe}.
battle || The armies of {state} and {foe} met at {name}. || Los ejércitos {de_state} y {de_foe} chocaron en {name}.
battle || {name} was fought between {state} and {foe}. || {name} se libró entre {state} y {foe}.
battle || {state} gave battle to {foe} at {name}. || {state} presentó batalla {a_foe} en {name}.
battle_won || {state} won the field against {foe} at {name}. || {state} se hizo con el campo frente a {foe} en {name}.
battle_won || {name} went to {state}; {foe} left its baggage behind. || {name} fue para {state}; {foe} dejó atrás el bagaje.
battle_won || At {name} the soldiers of {state} broke the line of {foe}. || En {name}, los soldados {de_state} rompieron la línea {de_foe}.
battle_lost || {state} was beaten by {foe} at {name}. || {state} sufrió la derrota ante {foe} en {name}.
battle_lost || At {name} the army of {state} gave way before {foe}. || En {name}, la tropa {de_state} cedió ante {foe}.
battle_lost || {name} is a sore memory for {state}: the day went to {foe}. || {name} es un mal recuerdo para {state}: la jornada fue {de_foe}.
vassal_start_vassal || {state} knelt before {foe} and became its vassal. || {state} hincó la rodilla ante {foe} y pasó a ser su vasallo.
vassal_start_vassal || From then on {state} paid homage, and tribute, to {foe}. || Desde entonces {state} rindió vasallaje, y tributo, a {foe}.
vassal_start_vassal || {foe} became overlord of {state}. || {foe} se convirtió en señor {de_state}.
vassal_start_suzerain || {state} took {foe} as a vassal. || {state} tomó {a_foe} por vasallo.
vassal_start_suzerain || {foe} swore homage to {state}, hand on the relic. || {foe} juró vasallaje {a_state} con la mano sobre la reliquia.
vassal_start_suzerain || The envoys of {foe} accepted the overlordship of {state}. || Los enviados {de_foe} aceptaron el señorío {de_state}.
vassal_end_vassal || {state} threw off its vassalage to {foe}. || {state} sacudió el yugo del vasallaje que debía {a_foe}.
vassal_end_vassal || The tribute from {state} to {foe} stopped, and the bond with it. || {state} dejó de pagar tributo a {foe}, y con el tributo se fue el vínculo.
vassal_end_vassal || {state} was once more free of {foe}. || {state} volvió a ser libre frente a {foe}.
vassal_end_suzerain || {foe} ceased to be a vassal of {state}. || {foe} dejó de ser vasallo {de_state}.
vassal_end_suzerain || {state} lost the homage of {foe}. || {state} perdió el vasallaje {de_foe}.
vassal_end_suzerain || The hold of {state} over {foe} came undone. || El dominio {de_state} sobre {foe} se deshizo.
ally_start || {state} signed an alliance with {foe}. || {state} firmó una alianza con {foe}.
ally_start || {state} and {foe} swore to come to each other's aid. || {state} y {foe} juraron socorrerse mutuamente.
ally_start || A pact bound {state} to {foe}, with banquets on both sides. || Un pacto unió {a_state} con {foe}, con banquetes en ambas cortes.
ally_start || {foe} found in {state} a friend with an army. || {foe} encontró en {state} un amigo con ejército.
ally_end || The alliance between {state} and {foe} lapsed. || La alianza entre {state} y {foe} se extinguió.
ally_end || {state} and {foe} stopped calling each other friends. || {state} y {foe} dejaron de llamarse amigos.
ally_end || {state} let its treaty with {foe} die quietly. || {state} dejó morir en silencio su tratado con {foe}.
other || Among the dates {state} keeps is that of {name}. || Entre las fechas que {state} guarda está la de {name}.
other || {name} marked {state}, and the scribes wrote it down at length. || {name} dejó huella en {state}, y los escribas lo anotaron por extenso.
other || The annals of {state} give a full page to {name}. || Los anales {de_state} dedican una página entera a {name}.
other || Few in {state} have not heard tell of {name}. || Pocos en {state} no han oído hablar de {name}.
"""

# The second sentence of a war that ended. case || English || Spanish
OUTCOMES = """
won || {state} came out on top of {foe}, and by {end} it was over. || {state} salió ganando frente a {foe}, y en {end} todo había terminado.
won || Victory over {foe} was proclaimed in {state} in {end}. || La victoria sobre {foe} se pregonó en {state} en {end}.
won || {foe} sued for peace in {end}, on terms that {state} wrote. || {foe} pidió la paz en {end}, con condiciones que dictó {state}.
won || The peace of {end} left {state} the winner over {foe}. || La paz de {end} dejó {a_state} como vencedor de {foe}.
lost || {state} had the worst of it, and in {end} accepted the terms of {foe}. || {state} llevó la peor parte y en {end} aceptó las condiciones {de_foe}.
lost || Defeat by {foe} was sealed in {end} at a cost {state} still recalls. || La derrota ante {foe} se selló en {end} a un precio que {state} aún recuerda.
lost || In {end} {state} had to ask {foe} for peace. || En {end}, {state} tuvo que pedir la paz {a_foe}.
lost || {foe} dictated the end of it in {end}, and {state} signed. || {foe} dictó el final en {end}, y {state} firmó.
peace || Peace between {state} and {foe} was made in {end}. || La paz entre {state} y {foe} se hizo en {end}.
peace || The fighting between {state} and {foe} died out in {end}. || Los combates entre {state} y {foe} se apagaron en {end}.
peace || By {end} {state} and {foe} had stopped, neither able to claim much. || En {end}, {state} y {foe} pararon sin que ninguno pudiera presumir de mucho.
peace || A truce in {end} sent the soldiers of {state} home from the war with {foe}. || Una tregua en {end} devolvió a casa a los soldados {de_state} que combatían {a_foe}.
peace || The quarrel of {state} with {foe} was settled in {end}. || El pleito {de_state} con {foe} quedó zanjado en {end}.
"""

# What the history says of the towns. case || English || Spanish
TOWNS = """
before_all || Before {town}, the oldest town of {state} in these pages, was founded, there was already much to tell. || Antes de que se fundara {town}, la población más antigua {de_state} en estas páginas, ya había mucho que contar.
oldest || {town}, the oldest town of {state} told here, was founded around then. || Por aquel tiempo se fundó {town}, la población más antigua {de_state} de las que aquí se cuentan.
before || This was before {town} was founded, on ground where it would later stand, as {name} shows. || Aquello fue antes de que se fundara {town}, en el suelo donde luego se alzaría, como recuerda {name}.
near || {town} saw {name} from close by. || {town} vivió {name} muy de cerca.
near || The people of {town} still point to where {name} happened. || La gente {de_town} aún señala dónde ocurrió {name}.
near || The fields of {town} were marked by {name}. || Los campos {de_town} quedaron marcados por {name}.
near || {town} paid for {name} with its own barns. || {town} pagó {name} con sus propios graneros.
chosen || The choice fell on {town}, which {state} has not let it forget. || La elegida fue {town}, y {state} no deja que lo olvide.
"""

# The first sentences of a page: the form of government
FORMS = """
Monarchy || {state} is a monarchy, where one head wears the crown and many hands reach for it. || {state} es una monarquía, donde una sola cabeza lleva la corona y muchas manos la codician.
Monarchy || A monarch rules {state}, and the court is where quarrels are won. || Un monarca gobierna {state}, y en la corte es donde se ganan los pleitos.
Monarchy || In {state} power passes with the blood, or so the heralds insist. || En {state} el poder se hereda con la sangre, o eso insisten los heraldos.
Monarchy || {state} answers to a throne, and the throne answers to few. || {state} obedece a un trono, y el trono obedece a pocos.
Monarchy || The crown of {state} is older in the songs than in the ledgers. || La corona {de_state} es más antigua en las canciones que en los libros de cuentas.
Monarchy || Everything of weight in {state} is done in the name of its sovereign. || Todo lo que pesa en {state} se hace en nombre de su soberano.
Republic || {state} is a republic, where offices are argued over every season. || {state} es una república, donde los cargos se disputan cada temporada.
Republic || No crown sits over {state}; councils do, and they talk at length. || Sobre {state} no hay corona sino consejos, y hablan largo.
Republic || In {state} the powerful must at least pretend to be chosen. || En {state} los poderosos tienen que fingir, al menos, que los han elegido.
Republic || The affairs of {state} are settled in assemblies and in the inns beside them. || Los asuntos {de_state} se zanjan en las asambleas y en las posadas de al lado.
Republic || {state} prides itself on having no master, only magistrates. || {state} presume de no tener amo, solo magistrados.
Republic || Merchants and families take turns at the helm of {state}. || Mercaderes y familias se turnan al timón {de_state}.
Union || {state} is a union of lands that keep their own grudges under one roof. || {state} es una unión de tierras que guardan sus propios rencores bajo un mismo techo.
Union || Several peoples share the government of {state}, not always gladly. || Varios pueblos comparten el gobierno {de_state}, no siempre de buen grado.
Union || {state} holds together by treaty, habit and the fear of its neighbours. || {state} se mantiene en pie por tratado, costumbre y miedo a los vecinos.
Union || The parts of {state} send delegates who count their own towns first. || Las partes {de_state} envían delegados que cuentan antes sus propios pueblos.
Union || {state} is many places that agreed to be one for some purposes. || {state} es muchos lugares que acordaron ser uno para ciertas cosas.
Union || Every law of {state} has been bargained between its parts. || Cada ley {de_state} se ha regateado entre sus partes.
Theocracy || {state} is ruled in the name of the divine, and heresy is a civil matter. || {state} se gobierna en nombre de lo divino, y la herejía es asunto civil.
Theocracy || The clergy hold the keys of {state}, the granaries included. || El clero tiene las llaves {de_state}, también las de los graneros.
Theocracy || In {state} the calendar of the temple is the calendar of the state. || En {state} el calendario del templo es el calendario del gobierno.
Theocracy || Oaths in {state} are sworn before the altar before they are sworn before a judge. || En {state} se jura antes ante el altar que ante el juez.
Theocracy || Those who govern {state} claim to speak for heaven. || Quienes gobiernan {state} dicen hablar en nombre del cielo.
Theocracy || Faith and law are one business in {state}. || En {state}, fe y ley son un mismo negocio.
Anarchy || {state} has no settled rule: each place answers to whoever is strongest that year. || {state} no tiene gobierno asentado: cada lugar obedece a quien sea más fuerte ese año.
Anarchy || The name {state} covers many masters and no single one. || El nombre {de_state} abarca muchos amos y ninguno en particular.
Anarchy || Travellers say {state} is governed mostly by custom and knives. || Los viajeros dicen que en {state} mandan sobre todo la costumbre y los cuchillos.
Anarchy || In {state} a charter is worth what the bearer can defend. || En {state} un fuero vale lo que su dueño pueda defender.
Anarchy || {state} exists on the maps more firmly than on the ground. || {state} existe con más firmeza en los mapas que sobre el terreno.
Anarchy || Nobody in {state} pays a tax without asking who wants it. || Nadie en {state} paga un impuesto sin preguntar quién lo pide.
* || {state} governs itself in its own fashion, which outsiders take a while to learn. || {state} se gobierna a su manera, y a los de fuera les cuesta aprenderla.
* || {state} is a land whose rule is best learned from its tax collectors. || {state} es una tierra cuyo gobierno se aprende tratando con sus recaudadores.
* || The way {state} is run has grown by accretion, one exception at a time. || El modo en que se administra {state} ha crecido a base de excepciones.
"""

SIZES = """
small || {state} is a small realm, with few towns and short distances between its troubles. || {state} es un territorio pequeño, de pocas poblaciones y problemas a poca distancia unos de otros.
small || What {state} lacks in size it makes up in stubbornness. || Lo que a {state} le falta en tamaño lo pone en terquedad.
small || The whole of {state} can be crossed before the news gets old. || Se puede cruzar {state} entero antes de que las noticias envejezcan.
mid || {state} holds a fair spread of towns, enough to quarrel among themselves. || {state} reúne un buen puñado de poblaciones, las suficientes para reñir entre ellas.
mid || Neither great nor small, {state} counts for something in its corner of the map. || Ni grande ni pequeño, {state} pinta algo en su rincón del mapa.
mid || The towns of {state} are far enough apart to keep their own ways. || Las poblaciones {de_state} están lo bastante lejos para conservar cada una sus costumbres.
large || {state} is a large power, with more towns than any one ruler knows by name. || {state} es una potencia grande, con más poblaciones de las que ningún gobernante conoce por su nombre.
large || Orders from the heart of {state} arrive at the edges late and changed. || Las órdenes del corazón {de_state} llegan tarde y cambiadas a los confines.
large || Few neighbours can ignore the weight of {state}. || Pocos vecinos pueden pasar por alto el peso {de_state}.
"""

# culture and religion of the capital, or of the largest town
PEOPLE = """
culture || Most in {state} follow {culture} ways, from the table to the burial. || En {state} predominan las costumbres de la cultura {culture}, de la mesa al entierro.
culture || The {culture} tongue and manners give {state} its colour. || El habla y las maneras de la cultura {culture} dan color {a_state}.
culture || {culture} names fill the registers of {state}. || Los nombres de la cultura {culture} llenan los registros {de_state}.
religion || The faith of {religion} is the one most heard in {state}. || La fe de {religion} es la que más se oye en {state}.
religion || Feast days in {state} follow the rites of {religion}. || Las fiestas {de_state} siguen los ritos de {religion}.
religion || Most temples of {state} belong to {religion}, and the rest know it. || La mayoría de los templos {de_state} son de {religion}, y los demás lo saben.
deity || People in {state} swear by {deity} more often than by any lord. || En {state} se jura por {deity} más a menudo que por ningún señor.
deity || The name of {deity} is cut over many doors in {state}. || El nombre de {deity} está grabado sobre muchas puertas {de_state}.
deity || {state} keeps {deity} close, above all in bad harvests. || {state} tiene muy presente a {deity}, sobre todo en las malas cosechas.
"""

# The state as it stands. case || English || Spanish
NOW = """
capital || {capital} is where {state} is governed from today. || Hoy {state} se gobierna desde {capital}.
capital || The seat of {state} is {capital}, and petitions end up there. || La sede {de_state} está en {capital}, y allí acaban las peticiones.
capital || Anyone with business before {state} takes the road to {capital}. || Quien tiene asuntos con {state} toma el camino {de_capital}.
capital || {capital} holds the treasury and the archives of {state}. || En {capital} están las arcas y los archivos {de_state}.
capital || The banner of {state} flies over {capital}. || La enseña {de_state} ondea sobre {capital}.
capital || {capital} speaks for {state}, whether the other towns like it or not. || {capital} habla por {state}, gusten o no las demás poblaciones.
Ally || {state} keeps an alliance with {other}. || {state} mantiene una alianza con {other}.
Ally || Envoys of {other} are received in {state} as kin. || En {state} reciben a los enviados {de_other} como a parientes.
Ally || {state} counts on {other} if it comes to arms. || {state} cuenta con {other} si hay que tomar las armas.
Friendly || {state} is on good terms with {other}, and trade shows it. || {state} se lleva bien con {other}, y el comercio lo nota.
Friendly || Carts from {other} cross into {state} with little fuss. || Los carros {de_other} entran en {state} sin mayores trámites.
Friendly || There is goodwill between {state} and {other}, so far. || Entre {state} y {other} hay buena voluntad, por ahora.
Neutral || {state} and {other} deal with each other coolly and correctly. || {state} y {other} se tratan con frialdad y corrección.
Neutral || Neither love nor grudge ties {state} to {other}. || Ni cariño ni rencor atan {a_state} con {other}.
Neutral || {state} watches {other} without taking sides. || {state} observa {a_other} sin tomar partido.
Suspicion || {state} looks on {other} with suspicion. || {state} mira {a_other} con recelo.
Suspicion || Spies of {other} are said to be counted nightly in {state}. || Se dice que en {state} se cuentan cada noche los espías {de_other}.
Suspicion || {state} doubles the guard on the side that faces {other}. || {state} dobla la guardia en el lado que mira {a_other}.
Rival || {state} and {other} compete for the same roads and the same prizes. || {state} y {other} se disputan los mismos caminos y los mismos premios.
Rival || Whatever {other} gains, {state} counts as a loss. || Lo que gana {other}, {state} lo apunta como pérdida.
Rival || Rivalry with {other} shapes half the decisions of {state}. || La rivalidad con {other} pesa en la mitad de las decisiones {de_state}.
Enemy || {state} is at war with {other} as these lines are read. || {state} está en guerra con {other} en el momento en que se lee esto.
Enemy || The border between {state} and {other} is a place to avoid. || La frontera entre {state} y {other} conviene evitarla.
Enemy || In {state} the name of {other} is spoken as that of an enemy. || En {state} se pronuncia el nombre {de_other} como el de un enemigo.
Vassal || {state} owes homage to {other} and pays for it. || {state} debe vasallaje {a_other} y lo paga.
Vassal || The will of {other} weighs on every great choice of {state}. || La voluntad {de_other} pesa en cada gran decisión {de_state}.
Vassal || {state} bows to {other}, with more or less grace. || {state} se inclina ante {other}, con más o menos gracia.
Suzerain || {state} is overlord of {other}. || {state} es señor {de_other}.
Suzerain || {other} sends {state} its tribute and its complaints. || {other} manda {a_state} sus tributos y sus quejas.
Suzerain || The protection of {state} covers {other}, at a price. || La protección {de_state} cubre {a_other}, a un precio.
Unknown || {state} has had few dealings with {other}. || {state} ha tenido poco trato con {other}.
Unknown || What {other} intends is a mystery to {state}. || Lo que pretende {other} es un misterio para {state}.
alone || {state} has no neighbour state to speak of, and looks inward. || {state} no tiene estados vecinos de los que hablar y mira hacia dentro.
alone || No other power borders {state} closely enough to matter. || Ninguna otra potencia linda con {state} lo bastante para pesar.
alone || The troubles of {state} today are its own. || Hoy los problemas {de_state} son solo suyos.
"""

# Hooks for the game master. case || English || Spanish
HOOKS = """
* || A chest of sealed letters of {state} has gone missing between two archives. || Un arcón de cartas selladas {de_state} ha desaparecido entre dos archivos.
* || The tax rolls of {state} do not add up, and an auditor pays well for a discreet escort. || Las cuentas del fisco {de_state} no cuadran, y un contador paga bien una escolta discreta.
* || Someone is selling forged seals of {state} along the roads. || Alguien vende por los caminos sellos falsos {de_state}.
* || A pretender says the government of {state} rightfully belongs to another family. || Un pretendiente asegura que el gobierno {de_state} pertenece por derecho a otra familia.
* || The roads of {state} have a new toll that no office admits to levying. || En los caminos {de_state} hay un peaje nuevo que ninguna oficina reconoce.
* || A messenger of {state} was found alive and remembering nothing. || Hallaron vivo a un correo {de_state} que no recuerda nada.
* || The rulers of {state} want an old boundary stone moved, quietly, before the surveyors come. || Los gobernantes {de_state} quieren mover en secreto un viejo mojón antes de que lleguen los agrimensores.
* || A chronicler of {state} fears for his life since he found a page that contradicts the rest. || Un cronista {de_state} teme por su vida desde que halló una página que contradice a las demás.
* || Deserters are gathering in the empty country of {state}. || En los despoblados {de_state} se juntan desertores.
* || Grain bought for the stores of {state} never arrived, and the sellers swear they sent it. || El grano comprado para los almacenes {de_state} no llegó nunca, y los vendedores juran haberlo enviado.
* || A bounty has been posted by {state} on a man who was declared dead last year. || {state} ofrece recompensa por un hombre al que dieron por muerto el año pasado.
* || The heraldry of {state} is being changed, and someone does not want it finished. || Están cambiando las armas {de_state}, y alguien no quiere que se termine.
war || {state} is looking for people who can cross into {enemy} and come back. || {state} busca gente capaz de entrar en {enemy} y volver.
war || A prisoner taken from {enemy} claims to know who in {state} sells secrets. || Un prisionero traído {de_enemy} dice saber quién vende secretos en {state}.
war || Supplies for the front of {state} against {enemy} vanish at the same ford each time. || Los pertrechos {de_state} para el frente contra {enemy} desaparecen siempre en el mismo vado.
war || An officer of {state} wants to negotiate with {enemy} behind the backs of his superiors. || Un oficial {de_state} quiere negociar con {enemy} a espaldas de sus superiores.
war || Refugees from {enemy} fill the roads of {state}, and one of them is not what they seem. || Los refugiados {de_enemy} llenan los caminos {de_state}, y uno no es quien parece.
war || Both {state} and {enemy} claim the same shrine, and pilgrims need protection. || {state} y {enemy} reclaman el mismo santuario, y los peregrinos necesitan protección.
neighbour || A marriage between {state} and {other} is being arranged, and the bride has fled. || Se concierta una boda entre {state} y {other}, y la novia ha huido.
neighbour || Smugglers between {state} and {other} have started carrying something that is not goods. || Los contrabandistas entre {state} y {other} han empezado a pasar algo que no es mercancía.
neighbour || An envoy from {other} disappeared on the soil of {state}. || Un enviado {de_other} desapareció en suelo {de_state}.
neighbour || The same mercenary company is taking money from {state} and from {other}. || Una misma compañía de mercenarios cobra de {state} y de {other}.
neighbour || A village on the line between {state} and {other} refuses to pay either. || Una aldea en la raya entre {state} y {other} se niega a pagar a ninguno.
neighbour || Maps in {state} and in {other} disagree about a pass, and somebody profits. || Los mapas de {state} y los de {other} no coinciden sobre un paso, y alguien saca partido.
event || Veterans of {name} meet in secret, and {state} wants to know why. || Los veteranos de {name} se reúnen en secreto, y {state} quiere saber por qué.
event || A relic carried off during {name} has surfaced, and {state} claims it. || Ha aparecido una reliquia que se perdió durante {name}, y {state} la reclama.
event || The official account of {name} is false, and a family of {state} can prove it. || El relato oficial de {name} es falso, y una familia {de_state} puede probarlo.
event || Someone is digging by night where {state} fought {name}. || Alguien cava de noche donde {state} libró {name}.
event || A song about {name} has been banned in {state}, and the singer needs to leave. || En {state} han prohibido una copla sobre {name}, y el cantor necesita salir.
event || An heir of the other side of {name} has arrived in {state} asking questions. || Un heredero del bando contrario en {name} ha llegado a {state} haciendo preguntas.
"""
