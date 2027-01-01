"""What you notice when you meet somebody, in English and Spanish.

Each trait is a verb phrase in the third person, read after the name ("Mara counts the coins
twice and writes nothing down"). They describe habits, never virtues, and say nothing about
age, family, wealth, the place or the settlement, so any trait goes with any person, motivation
and secret. ``{a|b}`` marks a word that depends on the gender of the person (masculine first):
the English pronouns and the few Spanish words that need to agree.
"""

from ..lore_blocks import pairs

# More traits: what you notice when you meet somebody (see ``society.traits``).
#
# One option a line, English and Spanish apart by `` || ``, written like those of the first list: a verb
# phrase in the third person read after the name, with ``{he|she}`` marks for the gender of the
# person. They say nothing about age, family, wealth, the place or the settlement, nothing that
# reads or writes (a person may be one who never learned to) and nothing a ruler nobody sees could
# not do. ``society.traits`` appends them with ``added_pairs``; the tests of
# ``tests/test_society_more.py`` hold them to these rules.

MORE_GENERAL = """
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
bounces on the toes while waiting, as if the ground were hot || se balancea de puntillas al esperar, como si el suelo quemara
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

MORE_RULER = """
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

MORE_GUARD = """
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

MORE_PRIEST = """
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

MORE_TRADER = """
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

MORE_HEALER = """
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

MORE_SOLDIER = """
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


# More traits: what you notice when you meet somebody (see ``society.traits``).
#
# The same kind of list as ``society.traits``: one option a line, English and Spanish apart by
# `` || ``, a verb phrase in the third person read after the name, with ``{he|she}`` marks for the
# gender of the person; nothing about age, family, wealth, the place or the settlement, nothing that
# reads or writes, and nothing a ruler nobody sees could not do. ``society.traits`` appends them
# with ``pairs(...)``; ``tests/test_society_more.py`` holds them to the rules.

FURTHER_GENERAL = """
# gait, posture and the way somebody moves
walks on the outer edge of every path, as if the middle belonged to someone else || camina por el borde de todos los caminos, como si el centro fuera de otro
stops at every threshold as if asking the room's leave || se detiene en cada umbral como pidiendo permiso a la sala
takes the stairs two at a time and then waits at the top, pretending not to breathe hard || sube las escaleras de dos en dos y espera arriba, fingiendo que no jadea
carries {his|her} head tilted slightly to one side, like a bird listening || lleva la cabeza ladeada, como un pájaro que escucha
never turns {his|her} back on an open door || no da nunca la espalda a una puerta abierta
steps over cracks in the floor and shadows alike || salta por encima de las grietas del suelo y también de las sombras
sits on the edge of every chair, ready to leave || se sienta en el borde de todas las sillas, {listo|lista} para marcharse
stands with arms folded so tightly that it looks like a hug || se planta con los brazos tan apretados que parece un abrazo
walks backwards the last few steps out of a room, to avoid turning away from someone || sale de una sala los últimos pasos de espaldas, para no volver la cara a nadie
rocks on {his|her} heels while listening and stops the moment somebody notices || se mece sobre los talones mientras escucha y para en cuanto alguien lo advierte
takes very small steps when angry and very long ones when afraid || da pasos muy cortos cuando se enfada y muy largos cuando tiene miedo
never walks in a straight line if a curve is possible || nunca camina en línea recta si puede dar un rodeo
stoops at every low doorway, including the ones that are high enough || se agacha en todas las puertas bajas, incluso en las que son lo bastante altas
moves through a press of people like water round stones, touching nobody || se desliza entre la gente apretada como el agua entre las piedras, sin rozar a nadie
leans so far over a table to hear that the others lean back || se inclina tanto sobre la mesa para oír que los demás se echan hacia atrás
sits with one foot tucked under {himself|herself} and the other tapping || se sienta con un pie recogido bajo el cuerpo y el otro marcando el compás
stretches {his|her} back with a groan whenever a decision is near || estira la espalda con un gemido siempre que se acerca una decisión
walks at exactly the pace of whoever is beside {him|her}, however slow || camina exactamente al paso de quien va a su lado, por lento que sea
pauses in every doorway just long enough to be noticed || se detiene en cada puerta lo justo para que {lo|la} vean
keeps to the shady side of every lane, even in winter || va por el lado de la sombra en todas las callejas, aun en invierno
turns sideways to pass anybody, even in a wide street || se pone de lado para cruzarse con cualquiera, incluso en una calle ancha
treads so softly that people are startled to find {him|her} behind them || pisa tan quedo que la gente se sobresalta al encontrarse con {él|ella} detrás
lingers on the last step of every stair, as if it were a decision || se demora en el último escalón de cada escalera, como si fuera una decisión
sits very straight at table and slumps the moment the meal is over || se sienta muy {erguido|erguida} a la mesa y se desploma al terminar la comida
stands on one leg like a heron when kept waiting || se pone a la pata coja como una garza cuando le hacen esperar
walks with the loose, rolling step of one who spent years on a boat, though {he|she} never has || anda con el paso bamboleante de quien ha pasado años en un barco, aunque nunca lo ha hecho
holds {his|her} hands behind {his|her} back whenever there is something tempting nearby || junta las manos a la espalda siempre que hay algo tentador cerca
crosses {his|her} ankles standing and uncrosses them when lying || cruza los tobillos de pie y los descruza al mentir
bows a fraction too deeply to everyone, which is taken for mockery || hace una reverencia algo demasiado honda ante todos, y se toma por burla
leans against doorposts so naturally that they seem to hold {him|her} up || se recuesta en los marcos de las puertas con tanta naturalidad que parecen sostenerle
shifts {his|her} weight from foot to foot when told good news || cambia el peso de un pie al otro cuando le dan una buena noticia
does not run, even when running is clearly called for || no corre, ni siquiera cuando correr es lo único sensato
sits cross-legged on any surface, including the ones that were not made for it || se sienta con las piernas cruzadas en cualquier superficie, también en las que no están hechas para ello
walks the length of a room to stand beside the person {he|she} likes least || cruza la sala entera para ponerse junto a la persona que menos le agrada
stands too close, then backs away, then stands too close again || se acerca demasiado, retrocede y vuelve a acercarse demasiado
keeps one shoulder lower than the other and never mentions why || lleva un hombro más bajo que el otro y nunca explica por qué
settles into every seat as though planning to stay the winter || se acomoda en cada asiento como si pensara quedarse todo el invierno
raises {his|her} chin a little with every lie, and a little more with every truth || alza un poco la barbilla con cada mentira, y un poco más con cada verdad
walks with hands clasped and eyes on the ground, until something interesting happens || camina con las manos juntas y la vista en el suelo, hasta que ocurre algo interesante
always arrives slightly out of breath, as if the journey had been longer than it was || llega siempre un poco sin aliento, como si el camino hubiera sido más largo
sits down only after everyone else has, however long it takes || no se sienta hasta que lo ha hecho todo el mundo, tarde lo que tarde
sweeps the floor with a glance before stepping into any room || barre el suelo con la mirada antes de entrar en cualquier sala
tiptoes past sleeping animals and noisy geese alike || pasa de puntillas junto a los animales dormidos y los gansos escandalosos por igual
# eyes, faces and expressions
looks just past people's shoulders when speaking, as if something stood behind them || mira por encima del hombro de la gente al hablar, como si algo estuviera detrás
blinks very slowly, and the slower it is the angrier {he|she} is || parpadea muy despacio, y cuanto más despacio, más {enfadado|enfadada} está
smiles only with the left side of {his|her} mouth || sonríe solo con el lado izquierdo de la boca
raises a single eyebrow so high that it seems to be on a hinge || levanta una sola ceja tan alto que parece tener bisagra
laughs with {his|her} eyes shut, and so never sees who else is laughing || ríe con los ojos cerrados y así nunca ve quién más se ríe
holds a stare a moment too long, then smiles as if nothing had happened || sostiene la mirada un instante de más y luego sonríe como si nada
frowns at good news and beams at bad, from sheer nerves || frunce el ceño ante las buenas noticias y sonríe ante las malas, de puros nervios
bites {his|her} lip while thinking, and bears the marks of it || se muerde el labio al pensar, y lleva las señales
never lets a smile reach the eyes, and wears a good many of them || no deja que una sonrisa llegue a los ojos, y exhibe muchas
wrinkles {his|her} nose at every smell, pleasant or not || arruga la nariz ante todo olor, agradable o no
looks away when praised and straight at the speaker when blamed || aparta la vista cuando {lo|la} elogian y mira de frente cuando {lo|la} culpan
keeps an expression so even that people ask whether {he|she} is well || mantiene un gesto tan parejo que la gente le pregunta si está bien
has a way of going quite still, and the room goes still with {him|her} || tiene un modo de quedarse del todo {quieto|quieta}, y la sala se queda quieta con {él|ella}
rolls {his|her} eyes at things nobody else finds worth a glance || pone los ojos en blanco ante cosas que a los demás ni les llaman la atención
cannot hide a yawn, a grin or a grudge, and tries to hide all three || no puede ocultar un bostezo, una sonrisa ni un rencor, y trata de ocultar los tres
narrows {his|her} eyes at kindness, as if it were a trick || entrecierra los ojos ante la amabilidad, como ante una trampa
blushes to the ears at the slightest compliment and takes it badly || se sonroja hasta las orejas ante el menor cumplido y lo lleva mal
watches people's mouths rather than their eyes when they talk || mira la boca de la gente y no sus ojos cuando habla
holds {his|her} face perfectly still when surprised, then asks a calm question || deja la cara completamente quieta cuando se sorprende y luego hace una pregunta tranquila
looks so tired at every hour that visitors offer a seat unasked || tiene un aire tan cansado a toda hora que las visitas le ofrecen asiento sin que lo pida
cries easily at weddings, harvests and a well-told lie || llora con facilidad en las bodas, en las cosechas y ante una mentira bien contada
looks at the ceiling for the answers, and finds them there more often than not || mira al techo en busca de respuestas, y las encuentra allí más veces de las que cabría esperar
wears the same patient look for a quarrel and for a sermon || pone la misma cara de paciencia ante una riña y ante un sermón
has a look of faint surprise that never leaves {him|her} || tiene una expresión de leve sorpresa que nunca le abandona
tilts {his|her} head back to laugh and shows every tooth, a few of them gold || echa la cabeza atrás al reír y enseña todos los dientes, algunos de oro
catches the eye of the one person in a room who is trying not to be noticed || se cruza con la mirada de la única persona de la sala que intenta no ser vista
# greetings, names and the way people are addressed
greets everyone by a nickname {he|she} invented and never explains || saluda a todos con un mote que se ha inventado y que nunca explica
forgets a name the moment it is told and apologises with great warmth || olvida un nombre en cuanto se lo dicen y se disculpa con mucho calor
bows to strangers and shakes hands with friends, and gets confused when they are the same person || hace una reverencia a los desconocidos y estrecha la mano a los amigos, y se lía cuando son la misma persona
asks after the health of every relative of everyone, by name, and gets them right || pregunta por la salud de todos los parientes de todo el mundo, por su nombre, y acierta
greets the dawn, the dusk and the dog, in that order || saluda al alba, al ocaso y al perro, por ese orden
raises two fingers to every passer-by, whether known or not || levanta dos dedos ante todo el que pasa, lo conozca o no
touches {his|her} forehead to greet people, and expects the same || se toca la frente para saludar y espera lo mismo
says "good day" so flatly that it sounds like a verdict || dice «buen día» con tanta sequedad que suena a veredicto
uses a person's full title every time, even in a quarrel || usa el tratamiento completo de cada persona, hasta en una riña
gives everyone the wrong name on purpose and corrects it only when asked twice || da a todos un nombre equivocado a propósito y lo corrige solo si se lo piden dos veces
never uses names, only "friend", and means it a little less each time || no usa nunca nombres, solo «amigo», y lo dice con un poco menos de convicción cada vez
introduces people to one another with a detail only the two of them could be embarrassed by || presenta a las personas entre sí con un detalle que solo a los dos puede avergonzar
shortens every name to a single sound || reduce cada nombre a una sola sílaba
hums a greeting that has no words and is understood anyway || tararea un saludo sin palabras que se entiende igualmente
asks "have you eaten?" before anything else, and means it || pregunta «¿ya comiste?» antes que nada, y lo pregunta en serio
waves with the whole arm, from the other end of the street || saluda con todo el brazo, desde el otro extremo de la calle
ignores the first greeting of the day as a matter of principle || ignora el primer saludo del día por principio
kisses the air near each cheek with the wrong number of kisses || besa el aire junto a cada mejilla con un número equivocado de besos
tips an imaginary hat to anyone who has been kind || levanta un sombrero imaginario ante quien ha sido amable
nods to the oldest tree on the road as if it were a person || saluda con la cabeza al árbol más viejo del camino como a una persona
says goodbye three times before leaving and still turns back || se despide tres veces antes de irse y aun así da media vuelta
refuses to say goodbye, on the grounds that it brings bad luck || se niega a decir adiós, porque trae mala suerte
presents {himself|herself} by a different surname in every conversation || se presenta con un apellido distinto en cada conversación
closes every conversation with the same short blessing || cierra cada conversación con la misma bendición breve
invites every acquaintance to dinner and is relieved when none comes || invita a cenar a todos los conocidos y respira {aliviado|aliviada} cuando ninguno viene
remembers the birthday of every cat in the street and no person's || recuerda el cumpleaños de todos los gatos de la calle y de ninguna persona
asks strangers where they were born, and then which way they walked || pregunta a los forasteros dónde nacieron y luego por qué camino vinieron
bids good evening at noon and good morning at dusk || da las buenas noches a mediodía y los buenos días al anochecer
# the home and its small orders
sweeps the doorstep twice a day, whatever the weather || barre el umbral dos veces al día, haga el tiempo que haga
keeps every shutter at exactly the same angle || mantiene todas las contraventanas en el mismo ángulo exacto
sets one more place at table than there are people, and nobody asks || pone un cubierto de más en la mesa y nadie pregunta
arranges the cups by size and glares at anyone who disturbs them || ordena las tazas por tamaños y fulmina a quien las mueve
leaves a lamp lit in the window every night, for nobody in particular || deja una lámpara encendida en la ventana cada noche, para nadie en concreto
beats every rug on the first day of every month, in all weathers || sacude todas las alfombras el primer día de cada mes, con cualquier tiempo
lines up shoes by the door, toes outward, and shames those who do not || alinea los zapatos junto a la puerta, con las puntas hacia fuera, y avergüenza a quien no lo hace
leaves doors ajar so the house can breathe, in the coldest weeks || deja las puertas entornadas para que la casa respire, hasta en las semanas más frías
nails a horseshoe upside down and defends {his|her} way of doing it || clava una herradura al revés y defiende su modo de hacerlo
names the furniture and speaks to it || pone nombre a los muebles y les habla
keeps a jar of buttons that have never matched any garment || guarda un tarro de botones que nunca han hecho juego con ninguna prenda
brings water to the plants before taking any for {himself|herself} || echa agua a las plantas antes de beber {él|ella}
never lets a fire go out, and sleeps in short turns to keep it so || no deja apagarse nunca el fuego y duerme a ratos para mantenerlo
keeps a broom behind every door, in case of visitors or burglars || tiene una escoba tras cada puerta, por si vienen visitas o ladrones
insists on opening every window at the first hint of a quarrel || se empeña en abrir todas las ventanas al primer indicio de riña
keeps the best room for guests who never come || reserva la mejor habitación para unas visitas que nunca llegan
folds blankets in thirds and sulks when they are unfolded || dobla las mantas en tres y se enfurruña si las desdoblan
puts a pebble on every sill, "to keep the wind honest" || pone una piedrecilla en cada alféizar, «para que el viento no haga trampas»
dusts the tops of the shelves, where nobody looks, but not the fronts || quita el polvo a lo alto de los estantes, donde nadie mira, pero no al frente
prefers to sit on the floor in a room full of fine chairs || prefiere sentarse en el suelo en una sala llena de buenas sillas
winds every clock {he|she} owns on the same morning, and they all disagree by noon || da cuerda a todos sus relojes la misma mañana y a mediodía ya discrepan
turns the mirrors to the wall at night and the portraits too || vuelve los espejos hacia la pared de noche, y los retratos también
has a favourite spot on the doorstep and resents anybody who takes it || tiene un sitio favorito en el umbral y guarda rencor a quien se lo quita
mends furniture with such thick patches that the repair is the best part || remienda los muebles con parches tan gruesos que lo mejor es la reparación
tucks a spare key under a stone that everyone knows || esconde una llave de repuesto bajo una piedra que sabe todo el mundo
whitewashes the same wall every spring, for the pleasure of the smell || encala la misma pared cada primavera, por el gusto del olor
carries the smell of woodsmoke from room to room || lleva el olor a humo de leña de una habitación a otra
makes the bed the moment {he|she} leaves it, even in a stranger's house || hace la cama en cuanto se levanta, incluso en casa ajena
rearranges a visitor's mess "to help", and is not thanked || recoloca el desorden de las visitas «para ayudar», y no se lo agradecen
refuses to have a mirror in the house and shaves by a bucket || se niega a tener un espejo en casa y se afeita ante un cubo de agua
hangs bunches of garlic on the north side and onions on the south || cuelga ristras de ajos en el lado norte y de cebollas en el sur
# coins, bargains and small dealings
bites every coin and is never satisfied with the taste || muerde cada moneda y nunca queda conforme con el sabor
counts change twice, aloud, and then once more in silence || cuenta el cambio dos veces en voz alta y una más en silencio
haggles over the price of things {he|she} has no wish to buy, for the sport of it || regatea el precio de cosas que no quiere comprar, por deporte
pays every debt the same morning it falls due, before breakfast || salda cada deuda la misma mañana en que vence, antes de desayunar
keeps coins in seven different pockets and finds the right one by touch || guarda monedas en siete bolsillos distintos y encuentra la correcta al tacto
puts a coin in every beggar's hand and a question in every other's || pone una moneda en la mano de cada mendigo y una pregunta en la de cualquier otro
refuses change on principle and leaves it on the counter || rechaza el cambio por principio y lo deja en el mostrador
offers half of the asked price with such charm that it is often accepted || ofrece la mitad de lo pedido con tanto encanto que muchas veces se acepta
weighs every coin on a tiny scale carried for that purpose || pesa cada moneda en una balanza minúscula que lleva para ello
tips generously whenever the service was bad, out of pity || da buenas propinas cuando el servicio ha sido malo, por lástima
turns every coin face up before spending it || pone cada moneda cara arriba antes de gastarla
never buys the first thing {he|she} is offered and rarely the second || nunca compra lo primero que le ofrecen y rara vez lo segundo
spends the day's earnings the same evening, to be safe from thieves, {he|she} says || gasta lo ganado en el día esa misma noche, para estar a salvo de ladrones, dice
praises the goods of a rival stall so loudly that people go to look || alaba tanto los géneros del puesto rival que la gente va a verlos
lends tools freely and keeps a tally in {his|her} head of when they are due back || presta herramientas sin pedir nada y lleva en la cabeza la cuenta de cuándo han de volver
cannot pass a stall without asking the price of something at the back || no puede pasar ante un puesto sin preguntar el precio de algo del fondo
sniffs at every bargain as though it were bad fish || olfatea cada ganga como si fuese pescado pasado
shakes on every deal three times, and counts it as binding only on the third || cierra cada trato con tres apretones, y solo vale el tercero
tells the exact price of everything {he|she} owns, including the cat || dice el precio exacto de todo lo que tiene, gato incluido
gives away an item and then asks people not to say so || regala un objeto y luego pide que no lo cuenten
rounds every sum up in the other person's favour, then tells them so || redondea cada suma a favor del otro y luego se lo dice
believes that a thing bought in a hurry is cursed || cree que lo comprado con prisa está maldito
leaves the last coin of every pile on the table "for the luck" || deja la última moneda de cada montón sobre la mesa «para la suerte»
swaps the same trinket with different people and has never made a loss || cambia la misma baratija con distintas personas y nunca ha perdido
laughs when asked the price of anything and then names it || se ríe cuando le preguntan el precio de algo y luego lo dice
keeps a dish of small coins by the door, for whoever needs one || deja un plato de monedas menudas junto a la puerta, para quien las necesite
asks "and what would you give?" when asked a favour || pregunta «¿y tú qué darías?» cuando le piden un favor
sells nothing on a day of fasting, however eagerly it is asked || no vende nada en un día de ayuno, por mucho que se lo pidan
pays in small coins exactly counted, and waits to be thanked || paga con monedas pequeñas contadas al céntimo y espera que se lo agradezcan
# the road and journeys
packs for a day's walk as if for a month || prepara el equipaje de un día de camino como para un mes
never travels without a bit of home soil in a pouch || nunca viaja sin un puñado de tierra de su tierra en una bolsita
knows the quickest way to everywhere and takes the slowest || conoce el camino más corto a todas partes y toma el más largo
sleeps with boots on, even in a bed || duerme con las botas puestas, hasta en cama
talks to the road ahead, softly, as to a reluctant mule || habla al camino que tiene delante, bajito, como a una mula reacia
stops to look at every milestone as if greeting an old friend || se para ante cada mojón como quien saluda a un viejo amigo
asks every traveller met on the road where they are going and gives advice || pregunta a todo viajero que encuentra adónde va y le da consejos
never takes the same road twice, even to the same place || no toma dos veces el mismo camino, ni siquiera para el mismo sitio
leaves a pebble on each bridge crossed, "to be remembered" || deja una piedrecita en cada puente que cruza, «para que lo recuerden»
walks barefoot on the roughest stretches, to keep the feet honest || camina {descalzo|descalza} por los tramos más duros, para que las plantas sean honradas
carries a stick that is plainly too long and uses it for everything || lleva un bastón a todas luces demasiado largo y lo usa para todo
fears fords and trusts only bridges, however rotten || teme los vados y solo se fía de los puentes, por podridos que estén
whistles to keep the dark away on any road after sunset || silba para ahuyentar la oscuridad en cualquier camino después del ocaso
turns back at the first crow seen on a road, no matter the errand || da la vuelta al ver el primer cuervo en el camino, sea cual sea el recado
sets off at dawn "to beat the heat" and arrives after noon, cross || sale al alba «para ganarle al calor» y llega pasado mediodía, de mal humor
shares the first drink from any new spring with the ground || ofrece el primer sorbo de cada manantial nuevo a la tierra
marks trees with a notch on the side that faces home || marca los árboles con una muesca en el lado que mira a casa
talks of the places {he|she} means to visit as if already there || habla de los lugares que piensa visitar como si ya hubiera estado
buys a trinket in every place passed through and has never kept one || compra una baratija en cada lugar que atraviesa y nunca ha conservado ninguna
wears out the left boot far faster than the right and cannot say why || gasta la bota izquierda mucho antes que la derecha y no sabe por qué
leads the way and is always the first to ask whether anyone knows it || va delante y es siempre {el primero|la primera} en preguntar si alguien conoce el camino
tests the depth of every puddle with a stick, even in dry weather || mide con un palo la hondura de cada charco, aun con tiempo seco
sleeps best on a floor, a bench or a cart, and worst in a bed made for it || duerme mejor en el suelo, en un banco o en un carro, y peor en una cama hecha para ello
dislikes hills, loves valleys, and distrusts anyone who prefers the heights || no quiere a las cuestas, ama los valles y desconfía de quien prefiere las alturas
carries a lucky stone that has changed three times, "but is the same stone" || lleva una piedra de la suerte que ha cambiado tres veces, «pero es la misma piedra»
rests at every crossroads and leaves by the road that is not the one asked about || descansa en cada encrucijada y sale por el camino que no era el que preguntaron
claims to have walked the length of the coast, and tells it a little differently each time || asegura haber recorrido toda la costa, y la relata un poco distinto cada vez
# song, music and games
hums while working, always a little flat, and never stops when told || tararea trabajando, siempre algo desafinado, y no calla aunque se lo digan
whistles the tunes of other people's work and is proud of it || silba las melodías del trabajo ajeno y está {orgulloso|orgullosa} de ello
drums on any hollow thing, including a stranger's belly || tamborilea sobre cualquier cosa hueca, incluida la barriga de un extraño
knows the first stanza of a hundred songs and the second of none || sabe la primera estrofa de cien canciones y la segunda de ninguna
sings under {his|her} breath to oxen, hens and difficult customers || canta bajito a los bueyes, a las gallinas y a los clientes difíciles
plays a pipe so badly that people pay to make {him|her} stop || toca una flauta tan mal que le pagan para que pare
sings the weather: low notes for rain, high for sun || canta el tiempo: notas graves para la lluvia, agudas para el sol
claps along to a rhythm nobody else can hear || da palmas al compás de un ritmo que nadie más oye
invents verses about whoever is in the room, and few of them flatter || inventa coplas sobre quien está en la sala, y pocas son halagadoras
sings only when alone and denies it when asked || solo canta cuando está a solas y lo niega si se lo preguntan
cannot hear a lullaby without yawning, nor a march without stepping out || no puede oír una nana sin bostezar ni una marcha sin ponerse a andar
strums an instrument with two strings and swears it needs no more || rasga un instrumento de dos cuerdas y jura que no necesita más
bangs a spoon on the table to call for silence and then forgets what for || golpea la mesa con una cuchara para pedir silencio y luego olvida para qué
knows a song for every trade, and sings the wrong one at the wrong time || conoce una canción para cada oficio, y canta la que no toca en el momento que no toca
makes up a tune for each new person met, and hums it on their next visit || compone una tonadilla para cada persona nueva y la tararea en su próxima visita
sings the chorus a beat late, deliberately, to be noticed || canta el estribillo un compás tarde, a propósito, para que se advierta
cannot resist a game of knucklebones and always plays for the dice, never for the stakes || no resiste una partida de tabas y siempre juega por los dados, nunca por lo apostado
always plays the same opening move, and loses the same way || hace siempre la misma jugada de apertura, y pierde siempre del mismo modo
wagers on anything: the weather, the next sneeze, how long a candle will last || apuesta por cualquier cosa: el tiempo, el siguiente estornudo, lo que dure una vela
never plays against friends, only against strangers || nunca juega contra amigos, solo contra desconocidos
loses gracefully and wins with an apology || pierde con elegancia y gana pidiendo perdón
cheats at games so openly that people take it for a joke || hace trampas en los juegos tan a las claras que se toma por broma
tosses a ball from hand to hand while thinking || lanza una pelota de una mano a otra mientras piensa
will play any game as long as the rules are changed halfway || juega a cualquier juego siempre que las reglas cambien a mitad de partida
teaches a game to every newcomer and wins every first round || enseña un juego a cada recién llegado y gana siempre la primera ronda
takes a game of draughts as seriously as a siege || se toma una partida de damas tan en serio como un asedio
carves little game pieces from any scrap of wood || talla fichas de juego con cualquier trozo de madera
sets up the board and never finishes a game || monta el tablero y nunca termina una partida
dances in the street at the smallest excuse, alone if need be || baila en la calle por la menor excusa, {solo|sola} si hace falta
spins a top on the table whenever a conversation drags || hace girar una peonza sobre la mesa cuando la conversación se arrastra
keeps score of every argument, and has never lost one || lleva la cuenta de todas las discusiones, y no ha perdido ninguna
juggles three apples when nervous, and drops them when very nervous || hace malabares con tres manzanas cuando está {nervioso|nerviosa}, y las deja caer cuando lo está mucho
# stories, gossip and talk
tells the same story to everyone, each time with a different ending || cuenta la misma historia a todos, cada vez con otro final
lowers {his|her} voice for the dullest news, to make it sound secret || baja la voz para las noticias más aburridas, para que parezcan secretas
starts a rumour for the pleasure of watching it come back changed || lanza un rumor por el gusto de verlo volver cambiado
never repeats gossip, only "what people say" || nunca repite chismes, solo «lo que dice la gente»
knows who is quarrelling with whom, and with what, down to the pots || sabe quién riñe con quién y por qué, hasta por las cacerolas
interrupts a good story to correct a date nobody cares about || interrumpe un buen cuento para corregir una fecha que a nadie le importa
laughs before the end of a joke and spoils it for everybody || se ríe antes del final del chiste y lo estropea para todos
tells tall tales about {his|her} adventures, and nobody has the heart to check || cuenta embustes sobre sus aventuras y nadie tiene valor para comprobarlos
speaks of dreadful things in a cheerful tone || habla de cosas terribles en tono alegre
embroiders every fact until it is a different fact || borda cada hecho hasta que es otro hecho
listens twice as long as {he|she} speaks and remembers three times as much || escucha el doble de lo que habla y recuerda el triple
sighs at the end of every tale, as though it were the last || suspira al final de cada relato, como si fuera el último
promises to tell the end of the story tomorrow, and never does || promete contar el final de la historia mañana, y no lo hace nunca
recounts events in the third person, as if they had happened to someone else || relata los hechos en tercera persona, como si le hubieran ocurrido a otro
keeps a list in {his|her} head of the gossip it would be rude to repeat, and repeats it || guarda en la cabeza una lista de los chismes que sería de mala educación repetir, y los repite
prefers news that is a month old, "when it has settled" || prefiere las noticias de hace un mes, «cuando ya han posado»
tells a tale of the wild hunt at every occasion, however cheerful || cuenta un cuento de la cacería salvaje en cada ocasión, por alegre que sea
comments on the weather as if it had been done to {him|her} personally || comenta el tiempo como si se lo hubieran hecho a él en persona
remembers jokes and forgets the people who told them || recuerda los chistes y olvida a quienes los contaron
sets every tale a hundred years back, to be safe from correction || sitúa todo cuento cien años atrás, para evitar que lo corrijan
asks for the news and then speaks for an hour without drawing breath || pide noticias y luego habla una hora sin tomar aire
# fears, dislikes and small phobias
will not cross a bridge while somebody else is on it || no cruza un puente mientras haya otra persona en él
cannot stand the sound of a spoon scraping a bowl || no soporta el sonido de una cuchara raspando un cuenco
is afraid of moths and has a speech ready to explain it || tiene miedo de las polillas y una explicación preparada
refuses to walk under ladders, scaffolds or low branches || se niega a pasar bajo escaleras, andamios o ramas bajas
cannot sleep in a room with an even number of windows || no puede dormir en una habitación con un número par de ventanas
fears the dark only when it is perfectly quiet || solo teme la oscuridad cuando hay un silencio absoluto
flinches at the sound of a dropped tray, even when it is far away || se sobresalta cuando cae una bandeja, aunque suene lejos
will not sit beside a mirror or a still pond || no se sienta junto a un espejo ni junto a un estanque quieto
dislikes the smell of fish, though {he|she} lives by the water || le desagrada el olor del pescado, aunque vive junto al agua
cannot look down from a height without gripping something || no puede mirar hacia abajo desde una altura sin agarrarse a algo
shudders at the word "tonight", for reasons never given || se estremece al oír la palabra «esta noche», por razones que nunca da
hates being touched on the shoulder from behind || odia que le toquen el hombro por detrás
cannot abide wet wool, and is cold and cross all winter || no soporta la lana mojada, y se pasa el invierno helado y de mal humor
hates thunder and hides beneath the table, where {he|she} sulks until it passes || detesta los truenos y se mete bajo la mesa, donde se enfurruña hasta que pasan
does not eat anything with more than two legs || no come nada que tenga más de dos patas
believes that bad news comes in threes and counts them carefully || cree que las malas noticias llegan de tres en tres y las cuenta con cuidado
runs from bees, wasps and honest compliments || huye de las abejas, de las avispas y de los elogios sinceros
cannot bear a door that does not quite close || no tolera una puerta que no cierra del todo
is uneasy near wells and always asks how deep they are || se inquieta junto a los pozos y siempre pregunta cuán hondos son
dreads the first frost, and talks of nothing else for a week before it || teme la primera helada y no habla de otra cosa durante la semana anterior
avoids narrow lanes after dusk, and says it is for the exercise || evita las callejas estrechas al anochecer, y dice que es por hacer ejercicio
will not touch a mirror that has been broken, even to carry it away || no toca un espejo roto, ni siquiera para llevárselo
dislikes whistling indoors and says so firmly || le disgusta silbar en casa y lo dice con firmeza
is frightened of geese, and has good reason, {he|she} claims || tiene pavor a los gansos, y razón de sobra, asegura
cannot stomach the smell of tallow, and yet burns it || no aguanta el olor del sebo y aun así lo quema
hates to be hurried and slows down in proportion || odia que le apremien y se vuelve más lento en proporción
dreads being the first to arrive and the last to leave || teme ser {el primero|la primera} en llegar y {el último|la última} en irse
fears that a good harvest will be paid for later || teme que una buena cosecha se pague más tarde
carries a charm against the evil eye and is embarrassed to be seen with it || lleva un amuleto contra el mal de ojo y le da vergüenza que se lo vean
trusts nothing sold in a closed box || no se fía de nada que se venda en una caja cerrada
refuses to ride any animal that has not first looked {him|her} in the eye || se niega a montar cualquier animal que antes no le haya mirado a los ojos
mistrusts anyone who does not like dogs, and very much anyone who does not like bread || desconfía de quien no quiere a los perros, y mucho más de quien no quiere al pan
is certain that sleeping at the foot of the bed brings misfortune || está {convencido|convencida} de que dormir con los pies hacia la cabecera trae desgracia
# pride, grudges and temper
keeps a list of insults in {his|her} head and checks it each morning || guarda una lista de agravios en la cabeza y la repasa cada mañana
forgives quickly and forgets never || perdona deprisa y no olvida jamás
never apologises first, but sends a gift || nunca pide perdón {el primero|la primera}, pero envía un regalo
nurses a grudge for decades and then cannot recall its cause || cultiva un rencor durante décadas y luego no recuerda su causa
blazes up like dry straw and is cold ash a moment later || se enciende como paja seca y un instante después es ceniza fría
takes offence at the offer of help, and again at the lack of it || se ofende si le ofrecen ayuda, y otra vez si no se la ofrecen
says "no harm done" through gritted teeth || dice «no ha pasado nada» entre dientes
returns every slight at exactly the same size, to the grain || devuelve cada desaire exactamente del mismo tamaño, al grano
will not be seen to hurry, even toward a fire || no consiente que {lo|la} vean apresurarse, ni siquiera hacia un incendio
refuses to have a likeness made, and is vexed when the painter takes {him|her} at {his|her} word || se niega a que le hagan un retrato, y se molesta cuando el pintor le toma la palabra
is proud of {his|her} callused hands and shows them to strangers || está {orgulloso|orgullosa} de sus manos encallecidas y las enseña a los extraños
never complains aloud, and has a very expressive back || nunca se queja en voz alta, y tiene una espalda muy expresiva
takes the last word as {his|her} own right || considera el derecho a la última palabra un asunto propio
gets quieter when angry, until nobody can hear a thing || se vuelve más {callado|callada} al enfadarse, hasta que no se oye nada
stands very straight when insulted and straighter still when {he|she} deserves it || se pone muy {recto|recta} cuando {lo|la} insultan y más aún cuando lo merece
tears up when scolded and then does the same thing again || se emociona cuando {lo|la} riñen y luego hace lo mismo otra vez
will never admit to a mistake before witnesses, only after they leave || nunca admite un error ante testigos, solo cuando se marchan
bears every misfortune with a silent shrug and every small ache with a sermon || soporta toda desgracia con un encogimiento de hombros y cada dolorcillo con un sermón
cannot lose a race, a bet or an argument without sulking for a day || no puede perder una carrera, una apuesta o una discusión sin enfurruñarse un día
turns every compliment into a challenge || convierte cada cumplido en un desafío
declines every honour three times, like a courtesy, and the fourth like a debt || rechaza cada honor tres veces, por cortesía, y la cuarta lo acepta como una deuda
makes a point of being late to anything that insults {him|her} by starting early || llega tarde a propósito a todo lo que le ofende por empezar temprano
is easily moved to anger and as easily moved out of it || se enoja con facilidad y con la misma facilidad se calma
holds that anyone who raises a voice has already lost || sostiene que quien levanta la voz ya ha perdido
turns pale instead of red when furious || se pone {pálido|pálida}, y no {rojo|roja}, cuando está {furioso|furiosa}
counts to ten in an unknown language when angry || cuenta hasta diez en una lengua desconocida cuando se enfada
calls everyone by a more formal name after a quarrel || llama a todos por un nombre más formal después de una riña
cools {his|her} temper by pacing a measured distance, to the step || enfría el genio caminando una distancia medida, al paso
never forgets a face, a debt or a slight, in that order || nunca olvida una cara, una deuda ni un desaire, por ese orden
# kindness, loyalty and small generosities
leaves the best piece of any meal on a neighbour's step, unseen || deja el mejor trozo de cada comida en el escalón de algún vecino, sin ser visto
shares everything but secrets and, now and then, a secret too || lo comparte todo menos los secretos y, de vez en cuando, también un secreto
nurses every stray, on the ground that somebody once did the same || cuida de todo animal sin dueño, porque alguien hizo lo mismo una vez
brings a basket to every doorstep where trouble has been || lleva una cesta a cada puerta donde ha habido una desgracia
walks a stranger the last half mile, whatever the hour || acompaña a un forastero la última media legua, a la hora que sea
gives up {his|her} seat so quickly that nobody sees it done || cede su asiento tan deprisa que nadie ve cómo
remembers what each friend cannot eat and cooks around it || recuerda lo que cada amigo no puede comer y cocina sorteándolo
stays to the end of every meeting, in case someone needs walking home || se queda hasta el final de cada reunión, por si alguien necesita que lo acompañen a casa
says "you did well" so seldom that people treasure it for years || dice «lo hiciste bien» tan rara vez que se guarda durante años
gives advice only if asked twice, and then at length || da consejo solo si se lo piden dos veces, y entonces con largueza
visits the sick with soup and leaves before the thanks || visita a los enfermos con sopa y se va antes de los agradecimientos
stands by a friend in the wrong, and says so to {his|her} face || respalda a un amigo que se equivoca, y se lo dice a la cara
mends what others have broken without remark, and lets them think it was never broken || arregla lo que otros han roto sin comentarlo, y deja que crean que nunca estuvo roto
finds a reason to praise even the burnt bread || encuentra un motivo para elogiar incluso el pan quemado
brings a spare cloak to every outing, and it always fits someone || lleva una capa de más a toda excursión, y siempre le sirve a alguien
believes every hard-luck story and gives something to each || se cree toda historia de mala suerte y da algo a cada una
smooths over a quarrel by saying the same thing to both sides, and meaning it || zanja una riña diciendo lo mismo a las dos partes, y lo dice en serio
will give a sleeping dog the best spot and a waking one the second best || da al perro dormido el mejor sitio y al despierto el segundo
asks a friend in trouble nothing and stays all night || no pregunta nada al amigo en apuros y se queda toda la noche
always takes the heavier end of whatever two are carrying || coge siempre el extremo más pesado de lo que llevan entre dos
waits at the door of those who are shy of knocking || espera ante la puerta de quienes les cuesta llamar
gives credit for other people's good thoughts, even when {he|she} had them first || reconoce los méritos de las buenas ideas ajenas, incluso cuando fue {él|ella} quien las tuvo primero
# plants, gardens and the fields
talks to the beans, the onions and the one rose, in that order of seriousness || habla con las alubias, las cebollas y el único rosal, por ese orden de seriedad
plants by the moon and curses it when the crop fails || siembra según la luna y la maldice cuando la cosecha falla
keeps a pot of mint on every sill, against flies and arguments || tiene una maceta de menta en cada alféizar, contra las moscas y las discusiones
cannot pass a weed without pulling it, even in someone else's garden || no puede pasar junto a una mala hierba sin arrancarla, aunque sea en el huerto ajeno
knows the name of every wildflower on the hill, and invents the ones {he|she} does not || sabe el nombre de cada flor silvestre de la colina, e inventa los que ignora
presses a leaf from every walk and keeps them in a sack || prensa una hoja de cada paseo y las guarda en un saco
collects seeds in {his|her} pockets and leaves a trail of small gardens behind || recoge semillas en los bolsillos y deja tras de sí un rastro de pequeños huertos
holds that a tree cut in anger will never burn well || sostiene que un árbol talado con rabia no arde bien nunca
prunes everything severely and wonders why it sulks || poda todo con severidad y se extraña de que se enfurruñe
waters at noon and defends it against all reason || riega a mediodía y lo defiende contra toda razón
grows only plants that are good to eat and bitter to look at || cultiva solo plantas buenas de comer y amargas de mirar
tests a melon by knocking, and a cabbage by listening || prueba un melón dando golpecitos, y una col, escuchándola
claims that the oldest oak in the valley whispers to {him|her} || afirma que el roble más viejo del valle le susurra
tends a single flowering tree with the care of a bedridden friend || cuida un solo árbol en flor con el esmero que se dedica a un amigo enfermo
predicts the first frost by the onion skins, and is wrong, loudly || predice la primera helada por la piel de las cebollas, y se equivoca, a gritos
would sooner lose a goat than a hedge || perdería antes una cabra que un seto
collects stones the shape of animals and arranges them in the garden || reúne piedras con forma de animal y las dispone en el huerto
makes a wish at every dandelion and blows too hard || pide un deseo ante cada diente de león y sopla demasiado fuerte
speaks to the weather and thanks the rain more warmly than the sun || habla al tiempo y da las gracias a la lluvia con más calor que al sol
carries a pocket of crumbs for the birds, and complains of their manners || lleva un bolsillo de migas para los pájaros y se queja de sus modales
refuses to tread on dewy grass, "out of respect" || se niega a pisar la hierba con rocío, «por respeto»
believes that moss tells the north and has often been wrong || cree que el musgo indica el norte y se ha equivocado a menudo
keeps bees, and hums to them, and is stung anyway || tiene abejas, les tararea y aun así {lo|la} pican
sniffs every flower as if it might be a different flower || huele cada flor como si pudiera ser otra
harvests a day too early rather than a day too late || cosecha un día antes y no un día después
names every tree in the orchard and laments the ones that fall || pone nombre a cada árbol del huerto y lamenta los que caen
says a good hedge is the best neighbour and acts accordingly || dice que un buen seto es el mejor vecino y obra en consecuencia
refuses to eat what {he|she} has not seen grow || se niega a comer lo que no ha visto crecer
touches the bark of every tree {he|she} passes, as if checking it is still there || toca la corteza de cada árbol que pasa, para comprobar que sigue ahí
fusses over a single marrow all summer, then gives it away || se desvive todo el verano por una sola calabaza y luego la regala
cannot see a blank patch of earth without planting something in it || no ve un trozo de tierra vacío sin plantar algo en él
# water, fire and light
tests the bath with an elbow, a toe and a prayer || prueba el baño con el codo, con un dedo del pie y con una plegaria
cannot walk past running water without trailing a hand in it || no puede pasar junto a agua corriente sin meter una mano
feeds the fire with small, whispered requests || alimenta el fuego con pequeñas peticiones susurradas
will not let a candle burn to the very end, "to leave the light some dignity" || no deja que una vela se consuma del todo, «para dejar a la luz su dignidad»
pokes the embers whenever a conversation lags || aviva las brasas cuando la conversación decae
throws a pinch of salt into every new fire || echa una pizca de sal en cada fuego nuevo
cannot sleep without a thread of light under the door || no puede dormir sin un hilo de luz bajo la puerta
turns toward the window whenever the sun comes out, mid-sentence || se vuelve hacia la ventana en cuanto sale el sol, a mitad de frase
blows on a cup of hot broth for so long that it goes cold || sopla una taza de caldo caliente tanto tiempo que se enfría
skips stones across any water and keeps a count that nobody believes || lanza piedras planas sobre cualquier agua y lleva una cuenta que nadie cree
picks the spot the smoke will never reach, and the smoke follows {him|her} || elige el sitio al que no llegará el humo, y el humo le sigue
cannot bear a drip, and will rise in the night to stop it || no soporta un goteo y se levanta de noche para detenerlo
washes {his|her} hands before every important talk and after every unpleasant one || se lava las manos antes de toda conversación importante y después de toda desagradable
sits beside the fire with eyes shut and tells you exactly how many logs remain || se sienta junto al fuego con los ojos cerrados y dice cuántos troncos quedan
believes a kettle watched will never boil, and so walks away from it || cree que el puchero vigilado nunca hierve, y por eso se aleja
leaves the last candle lit for "whoever is out late" || deja encendida la última vela «para quien ande fuera tarde»
sprinkles water on the threshold before a journey and after a return || rocía agua en el umbral antes de un viaje y tras un regreso
foretells {his|her} future in the smoke of the fire, but only on Tuesdays || predice su futuro en el humo del fuego, pero solo los martes
breathes on every window to draw a small face and wipes it quickly || empaña cada ventana para dibujar una carita y la borra deprisa
warms {his|her} hands by the fire and then declines to move for the rest of the evening || se calienta las manos junto al fuego y ya no se mueve el resto de la tarde
says every river has a mood and asks after it politely || dice que cada río tiene su humor y se informa de él con cortesía
carries a flask of spring water and sniffs the other kinds like wine || lleva un frasco de agua de manantial y huele las demás como si fueran vino
never boils more water than is needed, to the cupful || nunca hierve más agua de la necesaria, al vaso
gives every fire a name and a temper, and scolds it by name || da a cada fuego un nombre y un genio, y lo regaña por su nombre
says every lamp has its own character and will not borrow another's || dice que cada lámpara tiene carácter propio y no pide prestada la ajena
lets the sun set on every quarrel, and then starts it again at dawn || deja que el sol se ponga sobre cada riña, y la reanuda al alba
# the seasons, the sky and the weather
greets the first swallow as if it were a returning cousin || saluda a la primera golondrina como a un primo que vuelve
complains in summer of the heat and in winter of the cold, and has never been seen to enjoy either || se queja en verano del calor y en invierno del frío, y nunca se le ha visto disfrutar de ninguno
puts on a cloak at the first rumour of autumn || se pone la capa al primer rumor de otoño
swears the snow will come early, every year since forever || jura que la nieve llegará pronto, todos los años desde siempre
counts the stars on clear nights and begins again when interrupted || cuenta las estrellas en las noches claras y empieza de nuevo si la interrumpen
can tell rain by the way the cattle lie down, and is seldom believed || sabe anunciar la lluvia por cómo se tumba el ganado, y pocas veces le creen
hangs out the washing at the first hint of sun and brings it in at the first cloud || tiende la ropa al primer asomo de sol y la recoge a la primera nube
walks out into every storm, "to see what it wants" || sale a pasear en cada tormenta, «para ver qué quiere»
is happiest in a fog, and sullen in any brilliant sun || es más feliz con niebla, y está {hosco|hosca} bajo un sol brillante
claims to feel a change in the weather in {his|her} left knee, and is never wrong, just early || asegura notar el cambio de tiempo en la rodilla izquierda, y nunca se equivoca, solo se adelanta
dances at the first flake of snow and at the last || baila ante el primer copo de nieve y ante el último
says "spring is late" every spring, in the same tone of surprise || dice «la primavera se retrasa» cada primavera, con el mismo tono de sorpresa
sleeps with the window open in blizzards, "for the air" || duerme con la ventana abierta en las ventiscas, «por el aire»
keeps count of every red sunset and relates it to the next day's luck || lleva la cuenta de cada ocaso rojo y lo relaciona con la suerte del día siguiente
whistles for the wind in a calm and takes credit for any breeze || silba al viento cuando hay calma y se atribuye cualquier brisa
looks up at every flock of birds, whatever {he|she} is doing || alza la vista ante cada bandada de aves, haga lo que haga
treats the solstice as {his|her} own private feast and dresses accordingly || toma el solsticio por una fiesta propia y se viste en consecuencia
always has an opinion on the colour of the sky and holds it firmly || tiene siempre una opinión sobre el color del cielo y la defiende con firmeza
keeps a sharp eye on the moon and a sharper one on those who ignore it || vigila la luna con atención y a quienes la ignoran con más
believes that hail is a message, and has deciphered it differently every time || cree que el granizo es un mensaje, y lo ha descifrado distinto cada vez
# bread, broth, cups and the kitchen
tears bread rather than cutting it, and says the knife spoils the taste || parte el pan a mano y no con cuchillo, y dice que el filo le estropea el sabor
salts everything before tasting it and is offended if reminded || sala todo antes de probarlo y se ofende si se lo recuerdan
says grace in a mutter so quick that nobody can tell whom it is addressed to || bendice la mesa con un murmullo tan rápido que nadie sabe a quién va dirigido
eats the crust first, the middle last, and the best part never || come primero la corteza, la miga al final, y lo mejor nunca
stirs every pot in sight on the way past, whether it is {his|her} own or not || remueve todas las ollas que ve al pasar, sean suyas o no
cannot taste a soup without suggesting one more herb || no puede probar un caldo sin sugerir una hierba más
dips bread in everything, including things that are not meant to be dipped || moja pan en todo, también en lo que no se debe mojar
carries a small jar of honey and sweetens any drink without asking || lleva un tarrito de miel y endulza cualquier bebida sin preguntar
drinks from the bowl, not the cup, "for the warmth" || bebe del cuenco y no de la taza, «por el calor»
cooks the same three dishes with different names || cocina los mismos tres platos con nombres distintos
eats with the eyes shut, to concentrate || come con los ojos cerrados, para concentrarse
sniffs every dish before agreeing to eat it, and apologises || huele cada plato antes de aceptar comerlo, y pide perdón
sets a ladle of soup aside for a visitor who may call, and may not || aparta un cucharón de sopa por si viene una visita, que a veces no llega
dislikes cheese in every form and defends the dislike with passion || detesta el queso en todas sus formas y defiende esa aversión con pasión
turns a loaf three times on the table before cutting it || da tres vueltas a una hogaza sobre la mesa antes de cortarla
pours the first drop of every jug on the floor, "for whoever needs it" || vierte la primera gota de cada jarra en el suelo, «para quien la necesite»
keeps a pot of stew going all winter and adds to it daily || mantiene un puchero en la lumbre todo el invierno y le va añadiendo cada día
eats an apple core and all, and warns others against doing the same || se come la manzana con el corazón y todo, y advierte a otros que no lo hagan
counts the cherries on a plate before taking any || cuenta las cerezas de un plato antes de coger alguna
cannot resist a second helping and has a speech about it ready || no resiste repetir y tiene un discurso preparado para ello
tastes whatever is on offer at a feast and finishes none of it || prueba todo lo que se ofrece en una fiesta y no termina nada
leaves a crust on the windowsill for the birds, and chases off any who eat it || deja una corteza en el alféizar para los pájaros y espanta a los que se la comen
makes broth from anything, and gives it a name || hace caldo con cualquier cosa y le pone un nombre
refuses to eat standing, even when the house is on fire || se niega a comer de pie, aunque la casa se esté incendiando
sets great store by the first spoonful and disregards the rest || da mucha importancia a la primera cucharada y desprecia las demás
is convinced that onions cure everything from boredom to bad temper || está {convencido|convencida} de que la cebolla cura todo, del aburrimiento al mal genio
sips, never gulps, and looks at others who gulp with pity || bebe a sorbos, nunca de un trago, y mira con lástima a quien traga
makes a ceremony of pouring, and a longer one of refusing a refill || hace una ceremonia de servir, y otra más larga de rechazar que le llenen la copa
will drink any wine as long as it is called "a little thing from the valley" || bebe cualquier vino siempre que le llamen «una cosita del valle»
brews a bitter tea for every little trouble and drinks it with relish || prepara una infusión amarga para cada dolencia y la bebe con deleite
stops by every cook-stall and orders "whatever the cook is proudest of" || se detiene ante cada puesto de comida y pide «lo que más orgullo dé al cocinero»
leaves the table the moment the dishes appear, and returns once they are done || se levanta de la mesa en cuanto traen los platos y vuelve cuando ya están fregados
chooses the dish with the best name rather than the best smell || elige el plato con mejor nombre y no con mejor olor
can be bribed with a plum || se deja sobornar con una ciruela
puts a pinch of something secret in every pot and refuses to say what || echa una pizca de algo secreto en cada olla y se niega a decir qué es
carves a roast with the solemn air of a judge || trincha un asado con la solemnidad de un juez
saves the water of every boiled egg for the garden || guarda el agua de cada huevo cocido para el huerto
will not eat or drink anything blue, "on principle" || no come ni bebe nada azul, «por principio»
# herbs, remedies and folk belief
chews a sprig of rosemary for every doubt and has plenty of sprigs || masca una ramita de romero por cada duda y le sobran ramitas
wears a clove of garlic round the neck against nightmares || lleva un diente de ajo al cuello contra las pesadillas
swears by a salve of lard and nettles for every complaint || jura por un ungüento de manteca y ortigas para cualquier dolencia
drinks nettle tea at dawn and sneers at those who prefer sleep || bebe infusión de ortiga al alba y se burla de quienes prefieren dormir
carries a pouch of dried lavender and sniffs it before every difficult meeting || lleva una bolsita de lavanda seca y la huele antes de cada reunión difícil
treats every headache with a cold cloth and a long story || trata cada dolor de cabeza con un paño frío y una larga historia
rubs a copper coin on every wart, bruise and bad mood || frota una moneda de cobre en cada verruga, cardenal y mal humor
distrusts anything that tastes pleasant and is described as medicine || desconfía de todo lo que sabe bien y se llama medicina
puts a spoon of honey in the ear of anyone who is deaf to reason || pone una cucharada de miel en la oreja de quien está sordo a la razón
sleeps with a sprig of mugwort under the pillow for dreams || duerme con una ramita de artemisa bajo la almohada para soñar
cures hiccups by frightening people, and frightens them often || cura el hipo asustando a la gente, y la asusta a menudo
believes the first egg of spring brings luck and treats it accordingly || cree que el primer huevo de primavera trae suerte y lo trata en consecuencia
hangs a bunch of thyme to dry above every bed || cuelga un manojo de tomillo a secar sobre cada cama
swears by fresh air, fresh water and fresh gossip || jura por el aire fresco, el agua fresca y los chismes frescos
mixes a draught from the weeds of the roadside and gives it to guests || mezcla un brebaje con las malas hierbas del camino y se lo da a las visitas
keeps a stone with a hole in it to see through, "just in case" || guarda una piedra agujereada para mirar a través, «por si acaso»
chews a clove after every meal and offers one to everybody || masca un clavo tras cada comida y ofrece uno a todos
claims a pinch of salt in the pocket keeps witches away, and keeps a handful || asegura que una pizca de sal en el bolsillo ahuyenta a las brujas, y lleva un puñado
tells the weather by the smell of the herb garden || sabe el tiempo por el olor del huerto de hierbas
gives a lemon to anyone who looks pale and a sermon to anyone who looks pleased || da un limón a quien tiene mala cara y un sermón a quien tiene buena
# the crafts and the habits of the hand
tests every tool by dropping it, once, from a certain height || prueba cada herramienta dejándola caer una vez desde cierta altura
cleans a blade before and after use, and once more for luck || limpia una hoja antes y después de usarla, y otra vez por si acaso
cannot start any task without first arranging the tools by size || no puede empezar ninguna tarea sin ordenar antes las herramientas por tamaño
knocks three times on anything {he|she} has built, to see that it answers || golpea tres veces lo que ha construido, para ver si responde
sharpens the same knife every evening, to the point of worry || afila el mismo cuchillo cada tarde, hasta preocupar
talks to the loom, the anvil or the wheel as to an unruly horse || habla al telar, al yunque o a la rueda como a un caballo rebelde
cannot leave a loose thread, a loose nail or a loose tongue alone || no puede dejar en paz un hilo suelto, un clavo suelto ni una lengua suelta
insists the old tools are better, and has the scars to prove it || insiste en que las herramientas antiguas son mejores, y tiene las cicatrices que lo prueban
sketches in the dust with a stick whatever {he|she} is trying to explain || dibuja en el polvo con un palo lo que intenta explicar
puts a tiny, secret flourish on every piece of work || deja en cada obra un pequeño floreo secreto, como una marca
oils every hinge in passing, even those of a stranger's gate || engrasa toda bisagra que encuentra, incluso la de la verja de un extraño
whittles while thinking and leaves a neat pile of shavings behind || talla madera mientras piensa y deja un montoncito de virutas
will not begin a job on a Friday, or finish one on a Thursday || no empieza un trabajo en viernes ni lo termina en jueves
says "measure twice" and then measures four times || dice «mide dos veces» y luego mide cuatro
leaves one small flaw in everything made, "so as not to offend the gods" || deja un pequeño defecto en cada pieza, «para no ofender a los dioses»
rubs the head of a hammer for luck before every blow of the day || frota la cabeza del martillo para dar suerte antes de cada golpe del día
saves every nail, scrap and offcut "for later", and never finds a later || guarda cada clavo, retal y recorte «para luego», y nunca llega el luego
cuts a loaf, a plank or a rope with the same quick stroke || corta una hogaza, un tablón o una cuerda con el mismo golpe rápido
spits on {his|her} hands before a heavy task, and sometimes forgets the task || se escupe en las manos antes de una faena pesada, y a veces olvida la faena
fixes whatever is broken in a friend's house before sitting down || arregla todo lo roto en casa de un amigo antes de sentarse
works best at night, by lantern, and complains of it by day || trabaja mejor de noche, a la luz de un farol, y se queja de ello de día
whets {his|her} scythe with such a rhythm that the whole field slows to listen || afila su guadaña con tal ritmo que todo el campo aminora para escuchar
ties knots of a kind that nobody else knows and that never slip || hace nudos de una clase que nadie más conoce y que no se sueltan nunca
stands back from a finished piece, squints, and starts again || se aparta de una pieza terminada, entorna los ojos y empieza de nuevo
hums a different tune for each trade, and mixes them when tired || tararea una melodía distinta para cada oficio, y las mezcla cuando está {cansado|cansada}
keeps all the offcuts of leather and makes something odd of them yearly || guarda todos los recortes de cuero y hace con ellos algo extraño cada año
praises the work of others by criticising it thoroughly, then fixing it || elogia el trabajo ajeno criticándolo a fondo y luego arreglándolo
wraps every tool in the same worn rag, and knows each by the feel || envuelve cada herramienta en el mismo trapo gastado y las distingue al tacto
passes a finger over every surface before declaring it sound || pasa un dedo por cada superficie antes de declararla en buen estado
dyes {his|her} fingertips with the trade and is proud of the stains || se tiñe las yemas de los dedos con el oficio y presume de las manchas
turns work down with the same words each time: "not this season" || rechaza trabajos con las mismas palabras siempre: «esta temporada no»
invents small tools nobody needs and gives them away || inventa pequeñas herramientas que nadie necesita y las regala
begins every task by clearing the table, and sometimes ends there || empieza cada tarea despejando la mesa, y a veces acaba ahí
takes the long way round to a job so as to pass a favourite tree || da un rodeo hacia el trabajo para pasar junto a un árbol favorito
# mind, curiosity and odd opinions
asks "why" so often that even the answers grow tired || pregunta «por qué» con tanta frecuencia que hasta las respuestas se cansan
changes {his|her} mind in the middle of a sentence and finishes both || cambia de opinión a mitad de una frase y termina las dos
lies awake planning what to say to people {he|she} will never meet || se desvela planeando qué decir a gente que no conocerá nunca
believes there is a rule for everything and invents one when stuck || cree que hay una regla para todo e inventa una cuando se atasca
is certain the world is a little smaller each year, and measures it || está {seguro|segura} de que el mundo se hace un poco más pequeño cada año, y lo mide
takes every question as a riddle and every riddle as an insult || toma cada pregunta por un acertijo y cada acertijo por un insulto
holds firm opinions about cheese, dogs and the proper way to knock || tiene opiniones firmes sobre el queso, los perros y la forma correcta de llamar a una puerta
is sure that everyone is secretly planning a surprise || está {seguro|segura} de que todo el mundo prepara en secreto una sorpresa
wonders aloud what the animals are thinking and has ready answers || se pregunta en voz alta qué piensan los animales y tiene respuestas listas
cannot bear a puzzle left unsolved and carries it around for days || no soporta un enigma sin resolver y lo lleva consigo durante días
explains the obvious in great detail and skips the difficult part || explica lo obvio con todo detalle y se salta la parte difícil
is a great believer in omens, as long as they say what {he|she} hoped || cree mucho en los presagios, siempre que digan lo que esperaba
keeps a few well-polished opinions and trots them out on cue || tiene unas pocas opiniones bien pulidas y las saca a pasear a la menor ocasión
cannot understand why anyone would rather go than stay, and says so || no entiende que alguien prefiera marcharse a quedarse, y lo dice
adores a rumour about far-off places and believes none about near ones || adora un rumor sobre lugares lejanos y no cree ninguno de los cercanos
is amazed by something new each day and recovers quickly || se asombra de algo nuevo cada día y se recupera deprisa
says "it could be worse" and then explains exactly how || dice «podría ser peor» y luego explica con detalle cómo
looks things up in {his|her} memory and gets them slightly wrong, with confidence || busca las cosas en la memoria y las recuerda algo mal, con seguridad
will argue the opposite of whatever is said, just to hear the answer || sostiene lo contrario de lo que se dice, solo por oír la respuesta
thinks aloud in a whisper and is startled to be answered || piensa en voz baja y se sobresalta cuando le contestan
works out the odds of everything, and then ignores them || calcula las probabilidades de todo y luego las ignora
is not at all curious, and takes pride in it || no siente la menor curiosidad, y se enorgullece de ello
finds the best idea of the day just as sleep arrives, and loses it || tiene la mejor idea del día justo cuando llega el sueño, y la pierde
# hats, shoes, cloaks and small adornments
wears a hat indoors and out, and removes it only to be rude || lleva sombrero dentro y fuera, y solo se lo quita para ser grosero
ties a bit of red wool round one wrist and replaces it each spring || se ata un hilo de lana roja a una muñeca y lo cambia cada primavera
polishes the same pair of boots every morning and wears another || lustra el mismo par de botas cada mañana y se pone otro
wears one earring, "to balance the other ear" || lleva un solo pendiente, «para equilibrar la otra oreja»
tucks a sprig of something green behind one ear, whatever the season || se pone detrás de una oreja una ramita verde, sea cual sea la estación
fastens a cloak with the wrong pin and thus is recognised || se abrocha la capa con el alfiler equivocado y así {lo|la} reconocen
wears gloves to meet strangers and takes them off to say goodbye || lleva guantes para recibir a los extraños y se los quita para despedirlos
keeps a tiny bell on the hem of a sleeve so that people can hear {him|her} coming || lleva una campanilla en el borde de una manga para que {lo|la} oigan llegar
wears a scarf in every weather and takes it off for no one || lleva bufanda con cualquier tiempo y no se la quita ante nadie
dresses entirely in one colour, down to the buttons || se viste de un solo color, hasta los botones
has a belt so wide that {he|she} hangs half a household on it || tiene un cinturón tan ancho que cuelga de él media casa
darns {his|her} own stockings with bright thread, on purpose || zurce sus propias medias con hilo vistoso, a propósito
shows off a pair of fine shoes only to the grass, and goes barefoot in the lane || luce un par de zapatos finos solo ante la hierba, y va {descalzo|descalza} por el callejón
wears the same cloak summer and winter and explains it differently each time || lleva la misma capa en verano y en invierno y lo explica distinto cada vez
slips a pebble into each shoe in the morning "to remember the road" || se mete una piedrecita en cada zapato por la mañana «para acordarse del camino»
braids and unbraids {his|her} hair as the conversation changes || se trenza y destrenza el pelo según cambia la conversación
keeps a clean handkerchief in each sleeve and has never been seen to use one || guarda un pañuelo limpio en cada manga y nunca se le ha visto usar ninguno
tucks the trousers into the boots in dry weather and out of them in wet || se mete los pantalones en las botas con tiempo seco y los saca con lluvia
always carries a small comb, for hair and for beards and for splinters || lleva siempre un peine pequeño, para el pelo, la barba y las astillas
wears a feather in the cap and names it after whoever last offended {him|her} || lleva una pluma en el gorro y le pone el nombre de quien le ofendió por última vez
has a fondness for fringes and tassels that people find alarming || tiene debilidad por los flecos y las borlas, y alarma a la gente
puts on a clean shirt for every important meeting and a dirty one for every important decision || se pone una camisa limpia para cada reunión importante y una sucia para cada decisión importante
sews pockets into every garment, and loses things in all of them || cose bolsillos en cada prenda y pierde cosas en todos
wears a patched cloak with pride and a new one with suspicion || lleva una capa remendada con orgullo y una nueva con recelo
keeps {his|her} sleeves rolled to the elbow in all weathers, in all company || lleva las mangas remangadas hasta el codo en cualquier clima y ante cualquier compañía
smooths {his|her} clothes with both hands before each word of importance || se alisa la ropa con las dos manos antes de cada palabra importante
wears a ribbon in the hair that changes colour with the news || lleva un lazo en el pelo que cambia de color con las noticias
wears one glove and loses the other on purpose || lleva un solo guante y pierde el otro a propósito
declares that every garment {he|she} owns is a "traveller's coat" || declara que cada prenda que posee es un «abrigo de viajero»
is never seen without a buttonhole flower, fresh or otherwise || nunca se le ve sin una flor en el ojal, fresca o no
# the senses: noise, smell and touch
cannot bear a creaking floor and walks the boards in the dark to find it || no soporta un suelo que cruje y recorre las tablas a oscuras para encontrar cuál es
smells the air before entering any room and reports on it || huele el aire antes de entrar en cualquier sala e informa de lo que huele
sniffs a stranger's hand to learn the trade || huele la mano de un extraño para averiguar su oficio
covers one ear when listening carefully, which only makes it worse || se tapa una oreja para escuchar con atención, lo que solo empeora las cosas
feels the wall with a palm on entering a house, to learn its mood || toca la pared con la palma al entrar en una casa, para conocer su ánimo
cannot stand silence and fills it with a tapping foot || no soporta el silencio y lo llena con el pie que marca el compás
has a great ear for a tune that is off and a dull one for a lie || tiene un gran oído para una melodía desafinada y mal oído para una mentira
sleeps with a rag over the eyes, on principle, even at noon || duerme con un trapo sobre los ojos, por principio, hasta a mediodía
tastes the air before a storm and tells everyone what it tastes of || prueba el aire antes de una tormenta y dice a todos a qué sabe
runs a thumb along the edge of every table, as if checking for woodworm || pasa el pulgar por el borde de cada mesa, como si buscara carcoma
recoils from strong scents and from honest sweat in the same way || retrocede ante los perfumes fuertes y el sudor honrado por igual
loves the feel of cold stone under bare feet || ama el tacto de la piedra fría bajo los pies descalzos
knows each door in the place by its creak and greets them || conoce cada puerta del lugar por su crujido y las saluda
lifts a finger to the wind to know where the others have gone || levanta un dedo al viento para saber adónde han ido los demás
turns toward a distant bell and stays turned until it stops || se vuelve hacia una campana lejana y se queda así hasta que cesa
pinches the bridge of the nose when somebody speaks too loudly || se pellizca el puente de la nariz cuando alguien habla demasiado alto
slows at every bakery door for a sniff and a sigh || aminora el paso ante cada puerta de panadería para olfatear y suspirar
winces at the sound of chalk, slate or a badly tuned string || se encoge ante el sonido de la tiza, la pizarra o una cuerda desafinada
likes the smell of horses, of leather and of old wood in that order || le gusta el olor de los caballos, del cuero y de la madera vieja, por ese orden
rubs cloth between finger and thumb before saying anything about its owner || frota una tela entre los dedos antes de decir nada de su dueño
keeps a small flask of strong scent for passing unpleasant corners || guarda un frasquito de perfume fuerte para pasar ciertas esquinas desagradables
wakes at the slightest noise and sleeps through any thunder || despierta al menor ruido y duerme con cualquier trueno
goes quiet when it snows, as if the snow had been told a secret || se queda {callado|callada} cuando nieva, como si a la nieve le hubieran contado un secreto
# the beasts, birds and creatures about
feeds the crows first and the hens afterwards, in case of retaliation || da de comer a los cuervos antes que a las gallinas, por si hay represalias
is followed everywhere by a cat that is not {his|her} own || {lo|la} sigue a todas partes un gato que no es suyo
talks to {his|her} horse in a language {he|she} claims is the animal's own || habla a su caballo en una lengua que dice ser la del animal
tells the age of a goat by its stare and is usually off by years || sabe la edad de una cabra por su mirada y casi siempre yerra por años
keeps a hen indoors, calls it "the lodger" and defends its rights || tiene una gallina en casa, la llama «la huésped» y defiende sus derechos
stops for every stray dog to give it a name || se detiene ante cada perro callejero para ponerle nombre
imitates the call of an owl so well that real owls answer || imita el reclamo de un búho tan bien que los búhos de verdad le contestan
is on bad terms with every goose for miles || está a malas con todos los gansos en varias leguas
whistles for the dogs at dusk and counts them as they come || silba a los perros al anochecer y los cuenta según llegan
believes that a black cat on the left is lucky and on the right a nuisance || cree que un gato negro a la izquierda trae suerte y a la derecha molestias
lets any bird in the house and insists it is a good omen || deja entrar a cualquier pájaro en la casa y asegura que es buen presagio
salutes magpies with a bow, one for sorrow and two for joy || saluda a las urracas con una reverencia, una por la pena y dos por la alegría
keeps a toad in the cellar and treats it as a lodger of high standing || tiene un sapo en la bodega y lo trata como a un huésped de rango
speaks of {his|her} mule as though it had an opinion on every matter || habla de su mula como si tuviera opinión sobre cualquier asunto
spooks horses wherever {he|she} goes, and is hurt by it || espanta a los caballos dondequiera que va, y se siente {herido|herida}
steps carefully around snails, ants and sleeping beetles || esquiva con cuidado a los caracoles, las hormigas y los escarabajos dormidos
can summon a particular kind of bird by whistling, and has no use for it || sabe llamar a cierta clase de pájaro silbando, y no le sirve para nada
has been bitten by every kind of dog and holds no grudge || {lo|la} han mordido perros de todas las clases y no guarda rencor
wonders aloud whether the fish are listening || se pregunta en voz alta si los peces escuchan
carries a lark's feather as a charm against the morning || lleva una pluma de alondra como amuleto contra la mañana
is certain that bees know everyone's secrets and keeps them informed || está {seguro|segura} de que las abejas conocen los secretos de todos y las mantiene informadas
stops at every spiderweb to admire the workmanship || se para ante cada telaraña para admirar la labor
tells the hens of every bit of news before telling the neighbours || cuenta cada novedad a las gallinas antes que a los vecinos
keeps a lame crow and feeds it better than {himself|herself} || cuida a un cuervo cojo y lo alimenta mejor que a sí {mismo|misma}
# charms, omens and the small powers
leaves a saucer of milk on the doorstep for the little folk and drinks it if they do not || deja un platito de leche en el umbral para la gente menuda y se la bebe si no viene
touches iron whenever the fair folk are mentioned || toca hierro cada vez que se menciona a las hadas
wears a knot of grass round a finger, tied by the wise woman of the next valley || lleva un nudo de hierba en un dedo, atado por la sabia del valle vecino
whispers a name to every new well before drinking from it || susurra un nombre ante cada pozo nuevo antes de beber
will not whistle at night, lest something whistle back || no silba de noche, no sea que algo le responda
always steps first with the right foot over a new threshold || pone siempre primero el pie derecho al cruzar un umbral nuevo
believes a dream told before breakfast comes true, and tells it afterwards || cree que un sueño contado antes del desayuno se cumple, y lo cuenta después
hangs a sprig of rowan above the door and renews it at midsummer || cuelga una ramita de serbal sobre la puerta y la renueva en pleno verano
thanks the old gods for small mercies, and the new ones for large ones || da gracias a los dioses antiguos por las pequeñas mercedes y a los nuevos por las grandes
buries a coin under every new building {he|she} enters, as a courtesy to the ground || entierra una moneda bajo cada edificio nuevo en el que entra, como cortesía a la tierra
turns round three times before sitting in a strange place, "to ask the place's leave" || da tres vueltas antes de sentarse en un lugar extraño, «para pedirle permiso»
avoids the third step of any stair, as unlucky || evita el tercer escalón de cualquier escalera, por funesto
names the face on every coin out loud before passing it on || nombra en voz alta el rostro de cada moneda antes de gastarla
keeps a feather from the first bird heard each year || guarda una pluma del primer pájaro que oye cada año
speaks of the moon as a lady and apologises when it is behind clouds || habla de la luna como de una dama y se disculpa cuando se oculta tras las nubes
swears the fog is a creature, and gives it a wide berth || jura que la niebla es un animal y la evita con mucha holgura
asks the wind's leave before putting the washing out in it || pide permiso al viento antes de sacar la ropa al aire en él
nods to every standing stone in the hills, and the hills nod back, {he|she} says || saluda con la cabeza a cada piedra en pie de las colinas, y las colinas contestan, dice
sets a cup of ale at the foot of a particular tree on every feast day || pone una copa de cerveza al pie de cierto árbol en cada día de fiesta
is sure that a bell cracked in the night has said something, and puzzles over what || está {seguro|segura} de que una campana quebrada en la noche ha dicho algo, y se desvela pensando qué
speaks to the dawn in a language of {his|her} own devising || habla al amanecer en una lengua de su invención
draws a circle in ash round the bed on the longest night || traza un círculo de ceniza alrededor de la cama en la noche más larga
refuses to sit thirteen at a table, and sends someone away if needs be || se niega a sentarse trece a la mesa, y despide a alguien si hace falta
knocks on the wood of a table when anything good is said || golpea la madera de la mesa cuando se dice algo bueno
blows out a candle only with a murmur, "so the flame is not surprised" || apaga una vela solo con un murmullo, «para que la llama no se sorprenda»
keeps a snake's shed skin in a box and shows it to the doubtful || guarda en una caja la piel de una serpiente y se la enseña a los escépticos
puts a thread of red silk in the lining of every cloak against ill luck || cose un hilo de seda roja en el forro de cada capa contra la mala suerte
says a short rhyme to the road whenever it begins to rain || dice una breve rima al camino cuando empieza a llover
steps round shadows of crossed beams, as if they were traps || esquiva las sombras de vigas cruzadas como si fueran trampas
swears that the third cock crow is a different bird || jura que el tercer canto del gallo es otro pájaro
counts the stars of a certain constellation each night and is always one off || cuenta cada noche las estrellas de cierta constelación y siempre le sale una de más
holds that travelling spirits keep to one side of the road, and walks the other || sostiene que los espíritus viajeros van por un lado del camino, y va por el otro
lights a lamp for whoever may be lost on the marsh || enciende una lámpara por quien pueda estar perdido en la ciénaga
# the hours of the day, the body and its small moods
rises before the cock and reminds it of the fact || se levanta antes que el gallo y se lo recuerda
is never so cheerful as in the hour before sunrise || nunca está tan alegre como en la hora previa al amanecer
falls asleep in the middle of any sentence, even {his|her} own || se duerme a mitad de cualquier frase, incluso la propia
wakes at the same hour each night and sits by the window until dawn || despierta a la misma hora cada noche y se sienta junto a la ventana hasta el alba
naps at noon with a hat over the face and snores in a chosen key || duerme la siesta a mediodía con un sombrero en la cara y ronca en una tonalidad elegida
talks in {his|her} sleep, and answers when spoken to || habla en sueños y contesta cuando le hablan
believes that the best thoughts come on a full stomach, and tests it often || cree que las mejores ideas llegan con el estómago lleno, y lo comprueba a menudo
stretches like a cat on rising and emits the same low sound || se estira como un gato al levantarse y suelta el mismo sonido hondo
hates mornings with a purity that is almost worthy of praise || odia las mañanas con una pureza casi admirable
yawns when other people tell a story, and so does everyone else || bosteza cuando otros cuentan una historia, y todos los demás también
goes pale at the sight of {his|her} own blood, and is the first to run to help with another's || palidece al ver su propia sangre, y es {el primero|la primera} en acudir ante la de otro
cannot stay still while others are working, but is useless when asked to help || no puede estarse {quieto|quieta} mientras otros trabajan, pero no sirve de nada cuando le piden ayuda
sneezes in threes and counts the number aloud || estornuda de tres en tres y cuenta el número en voz alta
catches every cold going, and gives lectures on how to avoid them || coge todos los resfriados que hay, y da conferencias sobre cómo evitarlos
suffers a different ache each day and lists them, in order, to anyone || sufre un dolor distinto cada día y los cuenta, en orden, a cualquiera
has an iron stomach and a gentle heart, and neither is ever consulted || tiene un estómago de hierro y un corazón tierno, y a ninguno se le consulta nunca
drinks a glass of cold water in a single gulp and sighs like a sage || bebe un vaso de agua fría de un trago y suspira como {un sabio|una sabia}
cracks every knuckle before starting, even when asked not to || hace crujir cada nudillo antes de empezar, aunque le pidan que no
leaves the table the minute {he|she} has eaten and returns for a nap || deja la mesa en cuanto ha comido y vuelve a echar una cabezada
gets so absorbed in thought that the soup cools beyond saving || se absorbe tanto en sus pensamientos que la sopa se enfría sin remedio
pretends to sleep through every sermon and listens to all of it || finge dormir durante todo sermón y lo escucha entero
takes the same walk after supper every night and nods at the same trees || da el mismo paseo tras la cena cada noche y saluda a los mismos árboles
sits down rarely, and never when there is a chair || se sienta rara vez, y nunca cuando hay una silla
is never ill, and says so, and is ill the next morning || no enferma nunca, y lo dice, y a la mañana siguiente cae {enfermo|enferma}
works in short bursts and rests in long ones || trabaja en ráfagas cortas y descansa en largas
sleeps on the roof in summer and under the table in winter || duerme en el tejado en verano y bajo la mesa en invierno
rubs {his|her} eyes whenever a decision is asked and gives the opposite answer || se frota los ojos cuando le piden una decisión y da la respuesta contraria
keeps no clock, and is never late nor early, only exactly as the day demands || no tiene reloj, y nunca llega tarde ni temprano, solo cuando el día lo pide
# humour, teasing and the company of others
teases people so gently that they thank {him|her} || bromea con tanta suavidad que se lo agradecen
laughs at the wrong moment and then explains the right one || se ríe en el momento equivocado y luego explica cuál era el bueno
makes the same pun to every new face and enjoys it more each time || hace el mismo juego de palabras a toda cara nueva y lo disfruta más cada vez
says dreadful things in a kind voice and kind things in a dreadful one || dice cosas terribles con voz amable y cosas amables con voz terrible
holds a straight face while telling the broadest lie in the room || mantiene la cara seria al contar la mentira más gorda de la sala
cannot tell a joke without laughing first, and must start over || no puede contar un chiste sin reírse antes, y tiene que empezar de nuevo
pretends not to understand any joke at {his|her} own expense || finge no entender ninguna broma a su costa
mimics people's walks behind their backs, remarkably well || imita el andar de la gente a sus espaldas, extraordinariamente bien
hides under the table whenever someone comes to collect, and is good at it || se esconde bajo la mesa cuando alguien viene a cobrar, y lo hace bien
will do anything for a laugh and often does || haría cualquier cosa por una risa, y a menudo la hace
wears a solemn face at feasts and a merry one at burials || pone cara solemne en los banquetes y alegre en los entierros
makes friends with anyone who laughs at {his|her} jokes, and keeps them for life || se hace {amigo|amiga} de cualquiera que se ría de sus bromas, y lo conserva toda la vida
tells the same riddle all year and refuses to give the answer || cuenta el mismo acertijo todo el año y se niega a dar la solución
calls everything "the best in the valley", including the worst || lo llama todo «lo mejor del valle», incluso lo peor
takes a joke so seriously that it ends in a quarrel || se toma una broma tan en serio que acaba en riña
laughs in a very small voice and is embarrassed to be heard || ríe con una vocecita y se avergüenza de que le oigan
points at things with the wrong hand and denies it || señala las cosas con la mano equivocada y lo niega
never finishes a sentence if the second half would be unkind || nunca termina una frase si la segunda mitad iba a ser cruel
falls silent when others quarrel, and speaks only in the pause || calla cuando otros riñen, y habla solo en la pausa
sits where {he|she} can see everyone's faces and watches them all || se sienta donde puede ver la cara de todos y los vigila a todos
makes room on the bench for anyone, then complains of the crowding || hace sitio en el banco a cualquiera, y luego se queja del apretujón
greets a long argument as an old friend || recibe una larga discusión como a un viejo amigo
is the first to leave a quarrel and the last to stop thinking about it || es {el primero|la primera} en abandonar una riña y {el último|la última} en dejar de pensar en ella
brings a story to every gathering and takes the stage for it || lleva un cuento a cada reunión y se sube al estrado para contarlo
laughs at bad news, from nerves, and is mortified afterward || se ríe de las malas noticias, por nervios, y luego se muere de vergüenza
never speaks first in company and never leaves last || nunca habla primero en compañía ni se va {el último|la última}
tells everyone that {he|she} is bad at telling stories and is good at it || dice a todos que cuenta mal las historias, y las cuenta bien
laughs a half-beat late and makes everyone wonder what {he|she} knows || ríe medio compás tarde y hace que todos se pregunten qué sabe
keeps the peace by agreeing with the last person who spoke || mantiene la paz dando la razón a la última persona que habló
introduces every old story with the words "this will amuse you" || presenta cada historia vieja con las palabras «esto te va a divertir»
# vanities, keepsakes and things kept close
keeps a pebble from every place {he|she} has been, labelled by smell || guarda una piedra de cada lugar al que ha ido, reconocible por el olor
carries a small mirror and checks it before every serious word || lleva un espejito y lo mira antes de cada palabra seria
wears a necklace of beads, one for each failed plan || lleva una gargantilla de cuentas, una por cada plan fracasado
keeps a drawer of keys to locks that no longer exist || guarda un cajón de llaves de cerraduras que ya no existen
hoards bottle stoppers, bone buttons and odd gloves || atesora tapones de botella, botones de hueso y guantes desparejados
takes great pride in a walking stick that has never held {his|her} weight || se enorgullece de un bastón que nunca ha cargado con su peso
wears a lock of hair in a locket and denies it belongs to anyone || lleva un mechón de pelo en un medallón y niega que sea de alguien
treats a well-made spoon like a jewel and carries it everywhere || trata una cuchara bien hecha como una joya y la lleva a todas partes
keeps the first coin earned in a pouch round the neck || guarda la primera moneda ganada en una bolsita al cuello
has a treasured shell that "still sounds of the sea", it is claimed || tiene una caracola preciada que «todavía suena a mar», dice
insists on one chair as {his|her} own wherever {he|she} goes || exige una silla como propia dondequiera que va
carries a bag of the soil of a place that is gone || lleva un saquito con la tierra de un lugar que ya no existe
owns a very fine knife and uses a blunt one for everything || tiene un cuchillo finísimo y usa uno romo para todo
keeps a small stone from the day of every great decision || conserva una piedrecita del día de cada gran decisión
carries a scrap of red cloth, never explained, always dusted off || lleva un retal rojo, nunca explicado y siempre sacudido
has a coat with a hidden pocket that holds a single, perfect apple || tiene un abrigo con un bolsillo oculto en el que guarda una manzana perfecta
calls the dullest trinket "my best friend" and is believed || llama «mi mejor amigo» a la baratija más aburrida y se lo creen
polishes a brass button every evening as others pray || lustra un botón de latón cada noche, como otros rezan
keeps a bowl of nuts on the table and cracks them at every difficulty || tiene un cuenco de nueces en la mesa y las parte ante cada dificultad
dusts a single shelf of curiosities and lets the rest of the house go || quita el polvo a una sola estantería de curiosidades y deja que el resto de la casa se pierda
has a pet name for every tool, and calls the tools by it in company || tiene un apodo para cada herramienta, y las llama por él delante de todos
wears an old badge of some forgotten guild and refuses to say which || lleva una insignia vieja de un gremio olvidado y se niega a decir cuál
prefers a bad copy of a good thing to the good thing itself || prefiere una mala copia de algo bueno al original
keeps a sling, a toy sword and a spinning top "for the visitors" || guarda una honda, una espada de juguete y una peonza «para las visitas»
cherishes a chipped bowl above all the unchipped ones || aprecia un cuenco desportillado por encima de todos los enteros
refuses to part with any rope, however short, "for what it might yet tie" || se niega a deshacerse de ninguna cuerda, por corta que sea, «por lo que aún pueda atar»
# habits of a day, a week and a year
rises at the first light and goes to bed at the last, and calls it a rest || se levanta con la primera luz y se acuesta con la última, y lo llama descansar
does the washing on the same weekday for decades and resents any other || hace la colada el mismo día de la semana desde hace décadas y se ofende si otro la hace
visits the same spot on the hill every dusk and says nothing of it || visita el mismo rincón de la colina cada anochecer y no dice nada de ello
takes a different path to work each day, to deceive whoever might follow || toma un camino distinto al trabajo cada día, para despistar a quien lo siga
marks every season's turn with a small feast for one || marca cada cambio de estación con una pequeña fiesta para una sola persona
starts each week with a large plan and ends it with a small apology || empieza cada semana con un gran plan y la acaba con una pequeña disculpa
rises at dawn to watch the sun, and complains that it is late || se levanta al alba para ver el sol, y se queja de que llega tarde
takes the last day of every month as a day of rest for the spirit || toma el último día de cada mes como un día de descanso del espíritu
bathes only on the longest day and the shortest, and is firm about it || se baña solo el día más largo y el más corto, y es firme en ello
works till the lamp sputters and a little longer || trabaja hasta que la lámpara chisporrotea y un poco más
lays out tomorrow's clothes tonight, and wears something else || deja preparada la ropa de mañana esta noche, y se pone otra
eats the same supper every night and calls it "variety" || cena lo mismo cada noche y lo llama «variedad»
counts the days until the next feast, aloud, from the morning after the last || cuenta en voz alta los días que faltan para la próxima fiesta, desde la mañana siguiente a la última
cannot start the day without a quarrel with something small || no puede empezar el día sin una disputa con algo pequeño
prays, or something like it, at every sunset, under {his|her} breath || reza, o algo parecido, en cada ocaso, entre dientes
leaves the work at midday and returns at dusk and has never explained || deja el trabajo a mediodía y vuelve al anochecer, y nunca lo ha explicado
speaks of "last year" as if it were a golden age || habla del «año pasado» como de una edad de oro
goes to bed with the chickens and complains of those who do not || se acuesta con las gallinas y se queja de quienes no
always arrives a quarter of an hour before the appointed time, and waits sulking || llega siempre un cuarto de hora antes de la hora fijada, y espera {enfurruñado|enfurruñada}
shuts the door at the first yawn of the evening and opens it again for nobody || cierra la puerta al primer bostezo de la tarde y no la abre a nadie
begins each year with a resolution to be quiet and breaks it before noon || empieza cada año con el propósito de callar y lo rompe antes de mediodía
keeps a calendar in {his|her} head of what is eaten in each season, and tells it to anyone || lleva en la cabeza un calendario de lo que se come en cada estación y se lo cuenta a cualquiera
spends the first hour of every day deciding what to do with the second || dedica la primera hora de cada día a decidir qué hacer con la segunda
makes a great fuss on every anniversary, and no one knows of what || arma un gran alboroto en cada aniversario, y nadie sabe de qué
likes Mondays, which no one else does, and is therefore alone on them || le gustan los lunes, que a nadie más, y por eso está {solo|sola} en ellos
goes for a long walk whenever the day has gone badly and returns remarkably cheerful || da un largo paseo cuando el día ha ido mal y vuelve notablemente alegre
# loose talk, small boasts and secrets of the table
boasts of {his|her} cooking and serves only bread and cheese || presume de su cocina y solo sirve pan y queso
claims to have met every famous person of the region, and details their habits || afirma haber conocido a todo personaje famoso de la región, y detalla sus costumbres
praises {his|her} own homeland in every other place, and the others in {his|her} own || alaba su tierra en los demás sitios y los demás sitios en la suya
takes credit for the weather when it is fine and blames the neighbours when it is not || se atribuye el tiempo cuando es bueno y culpa a los vecinos cuando no
exaggerates the length of every journey by a day and the size of every fish by a hand || exagera cada viaje en un día y cada pez en un palmo
says "I never forget a face" and forgets the face of whoever hears it || dice «nunca olvido una cara» y olvida la de quien lo escucha
swears {he|she} has never been wrong and counts every time as an exception || jura que nunca se ha equivocado y cuenta cada vez como una excepción
announces the news before anyone has asked, in the order of {his|her} own interest || da las noticias antes de que nadie las pida, por orden de su propio interés
claims a friend among the important people of every corner of the land || asegura tener un amigo entre los personajes importantes de cada rincón del país
tells people what they wish to hear and then tells somebody else the opposite || dice a la gente lo que quiere oír y luego dice a otro lo contrario
promises everything and delivers a little of it, always handsomely wrapped || lo promete todo y entrega un poco, siempre bien envuelto
says "between ourselves" at the start of every sentence || dice «entre nosotros» al comienzo de cada frase
pretends to be hard of hearing when asked for a favour || finge ser duro de oído cuando le piden un favor
knows a little of everything and speaks as if it were a lot || sabe un poco de todo y habla como si fuera mucho
will say yes to anything and then avoid the person for a week || dice que sí a todo y luego evita a esa persona una semana
names the day on which something will happen, and moves it each time it passes || fija el día en que algo ocurrirá, y lo cambia cada vez que pasa
interrupts to agree, not to disagree, and is not thanked for it || interrumpe para dar la razón, no para llevar la contraria, y nadie se lo agradece
swears to the truth of every tale and the cleanliness of every cup || jura la verdad de cada cuento y la limpieza de cada copa
always takes the credit for what went well and the blame for what went badly || se lleva siempre el mérito de lo que salió bien y la culpa de lo que salió mal
says "I'll think about it" and means "no", though no one has heard {him|her} say it || dice «lo pensaré» y quiere decir «no», aunque nadie se lo ha oído decir
# old crafts, common labours and the people who do them
smells of tallow, smoke or fish, depending on the week, and is cheerful about all three || huele a sebo, a humo o a pescado, según la semana, y está alegre con los tres
has flour in the hair, the eyebrows and the temper || tiene harina en el pelo, en las cejas y en el genio
checks the wind with a wet finger before every task, and then does it anyway || comprueba el viento con un dedo mojado antes de cada tarea, y luego la hace igual
talks to the dough, the clay or the wool, according to the trade, and expects replies || habla a la masa, al barro o a la lana, según el oficio, y espera respuestas
keeps the oldest tool in the shop on a shelf, never used, always dusted || guarda la herramienta más antigua del taller en una repisa, sin usar y siempre limpia
always smells of the last thing {he|she} cooked, tanned or burned || huele siempre a lo último que ha cocinado, curtido o quemado
has calloused fingertips and the strongest handshake in the valley || tiene las yemas encallecidas y el apretón de manos más fuerte del valle
hauls water, fuel and gossip with the same cheerful grunt || acarrea agua, leña y chismes con el mismo gruñido alegre
mends nets in the dark by touch, and knots them better than by day || remienda redes a oscuras al tacto y las anuda mejor que de día
walks the furrow every dawn, as if checking that it is still there || recorre el surco cada amanecer, como comprobando que sigue ahí
sets out three loaves for the oven and bakes a fourth for luck || prepara tres hogazas para el horno y cuece una cuarta por suerte
swears the best fish are caught before breakfast and the best stories after || jura que los mejores peces se pescan antes del desayuno y los mejores cuentos después
thumps every barrel and cask {he|she} passes, and listens to the answer || golpea cada barril y tonel que pasa, y escucha la respuesta
whistles to the grindstone as it turns || silba a la piedra de afilar mientras gira
leaves the best of the wool for others and keeps the rest for {himself|herself} || deja la mejor lana para los demás y se queda con el resto
rubs a coin on the anvil at the start of the season for luck || frota una moneda en el yunque al comienzo de la temporada para dar suerte
counts the sheep twice at dusk and a third time in the dark || cuenta las ovejas dos veces al anochecer y una tercera a oscuras
lifts a hand to every cart that passes, and every cart waves back || levanta la mano ante cada carro que pasa, y cada carro responde
weaves a pattern of {his|her} own into every cloth, as a mark of the maker || teje un dibujo propio en cada tela, como otro estamparía su nombre
cannot be hurried at a loom, a forge or a table, and is proud of it || no se deja apurar ante un telar, una fragua o una mesa, y está {orgulloso|orgullosa} de ello
tests the ice, the plank and the new boot with the same careful tap || prueba el hielo, la tabla y la bota nueva con el mismo golpecito cuidadoso
keeps a jar of nails for repairs that have not yet broken || guarda un tarro de clavos para reparaciones que todavía no se han roto
glances at the sky before every task and mutters a number || echa un vistazo al cielo antes de cada tarea y murmura un número
always works the same shift and bids the same people good evening || trabaja siempre el mismo turno y da las buenas tardes a la misma gente
gives each of the cows a name and a temper, and sometimes a title || da a cada vaca un nombre y un genio, y a veces un título
drives a hard bargain on wool and a soft one on cheese || cierra un trato duro por la lana y uno blando por el queso
claims to have invented a famous knot, a famous soup and a famous quarrel || dice haber inventado un nudo famoso, una sopa famosa y una riña famosa
wipes {his|her} hands on a rag after every handshake || se limpia las manos con un trapo después de cada apretón
treats every apprentice as a future rival and teaches them everything || trata a cada aprendiz como un futuro rival y le enseña todo
is up before the shop and asleep before the lamp || está en pie antes que el taller y {dormido|dormida} antes que la lámpara
blesses the first and the last of every harvest with a handful of grain || bendice la primera y la última de cada cosecha con un puñado de grano
counts the rungs of a ladder aloud, always getting a different number || cuenta en voz alta los peldaños de una escalera y siempre le sale un número distinto
wears out the same chair, the same boot and the same phrase || gasta la misma silla, la misma bota y la misma frase
carries a spare lace, a spare nail and a spare apology || lleva un cordón de repuesto, un clavo de repuesto y una disculpa de repuesto
leaves the shop door open for the cat and the cat's friends || deja la puerta del taller abierta para el gato y los amigos del gato
# strangers, newcomers and outsiders
watches every newcomer for a week before saying a word to them || observa a cada recién llegado durante una semana antes de dirigirle la palabra
presses food on strangers and then asks what they want || insiste en dar de comer a los extraños y luego les pregunta qué quieren
asks every visitor to tell of their home road and compares it to ours, unfavourably || pide a cada visitante que cuente el camino de su tierra y lo compara con el nuestro, para mal
holds that nobody from beyond the next hill can be trusted with an honest coin || sostiene que nadie de más allá de la siguiente colina merece que se le confíe una moneda honrada
is kindest to the stranger who looks most out of place || es más amable con el forastero que parece más fuera de lugar
claims to be able to tell a person's home valley from the way {he|she} greets the dog || dice poder saber el valle de origen de alguien por cómo saluda al perro
gives travellers directions that are correct and entirely useless || da a los viajeros indicaciones correctas y completamente inútiles
shows every visitor the same three sights, in the same order, with the same words || enseña a cada visitante las mismas tres vistas, en el mismo orden, con las mismas palabras
rehearses the greeting for a stranger at length, then says "hello" and nothing else || ensaya el saludo a un extraño largo rato, y luego solo dice «hola»
pretends to speak every tongue by repeating the other person's last word || finge hablar todas las lenguas repitiendo la última palabra del otro
accepts every invitation and attends none || acepta todas las invitaciones y no acude a ninguna
carries a small token to give to anyone who has crossed the mountains || lleva un pequeño recuerdo para dar a quien haya cruzado las montañas
lends a stranger the most worn of {his|her} cloaks and the best of {his|her} advice || presta al forastero la más gastada de sus capas y el mejor de sus consejos
asks whether the visitors are hungry before asking who they are || pregunta a los visitantes si tienen hambre antes de preguntar quiénes son
is shy of newcomers for a season and then does not let go of them || es {tímido|tímida} con los recién llegados una estación, y luego no los suelta
notes the footwear of every traveller and draws conclusions || se fija en el calzado de cada viajero y saca conclusiones
tells newcomers the tallest tale in the region and watches whether they believe it || cuenta a los recién llegados la mentira más alta de la región y observa si se la creen
swears there is no better place to live and has never lived elsewhere || jura que no hay mejor lugar donde vivir y nunca ha vivido en otro
walks a visitor to the edge of the valley and waves until out of sight || acompaña a un visitante hasta el límite del valle y le dice adiós hasta que se pierde de vista
welcomes the stranger with a cup and the neighbour with a complaint || recibe al forastero con una copa y al vecino con una queja
# feasts, quiet hours and odd corners of character
arrives first at every feast to taste the dishes and last to leave to finish them || llega {el primero|la primera} a cada banquete para probar los platos y se va {el último|la última} para acabarlos
dances only one day a year and talks of it for the next twelve months || baila solo un día al año y habla de ello los doce meses siguientes
cries at weddings, laughs at wakes and gets the two confused || llora en las bodas, ríe en los velatorios y confunde las dos cosas
brings a dish to every gathering that nobody has ever identified || lleva a cada reunión un plato que nadie ha logrado identificar
leaves a feast at midnight sharp, as if a charm were about to wear off || se va de una fiesta a medianoche en punto, como si fuera a agotarse el encanto
sits in the corner of any gathering and is soon surrounded || se sienta en un rincón de cualquier reunión y pronto {lo|la} rodean
makes a toast to something different each time and means every word || brinda por algo distinto cada vez y lo dice en serio
carries leftover cake home in {his|her} hat and denies it || se lleva a casa los restos del pastel en el sombrero y lo niega
sings the one song that everyone dreads and gets the whole room joining in || canta la única canción que todos temen y consigue que se una toda la sala
always forgets the last verse and makes one up || siempre olvida la última estrofa y se inventa una
spends the hour after a feast washing the cups of other people || pasa la hora siguiente a un banquete lavando las tazas ajenas
is shy at tables of ten and delightful at tables of three || es {tímido|tímida} en una mesa de diez y {encantador|encantadora} en una de tres
is patient with animals, slow with strangers and quick with questions || es paciente con los animales, lento con los extraños y rápido con las preguntas
likes to be asked for advice, and is stricken when it is followed || le gusta que le pidan consejo, y se desconcierta cuando se sigue
lets others finish their sentences, a rare gift that earns suspicion || deja que otros terminen sus frases, un raro don que despierta sospechas
cannot throw anything away, and has a place for everything || no puede tirar nada, y tiene un sitio para todo
chooses silence over a lie and a lie over a quarrel || elige el silencio antes que una mentira y una mentira antes que una riña
never looks back at a place being left, "for it spoils the leaving" || nunca mira atrás al irse de un lugar, «porque estropea la partida»
puts a small kindness off for a day, and then does a bigger one || aplaza un pequeño favor un día, y luego hace uno mayor
believes in luck, hard work and in that order || cree en la suerte y en el trabajo duro, por ese orden
waits in line at every counter, even when nobody is behind || espera su turno ante cada mostrador, aunque no haya nadie detrás
has never been seen to hurry and has never been seen to be late || nunca se le ha visto apresurarse ni llegar tarde
asks at dusk whether the day has been well spent, and answers "no" || pregunta al anochecer si el día ha estado bien aprovechado, y responde «no»
deals with trouble by sleeping on it and, if need be, by sleeping on it again || afronta los problemas durmiendo sobre ellos y, si hace falta, durmiendo otra vez
decides where to sit by the draught, the sun and the neighbour, in that order || decide dónde sentarse según la corriente, el sol y el vecino, por ese orden
leaves every game when ahead, and every argument when behind || deja cada juego cuando va ganando y cada discusión cuando va perdiendo
lives by one rule: "never be the first, never be the last" || vive por una regla: «nunca {el primero|la primera}, nunca {el último|la última}»
shivers in a warm room if someone tells {him|her} it is cold || tiembla en una sala cálida si alguien le dice que hace frío
applies the same cheerful tone to a birth, a bargain and a catastrophe || usa el mismo tono alegre para un nacimiento, un trato y una catástrofe
grows more careful with every glass, and more generous with every second one || se vuelve más {cuidadoso|cuidadosa} con cada vaso, y más {generoso|generosa} con el siguiente
knows the weight of every bag in the house by lifting it once || sabe lo que pesa cada saco de la casa levantándolo una sola vez
tries, in every room, to find the spot where the floor creaks least || procura encontrar, en cada sala, el punto donde el suelo cruje menos
lends an ear to everyone and a hand to no one who has not asked || presta oído a todos y la mano solo a quien la pide
looks at {his|her} own reflection in the water as a rival worth beating || mira su reflejo en el agua como a un rival al que vale la pena ganar
spends the whole evening promising to leave, and goes in the end with the last of the guests || se pasa la velada prometiendo irse, y se va al fin con los últimos invitados
shakes out the blanket thrice before sleeping and checks the corners || sacude tres veces la manta antes de dormir y revisa las esquinas
names the day of the week with an adjective, "the glum Thursday" || nombra el día de la semana con un adjetivo, «el jueves sombrío»
says that no one can be trusted who does not like soup || dice que no se puede confiar en nadie a quien no le guste la sopa
tells {himself|herself} a different story each morning about why {he|she} rises || se cuenta cada mañana una historia distinta sobre por qué se levanta
"""

FURTHER_RULER = """
# those who rule
keeps the shutters of the great hall half closed, so that visitors cannot judge the mood by the light on {his|her} face || mantiene medio cerradas las contraventanas del gran salón, para que las visitas no juzguen su ánimo por la luz del rostro
answers the first complaint of every morning with a nod and the second with a question || responde a la primera queja de cada mañana con un cabeceo y a la segunda con una pregunta
walks the walls once a month and counts the stones nobody has repaired || recorre los muros una vez al mes y cuenta las piedras que nadie ha reparado
never finishes a drink in the presence of a guest, in case of being found wanting || nunca apura una copa ante un invitado, por si {lo|la} encuentran {falto|falta} de ella
listens to every report with eyes closed, and opens them only for the bad parts || escucha cada informe con los ojos cerrados, y los abre solo en las partes malas
has a favourite door in the house, and uses all the others to confuse visitors || tiene una puerta favorita en la casa y usa las demás para despistar a las visitas
rewards the bearer of bad news with a cup of wine, and the bearer of good news with a long look || premia al portador de malas noticias con una copa de vino y al de buenas con una mirada larga
changes the order of the day without warning, to see who is paying attention || cambia el orden del día sin avisar, para ver quién presta atención
quotes the sayings of an old teacher no one else remembers || cita los dichos de un antiguo tutor que nadie más recuerda
keeps a plain wooden chair in the best room, "to remember where all this began" || tiene una silla de madera corriente en la mejor sala, «para recordar cómo empezó todo»
agrees at once to small requests and never to large ones, whoever asks || accede enseguida a las peticiones pequeñas y nunca a las grandes, las haga quien las haga
plays chess with a servant on the first day of each season and always loses on purpose || juega al ajedrez con un criado el primer día de cada estación y pierde siempre a propósito
pours the first cup at every meal for an empty chair || sirve la primera copa de cada comida para una silla vacía
asks visitors what they would change and takes no heed of it, nor does anything either || pregunta a los visitantes qué cambiarían, y no toma nota ni hace nada tampoco
never refers to a rival by name, only by the colour of the cloak || nunca nombra a un rival, solo el color de su capa
leaves a window open on the side of the road, in case someone arrives in the night || deja una ventana abierta del lado del camino, por si alguien llega de noche
weighs each oath by who gave it, and each promise by who heard it || pesa cada juramento por quien lo hizo y cada promesa por quien la oyó
deals out punishments slowly and pardons quickly, and enjoys neither || reparte los castigos despacio y los perdones deprisa, y no disfruta de ninguno
likes to be told the weather by the newest servant and believes it || le gusta que el criado más nuevo le diga el tiempo, y se lo cree
sleeps in a different room every night of the week, "for the sake of the house" || duerme en una habitación distinta cada noche de la semana, «por el bien de la casa»
never gives a straight answer on the first day or a false one on the second || nunca da una respuesta clara el primer día ni una falsa el segundo
hosts a feast when things go badly, and a very quiet supper when they go well || ofrece un banquete cuando las cosas van mal y una cena muy callada cuando van bien
takes the long way round to every appointment, to see what has changed || toma el camino largo a cada cita, para ver qué ha cambiado
is never seen without a small silver knife, which is used only for apples || nunca se {le|la} ve sin un pequeño cuchillo de plata, que solo sirve para las manzanas
orders the hearth in the great hall lit in midsummer, "to remember winter" || manda encender el hogar del gran salón en pleno verano, «para recordar el invierno»
breaks a long silence with the one question nobody expected || rompe un largo silencio con la única pregunta que nadie esperaba
keeps a stoppered jar of earth from every place {he|she} has ever governed || guarda un tarro tapado con tierra de cada lugar que ha gobernado
calls a servant by a different name each week, and is answered to all of them || llama a un criado con un nombre distinto cada semana, y contesta a todos
leads the way into a room and leaves it last, always, without comment || entra {el primero|la primera} en una sala y sale {el último|la última}, siempre, sin comentarios
turns the rings on {his|her} fingers when somebody lies, and the rings are many || hace girar los anillos de los dedos cuando alguien miente, y los anillos son muchos
likes to sit where the draught is worst, "to keep the mind clear" || le gusta sentarse donde más corre el aire, «para mantener clara la mente»
"""

FURTHER_GUARD = """
# those who keep order
knows which stones in the road wobble and walks around them without a glance || sabe qué losas del camino bailan y las rodea sin mirar
tries every latch on the street at dusk and leaves a chalk mark on the weak ones || prueba todos los pestillos de la calle al anochecer y deja una marca de tiza en los flojos
greets the drunkard of the lane by name and the most devout neighbour by nickname || saluda al borracho de la calleja por su nombre y al vecino más devoto por su mote
sits at the end of a bench so that nobody can come at {him|her} from the side || se sienta al extremo de un banco para que nadie pueda acercársele de lado
walks the same lane both ways, to see it as a thief would || recorre la misma calleja en los dos sentidos, para verla como la vería un ladrón
drinks hot broth at the post at midnight and warns the others not to || toma caldo caliente en el puesto a medianoche y advierte a los demás de que no lo hagan
hums the same three notes on every patrol, so that friends know whose step it is || canturrea las mismas tres notas en cada ronda, para que los amigos sepan de quién son los pasos
has never been seen to run, and has never been outrun || nunca se le ha visto correr, y nunca lo han alcanzado
lets small quarrels burn out and puts a boot to the large ones before they catch || deja que se consuman las riñas pequeñas y pisa las grandes antes de que prendan
has a way of standing in a doorway that makes it seem narrower || tiene un modo de plantarse en una puerta que la hace parecer más estrecha
always asks "and where were you going?" a moment before the answer matters || pregunta siempre «¿y adónde ibas?» un instante antes de que importe la respuesta
smiles at the people {he|she} suspects and frowns at the ones {he|she} likes || sonríe a quienes sospecha y frunce el ceño a quienes aprecia
remembers every lost glove, hat and odd shoe and returns each in time || recuerda cada guante, sombrero y zapato suelto y devuelve cada uno a su tiempo
checks the bolts of {his|her} own door three times, to be a fair example || comprueba tres veces los cerrojos de su propia puerta, para dar buen ejemplo
likes to sit on a barrel at the crossing and watch who turns which way || le gusta sentarse en un barril en el cruce y ver quién gira hacia dónde
speaks to drunks in rhyme, since it calms them || habla en rima a los borrachos, porque los calma
has a tireless, unhurried voice for an order and a very quiet one for a request || tiene una voz incansable y sin prisa para una orden y otra muy baja para un ruego
bangs a staff on the paving at the stroke of every hour, a little late || golpea el suelo con el bastón al dar cada hora, un poco tarde
keeps a pair of dice in {his|her} pocket "to confiscate", and knows every game || guarda un par de dados en el bolsillo «para confiscarlos», y conoce todos los juegos
holds a prisoner's cup while {he|she} drinks, to prove nothing is wrong with it || sostiene la taza de un detenido mientras bebe, para demostrar que no tiene nada
has memorised the breath of the street, and is uneasy at its change || tiene aprendido el aliento de la calle y se inquieta cuando cambia
never raps on a door, only scratches it, and is always answered || nunca golpea una puerta, solo la rasca, y siempre le abren
carries a spare bootlace for anyone arrested || lleva un cordón de repuesto para quien detiene
touches the wall at every corner, to feel the day's heat || toca la pared en cada esquina, para sentir el calor del día
bows to a thief caught in the act and thanks {him|her} for the exercise || saluda con una inclinación al ladrón sorprendido y le da las gracias por el ejercicio
says "this is for your own good" and takes a long time to say what it is || dice «es por tu bien» y tarda mucho en decir qué es
will not drink from a cup that has been left unattended || no bebe de una taza que ha quedado sin vigilancia
whistles when a stranger passes, so that others will know there is one || silba cuando pasa un forastero, para que los demás sepan que hay uno
keeps track of the dogs of the street and which ones can be trusted || lleva la cuenta de los perros de la calle y de cuáles son de fiar
settles a dispute by asking both parties to swap places and argue again || zanja una disputa pidiendo a las dos partes que cambien de sitio y vuelvan a discutir
has a shadow of {his|her} own that arrives a moment before the rest of {him|her} || tiene una sombra que llega un instante antes que el resto de {él|ella}
"""

FURTHER_PRIEST = """
# those who tend the gods
sweeps the shrine at dawn before lighting anything, "so the gods see it clean" || barre el santuario al alba antes de encender nada, «para que los dioses lo vean limpio»
speaks to the frightened and the delighted in exactly the same tone || habla a los asustados y a los encantados en el mismo tono
never repeats a prayer twice in the same words, on principle || nunca repite una oración dos veces con las mismas palabras, por principio
rings the bell by hand, and counts the strokes under {his|her} breath || toca la campana a mano y cuenta los toques entre dientes
keeps a bowl of salt at the door and a bowl of sugar by the bed || tiene un cuenco de sal junto a la puerta y otro de azúcar junto a la cama
walks round the altar in the opposite direction on feast days, "for variety" || rodea el altar en sentido contrario los días de fiesta, «por variar»
blesses animals, tools and ships with the same gravity || bendice animales, herramientas y barcos con la misma gravedad
tells each penitent a different story from the same few || cuenta a cada penitente una historia distinta de las mismas pocas
answers every request with "we shall see what the gods say" and then says it || responde a cada petición con «veremos qué dicen los dioses» y lo dice
sits very long in silence, and nobody dares ask if {he|she} sleeps || se queda {sentado|sentada} mucho tiempo en silencio, y nadie se atreve a preguntar si duerme
holds that every prayer is heard and some are merely not answered || sostiene que toda oración es oída y que algunas simplemente no son contestadas
kneels to the humblest visitor and nods to the finest || se arrodilla ante el visitante más humilde y saluda con un cabeceo al más ilustre
presses a pinch of earth into the hand of anyone who weeps || pone un pellizco de tierra en la mano de quien llora
plants a tree for every new name given in the shrine || planta un árbol por cada nombre nuevo que se da en el santuario
hears confessions best while shelling beans || oye mejor las confesiones mientras desgrana alubias
mutters the names of the forgotten gods at the end of every rite || murmura los nombres de los dioses olvidados al final de cada rito
holds the keys to the shrine on a long cord and tells no one how many there are || lleva las llaves del santuario en un cordón largo y no dice cuántas son
asks the gods for rain in a dry week and for dry weather in a wet one, and so is always heard || pide lluvia a los dioses en una semana seca y tiempo seco en una húmeda, y así siempre {lo|la} oyen
fasts on the eve of every festival and eats prodigiously on the day || ayuna la víspera de cada fiesta y come prodigiosamente el día mismo
carries a bit of the sacred flame in a lantern when {he|she} travels || lleva un poco de la llama sagrada en un farol cuando viaja
counts the faithful on the benches before every rite, and again afterwards || cuenta a los fieles en los bancos antes de cada rito, y otra vez después
dresses plainly in a robe of exactly one colour, mended in another || viste con sencillez un hábito de un solo color, remendado de otro
lets the candle burn to the stub before opening the doors || deja que la vela se consuma hasta el cabo antes de abrir las puertas
is gentle with sinners and sharp with the pious || es suave con los pecadores y áspero con los devotos
teaches the old chants only to those who ask three times || enseña los cantos antiguos solo a quien lo pide tres veces
turns the sacred vessels a quarter turn each evening, "to rest them" || gira un cuarto de vuelta los vasos sagrados cada tarde, «para que descansen»
scatters grain on the steps for sparrows, as a sacrament of its own || esparce grano en los escalones para los gorriones, como un sacramento propio
prays facing a different direction each day of the week, and will not explain why || reza mirando a una dirección distinta cada día de la semana, y no explica por qué
brings a wedding or a farewell to a close with the same short joke || cierra una boda o una despedida con el mismo chiste breve
sleeps near the shrine on the longest night, and says nothing about what is heard || duerme junto al santuario en la noche más larga y no dice nada de lo que oye
"""

FURTHER_TRADER = """
# those who buy and sell
polishes the same three goods each morning and never sells them || pule cada mañana los mismos tres géneros y nunca los vende
names the price of the next item along before that of the one asked about || dice el precio del artículo siguiente antes que el del que se pregunta
keeps a bowl of sweets on the counter and counts them at night || tiene un cuenco de dulces en el mostrador y los cuenta por la noche
weighs a coin on the palm, then on the scale, then on the conscience || pesa una moneda en la palma, luego en la balanza y luego en la conciencia
never sells to a customer who has not first admired the shop || nunca vende a un cliente que antes no haya admirado la tienda
hangs a lucky horseshoe, a lucky ribbon and a lucky onion over the door || cuelga una herradura, un lazo y una cebolla de la suerte sobre la puerta
promises delivery "before the next full moon" and means the one after || promete la entrega «antes de la próxima luna llena» y se refiere a la siguiente
treats a regular customer as a friend and an occasional one as a mystery || trata a un cliente habitual como a un amigo y a uno ocasional como a un misterio
speaks of every item as if it were an old friend about to leave || habla de cada artículo como de un viejo amigo a punto de irse
lets a customer win the first haggle, "to be remembered kindly" || deja que el cliente gane el primer regateo, «para que lo recuerde con cariño»
raises a price and sighs deeply when it is paid || sube un precio y suspira hondo cuando se paga
carries a pocket abacus and clicks it when thinking, even on a journey || lleva un ábaco de bolsillo y lo hace sonar al pensar, incluso de viaje
claims never to have lost a customer, only misplaced them || asegura no haber perdido nunca a un cliente, solo haberlo extraviado
packs every sale in straw, even when it is a single button || empaqueta cada venta en paja, aunque sea un solo botón
names the stalls on either side "the Rival" and "the Other Rival" || llama a los puestos de los lados «el Rival» y «el Otro Rival»
sends a gift to anyone who has complained, usually something unsold || envía un regalo a quien se ha quejado, normalmente algo que no se vende
keeps a stool for the one customer who is always on {his|her} feet || guarda un taburete para el único cliente que siempre va de pie
asks for the buyer's name on every sale, and forgets it by the next || pregunta el nombre del comprador en cada venta y lo olvida a la siguiente
talks to the goods as they are wrapped, to wish them a good journey || habla a la mercancía mientras la envuelven, para desearle buen viaje
turns the painted board over the door every dawn to face the sun || gira el cartel de la tienda cada amanecer hacia el sol
holds that the first sale of the day must be a small one, for luck || sostiene que la primera venta del día ha de ser pequeña, por suerte
can name the origin of any cloth, spice or timber with a sniff || reconoce el origen de cualquier tela, especia o madera con un olfateo
shuts early whenever the weather turns, and is never wrong || cierra pronto cuando cambia el tiempo, y nunca se equivoca
sells everything with an anecdote that cannot be true || vende todo con una anécdota que no puede ser cierta
has a drawer of samples that grows and is never shown || tiene un cajón de muestras que crece y que no enseña
tips the scale with a thumb, then ostentatiously removes the thumb || inclina la balanza con el pulgar y luego retira el pulgar con ostentación
shakes every customer's hand with a different grip, to see who notices || estrecha la mano de cada cliente con un apretón distinto, para ver quién se fija
greets a returning customer with the name of the last thing bought || saluda al cliente que vuelve con el nombre de lo último que compró
will sooner give a thing away than sell it for less than it is worth || antes regala una cosa que venderla por menos de lo que vale
has been known to close a shop for a day to attend a customer's wedding || ha cerrado la tienda un día para asistir a la boda de un cliente
"""

FURTHER_HEALER = """
# those who tend the sick
washes {his|her} hands in a bowl of herbs between every patient, humming || se lava las manos en un cuenco de hierbas entre cada paciente, canturreando
keeps a cold hand for the feverish and a warm one for the afraid || guarda una mano fría para quien tiene fiebre y una cálida para quien tiene miedo
looks at the hands before the face, and at the feet last || mira las manos antes que el rostro, y los pies al final
asks every patient about the dreams of last night, and notes the answers in memory || pregunta a cada paciente por los sueños de la noche pasada y los retiene en la memoria
speaks to a wound as if it could hear, and apologises for the sting || habla a una herida como si pudiera oír, y se disculpa por el escozor
carries a pocket of dried plums and presses them on anyone who looks faint || lleva un bolsillo de ciruelas pasas y se las da a quien parece mareado
never leaves a house without checking that the fire is out || nunca sale de una casa sin comprobar que el fuego está apagado
will not give a bitter medicine without a sweet after it, and a story during || no da una medicina amarga sin un dulce después y un cuento durante
counts the breaths of the sleeping and tells nobody the number || cuenta las respiraciones de quien duerme y no dice a nadie el número
presses an ear to a chest with such seriousness that the patient holds {his|her} breath || pone la oreja en un pecho con tanta seriedad que el paciente contiene el aliento
dries herbs in the rafters and talks to them when the wind rises || seca hierbas en las vigas y les habla cuando se levanta el viento
tells a lie about the weather to calm the anxious, and a truth about the body || dice una mentira sobre el tiempo para calmar a los angustiados, y una verdad sobre el cuerpo
sets a bone with a murmur and a joke, in that order || coloca un hueso con un murmullo y un chiste, por ese orden
believes most things heal better in the open air and in good company || cree que casi todo se cura mejor al aire libre y en buena compañía
keeps a lantern lit at the door for the night emergencies, and sleeps by it || mantiene un farol encendido en la puerta para urgencias nocturnas, y duerme a su lado
sniffs a stranger's coat for smoke, damp and worry || huele el abrigo de un extraño en busca de humo, humedad y preocupación
will not say "it is nothing" even when it is nothing || no dice «no es nada» ni siquiera cuando no es nada
turns the pillow, never the patient || da la vuelta a la almohada, nunca al paciente
waits until the patient has finished talking before touching anything || espera a que el paciente haya terminado de hablar antes de tocar nada
makes tea with the leaves of the plant that caused the trouble || prepara una infusión con las hojas de la planta que causó el problema
refuses payment from anyone who cannot stand, and from some who can || rechaza el pago de quien no puede ponerse en pie, y de algunos que sí pueden
has a gentle word for the stubborn and a stubborn word for the gentle || tiene una palabra suave para el testarudo y otra testaruda para el amable
leaves a jar of salve on the doorstep of every home that is too proud to ask || deja un tarro de ungüento en el umbral de cada hogar demasiado orgulloso para pedirlo
wraps every dressing in a different shade of cloth, "so they are not forgotten" || envuelve cada vendaje en una tela de distinto color, «para que no se olviden»
whispers the name of the complaint before treating it, as one greets a rival || susurra el nombre del mal antes de tratarlo, como quien saluda a un rival
carries a small stool everywhere, so that no patient need stand || lleva un taburete pequeño a todas partes, para que ningún paciente tenga que estar de pie
checks a farmer's boots, a cow's hooves and a weaver's knees the same way || revisa las botas de un labrador, las pezuñas de una vaca y las rodillas de una tejedora de la misma manera
distrusts every remedy more than a year old, including {his|her} own || desconfía de todo remedio con más de un año, incluidos los propios
confesses to a long affection for a very bad-tempered goat || confiesa un largo afecto por una cabra de muy mal genio
treats the grumbling of the sick as a good omen and the silence as a bad one || considera la queja de los enfermos buena señal y su silencio mala
prefers an honest groan to a false cure || prefiere un gemido honesto a una falsa cura
"""

FURTHER_SOLDIER = """
# those who bear arms
oils the same old blade each night, and never draws it || engrasa cada noche la misma espada vieja y nunca la desenvaina
sleeps with boots on and wakes with the left foot first, always || duerme con las botas puestas y despierta siempre con el pie izquierdo
sits at table facing the door and the nearest window, in that order || se sienta a la mesa frente a la puerta y a la ventana más cercana, por ese orden
counts steps in fours without noticing, even in a dance || cuenta los pasos de cuatro en cuatro sin darse cuenta, hasta en un baile
folds {his|her} cloak with corners so exact that it looks drawn with a rule || dobla la capa con esquinas tan exactas que parece trazada a regla
has a favourite stone for sharpening and a ritual for using it || tiene una piedra de afilar favorita y un rito para usarla
talks about a long-past battle in the present tense || habla de una batalla lejana en tiempo presente
carries a small whistle for the drills and blows it for fun in the dark || lleva un pequeño silbato para los ejercicios y lo hace sonar por diversión a oscuras
marches a little faster when watched, and a little slower when not || marcha un poco más deprisa cuando le miran y un poco más despacio cuando no
cannot walk in step with anyone but a former comrade || no puede caminar al paso de nadie salvo de un antiguo camarada
trims {his|her} beard with a knife that is never allowed near the throat of a stranger || se recorta la barba con un cuchillo que no deja acercar a la garganta de un extraño
keeps a campfire going even when there is a stove || mantiene una hoguera encendida aunque haya fogón
never lets a younger recruit carry the heavier pack || nunca deja que un recluta cargue con el fardo más pesado
keeps a spare bowstring, a spare bootlace and a spare joke || guarda una cuerda de arco de repuesto, un cordón de repuesto y un chiste de repuesto
eats quickly and in silence, as if the horn might sound || come deprisa y en silencio, como si fuera a sonar el cuerno
shows the notch in {his|her} shield to every visitor, a different story each time || enseña la muesca del escudo a cada visitante, con una historia distinta cada vez
hums the tune of a march when hurt, and grows louder as it worsens || tararea una marcha cuando se hace daño, y más alto cuanto peor se pone
oils the shield, polishes the helm, and ignores the cuirass, "which knows what it is for" || engrasa el escudo, pule el yelmo e ignora la coraza, «que sabe para qué sirve»
raises a fist rather than waving, and is sometimes misread || alza el puño en vez de saludar con la mano, y a veces lo malinterpretan
sings alone on night watches, very quietly, to the stars || canta a solas durante las guardias nocturnas, muy bajito, a las estrellas
buries a coin under the tent-peg on the first night of a campaign || entierra una moneda bajo la estaca de la tienda la primera noche de una campaña
wears a lock of hair from a friend inside the helm, and says it is padding || lleva un mechón de pelo de un amigo dentro del yelmo, y dice que es relleno
cannot abide a dirty weapon or a bare head in a dining hall || no soporta un arma sucia ni una cabeza descubierta en un comedor
tells the age of a horse by its teeth and of a person by the handshake || sabe la edad de un caballo por los dientes y la de una persona por el apretón de manos
sets the watch at night even in a friend's home || pone la guardia por la noche incluso en casa de un amigo
dislikes a feather bed, a soft chair and a long speech || le desagradan el colchón de plumas, la silla blanda y el discurso largo
tosses the first drink of any victory onto the ground || tira al suelo el primer trago de cualquier victoria
takes off the gauntlets only to eat and to give a hand || se quita los guanteletes solo para comer y para dar la mano
asks every new recruit what they are afraid of, and tells the real answer || pregunta a cada recluta nuevo a qué teme, y cuenta la verdadera respuesta
keeps a cheerful look in defeat and a grim one in victory || mantiene un gesto alegre en la derrota y uno sombrío en la victoria
"""


TRAITS: list[tuple[str, str]] = [
    (
        "counts the coins twice and writes nothing down",
        "cuenta las monedas dos veces y no apunta nada",
    ),
    (
        "answers every question with a story that ends up being about something else",
        "responde a todo con una historia que acaba hablando de otra cosa",
    ),
    ("never sits with {his|her} back to a door", "nunca se sienta de espaldas a una puerta"),
    (
        "hums the same four notes whenever {he|she} is thinking",
        "tararea siempre las mismas cuatro notas cuando piensa",
    ),
    ("chews a sprig of mint and points with it", "mastica una ramita de menta y señala con ella"),
    (
        "wears one glove and will not say where the other went",
        "lleva un solo guante y no dice dónde está el otro",
    ),
    (
        "remembers every name after hearing it once and says it back far too often",
        "recuerda cada nombre tras oírlo una vez y lo repite demasiado",
    ),
    (
        "laughs a moment late, as if the joke had to travel first",
        "se ríe un instante tarde, como si el chiste tuviera que viajar primero",
    ),
    (
        "stands very close when talking and apologises for it afterwards",
        "se coloca muy cerca al hablar y luego se disculpa por ello",
    ),
    (
        "tears bread into equal pieces before eating a single one",
        "parte el pan en trozos iguales antes de comerse ninguno",
    ),
    (
        "taps the table twice before saying anything important",
        "da dos golpecitos en la mesa antes de decir algo importante",
    ),
    (
        "squints at everyone as if they were small print",
        "entrecierra los ojos ante todo el mundo, como si fuera letra pequeña",
    ),
    (
        "carries a little notebook and shows it to nobody",
        "lleva una libretita encima y no se la enseña a nadie",
    ),
    (
        "goes about with a dog at {his|her} heel that nobody has ever heard bark",
        "va con un perro pegado a los talones al que nadie ha oído ladrar",
    ),
    (
        "sharpens a small knife while listening and never uses it",
        "afila una navajita mientras escucha y jamás la usa",
    ),
    (
        "offers every visitor something to drink before asking a name",
        "ofrece algo de beber a cada visitante antes de preguntarle el nombre",
    ),
    ("whistles through a gap in {his|her} teeth", "silba por un hueco entre los dientes"),
    (
        "cracks {his|her} knuckles one by one, always in the same order",
        "hace crujir los nudillos uno a uno, siempre en el mismo orden",
    ),
    (
        "never finishes a sentence that is about the future",
        "nunca termina una frase que hable del futuro",
    ),
    (
        "writes with the left hand and eats with the right, and is proud of it",
        "escribe con la izquierda y come con la derecha, y presume de ello",
    ),
    (
        "wears a coat far too warm for the season",
        "viste un abrigo demasiado grueso para la estación",
    ),
    (
        "greets each person by a nickname {he|she} gave them years ago",
        "saluda a cada cual con un mote que le puso hace años",
    ),
    (
        "walks with a slight limp that seems to depend on who is watching",
        "anda con un ligero cojeo que parece depender de quién mira",
    ),
    (
        "keeps a tiny bell tied to a boot so that nobody is ever startled",
        "lleva atado a una bota un cascabel diminuto para que nadie se sobresalte",
    ),
    (
        "sniffs every cup before drinking and then drains it",
        "huele cada taza antes de beber y luego se la toma entera",
    ),
    (
        "finishes other people's sentences, and gets them wrong",
        "termina las frases ajenas, y se equivoca",
    ),
    (
        "rubs the same brass button whenever the talk turns awkward",
        "frota siempre el mismo botón de latón cuando la conversación se pone incómoda",
    ),
    (
        "writes every promise on the back of {his|her} hand",
        "se apunta cada promesa en el dorso de la mano",
    ),
    (
        "smells of woodsmoke and wet wool whatever the weather",
        "huele a leña quemada y a lana mojada haga el tiempo que haga",
    ),
    (
        "pinches {his|her} left earlobe when thinking",
        "se pellizca el lóbulo de la oreja izquierda cuando piensa",
    ),
    (
        "clicks the beads of a small abacus even in the middle of a conversation",
        "hace chasquear las cuentas de un ábaco pequeño incluso en plena conversación",
    ),
    (
        "looks at the sky before every answer, as if asking permission",
        "mira al cielo antes de cada respuesta, como pidiendo permiso",
    ),
    (
        "always gets the day of the month wrong, and nobody has dared to correct it",
        "se equivoca siempre con el día del mes, y nadie se ha atrevido a corregirlo",
    ),
    (
        "gestures with an unlit pipe that nobody has ever seen smoked",
        "gesticula con una pipa apagada que nadie ha visto fumar",
    ),
    ("opens the door before anyone has knocked", "abre la puerta antes de que nadie llame"),
    (
        "feeds every stray animal and gives it a very long name",
        "da de comer a todo animal callejero y le pone un nombre larguísimo",
    ),
    (
        "laughs at serious things and goes quiet at jokes",
        "se ríe de lo serio y se queda en silencio ante los chistes",
    ),
    (
        "stacks coins, cups or pebbles into neat towers while talking",
        "apila monedas, tazas o guijarros en torres ordenadas mientras habla",
    ),
    (
        "has a laugh that can be heard from very far away",
        "tiene una carcajada que se oye desde muy lejos",
    ),
    (
        "wears the same grey every day and is proud of the mending",
        "viste siempre del mismo gris y presume de los remiendos",
    ),
    (
        "leaves one chair empty at every table and will not say for whom",
        "deja siempre una silla vacía en la mesa y no dice para quién",
    ),
    ("bows slightly to every low doorway", "hace una pequeña reverencia ante cada puerta baja"),
    (
        "refuses the first cup that is offered and always accepts the second",
        "rechaza la primera taza que le ofrecen y acepta siempre la segunda",
    ),
    (
        "speaks of {himself|herself} in the third person when annoyed",
        "habla de sí en tercera persona cuando se enfada",
    ),
    (
        "ties and unties a bit of string while others talk",
        "anuda y desanuda un trozo de cordel mientras los demás hablan",
    ),
    (
        "has a scar across one palm and tells a different story about it each time",
        "tiene una cicatriz en la palma y cada vez cuenta una historia distinta",
    ),
    ("will lend anything except {his|her} pen", "presta cualquier cosa menos la pluma"),
    (
        "arrives last, leaves first and still seems to have heard everything",
        "llega {el último|la última}, se va {el primero|la primera} y aun así parece haberse enterado de todo",
    ),
    (
        "eats an onion like an apple in front of everyone",
        "se come una cebolla como si fuera una manzana, delante de todos",
    ),
    (
        "wears a ring on a cord round the neck instead of on a finger",
        "lleva un anillo colgado de un cordón al cuello, no en el dedo",
    ),
    (
        "cannot pass a mirror without straightening {his|her} collar",
        "no puede pasar ante un espejo sin atusarse el cuello",
    ),
    (
        "comes out with proverbs nobody has heard before and swears they are old",
        "suelta refranes que nadie ha oído antes y jura que son antiguos",
    ),
    (
        "pats horses and tables alike with the same two fingers",
        "da palmaditas a caballos y mesas con los mismos dos dedos",
    ),
    (
        "squares every paper on the table before beginning to speak",
        "alinea los papeles de la mesa antes de empezar a hablar",
    ),
    (
        "drinks only water, and always from a cup of {his|her} own",
        "solo bebe agua, y siempre en su propia taza",
    ),
    (
        "leaves a coin on every windowsill {he|she} passes",
        "deja una moneda en cada alféizar por el que pasa",
    ),
    (
        "turns up with mud on {his|her} boots in every season",
        "aparece con barro en las botas en cualquier estación",
    ),
    (
        "hums while others speak and stops the instant they finish",
        "tararea mientras otros hablan y se calla en cuanto terminan",
    ),
    (
        "carries a folding stool and offers it to whoever looks tired",
        "lleva un taburete plegable y se lo ofrece a quien parece cansado",
    ),
    (
        "can recite the weather of every day of the past year if asked",
        "sabe recitar el tiempo que hizo cada día del último año si se lo piden",
    ),
    ("is never seen without ink on a finger", "nunca se le ve sin tinta en algún dedo"),
]

# Habits that belong to one kind of work: the tags of ``society.roles`` name the pools
ROLE_TRAITS: dict[str, list[tuple[str, str]]] = {
    "ruler": [
        (
            "receives petitioners standing, so that nobody lingers",
            "recibe de pie a quien viene a pedir, para que nadie se eternice",
        ),
        (
            "keeps a list of every public promise and reads it aloud on dull evenings",
            "guarda una lista de cada promesa hecha en público y la lee en voz alta las tardes aburridas",
        ),
        (
            "signs with a flourish that takes longer than the decision itself",
            "firma con un garabato que lleva más tiempo que la propia decisión",
        ),
        (
            "never decides anything before the second cup has gone cold",
            "nunca decide nada antes de que se enfríe la segunda taza",
        ),
        (
            "goes out alone at dawn and pretends it is a secret",
            "sale a pasear al amanecer sin compañía y finge que es un secreto",
        ),
        (
            "asks every petitioner to repeat the request in fewer words",
            "pide a todo el que llega que repita su ruego con menos palabras",
        ),
    ],
    "guard": [
        (
            "checks every door handle twice on the way home",
            "comprueba dos veces el pomo de cada puerta de camino a casa",
        ),
        (
            "looks at a stranger's boots before looking at the face",
            "se fija en las botas de cada forastero antes que en su cara",
        ),
        ("salutes only when nobody is looking", "saluda solo cuando nadie mira"),
        ("sleeps lightly and boasts of it", "duerme con el sueño ligero y presume de ello"),
        (
            "wears a whistle on a cord and has been heard to blow it only once",
            "lleva un silbato colgado de un cordón y solo se le ha oído usarlo una vez",
        ),
        (
            "talks with one hand always resting near the belt",
            "habla con una mano siempre cerca del cinto",
        ),
    ],
    "priest": [
        (
            "speaks softly and expects to be heard at the back",
            "habla bajo y espera que se le oiga desde el fondo",
        ),
        (
            "blesses things nobody asked to have blessed, such as boots and bread",
            "bendice cosas que nadie ha pedido, como las botas o el pan",
        ),
        (
            "pauses at the end of each prayer as if listening for an answer",
            "se detiene al final de cada oración como si esperara una respuesta",
        ),
        (
            "never accepts a gift without giving something small in return",
            "nunca acepta un regalo sin dar algo pequeño a cambio",
        ),
        (
            "smells of incense and candle wax even far from any altar",
            "huele a incienso y a cera incluso lejos de cualquier altar",
        ),
        (
            "kneels easily, to the young and to the old as readily as in prayer",
            "se arrodilla con facilidad, ante jóvenes y ancianos igual que en la oración",
        ),
    ],
    "trader": [
        (
            "names a price and then looks away, as if it were embarrassing",
            "dice un precio y mira hacia otro lado, como si le diera apuro",
        ),
        (
            "weighs every coin in the palm before putting it away",
            "sopesa cada moneda en la palma antes de guardarla",
        ),
        (
            "knows the price of everything and the use of very little",
            "conoce el precio de todo y la utilidad de muy poco",
        ),
        ('never says no, only "not at that price"', "nunca dice que no, solo «a ese precio, no»"),
        (
            "keeps the accounts in a book full of little drawn animals instead of figures",
            "lleva las cuentas en un libro lleno de animalitos dibujados en vez de cifras",
        ),
        (
            "gives a pinch of salt with every deal, for luck",
            "regala una pizca de sal con cada trato, para dar suerte",
        ),
    ],
    "healer": [
        (
            "washes {his|her} hands between the sentences of bad news",
            "se lava las manos entre frase y frase cuando da malas noticias",
        ),
        ("tastes every remedy before giving it", "prueba cada remedio antes de darlo"),
        ("prescribes a walk before any medicine", "receta un paseo antes que cualquier medicina"),
        (
            "carries a satchel that clinks softly at every step",
            "lleva un zurrón que tintinea suavemente a cada paso",
        ),
        (
            "asks about the sleep before asking about the pain",
            "pregunta por el sueño antes que por el dolor",
        ),
        (
            "keeps a bowl of dried apricots for the frightened",
            "guarda un cuenco de orejones para los asustados",
        ),
    ],
    "soldier": [
        (
            "stands straight as a spear even at ease",
            "se mantiene recto como una lanza incluso en descanso",
        ),
        ("polishes the boots before the weapons", "lustra primero las botas y después las armas"),
        ("calls every room a position", "llama «posición» a cualquier habitación"),
        (
            "counts the steps aloud when crossing an open yard",
            "cuenta los pasos en voz alta al cruzar un patio abierto",
        ),
        (
            "starts every story with the weather of that day",
            "empieza cada historia por el tiempo que hacía ese día",
        ),
        ("eats last and eats fast", "come {el último|la última} y come deprisa"),
    ],
}

# More options
TRAITS += pairs(MORE_GENERAL)

for _tag, _block in (
    ("ruler", MORE_RULER),
    ("guard", MORE_GUARD),
    ("priest", MORE_PRIEST),
    ("trader", MORE_TRADER),
    ("healer", MORE_HEALER),
    ("soldier", MORE_SOLDIER),
):
    ROLE_TRAITS[_tag] += pairs(_block)

# More options
TRAITS += pairs(FURTHER_GENERAL)

for _tag, _block in (
    ("ruler", FURTHER_RULER),
    ("guard", FURTHER_GUARD),
    ("priest", FURTHER_PRIEST),
    ("trader", FURTHER_TRADER),
    ("healer", FURTHER_HEALER),
    ("soldier", FURTHER_SOLDIER),
):
    ROLE_TRAITS[_tag] += pairs(_block)
