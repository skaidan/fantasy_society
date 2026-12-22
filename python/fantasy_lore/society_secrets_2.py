"""The secrets of content version 2: what somebody hides, for the game master only.

One option a line, English and Spanish apart by `` || ``, written like those of version 1: a verb
phrase in the third person, read in the list of secrets after the name and the trade of the
person ("Mara (baker): Has ..."). Each one gives the game master a hook: who else is involved, or
what happens when it comes out. ``{he|she}`` marks the words that depend on the gender of the
person; they say nothing about the family or the place.

The words that other code reads keep their markers: ``relation_render.FORBIDDEN`` (a secret that
is grief, an illness or a silence carries the words that keep its owner out of a love bond or a
shared secret), the hidden past that ``world_ties`` reads ("was somebody else in another place")
and the debts of ``FORBIDDEN["debt"]``. ``tests/test_society_more.py`` holds them to these rules.
"""

GENERAL = """
# money, cheating and petty crime
has been shaving a sliver from every coin that passes through {his|her} hands for years || lleva años raspando una viruta de cada moneda que pasa por sus manos
sells the same horse, dyed a new colour each time, to every stranger who comes through || vende el mismo caballo, teñido de otro color cada vez, a cada forastero que pasa
keeps a hoard of silver buried under a hearthstone, and a smaller one that is for show || guarda un tesoro de plata enterrado bajo una piedra del hogar, y otro menor que es para que lo vean
takes a cut from every wager made in a certain back room, and so does somebody else || se lleva una parte de cada apuesta de cierta trastienda, y alguien más también
pays a regular fee to a stranger who has never explained what it is for || paga una cuota regular a un desconocido que nunca ha explicado para qué es
sells plain water as a cure-all and dreads the day somebody tests it || vende agua corriente como remedio universal y teme el día en que alguien la analice
once cheated a travelling merchant out of a cart and has never seen the man again, which worries {him|her} || estafó una vez a un mercader ambulante quedándose con su carro, y no ha vuelto a verlo, lo que le inquieta
has secretly gambled away the savings of a group of workers, and is winning it back one coin at a time || ha perdido en secreto el dinero ahorrado por un grupo de trabajadores, y lo recupera moneda a moneda
fenced stolen goods for a bandit years ago, and the bandit has just come back || vendió bienes robados para un bandolero hace años, y el bandolero acaba de volver
underpays the labourers by a copper a week and calls it a fee for the tools || paga a los jornaleros un cobre menos a la semana y lo llama cuota por las herramientas
has two names on two sets of papers and uses whichever suits the lender || tiene dos nombres en dos juegos de documentos y usa el que más le conviene ante el prestamista
let a friend take the blame for a theft that {he|she} committed || dejó que un amigo cargara con la culpa de un robo que cometió {él|ella}
buys goods from smugglers and sells them as local produce || compra mercancías a contrabandistas y las vende como producto de la tierra
hides coins in the hollow of a rotten tree and visits it every week || esconde monedas en el hueco de un árbol podrido y lo visita cada semana
once sold a map to a treasure that does not exist, and the buyers are still looking || vendió una vez el mapa de un tesoro que no existe, y los compradores aún lo buscan
sells information to anyone who pays and lies to those who do not || vende información a quien paga y miente a quien no
rigs the weights so lightly that nobody has noticed in twenty years || trucó las pesas con tanta ligereza que nadie lo ha notado en veinte años
inherited a large sum and hides it to avoid the favours people would ask || heredó una suma enorme y la oculta para evitar los favores que le pedirían
secretly owns the building {he|she} pays rent on, through a friend's name || es en secreto {dueño|dueña} del edificio por el que paga alquiler, a nombre de un amigo
has been selling the same stretch of land to two buyers, who will meet at the next feast || vende el mismo trecho de tierra a dos compradores, que se encontrarán en la próxima fiesta
has hidden a small fortune in the false bottom of a cask, and the cask has just been sold || tiene escondida una pequeña fortuna en el doble fondo de un barril, y el barril acaba de venderse
has bought up the debts of half the street and charges a rate that would be illegal anywhere else || ha comprado las deudas de media calle y cobra un interés que sería ilegal en cualquier otra parte
has been giving short measure to the poorest customers, who are least likely to complain || da medida corta a los clientes más pobres, que son los que menos se quejan
smuggled a stolen jewel across the border, and it is still hidden in the house || pasó una joya robada por la frontera, y sigue escondida en la casa
once paid a bribe to win a contest and has never dared to enter another || pagó una vez un soborno para ganar un concurso y nunca se ha atrevido a participar en otro
has a standing arrangement with a thief: a share of the loot in return for early warnings || tiene un trato fijo con un ladrón: una parte del botín a cambio de avisos a tiempo
keeps a mule hidden outside, loaded for a flight that never comes || guarda una mula escondida a las afueras, cargada para una huida que nunca llega
has long been living off the savings of a person who does not know it || vive desde hace tiempo de los ahorros de una persona que no lo sabe
still sets aside a coin from every sale for a debt that was forgiven years ago, and has told nobody || sigue apartando una moneda de cada venta para una deuda que se perdonó hace años, y no se lo ha dicho a nadie
acts as the secret agent of a rival trader who pays well and asks little || actúa como agente secreto de un comerciante rival que paga bien y pregunta poco
has been quietly selling parts of an inherited house, room by room || vende en silencio partes de una casa heredada, estancia por estancia
once fouled a rival's well out of spite and has never owned up, though someone saw || ensució una vez el pozo de un rival por rencor y nunca lo ha confesado, aunque alguien lo vio
sells weapons to both sides of a quarrel that has not yet begun || vende armas a los dos bandos de una disputa que aún no ha empezado
removed a boundary stone by night, and the neighbour who lost an acre never knew || movió de noche una piedra de lindero, y el vecino que perdió una parcela nunca lo supo
splits every fee with a friend in the office who speeds the paperwork through || reparte cada tarifa con un amigo del despacho que agiliza los trámites
has a standing wager with a stranger on the outcome of a feud || tiene una apuesta fija con un desconocido sobre el resultado de una enemistad
# love, loyalty and private life
is in love with somebody who is promised to a rival, and meets that person by night || está {enamorado|enamorada} de alguien prometido a un rival, y se ve con esa persona por las noches
has been composing songs for a stranger who thinks they come from somebody else || compone canciones para un desconocido que cree que son de otra persona
sends anonymous gifts to a person who has never thanked the sender, and likes it that way || envía regalos anónimos a una persona que nunca ha dado las gracias al remitente, y así le gusta
has promised to meet somebody at a place where {he|she} has never arrived, year after year || prometió reunirse con alguien en un lugar al que nunca llega, año tras año
once left a person at the altar and never explained || dejó una vez a alguien plantado ante el altar y nunca dio explicaciones
loves somebody whose rank forbids a match, and hides it behind a stern manner || ama a alguien cuyo rango impide la unión, y lo oculta tras un gesto severo
kept a lock of hair and a ring from a stranger who passed through years ago || conserva un mechón y un anillo de un forastero que pasó hace años
is being courted by two people at once and has not told either about the other || tiene dos pretendientes a la vez y no ha dicho a ninguno nada del otro
has a lover in a neighbouring community and crosses the border on false errands || tiene un amante en una comunidad vecina y cruza la frontera con falsos pretextos
sends gifts anonymously to a person who once turned {him|her} away || envía regalos de forma anónima a una persona que una vez {lo|la} rechazó
pays for the upkeep of a place of rest that carries somebody else's name || paga el mantenimiento de un lugar de descanso que lleva el nombre de otro
has a private ritual that involves a cup, a candle and an empty chair || tiene un ritual privado con una copa, una vela y una silla vacía
gave away a treasured thing out of spite and has secretly tried to buy it back ever since || regaló por despecho un objeto muy querido y desde entonces intenta recomprarlo en secreto
cries in secret whenever a certain tune is played || llora a escondidas cada vez que suena cierta melodía
lies about where {he|she} spends every third evening || miente sobre dónde pasa una de cada tres tardes
has been seeing a person of an enemy group and says it is business || se ve con una persona del bando enemigo y dice que son negocios
pretends to dislike a person whom {he|she} actually admires || finge detestar a una persona a la que en realidad admira
rehearses a speech of apology every night for something that happened years ago || ensaya cada noche un discurso de disculpa por algo que ocurrió hace años
quarrelled with a lifelong friend over nothing, and both are too proud to speak || se enemistó con un amigo de toda la vida por una tontería, y ninguno de los dos da el primer paso por orgullo
has a private garden where nothing grows but weeds, and tends it every day || tiene un jardín privado donde solo crecen malas hierbas, y lo cuida cada día
has an admirer who is really a spy, and enjoys the attention || tiene un admirador que en realidad es un espía, y disfruta de la atención
makes a secret donation each month to somebody who has never asked for it || hace cada mes una donación secreta a alguien que nunca la ha pedido
broke somebody's heart long ago and has never learned if it mended || rompió el corazón de alguien hace mucho y nunca ha sabido si sanó
swore never to love again after a bad end, and is now breaking the vow || juró no volver a amar tras un mal final, y ahora rompe el juramento
visits the home of a former lover while the occupant is away, to feed the cat || visita la casa de un antiguo amor mientras el ocupante está fuera, para dar de comer al gato
keeps every love token ever given, however old, and burns one on each anniversary || guarda todo recuerdo de amor que le han dado, por viejo que sea, y quema uno cada aniversario
has been in love for years with somebody who will never look {his|her} way, and everybody but them knows || lleva años {enamorado|enamorada} de alguien que nunca {lo|la} mirará, y lo sabe todo el mundo menos esa persona
# a hidden past elsewhere (these carry the words that rule out old friends and kin)
was somebody else in another place, the chief of a small band of robbers that a few travellers would still know || fue otra persona en otro lugar, el cabecilla de una pequeña banda de bandoleros al que aún reconocerían algunos viajeros
was somebody else in another place, a priest who left the order the night before a great rite || fue otra persona en otro lugar, {un sacerdote|una sacerdotisa} que dejó la orden la víspera de un gran rito
was somebody else in another place, a champion of the ring whose name is still shouted there || fue otra persona en otro lugar, {un campeón|una campeona} de la arena cuyo nombre aún se grita allí
was somebody else in another place, a deserter from a famous company, and still bears the brand || fue otra persona en otro lugar, {un desertor|una desertora} de una compañía famosa, y aún lleva la marca
was somebody else in another place, a noble who gave up a title to escape a bad treaty || fue otra persona en otro lugar, {un noble|una noble} que renunció a un título para huir de un mal tratado
was somebody else in another place, a thief about whom songs are still sung over there || fue otra persona en otro lugar, {un ladrón|una ladrona} de quien aún se cantan canciones por allá
was somebody else in another place, a treasurer who vanished with the strongbox || fue otra persona en otro lugar, {un tesorero|una tesorera} que desapareció con el arca
was somebody else in another place, a healer who lost a patient of high rank and fled the blame || fue otra persona en otro lugar, {un curandero|una curandera} que perdió a un paciente de alto rango y huyó de la culpa
was somebody else in another place, a ship's captain who lost the vessel through one small mistake || fue otra persona en otro lugar, {un capitán|una capitana} que perdió el barco por un solo error pequeño
was somebody else in another place, a jester who angered somebody powerful || fue otra persona en otro lugar, {un bufón|una bufona} que enojó a alguien poderoso
was somebody else in another place, an apprentice of a magician, and took one spellbook as a parting gift || fue otra persona en otro lugar, {un aprendiz|una aprendiz} de mago, y se llevó un libro de conjuros como regalo de despedida
was somebody else in another place, the head of a smuggling ring that switched sides in time || fue otra persona en otro lugar, {el jefe|la jefa} de una red de contrabando que cambió de bando a tiempo
was somebody else in another place, an agent of a foreign court who withdrew from it without leave || fue otra persona en otro lugar, {un agente|una agente} de una corte extranjera que se retiró de ella sin permiso
was somebody else in another place, the claimant to a small realm whose rivals have long memories || fue otra persona en otro lugar, {un aspirante|una aspirante} a un reino pequeño cuyos rivales tienen buena memoria
was somebody else in another place, a member of a banned sect and still keeps its sign || fue otra persona en otro lugar, {un miembro|una integrante} de una secta prohibida, y aún conserva su emblema
was somebody else in another place, a celebrated duellist who swore off the blade after one bad morning || fue otra persona en otro lugar, {un duelista|una duelista} célebre que renegó de la espada tras una mala mañana
was somebody else in another place, a drover who sold a herd that was not {his|her} own and ran || fue otra persona en otro lugar, {un arriero|una arriera} que vendió un rebaño ajeno y huyó
was somebody else in another place, a leader of an uprising that failed, and the survivors are looking || fue otra persona en otro lugar, {un cabecilla|una cabecilla} de un levantamiento fallido, y los supervivientes {lo|la} buscan
was somebody else in another place, a respected judge who took a bribe once and fled || fue otra persona en otro lugar, {un juez|una jueza} respetado que aceptó un soborno una vez y huyó
was somebody else in another place, a mercenary who put down the blade for good and would rather not be found || fue otra persona en otro lugar, {un mercenario|una mercenaria} que dejó la espada para siempre y prefiere que no {lo|la} encuentren
was somebody else in another place, a minstrel with a golden voice, who lost it and the fame with it || fue otra persona en otro lugar, {un juglar|una juglaresa} de voz de oro que la perdió, y con ella la fama
was somebody else in another place, a tax collector hated enough to be hunted in the end || fue otra persona en otro lugar, {un recaudador|una recaudadora} de impuestos tan {odiado|odiada} que acabaron persiguiéndo{lo|la}
was somebody else in another place, a guard captain who left a gate open on purpose and has never said why || fue otra persona en otro lugar, {un capitán|una capitana} de guardia que dejó una puerta abierta a propósito y nunca ha dicho por qué
was somebody else in another place, a pilgrim who never reached the shrine and took the name of one who did || fue otra persona en otro lugar, {un peregrino|una peregrina} que nunca llegó al santuario y tomó el nombre de quien sí lo hizo
# things seen, done and left unsaid
saw who set the old fire and has told nobody, because the culprit later saved a life || vio quién provocó el viejo incendio y no se lo ha dicho a nadie, porque el culpable salvó una vida después
witnessed a theft by somebody respected and has told nobody, waiting for a better moment || presenció un robo de alguien respetado y no se lo ha dicho a nadie, esperando un momento mejor
set a fire by accident years ago, and a neighbour was blamed for it || provocó un incendio por accidente hace años, y se culpó a un vecino
let a prisoner escape and has told nobody, and the prisoner has since done well || dejó escapar a un preso y no se lo ha dicho a nadie, y el preso ha prosperado desde entonces
broke a valuable thing that belonged to a powerful person and hid the pieces || rompió un objeto valioso de una persona poderosa y escondió los pedazos
once gave false testimony and has told nobody that the accused was fined heavily for it || dio falso testimonio una vez y no ha dicho a nadie que por ello el acusado pagó una fuerte multa
tore down a boundary marker in anger and has regretted it ever since || derribó un mojón por ira y se ha arrepentido desde entonces
overheard a plot and did nothing, because the plotters were friends || oyó una conspiración y no hizo nada porque los conspiradores eran amigos
took credit for a deed that belonged to a stranger who has not yet returned || se atribuyó una hazaña que pertenecía a un forastero que aún no ha vuelto
knows where a cache of stolen goods lies and has told nobody, as it belongs to a friend || sabe dónde está un alijo de bienes robados y no se lo ha dicho a nadie, porque es de un amigo
dragged a hurt stranger to the road and left, afraid of being blamed || arrastró a un forastero herido hasta el camino y se marchó, por miedo a que {lo|la} culparan
carried a message that led to a bloodless coup, and has never been sure it was the right thing || llevó un mensaje que desencadenó un golpe sin sangre, y nunca ha estado {seguro|segura} de haber hecho bien
swore a binding oath with the wrong hand on purpose, so that it would not count || prestó un juramento solemne con la mano equivocada a propósito, para que no valiera
knows a way in through the rear of the treasury and has used it once || conoce una entrada por la parte trasera de la tesorería y la ha usado una vez
once told a lie so big that it became a local legend, and cannot take it back || contó una vez una mentira tan grande que se volvió leyenda del lugar, y no puede desmentirla
quietly returned something stolen by a friend, and the friend still thinks it was lost || devolvió en silencio algo que robó un amigo, y el amigo aún cree que se perdió
spoke up too late in a trial, and an innocent person paid for it || habló demasiado tarde en un juicio, y un inocente pagó por ello
lent a weapon to somebody who used it badly and has told nobody || prestó un arma a alguien que la usó mal y no se lo ha dicho a nadie
was the only witness to a duel and swore to say nothing about how it ended || fue el único testigo de un duelo y juró callar cómo terminó
plays host in secret to meetings of people who should not be meeting || ofrece su casa en secreto para reuniones de gente que no debería reunirse
gave shelter to a runaway for a season and the runaway left a debt unpaid || dio cobijo a un fugitivo una temporada, y el fugitivo se fue sin pagar lo que debía
knows the real reason why a famous quarrel began, and will not say || sabe el verdadero motivo por el que empezó una famosa disputa, y no lo dirá
took more than a fair share of the winter stores in a bad year, and those who went hungry have left || se quedó con más de lo justo de las reservas del invierno en un mal año, y quienes pasaron hambre se han marchado
left a post unguarded for a night and something was lost, but nobody noticed || dejó un puesto sin vigilar una noche y se perdió algo, pero nadie lo notó
has been watching a person who has no idea of it, out of a concern that is hard to name || vigila a una persona que no sospecha nada, por una preocupación difícil de nombrar
gave the wrong answer on purpose to spare a friend an unpleasant duty || dio la respuesta equivocada a propósito para ahorrar un deber desagradable a un amigo
stood by while a wrong was done, and has been making amends in small ways since || se quedó mirando mientras se cometía una injusticia, y desde entonces lo compensa con pequeños gestos
lost a game of chance and handed over something that was not {his|her} to give || perdió una partida de azar y entregó algo que no era suyo
# the unseen, the odd and the forbidden
has been summoning a small spirit for company, and it has begun to ask for things || invoca a un pequeño espíritu para hacerse compañía, y este ha empezado a pedir cosas
keeps a bone from a holy place that was never meant to leave it || guarda un hueso de un lugar sagrado que nunca debió salir de allí
sees things in the fire that come true, and has begun to avoid the hearth || ve en el fuego cosas que se cumplen, y ha empezado a evitar el hogar
carries a charm taken from a ruin, and the charm seems to be guiding {his|her} steps || lleva un amuleto sacado de una ruina, y el amuleto parece guiar sus pasos
bargained with something in the dark and promised it a favour || pactó con algo en la oscuridad y le prometió un favor
practises a banned rite in the cellar and says it is a bread oven || practica un rito prohibido en la bodega y dice que es un horno de pan
has been feeding a thing in the old well, and it grows || da de comer a algo del viejo pozo, y crece
secretly belongs to a circle of people who pray to a god no one else here knows || pertenece en secreto a un círculo de gente que reza a un dios que nadie más aquí conoce
dreams the news before it happens, and has stopped sharing the endings || sueña las noticias antes de que ocurran, y ha dejado de compartir los finales
cast a minor curse in anger and now cannot find a way to lift it || lanzó una maldición menor por ira y ahora no sabe cómo levantarla
has one night each year that {he|she} cannot account for, and wakes with mud on {his|her} boots || tiene una noche al año de la que no sabe dar cuenta, y se despierta con barro en las botas
paid a travelling wise woman for a charm that worked too well || pagó a una sabia ambulante por un amuleto que funcionó demasiado bien
hears a voice from the empty chair and answers it, and wonders if that is wise || oye una voz en la silla vacía y le contesta, y se pregunta si es prudente
keeps a small sealed jar that hums in the dark and has no idea what is in it || guarda un tarro sellado que zumba en la oscuridad y no sabe qué contiene
knows the true name of a spirit of the stream and uses it for small favours || sabe el verdadero nombre de un espíritu del arroyo y lo usa para pequeños favores
once broke a taboo of the old gods, and strange things have happened since || rompió una vez un tabú de los viejos dioses, y desde entonces han pasado cosas raras
has an unnatural gift with animals, and is afraid of what it might be || tiene un don antinatural con los animales, y teme lo que pueda ser
buries an offering at the roots of a tree each month, in return for something undefined || entierra una ofrenda en las raíces de un árbol cada mes, a cambio de algo indefinido
stole a candle from a shrine and burned it for a wish that was granted || robó una vela de un santuario y la quemó para pedir un deseo que se cumplió
reads the shapes in spilled ale and is right too often || interpreta las formas de la cerveza derramada y acierta demasiado a menudo
is followed by a shadow with no owner that visits at the same hour each night || {lo|la} persigue una sombra sin dueño que {lo|la} visita a la misma hora cada noche
keeps the bones of a small beast under the bed, for luck, and does not remember why || guarda los huesos de una bestia pequeña bajo la cama, por suerte, y no recuerda por qué
swears there is a door in the cellar wall that was not there last year || jura que hay una puerta en la pared de la bodega que el año pasado no estaba
# loyalties, politics and the quiet work of power
passes what is said in closed meetings to a rival faction in return for small favours || pasa lo que se dice en las reuniones cerradas a una facción rival a cambio de pequeños favores
has been promised an office by two opposed groups, and has accepted both || ha recibido la promesa de un cargo de dos grupos opuestos, y ha aceptado los dos
quietly opposes a popular plan that {he|she} publicly supports || se opone en silencio a un plan popular que apoya en público
is compiling a long account of a scandal, to be released only if {he|she} is ever threatened || reúne un largo informe sobre un escándalo, para soltarlo solo si alguna vez {lo|la} amenazan
owes {his|her} position to a bribe that has never been mentioned since || debe su puesto a un soborno que nunca se ha vuelto a mencionar
is the anonymous author of a satire that the whole community quotes || es {el autor anónimo|la autora anónima} de una sátira que toda la comunidad cita
keeps a list of everybody who has ever insulted {him|her}, and is patient || guarda una lista de todos los que alguna vez {lo|la} han insultado, y es paciente
is a loyal agent of a power that nobody here knows has any interest in these parts || es agente leal de un poder del que nadie aquí sabe que tenga interés en estas tierras
has taken a vow of silence about a matter that others would pay to hear || ha hecho voto de silencio sobre un asunto que otros pagarían por oír
is on good terms with the enemies of a patron, in case the patron falls || mantiene buenas relaciones con los enemigos de su protector, por si este cae
sells the votes of a handful of people who think they are voting freely || vende los votos de un puñado de personas que creen votar con libertad
would give up the cause tomorrow for a fair offer, and has said so only to a mirror || abandonaría la causa mañana por una oferta justa, y solo se lo ha dicho al espejo
bribes the person who inspects the work, and so does everybody else in the trade || soborna a quien inspecciona el trabajo, y lo mismo hace todo el gremio
makes sure that the same three rivals are never at the same table || procura que los mismos tres rivales no coincidan nunca en una misma mesa
has persuaded a stranger to stand for an office, so as to control it || ha convencido a un forastero de que se presente a un cargo, para controlarlo
is protected by a friend in high places who owes {him|her} one old favour || está {protegido|protegida} por un amigo en las alturas que le debe un viejo favor
fears the arrival of a particular visitor, whose report could end a career || teme la llegada de cierto visitante, cuyo informe podría acabar con una carrera
rewrote the story of a famous victory so that {he|she} appears in it || reescribió la historia de una famosa victoria para aparecer en ella
tipped off a rival before a raid, and the rival never returned the courtesy || avisó a un rival antes de una redada, y el rival nunca devolvió el gesto
is secretly funding the opposition to a plan that {he|she} publicly designed || financia en secreto a la oposición a un plan que diseñó en público
chose the wrong side in a feud long ago and has been quietly switching since || eligió el bando equivocado en una vieja enemistad y desde entonces cambia de lado discretamente
has a private understanding with the people across the border that is not quite treason || tiene un entendimiento privado con la gente del otro lado de la frontera que no llega a ser traición
keeps a second, truer record of what was decided in a closed meeting || guarda una segunda constancia, más fiel, de lo decidido en una reunión cerrada
# health and the body (these carry the words that keep their owner out of a love bond)
is carrying an illness that the healers cannot name, and hides the first signs || arrastra una enfermedad que los curanderos no saben nombrar, y oculta los primeros síntomas
hides an illness behind a cheerful face, and a single person has begun to suspect it || oculta una enfermedad tras un gesto alegre, y una sola persona ha empezado a sospecharlo
has an illness that comes and goes with the moon, and plans every month around it || tiene una enfermedad que viene y va con la luna, y planea cada mes en torno a ella
has been told by a healer to rest or face a long illness, and keeps working || un curandero le ha dicho que descanse o caerá en una larga enfermedad, y sigue trabajando
suffers from an illness that makes the hands shake, and holds a cup only with great care || sufre una enfermedad que le hace temblar las manos, y solo sostiene una copa con mucho cuidado
pays a healer in secret for a medicine against an illness the whole street would pity || paga en secreto a un curandero por una medicina contra una enfermedad que toda la calle compadecería
has a withered hand under the glove, and a story about how it happened that is not true || tiene una mano marchita bajo el guante, y una historia sobre cómo ocurrió que no es cierta
is blind in one eye and has learned to hide it by turning the head at the right moment || está {ciego|ciega} de un ojo y ha aprendido a disimularlo girando la cabeza en el momento justo
cannot smell or taste anything, and compensates by watching what others like || no huele ni saborea nada, y lo compensa observando qué les gusta a los demás
sleepwalks and wakes in strange places, so locks the door from outside before bed || es {sonámbulo|sonámbula} y se despierta en sitios raros, y por eso se encierra por fuera antes de acostarse
has lost two fingers to a trap and says it was a duel || perdió dos dedos en una trampa y dice que fue en un duelo
cannot swim and invents reasons to avoid the water, the pond and the wash-tub || no sabe nadar e inventa excusas para evitar el agua, el estanque y la tina
has a scar that glows faintly at night, and wears a high collar to hide it || tiene una cicatriz que brilla tenuemente de noche, y lleva el cuello alto para ocultarla
has the shakes every morning until the first cup, and tells nobody || le tiemblan las manos cada mañana hasta la primera copa, y no se lo dice a nadie
is going bald and covers it with a wig that no one is supposed to see || se está quedando {calvo|calva} y lo cubre con una peluca que nadie debe ver
cannot read the faces of others and works out each expression by rule || no sabe leer las caras de los demás y deduce cada expresión por reglas
has a heart that sometimes skips, and fears a fall would be the end of it || tiene un corazón que a veces se salta un latido, y teme que una caída acabe con él
is prone to a sudden weakness of the legs and has a hidden stool in every room || padece una debilidad repentina de las piernas y tiene un taburete escondido en cada habitación
has been told that the illness of the lungs will progress, and has not told anyone || le han dicho que la enfermedad de los pulmones avanzará, y no se lo ha contado a nadie
has not slept properly in a year, and writes down the dreams that come instead || lleva un año sin dormir bien, y apunta los sueños que vienen en su lugar
has a limp that comes and goes, depending on what {he|she} wants to avoid || cojea a ratos, según lo que quiera evitar
# habits, vices and shame
drinks alone every night from a flask that nobody has ever seen || bebe a solas cada noche de un frasco que nadie ha visto nunca
is secretly addicted to a bitter herb that makes the heart race || es {adicto|adicta} en secreto a una hierba amarga que acelera el corazón
cannot resist a wager and has bet more than once on the outcome of a horse race that was fixed || no puede resistirse a una apuesta y ha jugado más de una vez al resultado de una carrera amañada
eats sweets in secret, a whole box at a time, and denies a sweet tooth || come dulces a escondidas, una caja entera cada vez, y niega tener el diente dulce
is a coward in the dark and sleeps with a candle burning behind the bed || es cobarde en la oscuridad y duerme con una vela encendida detrás de la cama
hides a collection of stolen spoons from every house {he|she} has visited || oculta una colección de cucharas robadas en todas las casas que ha visitado
cheats at cards only when losing, and always loses || hace trampas a las cartas solo cuando pierde, y siempre pierde
lies about {his|her} age with such skill that nobody has ever caught on || miente sobre su edad con tanta destreza que nadie se ha dado cuenta
swears at the sky in an empty field, once a week, to get it out || maldice al cielo en un campo vacío una vez a la semana, para sacárselo de dentro
is terrified of crowds and takes the long way to avoid them || tiene pánico a las multitudes y da un rodeo para evitarlas
spends evenings in a place nobody would expect, and wears a hood there || pasa las tardes en un sitio que nadie imaginaría, y allí lleva capucha
buys things on credit that {he|she} does not need, and hides them || compra a crédito cosas que no necesita y las esconde
is prone to long, bitter silences after wine and pays for them in apologies || es {dado|dada} a largos silencios amargos tras el vino y los paga con disculpas
has stolen small things all {his|her} life, none of them valuable, none of them returned || ha robado cosas pequeñas toda la vida, ninguna de valor, ninguna devuelta
secretly despises something that everyone assumes {he|she} loves || desprecia en secreto algo que todos suponen que ama
takes credit for the work of a quiet assistant, who has not yet complained || se atribuye el trabajo de un ayudante callado, que aún no se ha quejado
has never actually learned to ride and borrows horses only to lead them || nunca ha aprendido a montar y solo pide caballos prestados para llevarlos del ramal
believes {himself|herself} to be a better singer than anyone says and has paid people to agree || se cree mejor cantante de lo que dicen y ha pagado a gente para que le dé la razón
cheats at a game of skill played for a small prize each year, and wins || hace trampas en un juego de habilidad que se disputa cada año por un premio pequeño, y gana
wears a false moustache whenever {he|she} goes to a certain street || se pone un bigote postizo cada vez que va a cierta calle
laughs too loudly at jokes {he|she} does not understand, and has done so for years || se ríe demasiado fuerte de chistes que no entiende, y lleva años haciéndolo
takes a piece of every meal home in a pocket, in case the hunger returns || se lleva a casa un trozo de cada comida en el bolsillo, por si vuelve el hambre
dreads a certain old song and leaves any room where it begins || teme una vieja canción y sale de cualquier sala donde empieza
has a nasty habit of reading over shoulders and mentioning it later || tiene la mala costumbre de leer por encima del hombro y mencionarlo después
cannot keep a promise to a certain person and keeps making it anyway || no sabe cumplir una promesa a cierta persona y sigue haciéndola igualmente
invented a heroic story about {himself|herself} that has grown with every telling || inventó una historia heroica sobre sí que ha ido creciendo con cada relato
has bribed a stranger to stand in as a respectable witness at feasts || ha sobornado a un desconocido para que haga de testigo respetable en las fiestas
has been quietly teaching {himself|herself} to dance, and fears being seen || aprende a bailar en secreto, y teme que {lo|la} vean
keeps a hidden room for being very untidy in || tiene una habitación oculta para dar rienda suelta al desorden
loses a coin on purpose each day to a beggar who does not know it was no accident || pierde una moneda a propósito cada día para un mendigo que no sabe que no fue casualidad
# kindness that is hidden
leaves food on the doorstep of a person who is too proud to ask for it || deja comida en el umbral de una persona demasiado orgullosa para pedirla
pays the rent of a person who thinks the landlord has forgotten it || paga el alquiler de una persona que cree que el casero se ha olvidado
takes in strays of every kind in an outhouse and has told nobody || acoge en un cobertizo a todo tipo de animales perdidos y no se lo ha dicho a nadie
helps a person on the run to get a new start, and gets a share of nothing || ayuda a una persona que huye a empezar de nuevo, y no se queda con nada
keeps a room ready at all times for whoever turns up with nowhere to go || tiene siempre lista una habitación para quien llegue sin sitio adonde ir
covers the shortfall of a friend's business every month with a story of lucky sales || cubre cada mes el déficit del negocio de un amigo con la historia de unas ventas afortunadas
teaches a skill to a person who is barred from learning it || enseña un oficio a una persona a la que se prohíbe aprenderlo
gives most of {his|her} wage to a cause that is mocked in public || entrega casi todo su sueldo a una causa de la que en público se burla
secretly mended the roof of a person who is not on speaking terms with {him|her} || arregló en secreto el tejado de una persona que no le dirige la palabra
has been sending a cart of firewood to a house every winter, with no word of who sends it || envía cada invierno un carro de leña a una casa, sin decir quién lo manda
once refused a reward and then regretted it, but would do the same again || rechazó una vez una recompensa y se arrepintió, pero volvería a hacerlo
does an unpaid job in the dark hours and wants no thanks || hace un trabajo sin paga en las horas oscuras y no quiere agradecimientos
sold a prized possession to save a stranger from ruin, and said it was lost || vendió una posesión querida para salvar de la ruina a un desconocido, y dijo que la había perdido
is the unseen hand behind a neighbour's good luck || es la mano invisible tras la buena suerte de un vecino
shields a quarrelsome person from the consequences of a quarrel, and is mocked for it || protege a una persona pendenciera de las consecuencias de sus riñas, y se burlan de ello
brings medicine to a house that has refused help, and leaves before it is opened || lleva medicinas a una casa que rechazó la ayuda, y se va antes de que abran
gives a share of every fish, loaf or bolt of cloth to the first person who asks || da una parte de cada pescado, hogaza o pieza de tela a la primera persona que se la pide
takes the blame for small damages that a hungry apprentice caused || carga con la culpa de pequeños desperfectos que causó un aprendiz hambriento
sings every night under the window of a person who cannot sleep || canta cada noche bajo la ventana de una persona que no puede dormir
keeps to {himself|herself} the name of a thief, because the thief stole to eat || se guarda el nombre de un ladrón, porque robó para comer
keeps a promise made to a stranger by sending coins to a place far away every month || cumple una promesa hecha a un desconocido mandando monedas cada mes a un lugar lejano
# things, places and knowledge
has a hidden room behind a shelf with a bed, a lamp and a stack of other people's belongings || tiene una habitación oculta tras una estantería con una cama, una lámpara y un montón de pertenencias ajenas
keeps the only copy of a key that opens something very important and has never tried it || conserva la única copia de una llave que abre algo muy importante y nunca la ha probado
knows the way through an old tunnel and has used it to avoid a creditor || conoce el paso por un viejo túnel y lo ha usado para esquivar a un acreedor
has a trunk that nobody may see, and it is heavier than any trunk should be || tiene un baúl que nadie puede ver, y pesa más de lo que debería un baúl
holds the other half of a broken token, and the other half has not yet turned up || guarda la otra mitad de una ficha partida, y la otra mitad aún no ha aparecido
knows where a battle was lost, and what was buried there, and has not told anyone || sabe dónde se perdió una batalla, y qué se enterró allí, y no se lo ha contado a nadie
owns a sword of great price that has never left its wrappings || posee una espada de gran precio que nunca ha salido de su envoltorio
has the only complete record of a vanished custom and is slowly forgetting it || tiene la única versión completa de una costumbre desaparecida y la va olvidando poco a poco
shelters a stolen relic in a place nobody would think to look: the bread oven || oculta una reliquia robada donde nadie pensaría buscar: el horno del pan
knows the recipe for a dye, a poison or a bread — and which of the three is a secret || sabe la receta de un tinte, un veneno o un pan, y cuál de los tres es secreto
has a stash of banned goods in the false floor of a cart || tiene un alijo de mercancías prohibidas en el doble suelo de un carro
possesses a seal that does not belong to {him|her} and has used it only once || posee un sello que no es suyo y lo ha usado solo una vez
keeps a fine suit of clothes locked away for a day that has not come and may never || guarda un traje elegante bajo llave para un día que no ha llegado y quizá no llegue nunca
has been digging, a little each night, under the floor of the house, and does not know why || cava un poco cada noche bajo el suelo de la casa, y no sabe por qué
found a purse of foreign coins and has been trying to spend them one at a time || encontró una bolsa de monedas extranjeras y trata de gastarlas de una en una
knows the true value of a painting that hangs on a wall nobody looks at || sabe el verdadero valor de un cuadro que cuelga de una pared que nadie mira
holds the deed to a place that nobody thinks exists any more || tiene la escritura de un lugar que nadie cree que exista ya
knows a song that only three people were ever taught, and two of them are gone || sabe una canción que solo se enseñó a tres personas, y dos ya no están
has seen the inside of a locked vault and was sworn to forget it || ha visto el interior de una cámara cerrada y juró olvidarlo
keeps a hawk that is not {his|her} own in a hidden loft and feeds it daily || tiene un halcón ajeno escondido en un desván y lo alimenta a diario
owns the only good copy of a map that three people have paid for || posee la única copia buena de un mapa por el que han pagado tres personas
knows of a flaw in a bridge that many cross every day, and fears to say so || sabe de un fallo en un puente que mucha gente cruza cada día, y teme decirlo
has made a perfect copy of a famous treasure and does not know which one is on display || hizo una copia perfecta de un famoso tesoro y no sabe cuál de las dos está expuesta
has a tame crow that steals small things and brings them back || tiene un cuervo amaestrado que roba cosas pequeñas y las trae de vuelta
sleeps with a certain stone under the pillow and believes it keeps something away || duerme con cierta piedra bajo la almohada y cree que mantiene algo a raya
holds a tool that can open any lock in the place, and should have been destroyed || tiene una herramienta que abre cualquier cerradura de aquí, y debió ser destruida
has collected a hundred sealed bottles with messages and answers none || ha reunido cien botellas selladas con mensajes y no contesta ninguno
keeps a lamp in the window every night for a ship that is never going to come || mantiene una lámpara en la ventana cada noche para un barco que no va a llegar
# the trade, the shop and the work
passes off the work of a master who left the trade as {his|her} own || hace pasar por propia la obra de un maestro que dejó el oficio
copies the work of a famous maker and signs it, and has started to believe it || copia la obra de un artesano famoso y la firma, y ha empezado a creérselo
is far worse at the trade than the reputation says, and relies on a gifted helper || es mucho peor en el oficio de lo que dice su fama, y depende de un ayudante dotado
uses poor stuff and hides it under a very good finish || usa material malo y lo disimula con un acabado excelente
has a recipe handed down by a rival, and has never admitted it || tiene una receta heredada de un rival, y nunca lo ha admitido
works in the dark because the eyes are failing, and nobody has noticed || trabaja a oscuras porque la vista le falla, y nadie lo ha notado
has taken on a piece of work far beyond {his|her} skill and is secretly learning as {he|she} goes || ha aceptado una obra muy por encima de su habilidad y la aprende en secreto sobre la marcha
was dismissed from a great house for a reason that was never told || fue {despedido|despedida} de una gran casa por un motivo que nunca se contó
has been poaching the best workers of a rival by night || se lleva de noche a los mejores trabajadores de un rival
took another's tools by mistake and has kept them out of embarrassment || se llevó por error las herramientas de otro y se las ha quedado por vergüenza
keeps a shelf of broken things, each of which is somebody's treasure, to be repaired in secret || guarda un estante de cosas rotas, cada una el tesoro de alguien, para arreglarlas en secreto
has been shipping bad goods and blames the carriers, who are innocent || ha enviado mercancías defectuosas y culpa a los transportistas, que son inocentes
hides how little the business actually earns behind a generous show || oculta lo poco que gana en realidad el negocio tras una apariencia generosa
has outbid a rival for supplies by lying about a pending order || se adelantó a un rival en la compra de suministros mintiendo sobre un pedido pendiente
conceals the fact that the best product is made by somebody else entirely || oculta que el mejor producto lo fabrica otra persona
has stopped caring about the work and goes through the motions, afraid to admit it || ya no le importa el trabajo y cumple por inercia, sin atreverse a admitirlo
has nobody to leave the trade to, and has told a lie about a promised successor || no tiene a quién dejar el oficio, y ha contado una mentira sobre un sucesor prometido
sold a charm as a tool and a tool as a charm, and both were fine || vendió un amuleto como herramienta y una herramienta como amuleto, y ambos fueron aceptados
is secretly in debt to the very customer who believes the debt runs the other way || debe en secreto dinero al mismo cliente que cree que la deuda va en sentido contrario
uses a trick of the trade that is forbidden by every guild, and is envied for the results || usa un truco del oficio prohibido por todos los gremios, y por sus resultados lo envidian
# other people, and who else is involved
is blackmailed by somebody who is blackmailed by someone else, in a ring of three || es {chantajeado|chantajeada} por alguien que a su vez es chantajeado por otro, en un círculo de tres
shares a secret with a rival, and neither dares to be the first to reveal it || comparte un secreto con un rival, y ninguno de los dos se atreve a revelarlo primero
is watched by an informer who is also {his|her} best customer || es {vigilado|vigilada} por un informante que además es su mejor cliente
has two close allies who despise each other and does not let either know || tiene dos aliados cercanos que se desprecian y no deja que ninguno lo sepa
is the unnamed patron of a thief, who steals only from those {he|she} dislikes || es el protector anónimo de un ladrón que roba solo a quienes {él|ella} detesta
is owed a very old favour by somebody who is now in power and would prefer to forget || tiene a su favor un favor antiguo de alguien que ahora está en el poder y preferiría olvidarlo
confided in a stranger on a long road, and the stranger turned up here, smiling || se confió a un desconocido en un largo camino, y el desconocido ha aparecido aquí, sonriente
once intervened in a quarrel and was thanked by the wrong side || intervino una vez en una disputa y le dio las gracias el bando equivocado
has hidden an unfinished quarrel with a neighbour behind years of formal politeness || oculta una disputa sin resolver con un vecino tras años de cortesía formal
is a go-between for two people who would never meet in public || hace de {intermediario|intermediaria} entre dos personas que nunca se verían en público
pretends not to know a person whom {he|she} meets by arrangement every week || finge no conocer a una persona con la que queda cada semana
let a friend think the friend was to blame for a loss that {he|she} in fact caused || dejó que un amigo creyera ser el culpable de una pérdida que provocó {él|ella}
has promised the same favour to two people who will soon compete for it || ha prometido el mismo favor a dos personas que pronto lo disputarán
is the only person to have seen a feared stranger's face, and has been sworn to silence || es la única persona que ha visto la cara de un temido forastero, y se le ha jurado silencio
has overheard something about the person {he|she} reveres most, and wishes {he|she} had not || oyó algo sobre la persona que más venera, y desearía no haberlo oído
treats a bitter enemy with great warmth because the enemy knows an old secret || trata con gran calidez a un enemigo amargo porque este conoce un viejo secreto
shows a friendly face to those who would be hurt to know what {he|she} says behind their backs || muestra buena cara a quienes sufrirían si supieran lo que dice a sus espaldas
has an acquaintance in an enemy camp who sends news in the lining of a hat || tiene un conocido en el campo enemigo que manda noticias en el forro de un sombrero
knows somebody's real feelings about a public vow, and says nothing, to keep the peace || conoce los verdaderos sentimientos de alguien sobre un juramento público, y calla para mantener la paz
has been giving poor advice to a rival on purpose, for years, and it has been taken || lleva años dando malos consejos a un rival a propósito, y este los sigue
# journeys, strangers and the road
carries a sealed message for a person who is not here, and has been told not to ask || lleva un mensaje sellado para una persona que no está, y se le ha dicho que no pregunte
brought something dangerous across the border once, and does not know who was waiting for it || trajo cruzando la frontera algo peligroso, y no sabe quién lo esperaba
guides travellers by a route that avoids a certain place, and will not say why || guía a los viajeros por una ruta que evita cierto lugar, y no dice por qué
met a stranger on the road who gave {him|her} a task, and the task is not done || se cruzó en el camino con un forastero que le encargó una tarea, y la tarea no está hecha
has been hiding a runaway in a cart of grain for a month || lleva un mes escondiendo a un fugitivo en un carro de grano
follows a person who left in the night and sends news to somebody else || sigue a una persona que se fue de noche y envía noticias a otro
keeps a room for a visitor who has promised to come back and has not || guarda una habitación para un visitante que prometió volver y no ha vuelto
learned from a dying stranger where a fortune lies, and has not looked for it || supo por un forastero moribundo dónde hay una fortuna, y no la ha buscado
shares a hiding place with a stranger who does not know the other's name || comparte un escondite con un desconocido que ignora el nombre del otro
gave a false direction to a pursuer, and hopes the pursued has got far enough || dio una indicación falsa a un perseguidor, y espera que el perseguido haya llegado lo bastante lejos
"""

RULER = """
has never been told the full truth about how the office was won, and suspects it was bought || nunca ha sabido toda la verdad sobre cómo se ganó el cargo, y sospecha que se compró
rules by the advice of a stranger whom nobody else has seen || gobierna siguiendo el consejo de un desconocido al que nadie más ha visto
has quietly sold a minor right of the community to a foreign buyer, and the buyer is coming || ha vendido en silencio un derecho menor de la comunidad a un comprador extranjero, y este está por llegar
quietly sets aside a small part of the common funds for an emergency that may be imaginary || aparta en silencio una pequeña parte de los fondos comunes para una emergencia que quizá sea imaginaria
has made a promise to an enemy that contradicts every public promise || ha hecho una promesa a un enemigo que contradice todas las promesas públicas
was chosen as a compromise, and the two sides that chose {him|her} each believe the other will be dropped || fue {elegido|elegida} como solución intermedia, y los dos bandos que {lo|la} eligieron creen que el otro será descartado
hates the post, and is waiting for a decent excuse to leave it || odia el puesto y espera una excusa decente para dejarlo
has a double who steps in at certain events, and nobody knows || tiene un doble que ocupa su lugar en ciertos actos, y nadie lo sabe
is a very bad judge of character and relies on a servant who is a very good one || juzga muy mal a las personas y se apoya en un sirviente que las juzga muy bien
is behind a rumour that has since got out of hand || está detrás de un rumor que desde entonces se le ha ido de las manos
has a private treaty with a nearby power, to be revealed only if things get bad || tiene un tratado privado con un poder cercano, que solo se revelará si las cosas se ponen mal
once overruled the circle of advisers in secret and the result was a success, which spoiled {him|her} || anuló una vez en secreto al círculo de asesores y el resultado fue un éxito, lo que {lo|la} malcrió
has lost the confidence of the people who matter and has not yet noticed || ha perdido la confianza de quienes importan y aún no se ha dado cuenta
has taken credit for the work of a rival who is now being blamed for failing || se ha atribuido el trabajo de un rival al que ahora se culpa de fracasar
has been receiving threats for months and says nothing, so as not to look weak || recibe amenazas desde hace meses y no dice nada para no parecer débil
cannot ride, swim or fight, and has avoided every situation that required it || no sabe montar, nadar ni pelear, y ha evitado toda situación que lo exigiera
is far less well off than {he|she} lets it be known, and the treasury is hollow || tiene muchos menos recursos de los que deja ver, y la tesorería está vacía
dismissed a popular officer for reasons that only a private grudge explains || destituyó a un oficial querido por razones que solo explica un rencor privado
keeps a holy relic that is actually a fake, and has known it from the start || guarda una reliquia sagrada que en realidad es falsa, y lo sabe desde el principio
has appointed a favourite to a position on a bribe, and the favourite is incompetent || ha nombrado a un favorito para un puesto a cambio de un soborno, y el favorito es incompetente
intends to hand the office to somebody unpopular and is waiting for the right moment || piensa entregar el cargo a alguien impopular y espera el momento oportuno
"""

GUARD = """
once let a thief go for the price of a good meal and has seen the thief since || soltó una vez a un ladrón por el precio de una buena comida y lo ha vuelto a ver desde entonces
has been accepting small payments from a smuggler to patrol somewhere else || acepta pequeños pagos de un contrabandista para patrullar en otro sitio
knows who robbed the strongroom, and the thief is the one who gave the alarm || sabe quién robó la cámara fuerte, y el ladrón es quien dio la alarma
is afraid of heights and has always asked for the lower post on the watch || tiene vértigo y siempre ha pedido el puesto de abajo en la guardia
gave false evidence once, for the sake of the greater good, and has not forgiven {himself|herself} || dio una prueba falsa una vez, por un bien mayor, y no se lo ha perdonado
beat a prisoner in anger once and made it right by paying the healer || golpeó a un preso con ira una vez y lo compensó pagando al curandero
is on friendly terms with the leader of the local thieves, and calls it intelligence || mantiene buenas relaciones con el jefe de los ladrones del lugar, y lo llama información
has a sworn enemy among the other guards, and both put on a show of friendship || tiene un enemigo jurado entre los demás guardias, y los dos fingen amistad
lost the keys to the lockup for a day and found them in time || perdió las llaves del calabozo un día y las encontró a tiempo
has been taking bribes to warn some of the people who are about to be searched || cobra sobornos para avisar a algunos de los que van a ser registrados
let a minor offender go and told a lie in the report, and the lie has grown || soltó a un delincuente menor y mintió en el informe, y la mentira ha crecido
is secretly hoping to leave the service and has been practising another trade by night || espera en secreto dejar el servicio y practica otro oficio por las noches
is no longer sure whether the law {he|she} serves is just, and does not say so || ya no está {seguro|segura} de que la ley a la que sirve sea justa, y no lo dice
once chased the wrong person and still wonders what became of the right one || persiguió una vez a la persona equivocada y aún se pregunta qué fue de la acertada
has an informer in the circle around the ruler, who is also on the payroll of somebody else || tiene un informante en el círculo del gobernante, que además cobra de otra persona
keeps the real file on an old case at home, because the official one was altered || guarda en casa el verdadero expediente de un caso antiguo, porque el oficial fue alterado
acts fiercer than {he|she} is, and has never struck anyone || aparenta más ferocidad de la que tiene y nunca ha golpeado a nadie
has set a trap for a friend, on orders, and hates the memory of it || tendió una trampa a un amigo, por orden superior, y odia recordarlo
turned a blind eye to a feud that has since turned violent, and fears the blame || hizo la vista gorda ante una enemistad que desde entonces se ha vuelto violenta, y teme que {lo|la} culpen
is the one who secretly lets certain people into the watch house at night || es quien deja entrar en secreto a ciertas personas en el puesto de guardia de noche
has a debt to a gambler who wants a small favour in return || tiene una deuda con un jugador que quiere un pequeño favor a cambio
"""

PRIEST = """
has lost the sense of any presence in the sanctuary, and goes on as before || ha perdido la sensación de cualquier presencia en el santuario, y sigue como antes
has been collecting offerings for a cause that does not exist || recoge ofrendas para una causa que no existe
pays a stranger to appear at the rites and weep, so that the faithful will follow || paga a un desconocido para que aparezca en los ritos y llore, para que los fieles lo imiten
has told the faithful a miracle took place that {he|she} in fact arranged || ha dicho a los fieles que ocurrió un milagro que en realidad organizó {él|ella}
dislikes the god {he|she} serves, and feels a little guilty about it || le disgusta el dios al que sirve, y se siente algo culpable
once absolved somebody of a wrong that was never confessed, and regrets it || absolvió una vez a alguien de una falta que nunca se confesó, y se arrepiente
has a flock that is divided in two and tells each half the other is wrong || tiene una congregación dividida en dos y dice a cada mitad que la otra se equivoca
keeps an old, forbidden version of the rite and performs it when alone || guarda una versión antigua y prohibida del rito y la celebra a solas
once sold a blessing for a price and has been paying it back in kind ever since || vendió una vez una bendición por un precio y desde entonces lo devuelve en especie
was refused by an order of {his|her} own faith and joined another without telling || fue {rechazado|rechazada} por una orden de su propia fe y entró en otra sin decirlo
tends a second shrine, hidden in a wood, to a god that the first would call false || cuida un segundo santuario, escondido en un bosque, de un dios que el primero llamaría falso
gave a sacred vessel as pledge for a loan, and hopes the pledge will not be called || entregó un vaso sagrado en prenda por un préstamo, y espera que no reclamen la prenda
has a gift of healing that is not officially allowed, and uses it in the night || tiene un don curativo que no está permitido oficialmente, y lo usa de noche
kept a donation meant for the poor to repair the roof, and does not say so || se quedó una donación destinada a los pobres para reparar el tejado, y no lo dice
is much less devout than {his|her} reputation says, and works harder to make up for it || es mucho menos {devoto|devota} de lo que dice su fama, y trabaja más para compensarlo
cannot sing a single note and mouths the hymns, which nobody has noticed || no sabe cantar ni una nota y solo mueve los labios en los himnos, y nadie lo ha notado
keeps a private shrine to a person who has not been declared holy by anyone else || tiene un altar privado a una persona a la que nadie más ha declarado santa
believes in a different god from the one on the altar, and is not alone in it || cree en un dios distinto del que está en el altar, y no es la única persona
has been giving shelter to a person whom the rite condemns || da cobijo a una persona a la que el rito condena
secretly dislikes the festival that everyone loves, and attends it with a smile || detesta en secreto la fiesta que todos adoran, y asiste con una sonrisa
has a sacred object in the keeping of a friend, who has misplaced it || tiene un objeto sagrado en manos de un amigo, que lo ha extraviado
"""

TRADER = """
waters the wine and tells the customers it is the strong kind || añade agua al vino y dice a los clientes que es del fuerte
keeps a second set of weights for people who never check || tiene un segundo juego de pesas para quien nunca comprueba
sells goods that fell off a cart, and knows exactly which cart || vende mercancía caída de un carro, y sabe exactamente de cuál
has been running a lottery on the side, with a prize that does not exist || organiza una lotería por su cuenta, con un premio que no existe
has a cellar that connects to the cellar of a neighbour's shop, and uses it to borrow stock || tiene una bodega que comunica con la del negocio de un vecino, y la usa para tomar prestadas existencias
has bought up the debts of the customers who owe {him|her} for goods, to keep them close || ha comprado las deudas de los clientes que le deben por la mercancía, para tenerlos cerca
sells to a particular customer at a price that does not even cover the cost, for reasons {he|she} will not say || vende a cierto cliente a un precio que no cubre ni el coste, por razones que no dice
is the only one who knows that a very popular product is made in a very dirty way || es {el único|la única} que sabe que un producto muy popular se hace de modo muy sucio
buys stolen goods and sells them to the victim's neighbour || compra bienes robados y los vende al vecino de la víctima
once sold a counterfeit that was so good it became the standard || vendió una vez una falsificación tan buena que se convirtió en el modelo
has been quietly dropping prices to ruin a competitor, financed by an unknown backer || baja los precios en silencio para arruinar a un competidor, financiado por un socio desconocido
keeps the best stock back for a favoured buyer who has not shown up for years || reserva lo mejor del género para un comprador favorito que lleva años sin aparecer
runs a hidden sale from the back room on the nights of the full moon || monta una venta clandestina en la trastienda las noches de luna llena
has an agreement with the local guards: a free meal for a blind eye || tiene un trato con la guardia: una comida gratis a cambio de hacer la vista gorda
is the secret owner of a rival business and plays the two against each other || es {dueño|dueña} secreto de un negocio rival y enfrenta a los dos entre sí
sells a "lucky" item from the same box at triple the price, and has done for years || vende un objeto «de la suerte» sacado de la misma caja al triple de su precio, y lleva años haciéndolo
tells every customer the item came from far away, and it all comes from the next street || cuenta a cada cliente que la mercancía viene de lejos, y todo procede de la calle de al lado
has bought up the debts of a rival's customers and keeps collecting one that was already paid || ha comprado las deudas de los clientes de un rival y sigue cobrando una que ya estaba pagada
has found a way to sell the same barrel to two different buyers, and neither knows || ha encontrado cómo vender el mismo barril a dos compradores distintos, y ninguno lo sabe
buys back items at a fraction of the price from people in need, and sells them at a profit || recompra objetos por una fracción del precio a quien lo necesita y los vende con beneficio
has been teaching a talented apprentice the trade, and secretly planning to sell it all behind the apprentice's back || enseña el oficio a un aprendiz con talento y planea en secreto vender todo a espaldas del aprendiz
"""

HEALER = """
knows that the remedy sold as a miracle cure is only a pinch of salt in water || sabe que el remedio que se vende como milagroso es solo una pizca de sal en agua
hid the first cases of an illness to keep the community from panicking, and it spread || ocultó los primeros casos de una enfermedad para que la comunidad no entrara en pánico, y se extendió
once gave the wrong dose and the patient recovered, and has been giving it ever since || dio una vez una dosis equivocada y el paciente se curó, y desde entonces la sigue dando
is treating a person in secret who should have been reported to the authorities || trata en secreto a una persona a la que debió denunciar a las autoridades
has a store of dangerous herbs that could harm many, and the store is not locked || tiene una reserva de hierbas peligrosas que podría dañar a muchos, y la reserva no está bajo llave
gives sugar pills to those who only need to be believed || da píldoras de azúcar a quienes solo necesitan que se les crea
cannot stand the sight of a certain kind of wound and passes the work to the apprentice || no soporta la visión de cierta clase de herida y pasa el trabajo al aprendiz
is not trained as a healer and learned by stealing the notes of one who was || no tiene formación de curandero y aprendió robando los apuntes de uno que sí la tenía
has been overstating the gravity of a person's illness to keep that person in bed, for the person's own good || exagera la gravedad de la enfermedad de una persona para mantenerla en cama, por su propio bien
once failed to save somebody important, and has treated everyone else with desperate care ever since || no pudo salvar una vez a alguien importante, y desde entonces trata a todos los demás con un cuidado desesperado
sells a tonic that contains something that makes people need more of it || vende un tónico que contiene algo que obliga a quien lo toma a necesitar más
has seen the same illness in three houses and has told nobody what it may mean || ha visto la misma enfermedad en tres casas y no ha dicho a nadie lo que puede significar
tends the wounds of someone who must not be found, in a cellar || cura las heridas de alguien al que no deben encontrar, en una bodega
is paid by a wealthy patron to keep silent about what ails a certain person || cobra de un rico mecenas por callar lo que aqueja a cierta persona
knows by the smell which houses are going to need {him|her} soon, and is rarely wrong || sabe por el olor qué casas van a necesitar{lo|la} pronto, y rara vez se equivoca
has a rare condition that means {he|she} feels none of the pain of others, and fakes it || padece una rara condición que le impide sentir el dolor ajeno, y lo finge
once cut when {he|she} should have waited, and has never admitted that a limb was lost || cortó una vez cuando debió esperar, y nunca ha admitido que se perdió un miembro
uses ancient charms alongside medicine and is ashamed of it, or perhaps of the reverse || usa viejos conjuros junto con la medicina y se avergüenza de ello, o quizá de lo contrario
has been feeding a person who is not ill, only lonely, and charging nothing || da de comer a una persona que no está enferma, solo sola, y no cobra nada
has never actually seen the inside of a living body and bluffs through every operation || nunca ha visto por dentro un cuerpo vivo y improvisa en cada operación
"""

SOLDIER = """
took an unlawful share of the spoils of a victory and has been paying it out in secret || se quedó una parte ilegal del botín de una victoria y la va repartiendo en secreto
keeps a medal that was awarded to somebody else for a deed that {he|she} did || guarda una medalla que se concedió a otro por una hazaña que hizo {él|ella}
left a wounded comrade behind and says the comrade was lost, which is not the whole truth || dejó atrás a un compañero herido y dice que se perdió, lo que no es toda la verdad
has been paid by a foreign power to learn the strength of the company || recibe pagos de una potencia extranjera por averiguar la fuerza de la compañía
suffers from a fear of the sound of drums and goes pale at the sound || teme el sonido de los tambores y palidece al oírlos
has never actually fought a battle, and has borrowed the stories of others || nunca ha librado una batalla de verdad y ha tomado prestadas las historias de otros
once ran from a skirmish and was recorded as a hero, because the record was wrong || huyó de una escaramuza y se le registró como héroe, porque el registro era erróneo
is hiding a deserter in a barn on the edge of the property || esconde a un desertor en un granero al borde de la propiedad
kept a sword that should have been surrendered and keeps it, oiled, under the floor || se quedó una espada que debió entregar y la guarda, engrasada, bajo el suelo
has a sworn oath to an old commander, who has since turned traitor || tiene un juramento hecho a un antiguo comandante, que desde entonces ha resultado ser un traidor
has been secretly teaching the arts of war to those who should not learn them || enseña en secreto las artes de la guerra a quienes no deben aprenderlas
once fired on a friendly patrol in the fog and has told nobody || disparó una vez contra una patrulla amiga en la niebla y no se lo ha dicho a nadie
spares the life of a certain enemy at every encounter, and has no idea why || perdona la vida a cierto enemigo en cada encuentro, y no sabe por qué
sells the army's surplus on the quiet, a little at a time || vende el excedente del ejército por lo bajo, poco a poco
wears the uniform of a rank {he|she} was only offered, never given || viste el uniforme de un rango que solo se le ofreció, nunca se le concedió
has no wish to fight again and has been feigning an old injury for years || no desea volver a combatir y finge una vieja lesión desde hace años
has been stirring up trouble among the recruits so as to be needed || fomenta el descontento entre los reclutas para que {lo|la} necesiten
once led soldiers into a bad place because of a false report, and says nothing about whose || guió una vez a soldados a un mal lugar por un informe falso, y no dice de quién era
dreams of the face of an enemy who spared {him|her} || sueña con el rostro de un enemigo que le perdonó la vida
has been drilling a secret company of loyal followers, and is not sure what for || adiestra en secreto una compañía de seguidores leales, y no sabe para qué
turned down a promotion because it would have meant leaving a person who is under {his|her} protection || rechazó un ascenso porque habría significado dejar a una persona que está bajo su protección
"""
