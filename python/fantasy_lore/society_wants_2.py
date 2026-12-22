"""The wants of content version 2: what somebody wants now (see ``society_wants``).

One option a line, English and Spanish apart by `` || ``, written like those of version 1: an
infinitive phrase read after "wants to" ("wants to master one difficult technique before the year
is out"), with ``{he|she}`` marks for the gender of the person. They say nothing about the family
or the place, nothing that reads or writes (a person may be one who never learned to), and the
words that other code reads keep their markers (``relation_render.FORBIDDEN``).
``society_wants`` appends them with ``added_pairs``; ``tests/test_society_more.py`` holds them to
these rules.
"""

WANTS = """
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

RULER = """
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

GUARD = """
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

PRIEST = """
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

TRADER = """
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

HEALER = """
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

SOLDIER = """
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
