"""The voices, titles, deadlines, truths and fillers of the notice board (English and Spanish).

One piece a line, ``head conditions || English || Spanish``: the head of an opening or a closing is
the voice, that of a title or a deadline a category (``*`` for any), that of a truth the categories
it may sit under. ``[m|f]`` agrees with who posts, ``<m|f>`` with who is looked for. The conditions
are those of ``notices.tags_of`` (``-`` means always). The kinds of notice are in ``notices.kinds``.
"""

from __future__ import annotations

OPENINGS = """
merchant - || To whom it may concern, briefly. || A quien interese, y sin rodeos.
merchant - || Business, not charity. || Negocio, que no caridad.
merchant - || Read once, I will not repeat it. || Léase una vez, que no se repite.
merchant trade|post|crossroads || Time is coin on this road. || En este camino el tiempo es dinero.
merchant - || Terms clear, no haggling. || Condiciones claras y sin regateos.
merchant - || Offer of work. || Oferta de trabajo.
merchant market || Posted on market day. || Puesto en día de mercado.
plea - || Please do not pass without reading. || Por favor, no pasen sin leer.
plea - || Good neighbours, we ask your help. || Buena gente, pedimos ayuda.
plea - || It shames us to ask, but we must. || Da apuro pedirlo, pero no queda otra.
plea - || For the love of your own children, read this. || Por lo que más quieran, lean esto.
plea - || Our house is in trouble. || Nuestra casa pasa un mal trance.
plea worship || May whoever reads this be rewarded in heaven too. || Que a quien lea esto se lo premie también el cielo.
widow - || A widow asks to be heard. || Una viuda pide que la escuchen.
widow - || Since my husband's death I have nobody to send. || Desde que murió mi marido no tengo a quién mandar.
widow - || Alone in my house, I write this. || Sola en mi casa, escribo estas líneas.
widow - || What a widow can give, she gives. || Lo que una viuda puede dar, lo da.
widow - || I am not one to complain. || No soy mujer de quejarme.
widow - || My late husband would have done this himself. || Mi difunto marido lo habría hecho él mismo.
decree - || By order, and let none claim not to have read it. || Por orden de la autoridad, y que nadie alegue no haberlo leído.
decree - || Be it known to all who dwell in or pass through {town}. || Sépanlo cuantos viven {en_town} o pasan por aquí.
decree crown || In the name of the crown. || En nombre de la corona.
decree council|republic || The council has resolved as follows. || El consejo ha acordado lo siguiente.
decree lord || At the pleasure of those who hold this place. || Por voluntad de quienes señorean este lugar.
decree - || Public notice. || Bando.
decree urban || Proclaimed at the four corners and here set down. || Pregonado en las cuatro esquinas y aquí escrito.
temple - || Peace to all who read. || Paz a cuantos lean.
temple - || Posted at the door of the faithful. || Puesto en la puerta de los fieles.
temple - || In charity we make this known. || Por caridad se hace saber.
temple - || Children of this house of prayer: || Hijos de esta casa de oración:
temple - || With the blessing of the altar. || Con la bendición del altar.
temple - || After the morning rite it was agreed to ask this. || Tras el rito de la mañana se acordó pedir esto.
watch - || The watch gives notice. || La guardia avisa.
watch - || Attention, all residents. || Atención, vecindario.
watch - || Listen well, for the guard is tired of repeating it. || Atiendan bien, que la guardia está cansada de repetirlo.
watch - || From the guardroom. || Desde el cuerpo de guardia.
watch - || Public order matter. || Asunto de orden público.
watch - || Read this before you pass the gate. || Léase antes de cruzar la puerta.
faction - || On behalf {de_fac}: || De parte {de_fac}:
faction - || Friends {de_fac} and strangers alike, attend. || Atiendan, amigos {de_fac} y forasteros por igual.
faction - || By agreement of {fac}: || Por acuerdo {de_fac}:
faction - || Hands are wanted by {fac}. || Hacen falta manos {a_fac}.
faction - || A matter that concerns {fac}. || Un asunto que atañe {a_fac}.
faction - || Those who wish to be remembered well by {fac} should read on. || Quien quiera quedar bien con {fac} que siga leyendo.
neighbour - || Neighbours! || ¡Vecinos!
neighbour - || Just so you know. || Para que se sepa.
neighbour - || A small matter, or so I hope. || Un asunto menor, o eso espero.
neighbour - || I will be plain. || Hablaré claro.
neighbour - || You may laugh, but read to the end. || Pueden reírse, pero lean hasta el final.
neighbour rural|village || You all know the house. || Ya conocen todos la casa.
neighbour urban || To anyone on this street or the next. || A cualquiera de esta calle o de la de al lado.
tavern - || Chalked by the taproom door. || Escrito con tiza junto a la puerta de la taberna.
tavern - || Between one jug and the next: || Entre jarra y jarra:
tavern - || Ask inside, sober if you can. || Pregunten dentro, sobrios a ser posible.
tavern - || The house has a need. || La casa tiene una necesidad.
tavern - || Good appetite, and a good errand too. || Buen provecho, y de paso un buen encargo.
tavern - || Hear this before you drink. || Oigan esto antes de beber.
anon - || No name given. || Sin firma.
anon - || Do not ask who writes this. || No pregunten quién escribe.
anon - || Nobody admits to having put this about. || Nadie reconoce haberlo hecho correr.
anon - || Read and say nothing. || Lean y callen.
anon - || Written in a careful, disguised hand. || Con letra cuidada y disimulada.
anon - || To the right person. || A la persona adecuada.
scholar - || A question for the learned and the curious. || Una cuestión para doctos y curiosos.
scholar - || In the interest of knowledge. || En interés del saber.
scholar - || Courteous reader: || Amable lector:
scholar - || Research in progress. || Estudio en curso.
scholar - || I beg a moment of your attention. || Ruego un momento de atención.
scholar - || For the records of {town}. || Para la crónica {de_town}.
child - || PLEASE READ. || LEAN, POR FAVOR.
child - || Very important!!! || ¡¡¡Muy importante!!!
child - || Written by us, spelling helped by a grown person. || Escrito por nosotros, con ayuda para las faltas.
child - || Hello, grown people. || Hola, personas mayores.
"""

CLOSINGS = """
merchant - || Ask for {poster} at {apply}. || Razón: {poster}, en {apply}.
merchant - || Apply to {poster}, early. || Preguntar por {poster}, temprano.
merchant - || Payment on completion. || Se paga al terminar.
merchant - || Good pay for good work. || Se paga bien el trabajo bien hecho.
merchant - || Bring references or a strong handshake. || Traigan referencias o un buen apretón de manos.
merchant - || Enquiries at {apply}. || Razón en {apply}.
plea - || Look for {poster}; the door is open. || Busquen a {poster}; la puerta está abierta.
plea - || Leave word at {apply}. || Dejen recado en {apply}.
plea - || We will not forget it. || No lo olvidaremos.
plea - || What we have is yours if you help. || Lo que tenemos es suyo si nos ayudan.
plea - || Ask quietly for {poster}. || Pregunten sin ruido por {poster}.
widow - || Knock and ask for {poster}. || Llamen y pregunten por {poster}.
widow - || I wait at {apply} at dusk. || Espero en {apply} al caer la tarde.
widow - || God keep whoever comes. || Dios guarde a quien venga.
widow - || There will be supper, whatever happens. || Pase lo que pase, habrá cena.
widow - || I can pay what is written and not a copper more. || Puedo pagar lo que pone y ni un cobre más.
decree - || Present yourselves to {poster} at {apply}. || Preséntense ante {poster} en {apply}.
decree - || Payment from the common chest. || Se abonará del arca común.
decree - || Signed and sealed. || Firmado y sellado.
decree - || False claims will be punished. || Las reclamaciones falsas se castigarán.
decree - || Whoever tears down this notice answers for it. || Quien arranque este bando responderá de ello.
temple - || Speak with {poster} after the rite. || Hablen con {poster} después del rito.
temple - || Ask in the side chapel, or wherever {poster} may be. || Pregunten en la capilla o donde esté {poster}.
temple - || Alms also accepted. || También se admiten limosnas.
temple - || Go in peace. || Vayan en paz.
temple - || What is given for this is given well. || Lo que se dé para esto, bien dado está.
watch - || Report to {poster}. || Den parte a {poster}.
watch - || Do not take the law into your own hands. || Que nadie se tome la justicia por su mano.
watch - || Information to {apply}, in confidence. || Informes en {apply}, con reserva.
watch - || Paid when the matter is proved. || Se paga cuando esté probado.
watch - || The guard will not ask how you knew. || La guardia no preguntará cómo lo supieron.
faction - || Ask for {poster}. || Pregunten por {poster}.
faction - || Those interested, to {apply}. || Los interesados, a {apply}.
faction - || Nobody who helps {fac} goes unpaid. || Nadie que ayude {a_fac} se queda sin cobrar.
faction - || Discretion is valued. || Se valora la discreción.
faction - || Members are not to apply. || Abstenerse los de la casa.
neighbour - || I am {poster}; you know where to find me. || Soy {poster}; ya saben dónde encontrarme.
neighbour - || Ask for {poster}. || Pregunten por {poster}.
neighbour - || Ask at {apply}. || Razón en {apply}.
neighbour - || No jokers, please. || Abstenerse graciosos.
neighbour - || Thank you, truly. || Gracias de verdad.
neighbour - || Come after work. || Vengan después del trabajo.
tavern - || Ask at the counter. || Razón en el mostrador.
tavern - || The first jug is on the house. || La primera jarra la pone la casa.
tavern - || {poster} will tell the rest. || {poster} cuenta el resto.
tavern - || Come by the back door. || Entren por la puerta de atrás.
tavern - || No credit given meanwhile. || Mientras tanto, no se fía.
anon - || Leave a chalk mark under this note. || Dejen una marca de tiza bajo este papel.
anon - || You will be found. || Ya les encontraremos.
anon - || Answer under this same nail. || Respondan en este mismo clavo.
anon - || Ask no further here. || Aquí no se pregunta más.
anon - || Burn after reading, if you can reach it. || Quémese después de leer, quien alcance.
anon - || Whoever knows something will know where to find me. || Quien sepa algo sabrá dónde encontrarme.
scholar - || {poster} receives callers at {apply}. || {poster} recibe en {apply}.
scholar - || All sources will be thanked. || Se agradecerá toda fuente.
scholar - || Write or call on {poster}. || Escriban o visiten a {poster}.
scholar - || Exaggerations will be noted as such. || Las exageraciones se anotarán como tales.
scholar - || With my respects. || Con mis respetos.
child - || Ask for {poster}, but not at supper time. || Pregunten por {poster}, pero no a la hora de cenar.
child - || We pay what we promise. || Pagamos lo prometido.
child - || Do not tell our parents. || No se lo digan a nuestros padres.
child - || The end. || Fin.
child - || Signed with a thumb. || Firmado con el dedo.
"""

TITLES = """
* - || {Subject} || {Subject}
* - || Notice: {subject} || Aviso: {subject}
* - || Concerning {subject} || Sobre {subject}
* - || {Subject}: read this || {Subject}: léase
* - || Attend: {subject} || Atención: {subject}
* - || A word about {subject} || Unas palabras sobre {subject}
job - || Work offered: {subject} || Se ofrece trabajo: {subject}
job - || Hands wanted: {subject} || Se necesita gente: {subject}
job - || Paid work: {subject} || Trabajo pagado: {subject}
job - || {Subject}, good pay || {Subject}: se paga bien
job - || Now hiring: {subject} || Se contrata: {subject}
job - || Who will take it? {Subject} || ¿Quién se anima? {Subject}
job - || Errand: {subject} || Encargo: {subject}
job - || Starting soon: {subject} || Empieza pronto: {subject}
job - || Apply within: {subject} || Razón dentro: {subject}
bounty - || WANTED: {subject} || SE BUSCA: {subject}
bounty - || REWARD: {subject} || RECOMPENSA: {subject}
bounty - || A price on {subject} || Precio por {subject}
bounty wild || Beware: {subject} || Cuidado: {subject}
bounty wild || Hunters take note: {subject} || Aviso a cazadores: {subject}
bounty - || Reward offered for {subject} || Se ofrece recompensa por {subject}
bounty wild || Danger! {Subject} || ¡Peligro! {Subject}
bounty crime || To be brought to justice: {subject} || Ante la justicia: {subject}
bounty - || Bounty posted: {subject} || Cartel de recompensa: {subject}
bounty crime || Alive if possible: {subject} || A ser posible con vida: {subject}
request - || Help sought: {subject} || Se pide ayuda: {subject}
request news || Has anyone news? {Subject} || ¿Alguien sabe algo? {Subject}
request - || A request: {subject} || Ruego: {subject}
request !news || Wanted: {subject} || Se necesita: {subject}
request - || Seeking {subject} || En busca de {subject}
request - || Urgent: {subject} || Urgente: {subject}
request - || In confidence: {subject} || Con reserva: {subject}
request - || A favour asked: {subject} || Se ruega un favor: {subject}
request - || Who can help? {Subject} || ¿Quién puede ayudar? {Subject}
request - || Pending matter: {subject} || Asunto pendiente: {subject}
odd - || By the way: {subject} || Por cierto: {subject}
odd - || Small ad: {subject} || Anuncio breve: {subject}
odd - || Scrawled: {subject} || Garabateado: {subject}
odd - || Not urgent: {subject} || Sin prisa: {subject}
odd - || For your amusement: {subject} || Para quien quiera: {subject}
odd - || Also: {subject} || Además: {subject}
odd - || Personal: {subject} || Particular: {subject}
odd - || Of no great weight: {subject} || Cosa de poca monta: {subject}
"""

DEADLINES = """
* - || Before the new moon. || Antes de la luna nueva.
* - || Before the next full moon. || Antes de la próxima luna llena.
* - || Within three days. || En un plazo de tres días.
* - || Within the week. || Antes de que acabe la semana.
* - || Within a month, not a day more. || En un mes, ni un día más.
* - || The offer stands while this paper stays on the nail. || La oferta vale mientras este papel siga en el clavo.
* - || First to come, first to be paid. || Quien llegue antes, cobra.
* - || No hurry, but not next year either. || Sin prisa, pero no para el año que viene.
* - || Tonight if possible. || A ser posible, esta misma noche.
* - || Before the first of the month. || Antes del día primero.
* - || Until the matter is settled. || Hasta que el asunto quede resuelto.
job - || Starts at dawn the day after tomorrow. || Se empieza pasado mañana al alba.
job - || Places are few and fill fast. || Hay pocas plazas y vuelan.
job - || No drink until the work is done. || Ni una gota hasta acabar.
job armed || Bring your own blade. || Cada cual con su arma.
job - || Half now, half after. || La mitad ahora y la mitad después.
bounty named || Alive; a dead one is worth nothing. || Con vida: en otro caso no se paga nada.
bounty - || Proof required before payment. || Se exigen pruebas antes de pagar.
bounty - || Before more harm is done. || Antes de que haya más daño.
bounty - || The sum falls by half after ten days. || Pasados diez días, la suma se reduce a la mitad.
bounty - || Two may share it; no quarrels over the split. || Pueden repartirlo dos, sin pleitos por las partes.
request - || Before it is too late. || Antes de que sea tarde.
request - || Tell no one. || Sin contárselo a nadie.
request - || While there is still hope. || Mientras quede esperanza.
request item || Returned whole, or not paid. || Entero o no se paga.
request feast || Before {feast}. || Antes de «{feast}».
job feast || Everything ready before {feast}. || Todo listo antes de «{feast}».
* market || By next market day. || Para el próximo día de mercado.
* snow || Before the first snow closes the ways. || Antes de que la primera nieve cierre los pasos.
* coast|port || Before the spring tides. || Antes de las mareas vivas.
* farm|plains || Before the sowing. || Antes de la siembra.
* war_now || Before the army moves. || Antes de que se mueva el ejército.
* walls || Ask before the gates close. || Pregunten antes de que cierren las puertas.
odd - || Whenever you like. || Cuando gusten.
odd - || Or never mind. || O déjenlo, da igual.
"""

TRUTHS = """
job paid || The pay is real but the last two who took the work were never paid, and they are still waiting nearby. || La paga existe, pero a los dos últimos que hicieron el trabajo no se la dieron, y siguen rondando por aquí.
job - || The work is a cover: what is wanted is a pair of strangers who can be blamed. || El trabajo es una tapadera: lo que se quiere son dos forasteros a quienes echar la culpa.
job - || It is more dangerous than it says, and the poster knows of the last accident. || Es más peligroso de lo que dice, y quien contrata sabe lo del último accidente.
job request - || Somebody else is paying whoever takes this to report every step. || Otra persona paga a quien acepte esto para que le cuente cada paso.
job request - || The poster does not have the money and hopes to find it before the work is done. || Quien ofrece el dinero no lo tiene y confía en reunirlo antes de que se acabe la tarea.
job request - || A rival is after the same thing and will not be gentle about it. || Hay un competidor detrás de lo mismo, y no tendrá miramientos.
job request paid || The reason given is false, but the errand itself is harmless and well paid. || El motivo que se da es falso, aunque el encargo es inofensivo y está bien pagado.
job request - || It is an old trap: the meeting place has been chosen for an ambush. || Es una trampa vieja: el lugar de la cita está elegido para una emboscada.
job request - || The poster is being forced to put this up and hopes someone will notice. || A quien firma le obligan a colgar esto y confía en que alguien se dé cuenta.
bounty crime || The one they look for is innocent, and the real culprit helped to pay the reward. || La persona buscada es inocente, y quien de verdad lo hizo ha ayudado a pagar la recompensa.
bounty crime || The crime happened, but in self-defence, and there is a witness who has been told to stay quiet. || El hecho ocurrió, pero fue en defensa propia, y hay un testigo al que han mandado callar.
bounty crime || The offender is hiding in the poster's own neighbourhood, fed by people who think well of <him|her>. || La persona buscada se esconde en el propio barrio, y la alimenta gente que la tiene en buena estima.
bounty crime || Whoever is wanted knows something about a person in power, and dead would suit that person better. || La persona buscada sabe algo de alguien poderoso, a quien le convendría más muerta.
bounty crime || The name on the paper is not the real one, and the real one is well known here. || El nombre del cartel no es el verdadero, y el verdadero es muy conocido aquí.
bounty paid || The reward will be paid to the first and disputed by the second, who has friends. || La recompensa se le pagará al primero y la discutirá el segundo, que tiene amigos.
bounty wild || The beast is only defending its young. They are a stone's throw from the path. || El animal solo defiende a sus crías, que están a un tiro de piedra del sendero.
bounty wild || It is not one animal but a pair, and killing one makes the other far worse. || No es un animal, sino una pareja, y matar a uno vuelve mucho peor al otro.
bounty wild || Somebody feeds it, to keep strangers away from what is buried there. || Alguien le da de comer para que nadie se acerque a lo que hay enterrado allí.
bounty - || The sum was agreed in anger, and the next morning the poster regrets it. || La suma se fijó en un arrebato, y a la mañana siguiente quien la ofrece ya se arrepiente.
request item || The thing asked for was stolen in the first place, and the true owner is looking too. || Lo que se pide fue robado desde el principio, y el verdadero dueño también lo está buscando.
request - || The patron is lying about who they are. || Quien encarga miente sobre quién es.
request - || What is asked for has already been found by another, who is waiting for the price to rise. || Ya lo ha encontrado otra persona, que espera a que suba el precio.
request - || The answer will ruin a good family, and the poster knows which one. || La respuesta hundirá a una buena familia, y quien pregunta sabe cuál.
request - || There is nothing to find: the whole matter was invented to draw somebody out of hiding. || No hay nada que encontrar: todo se ha inventado para hacer salir a alguien de su escondite.
request - || The poster will deny everything if the watch asks. || Quien lo firma lo negará todo si pregunta la guardia.
request - || A second notice with the opposite request was taken down the night before. || La víspera alguien arrancó otro cartel que pedía justo lo contrario.
request - || The clue everyone overlooks is at {spot}, where somebody drops something at dawn. || La pista que todos pasan por alto está en {spot}, donde alguien deja algo al amanecer.
job - || Whoever does it well will be offered something far less lawful afterwards. || A quien lo haga bien le ofrecerán después algo bastante menos legal.
job - || The job was offered to someone of the place first, who refused and will say why for a drink. || Antes se lo ofrecieron a alguien de aquí, que dijo que no y cuenta por qué a cambio de un trago.
odd - || It is exactly what it says, and the writer will talk for hours about anything else in town. || Es justo lo que parece, y quien lo escribe habla durante horas de cualquier otra cosa del lugar.
odd written || It is a code: the second word changes each week and someone copies it down. || Es una clave: la segunda palabra cambia cada semana y alguien la apunta.
odd - || The writer is in real trouble and could not think how else to ask. || Quien lo escribe está en un apuro serio y no ha sabido pedirlo de otra manera.
odd written || A child copied it from a real letter found by {spot}. || Lo copió una criatura de una carta auténtica que encontró junto a {spot}.
"""

# The truths of a notice that is a step of a faction's aim, and of one about a rumour
GOAL_TRUTHS = """
* - || Behind it is {fac}, with a plan to {goal}; this errand is one step towards it. || Detrás está la mano {de_fac}: la intención es {goal}, y este encargo es un paso para lograrlo.
* - || The money comes from {fac}. The aim is to {goal}, and whoever takes the work will not be told. || El dinero sale {de_fac}. Lo que se busca es {goal}, y a quien acepte no se lo dirán.
* - || The errand serves a plan of {fac} to {goal}, carried out by {method}. || El encargo sirve a un plan {de_fac} para {goal}, que se lleva a cabo {method}.
* - || Whoever does this helps {fac} to {goal}, and will be remembered by the other side. || Quien lo haga ayuda {a_fac} a {goal}, y el bando contrario no lo olvidará.
* - || It is a test: new hands are being tried out for {fac}, where the next thing on the list is to {goal}. || Es una prueba para elegir gente nueva al servicio {de_fac}, donde lo siguiente es {goal}.
* - || Part of what is learned goes straight to {fac}, for one purpose: to {goal}. || Parte de lo que se averigüe irá derecho {a_fac}, con un solo fin: {goal}.
"""

HOOK_TRUTHS = """
* - || This is about rumour {n}: whoever pays wants to hear it before anyone else does, and is not neutral. || Esto va del rumor {n}: quien paga quiere enterarse antes que nadie, y no es neutral.
* - || Read the truth of rumour {n} first: the poster has a stake in it and will buy silence as readily as news. || Lee antes la verdad del rumor {n}: quien firma tiene interés en el asunto y comprará tanto silencio como noticias.
* - || The money for rumour {n} comes from the side with most to hide; it wants to know who else is asking. || El dinero por el rumor {n} sale del lado que más tiene que ocultar: quiere saber quién más pregunta.
* - || Whoever answers about rumour {n} is followed afterwards to see who else they talk to. || A quien responda sobre el rumor {n} lo seguirán después para ver con quién más habla.
* - || The poster believes a false version of rumour {n} and will act on it unless someone brings the truth. || Quien lo cuelga se cree una versión falsa del rumor {n} y actuará conforme a ella si nadie le lleva la verdad.
"""

# The notice of a faction's errand and that of a rumour: body texts, not kinds
ERRAND = """
* - || Reliable people wanted for a small errand. It asks for good legs and a closed mouth. || Se busca gente de fiar para un pequeño encargo. Pide buenas piernas y boca cerrada.
* - || Someone without ties is sought to help with a matter that cannot wait. || Se busca a alguien sin ataduras que ayude en un asunto que no puede esperar.
* - || A few days of work, explained face to face and never in writing. || Unos días de trabajo, que se explican en persona y nunca por escrito.
* - || Wanted: people who can carry, watch and remember, and who do not gossip. || Se necesita gente que sepa cargar, vigilar y recordar, y que no sea chismosa.
* - || There is work for strangers who would like to make friends in {town}. || Hay trabajo para gente de fuera que quiera hacer amistades {en_town}.
* - || Help wanted to set right something that has been wrong too long. || Se pide ayuda para arreglar algo que lleva demasiado tiempo torcido.
* - || Somebody patient is wanted to watch a door near {spot} and write down who goes in. || Hace falta alguien con paciencia que vigile una puerta cerca de {spot} y apunte quién entra.
* - || A small chest must change hands near {spot} without anyone making a fuss. || Un cofre pequeño tiene que cambiar de manos cerca de {spot} sin que nadie arme ruido.
* - || Two or three with honest faces wanted to ask questions that residents cannot ask. || Se buscan dos o tres caras honradas que hagan las preguntas que nadie de aquí puede hacer.
* - || Good with words? There is a person to be persuaded, gently, before tomorrow. || ¿Buena labia? Hay que convencer a una persona, con suavidad, antes de mañana.
* - || Someone is wanted to stand as witness to a bargain and remember every word. || Se necesita quien sea testigo de un trato y recuerde cada palabra.
* - || Work that starts at {spot} after dark. It breaks no law that has been written down. || Trabajo que empieza en {spot} al oscurecer. No quebranta ninguna ley escrita.
* - || A new face is needed to sit at certain tables and listen. || Hace falta una cara nueva que se siente en ciertas mesas y escuche.
* - || Wanted for a short while: somebody who can read a map and forget it afterwards. || Se busca por poco tiempo a alguien que sepa leer un mapa y olvidarlo después.
"""

ASKING = """
* - || You will have heard what people say: "{rumour}". Paid for facts, not for more talk. || Habrán oído lo que se cuenta: «{rumour}». Se paga por hechos, no por más habladurías.
* - || About this talk: "{rumour}". Whoever can prove it true or false will be paid. || Sobre estas voces: «{rumour}». Se paga a quien demuestre que son ciertas o falsas.
* - || Word goes round: "{rumour}". Someone with open ears is wanted to get to the bottom of it. || Corre la voz: «{rumour}». Se busca a alguien de buen oído que llegue al fondo.
* - || It is being said: "{rumour}". Anyone who knows where that began, come forward. || Se anda diciendo: «{rumour}». Quien sepa de dónde salió, que se presente.
* - || I will not sleep until I know the truth of this: "{rumour}". || No habrá descanso en esta casa hasta saber qué hay de cierto en esto: «{rumour}».
* - || Heard at {spot} and everywhere since: "{rumour}". First-hand accounts wanted. || Se oyó en {spot} y ya está en todas partes: «{rumour}». Se piden relatos de primera mano.
* - || "{rumour}". So they say. Who saw it with their own eyes? || «{rumour}». Eso dicen. ¿Quién lo ha visto con sus propios ojos?
* - || Money for whoever can tell me more than this: "{rumour}". || Hay dinero para quien sepa contar algo más que esto: «{rumour}».
* - || Before anyone is blamed, somebody should look into this: "{rumour}". || Antes de culpar a nadie, alguien debería averiguarlo: «{rumour}».
* - || To those who repeat it: "{rumour}". Bring proof or hold your tongues. || A quienes lo repiten: «{rumour}». Traigan pruebas o cállense.
"""

# Short subjects of the two notices above
ERRAND_SUBJECTS = """
* - || a discreet errand || un encargo discreto
* - || a matter between friends || un asunto entre amigos
* - || work for quiet people || trabajo para gente callada
* - || a few days' work || unos días de trabajo
* - || an unusual task || una tarea poco corriente
* - || a new face || una cara nueva
"""

ASKING_SUBJECTS = """
* - || what people are saying || lo que anda diciendo la gente
* - || a certain rumour || cierto rumor
* - || the talk of the town || la comidilla del lugar
* - || a story going round || una historia que corre
* - || an awkward whisper || un cuchicheo incómodo
* - || the truth of a tale || la verdad de un cuento
"""

# Where the board hangs: the conditions decide which places there are
PLACES = """
* worship || on the temple door || en la puerta del templo
* tavern || by the door of {tavern} || junto a la puerta {de_tavern}
* market || on the post in the market || en el poste del mercado
* !noenf urban|fort|town_watch || on the wall of the guardhouse || en la pared del cuerpo de guardia
* walls || beside the main gate || junto a la puerta principal
* port|harbour || on a board at the quay || en una tabla del muelle
* post|crossroads || in the common room of the post || en la sala común de la posta
* fort || in the main yard, under the sergeant's eye || en el patio principal, a la vista del sargento
* village || on a plank nailed by the well || en una tabla clavada junto al pozo
* - || on a board in the open street || en un tablón en plena calle
"""

# Where one asks, for the closings
APPLY = """
* - || the house by the well || la casa junto al pozo
* - || the sign of the blue shutter || la casa del postigo azul
* - || the last door before the fields || la última puerta antes de los campos
* urban || the second floor over the chandler's || el piso de encima de la cerería
* urban || the yard behind the dyers || el patio de detrás de los tintoreros
* market || the corner stall with the striped cloth || el puesto de la esquina, el del toldo a rayas
* walls || the little room by the gate || el cuartillo de la puerta
* port|harbour || the loft above the net store || el altillo de las redes
* worship || the bench outside the temple || el banco de la entrada del templo
* - || the common oven || el horno común
"""

WATER_SPOTS = """
* - || the washing steps || los lavaderos
* coast || the end of the breakwater || la punta del espigón
* - || the last mooring post || el último amarradero
* - || the old landing stage || el viejo atracadero
* - || the shallows past the last house || los bajíos tras la última casa
""".strip()

SPOTS = """
* - || the old boundary stone || el viejo mojón
* - || the burnt barn || el granero quemado
* - || the three crosses of the track || las tres cruces del camino
* - || the dry ditch || la acequia seca
* - || the leaning oak || la encina torcida
* - || the abandoned kiln || el horno abandonado
* water|river || the ford || el vado
* water|river || the rotten jetty || el embarcadero podrido
* coast || the black rocks || las rocas negras
* coast || the wreck on the sand || el pecio de la playa
* forest || the hollow beech || el haya hueca
* forest || the charcoal burners' clearing || el claro de los carboneros
* mountain || the goat path || la senda de las cabras
* mountain || the split crag || el peñasco partido
* mine || the closed shaft || el pozo cegado
* desert || the white dune || la duna blanca
* desert || the broken cistern || el aljibe roto
* swamp || the sunken causeway || la calzada hundida
* tundra|cold || the frozen pool || la charca helada
* underground || the drip cavern || la cueva de las goteras
* urban || the alley of the tanners || el callejón de los curtidores
* urban || the dry fountain || la fuente sin agua
* walls || the postern gate || el portillo
* farm|village || the threshing floor || la era
"""

ITEMS = """
* - || a brass seal || un sello de latón
* - || a silver ring with a green stone || un anillo de plata con una piedra verde
* - || a bundle of letters || un atado de cartas
* - || a carved wooden box || una caja de madera tallada
* - || a blue cloak || una capa azul
* - || a ledger with a broken clasp || un libro de cuentas con el broche roto
* - || a set of fine chisels || un juego de cinceles finos
* - || a child's tin drum || un tambor de juguete
* - || an iron key as long as a hand || una llave de hierro larga como una mano
* - || a painted portrait || un retrato pintado
* - || a copper kettle || una olla de cobre
* - || a walking staff with a bone handle || un bastón con puño de hueso
* - || a string of amber beads || un collar de cuentas de ámbar
* - || a fiddle without strings || un violín sin cuerdas
* mine || a miner's lamp || un candil de minero
* coast|port || a ship's glass || un catalejo de barco
* worship || a small reliquary || un relicario pequeño
* war_now|fort || an old soldier's medal || una medalla de soldado
"""

ANIMALS = """
* - || rats || ratas
* - || a nest of wasps || un nido de avispas
* - || a stoat || una comadreja
* - || an owl || una lechuza
* - || bats || murciélagos
* wet|swamp|river || snakes || culebras
"""

BEASTS = """
* forest|mountain|plains|cold|grass || a lone wolf || un lobo solitario
* forest || a great boar || un jabalí enorme
* forest|mountain || an old bear || un oso viejo
* mountain || a lynx || un lince
* mountain || a crag eagle || un águila de los riscos
* plains|grass|village|farm || a pack of wild dogs || una jauría de perros asilvestrados
* desert || a lean hyena || una hiena flaca
* desert || a great sand viper || una gran víbora del desierto
* swamp || a marsh cat || un gato de ciénaga
* tundra|cold || a white bear || un oso blanco
* underground || a blind lizard as big as a calf || un lagarto ciego como un ternero
* - || a rabid dog || un perro rabioso
"""

RAIDERS = """
* - || a cunning fox || un zorro muy astuto
* - || a stoat with no shame || una comadreja sin vergüenza
* - || a one-eared stray dog || un perro vagabundo de una sola oreja
* forest || a wildcat || un gato montés
* forest|mountain || a greedy marten || una garduña glotona
* plains|farm|grass || a badger || un tejón
* desert || a jackal || un chacal
* coast|river|water || a thieving otter || una nutria ladrona
* cold|tundra || a white fox || un zorro blanco
"""

WATER_BEASTS = """
* - || a monstrous eel || una anguila monstruosa
* river|water || a pike as long as a man || un lucio tan largo como un hombre
* river|swamp || a snapping turtle like a cartwheel || una tortuga mordedora como una rueda de carro
* coast || a bull seal || un lobo marino
* coast || a shark || un tiburón
* swamp|wet || a water snake thick as a thigh || una culebra de agua gruesa como un muslo
"""

DISHES = """
* - || quail eggs || huevos de codorniz
* - || wild honey || miel silvestre
* forest || grey morels || colmenillas
* forest || fresh venison || carne fresca de venado
* mountain || snow trout || truchas de montaña
* mountain || mountain thyme || tomillo de monte
* river|water || river crayfish || cangrejos de río
* coast || live lobsters || langostas vivas
* coast || sea urchins || erizos de mar
* desert || desert truffles || trufas del desierto
* swamp || frog legs || ancas de rana
* cold|tundra || cloudberries || moras árticas
* plains|farm || white asparagus || espárragos blancos
* trade|post || real saffron || azafrán auténtico
* valley || late figs || higos tardíos
"""

KIN = """
* - || a brother || un hermano
* - || a daughter || una hija
* - || a son || un hijo
* - || a sister || una hermana
* - || a grandfather || un abuelo
* - || a cousin || una prima
* - || an apprentice || un aprendiz
"""

MARKS = """
* - || a scar through one eyebrow || una cicatriz en una ceja
* - || a missing front tooth || un diente delantero de menos
* - || a limp in the left leg || una cojera de la pierna izquierda
* - || hair turned white too early || canas antes de tiempo
* - || a burn on the back of the hand || una quemadura en el dorso de la mano
* - || a very soft voice || una voz muy suave
* - || one eye of each colour || un ojo de cada color
* - || a habit of whistling || la costumbre de silbar
* - || a red scarf never taken off || un pañuelo rojo que no se quita
* - || ink-stained fingers || dedos manchados de tinta
"""

ALIASES = """
* - || the Heron || la Garza
* - || Quickfingers || Dedos Largos
* - || the Whisper || el Susurro
* - || Half-Moon || Media Luna
* - || the Cooper || el Tonelero
* - || Nettle || Ortiga
* - || the Lamb || el Cordero
* - || Smoke || Humo
* - || Three Coats || Tres Capas
* - || the Magpie || la Urraca
* - || Cold Soup || Sopa Fría
* - || the Deacon || el Sacristán
"""

IN_KIND = """
* - || a week of suppers || una semana de cenas
* - || a basket of eggs and our thanks || una cesta de huevos y las gracias
* - || bed and board for a month || cama y mesa durante un mes
* - || a round of cheese || un queso entero
* - || a pair of hand-knit socks || un par de calcetines de punto
* - || a jar of preserves || un tarro de conserva
* child || three marbles and a whistle || tres canicas y un silbato
* - || eternal gratitude || gratitud eterna
"""
