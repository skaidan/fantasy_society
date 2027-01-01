"""The words of a faith: its name, its gods, what it is about, what it teaches and its holy days.

A row is ``conditions || English || Spanish``. The conditions are tags that must hold (``a|b`` for
either, ``!a`` for none, ``-`` for no condition): the tags of the settlement, the shape of the
faith (one, pantheon, dual, ancestors, spirits, saint, teaching) and its form (folk, organized,
cult, heresy). All of it is original and names no faith of the real world.
"""

# The shape of a faith in a few words, and its form
SHAPE_NAMES = {
    "one": ("of one god", "de un solo dios"),
    "pantheon": ("of many gods", "de muchos dioses"),
    "dual": ("of two powers", "de dos potencias"),
    "ancestors": ("of the forebears", "de los antepasados"),
    "spirits": ("of the spirits of the land", "de los espíritus de la tierra"),
    "saint": ("that follows a saint", "que sigue a una figura santa"),
    "teaching": ("of a teaching without gods", "de una enseñanza sin dioses"),
}

FORM_NAMES = {
    "folk": ("A folk faith", "Una fe popular"),
    "organized": ("An organised faith", "Una fe organizada"),
    "cult": ("A cult", "Un culto"),
    "heresy": ("A heresy", "Una herejía"),
}

# Name patterns of an invented faith: {god} is its invented name
NAMES = """
!teaching || The Way of {god} || La Senda de {god}
!teaching || The House of {god} || La Casa de {god}
!teaching || The Keeping of {god} || La Guarda de {god}
!teaching || The Faithful of {god} || La Fidelidad a {god}
!teaching || The Vow of {god} || El Voto de {god}
one|saint || The Lamp of {god} || La Lámpara de {god}
one|saint || The Open Hand of {god} || La Mano Abierta de {god}
one || The One Flame || La Llama Única
one || The Undivided Word || La Palabra Entera
one !underground || The Single Sky || El Cielo Uno
pantheon || The Many Hearths || Los Muchos Hogares
pantheon || The Table of the Gods || La Mesa de los Dioses
pantheon || The Round of Names || La Ronda de los Nombres
pantheon big || The High Court of Heaven || La Alta Corte del Cielo
dual || The Two Lamps || Las Dos Lámparas
dual || The Balance || La Balanza
dual || The Ebb and the Flood || La Marea Doble
ancestors || The Long Table || La Mesa Larga
ancestors || The Remembered || Los Recordados
ancestors || The Unbroken Line || La Línea sin Cortar
ancestors || The Fathers' and Mothers' Hearth || El Hogar de los Mayores
spirits || The Old Courtesy || La Vieja Cortesía
spirits || The Neighbours Unseen || Los Vecinos Invisibles
spirits forest || The Green Bargain || El Trato Verde
spirits river|coast || The Water Pact || El Pacto del Agua
spirits mountain|underground || The Stone Pact || El Pacto de la Piedra
spirits farm|plains || The Field Courtesy || La Cortesía del Surco
saint || The Footsteps of {god} || Las Huellas de {god}
saint || The Staff of {god} || El Bastón de {god}
saint || The Poor Road of {god} || El Camino Pobre de {god}
teaching || The Quiet Rule || La Regla Serena
teaching || The Middle Measure || La Justa Medida
teaching || The Plain Teaching || La Enseñanza Llana
teaching || The Eight Patiences || Las Ocho Paciencias
fort !teaching || The Watch of {god} || La Guardia de {god}
fort || The Last Post || El Último Puesto
underground !teaching || The Deep Keeping of {god} || La Guarda Honda de {god}
underground || The Lantern Below || El Farol de Abajo
cult|heresy !teaching || The Hidden Door of {god} || La Puerta Oculta de {god}
cult|heresy || The Second Reading || La Segunda Lectura
cult|heresy || The Wakeful || Los Desvelados
"""

# Endings of the worship line: who or what a god is called
EPITHETS = """
- || the lamp that is not put out || la lámpara que no se apaga
- || the giver of the first bread || quien dio el primer pan
- || keeper of promises || guardián de la palabra dada
- || the patient hearer || oyente de toda queja
- || the mender of what breaks || quien remienda lo roto
- || the weigher of small deeds || quien pesa las obras pequeñas
- || the one who waits at the door || quien aguarda en el umbral
- || who counts every soul home || quien cuenta que todos vuelvan a casa
farm|plains || lord of the furrow and the seed || dueño del surco y de la semilla
coast|river || who holds the water to its bed || quien sujeta el agua en su cauce
mountain|mine|underground || who keeps the rock from falling || quien impide que la roca caiga
underground || the light carried downwards || la luz que se lleva hacia abajo
forest || who walks between the trunks || quien camina entre los troncos
trade|post || the guest who pays fairly || el huésped que paga lo justo
fort|war || the sentry who never sleeps || el centinela que nunca duerme
city|capital || the seat above every seat || el asiento por encima de todos
"""

# Who or what is worshipped, by shape, without a god of the map
WORSHIPPED = """
one || {god}, {e} || {god}, {es}
one || A single god, {god}, {e} || Un solo dios, {god}, {es}
pantheon || {god}, {god2} and {god3}, each with a care of their own || {god}, {god2} y {god3}, cada cual con su cuidado
pantheon || A household of gods led by {god}, {e} || Una familia de dioses que encabeza {god}, {es}
dual || {god} and {god2}, who share the year and do not agree || {god} y {god2}, que se reparten el año y no se entienden
dual || {god}, {e}, and {god2}, who undoes what {god} does || {god}, {es}, y {god2}, que deshace lo que hace {god}
ancestors || The forebears of each family, and {god}, the first of them || Los antepasados de cada familia y {god}, el primero de ellos
ancestors || The dead of {town}, named one by one || Los muertos {de_town}, nombrados uno a uno
spirits !underground || The spirits of the ground, the water and the wind around {town} || Los espíritus del suelo, del agua y del viento que rodean {town}
spirits underground || The spirits of the rock, the deep water and the dark around {town} || Los espíritus de la roca, del agua honda y de la oscuridad que rodean {town}
saint || {god}, a holy traveller who once taught here, {e} || {god}, figura santa y viajera que enseñó aquí, {es}
saint || The memory of {god}, {e} || La memoria de {god}, {es}
teaching || No god: the teaching itself, and those who lived by it || Ningún dios: la propia enseñanza y quienes vivieron según ella
"""

# The same with the deity of the map: {deity}
WORSHIPPED_WORLD = """
one|saint || {deity} || {deity}
pantheon || {deity}, first among many gods || {deity}, a la cabeza de muchos dioses
dual || {deity}, and the power that opposes it || {deity} y la potencia que se le opone
ancestors || The forebears, and {deity} who receives them || Los antepasados y {deity}, que los recibe
spirits || {deity} and the spirits of the land || {deity} y los espíritus de la tierra
teaching || {deity}, honoured as a teacher more than as a god || {deity}, a quien se honra más como maestro que como dios
"""

# What it is about, two sentences each
ABOUT = """
one || It holds that one god made the world and still looks after the accounts of it. A good life is one that could be told aloud without shame. || Sostiene que un solo dios hizo el mundo y sigue llevando sus cuentas. Una buena vida es la que puede contarse en voz alta sin vergüenza.
one || Its followers say that one will runs under every chance, and that patience is how it is read. They ask for little and give thanks often. || Sus fieles dicen que bajo cada azar corre una sola voluntad, y que se lee con paciencia. Piden poco y dan las gracias a menudo.
one || It teaches that every person owes the god one honest day at a time. Debts to neighbours count as debts to heaven. || Enseña que cada persona debe al dios un día honrado cada vez. Las deudas con el vecino cuentan como deudas con el cielo.
one !underground || It looks for its god in the light that returns each morning. What is done in the dark is held to be seen all the same. || Busca a su dios en la luz que vuelve cada mañana. Se tiene por cierto que lo hecho a oscuras se ve igual.
pantheon || It gives every care of life a god to answer for it, and people go to whichever one the day calls for. Neglecting one is rude, and favouring one too much is worse. || A cada cuidado de la vida le da un dios que responda por él, y la gente acude al que pida el día. Olvidar a uno es descortesía, y mimar demasiado a otro es peor.
pantheon || Its gods quarrel and make peace like any family, and the faithful read their own troubles in those stories. Balance matters more than devotion. || Sus dioses riñen y hacen las paces como cualquier familia, y los fieles leen sus propios apuros en esas historias. El equilibrio importa más que el fervor.
pantheon || It welcomes a new god with little fuss, provided the old ones are still fed. The faith is mostly a calendar of whom to thank and when. || Admite un dios nuevo sin mucho alboroto, siempre que se siga atendiendo a los viejos. La fe es sobre todo un calendario de a quién dar las gracias y cuándo.
pantheon big || It is a great structure of ranks among the gods, copied here below by ranks among those who serve them. Order is holy, and so is knowing one's turn. || Es un gran edificio de rangos entre los dioses, copiado aquí abajo por los rangos de quienes los sirven. El orden es sagrado, y saber esperar turno también.
dual || It sees the world as a quarrel between two powers that neither can win. People are asked to keep the scale from tipping. || Ve el mundo como una disputa entre dos potencias que ninguna puede ganar. A la gente se le pide que no deje vencerse la balanza.
dual || One power builds and the other wears away, and both are needed. The faithful thank the first and bargain with the second. || Una potencia construye y la otra desgasta, y las dos hacen falta. Los fieles dan gracias a la primera y regatean con la segunda.
dual || It divides everything into what keeps and what spends. Its preachers spend long evenings deciding which is which. || Lo divide todo entre lo que guarda y lo que gasta. Sus predicadores pasan largas tardes decidiendo qué es cada cosa.
dual || Its followers choose a side anew every morning, by what they do. Nobody is counted lost until the last evening. || Sus fieles eligen bando cada mañana con sus actos. A nadie se da por perdido hasta la última tarde.
ancestors || The dead stay close and take an interest in what the living do with what was left to them. A family that forgets their names loses their help. || Los muertos siguen cerca y miran qué hacen los vivos con lo que les dejaron. La familia que olvida sus nombres pierde su ayuda.
ancestors || It holds that nobody is gone while someone can still tell a story about them. Memory is the chief duty, and gossip about the dead is close to prayer. || Sostiene que nadie se ha ido mientras alguien pueda contar algo suyo. La memoria es el primer deber, y cotillear sobre los muertos casi es rezar.
ancestors || Every house keeps a shelf for those who came before, and they are told the news. Big decisions wait until they have had a night to answer. || Cada casa guarda una balda para quienes vinieron antes, y se les cuentan las novedades. Las grandes decisiones esperan una noche por si contestan.
ancestors || It teaches that the living are only the part of the family that is awake. What one does stains or brightens all the others. || Enseña que los vivos son solo la parte despierta de la familia. Lo que hace uno mancha o alegra a todos los demás.
spirits || Every spring, rock and old doorway is thought to have someone living in it. Good manners towards them keep the luck of the place. || Se piensa que en cada fuente, roca y portal viejo vive alguien. Los buenos modales con ellos conservan la suerte del lugar.
spirits || Nothing is taken from the land without a word of leave and something left behind. It is less a creed than a long habit of politeness. || No se toma nada de la tierra sin pedir permiso y dejar algo a cambio. Más que un credo es una larga costumbre de cortesía.
spirits farm|forest || The harvest is a loan from the spirits of the fields and woods. What is not returned to them in due time is taken back with interest. || La cosecha es un préstamo de los espíritus del campo y del bosque. Lo que no se les devuelve a tiempo lo cobran con intereses.
spirits underground || The rock is alive and listens, and it was here first. Those who live inside it ask leave before every new cut. || La roca está viva y escucha, y estaba antes que nadie. Quienes viven dentro de ella piden permiso antes de cada tajo nuevo.
saint || It follows someone who lived plainly, did a few stubborn good things and was remembered for them. The faithful try to do the same, on a smaller scale. || Sigue a alguien que vivió con sencillez, hizo unas cuantas cosas buenas con terquedad y quedó en la memoria. Los fieles intentan lo mismo a menor escala.
saint || Its stories are all about one holy life, and every trouble has an episode that answers it. The arguments are about which episode. || Todas sus historias tratan de una sola vida santa, y cada apuro tiene un episodio que lo responde. Se discute cuál.
saint || The saint is not asked to work wonders, only to keep company in hard hours. Kindness to strangers is how the debt is paid. || A la figura santa no se le piden prodigios, solo compañía en las horas malas. La deuda se paga siendo amable con los forasteros.
saint fort|war || It honours one who held a post to the end so that others could get away. Its faithful think first of the person beside them. || Honra a quien defendió un puesto hasta el final para que otros escaparan. Sus fieles piensan primero en quien tienen al lado.
teaching || It is a discipline more than a worship: eat what is needed, say what is true, finish what was begun. Its elders answer questions with other questions. || Es más disciplina que culto: comer lo necesario, decir lo cierto, acabar lo empezado. Sus mayores contestan las preguntas con otras preguntas.
teaching || It holds that most grief comes from wanting the wrong amount of things. Training the wanting is the work of a lifetime. || Sostiene que casi toda pena viene de querer las cosas en la medida equivocada. Educar las ganas es tarea de toda la vida.
teaching || There is nobody to pray to, only a way of paying attention. People sit quietly together and then argue about what they noticed. || No hay a quién rezar, solo una manera de prestar atención. La gente se sienta en silencio y luego discute lo que ha notado.
teaching || It asks each person to leave every place a little better than it was found. No reward is promised, which its followers find restful. || Pide a cada persona dejar cada sitio un poco mejor de como lo encontró. No promete premio, y a sus seguidores eso les descansa.
cult|heresy || Its followers believe that the common faith has forgotten the part that mattered. They meet to recover it, and they are careful about who listens. || Sus seguidores creen que la fe común ha olvidado lo que importaba. Se reúnen para recuperarlo y tienen cuidado con quién escucha.
cult|heresy || It promises that a few will understand what the many only repeat. Belonging is earned slowly and lost in an evening. || Promete que unos pocos entenderán lo que los demás solo repiten. La pertenencia se gana despacio y se pierde en una tarde.
"""

# Teachings as people say them
TENETS = """
- || Pay what you owe before you pray for more. || Paga lo que debes antes de pedir más.
- || A door that knocks is a door that opens. || Puerta que llaman, puerta que se abre.
- || Say it to the face or do not say it. || Dilo a la cara o no lo digas.
- || The first cup is for whoever is not here. || El primer vaso es para quien no está.
- || Mend it before you replace it. || Remienda antes de cambiar.
- || Nobody eats alone on a holy day. || En día santo nadie come solo.
- || A promise made tired is still a promise. || La promesa hecha con cansancio sigue siendo promesa.
- || Bury your quarrel before you bury your dead. || Entierra la riña antes que al muerto.
- || The clean hand is the one that shows its work. || Mano limpia es la que enseña su faena.
- || Give from the top of the sack, not the bottom. || Da de lo alto del saco, no del fondo.
- || Whoever asks the way is owed the true one. || A quien pregunta el camino se le debe el verdadero.
- || Do not curse the day before it is over. || No maldigas el día antes de que acabe.
- || An apology carried is lighter than one kept. || Pesa menos la disculpa entregada que la guardada.
- || Teach what you know to one who cannot pay. || Enseña lo que sabes a uno que no pueda pagarlo.
- || The proud lamp gutters first. || La lámpara soberbia es la primera en ahogarse.
- || What is found is kept a year for its owner. || Lo hallado se guarda un año para su dueño.
- || Speak of the absent as if they stood behind you. || Habla del ausente como si estuviera detrás de ti.
- || Rest is owed to the beast as much as to the hand. || El descanso se le debe a la bestia tanto como al peón.
- || Take the smaller share once a week. || Quédate la parte pequeña una vez por semana.
- || A gift announced is a debt, not a gift. || Regalo pregonado es deuda y no regalo.
- || Sweep your own step, then help with the next. || Barre tu umbral y luego ayuda con el de al lado.
- || The old are to be asked, not only fed. || A los viejos hay que preguntarles, no solo darles de comer.
- || Nothing sworn in anger holds. || Nada jurado con rabia obliga.
- || Count your luck aloud and your losses quietly. || Cuenta la suerte en voz alta y las pérdidas en voz baja.
- || Whoever shelters once is sheltered twice. || Quien cobija una vez, dos veces es cobijado.
- || Do the dull work as if someone were watching. || Haz la tarea gris como si alguien mirara.
- || No child is a stranger. || Ningún niño es forastero.
- || Grief shared is grief that can be carried. || La pena repartida se puede llevar.
- || Wash before you judge. || Lávate antes de juzgar.
- || The last loaf is the one you divide. || El último pan es el que se parte.
- || Listen twice before you repeat it once. || Escucha dos veces antes de contarlo una.
- || Leave the well fuller of goodwill than you found it. || Deja el pozo con más concordia de la que había.
!teaching || The gods hear the second thing you say. || Los dioses oyen lo segundo que dices.
!teaching || Ask once; heaven is not deaf. || Pide una vez, que el cielo no es sordo.
!teaching || What you give the poor is already on the altar. || Lo que das al pobre ya está en el altar.
!teaching || Thank first and complain after. || Primero gracias y luego quejas.
one || One fire warms the whole house. || Un solo fuego calienta toda la casa.
one || There is one judge, and it is not you. || Juez hay uno, y no eres tú.
pantheon || Never praise one god in another's doorway. || No alabes a un dios en la puerta de otro.
pantheon || Every trade has a friend above. || Cada oficio tiene arriba quien le ayude.
dual || Feed the good in you; only watch the other. || Alimenta lo bueno que llevas; lo otro, vigílalo.
dual || Every day has its debtor and its lender. || Cada día trae quien debe y quien presta.
ancestors || Your grandmother is watching, and she was never easily fooled. || Tu abuela mira, y nunca fue fácil engañarla.
ancestors || Name the child after the dead, and the dead will mind the child. || Pon al niño nombre de difunto y el difunto lo cuidará.
ancestors || Sell the field if you must, never the graves. || Vende el campo si hace falta, las tumbas nunca.
spirits || Knock before you cut. || Llama antes de cortar.
spirits || Leave the last fruit on the branch. || Deja en la rama el último fruto.
spirits || Never whistle at a place that has not greeted you. || No silbes en sitio que aún no te ha saludado.
saint || Walk as the holy one walked: slowly, and with an open bag. || Camina como la figura santa: despacio y con el zurrón abierto.
saint || When in doubt, do what leaves someone fed. || En la duda, haz lo que deje a alguien comido.
teaching || Want what fits in your two hands. || Quiere lo que te quepa en las dos manos.
teaching || Finish the bowl you filled. || Acaba el plato que te serviste.
teaching || Anger is a guest; do not give it a bed. || La ira es huésped: no le hagas la cama.
farm !underground || Sow for yourself and leave a row for the road. || Siembra para ti y deja un surco para el camino.
farm !underground || The field does not lie, so neither should the farmer. || El campo no miente, así que tampoco el labrador.
herd || Count the flock, then count your neighbour's strays. || Cuenta tu rebaño y luego las reses perdidas del vecino.
coast || Whatever the sea lends, she asks back; be ready. || Lo que presta el mar lo reclama: estate a punto.
coast || Light a lamp for any boat, whoever sails it. || Enciende una luz por toda barca, navegue quien navegue.
river || Do not foul the water your neighbour drinks downstream. || No ensucies el agua que bebe tu vecino río abajo.
forest || Plant one for every one you fell. || Planta uno por cada uno que derribes.
mountain || Nobody crosses the heights without telling someone. || Nadie cruza las alturas sin avisar a alguien.
mountain|cold || Share your fire before your counsel. || Comparte la lumbre antes que el consejo.
swamp || Step where another has stepped, and mark it for the next. || Pisa donde otro pisó y señálalo para el siguiente.
desert || Water refused is a sin that walks beside you. || Agua negada es falta que camina a tu lado.
underground || Keep your lamp trimmed and your neighbour's in sight. || Cuida tu candil y no pierdas de vista el del vecino.
underground || Speak low: the rock repeats. || Habla bajo, que la roca repite.
underground || No one is left in the dark, not even an enemy. || A nadie se deja a oscuras, ni al enemigo.
mine|underground || Thank the seam before you thank the buyer. || Da gracias a la veta antes que al comprador.
trade|post || A fair weight is a short prayer. || Un peso justo es una oración corta.
trade|post || The stranger's coin and the neighbour's weigh the same. || La moneda del forastero pesa lo que la del vecino.
craft || Put your mark only on work you would give your mother. || Pon tu marca solo en obra que darías a tu madre.
fort|war || Wake your relief gently and on time. || Despierta al relevo con tiento y a su hora.
fort|war || The one beside you first, your own skin after. || Primero quien está a tu lado, después tu pellejo.
fort|war || Strike no one who has put down the blade. || No hieras a quien soltó el arma.
fort|war || Every name on the roll is said aloud. || Cada nombre de la lista se dice en voz alta.
city|capital || A crowd is made of people; greet one. || La multitud está hecha de personas: saluda a una.
city|capital || Rank is a load, not a chair. || El rango es una carga y no un sillón.
rural || Lend your ox before you are asked. || Presta el buey antes de que te lo pidan.
cult|heresy || Those who see must not boast of seeing. || Quien ve no presume de ver.
cult|heresy || Answer the question that was asked, and no more. || Responde a lo preguntado y nada más.
"""

# What the faith forbids when no law of the sheet says it too
FORBIDS = """
- || It forbids turning away a guest after dark. || Prohíbe despedir a un huésped después de anochecer.
- || It forbids selling what was given as alms. || Prohíbe vender lo recibido de limosna.
- || It forbids marrying on a day of mourning. || Prohíbe casarse en día de duelo.
- || It forbids mocking anyone at their prayers, whatever they pray to. || Prohíbe burlarse de quien reza, rece a lo que rece.
- || It forbids lending at interest to kin. || Prohíbe prestar con interés a la familia.
- || It forbids leaving the dead unwashed overnight. || Prohíbe dejar a un muerto sin lavar de un día para otro.
- !underground || It forbids starting a journey without greeting the threshold. || Prohíbe salir de viaje sin saludar al umbral.
underground || It forbids putting out a flame that another person lit. || Prohíbe apagar una llama que encendió otra persona.
fort|war || It forbids dicing for the goods of a fallen comrade. || Prohíbe jugarse a los dados las cosas de un compañero caído.
teaching || It forbids eating until sick, on any day. || Prohíbe comer hasta hartarse, sea el día que sea.
"""

# What is done on a holy day; the first word is the kind (a fast is broken, the rest may feast)
PRACTICES = """
fast - || From dawn to dusk the faithful take only water. || Del alba al ocaso los fieles solo toman agua.
fast - || Each household skips one meal and gives it away. || Cada casa se salta una comida y la regala.
fast - || No salt and no meat pass anyone's lips until the lamps are lit. || Nadie prueba sal ni carne hasta que se encienden las luces.
fast teaching|one|saint || The devout eat nothing and say less until evening. || Los devotos no comen nada y hablan aún menos hasta la tarde.
procession !underground || A slow walk goes once around the edges of {town}, stopping at every way in. || Un paseo lento rodea {town} una vez y se detiene en cada entrada.
procession underground || A line of lamps goes down to the deepest gallery in use and back. || Una fila de candiles baja hasta la galería más honda en uso y vuelve.
procession - || The sacred things are carried from door to door, and each house touches them. || Lo sagrado se lleva de puerta en puerta y cada casa lo toca.
procession - || The youngest walk first with unlit candles and the oldest last with lit ones. || Los más pequeños van delante con velas apagadas y los más viejos detrás con velas encendidas.
procession fort || The garrison marches bareheaded behind the oldest soldier present. || La guarnición marcha descubierta detrás del soldado más veterano.
procession coast|river !underground || The walk ends at the water, where a little bread is given to it. || La marcha acaba en el agua, a la que se entrega un poco de pan.
offering !underground || The first of whatever the season gives is left on a flat stone. || Lo primero que da la estación se deja sobre una piedra plana.
offering - || Everyone brings something made by their own hands and leaves without naming it. || Cada cual trae algo hecho por sus manos y se va sin decir cuál es.
offering - || Coins go into a bowl with a cloth over it, so no gift can be compared. || Las monedas caen en un cuenco cubierto con un paño, para que ningún donativo se compare.
offering - || Old tools are laid down to be blessed or, if past mending, thanked and buried. || Los aperos viejos se presentan para bendecirlos o, si ya no tienen arreglo, darles las gracias y enterrarlos.
offering farm|rural || Each family adds a handful of grain to the common jar for the hungry months. || Cada familia echa un puñado de grano a la tinaja común de los meses de hambre.
offering trade|post || Traders give a tenth of one day's takings, by their own count. || Los mercaderes dan la décima parte de un día de ventas, según su propia cuenta.
offering underground || A drop of lamp oil is poured where the rock was first cut. || Se vierte una gota de aceite de candil donde se dio el primer tajo a la roca.
vigil - || A few keep watch all night so that the flame does not fail. || Unos pocos velan toda la noche para que no falte la llama.
vigil - || The names of the year's dead are read, with a pause after each. || Se leen los nombres de los muertos del año, con una pausa tras cada uno.
vigil - || People sit with the sick and the lonely until morning. || La gente acompaña a enfermos y solitarios hasta la mañana.
vigil fort || The sentries of that night are relieved early to pray, and officers stand their posts. || Los centinelas de esa noche se relevan antes para rezar y sus oficiales cubren los puestos.
vigil ancestors|saint || The old stories are told in order, and whoever dozes must begin the next. || Se cuentan por orden las historias antiguas, y quien da una cabezada empieza la siguiente.
vigil !underground || They wait in the dark for the first star and greet it together. || Esperan a oscuras la primera estrella y la saludan a la vez.
silence - || No one speaks from first light until the noon meal. || Nadie habla desde la primera luz hasta la comida del mediodía.
silence - || Bells, hammers and handmills all stay still for the day. || Campanas, martillos y molinillos descansan todo el día.
silence - || Quarrels are forbidden aloud, so they are settled by looks or left. || Se prohíbe reñir en voz alta, así que las disputas se arreglan con miradas o se dejan.
silence teaching || An hour is sat in company without a word, and no one leaves early. || Se pasa una hora en compañía sin decir palabra y nadie se va antes.
water !underground || Faces and doorsteps are washed with water drawn before sunrise. || Se lavan caras y umbrales con agua sacada antes del amanecer.
water underground || Faces are washed at the oldest cistern, in order of age. || Se lavan la cara en el aljibe más antiguo, por orden de edad.
water desert || A full jar is set outside each house for whoever passes. || Ante cada casa se deja un cántaro lleno para quien pase.
water river|coast !underground || Little boats of bark carry off the sorrows of the year. || Barquitas de corteza se llevan las penas del año.
fire - || Every hearth is put out and lit again from a single flame. || Se apagan todos los hogares y se vuelven a encender de una sola llama.
fire - || Debts of honour are written on slips and burned once settled. || Las deudas de honor se escriben en tiras y se queman una vez saldadas.
fire !underground || A fire is kept on the highest ground, fed by a stick from each house. || Se mantiene una hoguera en lo más alto, con un palo de cada casa.
mend - || Quarrelling neighbours are seated together and may not rise until served. || Los vecinos reñidos se sientan juntos y no pueden levantarse hasta que les sirvan.
mend - || Whoever was wronged this year may ask for redress before all, and be heard out. || Quien sufrió un agravio este año puede pedir reparo ante todos y se le escucha entero.
mend - || Those who have means mend a roof or a wall for someone who has none. || Quien puede arregla un tejado o una pared a quien no puede.
mend - || Children choose an elder and wait on them all day. || Los niños eligen a una persona mayor y la atienden todo el día.
mend - || Clothes are patched in company, and the best patch is praised. || Se remienda ropa en compañía y se alaba el mejor zurcido.
mend spirits|farm !underground || A tree or a hedge is planted where something was taken. || Se planta un árbol o un seto donde se tomó algo.
"""

# Names of the holy days that no festival of the sheet gives
DAY_NAMES = """
- || The Day of Empty Hands || El Día de las Manos Vacías
- || The Night of Names || La Noche de los Nombres
- || The Quiet Day || El Día Callado
- || The Kindling || El Encendido
- || The Day of Mending || El Día del Remiendo
- || The Shared Loaf || El Pan Partido
- || The Long Watch || La Larga Vela
- || The Washing of Thresholds || El Lavado de los Umbrales
- || The Settling of Accounts || El Ajuste de Cuentas
- || The Day of the Open Door || El Día de la Puerta Abierta
- !underground || The Turning of the Sky || La Vuelta del Cielo
- underground || The Day of the Deep Lamps || El Día de los Candiles Hondos
- fort|war || The Muster of the Fallen || La Revista de los Caídos
- farm !underground || The Blessing of the Seed || La Bendición de la Simiente
- coast !underground || The Day of Boats Come Home || El Día de las Barcas que Vuelven
- !teaching || The Small Thanksgiving || La Pequeña Acción de Gracias
"""
