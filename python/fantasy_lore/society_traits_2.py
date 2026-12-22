"""The traits of content version 2: what you notice when you meet somebody (see ``society_traits``).

One option a line, English and Spanish apart by `` || ``, written like those of version 1: a verb
phrase in the third person read after the name, with ``{he|she}`` marks for the gender of the
person. They say nothing about age, family, wealth, the place or the settlement, nothing that
reads or writes (a person may be one who never learned to) and nothing a ruler nobody sees could
not do. ``society_traits`` appends them with ``added_pairs``; the tests of
``tests/test_society_more.py`` hold them to these rules.
"""

GENERAL = """
# speech and voice
speaks so quietly that people lean in without noticing || habla tan bajo que los demás se inclinan sin darse cuenta
repeats the last word of every sentence under {his|her} breath || repite entre dientes la última palabra de cada frase
swears by a different small god each day || jura cada día por un diosecillo distinto
never raises {his|her} voice and is obeyed all the same || nunca alza la voz y aun así se le obedece
whispers the end of every joke || susurra el final de cada chiste
clears {his|her} throat before every truth and every lie alike || se aclara la garganta antes de cada verdad y de cada mentira por igual
asks "and then?" after anything anyone says || pregunta «¿y luego?» después de todo lo que se le dice
says "as I always say" before things {he|she} has never said || dice «como siempre digo» antes de cosas que no ha dicho jamás
answers a question with the same question, only slower || contesta a una pregunta con la misma pregunta, pero más despacio
talks to {his|her} own hands when stuck for a word || habla a sus propias manos cuando no encuentra una palabra
numbers whatever {he|she} says ("first", "second") and almost never gets past third || numera lo que dice («primero», «segundo») y casi nunca pasa del tercero
ends every statement on a rising note, as if asking leave to be right || termina cada frase subiendo el tono, como pidiendo permiso para tener razón
cannot say a plain no and uses six words instead || no sabe decir un «no» a secas y usa seis palabras en su lugar
mutters a number whenever somebody lies, and nobody knows what it counts || murmura un número cada vez que alguien miente, y nadie sabe qué cuenta
makes the same small joke about the weather to everyone || hace el mismo chiste sobre el tiempo a todo el mundo
pronounces every name in full, however long it is || pronuncia cada nombre entero, por largo que sea
tells a story in the wrong order and swears it is the right one || cuenta las historias en el orden equivocado y jura que es el bueno
speaks in proverbs when worried and in riddles when happy || habla en refranes cuando se preocupa y en acertijos cuando se alegra
keeps a straight face through the funniest tales and laughs alone later || mantiene la cara seria en las historias más graciosas y se ríe a solas más tarde
calls everyone neighbour, and more coldly the less {he|she} likes them || llama «vecino» a todo el mundo, y con más frialdad cuanto menos le cae bien
breaks into song in a language nobody here speaks when startled || rompe a cantar en una lengua que nadie aquí habla cuando se asusta
stops in the middle of a sentence to listen to something nobody else hears || se interrumpe a media frase como si escuchara algo que nadie más oye
says thank you to doors, tools and horses || da las gracias a las puertas, a las herramientas y a los caballos
hisses between words when angry, very softly || sisea entre palabra y palabra cuando se enfada, muy bajito
answers to {his|her} name only on the second call || solo responde a su nombre a la segunda llamada
gives advice nobody asked for, always right and always late || da consejos que nadie ha pedido, siempre acertados y siempre tarde
laughs at {his|her} own jokes first and loudest || se ríe de sus propios chistes primero y más fuerte
lowers {his|her} eyes at a compliment and straightens up at an insult || baja la vista ante un elogio y se yergue ante un insulto
says "mark my words" and then forgets what the words were || dice «acuérdate de lo que te digo» y luego olvida qué había dicho
speaks to strangers as to old friends and to old friends as to strangers || habla a los desconocidos como a viejos amigos y a los viejos amigos como a desconocidos
never swears and invents astonishing replacements || no maldice nunca e inventa sustitutos asombrosos
opens every tale with "I was not there, but" || abre todo relato con «yo no estaba, pero»
counts silently to three before answering anything || cuenta en silencio hasta tres antes de contestar a cualquier cosa
hums a tune that changes with the mood, so everyone knows when to keep away || tararea una melodía que cambia según el humor, y todos saben cuándo conviene apartarse
recites the same few lines of an old ballad whenever somebody mentions rain || recita los mismos versos de una balada antigua cada vez que alguien menciona la lluvia
repeats a warning three times and is hurt when it is ignored || repite una advertencia tres veces y se ofende si no le hacen caso
says "in my day" about things that happened last spring || dice «en mis tiempos» de cosas que pasaron la primavera pasada
praises everything so warmly that the praise is worth nothing || elogia todo con tanto calor que el elogio no vale nada
speaks very slowly to those {he|she} does not trust and very fast to those {he|she} does || habla muy despacio a quien no le inspira confianza y muy deprisa a quien sí
cuts a story short the moment it becomes interesting || corta una historia justo cuando se pone interesante
gives each of {his|her} opinions a firm price, "worth two coppers" or "worth nothing" || tasa sus opiniones con aplomo, «valen dos monedas» o «no valen nada»
laughs through the nose and apologises every time || se ríe por la nariz y pide perdón cada vez
sighs before every request, then grants it || suspira antes de cada petición y luego la concede
asks the name of everything in the room and remembers none of them || pregunta el nombre de todo lo que hay en la sala y no recuerda ninguno
says "I told you so" in a sweet voice, which is worse || dice «ya te lo dije» con voz dulce, que es peor
speaks of those who are gone as if they were in the next room || habla de quienes ya no están como si se hallaran en la habitación de al lado
turns every complaint into a question about the one who made it || convierte cada queja en una pregunta para quien la hace
repeats back what was said, a little improved || repite lo que le dicen, un poco mejorado
sings the answer instead of saying it, when it is a good one || canta la respuesta en lugar de decirla, si es buena
# hands, gestures and tics
drums {his|her} fingers in a pattern that changes when something is wrong || tamborilea con los dedos un ritmo que cambia cuando algo va mal
rolls a coin across the knuckles without ever dropping it || hace rodar una moneda por los nudillos sin dejarla caer nunca
scratches behind one ear before saying a number || se rasca detrás de una oreja antes de decir una cifra
folds and unfolds the same square of cloth while others talk || dobla y desdobla el mismo cuadrado de tela mientras los demás hablan
cannot keep still and is forever straightening something || no puede estarse quieto y siempre anda enderezando algo
presses {his|her} thumbs together when {he|she} disagrees, harder the more {he|she} does || junta los pulgares cuando discrepa, con más fuerza cuanto más discrepa
touches the doorframe on the way in and again on the way out || toca el marco de la puerta al entrar y otra vez al salir
twists a ring that is far too large round and round || hace girar sin parar un anillo que le queda enorme
tugs at an eyebrow when somebody lies || se tira de una ceja cuando alguien miente
rubs {his|her} palms together before touching anything new || se frota las palmas antes de tocar nada nuevo
shakes hands with both hands and does not let go quickly || da la mano con las dos manos y tarda en soltar
bites {his|her} thumbnail and then hides the hand || se muerde la uña del pulgar y luego esconde la mano
points with the chin and never with a finger || señala con la barbilla y nunca con el dedo
flicks crumbs off the table that are not there || se sacude de la mesa migas que no existen
leans on whatever is nearest, a wall, a post or a stranger || se apoya en lo que tenga más cerca, una pared, un poste o un desconocido
spins a knife on the table and catches it by the handle || hace girar un cuchillo sobre la mesa y lo atrapa por el mango
cracks walnuts in one hand and offers the halves around || parte nueces en una mano y reparte las mitades
keeps one hand in a pocket and the other always busy || guarda una mano en el bolsillo y tiene la otra siempre ocupada
draws a small mark in the air with one finger and denies it || traza una marquita en el aire con el dedo y lo niega
blows on {his|her} fingers whether they are cold or not || se sopla los dedos haga frío o no
waves away smoke that is not there || espanta con la mano un humo que no hay
adjusts a cap that is already straight || se recoloca una gorra que ya estaba derecha
pulls at the hem of a sleeve until it frays || tira del puño de la manga hasta deshilacharlo
rubs the back of {his|her} neck whenever a price is mentioned || se frota la nuca cada vez que se habla de un precio
claps once, sharply, to end any conversation {he|she} has had enough of || da una palmada seca para dar por terminada cualquier conversación que ya le cansa
knocks on wood and on the heads of those who laugh at it || toca madera y da un golpecito en la cabeza de quien se ríe de ello
straightens the pictures on other people's walls || endereza los cuadros de las paredes ajenas
holds a cup with both hands, even when it is empty || sostiene la taza con las dos manos, incluso vacía
crosses {his|her} arms and then, noticing, folds them behind the back instead || cruza los brazos y, al darse cuenta, los pone a la espalda
tilts {his|her} head like a bird when puzzled || ladea la cabeza como un pájaro cuando algo le desconcierta
walks with the hands clasped behind, as if inspecting everything || anda con las manos a la espalda, como pasando revista a todo
keeps a pebble in a pocket and turns it over during talks || lleva un guijarro en el bolsillo y le da vueltas durante las conversaciones
raises one finger before speaking and forgets what for || levanta un dedo antes de hablar y olvida para qué
shuffles a worn deck of painted cards without ever dealing || baraja una y otra vez unos naipes pintados ya gastados, sin repartir nunca
whittles a small figure out of a twig at every meeting || talla una figurita en una ramita en cada reunión
plucks at the sleeves of passers-by to be noticed, though everyone has noticed already || tira de la manga de quien pasa para que le hagan caso, aunque todos ya se lo hacen
smooths {his|her} hair with spit before greeting anyone important || se alisa el pelo con saliva antes de saludar a alguien importante
keeps a hand over the chest whenever {he|she} says something sincere || se pone la mano en el pecho cada vez que dice algo sincero
sits on {his|her} hands to stop them from fidgeting || se sienta sobre las manos para que dejen de moverse
holds the door for everyone, then complains about the draught || sujeta la puerta a todo el mundo y luego se queja de la corriente
shakes out a cloth before using it, always three times || sacude cualquier paño antes de usarlo, siempre tres veces
winds a tiny clockwork toy while thinking, and it never works || da cuerda a un juguete diminuto mientras piensa, y nunca funciona
wipes {his|her} hands on the chest of {his|her} coat as if they were still wet || se limpia las manos en el pecho del abrigo como si las tuviera aún mojadas
counts on {his|her} fingers in a language of {his|her} own || cuenta con los dedos en un idioma propio
# food, drink and the table
salts every dish before tasting it, and the ones nobody else touches too || sala cada plato antes de probarlo, y también los que nadie más toca
carries a small cheese wrapped in cloth and cuts a slice for anyone who stops || lleva un queso pequeño envuelto en un paño y corta una porción a quien se detiene
will not eat anything that is not hot, and complains of the cold || no come nada que no esté caliente y se queja del frío de todo
drinks {his|her} soup from the bowl with both hands, as if somebody might take it away || bebe la sopa del cuenco con las dos manos, como si fueran a quitársela
saves the best bite for last and guards it with {his|her} arm || deja el mejor bocado para el final y lo guarda con el brazo
asks what is in every dish and then eats it regardless || pregunta qué lleva cada plato y se lo come igual
pours the first drop of every cup onto the ground || vierte al suelo la primera gota de cada copa
puts honey in everything, even the wine || le echa miel a todo, hasta al vino
never eats before somebody else has started || no empieza a comer hasta que alguien más ha empezado
picks the nuts out of every loaf and lines them up || saca las nueces de cada hogaza y las alinea
collects crusts for the birds and names the regulars || guarda cortezas para los pájaros y conoce a los asiduos por su nombre
sniffs the bread before breaking it, as if it might have news || huele el pan antes de partirlo, como si pudiera traer noticias
eats very slowly and watches everyone else finish || come muy despacio y mira cómo terminan los demás
refuses salt at another's table out of what {he|she} calls manners || rechaza la sal en mesa ajena por lo que llama buenos modales
dips every food into vinegar, sweets included || moja toda comida en vinagre, también los dulces
carries a flask of something strong and has never been seen to open it || lleva un frasco de algo fuerte y nadie lo ha visto abrir
sets two cups on the table when only one guest is expected || pone dos tazas en la mesa cuando solo se espera a un invitado
measures out every drink with a thimble and a frown || mide cada bebida con un dedal y el ceño fruncido
eats apples whole, core, seeds and all || se come las manzanas enteras, con corazón y pepitas
cooks too much and presses the rest on whoever is near || cocina de más y le planta el resto a quien tiene cerca
praises a meal by what it was not, "not too salty, not too tough" || elogia una comida por lo que no fue, «no está salada, no está dura»
breaks off a piece of every loaf to taste before it is sold || parte un trozo de cada hogaza para probarla antes de que se venda
keeps a jar of pickled onions and offers them as a mark of friendship || guarda un tarro de cebollas en vinagre y las ofrece como muestra de amistad
tastes the water of every well and gives it a rating || prueba el agua de cada pozo y le pone nota
cannot abide the smell of fish and speaks of it constantly || no soporta el olor a pescado y habla de él sin parar
leaves the last mouthful on the plate, for luck or for pride || deja el último bocado en el plato, por suerte o por orgullo
mixes two drinks nobody else would mix and swears by the result || mezcla dos bebidas que nadie mezclaría y jura por el resultado
keeps a dried sausage in a coat pocket for emergencies || guarda un embutido seco en el bolsillo del abrigo para las emergencias
turns down the first plate and eats three more || rechaza el primer plato y se come otros tres
warms {his|her} hands round the cup and will not drink until they are warm || calienta las manos en la taza y no bebe hasta que están calientes
tells the whole history of a cheese before cutting it || cuenta la historia entera de un queso antes de cortarlo
stirs everything clockwise and stops others who stir the other way || remueve todo en un sentido y detiene a quien remueve en el otro
offers a toast to things nobody else would think of toasting, such as the roof || brinda por cosas por las que nadie brindaría, como el tejado
wraps leftovers in leaves and hands them out at the door || envuelve las sobras en hojas y las reparte en la puerta
picks at a meal while talking so that the plate never empties || picotea mientras habla y el plato no se vacía nunca
sucks on a lemon rind at serious meetings || chupa una corteza de limón en las reuniones serias
# clothes and looks
wears a scarf in every season and pulls it over the chin when spoken to || lleva bufanda en cualquier estación y se la sube hasta la barbilla cuando le hablan
keeps a pin through the lapel of every coat {he|she} owns || lleva un alfiler clavado en la solapa de cada abrigo que tiene
always has one sleeve rolled and the other not || siempre lleva una manga remangada y la otra no
wears a hat with a feather that grows a little each year || usa un sombrero con una pluma que crece un poco cada año
mends every tear with a thread of a different colour, on purpose || remienda cada rotura con un hilo de distinto color, a propósito
polishes {his|her} buckles until they shine like small suns || pule las hebillas hasta que brillan como soles diminutos
wears a heavy cloak in the hottest weeks || se pone una capa pesada en las semanas más calurosas
keeps {his|her} boots spotless and the rest of the clothes a ruin || tiene las botas impecables y el resto de la ropa hecha una ruina
braids a lock of hair in front and lets it hang like a mark || trenza un mechón por delante y lo deja caer como una señal
shaves only half the face on days when something is expected || se afeita solo la mitad de la cara los días en que espera algo
dresses every day in the best blue, the one others keep for feasts || viste cada día su mejor azul, el que otros guardan para las fiestas
is always a little overdressed for the occasion || va siempre algo demasiado arreglado para la ocasión
turns up in the same old coat to every occasion, and is proud of it || se presenta con el mismo abrigo viejo a cualquier ocasión, y presume de ello
ties the belt twice and still seems about to lose the trousers || se ata el cinturón dos veces y aun así parece que va a perder los pantalones
carries a big oilcloth cape on cloudless days || lleva una capa grande de tela encerada en los días sin nubes
wears gloves to handle money, never to handle food || usa guantes para tocar el dinero y nunca para tocar la comida
keeps a handkerchief in the cuff and never uses it || guarda un pañuelo en el puño y nunca lo usa
smells of lavender so strongly that one knows the arrival before the person || huele tanto a espliego que se nota su llegada antes que a la persona
has a gold tooth that flashes whenever {he|she} lies || tiene un diente de oro que destella cuando miente
wears a bracelet of knotted cord and counts the knots when nervous || lleva una pulsera de cordel anudado y cuenta los nudos cuando le entran los nervios
turns the collar up, even indoors || se sube el cuello de la ropa, incluso dentro de casa
paints one fingernail a different colour from the rest || se pinta una uña de distinto color que las demás
never takes off a heavy old cap, not even at table || nunca se quita una gorra vieja y pesada, ni siquiera a la mesa
wears a mismatched pair of earrings, and says the missing ones are coming || lleva dos pendientes desparejados y dice que los que faltan están al llegar
goes barefoot indoors in every weather || anda {descalzo|descalza} dentro de casa haga el tiempo que haga
has the long, lovely hands of somebody who has never worked, and has || tiene las manos largas y finas de quien nunca ha trabajado, y ha trabajado siempre
keeps a bright feather tucked in a hatband to mark the days it went well || lleva una pluma de colores en la cinta del sombrero para marcar los días que salieron bien
carries so many keys that the clink announces every step || carga tantas llaves que el tintineo anuncia cada paso
wears an old soldier's coat that is not {his|her} own || viste el abrigo de un viejo soldado que no es suyo
has the dark circles of someone who sleeps by day, and denies it || tiene las ojeras de quien duerme de día, y lo niega
looks permanently surprised, which is useful in a negotiation || tiene cara de sorpresa permanente, lo que resulta útil en una negociación
is tall and stoops as if apologising for it || es {alto|alta} y se encorva como pidiendo perdón por ello
cuts {his|her} own hair and shows the result with defiance || se corta el pelo sin ayuda y enseña el resultado con desafío
wears a different hat for each mood and has been seen with four in an afternoon || tiene un sombrero para cada humor y se le ha visto con cuatro en una tarde
has one eye slightly larger than the other and uses it to look hard || tiene un ojo algo mayor que el otro y lo usa para mirar fijamente
never dyes anything and wears the colours of the undyed wool || nunca tiñe nada y viste los tonos de la lana sin teñir
smells faintly of tar and of something sweet || huele levemente a brea y a algo dulce
has a tattoo of a small bird on the wrist and covers it with a cuff || tiene un pajarito tatuado en la muñeca y lo tapa con el puño
carries a little sundial and consults it indoors, at night || lleva un relojito de sol y lo consulta dentro de casa, de noche
wears wooden shoes that announce {him|her} from the next street || calza zuecos de madera que {lo|la} anuncian desde la calle de al lado
# animals and the open air
keeps a caged cricket and talks to it about the weather || tiene un grillo enjaulado y le habla del tiempo
walks with a crow that follows three paces behind || anda con un cuervo que {lo|la} sigue tres pasos detrás
whistles at birds and is answered, to everyone's embarrassment || silba a los pájaros y estos le contestan, para vergüenza de todos
will not step on a snail and moves it to the verge by hand || no pisa un caracol y lo aparta al borde con la mano
rubs the nose of every horse as if greeting an old acquaintance || acaricia el morro de cada caballo como quien saluda a un conocido
carries seeds in a pocket and drops them wherever the ground looks bare || lleva semillas en el bolsillo y las deja caer donde la tierra parece pelada
names every tree on the road and greets it in passing || pone nombre a cada árbol del camino y lo saluda al pasar
draws stray cats that nobody can explain || atrae a gatos callejeros que nadie sabe explicar
keeps a lamb that has outgrown the name it was given || cría un cordero que ya ha crecido más que su nombre
sniffs the wind before every journey and cancels one in three || olfatea el viento antes de cada viaje y suspende uno de cada tres
cannot abide wasps and fights them with a wet cloth || no soporta las avispas y las combate con un paño mojado
talks to bees before telling anyone news || cuenta las novedades a las abejas antes que a nadie
picks up every feather found on the ground and keeps the best || recoge cada pluma que ve en el suelo y se queda con las mejores
walks around puddles with great ceremony || rodea los charcos con gran ceremonia
looks up at every sound of wings || levanta la vista ante cualquier ruido de alas
wades into every stream just to feel how cold it is || se mete en cada arroyo solo para notar lo fría que está el agua
is ashamed of a fear of mice and hides it badly || se avergüenza de su miedo a los ratones y lo disimula mal
keeps goats and prefers their company to most people's || cría cabras y prefiere su compañía a la de la mayoría de la gente
watches the clouds and mutters a forecast no one asked for || vigila las nubes y murmura un pronóstico que nadie ha pedido
dries flowers between leaves and gives them away without a word || seca flores entre hojas y las regala sin decir nada
strokes every dog twice, once for the dog and once for luck || acaricia dos veces a cada perro, una por el perro y otra por la suerte
whittles whistles for stray dogs and has no idea why || talla silbatos para los perros callejeros y no sabe por qué
has the habit of stopping to smell the earth after rain || tiene la costumbre de detenerse a oler la tierra después de la lluvia
leaves out a saucer of milk each dusk, "for the neighbours" || deja un platillo de leche cada anochecer, «para los vecinos»
knows the call of every bird and imitates the worst ones || conoce el canto de cada ave e imita sobre todo a las peores
refuses to squash a spider in the house and carries it outside with an apology || se niega a aplastar una araña en casa y la saca fuera pidiéndole perdón
sleeps outdoors on warm nights and says the roof is for the rain || duerme al aire libre las noches cálidas y dice que el techo es para la lluvia
rides with the bridle slack and the reins forgotten || cabalga con la brida floja y las riendas olvidadas
cuts a stick at every crossroads and never uses it || corta una vara en cada cruce de caminos y nunca la usa
is always found where the grass is tallest, as if hiding from a battle || se encuentra siempre donde más alta está la hierba, como si se escondiera de una batalla
# luck, omens and small devotions
spits over the left shoulder after every mention of misfortune || escupe por encima del hombro izquierdo cada vez que se habla de desgracias
never begins anything on a day with a number {he|she} dislikes || no empieza nada en un día cuyo número no le gusta
will not cross a threshold with the left foot first || no cruza ningún umbral con el pie izquierdo por delante
turns over every coin found on the ground to see whose face it shows || da la vuelta a cada moneda que encuentra en el suelo para ver qué cara trae
keeps a bit of bread in a pocket against bad luck, and replaces it weekly || lleva un trozo de pan en el bolsillo contra el mal fario y lo cambia cada semana
touches an iron nail whenever somebody speaks of a hope || toca un clavo de hierro cada vez que alguien habla de una esperanza
bows to the first star of the evening, whatever company {he|she} is in || saluda con una reverencia a la primera estrella de la noche, en la compañía que sea
whispers a few words to every new loaf, cask and cart || susurra unas palabras a cada hogaza, barril o carro nuevos
believes a dropped knife means a visitor and sets another place || cree que un cuchillo caído anuncia visita y pone otro cubierto
never lets a candle be lit from another candle || no deja que se encienda una vela con otra vela
refuses to be counted, and slips away when people line up || se niega a que {lo|la} cuenten y se escabulle cuando la gente se pone en fila
nods three times to a magpie and ignores a single one || saluda con tres cabezadas a las urracas y no hace caso a una sola
keeps a small stone that "knows when it will rain" and consults it solemnly || guarda una piedrecita que «sabe cuándo va a llover» y la consulta con solemnidad
walks round a stone on the road rather than step over it || rodea una piedra del camino antes que pasar por encima
always sets a spare place for "whoever turns up" || pone siempre un cubierto de más para «quien llegue»
lights a candle for any bad news, however small || enciende una vela por cualquier mala noticia, por pequeña que sea
whispers to the first snow, the first fruit and the first guest of each year || susurra a la primera nieve, a la primera fruta y al primer invitado de cada año
turns the pillow at midnight to turn the night || da la vuelta a la almohada a medianoche para dar la vuelta a la noche
leaves a door a hand's width ajar for the luck to come in || deja la puerta entornada un palmo para que entre la suerte
never says the name of a certain month aloud || nunca pronuncia en voz alta el nombre de cierto mes
wears one red thread knotted somewhere on every garment || lleva un hilo rojo anudado en alguna parte de cada prenda
believes the third attempt is always the lucky one and lets the first two fail on purpose || cree que el tercer intento es siempre el afortunado y deja fallar a propósito los dos primeros
does not set a hat on a bed or a loaf upside down || no pone un sombrero sobre una cama ni una hogaza boca abajo
makes a wish at every bridge and a different one at every gate || pide un deseo en cada puente y otro distinto en cada puerta
asks the way of the weather before every trip, aloud || pregunta al tiempo por el camino antes de cada viaje, en voz alta
knows a charm against hiccups and another against hiccups caused by the first || conoce un conjuro contra el hipo y otro contra el hipo que provoca el primero
prays quickly, quietly and always facing the same corner || reza deprisa, en voz baja y siempre mirando hacia el mismo rincón
sprinkles salt on the threshold at the turn of each season || esparce sal en el umbral al cambiar cada estación
dreams of the same place every night and is polite about it by day || sueña cada noche con el mismo lugar y por el día no dice palabra de ello
claims to be able to tell the day's fortune from the first thing seen at dawn || asegura que adivina la suerte del día por lo primero que ve al alba
# tools and the habits of work
tests every tool by dropping it on the floor first || prueba cada herramienta dejándola caer al suelo primero
keeps one favourite hammer and gives it a pet name || tiene un martillo favorito y le ha puesto un apodo cariñoso
lays out tools on a cloth in a fixed order and notices if one is touched || extiende las herramientas sobre un paño en un orden fijo y nota si alguien toca una
hums to every job as if coaxing it || tararea a cada trabajo como si lo estuviera engatusando
measures everything with the span of a hand and trusts nothing else || lo mide todo a palmos y no se fía de nada más
leaves a job one stroke short of finished and will not say why || deja cada trabajo a un golpe de estar terminado y no dice por qué
sweeps the floor before leaving a place that is not {his|her} own || barre el suelo antes de irse de un lugar que no es suyo
lends a tool and goes to fetch it back within the hour || presta una herramienta y va a recogerla antes de que pase una hora
oils a hinge at every door, whoever's it is || engrasa las bisagras de cada puerta, sea de quien sea
carries a plumb line and checks the walls of every house {he|she} enters || lleva una plomada y comprueba las paredes de cada casa en que entra
chalks a mark on every beam {he|she} approves || marca con tiza cada viga que aprueba
whistles when the work goes well and falls silent when it does not || silba cuando el trabajo va bien y calla cuando no
takes apart anything that makes an odd noise, however fine it was || desmonta cualquier cosa que haga un ruido raro, por buena que fuera
cannot pass a crooked nail without hammering it flat || no puede pasar ante un clavo torcido sin enderezarlo a martillazos
tests the edge of a blade on a hair and then on a thumbnail || prueba el filo de una hoja en un cabello y luego en la uña
puts a stone on every pile of things so that the wind cannot take it || pone una piedra sobre cada montón de cosas para que el viento no se lo lleve
polishes a tool for as long as it takes others to describe the job || pule una herramienta durante el tiempo que otros tardan en explicar el trabajo
turns a thing three times in the hands before declaring it fine || da tres vueltas a una cosa entre las manos antes de declararla buena
works with the tongue between the teeth and growls when disturbed || trabaja con la lengua entre los dientes y gruñe si le molestan
knots a rope in a pattern of {his|her} own and can pick it out among a hundred || anuda las cuerdas con un nudo propio y lo distingue entre cien
never throws away a bent nail, a scrap of leather or a broken wheel || nunca tira un clavo torcido, un retal de cuero ni una rueda rota
sets the day's work out in pebbles and moves them as the hours pass || dispone el trabajo del día en guijarros y los va moviendo según pasan las horas
glances at the sun to judge the hour and is nearly always right || mira al sol para calcular la hora y casi siempre acierta
prefers to do things twice rather than let somebody help once || prefiere hacer las cosas dos veces antes que dejar que alguien ayude una
will not start work before a pot of something has been put on to cook || no empieza a trabajar hasta que ha puesto a cocer una olla de algo
lays a hand flat on a finished piece and says nothing, which is high praise || posa la mano abierta sobre una pieza acabada y no dice nada, lo que es un gran elogio
curses {his|her} tools politely || maldice sus herramientas con mucha educación
rehearses a conversation under {his|her} breath while the hands do something else || ensaya una conversación entre dientes mientras las manos hacen otra cosa
cannot start a job without first cleaning the whole workplace || no puede empezar un trabajo sin limpiar antes todo el lugar
keeps a sack of sawdust and sprinkles it on anything that spills || guarda un saco de serrín y lo esparce sobre cualquier cosa que se derrame
saws, hammers and grinds in a rhythm one can almost dance to || sierra, martillea y muele con un ritmo casi bailable
brags of work done long ago and is silent about the work in hand || presume del trabajo hecho hace tiempo y calla el que tiene entre manos
sleeps in the workshop on the busiest nights and denies it || duerme en el taller las noches de más trabajo y lo niega
has strong forearms and sunburnt ears and a way of looking at weather || tiene antebrazos fuertes, orejas quemadas por el sol y un modo de mirar el tiempo
wipes everything with a rag that was once white || lo limpia todo con un trapo que antaño fue blanco
# manners, company and humour
bows to the hands of whoever pours the drink, not to the face || hace una reverencia a las manos de quien sirve la bebida, no a la cara
never sits before the most senior person in the room has chosen a seat || nunca se sienta antes de que la persona de más rango de la sala haya elegido sitio
gives a small gift to anyone who tells a good joke || regala algo pequeño a quien cuenta un buen chiste
remembers a grudge to the day and never mentions it || recuerda un agravio hasta el día exacto y nunca lo menciona
introduces people to each other with a flourish and gets half the names wrong || presenta a la gente con un ademán grandioso y se equivoca con la mitad de los nombres
agrees warmly with everyone and then does as {he|she} pleases || da la razón con calor a todo el mundo y luego hace lo que quiere
turns up early to everything and waits in the rain rather than knock || llega pronto a todo y espera bajo la lluvia antes que llamar
asks permission for things that need none and takes what needs it || pide permiso para lo que no lo necesita y toma lo que sí
bets on anything, even whether the next person through the door is left-handed || apuesta por cualquier cosa, hasta por si quien entre ahora por la puerta es zurdo
claims to dislike company and is always the last to leave a gathering || dice que le molesta la compañía y es siempre quien más tarde se va de una reunión
makes everyone feel a little guilty without saying a word || hace sentir un poco culpable a todo el mundo sin decir una palabra
tells the truth so gently that people take a while to notice || dice la verdad con tanta suavidad que a la gente le cuesta darse cuenta
keeps a list of everyone's favourite dish and cooks accordingly || sabe cuál es el plato favorito de cada cual y cocina en consecuencia
takes offence on behalf of other people, loudly || se ofende en nombre de otros, y a gritos
insists on carrying other people's loads and drops them || se empeña en cargar con lo ajeno y lo deja caer
always insists on paying and is always short of coin || insiste siempre en pagar y siempre anda corto de monedas
takes a long time to be amused and a longer time to stop || tarda mucho en divertirse y más en dejar de hacerlo
turns up with a small gift and a long apology for its size || llega con un regalito y una larga disculpa por su tamaño
cannot keep a secret, and cannot bear that it cannot || no sabe guardar un secreto y no soporta no saberlo
treats every visitor as if the visit were an honour, for two minutes || trata a cada visitante como si la visita fuera un honor, durante dos minutos
gives way in a doorway so many times that nobody passes || cede el paso en las puertas tantas veces que al final nadie pasa
says "we shall see" to everything and means it every time || dice «ya veremos» a todo y lo dice de verdad cada vez
makes a gift of a story and expects one in return || regala una historia y espera otra a cambio
dislikes being thanked and leaves the room when it happens || le disgusta que le den las gracias y sale de la sala cuando ocurre
laughs when nervous, and is nervous often || se ríe cuando está {nervioso|nerviosa}, y lo está a menudo
never passes a beggar without a word, never without a coin either || no pasa ante un mendigo sin una palabra, ni sin una moneda
holds forth about any trade but {his|her} own || perora sobre cualquier oficio menos el suyo
draws people out with silence, and then hears far too much || saca a la gente de su reserva con el silencio, y acaba enterándose de demasiado
makes up songs about people and sings them to their faces || compone canciones sobre la gente y se las canta en la cara
tells the same three tales so well that nobody has the heart to interrupt || cuenta las mismas tres historias tan bien que nadie tiene valor para interrumpirlas
behaves as if every day were a festival, and every festival a duty || se comporta como si cada día fuera fiesta y cada fiesta una obligación
treats every argument as a duel fought with the voice || trata cada discusión como un duelo librado con la voz
makes a very small bow to a dog, a priest or a stranger, with equal seriousness || hace una reverencia mínima a un perro, a un sacerdote o a un forastero, con idéntica seriedad
remembers which people dislike each other and seats them accordingly || recuerda quién no soporta a quién y los coloca en consecuencia
never speaks first at a gathering and never speaks last || nunca habla primero en una reunión y nunca habla el último
listens with the whole body, leaning forward and nodding too much || escucha con todo el cuerpo, inclinándose hacia delante y asintiendo demasiado
smiles when scolded, which makes it worse || sonríe cuando le riñen, lo que lo empeora
weeps at songs, at weddings and at nothing in particular || llora con las canciones, con las bodas y con nada en particular
# time, sleep, weather and the body
wakes before dawn and resents everyone who does not || se despierta antes del alba y guarda rencor a quien no lo hace
dozes upright in a chair and wakes with the answer to whatever was asked || dormita sentado en una silla y se despierta con la respuesta a lo que se le preguntó
yawns whenever the talk turns to money || bosteza cada vez que la conversación gira en torno al dinero
is always cold and says so in the middle of summer || tiene siempre frío y lo dice en pleno verano
sweats at the mention of a long journey || suda solo con oír hablar de un viaje largo
walks very fast and is always surprised to arrive first || camina muy deprisa y siempre le sorprende llegar primero
stretches loudly in the middle of a conversation || se estira ruidosamente en mitad de una conversación
sleeps with one shoe on, to be ready for anything || duerme con un zapato puesto, por si hay que salir deprisa
cannot bear silence and fills it with the first thing that comes || no soporta el silencio y lo llena con lo primero que se le ocurre
never forgets a face and forgets every name that goes with it || no olvida una cara y olvida todos los nombres que le corresponden
measures the time by how long a candle lasts, and is rarely wrong || mide el tiempo por lo que dura una vela, y rara vez se equivoca
shivers at the sound of a bell and will not say why || se estremece con el sonido de una campana y no dice por qué
faints at the sight of a small cut and not at all at a large one || se desmaya ante un corte pequeño y en absoluto ante uno grande
sneezes three times at dawn, and it is taken as an omen || estornuda tres veces al amanecer, y se toma como un presagio
is hard of hearing only when it suits || solo está {sordo|sorda} cuando le conviene
rubs {his|her} knees whenever rain is coming, and is a better guide than the sky || se frota las rodillas cuando va a llover, y es mejor guía que el cielo
eats a huge breakfast and nothing else all day || desayuna muchísimo y no come nada más en todo el día
paces the room in a circle exactly twelve times before deciding || recorre la habitación en círculo exactamente doce veces antes de decidir
holds {his|her} breath whenever a door creaks || contiene el aliento cada vez que cruje una puerta
cannot whistle, and tries it in every quiet moment || no sabe silbar y lo intenta en cada momento de silencio
stands at a window for a long while each evening, saying nothing || se queda largo rato en una ventana cada atardecer, sin decir nada
is the first to feel the cold and the last to admit it || es la primera persona en notar el frío y la última en admitirlo
naps in odd corners and has been mistaken for a sack || echa cabezadas en rincones raros y {lo|la} han tomado por un saco
likes the rain and walks out in it without a hood || adora la lluvia y sale a ella sin capucha
groans on sitting down and on standing up, as a matter of form || gruñe al sentarse y al levantarse, por pura formalidad
never hurries, whatever is on fire || no se apresura nunca, arda lo que arda
holds {his|her} breath underwater for a very long time, and mentions it || aguanta la respiración bajo el agua mucho tiempo, y lo menciona
is proud of a healthy set of teeth and shows them off || está {orgulloso|orgullosa} de tener una dentadura sana y la enseña siempre
keeps a bowl of cold water to dip the face in before a hard talk || tiene un cuenco de agua fría para meter la cara antes de una charla difícil
sleeps with a lantern lit and a bucket of water by the bed || duerme con una linterna encendida y un cubo de agua junto a la cama
has a laugh that starts as a hiccup and ends as a song || tiene una risa que empieza como un hipo y termina como una canción
bounces on the toes while waiting, as if the ground were hot || rebota sobre las puntas de los pies al esperar, como si el suelo quemara
smiles at every stranger with the lips closed and never shows a tooth || sonríe a cada desconocido con los labios cerrados y no enseña un diente
# possessions, collections and small vanities
collects buttons from every garment that loses one and sorts them by colour || reúne los botones que pierde cualquier prenda y los ordena por colores
keeps a jar of teeth that are not {his|her} own and will not explain || guarda un tarro de dientes que no son suyos y no da explicaciones
carries a spoon of {his|her} own and uses it for everything, even soup || lleva una cuchara propia y la usa para todo, sopa incluida
keeps a lucky stone in each boot, and walks like it || guarda una piedra de la suerte en cada bota, y anda como corresponde
owns a very good knife and a very bad story about how {he|she} got it || tiene un cuchillo excelente y una historia pésima sobre cómo lo consiguió
hoards candle ends and melts them into new candles that smell of everything || acapara cabos de vela y los funde en velas nuevas que huelen a todo
cherishes a cracked mug and drinks from no other || adora una taza rajada y no bebe en ninguna otra
keeps a chipped mirror and consults it before every important meeting || guarda un espejo mellado y lo consulta antes de cada reunión importante
carries a heavy iron key to a lock that no longer exists || lleva una pesada llave de hierro de una cerradura que ya no existe
owns one very fine cloak and wears it only when somebody important is expected || tiene una capa finísima y solo se la pone cuando se espera a alguien importante
carries a rope everywhere, "in case" || lleva una cuerda a todas partes, «por si acaso»
keeps three pairs of spectacles and wears none of them || tiene tres pares de anteojos y no se pone ninguno
shows off a coin said to be the first {he|she} ever earned || enseña una moneda que dice que fue la primera que ganó
has a favourite stick, a favourite chair and a favourite complaint || tiene un bastón favorito, una silla favorita y una queja favorita
carries a small bell and rings it when a good thing happens || lleva una campanilla y la hace sonar cuando ocurre algo bueno
guards a battered kettle with more care than anything of value || cuida una tetera abollada con más esmero que cualquier objeto de valor
hangs a bunch of herbs at every window and changes it with the moon || cuelga un ramillete de hierbas en cada ventana y lo cambia con la luna
has a drawer of oddments that everyone has been told never to open || tiene un cajón de cachivaches que a todos se les ha dicho que no abran nunca
wears a ring for each year of some past event, and counts them || lleva un anillo por cada año de un suceso pasado, y los cuenta
carries a folded scrap of cloth with a stain {he|she} will not clean || lleva un retal doblado con una mancha que no quiere limpiar
keeps a sack of dried peas for no reason {he|she} will admit || guarda un saco de guisantes secos por una razón que no confiesa
sleeps with a small knife under the pillow and a hand on the knife || duerme con una navajita bajo la almohada y la mano sobre ella
treasures a battered hat given by somebody who is long forgotten || aprecia un sombrero maltrecho que le dio alguien ya olvidado
leaves tiny carved animals in odd places, a sort of trademark || deja animalitos tallados en rincones raros, a modo de marca
owns twelve spoons, all different, and will not use the thirteenth || tiene doce cucharas, todas distintas, y no usará nunca una decimotercera
has a barrel of rainwater that is, apparently, for something important || tiene un barril de agua de lluvia que, al parecer, es para algo importante
carries a flute that has never made a sound in company || lleva una flauta que nunca ha sonado delante de nadie
keeps a loaded purse and an empty one and shows the empty first || lleva una bolsa llena y otra vacía y enseña antes la vacía
has a coat with many pockets, each with its own tiny purpose || tiene un abrigo con muchos bolsillos, cada uno con su propia finalidad diminuta
wears a lock of unfamiliar hair braided into the cuff and will not say whose || lleva en el puño trenzado un mechón de pelo ajeno y no dice de quién
# mind, memory and temper
cannot let a riddle alone until it is solved, even at midnight || no deja en paz un acertijo hasta resolverlo, aunque sea medianoche
forgets what {he|she} came for the instant {he|she} enters the room || olvida a qué venía en el instante en que entra en la sala
changes {his|her} mind on the way out of the door || cambia de opinión al salir por la puerta
holds a grudge against objects that have tripped {him|her} || guarda rencor a los objetos que {lo|la} han hecho tropezar
turns every misfortune into a small speech about patience || convierte cada contratiempo en un pequeño discurso sobre la paciencia
reconsiders a decision aloud, in detail, after it has been carried out || reconsidera una decisión en voz alta y con todo detalle cuando ya se ha cumplido
is quick to anger and quicker to repent || se enfada pronto y se arrepiente antes
has a temper that is cold, which is worse || tiene un genio frío, que es peor
dislikes being surprised and so tries to surprise first || detesta que le sorprendan y por eso procura sorprender primero
is suspicious of kindness and generous with it || desconfía de la bondad y es {generoso|generosa} con ella
gives credit to the weather, the gods and the neighbours, never to {himself|herself} || atribuye los méritos al tiempo, a los dioses y a los vecinos, nunca a sí {mismo|misma}
always asks for "just a moment more" and then takes an hour || pide siempre «un momentito más» y luego tarda una hora
takes the long way round to avoid a crossing that has never done any harm || da un rodeo para evitar un cruce que nunca ha hecho daño a nadie
tries to see the funny side of disasters and sometimes finds it || trata de ver el lado gracioso de los desastres y a veces lo encuentra
decides everything by the toss of a coin, then does the opposite || lo decide todo a cara o cruz y luego hace lo contrario
learns the habits of every stranger within a day, and uses them politely || aprende las costumbres de cada forastero en un día, y las usa con cortesía
is easily moved by music and ashamed of it || se emociona con facilidad ante la música y se avergüenza de ello
remembers the weather of every important day and nothing else about it || recuerda el tiempo que hizo en cada día importante y nada más de él
does everything left-handed in front of strangers, to be remembered || lo hace todo con la izquierda ante los forasteros, para que {lo|la} recuerden
asks guests to guess {his|her} trade and is hurt when they guess right || pide a las visitas que adivinen su oficio y se ofende cuando aciertan
"""

RULER = """
takes a long walk alone before every hard decision and comes back with the same answer || da un largo paseo a solas antes de cada decisión difícil y vuelve con la misma respuesta
keeps a cup of cold tea on the table to prove the meeting was long || deja una taza de infusión fría en la mesa para demostrar que la reunión fue larga
asks three advisers the same question and weighs the answers by their tone || hace la misma pregunta a tres consejeros y pesa las respuestas por el tono
never says "I" when announcing a decision, only "it has been agreed" || nunca dice «yo» al anunciar una decisión, solo «se ha acordado»
remembers every favour given and every favour received, to the day || recuerda cada favor hecho y cada favor recibido, hasta el día
listens to the end of every plea and then asks to hear it again || escucha cada súplica hasta el final y luego pide oírla otra vez
sleeps badly before a ruling and very well after it, whatever it was || duerme mal antes de una sentencia y muy bien después, sea cual sea
refuses every gift, and has been known to accept the second offer || rechaza todo regalo, y se sabe que acepta la segunda oferta
gives the same reply to praise and to insult: a polite nod || responde igual al elogio y al insulto: con un cabeceo cortés
lets silence run until the other side fills it with something useful || deja correr el silencio hasta que la otra parte lo llena con algo útil
dresses plainly and keeps one very fine garment locked in a chest || viste con sencillez y guarda una prenda finísima bajo llave en un arcón
eats the same dull meal each day, so as to seem steady || come cada día la misma comida sosa, para dar imagen de constancia
has a chair in the room that nobody else may sit in || tiene una silla en la sala en la que nadie más puede sentarse
seats visitors lower than {himself|herself} and apologises for the furniture || sienta a las visitas en asientos más bajos que el propio y se disculpa por los muebles
changes the subject whenever the talk comes near next year's taxes || cambia de tema en cuanto la conversación se acerca a los impuestos del año próximo
keeps a small bell on the table and rings it twice whenever somebody repeats a point || tiene una campanilla en la mesa y la toca dos veces cuando alguien repite un argumento
decides small matters at once and large ones never before the third day || resuelve lo pequeño al instante y lo grande nunca antes del tercer día
speaks of the office as if it were somebody else's burden || habla del cargo como si fuera la carga de otra persona
calls every argument "a misunderstanding" and every misunderstanding "an argument" || llama a cada discusión «un malentendido» y a cada malentendido «una discusión»
walks the corridors at night to check the lamps, and nobody dares mention it || recorre los pasillos de noche para revisar las lámparas, y nadie se atreve a mencionarlo
carries a small stone that was a gift from a rival and keeps it in plain view || lleva una piedrecita que le regaló un rival y la mantiene a la vista
turns down a drink at every meeting and always keeps the glass full || rechaza una copa en cada reunión y siempre tiene el vaso lleno
keeps {his|her} door open and {his|her} thoughts shut || tiene la puerta abierta y los pensamientos bajo llave
tests every new aide by asking something to which there is no answer || pone a prueba a cada nuevo ayudante con una pregunta sin respuesta
counts the chairs in a room before a meeting and again after it || cuenta las sillas de una sala antes de una reunión y otra vez después
"""

GUARD = """
walks the same round at the same hour, so that everyone can set a day by {him|her} || hace la misma ronda a la misma hora, y todos pueden poner el día en hora con {él|ella}
stops mid-stride at a sound nobody else caught, and is usually right || se detiene en seco ante un ruido que nadie más ha oído, y suele tener razón
asks a suspect about the weather first, to hear how the voice sounds || pregunta primero por el tiempo a un sospechoso para oír cómo suena su voz
talks to drunks as if they were sober and to the sober as if they were drunk || habla a los borrachos como a sobrios y a los sobrios como a borrachos
remembers the face of every person who has ever lied to {him|her} || recuerda la cara de cada persona que le ha mentido alguna vez
carries a set of small tools for opening locks and says they are for fixing them || lleva unas herramientas pequeñas para abrir cerraduras y dice que son para arreglarlas
tests every rope, every stair and every bridge before trusting it || prueba cada cuerda, cada escalera y cada puente antes de fiarse de ellos
keeps a cudgel polished like a treasure and has hardly ever used it || mantiene un garrote pulido como un tesoro y casi nunca lo ha usado
never accepts a drink while on duty, and never refuses one just after || nunca acepta una bebida de servicio, y nunca rechaza una justo al acabar
notices who is missing from a room before who is in it || se fija antes en quién falta en una sala que en quién hay
likes to keep a wall at {his|her} back, even in a friend's kitchen || le gusta tener una pared a la espalda, incluso en la cocina de un amigo
whistles a tune of warning that only the other guards know || silba una melodía de aviso que solo conocen los demás guardias
carries a heavy lantern in daylight, "to find the dark corners" || lleva un farol pesado a plena luz del día, «para encontrar los rincones oscuros»
will not sit down in a room until {he|she} has looked behind every curtain || no se sienta en una sala hasta haber mirado detrás de cada cortina
studies the soles of the shoes of whoever passes and knows where they have been || observa las suelas de los zapatos de quien pasa y sabe por dónde ha andado
pauses at every crossroads to listen as if the roads might speak || se detiene en cada cruce a escuchar, como si los caminos pudieran hablar
is gentle with strays, rough with bullies and fair with everyone else || es suave con los perdidos, rudo con los abusones y justo con los demás
is shocked by small thefts and calm about large ones || se escandaliza por los hurtos pequeños y se queda {tranquilo|tranquila} ante los grandes
bows to a prisoner on the way in and again on the way out || saluda con una inclinación a un detenido al entrar y otra vez al salir
carries a battered whistle and a perfectly clean pair of gloves || lleva un silbato abollado y unos guantes perfectamente limpios
counts the doors of every street, as a habit that has saved a life || cuenta las puertas de cada calle, por una costumbre que ya ha salvado una vida
walks with the weight on the heels, to be heard coming || anda con el peso en los talones, para que se le oiga venir
refuses to carry a weapon into any home that has not asked for help || se niega a entrar con un arma en una casa que no ha pedido ayuda
prefers to talk a quarrel out and hates to be thanked for it || prefiere zanjar una pelea hablando y odia que se lo agradezcan
keeps a worn coin for "settling" whatever cannot be settled otherwise || guarda una moneda gastada para «dirimir» lo que no se puede dirimir de otro modo
"""

PRIEST = """
blesses each visitor's hands before shaking them || bendice las manos de cada visitante antes de estrecharlas
lights the lamps by the altar in a fixed order and scolds anyone who changes it || enciende las lámparas del altar en un orden fijo y regaña a quien lo cambia
keeps a pot of honeyed water for anyone who comes weeping || guarda una olla de agua con miel para quien llega llorando
answers a hard question with a harder one, kindly || responde a una pregunta difícil con otra más difícil, con cariño
talks to the stones of the sanctuary and apologises when they do not answer || habla con las piedras del santuario y se disculpa cuando no responden
fasts for a day whenever {he|she} has been proud of something || ayuna un día cada vez que se ha enorgullecido de algo
carries a small bowl for collecting rain and offers it to the sick || lleva un cuenco para recoger lluvia y se lo ofrece a los enfermos
gives the same blessing to a farmer and to a thief, with equal care || da la misma bendición a un labrador y a un ladrón, con el mismo cuidado
hums the same hymn while working, and gets the last verse wrong || tararea el mismo himno mientras trabaja y se equivoca en el último verso
wears sandals in every season, and complains in all of them || calza sandalias en cualquier estación y se queja en todas
never sleeps past the first light and counts it a lapse when {he|she} does || nunca duerme más allá de la primera luz y lo cuenta como falta cuando ocurre
lays a hand on every threshold at the start of each day || posa la mano en cada umbral al empezar el día
pours water on the ground before and after any serious talk || vierte agua en el suelo antes y después de cualquier conversación seria
rings a small bell before a hard truth, so that the listener can brace || toca una campanilla antes de una verdad dura, para que quien escucha se prepare
keeps a bowl of salt and a bowl of honey and offers both to every guest || tiene un cuenco de sal y otro de miel y ofrece los dos a cada invitado
walks barefoot in the sanctuary and in the mud with the same dignity || anda {descalzo|descalza} por el santuario y por el barro con la misma dignidad
looks with suspicion at anyone who claims never to have doubted || mira con recelo a quien dice no haber dudado jamás
tells a parable for every occasion, and has one for the occasion of too many parables || cuenta una parábola para cada ocasión, y tiene una para la ocasión de tantas parábolas
sings softly to a plant on the altar, which flourishes || canta bajito a una planta del altar, que florece
keeps a vigil on the first night of every season and denies it || vela la primera noche de cada estación y lo niega
refuses to be addressed by a title, and answers to anything else || se niega a que {lo|la} traten por su título y responde a cualquier otra cosa
bows to the sun at rising and to the moon at setting, and is ashamed of neither || se inclina ante el sol al salir y ante la luna al ponerse, y no se avergüenza de ninguno
shares {his|her} food with the first hungry person of each day, and fasts if there is none || reparte su comida con la primera persona hambrienta de cada día, y ayuna si no la hay
touches the wall of the sanctuary on leaving, as if saying goodbye to a friend || toca el muro del santuario al salir, como despidiéndose de un amigo
laughs unexpectedly during a solemn rite, and then goes on as if nothing happened || se ríe sin querer durante un rito solemne y sigue como si nada hubiera ocurrido
"""

TRADER = """
bites every coin offered and apologises to the coin || muerde cada moneda que le ofrecen y se disculpa con la moneda
lays out the goods anew every morning in a different order, "to keep them awake" || coloca el género de otra manera cada mañana, «para que no se duerma»
tells each customer that the item was meant for somebody else, until the price is agreed || dice a cada cliente que el artículo estaba reservado para otra persona, hasta que se pacta el precio
keeps a small scale and a large conscience, and uses the scale more || tiene una balanza pequeña y una conciencia grande, y usa más la balanza
never haggles on the first day of the week, because of an old promise || nunca regatea el primer día de la semana, por una vieja promesa
offers a seat and a cup to everyone, so that nobody leaves unsold || ofrece asiento y una taza a todo el mundo, para que nadie se vaya sin comprar
sniffs, squeezes and shakes everything before naming a price || huele, estruja y sacude todo antes de decir un precio
takes a copper off the price for a customer who tells a really good lie || rebaja un cobre el precio al cliente que cuenta una mentira realmente buena
shuts the shop for an hour each noon and sleeps in front of the door || cierra el negocio una hora cada mediodía y duerme delante de la puerta
remembers every price ever paid for anything, and quotes them at the worst times || recuerda todos los precios que se han pagado por cualquier cosa y los cita en los peores momentos
keeps the best goods under the counter, and the second best on show || guarda lo mejor bajo el mostrador y expone lo segundo mejor
claps once when a bargain is struck, as if swatting a fly || da una palmada cuando se cierra un trato, como quien espanta una mosca
talks of the goods as if they were old friends who must find a good home || habla de la mercancía como de viejos amigos que han de encontrar buena casa
refuses to sell to anyone who is in a hurry || se niega a vender a quien tiene prisa
weighs every purchase twice, once for the buyer and once for luck || pesa cada compra dos veces, una para el comprador y otra por la suerte
throws in something small for free and then mentions it for a week || regala algo pequeño y lo menciona durante una semana
polishes the same shelf all day whether it needs it or not || pule todo el día la misma estantería, lo necesite o no
rings a bell when somebody enters and again when somebody leaves, "to keep the tally" || toca una campana cuando alguien entra y otra cuando sale, «para llevar la cuenta»
knows the weakness of every customer and is kind about it, mostly || conoce la debilidad de cada cliente y es amable con ella, casi siempre
prices things by guesswork and is shockingly close || pone precio a las cosas a ojo y casi siempre acierta
studies each customer's boots, hands and hat before the first word || estudia las botas, las manos y el sombrero de cada cliente antes de la primera palabra
has a favourite customer, and it changes every week || tiene un cliente favorito, y cambia cada semana
leaves the shutters half open at night, "for the ones who come late" || deja los postigos entornados por la noche, «para los que llegan tarde»
dusts the goods with a feather and the customers with a smile || quita el polvo al género con una pluma y a los clientes con una sonrisa
gives credit to anyone who asks and then forgets who it was || fía a quien se lo pide y luego olvida quién era
"""

HEALER = """
sniffs every patient's breath and says nothing || huele el aliento de cada paciente y no dice nada
hums to the sick in a voice pitched too low to be a tune || canturrea a los enfermos con una voz demasiado grave para ser una melodía
keeps the windows open in every weather, to the despair of the patients || mantiene abiertas las ventanas en cualquier clima, para desesperación de los pacientes
takes a pulse with a faraway look, as if listening to a distant drum || toma el pulso con la mirada perdida, como si escuchara un tambor lejano
boils everything, including the spoons, the cups and the argument || hierve todo, incluidas las cucharas, las tazas y la discusión
gives a sweet to every patient and then forgets to take one || da un caramelo a cada paciente y luego se olvida de tomar uno
looks at fingernails before faces || mira las uñas antes que las caras
refuses to treat anyone before they have eaten something || se niega a tratar a nadie que no haya comido algo
grinds herbs in a stone bowl and talks to the pestle || muele hierbas en un mortero de piedra y habla con la mano del mortero
tells every patient a lie of about the right size || cuenta a cada paciente una mentira del tamaño justo
counts breaths aloud when thinking, and has been mistaken for a prayer || cuenta respiraciones en voz alta cuando piensa, y lo han confundido con una oración
smells of mint, vinegar and something fainter that nobody names || huele a menta, a vinagre y a algo más tenue que nadie nombra
never says "it will be fine", only "we shall see what it does" || nunca dice «todo irá bien», solo «veremos qué hace»
presses cold coins on a bruise as if buying it off || aprieta monedas frías contra un moratón como si lo comprara
rubs the root of the nose when {he|she} has made up {his|her} mind || se frota el puente de la nariz cuando ha tomado una decisión
carries bandages in every pocket, even in the best coat || lleva vendas en todos los bolsillos, incluso en el mejor abrigo
likes the sick better than the healthy, and says so || prefiere a los enfermos a los sanos, y lo dice
keeps a pot of broth on the fire in every season || tiene un puchero de caldo al fuego en cualquier estación
pats the patient's shoulder twice at the end and never a third time || da dos palmadas en el hombro al paciente al final, y nunca una tercera
cannot pass a limping animal without examining it || no puede pasar ante un animal cojo sin examinarlo
warms a stone by the stove to tuck beside any patient who shivers || calienta una piedra junto a la estufa para meterla junto a cualquier enfermo que tirita
whistles for company when sitting up all night || silba para hacerse compañía cuando vela toda la noche
asks the patient to describe the pain as a colour || pide al paciente que describa el dolor como un color
bows to a wound before touching it, a habit {he|she} learned long ago || hace una reverencia a una herida antes de tocarla, una costumbre que aprendió hace tiempo
smiles with the mouth and watches with the eyes || sonríe con la boca y observa con los ojos
"""

SOLDIER = """
inspects the soles of {his|her} own boots every morning, like a general reviewing troops || revisa cada mañana las suelas de sus propias botas, como un general que pasa revista
sleeps on the floor even when a bed is offered, "to keep in practice" || duerme en el suelo aunque le ofrezcan cama, «para no perder la costumbre»
folds a blanket into a perfect square, whoever's blanket it is || dobla una manta en un cuadrado perfecto, sea de quien sea
names the direction of the wind before saying good morning || nombra la dirección del viento antes de dar los buenos días
eats standing, fast and facing the door || come de pie, deprisa y de cara a la puerta
shouts the first word of every order and mumbles the rest || grita la primera palabra de cada orden y farfulla el resto
cleans a blade whenever there is a silence, and the silence ends || limpia una hoja cada vez que hay un silencio, y el silencio termina
keeps a lucky arrowhead sewn into the coat, and will not say whose it was || lleva una punta de flecha de la suerte cosida al abrigo, y no dice de quién fue
counts the exits of every room as a matter of course || cuenta las salidas de cada sala por pura rutina
tells the same three battle stories and never the fourth || cuenta las mismas tres historias de batalla y nunca la cuarta
marches in step even when going for a drink || marca el paso incluso cuando va a tomar algo
has a drill for everything, from lighting a fire to saying goodbye || tiene un procedimiento para todo, desde encender un fuego hasta despedirse
polishes a helmet that has not been worn in years || bruñe un yelmo que no se pone desde hace años
tests the wind with a wet thumb before every shot or throw || prueba el viento con el pulgar mojado antes de cada disparo o lanzamiento
dislikes rain, mud and surprises, in that order || detesta la lluvia, el barro y las sorpresas, por ese orden
salutes dogs, carts and fenceposts when no officer is near || saluda a perros, carros y postes de valla cuando no hay oficiales cerca
cuts the bread with a dagger and sets it back in its sheath || corta el pan con una daga y la devuelve a la vaina
knows the price of a good boot, a bad boot and a lost boot, to the copper || sabe lo que cuestan una bota buena, una mala y una perdida, hasta el último cobre
shakes hands like a blacksmith's tongs and apologises with the other hand || estrecha la mano como unas tenazas y se disculpa con la otra
sits with the back against a tree even in an empty field || se sienta con la espalda contra un árbol incluso en un campo vacío
does not drink before a march and drinks a great deal after || no bebe antes de una marcha y bebe muchísimo después
carries a small whetstone and strokes it like a cat || lleva una piedra de afilar pequeña y la acaricia como a un gato
uses a knife as a pointer and never an empty hand || usa un cuchillo de puntero y nunca la mano vacía
wakes at the slightest noise and goes straight back to sleep || se despierta ante el menor ruido y vuelve a dormirse enseguida
tells recruits only the truth, which is why they do not stay || a los reclutas les dice solo la verdad, por eso no se quedan
"""
