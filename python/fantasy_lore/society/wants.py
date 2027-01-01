"""What somebody wants now and what somebody hides, in English and Spanish.

A motivation is an infinitive phrase read after "wants to" ("wants to pay off an old debt
before the winter"); a secret is a verb phrase in the third person, for the game master only.
Neither says anything about the place or the settlement, nor about the family, so any motivation
and any secret go with any trait. ``{a|b}`` marks a word that depends on the gender of the
person (masculine first).

The secrets are in ``society.secrets``.
"""

from ..lore_blocks import pairs

# More wants: what somebody wants now (see ``society.wants``).
#
# One option a line, English and Spanish apart by `` || ``, written like those of the first list: an
# infinitive phrase read after "wants to" ("wants to master one difficult technique before the year
# is out"), with ``{he|she}`` marks for the gender of the person. They say nothing about the family
# or the place, nothing that reads or writes (a person may be one who never learned to), and the
# words that other code reads keep their markers (``factions.relation_render.FORBIDDEN``).
# ``society.wants`` appends them with ``added_pairs``; ``tests/test_society_more.py`` holds them to
# these rules.

MORE_WANTS = """
# craft and work
master one difficult technique before the year is out || dominar una técnica difícil antes de que acabe el año
build, with {his|her} own hands, something that stands without nails || construir con sus propias manos algo que se sostenga sin clavos
make the finest loaf anyone has ever tasted, just once || hacer el mejor pan que nadie haya probado, aunque sea una vez
finish a piece of work so well that nobody dares to alter it || terminar una obra tan bien que nadie se atreva a retocarla
be paid in full for a job that was done years ago || cobrar por entero un trabajo hecho hace años
find the old tool that was lost when the workshop moved || encontrar la vieja herramienta que se perdió en la mudanza del taller
outdo the best craftsman three days' ride away || superar al mejor artesano que hay a tres jornadas de camino
repair something everybody had given up as broken || arreglar algo que todos daban por estropeado
open a place of {his|her} own, however small || abrir un negocio propio, por pequeño que sea
rebuild the roof of a house that has stood empty for years || reconstruir el tejado de una casa vacía desde hace años
learn the secret of a dye that nobody else can make || descubrir el secreto de un tinte que nadie más sabe hacer
carve one figure that looks truly alive || tallar una sola figura que parezca de verdad viva
take on an apprentice who is better than {he|she} was || tomar un aprendiz mejor de lo que fue {él|ella}
work a whole season without a single mistake || trabajar una temporada entera sin cometer un solo error
get the best price of the year for what {he|she} makes || sacar el mejor precio del año por lo que fabrica
see a finished work carried out of the workshop with a cheer || ver salir del taller una obra terminada entre vítores
get a tool made to {his|her} own measure by the finest smith || conseguir una herramienta hecha a su medida por el mejor herrero
discover why the same joint always fails || descubrir por qué falla siempre la misma junta
work one day in a place where everything is in order || trabajar un día en un lugar donde todo esté en su sitio
leave the workbench to somebody who loves it as much || dejar el banco de trabajo a alguien que lo quiera tanto
get through one winter without a single job going wrong || pasar un invierno sin que ningún trabajo salga mal
stop being asked for the same cheap thing over and over || dejar de recibir el mismo encargo barato una y otra vez
build a small boat that has never been tried on the water || construir un bote pequeño que nunca se haya probado en el agua
have a workshop with a window that looks over the fields || tener un taller con una ventana que dé a los campos
earn a name for one thing only, and for it to be good || ganarse fama por una sola cosa, y que sea buena
make a single piece of cloth that outlives {him|her} || tejer una sola pieza de tela que le sobreviva
teach a hard skill to somebody who does not want to learn it || enseñar un oficio duro a alguien que no quiere aprenderlo
see the fruit of a long labour in one afternoon || ver el fruto de un largo trabajo en una sola tarde
get a final answer from a supplier who always says "next week" || obtener una respuesta definitiva de un proveedor que siempre dice «la semana que viene»
turn a pastime into something that pays || convertir una afición en algo que dé de comer
work for once without being watched || trabajar por una vez sin que nadie {lo|la} vigile
take a long rest from the trade and not feel guilty || tomarse un largo descanso del oficio sin sentirse culpable
test a new idea that all the old masters call foolish || probar una idea nueva que todos los viejos maestros llaman necedad
make a gift worth more than {his|her} wage || hacer un regalo que valga más que su jornal
find the exact piece that finishes an old job || hallar la pieza exacta que remata un trabajo antiguo
# faith and the unseen
see a miracle, even a very small one, with {his|her} own eyes || ver un milagro, aunque sea pequeñísimo, con sus propios ojos
make a pilgrimage to a holy place far away and come back changed || hacer una peregrinación a un lugar sagrado muy lejano y volver {cambiado|cambiada}
build a small shrine at a crossroads where there was none || levantar un pequeño altar en un cruce de caminos donde no había ninguno
be forgiven by a god {he|she} has not spoken to in years || ser {perdonado|perdonada} por un dios con el que no habla desde hace años
light a lamp that will never be allowed to go out || encender una lámpara que no se deje apagar jamás
hear a voice in the silence, just once || oír una voz en el silencio, aunque sea una vez
earn a place at an ancient festival that has never accepted outsiders || conseguir un puesto en una antigua fiesta que nunca ha aceptado a forasteros
find out whether the old gods are listening or merely polite || averiguar si los viejos dioses escuchan o solo son educados
keep a sacred day with its full old rites, as they were done || celebrar un día sagrado con todos sus ritos antiguos, tal como se hacían
make an offering so generous that it is talked about for years || hacer una ofrenda tan generosa que se hable de ella durante años
settle a quarrel between two who each claim to speak for the same god || zanjar la disputa entre dos que dicen hablar en nombre del mismo dios
be given a hint about a decision that cannot be made by reason || recibir una pista sobre una decisión que la razón no puede tomar
carry out a vow made on a very bad night || cumplir un voto hecho en una noche muy mala
go through a whole season without once asking for anything in prayer || pasar toda una temporada sin pedir nada en la oración
bless a new well, a new hearth and a new field in one year || bendecir un pozo nuevo, un hogar nuevo y un campo nuevo en un mismo año
learn the real name of the spirit that lives in the old tree || saber el verdadero nombre del espíritu que vive en el árbol viejo
find a quiet place for prayer that nobody else knows || encontrar un lugar tranquilo para rezar que nadie más conozca
understand why one prayer was answered and another was not || comprender por qué una oración fue atendida y otra no
see the first light of the longest day from a high place || ver la primera luz del día más largo desde un lugar alto
return something to a shrine that was taken from it long ago || devolver a un santuario algo que se le arrebató hace mucho
learn to be at peace with a god who does not answer || aprender a estar en paz con un dios que no responde
walk the old processional road once, in full, barefoot || recorrer una vez entero el antiguo camino de las procesiones, {descalzo|descalza}
find a reason to believe that is not fear || encontrar una razón para creer que no sea el miedo
hear the old songs sung again in the old way || oír otra vez los cantos antiguos, cantados a la antigua usanza
# journeys and far places
see the open sea at least once before the end of the year || ver el mar abierto al menos una vez antes de que acabe el año
cross the pass that has turned back every traveller since last autumn || cruzar el paso que ha hecho volver a todos los viajeros desde el otoño pasado
visit a place that is only a name in an old song || visitar un lugar que solo es un nombre en una canción antigua
ride from one end of the land to the other without stopping to sleep in the same bed twice || cabalgar de un extremo a otro de la tierra sin dormir dos veces en la misma cama
walk away from everything for one season and see who notices || marcharse de todo por una temporada y ver quién se da cuenta
return to the place where {he|she} was happiest and find it unchanged || volver al lugar donde fue más feliz y encontrarlo sin cambios
find a new road that is faster than the old one || encontrar un camino nuevo más rápido que el viejo
carry a message across the mountains with no one the wiser || llevar un mensaje al otro lado de las montañas sin que nadie se entere
be on the road at the very first thaw of spring || estar en el camino con el primer deshielo de la primavera
reach a faraway land of which the stories say too much || llegar a una tierra lejana de la que las historias hablan demasiado
sleep one night on a high hill under the full moon || dormir una noche en una colina alta bajo la luna llena
follow a river from its source to the point where it ends || seguir un río desde su fuente hasta donde acaba
sail once on a big ship and be not seasick || navegar una vez en un barco grande sin marearse
go where the roads run out, and a little further || ir donde se acaban los caminos, y un poco más allá
camp for a night beside the ruins everyone avoids || acampar una noche junto a las ruinas que todos evitan
see snow fall on a place where it never does || ver nevar en un lugar donde nunca nieva
find the spring from which a famous healing water comes || dar con el manantial de donde viene una famosa agua curativa
spend a whole day on foot with no thought of arriving || pasar un día entero caminando sin pensar en llegar
catch up with a caravan that left without {him|her} || alcanzar una caravana que salió sin {él|ella}
make a long journey in good company for once || hacer un viaje largo en buena compañía por una vez
cross the border at night and be on the other side by dawn || cruzar la frontera de noche y estar al otro lado al amanecer
find the place a traveller once described, exactly as described || encontrar el lugar que describió un viajero, tal como lo describió
take the old salt road at least once in a lifetime || recorrer el viejo camino de la sal al menos una vez en la vida
see how the land looks from the highest pass within a week's walk || ver cómo se ve la tierra desde el puerto de montaña más alto en una semana de camino
leave and come back so that everybody knows {he|she} chose to || irse y volver para que todos sepan que fue por decisión propia
find a country where the people say what they mean || encontrar un país donde la gente diga lo que piensa
eat a meal of every kind of food the trade roads can offer || probar un plato de cada clase de comida que ofrecen los caminos de los mercaderes
ride at dawn to the farthest hill and see the view || cabalgar al amanecer hasta la colina más lejana para ver el paisaje
go back to a place where {he|she} was well treated and say thank you || regresar a un lugar donde {lo|la} trataron bien y dar las gracias
# friends, rivals and neighbours
be asked, just once, to tell a joke at a feast || ser {invitado|invitada}, solo una vez, a contar un chiste en un banquete
make a friend of the neighbour who has never said a kind word || hacerse {amigo|amiga} del vecino que nunca ha dicho una palabra amable
be forgiven by an old friend for something that was never {his|her} fault || ser {perdonado|perdonada} por un viejo amigo por algo que nunca fue culpa suya
get a straight answer from somebody who always evades || obtener una respuesta clara de alguien que siempre da evasivas
out-stubborn a neighbour in a feud about a fence || vencer en tozudez a un vecino en una disputa por una valla
find a companion for long evenings who does not talk too much || encontrar compañía para las tardes largas que no hable demasiado
learn who it was that spoke up on {his|her} behalf, years ago || saber quién habló en su favor hace años
make the grumpiest person in the street smile || hacer sonreír a la persona más gruñona de la calle
watch an old rival fail, politely || ver fracasar a un viejo rival, con toda cortesía
give a very fine gift to somebody who cannot repay it || hacer un regalo muy fino a alguien que no puede devolverlo
find a person who laughs at the same things || encontrar a alguien que se ría de las mismas cosas
bury a quarrel by sharing a meal with the other side || enterrar una disputa compartiendo una comida con la otra parte
be missed for a day by somebody who never says so || ser {echado|echada} de menos un solo día por alguien que nunca lo dice
stand up to a bully without being hurt || plantar cara a un matón sin salir malparado
take the side of the weaker neighbour, for once, and win || ponerse de parte del vecino más débil, por una vez, y ganar
get an old rival to admit, in front of others, that {he|she} was right || conseguir que un viejo rival admita, ante los demás, que {él|ella} tenía razón
lend a hand to somebody who has never asked for help || echar una mano a alguien que nunca ha pedido ayuda
become indispensable to somebody without them knowing || volverse imprescindible para alguien sin que lo sepa
reconcile two neighbours without either learning who did it || reconciliar a dos vecinos sin que ninguno sepa quién lo hizo
keep up a friendship by sending only the funny news || mantener una amistad mandando solo las noticias graciosas
be the one who is called first when something goes wrong || ser a quien llaman primero cuando algo sale mal
give a stranger a better welcome than {he|she} was given || dar a un forastero una mejor acogida que la que recibió {él|ella}
stand next to a friend at an important moment, as promised || estar junto a un amigo en un momento importante, como prometió
stop being the person that everyone confides in || dejar de ser la persona a quien todos se lo cuentan todo
win the respect of the one who has always looked down on {him|her} || ganarse el respeto de quien siempre {lo|la} ha mirado por encima del hombro
be thanked by a stranger for something {he|she} has no memory of || recibir las gracias de un desconocido por algo que no recuerda
see two stubborn neighbours finally share a well || ver cómo dos vecinos tercos acaban compartiendo un pozo
find a quiet place where a friend can come and stay as long as needed || encontrar un rincón tranquilo donde un amigo pueda quedarse el tiempo que haga falta
learn what the neighbours really say about {him|her} when {he|she} is not there || saber qué dicen de {él|ella} los vecinos cuando no está delante
repay an insult with an unexpected kindness and watch what happens || pagar un insulto con una amabilidad inesperada y ver qué ocurre
# honour, justice and local politics
see a long-standing wrong finally put right in public || ver reparado en público un viejo agravio
have a law changed, just one, and see the difference || lograr que se cambie una ley, solo una, y ver la diferencia
win an important vote by a single voice || ganar una votación importante por un solo voto
make an honest person the head of something important || poner a una persona honrada al frente de algo importante
see a corrupt official quietly removed || ver apartado, sin escándalo, a un funcionario corrupto
be asked for advice by the person who is really in charge || ser {consultado|consultada} por quien de verdad manda
end an old feud between two houses without a single drop of blood || acabar con una vieja enemistad entre dos casas sin una gota de sangre
be the first to hear the next big announcement || ser quien primero oiga el próximo gran anuncio
settle, once and for all, the argument that split the street || zanjar de una vez por todas la discusión que dividió la calle
see justice done in one case where it was thought impossible || ver hacer justicia en un caso donde se creía imposible
keep a promise made to the whole community || cumplir una promesa hecha a toda la comunidad
make sure that the weakest are fed before the strongest || conseguir que coman primero los más débiles
clear the name of somebody wrongly accused || limpiar el nombre de alguien acusado injustamente
serve a term in office and leave it cleaner than it was found || cumplir un mandato y dejarlo más limpio de lo que lo encontró
see a tax cut that was promised long ago || ver la rebaja de impuestos que se prometió hace tanto
become so useful to those in power that nobody dares refuse {him|her} || volverse tan útil a quienes mandan que nadie se atreva a negarle nada
keep one place free of politics, if only a single room || mantener un lugar libre de política, aunque sea una sola sala
be thanked in public for something done in private || recibir gracias en público por algo hecho en privado
get a bickering assembly to agree on one thing, any thing || lograr que una asamblea discutidora se ponga de acuerdo en una cosa, la que sea
see a toll that everybody hates abolished || ver abolido un peaje que todo el mundo odia
get a fair price for a whole season's work || conseguir un precio justo por el trabajo de toda una temporada
put a stop to a rumour before it hardens into a fact || cortar un rumor antes de que se endurezca hasta volverse un hecho
persuade the most stubborn person in the room to change course || convencer a la persona más obstinada de la sala de que cambie de rumbo
be the quiet voice that decides a vote || ser la voz discreta que decide una votación
keep a hard-won peace through another winter || mantener una paz ganada con esfuerzo durante otro invierno
see a rule broken for a good reason and without a penalty || ver romper una norma por una buena razón y sin castigo
have a seat at the table where the real decisions are taken || tener un asiento en la mesa donde se toman las verdaderas decisiones
return to office with clean hands || volver a un cargo con las manos limpias
become, if only for an evening, the person everybody asks to dance || ser, aunque solo sea una velada, la persona a quien todos piden bailar
set a worthy example for those who watch || dar un ejemplo digno a los que observan
# body, health and comfort
sleep one whole night without waking || dormir una noche entera sin despertarse
get rid of a hoarse voice that has lasted since the spring || librarse de una voz ronca que dura desde la primavera
walk the length of the valley without stopping to rest || recorrer el valle de punta a punta sin parar a descansar
eat a hot meal sitting down, in peace || comer caliente y sentado, con tranquilidad
have a bed that does not creak || tener una cama que no cruja
be warm all the winter through || pasar todo el invierno con calor
dance one whole evening without feeling the knees || bailar una velada entera sin notar las rodillas
get back the use of a hand that was hurt long ago || recuperar el uso de una mano que se lastimó hace mucho
see clearly again, at least for one day || volver a ver con claridad, al menos un día
lose the weight of a heavy habit || perder el peso de una costumbre pesada
bathe in hot water until the fingers wrinkle || bañarse en agua caliente hasta que se arruguen los dedos
sing in tune once, in front of people || cantar afinado una vez, delante de la gente
run the length of the field and not be breathless || correr de un extremo a otro del campo sin quedarse sin aliento
stop biting the nails, finally || dejar por fin de morderse las uñas
find a chair that does not hurt the back || dar con una silla que no haga daño a la espalda
live to see {his|her} hair turn a distinguished white || vivir lo bastante para ver cómo el pelo se le vuelve de un blanco distinguido
swim across the deep pond that frightens everybody || cruzar a nado el estanque profundo que asusta a todos
get through a whole feast without overeating || pasar un banquete entero sin comer de más
learn to sit still for an entire hour || aprender a estarse quieto una hora entera
have a day without one complaint from the body, whatever the weather || tener un día sin una sola queja del cuerpo, haga el tiempo que haga
sleep in the warm for a whole month, with no thought of work || dormir al calor un mes entero, sin pensar en el trabajo
climb the hill behind the house without stopping || subir la colina de detrás de casa sin detenerse
eat a fine fruit that grows only far away || comer una fruta fina que solo crece muy lejos
be rid of a nightmare that comes every year || librarse de una pesadilla que vuelve cada año
find a perfume that smells exactly like a vanished summer || encontrar un perfume que huela exactamente a un verano que ya no está
sit in the sun on a stone bench and do nothing at all || sentarse al sol en un banco de piedra y no hacer absolutamente nada
# curiosity, learning and the unknown
learn to play an instrument well enough to be asked to stop || aprender a tocar un instrumento lo bastante bien como para que le pidan que pare
understand how the stars move through the year || entender cómo se mueven las estrellas a lo largo del año
find out what lies at the bottom of the old well || averiguar qué hay en el fondo del pozo viejo
learn a language spoken by nobody within a hundred miles || aprender una lengua que nadie hable en cien millas a la redonda
find the answer to a riddle that has defeated three generations || hallar la solución a un acertijo que ha vencido a tres generaciones
know for certain whether a story heard long ago was true || saber con certeza si era cierta una historia que oyó hace mucho
see a rare beast that is said to live far from any road || ver una bestia rara que dicen que vive lejos de cualquier camino
count every tree in a wood, and be right || contar todos los árboles de un bosque y no equivocarse
find a use for a thing that nobody can explain || encontrar el uso de una cosa que nadie sabe explicar
find out why a bridge stands where nobody needs one || averiguar por qué hay un puente donde nadie lo necesita
meet the oldest person alive and ask just one question || conocer a la persona más anciana de todas y hacerle una sola pregunta
find out what a certain stranger does all day || averiguar qué hace todo el día cierto forastero
learn to judge the weather as well as a shepherd || aprender a juzgar el tiempo tan bien como un pastor
unravel a mystery that most have forgotten || desentrañar un misterio que casi todos han olvidado
discover what the old locked chest holds || descubrir qué guarda el viejo arcón cerrado con llave
tame an animal that others call wild || domesticar a un animal que otros llaman salvaje
find out which of two competing stories is the truth || averiguar cuál de dos historias contrapuestas es la verdadera
learn a trade completely unlike {his|her} own || aprender un oficio totalmente distinto del suyo
see the inside of a place that is always locked || ver el interior de un lugar que siempre está cerrado
follow a strange sound to its source || seguir un sonido extraño hasta su origen
know, at last, what an old stone circle was for || saber, por fin, para qué servía un viejo círculo de piedras
meet somebody who has actually seen what everyone only talks about || conocer a alguien que haya visto de verdad aquello de lo que todos solo hablan
try every kind of cheese the region can offer || probar todas las clases de queso que da la región
turn a strange dream into a clear plan || convertir un sueño extraño en un plan claro
learn what the birds are saying, or at least pretend convincingly || aprender qué dicen los pájaros, o al menos fingirlo con convicción
understand the rules of an old game that no one plays any more || entender las reglas de un juego antiguo al que ya nadie juega
tell how many days will pass before the first frost, and be right || calcular cuántos días faltan para la primera helada y acertar
find the origin of a custom nobody can explain || hallar el origen de una costumbre que nadie sabe explicar
learn to see in the dark with nothing but patience || aprender a ver en la oscuridad con solo paciencia
# money, property and trade
buy back the land that was sold in a bad year || recomprar la tierra que se vendió en un mal año
strike a bargain so good that the other side thanks {him|her} || cerrar un trato tan bueno que la otra parte se lo agradezca
own a house with a stair, a cellar and a door that locks || tener una casa con escalera, bodega y una puerta que cierre con llave
have enough money that nobody can call the spending of it foolish || tener tanto dinero que nadie pueda tachar de necio gastarlo
save a fixed sum each month and never touch it || ahorrar una suma fija cada mes sin tocarla nunca
give away a fortune and not miss it || regalar una fortuna sin echarla de menos
buy a field with a view of nothing at all, just to have it || comprar un campo sin vistas de ninguna clase, solo por tenerlo
get a good price for something that was thought worthless || sacar un buen precio de algo que se creía sin valor
be the first to sell a new kind of goods in the region || ser {el primero|la primera} en vender una clase nueva de mercancía en la región
double the stock in the storehouse in a single year || duplicar las existencias del almacén en un solo año
get out of a bargain that was struck in haste || librarse de un trato cerrado a toda prisa
make enough from one good trade to rest for a year || ganar lo bastante en un buen negocio para descansar un año
find a buyer for the thing nobody wants and has not sold in years || encontrar comprador para lo que nadie quiere y no se vende desde hace años
buy the best of the best only once, and keep it for life || comprar una sola vez lo mejor de lo mejor y conservarlo toda la vida
reach the day when worry about money no longer decides the mood || llegar al día en que la preocupación por el dinero deje de decidir el humor
be able to afford a very good cloak || poder permitirse una capa muy buena
see a modest investment grow into a real business || ver crecer una modesta inversión hasta convertirse en un negocio de verdad
win a wager that everyone said {he|she} would lose || ganar una apuesta que todos decían que perdería
find a new customer who pays on the day || encontrar un cliente nuevo que pague el mismo día
find a partner who is exactly as honest as {he|she} claims to be || encontrar un socio tan honrado como dice ser
sell the lot and start over somewhere cheaper || venderlo todo y empezar de nuevo en un sitio más barato
keep a little money back for a rainy day, then spend it on a sunny one || guardar un poco de dinero para un día de lluvia y gastarlo en uno de sol
pay the full wage to everyone who works for {him|her}, on time, every time || pagar el salario completo a todos los que trabajan para {él|ella}, a tiempo y siempre
own a share of a ship that actually comes home || tener una parte de un barco que de verdad vuelva a puerto
become so well known that prices do not need to be named || volverse tan {conocido|conocida} que no haga falta decir los precios
find a rare coin at the bottom of a purse || encontrar una moneda rara al fondo de una bolsa
give something away to somebody who truly needs it, and make sure it is used || dar algo a quien de verdad lo necesita y asegurarse de que se use
build a store of grain that would last through two bad winters || reunir una reserva de grano que dure dos inviernos malos
get paid back the money lent to a friend, without losing the friend || cobrar lo prestado a un amigo sin perder al amigo
spend a day buying only things that bring a smile || pasar un día comprando solo cosas que den alegría
# music, feasts and small joys
lead the dance at the next midsummer feast || abrir el baile en la próxima fiesta de mitad del verano
hear a full choir sing in tune just once || oír a un coro entero cantar afinado aunque sea una vez
learn the whole of a long song by heart, every verse || aprender entera de memoria una canción larga, con todos los versos
have a house so full of laughter that the neighbours complain || tener una casa tan llena de risas que los vecinos se quejen
give a feast that nobody leaves hungry or sober || dar un banquete del que nadie salga con hambre ni sereno
find an instrument with a voice like an old friend || encontrar un instrumento con voz de viejo amigo
see a play performed by travelling players and cry at the right part || ver una función de cómicos ambulantes y llorar en el momento justo
win the contest for the best pie, the loudest laugh or the longest tale || ganar el concurso del mejor pastel, la risa más fuerte o el cuento más largo
sit by the fire on the longest night with nothing to do || sentarse junto al fuego la noche más larga sin nada que hacer
have a song made about {him|her}, even a bad one || oír una canción compuesta sobre {él|ella}, aunque sea mala
be the one who strikes up the song when the room goes quiet || ser quien rompa a cantar cuando la sala se queda en silencio
bring a little colour to a grey house with flowers || llevar un poco de color a una casa gris con flores
host one evening where everyone tells a true story || organizar una velada en la que todos cuenten una historia verdadera
taste the wine of the year in which the best harvest was gathered || probar el vino del año de mejor cosecha
whistle a tune that makes strangers smile || silbar una melodía que haga sonreír a los desconocidos
dress up as somebody else for a night and not be recognised || disfrazarse de otra persona una noche sin que {lo|la} reconozcan
learn the steps of a dance that is forgotten || aprender los pasos de un baile ya olvidado
be at a wedding where nothing goes wrong || estar en una boda en la que no salga nada mal
find the perfect spot for an evening of stars and cold meat || encontrar el sitio perfecto para una velada de estrellas y fiambre
paint the front of the house in a colour nobody has used before || pintar la fachada de la casa de un color que nadie haya usado antes
play a game with strangers and lose with grace || jugar con desconocidos y perder con elegancia
whistle at a bird and have it answer, on purpose this time || silbar a un pájaro y que conteste, esta vez a propósito
build the biggest bonfire the feast has ever seen || levantar la hoguera más grande que haya visto la fiesta
carve a wooden bird for every house in the street || tallar un pajarito de madera para cada casa de la calle
sleep through a thunderstorm with no fear || dormir durante una tormenta sin miedo
have a quiet drink with an old enemy and say nothing hurtful || tomar una copa tranquila con un viejo enemigo sin decir nada hiriente
make a perfect fire, one that burns all night without being touched || hacer un fuego perfecto, que arda toda la noche sin tocarlo
keep a corner of the garden wild, for the sake of the bees || dejar un rincón del jardín salvaje, por las abejas
win a race that nobody remembers entering || ganar una carrera en la que nadie recuerda haberse inscrito
spend a whole evening telling lies, all of them harmless || pasar una velada entera contando mentiras, todas inofensivas
# the past, regret and redemption
undo a bad decision made on a single bad evening || deshacer una mala decisión tomada en una sola mala noche
be recognised by somebody from the old days and not be ashamed || ser {reconocido|reconocida} por alguien de los viejos tiempos sin sentir vergüenza
confess an old lie to the person it hurt most || confesar una vieja mentira a la persona a quien más dañó
take back a harsh word said in anger a long time ago || retirar una palabra dura dicha con rabia hace mucho
make a public gift to the people {he|she} once cheated || hacer un regalo público a la gente a la que una vez engañó
stop the habit of lying about small things || perder la costumbre de mentir en cosas pequeñas
forget a face that appears at the edge of every crowd || olvidar una cara que aparece al borde de cada multitud
lay down a heavy memory beside a still pool || dejar un recuerdo pesado junto a un estanque quieto
have one friendship that has never been disappointed || tener una sola amistad que nunca haya decepcionado
face the one person {he|she} has been avoiding for years || hacer frente a la persona a la que lleva años evitando
speak the name of somebody that is never spoken at the table || pronunciar el nombre de alguien que nunca se dice en la mesa
carry on with the work of somebody who left it unfinished || continuar la obra de alguien que la dejó inacabada
rid {himself|herself} of an old nickname that has stuck like tar || librarse de un apodo viejo que se pega como la brea
sleep without thinking of a decision that cannot be undone || dormir sin pensar en una decisión que no se puede deshacer
come back to a place after a long absence and be welcomed || volver a un lugar tras una larga ausencia y ser {bien recibido|bien recibida}
learn to accept the compliment instead of changing the subject || aprender a aceptar un cumplido en lugar de cambiar de tema
become somebody who is not afraid of the dark || convertirse en alguien que no tema a la oscuridad
shake off the habit of apologising for everything || quitarse la costumbre de pedir perdón por todo
make good a harm that was done by accident || reparar un daño causado sin querer
return a lost thing to an owner who gave up looking || devolver una cosa perdida a su dueño, que ya había dejado de buscarla
get over a fear of heights by climbing something small, then something bigger || vencer el miedo a las alturas subiendo a algo pequeño y luego a algo mayor
look at an old wound without wincing || mirar una vieja herida sin hacer una mueca
find the courage to ask for what {he|she} deserves || reunir valor para pedir lo que merece
let a grudge go on a fine morning || soltar un rencor en una buena mañana
see a mistake from long ago taken for just that || ver que un error de hace mucho se toma por lo que fue, solo un error
prove that a rumour about {him|her} was never true || demostrar que un rumor sobre {él|ella} nunca fue cierto
stop looking over {his|her} shoulder on the road home || dejar de mirar por encima del hombro en el camino de vuelta
shed a role that has become too heavy to carry || deshacerse de un papel que ya pesa demasiado
become the kind of person {he|she} needed back then || llegar a ser la clase de persona que necesitó entonces
"""

MORE_RULER = """
make one decision that nobody can call a compromise || tomar una decisión que nadie pueda llamar un arreglo a medias
be remembered for one thing that did not need a war || ser {recordado|recordada} por algo que no hiciera falta una guerra para lograr
have an honest adviser, and learn to listen to that adviser || tener un consejero honrado y aprender a escucharlo
finish a hall or a bridge that a predecessor began || terminar un edificio o un puente que empezó un predecesor
go one whole season without a complaint about the roads || pasar una temporada entera sin una queja por los caminos
step down on {his|her} own terms, while still wanted || retirarse a su manera, cuando aún {lo|la} quieren
stop being the last one to hear what is said in the street || dejar de ser quien se entera el último de lo que se dice en la calle
find out which friends are friends of the office alone || saber qué amigos lo son solo del cargo
reconcile two bitter factions without raising either || reconciliar a dos facciones enfrentadas sin favorecer a ninguna
see a quiet week, a full granary and a good mood on the same day || ver una semana tranquila, un granero lleno y buen humor el mismo día
shorten the long meetings by one hour, then another || acortar las reuniones largas una hora, y luego otra
rule for a year without making a single enemy || gobernar un año sin hacerse un solo enemigo
keep a calm head on the day that matters most || mantener la cabeza fría el día que más importa
hand over a well-run place to a successor who deserves it || entregar un lugar bien llevado a un sucesor que lo merezca
walk through the whole place unrecognised for one afternoon || recorrer todo el lugar una tarde sin que nadie {lo|la} reconozca
see the quarrel over the water rights end || ver terminar la disputa por los derechos de agua
earn the trust of the neighbours across the border || ganarse la confianza de los vecinos del otro lado de la frontera
offer a feast that reconciles all the factions at one table || ofrecer un banquete que reconcilie a todas las facciones en una mesa
pay off the cost of the last building project || terminar de pagar el coste de la última obra
learn what is really said about {him|her} behind {his|her} back || saber qué se dice de verdad de {él|ella} a sus espaldas
find a use for the empty hall that everybody ignores || encontrar un uso para la sala vacía que todos ignoran
make the most unpopular rule popular || conseguir que la norma más impopular se vuelva popular
have a day in office with nothing to decide || pasar un día en el cargo sin nada que decidir
"""

MORE_GUARD = """
catch the thief who has outwitted three patrols || atrapar al ladrón que ha burlado a tres patrullas
go a full night without a single alarm || pasar una noche entera sin una sola alarma
be trusted with the key to the last locked door || ganarse que le confíen la llave de la última puerta cerrada
keep one promise made to a prisoner || cumplir una promesa hecha a un preso
give a green recruit the courage that nobody gave {him|her} || dar a un recluta novato el valor que nadie le dio a {él|ella}
find a lost trinket and know to whom it belonged || encontrar una baratija perdida y saber a quién pertenecía
get a grudging "well done" from the most difficult citizen || recibir un «bien hecho» a regañadientes del ciudadano más difícil
walk the round in daylight for a change || hacer la ronda a plena luz del día por una vez
settle a dispute so fairly that both sides buy {him|her} a drink || zanjar una disputa con tanta justicia que las dos partes {lo|la} inviten a una copa
know every alley well enough to walk it blindfold || conocer cada callejón lo bastante bien como para recorrerlo con los ojos vendados
be called to a quiet matter for once, with no shouting || ser {llamado|llamada} a un asunto tranquilo, por una vez, sin gritos
see the worst bully of the street laughed at || ver cómo se ríen del peor matón de la calle
close the case that has been open since {his|her} first day || cerrar el caso que sigue abierto desde su primer día
finish a shift without having to explain anything to anyone || acabar un turno sin tener que dar explicaciones a nadie
get the better of a smuggler without drawing a blade || vencer a un contrabandista sin desenvainar
earn the respect of the people who fear the watch || ganarse el respeto de quienes temen a la guardia
have a night when the whole watch is on time and sober || tener una noche en que toda la guardia llegue a su hora y sobria
put one dangerous person where they can do no harm || poner a una persona peligrosa donde no pueda hacer daño
hold a post long enough to see a recruit become a veteran || mantener un puesto el tiempo justo para ver a un recluta hacerse veterano
find out who has been leaving small gifts at the door of the watch || averiguar quién deja pequeños regalos en la puerta de la guardia
see the old door of the watchhouse mended before the next storm || ver reparada la vieja puerta del puesto de guardia antes de la próxima tormenta
arrest nobody for a month, and be thanked for it || no detener a nadie en un mes y recibir las gracias por ello
learn to tell a true alibi from a good one || aprender a distinguir una coartada verdadera de una buena
get through a festival without a single fight || pasar una fiesta sin una sola pelea
stand down, just once, and let somebody else keep the watch || hacerse a un lado, solo una vez, y dejar que otro vigile
"""

MORE_PRIEST = """
keep the sanctuary lamp lit through a winter of storms || mantener encendida la lámpara del santuario durante un invierno de tormentas
lead a procession in which everybody walks in step, for once || guiar una procesión en la que todos caminen al mismo paso, por una vez
hear one honest confession that needs no absolution || oír una confesión sincera que no necesite absolución
teach a stubborn sceptic one prayer that works for such a person || enseñar a un escéptico terco una oración que le sirva
repair the old altar with the original stones || reparar el viejo altar con las piedras originales
bring two quarrelling congregations to the same rite || reunir a dos congregaciones enfrentadas en un mismo rito
answer the question of a sinner without giving a sermon || responder a la pregunta de un pecador sin dar un sermón
find a quiet hour each day that belongs to nobody else || encontrar cada día una hora tranquila que no sea de nadie más
make the festival of the year so joyful that nobody remembers the cold || hacer la fiesta del año tan alegre que nadie recuerde el frío
bless a new life and mean it, as at the first time || bendecir una vida nueva y sentirlo como la primera vez
see the faithful give more than they can afford, and less than they would like || ver a los fieles dar más de lo que pueden y menos de lo que querrían
learn to laugh at {his|her} own sermons || aprender a reírse de sus propios sermones
find the last piece of a relic that has been in two halves for years || encontrar la pieza que falta de una reliquia partida en dos hace años
help a doubter find peace, not certainty || ayudar a quien duda a encontrar paz, no certeza
fast for a season without being praised for it || ayunar una temporada sin que {lo|la} alaben por ello
teach the sacred songs to those who want them, not to those who ask || enseñar los cantos sagrados a quien los desea, no a quien los pide
hold the rite in the open air, as in the old days || celebrar el rito al aire libre, como en los viejos tiempos
see an offering come back doubled, as promised by the elders || ver volver doblada una ofrenda, como prometían los antiguos
walk through the sanctuary in silence at dawn, with nobody asking for anything || recorrer el santuario en silencio al amanecer sin que nadie pida nada
learn what the faithful really pray for when they think nobody listens || saber qué piden de verdad los fieles cuando creen que nadie escucha
find a successor who has more faith than skill, and more skill than pride || encontrar un sucesor con más fe que habilidad y más habilidad que orgullo
"""

MORE_TRADER = """
sell the very last of an old stock that nobody wanted || vender lo último de un viejo género que nadie quería
have one customer who always pays in full, in coin, on time || tener un cliente que pague siempre completo, en moneda y a tiempo
stock something so rare that people travel to see it || tener un artículo tan raro que la gente viaje para verlo
meet the supplier whose name appears on every good thing || conocer al proveedor cuyo nombre aparece en todo lo bueno
get through a whole season with no stock going bad || pasar una temporada entera sin que se estropee nada de lo almacenado
find a use for the oddments at the back of the shop || encontrar utilidad a los cachivaches del fondo de la tienda
persuade a mean customer to spend generously, once || convencer a un cliente tacaño de que gaste con generosidad, una sola vez
train a worker honest enough to be left alone with the cash box || formar a un empleado tan honrado que se le pueda dejar a solas con la caja
repaint the front of the shop and have people say it is a different place || repintar la fachada de la tienda y que la gente diga que es otro sitio
win the order to supply the next big feast || ganar el encargo de abastecer el próximo gran banquete
rid the shelves of everything bought in a hurry || vaciar los estantes de todo lo comprado con prisas
find a better road for the carts and keep it secret || encontrar un camino mejor para los carros y guardar el secreto
be known as the place where one always finds what one needs || lograr que su casa sea conocida como el sitio donde siempre se encuentra lo que se necesita
close the shop for one whole day and see the street carry on || cerrar el negocio un día entero y ver cómo la calle sigue adelante
forgive a customer's debt without telling anyone || perdonar la deuda de un cliente sin decírselo a nadie
get a really good scale and trust it || conseguir una balanza muy buena y fiarse de ella
make a sale to somebody who came in only to shelter from the rain || hacer una venta a alguien que entró solo para resguardarse de la lluvia
find the buyer for a very odd thing that has sat on the shelf for years || dar con el comprador de una cosa muy rara que lleva años en el estante
offer one price for everything for a single day || ofrecer un único precio para todo durante un solo día
be a favourite stop on the road of every traveller || ser parada favorita en el camino de todo viajero
win a long-running argument with the supplier of salt || ganar una vieja disputa con el proveedor de sal
"""

MORE_HEALER = """
find out which herb is really in the old remedy that works || descubrir qué hierba lleva de verdad el viejo remedio que funciona
cure a stubborn wound that three healers could not close || curar una herida terca que tres curanderos no lograron cerrar
have a day when nobody comes to the door in pain || tener un día en que nadie llame a la puerta con dolor
grow a garden of every herb {he|she} has ever used || cultivar un huerto con todas las hierbas que ha usado alguna vez
see a patient walk out well and not look back || ver salir curado a un paciente sin que mire atrás
find an assistant with steady hands and a kind face || encontrar un ayudante con manos firmes y cara amable
learn the method of a famous healer from far away || aprender el método de un famoso curandero de muy lejos
find the root that eases a pain nothing else does || encontrar la raíz que alivia un dolor que nada más calma
have enough clean linen for a really bad winter || tener ropa blanca limpia suficiente para un invierno muy malo
see the sick rest in a room with a window and a view || ver descansar a los enfermos en una sala con ventana y vistas
sleep on a night when all the lamps in the house are dark || dormir una noche en la que todas las lámparas de la casa estén apagadas
mend a bone so well that the patient forgets it was broken || soldar un hueso tan bien que el paciente olvide que estuvo roto
be believed when {he|she} says "rest, and do nothing" || lograr que le crean cuando dice «descansa y no hagas nada»
get the fussiest patient to take the medicine without a speech || conseguir que el paciente más quisquilloso tome la medicina sin discursos
find a remedy that tastes of honey || encontrar un remedio que sepa a miel
find a name for the mystery that troubles one particular patient || dar nombre al misterio que aqueja a un paciente concreto
have a day with no need to say "I do not know" || tener un día sin necesidad de decir «no lo sé»
keep a healing garden through a dry summer || mantener un jardín curativo durante un verano seco
learn what the mountain people put on a burn || saber qué ponen en una quemadura los pueblos de la montaña
treat a hurt animal and have it return to say thank you || curar a un animal herido y que vuelva a dar las gracias
leave a store of salves for whoever comes after || dejar una reserva de ungüentos para quien venga detrás
"""

MORE_SOLDIER = """
see an old enemy turned into a decent neighbour || ver convertido en un buen vecino a un viejo enemigo
sleep a whole night in a bed that is not a cot || dormir una noche entera en una cama que no sea un catre
march through a whole season with no blisters || marchar una temporada entera sin una sola ampolla
receive an order that is clear, sensible and not countermanded || recibir una orden clara, sensata y que nadie contradiga
find a comrade of an old campaign who was believed lost || dar con un compañero de una vieja campaña al que se creía perdido
carry the standard once more, in a good cause || llevar el estandarte una vez más, por una buena causa
get an honest wage on the day it is due || cobrar una paga honrada el mismo día en que se debe
win a quarrel with the quartermaster over the boots || ganarle una disputa al intendente sobre las botas
see a green unit turn out better than it was told it would || ver cómo una unidad novata sale mejor de lo que le decían
keep a position against all expectation, and be thanked for it || mantener una posición contra todo pronóstico y recibir las gracias por ello
sing the old marching song with the whole company again || cantar la vieja canción de marcha con toda la compañía otra vez
cross the field where the great battle was fought, and feel nothing || cruzar el campo donde se libró la gran batalla sin sentir nada
be on the winning side of a skirmish that nobody will remember || estar en el bando vencedor de una escaramuza que nadie recordará
earn a rest that does not have to be justified || ganarse un descanso que no haga falta justificar
fix a flaw in the plan before it is put to the test || arreglar un fallo del plan antes de que se ponga a prueba
make a soldier of somebody who has never held a blade || hacer soldado a alguien que nunca ha sostenido una espada
learn who gave the order that nobody will own up to || saber quién dio la orden que nadie quiere asumir
choose the next posting rather than receive it || elegir el próximo destino en vez de recibirlo
see {his|her} old weapon hung over a hearth, not a battlefield || ver su arma antigua colgada sobre un hogar y no en un campo de batalla
wear the dress uniform without feeling like a fraud || vestir el uniforme de gala sin sentirse un fraude
spend the first dry night of a long campaign in a barn || pasar en un granero la primera noche seca de una larga campaña
"""


# More wants: what somebody wants now (see ``society.wants``).
#
# The same kind of list as ``society.wants``: one option a line, English and Spanish apart by
# `` || ``, an infinitive phrase read after "wants to", with ``{he|she}`` marks for the gender of
# the person; nothing about the family or the place, nothing that reads or writes, and the words
# that other code reads keep their markers (``factions.relation_render.FORBIDDEN``). ``society.wants``
# appends them with ``pairs(...)``; ``tests/test_society_more.py`` holds them to the rules.

FURTHER_WANTS = """
# fields and harvest
bring in a harvest so heavy that the barns run short of room || recoger una cosecha tan pesada que los graneros se queden sin sitio
grow one pumpkin the size of a cartwheel || criar una calabaza del tamaño de una rueda de carro
plough a perfectly straight furrow from one end of the field to the other || arar un surco perfectamente recto de un extremo al otro del campo
bring a worn-out field back to life with patience alone || devolver la vida a un campo agotado solo con paciencia
find out why one corner of the barley always ripens a week late || descubrir por qué un rincón de la cebada madura siempre una semana tarde
be first to cut the hay in a dry spring || ser {el primero|la primera} en segar el heno en una primavera seca
get the water to reach the dry end of the field || conseguir que el agua llegue al extremo seco del campo
plant an orchard that will only bear fruit for those who come later || plantar un huerto que solo dará fruto a quienes vengan después
win the prize for the best sheaf at the harvest feast || ganar el premio a la mejor gavilla en la fiesta de la cosecha
learn which of the old sayings about the weather is actually true || averiguar cuál de los viejos refranes sobre el tiempo es verdad
bring a stubborn stretch of marsh under the plough || poner bajo el arado un tramo terco de pantano
see the first green shoots on a field that everyone said would never grow anything || ver brotar lo primero verde en un campo que todos decían que no daría nada
grow a crop that nobody in the valley has ever tried || cultivar algo que nadie en el valle haya probado nunca
swap seed with a farmer from the far side of the hills || cambiar semillas con un labrador del otro lado de las colinas
keep a hedge so thick that no goat can get through it || mantener un seto tan espeso que no lo cruce ni una cabra
thresh the last sheaf before the first rain || trillar la última gavilla antes de las primeras lluvias
bring home a load of apples without a single bruise || llevar a casa una carga de manzanas sin una sola magulladura
fence a pasture that has been open to every wanderer for years || vallar un pasto abierto a todo el que pasa desde hace años
dig a ditch that finally keeps the spring floods out || cavar una zanja que por fin detenga las crecidas de primavera
have a vine climb the whole wall of the house || ver trepar una parra por toda la pared de la casa
turn a field of weeds into a field of clover || convertir un campo de cardos en un campo de trébol
see a scarecrow of {his|her} own making scare off a real crow || ver cómo un espantapájaros hecho por {él|ella} espanta de verdad a un cuervo
grind a full sack of flour with {his|her} own mill wheel || moler un saco entero de harina con su propia rueda de molino
find the spring that the old shepherds spoke of || encontrar el manantial del que hablaban los viejos pastores
see the hives survive a cold, wet summer || ver cómo las colmenas sobreviven a un verano frío y húmedo
bring in the last of the grapes before the frost || vendimiar lo último de la uva antes de la helada
make a meadow so full of flowers that people walk out to see it || hacer un prado tan lleno de flores que la gente salga a verlo
cut a stack of firewood that will last through the longest winter || cortar una pila de leña que dure el invierno más largo
sow a field in one day with help from every neighbour || sembrar un campo en un solo día con ayuda de todos los vecinos
see a hard frost pass without losing a single seedling || ver pasar una helada dura sin perder ni una plantita
walk the boundary of the land and find every stone where it belongs || recorrer el lindero de la tierra y hallar cada mojón en su sitio
# beasts and the farmyard
raise a foal that will outrun every horse for three valleys || criar un potro que supere a todos los caballos de la comarca
find the lost bell of the lead ewe || encontrar la esquila perdida de la oveja guía
teach a goose to guard the gate as well as a dog || enseñar a una oca a guardar la puerta tan bien como un perro
see the whole flock safe down from the summer pasture || ver a todo el rebaño bajar sano y salvo del pasto de verano
win the confidence of a cat that has never let anybody near || ganarse la confianza de un gato que nunca ha dejado acercarse a nadie
breed a cow that gives twice as much milk as any other || criar una vaca que dé el doble de leche que ninguna otra
tame a hawk and fly it from {his|her} own wrist || domar un halcón y soltarlo desde su propio puño
find a sheepdog that understands a whistle and not a shout || encontrar un perro pastor que entienda un silbido y no un grito
keep a hive of bees in the garden without a single sting || tener una colmena en el huerto sin una sola picadura
see a lame horse run again || ver correr otra vez a un caballo cojo
drive a herd over a flooded ford without losing one beast || pasar un rebaño por un vado crecido sin perder una sola res
find out what is stealing the eggs every night || descubrir qué se lleva los huevos cada noche
raise a pig so well that it is a shame to eat it || criar un cerdo tan bien que dé pena comérselo
befriend a wild fox that visits the yard at dusk || hacerse {amigo|amiga} de una zorra salvaje que visita el corral al anochecer
get a mule to do what it is asked on the first try || conseguir que una mula haga lo que se le pide a la primera
shear the whole flock in a single morning || esquilar todo el rebaño en una sola mañana
build a dovecote that the doves actually move into || construir un palomar donde las palomas se instalen de verdad
train a pair of oxen to pull as one || amaestrar una pareja de bueyes para que tiren como uno solo
find a good home for a stray dog that nobody wants || dar buen hogar a un perro perdido que nadie quiere
ride a horse across the whole valley without once using the whip || cruzar todo el valle a caballo sin usar el látigo ni una vez
hear a songbird nest in the eaves of the house || oír cómo anida un pájaro cantor bajo el alero de la casa
have a hen that lays on the very day it is asked || tener una gallina que ponga justo el día en que se le pide
find the old hound that wandered off last winter || encontrar al viejo sabueso que se fue de casa el invierno pasado
sell a team of horses to somebody who will love them || vender una yunta de caballos a alguien que sepa quererlos
raise a goat that does not eat the washing || criar una cabra que no se coma la colada
learn what the swallows know about the coming weather || saber lo que las golondrinas saben del tiempo que viene
keep an eye on a nest until the chicks fly || vigilar un nido hasta que los polluelos echen a volar
end the war between the geese and the dog next door || poner fin a la guerra entre las ocas y el perro de al lado
# weather and the seasons
stay dry through a whole season of rain || mantenerse {seco|seca} durante toda una temporada de lluvia
see the first snow from a window with a warm fire behind {him|her} || ver la primera nieve desde una ventana con un fuego cálido a su espalda
outwait a storm and walk out into the clear air afterwards || aguantar una tormenta y salir después al aire limpio
watch the ice break on the river in spring || ver cómo se rompe el hielo del río en primavera
know the weather a full day before it comes || conocer el tiempo con un día entero de antelación
stay warm on the coldest night of the year with nothing but a blanket || mantenerse caliente en la noche más fría del año con una simple manta
see a rainbow touch the ground, just once || ver un arcoíris tocar el suelo, aunque sea una vez
find the exact spot where the fog gathers every morning || hallar el sitio exacto donde se junta la niebla cada mañana
light a window lamp every night of the winter for whoever might be out || encender cada noche del invierno una lámpara en la ventana por si alguien anda fuera
enjoy one summer with no mishap at all || disfrutar de un verano sin ningún percance
feel the first warm wind of spring on a bare head || sentir el primer viento tibio de primavera en la cabeza descubierta
be caught in a thunderstorm on a hilltop and laugh about it || sorprenderse en una tormenta en lo alto de una colina y reírse luego
learn what the wind says in the chimney on a winter night || aprender qué dice el viento en la chimenea las noches de invierno
make it through the year without once cursing the weather || llegar a fin de año sin maldecir ni una vez el tiempo
catch snowflakes on a dark sleeve and count the shapes || cazar copos de nieve en una manga oscura y contar sus formas
put up every traveller stranded on the road by a gale || alojar a todo viajero que un vendaval deje varado en el camino
dry out a whole house after a flood and start again || secar una casa entera después de una riada y empezar de nuevo
watch the autumn leaves fall from the tree {he|she} played under long ago || ver caer las hojas de otoño del árbol bajo el que jugaba hace tiempo
see the stars on a night with no moon and no cloud || ver las estrellas en una noche sin luna y sin nubes
hear the first thaw drip from the roof and know the winter is over || oír gotear el primer deshielo del tejado y saber que el invierno ha terminado
# table and kitchen
bake a loaf with a crust that sings when it cools || hornear una hogaza cuya corteza cruja al enfriarse
cook one dish so good that a stranger asks for the secret || cocinar un plato tan bueno que un forastero pida el secreto
eat a peach straight from the tree on a hot afternoon || comer un melocotón recién cogido del árbol en una tarde de calor
never let the stew pot go cold between the first frost and the thaw || no dejar que la olla se enfríe entre la primera helada y el deshielo
make a cheese that has to ripen for seven years || hacer un queso que deba madurar siete años
brew a beer that is gone by the end of the first night || elaborar una cerveza que se acabe la primera noche
find the exact spice that makes the old recipe right || dar con la especia exacta que endereza la vieja receta
cook for a whole feast and sit down to eat with the guests || cocinar para todo un banquete y sentarse a comer con los invitados
learn the soup of a country {he|she} has never seen || aprender la sopa de un país que no ha visto nunca
pickle enough cabbages to last until spring || poner en salmuera coles suficientes para llegar a la primavera
have one cup of wine that tastes exactly as it did on a long-ago evening || beber una copa de vino que sepa igual que en una tarde lejana
smoke a ham that people talk about for a year || ahumar un jamón del que se hable durante un año
churn the finest butter of the season || batir la mejor mantequilla de la temporada
share a meal with somebody who has not eaten well in days || compartir una comida con alguien que lleva días sin comer bien
be given the last honeycomb of the year || recibir el último panal del año
teach a clumsy cook to boil an egg without a disaster || enseñar a un cocinero torpe a cocer un huevo sin desastres
make a pie that is gone before it is cool || hacer un pastel que desaparezca antes de enfriarse
find a spoon that fits {his|her} hand exactly || encontrar una cuchara que le encaje justo en la mano
put up enough jam for every neighbour to have a jar || preparar mermelada suficiente para que cada vecino tenga un tarro
turn out a perfect soufflé of eggs on the first try || sacar a la primera una tortilla esponjosa perfecta
bite into a fruit that ripens only beyond the southern mountains || morder una fruta que solo madura más allá de las montañas del sur
find a cure for the sourness of {his|her} cider || corregir la acidez de su sidra
roast a whole ox for a feast and have none left over || asar un buey entero para una fiesta y que no sobre nada
have a dinner where everybody stays seated until the very end || dar una cena en la que todos se queden sentados hasta el final
learn to make bread without yeast, as the hill folk do || aprender a hacer pan sin levadura, como la gente de los montes
get a stubborn old oven to hold its heat || lograr que un viejo horno terco conserve el calor
drink from a spring and name what is in the water by taste alone || beber de un manantial y decir por el sabor qué lleva el agua
put a pinch of salt in the right place at the right time || echar una pizca de sal en el sitio justo en el momento justo
stir a kettle for a whole day and not let it catch || remover un caldero durante un día entero sin que se pegue
set a table so beautiful that guests hesitate to sit || poner una mesa tan hermosa que los invitados duden en sentarse
# hearth and home
mend the old stairs so that they stop complaining || arreglar la vieja escalera para que deje de quejarse
sleep a night in a bed with fresh straw and clean linen || dormir una noche en una cama con paja fresca y sábanas limpias
make a door that shuts without a sound || hacer una puerta que cierre sin hacer ruido
keep the fire alive from one end of winter to the other || mantener vivo el fuego de un extremo al otro del invierno
chase every draught out of the house || sacar de la casa hasta la última corriente de aire
have a chair by the fire that nobody else is allowed to sit in || tener junto al fuego una silla en la que nadie más pueda sentarse
paint the shutters the colour of the evening sky || pintar los postigos del color del cielo del atardecer
see every room of the house full of guests at the same time || ver todas las habitaciones de la casa llenas de invitados a la vez
lay a new floor without a single board that squeaks || poner un suelo nuevo sin una sola tabla que chirríe
hang a bell at the door that has a kind voice || colgar en la puerta una campana de voz amable
fill the attic with something other than mice || llenar el desván de algo que no sean ratones
wake to a morning with nothing at all to do || despertar una mañana sin absolutamente nada que hacer
stop the chimney smoking for good || acabar para siempre con el humo de la chimenea
find the missing key to the old chest || encontrar la llave perdida del viejo arcón
make the house so cosy that visitors forget to leave || hacer la casa tan acogedora que las visitas se olviden de marcharse
mend the well wall before the next rains || reparar el brocal del pozo antes de las próximas lluvias
dig a cellar that stays cool in the hottest week || cavar una bodega que se mantenga fresca en la semana más calurosa
hear rain on a roof that does not leak || oír la lluvia sobre un tejado que no gotee
sweep out the corners that have not seen light in years || barrer los rincones que llevan años sin ver la luz
hang the washing on a day when the wind is just right || tender la colada un día en que el viento sea el justo
have a window box where something always flowers || tener una jardinera en la ventana donde siempre florezca algo
find the source of the strange noise in the walls || descubrir el origen del ruido extraño en las paredes
set a candle in every window for the turning of the year || poner una vela en cada ventana por el giro del año
build a bench by the door where anyone may rest || construir un banco junto a la puerta donde cualquiera pueda descansar
trade a noisy house for a quiet one, or the other way round || cambiar una casa ruidosa por una tranquila, o al revés
# rivers, lakes and the sea
catch the biggest fish of the season with a plain line || pescar el pez más grande de la temporada con un sedal sencillo
cross the river on a raft {he|she} built {himself|herself} || cruzar el río en una balsa construida por {él mismo|ella misma}
swim the whole width of the lake and back || cruzar a nado todo el ancho del lago y volver
learn the tides well enough to never be caught by them || aprender las mareas lo bastante bien para que nunca {lo|la} sorprendan
sail a boat for one day without a single splash on the deck || navegar un día en barca sin una sola salpicadura en cubierta
find the pearl that is said to sleep in the river mud || encontrar la perla que dicen que duerme en el barro del río
mend a net so well that the fish give up || remendar una red tan bien que los peces se rindan
skim a flat stone across the water more than ten times || hacer rebotar una piedra plana en el agua más de diez veces
hear the sea from the top of the cliff on a calm night || oír el mar desde lo alto del acantilado en una noche en calma
watch the ships come in on the morning tide || ver llegar los barcos con la marea de la mañana
learn the name of every bird on the shore || aprender el nombre de cada ave de la orilla
float down the river to the place where it meets the sea || bajar flotando el río hasta donde se junta con el mar
row a boat so smoothly that the water hardly notices || remar tan suave que el agua apenas lo perciba
find a hidden cove that no chart would ever show || hallar una cala escondida que ninguna carta de navegar mostraría
trade a whole catch for a single fine knife || cambiar una captura entera por un solo cuchillo bueno
catch an eel that has escaped every trap in the stream || pescar una anguila que se ha librado de todas las nasas del arroyo
bring a boat through a narrow gap in the rocks || llevar una barca por un estrecho paso entre las rocas
stand on a shore at dawn and see the sun come out of the water || estar en una orilla al amanecer y ver salir el sol del agua
build a small dock that does not wash away in spring || construir un pequeño muelle que no se lleve la riada de primavera
learn the songs the fishermen sing when the nets are heavy || aprender los cantos que entonan los pescadores cuando las redes pesan
see a whale, even a distant one || ver una ballena, aunque sea lejana
walk the whole length of the beach at low tide || recorrer toda la playa con la marea baja
tame the current of a stream to turn a small wheel || dominar la corriente de un arroyo para mover una pequeña rueda
sit by a still pond and watch the fish rise || sentarse junto a un estanque tranquilo y ver subir los peces
# forest and wild places
track a stag for a whole day and let it go || seguir a un ciervo durante un día entero y dejarlo marchar
find the oldest tree in the forest and sit beneath it || encontrar el árbol más viejo del bosque y sentarse bajo él
learn every mushroom that is safe to eat and every one that is not || aprender qué setas se pueden comer y cuáles no
walk through the deep wood at night without a lantern || cruzar el bosque profundo de noche sin farol
find the clearing that the hunters say moves || dar con el claro que los cazadores dicen que cambia de sitio
bring home a bundle of honey from a wild hive || traer a casa un panal de una colmena silvestre
tell the call of every bird from the sound alone || distinguir el canto de cada pájaro solo por el sonido
fell a tree exactly where {he|she} wants it to fall || talar un árbol justo donde quiere que caiga
see a wolf in the wild and have it look away first || ver un lobo en libertad y que sea él quien aparte la mirada
set a snare that catches only what is needed || tender un lazo que solo atrape lo que hace falta
find a path through a thicket that has stopped every hunter || abrir camino por una espesura que ha detenido a todos los cazadores
build a hut deep in the woods where the quiet is complete || levantar una choza en lo hondo del bosque donde el silencio sea total
gather nuts before the squirrels have emptied the trees || recoger nueces antes de que las ardillas vacíen los árboles
follow the tracks on the forest floor like a story || descifrar las huellas del suelo del bosque como una historia
get out of a bog without losing a boot || salir de una ciénaga sin perder una bota
bring down a boar with a single clean shot || abatir un jabalí de un solo tiro limpio
spend one season living only on what the wood gives || pasar una temporada viviendo solo de lo que da el bosque
find the stream that the deer drink from at dawn || encontrar el arroyo donde beben los ciervos al alba
plant an acorn and live to see it become an oak || plantar una bellota y vivir para ver cómo se hace roble
get through the wood in the dark by sound alone || atravesar el bosque a oscuras guiándose solo por el oído
meet the hermit who is said to live beyond the ridge || conocer al ermitaño que dicen que vive tras la loma
see a deer drink from {his|her} cupped hands || ver beber a un ciervo de sus manos juntas
coax a shy owl to land on a gloved arm || convencer a un búho tímido para que se pose en un brazo enguantado
find a cave that nobody has ever entered || hallar una cueva en la que nunca haya entrado nadie
follow a fox to its den and let it be || seguir a una zorra hasta su madriguera y dejarla en paz
carve a walking stick from a branch that fell by itself || tallar un bastón con una rama que cayó sola
meet the autumn in the one grove where the leaves turn red first || recibir el otoño en la única arboleda donde las hojas enrojecen primero
find the first wild strawberries of the summer || encontrar las primeras fresas silvestres del verano
leave the forest path cleaner than {he|she} found it || dejar el camino del bosque más limpio de como lo encontró
be lost in the woods for an hour on purpose || perderse en el bosque una hora a propósito
# mountain and stone
climb the high peak that has beaten every party since the snow came || escalar el pico alto que ha vencido a todas las cordadas desde que nevó
find a vein of good stone in the quarry that everyone thought was empty || hallar una veta de buena piedra en la cantera que todos creían agotada
build a drystone wall that stands a hundred years || levantar un muro de piedra seca que aguante cien años
see the sun rise from a ridge above the clouds || ver salir el sol desde una cresta por encima de las nubes
carry a boulder up the hill for a bet and win || subir un peñasco por la ladera por una apuesta y ganarla
split a rock along the line where it wants to break || partir una roca por la línea por donde quiere romperse
find a crystal the size of a fist || encontrar un cristal del tamaño de un puño
spend a night on the mountain with only a blanket || pasar una noche en la montaña con una simple manta
shout into the valley and hear the answer come back clean || gritar al valle y oír que la respuesta vuelve nítida
cross a mountain stream on stepping stones without wet feet || cruzar un torrente de montaña por las piedras sin mojarse los pies
reach the top of the cliff by the hard way, with no rope || llegar a lo alto del risco por el camino difícil, sin cuerda
dig out the cave-in that closed off an old gallery || despejar el derrumbe que cegó una vieja galería
find the stone that fits the gap in the wall exactly || encontrar la piedra que encaje justo en el hueco del muro
see the herd of wild goats on the high ledge up close || ver de cerca el rebaño de cabras montesas en la cornisa alta
learn how the mountain people judge the clouds || aprender cómo interpretan las nubes los pueblos de la montaña
cut steps into a slope that has always been too steep || tallar peldaños en una pendiente que siempre fue demasiado empinada
polish a plain pebble until it shines like a jewel || pulir un guijarro corriente hasta que brille como una joya
build a cairn on a summit that has none || levantar un montón de piedras en una cumbre que no lo tiene
sleep in a high hut and wake above the mist || dormir en un refugio alto y despertar por encima de la niebla
find the pass that the old drovers used to take || encontrar el paso que usaban los viejos arrieros
quarry one perfect block, without a crack || sacar de la cantera un bloque perfecto, sin una grieta
get across a rope bridge in a high wind without looking down || cruzar un puente de cuerda con mucho viento sin mirar abajo
find where the echo comes from in the long cave || averiguar de dónde viene el eco en la cueva larga
hold a handful of snow in midsummer || sostener un puñado de nieve en pleno verano
drink from a spring that comes straight out of the rock || beber de un manantial que sale directo de la roca
# music, tales and songs
learn one song perfectly and sing it only once || aprender una canción a la perfección y cantarla solo una vez
make a flute from a reed that has never sung || hacer una flauta con una caña que nunca haya cantado
tell a tale so well that the fire is forgotten and goes out || contar un cuento tan bien que el fuego se olvide y se apague
find the tune that was whistled by someone long gone || hallar la melodía que silbaba alguien que se fue hace mucho
play a fiddle at a dance until dawn || tocar el violín en un baile hasta el amanecer
teach a whole room to sing a round together || enseñar a toda una sala a cantar un canon a coro
hear a song from a country {he|she} has never visited || oír una canción de un país que no ha visitado
compose a lullaby that sends even the grumpiest sleeper to bed || componer una nana que adormezca hasta al más gruñón
tell the old tale of the drowned bell, word for word || contar el viejo cuento de la campana hundida, palabra por palabra
build a drum so deep that it can be felt in the ground || construir un tambor tan hondo que se sienta en el suelo
have a voice that makes strangers stop in the road || tener una voz que haga detenerse a los desconocidos en el camino
sing a duet with somebody whose voice is a perfect match || cantar a dúo con alguien cuya voz encaje a la perfección
bring back a dance that nobody has danced in fifty years || recuperar un baile que nadie baila desde hace cincuenta años
tune the old harp until it sounds the way it used to || afinar la vieja arpa hasta que suene como antes
hear an echo that sings back || oír un eco que responda cantando
invent a new tale of a fox and a heron || inventar un cuento nuevo de una zorra y una garza
learn a tune from a traveller and play it better than they do || aprender una melodía de un viajero y tocarla mejor que el propio viajero
play the pipes at the top of a hill and be heard in the valley || tocar la gaita en lo alto de una colina y que se oiga en el valle
have the whole street join in a song without being asked || conseguir que toda la calle se una a una canción sin pedírselo
find out the words to a song that has only ever been hummed || descubrir la letra de una canción que solo se ha tarareado
hold the last tone until the room goes quiet || sostener la última nota hasta que la sala se calle
hear voices raised in song inside a cave || oír voces alzadas en canto dentro de una cueva
make a bell that has a voice like thunder || fundir una campana con voz de trueno
play a game of riddles and win by one || jugar una partida de acertijos y ganar por uno
retell a tale of the road in a way that makes it sound true || volver a contar una historia del camino de modo que parezca cierta
stand at the back of the hall and hear every word the storyteller says || estar al fondo de la sala y oír cada palabra del narrador
find a new verse for a song everyone knows || encontrar un verso nuevo para una canción que todos conocen
make a puppet that people believe is alive || hacer un títere que la gente crea vivo
# feasts and gatherings
carry the lead lantern in the night procession of the first frost || llevar el farol de cabeza en la procesión nocturna de la primera helada
dance the whole of the harvest dance without a single wrong step || bailar entero el baile de la cosecha sin un solo paso en falso
be chosen to light the great bonfire on the longest night || ser {elegido|elegida} para encender la gran hoguera de la noche más larga
win the foot race at the spring fair || ganar la carrera a pie de la feria de primavera
sit at the head of the long table for one feast || sentarse a la cabecera de la larga mesa en un banquete
see the whole street hung with ribbons for a wedding || ver toda la calle engalanada con cintas para una boda
wear a mask at the winter masquerade and not be recognised || llevar máscara en el baile de invierno y que nadie {lo|la} reconozca
host a gathering where nobody argues || organizar una reunión en la que nadie discuta
bring a surprise dish to the feast that silences the table || llevar al banquete un plato sorpresa que deje callada a la mesa
see the midsummer fires lit on every hill at once || ver encenderse a la vez las hogueras de pleno verano en todas las colinas
stay up until the last guest has gone home || quedarse {despierto|despierta} hasta que se vaya el último invitado
judge a contest of tarts without making an enemy || juzgar un concurso de pasteles sin hacerse un enemigo
lead the first dance of the season || abrir el primer baile de la temporada
find the one who left the garland on {his|her} door || descubrir quién dejó la guirnalda en su puerta
climb the greased pole at the fair and take the prize || trepar al palo ensebado de la feria y llevarse el premio
throw a feast so merry that it is remembered as a legend || dar una fiesta tan alegre que se recuerde como una leyenda
hear the old skipping rhymes taken up by another generation || oír cómo otra generación retoma las viejas rimas de comba
take a long walk after a feast and meet nobody at all || dar un largo paseo tras un banquete y no cruzarse con nadie
decorate the hall for midwinter in a way never done before || adornar la sala para el solsticio de invierno como nunca se había hecho
make the lantern that wins the evening of lights || hacer el farol que gane la noche de las luces
be the last one dancing at the end of a long evening || ser quien baile hasta el final de una larga velada
drink a toast to every person at the table by name || brindar por cada persona de la mesa llamándola por su nombre
take part in a game that is played only once every seven years || tomar parte en un juego que solo se juega cada siete años
bring the festival back to a place that has not held one in years || devolver la fiesta a un lugar donde hace años que no se celebra
fill the hall with the smell of roasting chestnuts || llenar la sala del olor de las castañas asadas
see the last guests leave singing || ver marcharse cantando a los últimos invitados
win the bowling match at the autumn fair || ganar el torneo de bolos de la feria de otoño
leave a feast with a full heart and a light purse || salir de un banquete con el corazón lleno y la bolsa ligera
play host to a stranger who has nowhere to spend the festival || acoger a un forastero que no tiene dónde pasar la fiesta
hear every bell for ten miles ring at once || oír repicar a la vez todas las campanas de la comarca
# friendship and kindness
find a friend who shares the long silence without needing to fill it || encontrar una amistad que comparta el largo silencio sin necesidad de llenarlo
remember every neighbour's name and the names of their animals || recordar el nombre de cada vecino y el de sus animales
be the person that others come to when they are sad || ser la persona a la que acuden los demás cuando están tristes
make up with a friend after a bitter argument over nothing || reconciliarse con un amigo tras una amarga discusión por nada
help a stranger find the thing they came all this way for || ayudar a un forastero a encontrar aquello a lo que vino desde tan lejos
sit beside a friend through a long night of waiting || acompañar a un amigo durante una larga noche de espera
share a secret joy with somebody who is glad for {him|her} || compartir una alegría secreta con alguien que se alegre por {él|ella}
be forgiven for a careless word said in anger || ser {perdonado|perdonada} por una palabra descuidada dicha con ira
find an ally in a person {he|she} had always thought an enemy || encontrar un aliado en alguien a quien siempre tuvo por enemigo
carry a heavy load for a neighbour without being asked || cargar con un fardo pesado de un vecino sin que se lo pidan
give shelter to a traveller caught out in the rain || dar cobijo a un viajero sorprendido por la lluvia
see an old friendship mend at last || ver cómo se arregla por fin una vieja amistad
have a friend who laughs at {his|her} worst jokes || tener un amigo que se ría de sus peores chistes
teach a lonely neighbour to enjoy company again || enseñar a un vecino solitario a disfrutar otra vez de la compañía
keep no tally and remember every kindness anyway || no llevar cuentas y recordar igualmente cada gesto amable
walk home with a friend by the long way, talking all the while || volver a casa con un amigo por el camino largo, charlando todo el rato
find the right word for a friend who needs to hear it || dar con la palabra justa para un amigo que necesita oírla
be missed by somebody when {he|she} goes away || ser {echado|echada} de menos por alguien cuando se marche
be waited for at the end of a long road || ser {esperado|esperada} al final de un largo camino
offer a gift to a neighbour on the very day it is needed || ofrecer un regalo a un vecino justo el día en que lo necesita
be remembered by a stranger for a small kindness || ser {recordado|recordada} por un desconocido a causa de un pequeño favor
listen to a friend's troubles all night and not say a word || escuchar toda la noche los problemas de un amigo sin decir palabra
help two people who are too shy to speak find each other || ayudar a encontrarse a dos personas demasiado tímidas para hablar
find the courage to knock on a door that has been closed for years || reunir el valor de llamar a una puerta cerrada desde hace años
be there when a friend needs help and does not ask || estar presente cuando un amigo necesita ayuda y no la pide
grow old beside a friend who does not mind the grey || envejecer junto a un amigo a quien no le importen las canas
make the grumpy neighbour wave from the window || lograr que el vecino gruñón salude desde la ventana
let an old quarrel lie and be glad of it || dejar dormir una vieja disputa y alegrarse de ello
meet the stranger who has been sending kind words || conocer al forastero que viene enviando palabras amables
share a bench with a stranger and part as friends || compartir un banco con un desconocido y despedirse como amigos
find somebody to share the quiet evenings with || encontrar a alguien con quien compartir las tardes tranquilas
see an old friend's face light up at the door || ver cómo se ilumina la cara de un viejo amigo en la puerta
# courage and fear
face the thing that has frightened {him|her} since the dark of childhood || afrontar aquello que {lo|la} asusta desde la oscuridad de la niñez
cross a bridge that everyone fears and not look down || cruzar un puente que todos temen sin mirar abajo
stand up in front of a hall and speak without shaking || ponerse en pie ante una sala y hablar sin temblar
walk into the dark cellar that the whole house avoids || entrar en la bodega oscura que toda la casa evita
spend one night alone in the haunted-looking house on the hill || pasar una noche a solas en la casa de la colina que parece encantada
say no to someone who is used to hearing yes || decir que no a quien está acostumbrado a oír que sí
make a stand over something small and win || plantarse por algo pequeño y ganar
stop a runaway cart without being hurt || parar un carro desbocado sin hacerse daño
face a bull in the field with a steady voice || plantar cara a un toro en el campo con voz firme
climb out on a high roof to rescue a stuck cat || subir a un tejado alto para salvar a un gato atrapado
jump the stream that nobody has ever jumped || saltar el arroyo que nadie ha saltado nunca
say what {he|she} truly thinks to somebody who will not like it || decir lo que piensa de verdad a alguien a quien no le va a gustar
learn not to flinch at thunder || aprender a no sobresaltarse con los truenos
dive into the cold deep pool to the bottom || zambullirse hasta el fondo de la poza fría y honda
walk the length of the narrow ledge and arrive laughing || recorrer la estrecha cornisa de punta a punta y llegar riendo
stay calm when a swarm of wasps lands on the table || mantener la calma cuando un enjambre de avispas se posa en la mesa
meet the gaze of a very angry person without losing {his|her} temper || sostener la mirada de alguien muy enfadado sin perder los estribos
win a staring contest with a goat || ganar un duelo de miradas a una cabra
be brave once for somebody who would not notice it || ser valiente una vez por alguien que no lo notaría
outface a bully without raising {his|her} voice || plantar cara a un matón sin levantar la voz
be the last to leave a place that is going to flood || ser {el último|la última} en abandonar un lugar que va a inundarse
learn to swim before the next spring floods || aprender a nadar antes de las próximas riadas de primavera
go to sleep without a candle for once || dormir sin vela por una vez
tell a bully's neighbours what {he|she} has been doing || contar a los vecinos de un matón lo que ha estado haciendo
step into a ring of dancers who are all much better || entrar en un corro de bailarines que son todos mucho mejores
dare to ask for the wage that is fair || atreverse a pedir el jornal que es justo
# pride, temper and humility
admit to a mistake before anybody has found it out || reconocer un error antes de que nadie lo descubra
go a whole month without losing {his|her} temper || pasar un mes entero sin perder los estribos
accept a gift without trying to repay it at once || aceptar un regalo sin intentar devolverlo enseguida
be praised in public and know how to take it || recibir un elogio en público y saber aceptarlo
hold {his|her} tongue when a quick answer would do harm || callarse cuando una réplica rápida haría daño
let somebody else take the credit and be content || dejar que otro se lleve el mérito y quedarse tan {contento|contenta}
laugh at {himself|herself} in front of everybody || reírse de {sí mismo|sí misma} delante de todos
ask a rival to teach {him|her} something || pedir a un rival que le enseñe algo
learn to lose a game gracefully || aprender a perder una partida con elegancia
sit down to a meal with somebody {he|she} has wronged and say sorry || sentarse a comer con alguien a quien ofendió y pedirle perdón
stop being first in every argument || dejar de querer ser {el primero|la primera} en toda discusión
let a jest at {his|her} expense pass without answering || dejar pasar una burla a su costa sin contestar
be called by the right name for once, and not a nickname || ser {llamado|llamada} por su verdadero nombre por una vez y no por un mote
be thanked for a good turn done in the hope of nothing || recibir las gracias por un favor hecho sin esperar nada
give way on a narrow path to someone who is in a hurry || ceder el paso en un camino estrecho a alguien que lleva prisa
admit that a rival makes a better stew || admitir que un rival hace mejor guiso
walk away from a quarrel while {he|she} is still right || irse de una pelea mientras aún lleva la razón
be the first to say hello after a long coldness || ser quien dé los buenos días primero tras un largo enfriamiento
stop boasting about a deed that happened long ago || dejar de presumir de una hazaña de hace mucho tiempo
give up a point of pride that is costing more than it is worth || renunciar a un punto de orgullo que cuesta más de lo que vale
accept help in carrying something heavy || aceptar ayuda para cargar con algo pesado
sit in the back row and enjoy it || sentarse en la última fila y disfrutarlo
be taken for an ordinary person and be glad of it || ser {tomado|tomada} por una persona corriente y alegrarse de ello
say "I was wrong" to somebody who expected a fight || decir «me equivoqué» a alguien que esperaba una pelea
earn a nickname that is a compliment || ganarse un apodo que sea un cumplido
lose a bet and pay it happily || perder una apuesta y pagarla de buen grado
hear a harsh truth from a friend and thank {him|her} for it || oír una verdad dura de un amigo y darle las gracias
give a rival the praise that is due || dar a un rival el elogio que merece
spend a day without telling anybody what {he|she} thinks || pasar un día sin decir a nadie lo que piensa
bow, for the first time, to somebody who deserves it || inclinarse, por primera vez, ante alguien que lo merece
# the uncanny and the strange
see a marsh light over the bog and not follow it || ver un fuego fatuo sobre el pantano y no seguirlo
find a ring of mushrooms in the grass and leave it undisturbed || hallar un corro de setas en la hierba y dejarlo en paz
hear the hill sing at midnight on the longest night || oír cantar a la colina a medianoche en la noche más larga
meet a stranger who knows {his|her} name without being told || encontrarse con un forastero que sabe cómo se llama sin habérselo dicho nadie
trace a line of odd footprints to where it stops || seguir una hilera de huellas raras hasta donde se acaban
learn what lives in the pond that is always still || saber qué vive en el estanque que siempre está quieto
find a door in the hillside that was not there yesterday || hallar una puerta en la ladera que ayer no estaba
see something in the mist that does not look back || ver algo en la niebla que no devuelva la mirada
hear the voice that calls at the well just after dusk || oír la voz que llama junto al pozo justo después del anochecer
keep a bargain made with something that lives in the wood || cumplir un trato hecho con algo que vive en el bosque
find a feather that glows faintly in the dark || encontrar una pluma que brille débilmente en la oscuridad
dream the same dream three nights running and learn what it means || soñar el mismo sueño tres noches seguidas y saber qué significa
meet the creature that leaves the strange tracks in the snow || conocer a la criatura que deja las extrañas huellas en la nieve
see the lights that dance above the northern hills || ver las luces que bailan sobre las colinas del norte
discover what the old stone in the field is really for || descubrir para qué sirve de verdad la vieja piedra del campo
meet a talking raven that gives good advice || encontrar a un cuervo parlante que dé buenos consejos
find the place where a wish is said to come true || hallar el lugar donde dicen que se cumplen los deseos
follow a white hare through the early morning mist || seguir a una liebre blanca por la niebla de primera hora
spend a night inside a ring of standing stones || pasar una noche dentro de un círculo de piedras erguidas
be given a coin by a stranger that always comes back to the pocket || recibir de un forastero una moneda que siempre vuelve al bolsillo
see the face in the water change when {he|she} smiles || ver cómo cambia el rostro del agua cuando sonríe
find a pebble that is always warm || encontrar un guijarro que siempre esté tibio
make peace with the thing that knocks on the roof at night || hacer las paces con lo que llama al tejado por las noches
learn a charm that does only one small thing, and does it well || aprender un hechizo que haga una sola cosa pequeña y la haga bien
see the moon rise twice in one night || ver salir la luna dos veces en una noche
find the well that gives the same water as the sea || encontrar el pozo que da la misma agua que el mar
meet a ghostly traveller on the road and be polite || cruzarse con un viajero fantasmal en el camino y ser cortés
hold a conversation with an echo and win || mantener una conversación con un eco y ganarla
find the end of a rainbow and check for a pot of anything || encontrar el final de un arcoíris y mirar si hay una olla de algo
see a falling star land, and walk to where it fell || ver caer una estrella y caminar hasta donde cayó
learn the one word that makes the wind drop || aprender la única palabra que haga caer el viento
# learning and curiosity
learn the names of all the stars in the winter sky || aprender los nombres de todas las estrellas del cielo de invierno
find out how the clock tower works || descubrir cómo funciona el reloj de la torre
count the paces from the door to the well and the well to the gate || contar los pasos de la puerta al pozo y del pozo a la verja
learn to tell true gems from false by the weight in the hand || aprender a distinguir las gemas verdaderas de las falsas por el peso en la mano
find out why the old oak never loses its leaves in autumn || descubrir por qué el viejo roble no pierde las hojas en otoño
master a language that only seven people speak || dominar una lengua que solo hablan siete personas
understand the working of a loom completely || comprender del todo el funcionamiento de un telar
take a stone apart and see what it is made of || abrir una piedra y ver de qué está hecha
find out why salt melts the ice on the doorstep || averiguar por qué la sal derrite el hielo del umbral
learn the oldest word for "friend" || aprender la palabra más antigua para decir «amigo»
test whether a sunny window really warms the house || comprobar si una ventana soleada calienta de verdad la casa
learn how the bee tells the others where the flowers are || aprender cómo avisa la abeja a las otras dónde están las flores
find out how far a shout carries over the water || averiguar hasta dónde llega un grito sobre el agua
learn how glass is made || aprender cómo se hace el vidrio
learn a trick from every traveller who passes through || aprender un truco de cada viajero que pase por aquí
find the answer to the riddle that has been asked for a hundred years || hallar la respuesta al acertijo que se plantea desde hace cien años
see how a clock is put together from the inside || ver cómo se arma un reloj por dentro
understand why the river changes course every spring || comprender por qué el río cambia de curso cada primavera
sort the stories about a hero from the facts, patiently || separar con paciencia las historias de un héroe de los hechos
watch an anthill for a whole season || observar un hormiguero durante toda una temporada
learn what makes a great cheese great || aprender qué hace grande a un gran queso
work out the pattern in the stars before the sun is next hidden || descubrir el dibujo de las estrellas antes del próximo eclipse
learn how to see in the dark as the owls do || aprender a ver en la oscuridad como los búhos
have a debate with a learned person and hold {his|her} own || debatir con un erudito y no quedarse atrás
find out what makes the stones of the old wall so hard to move || averiguar qué hace tan difíciles de mover las piedras del viejo muro
ask a thousand questions in a single day || hacer mil preguntas en un solo día
learn the trick of mental sums that the traders use || aprender el truco de las cuentas de cabeza que usan los comerciantes
understand a single proverb of a foreign people fully || entender del todo un solo refrán de un país extranjero
find the shortest way to teach a hard thing simply || encontrar el camino más corto para enseñar algo difícil con sencillez
discover the last thing {he|she} does not know about {his|her} own craft || descubrir lo último que ignora de su propio oficio
# gardens and flowers
grow a rose that blooms in the first week of winter || cultivar una rosa que florezca la primera semana de invierno
lay out a garden in the shape of a spiral || trazar un jardín en forma de espiral
keep a bed of herbs that smells of the whole summer || cuidar un bancal de hierbas que huela a todo el verano
graft two kinds of apple on to a single tree || injertar dos clases de manzano en un solo árbol
find the name of a flower that grows wild by the road || averiguar el nombre de una flor que crece silvestre junto al camino
weed the whole garden in a single afternoon || escardar todo el huerto en una sola tarde
see the sunflowers all turn to face the morning || ver cómo todos los girasoles se vuelven hacia la mañana
cultivate a bush that nobody has managed to keep alive || cultivar un arbusto que nadie ha logrado mantener vivo
build a trellis that holds up under the weight of the beans || montar un enrejado que aguante el peso de las alubias
plant a row of lavender that scents the whole lane || plantar una hilera de lavanda que perfume todo el camino
bring a cutting back from a garden far away and see it take root || traer un esqueje de un jardín lejano y verlo agarrar
have the first tulips of the year, a week before anyone else || tener los primeros tulipanes del año una semana antes que nadie
find a bench in the shade of a tree {he|she} planted || encontrar un banco a la sombra de un árbol que plantó {él|ella}
keep the slugs off the lettuces without poison || librar las lechugas de las babosas sin veneno
make a hedge maze that nobody can solve || hacer un laberinto de setos que nadie sepa resolver
collect seeds from every plant in the valley || reunir semillas de todas las plantas del valle
keep a pot of mint that never takes over the garden || tener una maceta de menta que nunca invada el huerto
water the garden by the light of the moon || regar el huerto a la luz de la luna
raise a vine that gives grapes in a cold place || criar una vid que dé uvas en un sitio frío
see a rose bloom over the door where {he|she} was wed || ver florecer un rosal sobre la puerta donde se casó
make a bouquet that tells a whole story || hacer un ramo que cuente toda una historia
watch a bulb {he|she} planted flower in the spring snow || ver florecer en la nieve de primavera un bulbo que plantó
find a pressed flower in a forgotten place and remember the day || encontrar una flor seca en un lugar olvidado y recordar el día
dig a pond in the garden that frogs come to || cavar un estanque en el jardín al que lleguen las ranas
grow a deep-red autumn maple from a seed || criar un arce rojo de otoño a partir de una semilla
have a garden that is always in bloom, whatever the month || tener un jardín siempre florido, sea el mes que sea
let one bed of the garden go to flowers nobody planted || dejar que un bancal del huerto se llene de flores que nadie plantó
name the moss on the north wall of the house || poner nombre al musgo del muro norte de la casa
nurse back to life a tree that was struck by lightning || cuidar hasta que reviva un árbol alcanzado por un rayo
pick the first ripe pear, the one on the highest branch || coger la primera pera madura, la de la rama más alta
# promises, justice and fair dealing
keep a promise to somebody who has long since forgotten making it || cumplir una promesa hecha a alguien que la ha olvidado
see a fair judgement given in a dispute over a boundary || ver dictar una sentencia justa en una disputa de lindes
give a straight answer to a question that everyone dodges || dar una respuesta clara a una pregunta que todos esquivan
be the one that others ask to settle an argument || ser a quien piden los demás que zanje una discusión
put right an injury from the distant past || reparar una injuria de un pasado lejano
stand witness for somebody who is not believed || declarar a favor de alguien a quien nadie cree
make a ruling that both sides can live with || dictar una decisión con la que puedan vivir las dos partes
refuse a bribe and have it known || rechazar un soborno y que se sepa
return a lost purse without anyone noticing it was lost || devolver una bolsa perdida sin que nadie advierta que se había perdido
shake hands on a bargain that is never broken || cerrar un trato con un apretón de manos que nunca se rompa
see a thief return what was taken, of {his|her} own will || ver cómo un ladrón devuelve lo robado por voluntad propia
hold a fair weighing of the harvest shares || presidir un reparto justo de la cosecha
swear an oath and keep it for life || prestar un juramento y cumplirlo toda la vida
give a debtor more time and a kind word || dar a un deudor más plazo y una palabra amable
restore the good name of somebody blamed unjustly || devolver el buen nombre a alguien a quien se culpó sin razón
put an end to a feud that older people than {he|she} began || poner fin a una enemistad que empezaron otros antes que {él|ella}
be sought out by those who once ignored {his|her} advice || ser {buscado|buscada} por quienes antes ignoraban sus consejos
find the honest man in a crowd of cheats || encontrar al hombre honrado entre un corro de tramposos
see a bully made to apologise, and mean it || ver cómo un abusón pide perdón, y de veras
punish nobody for once and see what happens || no castigar a nadie por una vez y ver qué ocurre
get an agreement settled between two sides who hate each other || cerrar un acuerdo entre dos bandos que se odian
win a case that everyone said was lost || ganar un pleito que todos daban por perdido
hold someone answerable without making an enemy of them || pedir cuentas a alguien sin hacerse su enemigo
give back to the commons the field that was fenced off || devolver a la comunidad el campo que se cerró con una valla
see the old law followed in the old spirit || ver cumplirse la vieja ley con el espíritu de antes
swallow an insult for the sake of peace and feel no shame || tragar una ofensa por la paz y no sentir vergüenza
be known as somebody whose word is better than a contract || tener fama de que su palabra vale más que un contrato
stand between two angry people and have them both calm down || ponerse entre dos personas enfadadas y que las dos se calmen
share out an inheritance so that nobody is upset || repartir una herencia sin que nadie se disguste
tell the truth when a lie would be kinder, and be glad of it || decir la verdad cuando una mentira sería más amable, y alegrarse
# bargains and small trade
get a good price for a goat that is not very good || sacar buen precio por una cabra que no es muy buena
haggle for an hour and part the best of friends || regatear una hora y despedirse como los mejores amigos
swap a story for a meal, and have it be a fair trade || cambiar una historia por una comida, y que sea un trato justo
find a coin in an old coat and spend it on something foolish || encontrar una moneda en un abrigo viejo y gastarla en una tontería
save enough over the year for one grand purchase || ahorrar a lo largo del año para una gran compra
find a bargain so good it makes {him|her} suspicious || encontrar una ganga tan buena que le dé desconfianza
see a coin from a land {he|she} has never heard of || ver una moneda de una tierra de la que nunca ha oído hablar
sell everything and keep nothing, for a change || venderlo todo y no quedarse con nada, para variar
barter a whole sack of onions for a decent hat || trocar un saco entero de cebollas por un sombrero decente
get back a loan that was given with a handshake || recuperar un préstamo hecho con un apretón de manos
recover a keepsake {he|she} was forced to part with one lean winter || recuperar un recuerdo del que tuvo que desprenderse un invierno de escasez
become the person that everyone asks for the right price || ser la persona a la que todos preguntan el precio justo
find the lost coin that rolled under the counter || encontrar la moneda perdida que rodó bajo el mostrador
give away every coin in the purse for a good cause || dar todas las monedas de la bolsa por una buena causa
refuse the offer that everyone else would have taken || rechazar la oferta que todos los demás habrían aceptado
find honest scales at the end of the road || encontrar una balanza honrada al final del camino
beat a cheat at {his|her} own game || ganar a un tramposo en su propio juego
spend a coin to see a wonder, and not regret it || gastar una moneda por ver una maravilla, y no arrepentirse
make an even trade with a clever traveller || hacer un trueque parejo con un viajero astuto
fill a whole cart with one honest day's work || llenar un carro entero con el trabajo honrado de un solo día
have a stall at the fair that people queue up at || tener un puesto en la feria ante el que haga cola la gente
put a little aside every week and never be tempted || apartar un poco cada semana sin dejarse tentar nunca
# rest, health and habits
sleep until dawn without once turning over || dormir hasta el alba sin darse la vuelta ni una vez
rise with the sun every day for a month || levantarse con el sol todos los días durante un mes
walk to the top of the hill and back without losing breath || subir a la colina y volver sin quedarse sin aliento
take a warm bath on a very cold evening || darse un baño caliente en una tarde muy fría
get rid of a stiff shoulder that has bothered {him|her} for years || librarse de un hombro rígido que {lo|la} molesta desde hace años
sit in the sun doing nothing for a whole afternoon || sentarse al sol sin hacer nada toda una tarde
drink only clear water for a season and feel the difference || beber solo agua clara una temporada y notar la diferencia
find a pair of boots that never hurt || encontrar unas botas que no hagan daño nunca
learn to dive deep and hold {his|her} breath for a long time || aprender a bucear hondo y aguantar mucho la respiración
make a habit of an evening walk and keep it up || coger la costumbre de pasear al atardecer y mantenerla
stretch out in a field of tall grass and look at the clouds || tumbarse en un campo de hierba alta y mirar las nubes
get a good laugh every day for a week || reír a gusto cada día durante una semana
learn which herb quiets a racing mind || aprender qué hierba calma una mente desbocada
recover {his|her} strength after a hard winter and feel strong again || recuperar las fuerzas tras un invierno duro y sentirse fuerte otra vez
wake without an ache in any bone || despertar sin dolor en ningún hueso
go barefoot through the dew on a summer morning || andar {descalzo|descalza} por el rocío una mañana de verano
rest properly for the first time in a long while || descansar de verdad por primera vez en mucho tiempo
learn to breathe slowly when worried || aprender a respirar despacio cuando está {preocupado|preocupada}
find a hat that keeps the sun off without making {him|her} look foolish || encontrar un sombrero que proteja del sol sin hacer el ridículo
walk the same road every morning until it becomes a friend || recorrer el mismo camino cada mañana hasta que se haga amigo
make a small habit for every day that brings joy, and keep it || crear un pequeño hábito de cada día que dé alegría, y mantenerlo
have a long hot summer evening with the windows open || vivir una larga y cálida tarde de verano con las ventanas abiertas
sleep under the stars on a warm night || dormir bajo las estrellas en una noche cálida
lose the cramp that wakes {him|her} every night || perder el calambre que lo despierta todas las noches
go a whole season without catching a cold || pasar una temporada entera sin resfriarse
learn how to stand and walk straight again || volver a andar y a mantenerse {derecho|derecha}
get a seat in the sun at the end of the day || conseguir un asiento al sol al final del día
get up in the morning looking forward to the day || levantarse por la mañana con ganas del día que empieza
# gifts and generosity
give away something precious without being asked || regalar algo valioso sin que nadie lo pida
give a stranger the best seat by the fire || ofrecer a un forastero el mejor asiento junto al fuego
make a gift that is useful for twenty years || hacer un regalo que sirva durante veinte años
leave a basket of food on a doorstep and slip away || dejar una cesta de comida en un umbral y marcharse sin ser {visto|vista}
surprise somebody with exactly what they wanted || sorprender a alguien con justo lo que quería
be generous without anyone knowing || ser {generoso|generosa} sin que nadie lo sepa
give a gift too big for the receiver ever to return || hacer un regalo demasiado grande para que el receptor pueda devolverlo
donate a whole day's earnings to a good cause || donar lo ganado en un día entero a una buena causa
see a gift that {he|she} gave passed on and loved || ver cómo se hereda y se quiere algo que regaló
carry food to a neighbour who is sick, every day || llevar comida cada día a un vecino enfermo
mend a neighbour's roof in secret || arreglar en secreto el tejado de un vecino
give shelter to a lost animal until it can go home || dar cobijo a un animal perdido hasta que pueda volver a casa
share a good harvest with those who had a bad one || compartir una buena cosecha con quienes tuvieron una mala
be the person who is always on time with a kind gesture || ser quien siempre llega a tiempo con un gesto amable
give somebody a second chance and see them take it || dar una segunda oportunidad a alguien y ver cómo la aprovecha
leave a coin for the next traveller in a place where it will be found || dejar una moneda para el siguiente viajero en un lugar donde la encuentre
make a feast for those who have never had one || preparar un banquete para quienes nunca han tenido uno
give the very last of the bread to a hungry stranger || dar el último pan a un forastero hambriento
tell a friend how much they mean, plainly || decir a un amigo lo mucho que significa, sin rodeos
give back double what was lent || devolver el doble de lo que se prestó
lend a tool to a neighbour and get it back in better shape || prestar una herramienta a un vecino y recobrarla en mejor estado
be remembered for a single act of unforced kindness || ser {recordado|recordada} por un único acto de bondad espontánea
offer the first cut of the loaf to whoever is hungriest || ofrecer el primer trozo de la hogaza a quien más hambre tenga
give away a secret skill to somebody who needs it || regalar un oficio secreto a quien lo necesite
pay for the meal of the stranger at the next table || pagar la comida del forastero de la mesa de al lado
keep a spare bed always ready for whoever turns up || tener siempre una cama de sobra para quien llegue
plant a tree for somebody else's shade || plantar un árbol para la sombra de otro
share the last of the wine with those who are cold || compartir el último vino con quienes pasan frío
# games, contests and wagers
win a game of draughts against the best player in the valley || ganar una partida de damas al mejor jugador del valle
catch a fish bigger than {his|her} rival's at the contest || pescar un pez más grande que el de su rival en el concurso
beat the champion at arm-wrestling, once || ganar al campeón de pulsos, una vez
win a footrace after being the slowest for years || ganar una carrera a pie después de ser {el más lento|la más lenta} durante años
invent a game that everyone wants to play || inventar un juego al que todos quieran jugar
throw the stone farther than anyone else at the fair || lanzar la piedra más lejos que nadie en la feria
throw dice for the last time and walk away || tirar los dados por última vez y marcharse
hit the target with the first arrow, then with the second || dar en la diana con la primera flecha y luego con la segunda
win the guessing game against a clever stranger || ganar a un forastero listo en el juego de adivinar
master a game of knucklebones || dominar el juego de las tabas
watch a contest that is finally a draw || ver un concurso que por fin acabe en tablas
win a wager and give the winnings away || ganar una apuesta y regalar lo ganado
learn the rules of a game from far away and beat the one who taught it || aprender las reglas de un juego lejano y ganar a quien lo enseñó
juggle five balls without dropping any || hacer malabares con cinco bolas sin que se caiga ninguna
play a game of quoits with a stranger and make a friend || jugar a las argollas con un forastero y hacer un amigo
wrestle in the fair and be thrown with good humour || luchar en la feria y ser {derribado|derribada} de buen humor
win the pie-eating contest and live || ganar el concurso de comer pasteles y sobrevivir
carve a set of chess pieces from bone || tallar un juego de ajedrez en hueso
see a new champion rise in the sport {he|she} loves || ver surgir un campeón nuevo en el deporte que quiere
play one perfect hand of cards || jugar una mano de cartas perfecta
skate across the frozen lake from shore to shore || patinar por el lago helado de orilla a orilla
teach a stubborn friend the rules of a game and win the first match || enseñar a un amigo terco las reglas de un juego y ganar la primera partida
win a prize that is nothing but a ribbon, and treasure it || ganar un premio que es solo una cinta, y apreciarlo
have a jester's wit for one evening || tener ingenio de bufón una sola velada
face three opponents in a row and still be standing || enfrentarse a tres rivales seguidos y seguir en pie
find the best spot for the swing and be first on it || encontrar el mejor sitio para el columpio y ser {el primero|la primera} en usarlo
# night, stars and dreams
count the shooting stars on the warmest night of summer || contar las estrellas fugaces en la noche más cálida del verano
learn to find north by the stars alone || aprender a hallar el norte solo por las estrellas
stay awake all night to see the dawn chorus begin || quedarse en vela toda la noche para oír empezar el coro del alba
see the moon rise red over the hills || ver salir la luna roja sobre las colinas
dream of flying and wake feeling light || soñar que vuela y despertarse {ligero|ligera}
walk the dark road home guided by the glow of a single window || volver a casa por el camino oscuro {guiado|guiada} por el brillo de una ventana
find a quiet corner where the night noises are loud and the day ones are not || hallar un rincón tranquilo donde se oigan los ruidos de la noche y no los del día
watch the fireflies gather over the pond || ver cómo se juntan las luciérnagas sobre el estanque
sit up with a friend until the candle burns down || velar con un amigo hasta que se consuma la vela
be the first to see the new moon || ser quien primero vea la luna nueva
spend an entire night telling stories to a fire || pasar una noche entera contando historias a una hoguera
see the stars reflected in a perfectly still lake || ver las estrellas reflejadas en un lago perfectamente quieto
find a dream that is worth remembering || tener un sueño que valga la pena recordar
hear the night watchman call the hours and know all is well || oír al vigilante cantar las horas y saber que todo va bien
see the great comet that the old almanacs promised || ver el gran cometa que prometían los viejos calendarios
make a wish on the first star and have it come true || pedir un deseo a la primera estrella y verlo cumplido
make a lamp from a jar of fireflies || hacer una lámpara con un tarro de luciérnagas
walk a mile in the moonlight without a shadow of fear || andar una milla a la luz de la luna sin una sombra de miedo
get through the longest night of the year awake and cheerful || pasar la noche más larga del año {despierto|despierta} y de buen ánimo
be woken by an owl and not mind || despertarse con un búho y no importarle
catch a glimpse of the dawn from the roof || ver el amanecer desde el tejado
find a constellation that is not in any old tale || encontrar una constelación que no salga en ningún cuento viejo
find out what it is that glows in the marsh || descubrir qué es lo que brilla en el pantano
have one night with no dreams at all || tener una noche sin ningún sueño
hear the first lark of the morning and answer it || oír la primera alondra de la mañana y responderle
lie awake listening to the rain on the thatch || quedarse {despierto|despierta} escuchando la lluvia sobre la paja
have a dream about the future that turns out to be true || tener un sueño sobre el futuro que resulte cierto
light a signal fire on a hill and see another answer it || encender una hoguera de señal en una colina y ver cómo otra responde
carry a lantern through the snow to somebody who is waiting || llevar un farol por la nieve a alguien que espera
# cloth, clothes and finery
weave a blanket thick enough to turn back a blizzard || tejer una manta tan gruesa que detenga una ventisca
dye a length of cloth the deep blue of a summer evening || teñir una pieza de tela del azul profundo de una tarde de verano
sew a coat that fits perfectly || coser un abrigo que siente como un guante
find the perfect pair of gloves for a cold hand || encontrar los guantes perfectos para una mano fría
wear a cloak of {his|her} own making through a whole winter || llevar una capa hecha por {él|ella} durante todo un invierno
mend a favourite shirt until it is more patch than shirt || remendar una camisa favorita hasta que sea más remiendo que camisa
look the finest in the room at one feast || estar {el más elegante|la más elegante} de la sala en una fiesta
spin a thread so fine that it can hardly be seen || hilar un hilo tan fino que apenas se vea
wear shoes that never get wet || llevar unos zapatos que nunca se mojen
sew buttons of horn on a coat that will last a lifetime || coser botones de asta en un abrigo que dure toda la vida
find a scarf that was lost long ago and given up for good || encontrar una bufanda perdida hace mucho y dada por perdida
embroider a scene of the hills that looks like the real thing || bordar una escena de las colinas que parezca de verdad
find the red thread that is missing from the pattern || encontrar el hilo rojo que falta en el dibujo
buy a hat that makes people smile || comprar un sombrero que haga sonreír a la gente
own one outfit that is good enough for any occasion || tener un traje lo bastante bueno para cualquier ocasión
wash a whole season's linen in a single sunny morning || lavar la ropa blanca de toda la temporada en una sola mañana soleada
swap clothes with a friend for a day and see what happens || cambiar de ropa con un amigo por un día y ver qué pasa
wear a ribbon in {his|her} hat as a charm for luck || llevar una cinta en el sombrero como señal de buena suerte
learn to darn socks so well that no one can tell || aprender a zurcir calcetines tan bien que nadie lo advierta
see a tapestry that tells the story of the valley || ver un tapiz que cuente la historia del valle
hang a rug on the wall that will be handed down || colgar en la pared una alfombra que se herede
make a quilt from the scraps of a whole street's worn clothes || hacer una colcha con retales de la ropa gastada de toda una calle
find a dress or coat in the very colour of the dawn || encontrar un vestido o un abrigo del color mismo del alba
keep warm in a thin cloak through a night of frost || mantener el calor con una capa fina durante una noche de helada
sew a banner for the festival || coser un estandarte para la fiesta
get a pair of trousers that lasts more than a year || conseguir unos pantalones que duren más de un año
shear, spin and weave a whole cloak in the span of a week || esquilar, hilar y tejer una capa entera en una semana
# teaching, legacy and small oddities
teach somebody the one thing {he|she} knows that nobody else does || enseñar a alguien lo único que sabe que nadie más sabe
see a pupil do something {he|she} could never do || ver a un alumno hacer lo que {él|ella} nunca pudo
plant something that will outlive every person now alive || plantar algo que sobreviva a todas las personas que viven ahora
leave one tool, well kept, for the next pair of hands || dejar una herramienta bien cuidada para las siguientes manos
pass on a trick of the trade to somebody who will use it well || transmitir un truco del oficio a alguien que sepa usarlo bien
be remembered for one very good deed and no others || ser {recordado|recordada} por una sola obra buena y por ninguna otra
find the right moment to say what has to be said || hallar el momento justo para decir lo que hay que decir
make a bench, a bowl or a door that is used for centuries || hacer un banco, un cuenco o una puerta que se use durante siglos
tell a story to somebody who will tell it on || contar una historia a alguien que la siga contando
gather the old people's sayings before they are lost || recoger los dichos de los mayores antes de que se pierdan
have a lesson learned so well that the pupil teaches it back || lograr que una lección se aprenda tan bien que el alumno la devuelva enseñándola
lead a pupil to a discovery without telling the answer || llevar a un alumno a un descubrimiento sin darle la respuesta
carve {his|her} mark in a place where only the careful will see it || tallar su marca en un lugar donde solo la vean los atentos
find out what the next generation thinks of the old ways || saber qué piensa la generación siguiente de las viejas costumbres
see the garden {he|she} planted shared by strangers || ver cómo extraños comparten el jardín que plantó
find the person who carries on what {he|she} began || encontrar a quien continúe lo que {él|ella} empezó
give a first lesson that is also a good laugh || dar una primera lección que sea también una buena risa
leave behind a story that is better than the truth || dejar una historia mejor que la verdad
build a bench in a quiet place and give it a name || construir un banco en un lugar tranquilo y ponerle nombre
uphold a custom that nobody else recalls || sostener una costumbre que nadie más recuerda
count the people who owe {him|her} a smile || contar a la gente que le debe una sonrisa
find a nickname that has outlived the one it was given to || hallar un apodo que haya sobrevivido a quien lo recibió
see a rumour of {his|her} making go the rounds and be told it as news || ver circular un rumor de su invención y oírlo contar como noticia
get a stranger to say good morning first || conseguir que un desconocido salude primero
keep a collection of useless things and love every one || guardar una colección de cosas inútiles y querer a cada una
wear the same hat for ten years and be known by it || llevar el mismo sombrero diez años y ser {conocido|conocida} por él
own a pebble from every shore {he|she} has walked || tener un guijarro de cada orilla que ha recorrido
make a wish at a spring and tell nobody what it was || pedir un deseo en un manantial y no contárselo a nadie
get through one whole week saying only kind things || pasar una semana entera diciendo solo cosas amables
count how many steps it is from home to the edge of the world || contar cuántos pasos hay de su casa al fin del mundo
find the end of a rope that has no end || hallar el cabo de una cuerda que no lo tiene
leave a shell on the doorstep of a friend who has never seen the sea || dejar una concha en el umbral de un amigo que nunca ha visto el mar
whistle so well that the dog sits down at once || silbar tan bien que el perro se siente de inmediato
be the first to hear the cuckoo in spring || ser {el primero|la primera} en oír al cuco en primavera
win an argument with the wind about which way it blows || ganar una discusión al viento sobre hacia dónde sopla
wear out a pair of boots on a single long journey || gastar un par de botas en un solo viaje largo
"""

FURTHER_RULER = """
win a quarrel with the neighbours without sending a single messenger twice || ganar una disputa con los vecinos sin enviar dos veces al mismo mensajero
make the roads safe from one end of the land to the other || dejar seguros los caminos de un extremo al otro de la tierra
hear the grievance of the humblest person in the place and set it right || escuchar la queja de la persona más humilde del lugar y arreglarla
open the granaries in a hard year and see no one go hungry || abrir los graneros en un año duro y no ver pasar hambre a nadie
find a trustworthy steward and leave the day-to-day work to {him|her} || hallar un administrador de fiar y dejarle los asuntos del día a día
be spoken of well by a person who has every reason to hate {him|her} || oír hablar bien de {él|ella} a alguien con todos los motivos para odiar{lo|la}
see the harvest feast held in the great hall again || ver otra vez el banquete de la cosecha en el gran salón
settle the matter of the border stones once and for all || zanjar de una vez por todas la cuestión de los mojones de la frontera
lay the first stone of something that will take three generations to finish || poner la primera piedra de algo que tardará tres generaciones en terminarse
be told the truth by somebody who has something to lose || oír la verdad de alguien que tiene algo que perder
make a decision in the morning and not regret it by the evening || tomar una decisión por la mañana y no arrepentirse por la tarde
sit through a dinner with a rival and part on good terms || cenar con un rival y despedirse en buenos términos
have the whole household act in step for one day || conseguir que toda la casa actúe a una por un día
bring home an ally who is worth three armies || ganarse un aliado que valga por tres ejércitos
see the quarrelsome fortnight of the fair through without a blow || pasar sin un golpe la quincena pendenciera de la feria
find out who is quietly working against {him|her} and win them round || descubrir quién trabaja en su contra en silencio y ganárselo
leave a rule behind that people will still follow without knowing why || dejar una norma que la gente siga sin saber por qué
see a long feud end through goodwill between the two houses, not force || ver cómo termina una larga enemistad por buena voluntad entre las dos casas y no por la fuerza
be thanked for a decision that was made reluctantly || recibir las gracias por una decisión tomada a regañadientes
send a messenger with good news for once || enviar un mensajero con buenas noticias por una vez
have a bridge built that joins two halves of the land || mandar construir un puente que una las dos mitades de la tierra
see the old quarrel over precedence forgotten at a feast || ver olvidada en un banquete la vieja disputa por el orden de precedencia
take the advice that is hardest to hear || seguir el consejo más difícil de oír
rule in a way that is remembered kindly by those who disagreed || gobernar de modo que lo recuerden con cariño incluso quienes discrepaban
be proved right by events and not mention it || ver cómo los hechos le dan la razón y no decir nada
see strangers choose to settle in the place and stay || ver a los forasteros elegir quedarse a vivir en el lugar
win the support of the oldest guild for a hard measure || ganar el apoyo del gremio más antiguo para una medida dura
wipe out the arrears of an old, unfair levy || perdonar los atrasos de un viejo tributo injusto
reward the quiet worker who is never noticed || premiar al trabajador callado al que nadie nota
govern a whole season in a spirit of good humour || gobernar toda una temporada con buen humor
"""

FURTHER_GUARD = """
walk a whole night round without meeting anybody who needs to be stopped || hacer una ronda entera de noche sin cruzarse con nadie a quien detener
learn the faces of everybody who passes the gate by sunrise || aprender las caras de todos los que cruzan la puerta al salir el sol
find who has been scratching rude words on the gatepost || descubrir quién rasca palabras groseras en el poste de la puerta
catch the pickpocket who works the fair, without a chase || atrapar al ratero de la feria sin tener que perseguirlo
be the one that lost dogs and lost goats are brought to || ser a quien lleven los perros extraviados y las cabras perdidas
keep the gate through a gale without once leaving the post || guardar la puerta durante un vendaval sin dejar el puesto ni una vez
lose the habit of reaching for {his|her} weapon at a shout || perder la costumbre de echar mano al arma ante un grito
bring home every member of the patrol after a bad night || volver a casa con toda la ronda tras una mala noche
calm a drunk without a blow and see {him|her} home || calmar a un borracho sin un golpe y acompañarlo a casa
spot a forged pass at a glance || reconocer de un vistazo un pase falsificado
be stopped in the street by somebody who wants to say thanks || ser {parado|parada} en la calle por alguien solo para darle las gracias
have a quiet word that ends a fight before it starts || tener una palabra tranquila que acabe una pelea antes de empezar
know every cart that comes through the gate by the sound of its wheels || reconocer cada carro que llega por la puerta por el ruido de sus ruedas
get a good boot to last the whole winter on patrol || conseguir una buena bota que dure toda una ronda de invierno
close the watchhouse early for once because there is nothing to do || cerrar la casa de la guardia pronto por una vez porque no hay nada que hacer
find the dog that bites and learn what it fears || encontrar al perro que muerde y saber a qué teme
get an honest look at the faces behind the masks of the festival || ver sin máscara las caras de la fiesta
see the beggar at the gate fed by those who walked past || ver alimentado al mendigo de la puerta por los que antes pasaban de largo
never have to say "move along" again || no tener que decir «circulen» nunca más
help a lost traveller who has no common tongue with anyone || ayudar a un viajero perdido que no habla la lengua de nadie
carry the lantern at the head of the night patrol || llevar el farol a la cabeza de la ronda nocturna
break up a street brawl with a joke || deshacer una pelea callejera con una broma
find a safe spot for every drunk to sleep it off || encontrar un sitio seguro donde cada borracho duerma la mona
leave the gate unlocked for one night, with nothing happening || dejar la puerta sin cerrar una noche y que no pase nada
befriend the neighbourhood's most talkative gossip || hacerse {amigo|amiga} del chismoso más hablador del barrio
walk a prisoner back to freedom after the sentence is served || acompañar a un preso a la libertad cuando cumpla la condena
put the fear of the watch into the right people and nobody else || meter el miedo de la ronda en quien debe y en nadie más
turn up exactly when needed and not a moment earlier || llegar justo cuando hace falta y ni un momento antes
find the best view from the top of the wall and keep it || encontrar la mejor vista desde lo alto del muro y reservársela
be called a good neighbour by the street {he|she} walks || ser {llamado|llamada} buen vecino por la calle que patrulla
"""

FURTHER_PRIEST = """
keep the lamp of the altar bright through the longest night || mantener brillante la lámpara del altar durante la noche más larga
find the right words for a farewell that has no right words || encontrar las palabras justas para una despedida que no las tiene
bless the first boat of the year and see it return || bendecir la primera barca del año y verla volver
mend the old altar cloth with the same pattern || remendar el viejo paño del altar con el mismo dibujo
see the pews full on an ordinary morning || ver llena la sala de culto en una mañana cualquiera
teach the hymns to a whole congregation that does not sing || enseñar los himnos a toda una asamblea que no canta
find a new voice for an old prayer || encontrar una voz nueva para una vieja oración
be believed by somebody who has not believed anything for years || ser {creído|creída} por alguien que lleva años sin creer en nada
make peace with a doubt that returns each spring || hacer las paces con una duda que vuelve cada primavera
keep the holy day without sorrow in a house that has known sorrow || guardar el día sagrado sin pena en una casa que ha conocido la pena
carry a blessing to the furthest farm and back before dark || llevar una bendición a la granja más lejana y volver antes de que anochezca
hear the confession of the person who most needs to speak and has not || escuchar a la persona que más necesita hablar y aún no lo ha hecho
find a quiet hour in every day for prayer, however busy || encontrar una hora tranquila cada día para rezar, por {ocupado|ocupada} que esté
see the shrine at the crossroads honoured again || ver honrado otra vez el altar del cruce de caminos
give a sermon so short that nobody has time to fall asleep || dar un sermón tan breve que nadie tenga tiempo de dormirse
bless a house in which the owners have not spoken in a year || bendecir una casa cuyos dueños llevan un año sin hablarse
offer comfort to a person who does not want any, and be thanked later || consolar a quien no quiere consuelo y recibir las gracias más tarde
wait out a drought with the whole community at prayer || aguantar una sequía con toda la comunidad rezando
bring a lapsed believer back, not with argument, but with welcome || traer de vuelta a un creyente alejado, no con argumentos sino con acogida
see a sworn enemy kneel at the same altar as a friend || ver a un enemigo jurado arrodillarse en el mismo altar que un amigo
spend a night in vigil with nothing to hear but the wind || pasar una noche de vigilia sin oír más que el viento
hold the wedding of two shy people without a single hitch || celebrar la boda de dos personas tímidas sin un solo contratiempo
bless the new bridge, the new mill and the new well in one spring || bendecir el nuevo puente, el nuevo molino y el nuevo pozo en una sola primavera
recover the sacred vessel that was lost in the flood || recuperar el vaso sagrado que se perdió en la riada
find a peace that does not depend on being answered || hallar una paz que no dependa de ser atendido
have a long walk to the hermit's cell, and a good talk at the end || hacer el largo camino hasta la celda del ermitaño y tener buena charla al final
restore the roof of the shrine with the gifts of many small hands || restaurar el techo del santuario con los donativos de muchas manos pequeñas
sing the evening office alone in an empty hall and feel heard || cantar el oficio de la tarde a solas en una sala vacía y sentirse {escuchado|escuchada}
give thanks for a harvest that was bad but not ruinous || dar gracias por una cosecha mala pero no terrible
teach by example for a whole year and never preach once || enseñar con el ejemplo todo un año sin predicar ni una vez
"""

FURTHER_TRADER = """
sell a whole shelf of one thing in a single morning || vender un estante entero de un mismo artículo en una sola mañana
find a supplier whose goods are always as good as the sample || encontrar un proveedor cuyo género sea siempre tan bueno como la muestra
keep a regular customer who tells every friend about the shop || conservar a un cliente fiel que hable de la tienda a todos sus amigos
turn the worst-selling item into the best-selling one || convertir el artículo que peor se vende en el que mejor se vende
see a cart arrive on the very day it was promised || ver llegar un carro justo el día prometido
learn the true value of a strange coin from the far south || saber el valor real de una moneda extraña del lejano sur
have the scales checked and found exactly right || hacer revisar la balanza y que la encuentren perfecta
get one honest stranger to come back a second time || lograr que un forastero honrado vuelva una segunda vez
display the wares so well that people buy what they came to look at || exponer el género tan bien que la gente compre lo que solo venía a mirar
find a buyer for the curious thing that arrived by mistake || dar con un comprador para la cosa curiosa que llegó por error
have enough stock for the feast and nothing left after || tener existencias para la fiesta y que no sobre nada después
close a deal over a cup of something warm and no more than a handshake || cerrar un trato con una taza caliente y de palabra
find a place on the best corner of the street || conseguir un sitio en la mejor esquina de la calle
learn the price of grain in three places before it changes || saber el precio del grano en tres sitios antes de que cambie
sell something to a person who swore never to buy from {him|her} || vender algo a quien juró no comprarle nunca
refuse an offer that insults the goods and have it respected || rechazar una oferta que ofende al género y que se respete
get paid on the first day instead of the fifth || cobrar el primer día en vez del quinto
carry a stock of rare spices through a wet spring without loss || llevar un cargamento de especias raras por una primavera mojada sin perder nada
open the shop on the first morning of a new season to a queue || abrir la tienda la primera mañana de la nueva temporada con cola en la puerta
ship a load of goods by river and have it arrive dry || enviar una carga de mercancías por el río y que llegue seca
have a fair price known and respected across the valley || lograr que su precio justo sea conocido y respetado en todo el valle
lose a bargain gracefully and win the next one || perder un trato con elegancia y ganar el siguiente
find the thing that every house will want this winter || dar con lo que va a querer todo hogar este invierno
set up a stall that is the first sight of the fair || montar un puesto que sea lo primero que se vea en la feria
be known for a single product that is the best of its kind || tener fama por un único producto que sea el mejor de su clase
learn to say no to a bad deal without a speech || aprender a decir que no a un mal trato sin sermón
get a day off with the shop still earning || tener un día libre y que la tienda siga ganando
see a customer leave smiling with something that is just right || ver salir sonriendo a un cliente con algo que le va exacto
negotiate a fair rate with the drovers for the winter || pactar con los arrieros un precio justo para el invierno
sell the slow stock to somebody who really needs it || vender el género que no se mueve a alguien que de verdad lo necesite
"""

FURTHER_HEALER = """
set a broken arm so cleanly that it is better than before || entablillar un brazo roto tan limpiamente que quede mejor que antes
earn the trust of a patient who fears all healers || ganarse la confianza de un paciente que teme a todos los curanderos
have the stillroom shelves full and sweet-smelling || tener los estantes de la botica llenos y con buen olor
find the right dose for a remedy that has always been guessed || dar con la dosis justa de un remedio que siempre se ha calculado a ojo
shield the herb beds from the first hard frost || proteger los bancales de hierbas de la primera helada fuerte
cure a long-standing toothache for the whole street || curar el viejo dolor de muelas de toda la calle
see a feverish patient sit up and ask for food || ver incorporarse a un paciente con fiebre y pedir comida
be called at a sensible hour for once || ser {llamado|llamada} a una hora razonable por una vez
help somebody to walk who was told {he|she} never would || ayudar a andar a alguien a quien dijeron que no lo haría nunca
test a new salve on {himself|herself} and find it works || probar un ungüento nuevo en {sí mismo|sí misma} y ver que funciona
learn a bone-setting trick from a far traveller || aprender un truco para encajar huesos de un viajero lejano
bring a stubborn swelling down before dawn || deshinchar una hinchazón tozuda antes del amanecer
distil a tonic that tastes good, for once || destilar un tónico que sepa bien, por una vez
turn the cellar into a quiet ward with clean beds || convertir la bodega en una sala tranquila con camas limpias
find the cause of the rash that has passed through the whole house || hallar la causa del sarpullido que ha recorrido toda la casa
keep a patient's secret and be trusted with another || guardar el secreto de un paciente y que le confíen otro
make a bitter medicine easy to swallow || hacer fácil de tragar una medicina amarga
teach the neighbours how to wash a wound properly || enseñar a los vecinos a lavar bien una herida
see the herb that eased a sting grow near the door || ver crecer cerca de la puerta la hierba que alivió una picadura
have one unbroken night's sleep with nobody at the door || tener una noche de sueño sin interrupciones y sin nadie a la puerta
deliver a safe birth in a snowstorm || asistir un parto sin riesgo en plena tormenta de nieve
bandage a hurt paw and have the animal remember it kindly || vendar una pata herida y que el animal lo recuerde con cariño
find a bonesetter's secret that has been kept for generations || descubrir el secreto de un componedor de huesos guardado durante generaciones
see an old patient enjoy a full meal again || ver a un viejo paciente disfrutar otra vez de una comida entera
open a clean room where the sick can rest quietly || abrir una sala limpia donde los enfermos descansen en silencio
cut the pain of a hard day by a single kind word || aliviar el dolor de un día duro con una sola palabra amable
find a plant that soothes a sorrow where other cures fail || encontrar una planta que alivie una pena donde otros remedios fallan
breathe easy through a whole winter without a bad chest || respirar {tranquilo|tranquila} todo un invierno sin que se le cargue el pecho
be thanked by a patient who is too proud to thank anyone || recibir las gracias de un paciente demasiado orgulloso para darlas a nadie
see the flood-time chills pass without a single loss || ver pasar los resfriados de la riada sin una sola pérdida
"""

FURTHER_SOLDIER = """
walk off the parade ground for the last time with {his|her} head high || dejar el campo de instrucción por última vez con la cabeza alta
mend the old campaign boots and wear them one more time || arreglar las viejas botas de campaña y ponérselas una vez más
hear the drill sergeant say "good" and mean it || oír decir «bien» al instructor y que lo diga en serio
be given the post {he|she} has always wanted || recibir el destino que siempre ha querido
learn the name of every recruit in the company || aprender el nombre de cada recluta de la compañía
honour a pledge given to a comrade on a bad night || cumplir lo prometido a un compañero en una mala noche
sit around a camp fire again with the old company || sentarse otra vez junto a una hoguera de campamento con la vieja compañía
win a marching race with a heavy pack || ganar una carrera de marcha con la mochila pesada
get the best bed in the barn for one night || conseguir la mejor cama del granero por una noche
put down the shield for a season and plough a field || dejar el escudo una temporada y arar un campo
teach a nervous recruit to keep a steady hand || enseñar a un recluta nervioso a mantener firme la mano
find the old sword that was lost on the long retreat || encontrar la vieja espada que se perdió en la larga retirada
see the whole company fed before {he|she} eats || ver alimentada a toda la compañía antes de comer {él|ella}
take a hard watch and be thanked for it at dawn || hacer una guardia dura y recibir las gracias al amanecer
see a grudge between two old comrades forgiven || ver perdonado el rencor entre dos viejos camaradas
carry a wounded friend to safety, and be told it was nothing || llevar a un amigo herido a lugar seguro y que le digan que no fue nada
keep {his|her} nerve on the night before a battle || mantener la sangre fría en la noche anterior a una batalla
be the one to raise the banner after a long march || ser quien alce el estandarte tras una larga marcha
pass a whole year without having to draw a blade || pasar un año entero sin tener que desenvainar
hear a song from a battlefield turned to something gentler || oír cómo una canción de campo de batalla se vuelve algo más suave
win the shooting match against the best archer of another company || ganar el concurso de tiro al mejor arquero de otra compañía
find a place to sit where the whole camp fire can be seen || encontrar un sitio donde sentarse desde el que se vea toda la hoguera
walk the ramparts at dawn and feel only peace || recorrer las almenas al amanecer y sentir solo paz
come home to a door that is still on its hinges || volver a casa y encontrar la puerta aún en sus goznes
teach the rawest recruit to march in step by the end of the week || enseñar a marchar al compás al recluta más novato antes de acabar la semana
tell the tale of a battle as it truly was, and have it believed || contar un combate tal como fue y que se lo crean
sharpen a blade so fine that it cuts a hair || afilar una hoja tan fina que corte un cabello
see the colours of the company carried through the streets at festival time || ver pasar los colores de la compañía por las calles en tiempo de fiesta
get a long word of thanks from somebody once saved || recibir un largo agradecimiento de alguien a quien salvó
walk the last mile of a long march at an easy pace || andar la última milla de una larga marcha a paso tranquilo
"""


MOTIVATIONS: list[tuple[str, str]] = [
    ("pay off an old debt before the winter", "saldar una vieja deuda antes del invierno"),
    ("see an apprentice become a master", "ver cómo un aprendiz llega a maestro"),
    ("leave behind the memory of one good deed", "dejar el recuerdo de una buena obra"),
    (
        "find somebody who left without saying why",
        "dar con alguien que se marchó sin decir por qué",
    ),
    (
        "travel somewhere nobody knows {his|her} name",
        "viajar a un lugar donde nadie conozca su nombre",
    ),
    ("finish a task begun years ago", "terminar una tarea que empezó hace años"),
    (
        "win back the trust of somebody {he|she} let down",
        "recuperar la confianza de alguien a quien falló",
    ),
    ("save enough to buy a plot of land", "ahorrar lo bastante para comprar un pedazo de tierra"),
    (
        "learn to read a language that is not {his|her} own",
        "aprender a leer en una lengua que no es la suya",
    ),
    ("put right a mistake nobody else remembers", "enmendar un error que nadie más recuerda"),
    ("prove an old rival wrong", "demostrar que un viejo rival estaba equivocado"),
    (
        "make peace with a neighbour before it is too late",
        "hacer las paces con un vecino antes de que sea tarde",
    ),
    ("build something that will outlast {him|her}", "levantar algo que le sobreviva"),
    (
        "go a whole year without owing a favour to anyone",
        "pasar un año entero sin deber un favor a nadie",
    ),
    (
        "hear one honest opinion about {his|her} work",
        "oír, por una vez, una opinión sincera sobre su trabajo",
    ),
    ("recover something that was taken years ago", "recuperar algo que le quitaron hace años"),
    (
        "keep a promise made to somebody who is gone",
        "cumplir una promesa hecha a alguien que ya no está",
    ),
    (
        "spend one whole day without anyone bothering {him|her}",
        "pasar un día entero sin que nadie {lo|la} moleste",
    ),
    ("find out what a sealed letter says", "averiguar qué dice una carta que sigue sellada"),
    (
        "teach what {he|she} knows to somebody willing to listen",
        "enseñar lo que sabe a alguien que quiera escuchar",
    ),
    ("own a really good horse", "tener un caballo de los buenos"),
    ("see two old friends reconciled", "ver reconciliarse a dos viejos amigos"),
    (
        "plant something that takes twenty years to bear fruit",
        "plantar algo que tarde veinte años en dar fruto",
    ),
    ("write down everything {he|she} has seen", "poner por escrito todo lo que ha visto"),
    ("find a worthy successor", "encontrar a quien merezca tomar el relevo"),
    ("stop being afraid of one particular road", "dejar de temer a un camino concreto"),
    ("repay a favour once done by a stranger", "devolver un favor que le hizo un desconocido"),
    (
        "keep what {he|she} has built from falling into the wrong hands",
        "evitar que lo que ha levantado caiga en malas manos",
    ),
    ("take one long rest somewhere warm", "descansar una larga temporada en un lugar cálido"),
    (
        "see {his|her} name carved on something that will last",
        "ver su nombre grabado en algo que dure",
    ),
    ("have the last word with an old friend", "tener la última palabra con un viejo amigo"),
    ("return something borrowed long ago", "devolver algo que pidió prestado hace mucho"),
    (
        "learn what became of somebody {he|she} once travelled with",
        "saber qué fue de alguien con quien compartió camino",
    ),
    (
        "make one truly excellent thing before the end",
        "hacer una sola cosa verdaderamente excelente antes del final",
    ),
    (
        "be forgiven for something without having to say what it was",
        "obtener perdón por algo sin tener que decir qué fue",
    ),
    ("settle a question of honour quietly", "zanjar en silencio una cuestión de honor"),
    ("keep a garden alive through one bad year", "mantener vivo un jardín durante un año malo"),
    ("be believed the first time", "lograr que le crean a la primera"),
    (
        "meet somebody who has read every book {he|she} owns",
        "conocer a alguien que haya leído todos los libros que tiene",
    ),
    ("give one really good feast", "ofrecer, una sola vez, un banquete como Dios manda"),
]

ROLE_MOTIVATIONS: dict[str, list[tuple[str, str]]] = {
    "ruler": [
        ("leave one decision to somebody else", "dejar una decisión en manos de otra persona"),
        ("keep the peace for one more year", "mantener la paz un año más"),
        (
            "put an unfair rule right without admitting it was unfair",
            "corregir una norma injusta sin admitir que lo era",
        ),
        (
            "learn whom to trust among those who flatter",
            "saber de quién fiarse entre quienes lo adulan",
        ),
        (
            "see the accounts balance, just once, for everybody",
            "ver cuadrar las cuentas, aunque solo sea una vez, para todos",
        ),
    ],
    "guard": [
        ("catch the one who always slips away", "atrapar a quien siempre se escurre"),
        (
            "get through a whole season without drawing a blade",
            "pasar una temporada entera sin desenvainar",
        ),
        (
            "see a younger recruit do the job better",
            "ver a un recluta más joven hacer el trabajo mejor",
        ),
        ("prove that an old suspicion was right", "demostrar que una vieja sospecha era cierta"),
        (
            "be thanked, once, by somebody who was in the wrong",
            "recibir las gracias, aunque sea una vez, de alguien que se equivocó",
        ),
    ],
    "priest": [
        (
            "answer a doubt that has outlasted every prayer",
            "responder a una duda que ha sobrevivido a todas las oraciones",
        ),
        (
            "bring back one of the faithful who stopped coming",
            "recuperar a un fiel que dejó de venir",
        ),
        (
            "finish a work of devotion that others abandoned",
            "terminar una obra de devoción que otros abandonaron",
        ),
        (
            "make peace with something said at a deathbed",
            "hacer las paces con algo que se dijo junto a un lecho de muerte",
        ),
        ("be heard by somebody who does not believe", "ser escuchado por alguien que no cree"),
    ],
    "trader": [
        (
            "close one deal that nobody else could match",
            "cerrar un trato que nadie más pudiera igualar",
        ),
        ("clear the last of a very old credit", "saldar el último resto de un crédito muy antiguo"),
        (
            "see the business grow beyond a single house",
            "ver crecer el negocio más allá de una sola casa",
        ),
        (
            "win the trust of the hardest client around",
            "ganarse la confianza del cliente más duro de la región",
        ),
        (
            "settle the one account that has stayed open for years",
            "cerrar la única cuenta que lleva años abierta",
        ),
    ],
    "healer": [
        (
            "find the remedy that has always eluded {him|her}",
            "dar con el remedio que siempre se le ha escapado",
        ),
        (
            "pass on the craft to a gifted apprentice",
            "transmitir el oficio a un aprendiz con talento",
        ),
        (
            "save one patient everybody had given up on",
            "salvar a un enfermo al que todos daban por perdido",
        ),
        (
            "get hold of a rare herb that grows far away",
            "conseguir una hierba rara que crece muy lejos",
        ),
        (
            "sleep one night without being sent for",
            "dormir una noche entera sin que {lo|la} llamen",
        ),
    ],
    "soldier": [
        ("see every one of {his|her} people home alive", "ver volver con vida a todos los suyos"),
        ("earn a posting somewhere quiet", "conseguir un destino tranquilo"),
        (
            "settle an old score from a past campaign",
            "saldar una vieja cuenta de una campaña pasada",
        ),
        (
            "train a unit that never needs to be told twice",
            "adiestrar a una unidad que no necesite que le repitan las órdenes",
        ),
        (
            "retire with a pension and a roof of {his|her} own",
            "retirarse con una paga y un techo propio",
        ),
    ],
}

# More options
MOTIVATIONS += pairs(MORE_WANTS)

for _tag, _block in (
    ("ruler", MORE_RULER),
    ("guard", MORE_GUARD),
    ("priest", MORE_PRIEST),
    ("trader", MORE_TRADER),
    ("healer", MORE_HEALER),
    ("soldier", MORE_SOLDIER),
):
    ROLE_MOTIVATIONS[_tag] += pairs(_block)

# More options
MOTIVATIONS += pairs(FURTHER_WANTS)

for _tag, _block in (
    ("ruler", FURTHER_RULER),
    ("guard", FURTHER_GUARD),
    ("priest", FURTHER_PRIEST),
    ("trader", FURTHER_TRADER),
    ("healer", FURTHER_HEALER),
    ("soldier", FURTHER_SOLDIER),
):
    ROLE_MOTIVATIONS[_tag] += pairs(_block)
