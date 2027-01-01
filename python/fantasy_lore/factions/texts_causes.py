"""Phrase, names, goals and methods of the kinds of faction of those bound by a cause, a house or a shared past.

Read by ``new_kinds``, which tells the format.
"""

TEXT_CAUSES = """\
[rival_house phrase]
a rival noble house || una casa noble rival

[rival_house names]
The House of the White Stag || La Casa del Ciervo Blanco
The House of the Silver Heron || La Casa de la Garza de Plata
The Line of the Bent Spear || El Linaje de la Lanza Torcida
The House of the Three Keys || La Casa de las Tres Llaves
The Heirs of the Pale Rose || Los Herederos de la Rosa Pálida
The House of the Ember Hound || La Casa del Sabueso de Brasa
The Blood of the Old Oak || La Sangre del Viejo Roble
The House of the Gilded Hawk || La Casa del Halcón Dorado
The House of the Rising Wheel || La Casa de la Rueda Naciente
The Family of the Blue Falcon || La Familia del Halcón Azul
The House of the Black Lynx || La Casa del Lince Negro
The House of the Open Hand || La Casa de la Mano Abierta
The Line of the Twin Swans || El Linaje de los Cisnes Gemelos
The House of the Bitter Reed || La Casa del Junco Amargo
The Descendants of the Bell-Founder || Los Descendientes del Fundidor de Campanas
The House of the Broken Chain || La Casa de la Cadena Rota
The House of the Ash Tree || La Casa del Fresno
The Heirs of the Second Banner || Los Herederos del Segundo Estandarte
The Line of the Wolf's Tooth || El Linaje del Colmillo de Lobo
The House of the Copper Crown || La Casa de la Corona de Cobre
The House of the Quiet Boar || La Casa del Jabalí Callado
The House of the Winter Moth || La Casa de la Polilla de Invierno
The Cousins of the Pearl Cup || Los Primos de la Copa de Perlas
The House of the Walking Fox || La Casa del Zorro Caminante
The Line of the Golden Ewe || El Linaje de la Oveja Dorada
The House of the Seven Candlesticks || La Casa de los Siete Candelabros
The House of the Red Boar's Head || La Casa de la Cabeza de Jabalí Roja
The Sons of the Iron Pear || Los Hijos de la Pera de Hierro
The House of the Watching Owl || La Casa del Búho Vigilante
The House of the Green Griffin || La Casa del Grifo Verde
The Old Family of the Plough and Star || La Vieja Familia del Arado y la Estrella
The House of the Laughing Raven || La Casa del Cuervo Risueño
The Line of the Pale Lantern || El Linaje de la Linterna Pálida
The House of the Narrow Seal || La Casa del Sello Estrecho
The Kin of the Dappled Horse || La Parentela del Caballo Pinto
The House of the Honest Scale || La Casa de la Balanza Honesta
The Heirs of the Hollow Horn || Los Herederos del Cuerno Hueco
The House of the Rust-Brown Sheaf || La Casa de la Gavilla Pardo-Rojiza
The House of the Emerald Thistle || La Casa del Cardo Esmeralda
The Line of the Last Count || El Linaje del Último Conde
The House of the Slow Fire || La Casa del Fuego Lento

[rival_house]
# money
money | recover the dowry that the other house still withholds || recuperar la dote que la otra casa aún retiene
money | collect the old debt that the ruling line has never repaid || cobrar la vieja deuda que la casa gobernante nunca ha pagado
money | win the right to the tolls that once belonged to its ancestors || ganar el derecho a los peajes que antes pertenecían a sus antepasados
money | match the feast of the ruling house with one still grander || igualar el banquete de la casa gobernante con otro aún más grande
money | marry a daughter to a family with a full treasury || casar a una hija con una familia de arcas llenas
money | sell a family jewel to pay for a petition at court || vender una joya de la familia para costear una petición en la corte
money | stop the other house from taking the best tenants || impedir que la otra casa se quede con los mejores arrendatarios
money | have the revenues of the old chapel returned to the family || lograr que se devuelvan a la familia las rentas de la vieja capilla
# land
land | reclaim the fields that the other house took a century ago || reclamar los campos que la otra casa tomó hace un siglo
land | claim the hunting rights over the hills behind the town || reclamar el derecho de caza sobre las colinas tras el pueblo
land | win back the old family seat from its present owners || recuperar la vieja sede de la familia de manos de sus actuales dueños
land | settle a boundary dispute in its favour before the lord's judge || resolver a su favor una disputa de lindes ante el juez del señor
land | buy the land beside its own so that the family may expand || comprar las tierras vecinas a las suyas para que la familia se amplíe
land | hold the best pasture through the dry season || conservar el mejor pasto durante la estación seca
# faith
faith | have the family tomb restored to the glory it once had || lograr que la tumba familiar recupere su antigua gloria
faith | keep the feast of its forebears alive despite the lord's disapproval || mantener viva la fiesta de sus antepasados pese a la desaprobación del señor
faith | win a chaplain's favour so the family is blessed before the other || ganarse el favor de un capellán para que bendigan a la familia antes que a la otra
faith | pay for a window in the temple that bears its crest || costear una vidriera en el templo que lleve su blasón
faith | have the family's dead honoured at the harvest festival || conseguir que los difuntos de la familia sean honrados en la fiesta de la cosecha
faith | prove that the family's saint is older than the other's || demostrar que el santo de la familia es más antiguo que el de la otra
# order
order | win precedence over the ruling house at the next great feast || conseguir precedencia sobre la casa gobernante en la próxima gran fiesta
order | be named in the lord's council ahead of the other house || ser nombrada en el consejo del señor antes que la otra casa
order | secure the office of bailiff for a younger son || asegurar el cargo de alguacil para un hijo menor
order | see an heir recognised by the court despite the dispute || ver reconocido a un heredero por la corte pese a la disputa
order | arrange a marriage that will end the old feud for good || concertar un matrimonio que acabe de una vez con la vieja enemistad
order | put an end to the insults that the other house paints on the doors || acabar con los insultos que la otra casa pinta en las puertas
order | see the family's right to a seat in the council recognised || lograr que se reconozca el derecho de la familia a un asiento en el consejo
# secrets
secrets | find the lost deed that proves the family's old title || encontrar la escritura perdida que prueba el viejo título de la familia
secrets | learn what the ruling house is hiding in its cellars || saber qué esconde la casa gobernante en sus bodegas
secrets | discover the true father of the rival heir || descubrir quién es el verdadero padre del heredero rival
secrets | read the old marriage contracts of both houses || leer los antiguos contratos matrimoniales de ambas casas
secrets | learn which servants of the ruling house can be bought || saber qué criados de la casa gobernante pueden comprarse
secrets | uncover the reason why the first quarrel began || desvelar la razón por la que empezó la primera disputa
# folk
folk | win the love of the common folk with a feast and alms || ganarse el cariño del pueblo llano con un banquete y limosnas
folk | have the townsfolk speak well of the family at every gathering on a feast day || lograr que la gente hable bien de la familia en cada reunión de los días de fiesta
folk | shelter the old servants of a house that fell on hard times || dar cobijo a los viejos criados de una casa que cayó en desgracia
folk | give its tenants a fair rent so that they stay loyal || dar a sus arrendatarios un alquiler justo para que se mantengan leales
folk | send the family's youngest to tutor the children of the town || enviar a los más jóvenes de la familia a enseñar a los niños del pueblo
folk | gather the old retainers for a yearly feast || reunir a los viejos allegados en una fiesta anual
# private
!order | see the rival heir ruined by a scandal before the wedding || ver arruinado por un escándalo al heredero rival antes de la boda
!secrets | forge a document that clouds the rival house's title || falsificar un documento que enturbie el título de la casa rival
!money | burn the stores of a rival tenant who refuses the family's rule || quemar las reservas de un arrendatario rival que rechaza el mando de la familia
!order | quarrel with the rival's heir to force a duel that cannot be refused || provocar al heredero rival para forzar un duelo que no pueda rechazar
!secrets | bribe the rival's steward to open the account books || sobornar al mayordomo del rival para que abra los libros de cuentas
!order | spread a whisper that the rival house has no true heir || difundir el rumor de que la casa rival no tiene un heredero legítimo
!land | force a poor neighbour to sell by cutting off the water || obligar a un vecino pobre a vender cortándole el agua
!secrets | steal a seal ring to sign a letter in the rival's name || robar un anillo de sello para firmar una carta en nombre del rival

[rival_house methods]
sending its youngest members to charm the lord's court || enviando a sus miembros más jóvenes a seducir la corte del señor
holding a great feast every year to remind everyone of its rank || celebrando cada año un gran banquete para recordar a todos su rango
keeping a book of every insult that the other house has paid || llevando un libro con cada ofensa que ha recibido de la otra casa
arranging marriages that bring in friends and fortunes || concertando matrimonios que traen amigos y fortunas
displaying its family crest on every possible door and cart || exhibiendo su blasón en cada puerta y carro posibles
having the best lawyers read the old charters aloud || haciendo que los mejores letrados lean en voz alta los viejos privilegios
hiring minstrels to sing of its ancestors' glory || contratando juglares que canten la gloria de sus antepasados
gifting the lord's favourite hound or horse || regalando el perro o el caballo favorito del señor
raising its own banner at every joust and procession || alzando su propio estandarte en cada justa y procesión
cultivating the friendship of the older tenants and servants || cultivando la amistad de los arrendatarios y criados más antiguos
refusing to bow first when the two families meet || negándose a inclinarse primero cuando las dos familias se encuentran
sending anonymous letters of complaint to the lord's steward || enviando cartas anónimas de queja al administrador del señor
seating its elders at the front of every public gathering || sentando a sus ancianos en la primera fila de cada reunión pública
sponsoring a feast for the poor in the other house's name || patrocinando un banquete para pobres a nombre de la otra casa
dressing its servants in livery of its own colours || vistiendo a sus criados con la librea de sus propios colores
inviting a travelling scholar to praise its lineage || invitando a un erudito viajero a elogiar su linaje
placing a trusted cousin in each office that falls vacant || colocando a un primo de confianza en cada cargo que quede vacante
demanding apologies for slights that happened long ago || exigiendo disculpas por afrentas ocurridas hace mucho
paying for the education of a gifted child of the town || costeando la educación de un niño dotado del pueblo
sending its sons to serve in the lord's guard || enviando a sus hijos a servir en la guardia del señor
making a show of generosity at every public disaster || haciendo gala de generosidad en cada desgracia pública
letting the old stories of the feud grow in the telling || dejando que las viejas historias de la enemistad crezcan al contarlas
protecting the weak members of the family from their creditors || protegiendo a los miembros débiles de la familia de sus acreedores
writing letters to relatives in other lands asking for aid || escribiendo cartas a parientes de otras tierras para pedir ayuda
holding a funeral for every relative with great pomp || celebrando el funeral de cada pariente con gran pompa
keeping the family's pedigree on a long painted scroll || guardando el árbol genealógico de la familia en un largo rollo pintado
buying up the debts of the rival's friends || comprando las deudas de los amigos del rival
dividing the family's holdings fairly among the cousins || repartiendo con justicia las posesiones de la familia entre los primos
taking the children of loyal tenants into its household as pages || acogiendo en su casa como pajes a los hijos de los arrendatarios leales
sending a gift of wine to the judge before a hearing || enviando un regalo de vino al juez antes de una vista
whispering at weddings and feasts about the rival's faults || susurrando en bodas y banquetes las faltas del rival
turning every family quarrel into a public matter of honour || convirtiendo cada disputa familiar en asunto público de honor
polishing the old armour before a visit from the lord || puliendo la vieja armadura antes de una visita del señor
leaving the rival's invitations unanswered for a month || dejando sin respuesta durante un mes las invitaciones del rival
appearing at every funeral to show family unity || presentándose en cada funeral para mostrar la unidad de la familia
raising the dowries of its daughters to win better husbands || aumentando las dotes de sus hijas para ganar mejores maridos
naming each newborn after a great ancestor || poniendo a cada recién nacido el nombre de un gran antepasado
carving the family motto above the hearth of every tenant || tallando el lema de la familia sobre el hogar de cada arrendatario
making the other house look mean at the harvest feast || dejando en mal lugar a la otra casa en la fiesta de la cosecha
lending the lord a large sum in a lean year || prestando al señor una suma grande en un año flaco

[charity phrase]
a religious charity || una hermandad de caridad

[charity names]
The Brothers of the Open Hand || Los Hermanos de la Mano Abierta
The Sisters of the Warm Bowl || Las Hermanas del Cuenco Caliente
The Bread and Candle || El Pan y la Vela
The Almoners of the Faith || Los Limosneros de la Fe
The Company of the Full Basket || La Compañía de la Cesta Llena
The Hearth of the Poor || El Hogar de los Pobres
The Brothers of the Last Crust || Los Hermanos de la Última Corteza
The Comforters || Los Consoladores
The Mantle of Mercy || El Manto de la Misericordia
The Lamp for the Lost || La Lámpara de los Perdidos
The Order of the Mended Cloak || La Orden del Manto Remendado
The Open Door of the Temple || La Puerta Abierta del Templo
The Gleaners of Mercy || Las Espigadoras de la Piedad
The Brothers of the Shared Loaf || Los Hermanos del Pan Compartido
The Kindly Stewards || Los Mayordomos Compasivos
The Good Pot || La Olla Buena
The Cup of Water || El Vaso de Agua
The Tender Vow || El Voto Tierno
The Sisters of the Quiet Bed || Las Hermanas del Lecho Tranquilo
The Orphans' Table || La Mesa de los Huérfanos
The Penny and the Prayer || La Moneda y la Plegaria
The Servants of the Poor Box || Los Siervos del Cepillo de los Pobres
The Winter Cloak Society || La Cofradía del Manto de Invierno
The Companions of Mercy || Los Compañeros de la Misericordia
The Warm Hands || Las Manos Cálidas
The Knot of Mercy || El Nudo de la Piedad
The Brothers of the Bowl and Blanket || Los Hermanos del Plato y la Manta
The Gentle Almsmen || Los Limosneros Gentiles
The Shelter of the Faithful || El Amparo de los Fieles
The Widows' Friends || Los Amigos de las Viudas
The Third Meal || La Tercera Comida
The Brothers of Plain Cloth || Los Hermanos del Paño Sencillo
The Little Lamps || Las Lamparitas
The Fellowship of Giving || La Hermandad de Dar
The Cheerful Givers || Los Dadores Alegres
The Wayside Cross Keepers || Los Guardianes de la Cruz del Camino
The Tithe Gatherers || Los Recolectores del Diezmo
The Servants of the Humble || Los Servidores de los Humildes
The Pilgrims' Rest || El Descanso de los Peregrinos
The Silver Spoon of the Poor || La Cuchara de Plata de los Pobres
The Sisters of the Open Hearth || Las Hermanas del Hogar Abierto

[charity]
# faith
faith | build a small chapel where the poor can pray without paying || levantar una pequeña capilla donde los pobres recen sin pagar
faith | have the temple lend its relics to the sick for a day of comfort || lograr que el templo preste sus reliquias a los enfermos por un día de consuelo
faith | keep the vow of silence at every meal for the hungry || mantener el voto de silencio en cada comida para los hambrientos
faith | win the blessing of the high priest on the work of the brotherhood || conseguir la bendición del sumo sacerdote para la obra de la hermandad
faith | recite the names of the dead poor on the feast of all souls || recitar los nombres de los pobres muertos en la fiesta de las ánimas
faith | defend the old teaching that mercy comes before worship || defender la antigua enseñanza de que la misericordia va antes que el culto
faith | train new brothers and sisters in the vows of service || formar a nuevos hermanos y hermanas en los votos del servicio
!faith | expose a preacher who grows rich on the gifts meant for the poor || desenmascarar a un predicador que se enriquece con los donativos de los pobres
# folk
folk | feed every hungry person who comes to the door in winter || dar de comer a toda persona hambrienta que llame a la puerta en invierno
folk | find homes for the orphans of the last fever || buscar hogar a los huérfanos de la última fiebre
folk | give clean beds to the sick who have no family to nurse them || ofrecer camas limpias a los enfermos que no tienen familia que los cuide
folk | mend and give out the clothes of the dead to those in need || remendar y repartir la ropa de los difuntos entre los necesitados
folk | open a night shelter for travellers caught in the cold || abrir un refugio nocturno para los viajeros sorprendidos por el frío
folk | visit the old who live without company and have no one to speak with || visitar a los ancianos que viven sin compañía y no tienen con quién hablar
folk | teach the children of the poor to read from a holy book || enseñar a leer a los hijos de los pobres con un libro sagrado
folk | bring a hot meal on feast days to every house that has none || llevar una comida caliente los días de fiesta a toda casa que no la tenga
folk | bury the unclaimed dead with the same care as the rich || enterrar a los muertos sin familia con el mismo cuidado que a los ricos
# money
money | collect enough gifts to feed the poor through the whole winter || reunir donativos suficientes para alimentar a los pobres todo el invierno
money | win a regular gift from a rich family seeking forgiveness || conseguir una ayuda regular de una familia rica que busca perdón
money | keep a poor box that the temple cannot touch || guardar un cepillo de los pobres al que el templo no pueda tocar
money | buy grain cheaply after harvest and sell it back at cost in spring || comprar grano barato tras la cosecha y devolverlo al precio de coste en primavera
money | outbid a rival charity for the gifts of the pilgrims || superar a una caridad rival en los donativos de los peregrinos
money | pay off the debts of a family before it loses its home || pagar las deudas de una familia antes de que pierda su casa
money | gather a fund for the dowries of poor girls of good name || reunir un fondo para las dotes de muchachas pobres de buen nombre
!money | find out where the gifts of the dead rich have vanished || averiguar adónde han ido a parar las donaciones de los ricos difuntos
# order
order | keep a fair list of who has been fed and who has not || llevar una lista justa de quién ha comido y quién no
order | stop the idle from taking the bread meant for the truly needy || impedir que los holgazanes se lleven el pan destinado a los que de verdad lo necesitan
order | set rules for the shelter so that its guests respect each other || fijar normas en el refugio para que los huéspedes se respeten
order | make the town council pay a share of the cost of the poor || lograr que el consejo pague una parte del coste de los pobres
order | divide the town into districts so that every poor house has a visitor || dividir el pueblo en barrios para que cada casa pobre tenga quien la visite
order | agree with the other brotherhoods on who helps whom || acordar con las demás hermandades quién ayuda a quién
!order | drive out a rival charity that has begun to feed the poor of this district || expulsar a una caridad rival que ha empezado a alimentar a los pobres de este distrito
# land
land | win the use of an empty house for a hospice of the poor || conseguir el uso de una casa vacía para un hospicio de pobres
land | plant a garden whose vegetables feed the kitchens of mercy || plantar un huerto cuyas verduras alimenten las cocinas de la caridad
land | keep a field at the edge of the town for the burial of the poor || conservar un campo en las afueras para enterrar a los pobres
land | persuade a landlord to lower the rents of the poorest tenants || persuadir a un propietario de que baje el alquiler de los inquilinos más pobres
land | receive the lands of a pious widow, to be worked for the poor || recibir las tierras de una viuda piadosa para trabajarlas en favor de los pobres
# secrets
secrets | learn the names of those too proud to ask for help || conocer el nombre de quienes son demasiado orgullosos para pedir ayuda
secrets | give help in secret to a family fallen from a high place || ayudar en secreto a una familia caída desde una posición alta
!secrets | find out which almoner keeps back a share of the gifts || descubrir qué limosnero se queda con una parte de los donativos
!secrets | hide the shame of a noble who has been feeding at the kitchen door || ocultar la vergüenza de un noble que ha estado comiendo a la puerta de la cocina
secrets | keep unseen the names of the rich who give by night || mantener ocultos los nombres de los ricos que dan de noche
!secrets | cover a quarrel among the brothers before the temple hears of it || tapar una riña entre hermanos antes de que se entere el templo
secrets | find who among the poor is hiding food while others starve || descubrir quién entre los pobres esconde comida mientras otros pasan hambre

[charity methods]
ringing a small bell at the hour the soup is served || tocando una campanilla a la hora en que se sirve la sopa
passing a bowl from hand to hand until it is full || pasando un cuenco de mano en mano hasta que se llena
walking the streets at dusk with a basket of bread || recorriendo las calles al anochecer con una cesta de pan
asking only the name of whoever comes to the door || pidiendo solo el nombre de quien llama a la puerta
wearing plain grey cloth as a sign of the vow of service || vistiendo paño gris sencillo como señal del voto de servicio
sharing its own meal with the hungry guest || compartiendo su propia comida con el huésped hambriento
keeping a lamp lit in the window of every house it helps || manteniendo encendida una lámpara en la ventana de cada casa que ayuda
mending clothes in the evening while telling old tales || remendando ropa al caer la tarde mientras cuenta viejas historias
sitting beside the dying so that none goes alone || sentándose junto a los moribundos para que nadie se vaya solo
begging for the poor at the church door after the service || pidiendo para los pobres a la salida de la ceremonia
tithing a small part of every gift to feed the orphans || separando una pequeña parte de cada donativo para alimentar a los huérfanos
hosting a meal for the poor on the day of every great feast || ofreciendo una comida a los pobres el día de cada gran fiesta
walking in procession with the sick on feast days || yendo en procesión con los enfermos los días de fiesta
gathering the leftovers of the rich tables after every wedding || recogiendo las sobras de las mesas ricas tras cada boda
keeping a ledger of every gift so that nothing is lost || anotando cada donativo en un libro para que nada se pierda
reading from the holy writings while the soup cools || leyendo los textos sagrados mientras se enfría la sopa
setting out a table for the poor beside every wedding feast || poniendo una mesa para los pobres junto a cada banquete de boda
inviting the rich to serve at the table for one day a year || invitando a los ricos a servir la mesa un día al año
collecting old blankets from every house before winter || recogiendo mantas viejas de cada casa antes del invierno
sending two brothers to every house where sickness is reported || enviando a dos hermanos a cada casa donde se avisa de una enfermedad
praying aloud for the benefactors by name || rezando en voz alta por los benefactores, citando sus nombres
sheltering a family on the road for a night without questions || acogiendo una noche a una familia del camino sin hacer preguntas
sewing a small cross on the sleeves of the helpers || cosiendo una pequeña cruz en las mangas de los ayudantes
collecting coins in a box shaped like a loaf of bread || recaudando monedas en una caja con forma de hogaza
shaming the stingy gently at the feast of giving || avergonzando con suavidad a los tacaños en la fiesta de dar
promising the dying that their children will be fed || prometiendo a los moribundos que sus hijos tendrán qué comer
visiting every house of the poor once a month || visitando cada casa de los pobres una vez al mes
asking the cooks of the great houses for their scraps || pidiendo a los cocineros de las casas grandes sus sobras
preaching mercy to the rich with a hungry child at hand || predicando misericordia a los ricos con un niño hambriento a su lado
keeping the sick company so the family can rest || haciendo compañía a los enfermos para que su familia descanse
training the older orphans to help the younger ones || enseñando a los huérfanos mayores a ayudar a los más pequeños
leaving food at doors without knocking || dejando comida en las puertas sin llamar
making a pilgrimage each year to ask for gifts || haciendo cada año una peregrinación para pedir donativos
lighting a candle for every person who dies unmourned || encendiendo una vela por cada persona que muere sin duelo
cooking in the open so that all can see where the food goes || cocinando al aire libre para que todos vean adónde va la comida
writing letters to far-off kin of the abandoned || escribiendo cartas a los parientes lejanos de los abandonados
asking the cheerful to carry the sad one's burdens || pidiendo a los alegres que carguen con las penas del triste
returning lost things to their owners with a kind word || devolviendo las cosas perdidas a sus dueños con una palabra amable
giving every guest a clean cup and a blessing || dando a cada huésped una taza limpia y una bendición
refusing to turn away anyone who knocks after dark || negándose a rechazar a quien llame después del anochecer

[reformers phrase]
a party of reformers || un partido de reformistas

[reformers names]
The New Broom || La Escoba Nueva
The Open Courts League || La Liga de los Tribunales Abiertos
The Friends of the Petition || Los Amigos de la Petición
The Fair Tax Society || La Sociedad del Impuesto Justo
The Pamphleteers || Los Panfletistas
The Reading Room || La Sala de Lectura
The Party of the Common Good || El Partido del Bien Común
The Daybreak Circle || El Círculo del Amanecer
The Clean Ledger || El Libro Limpio
The Voice of the Many || La Voz de los Muchos
The Plain Speakers || Los Hablantes Claros
The Honest Council || El Consejo Honrado
The League of Open Books || La Liga de los Libros Abiertos
The Old Privileges' Foes || Los Enemigos de los Viejos Privilegios
The Equal Measure || La Medida Igual
The Society of the New Law || La Sociedad de la Ley Nueva
The Fresh Wind || El Viento Fresco
The Reformed Hand || La Mano Reformada
The Fair Scale || La Balanza Justa
The Brothers of the Better Way || Los Hermanos del Camino Mejor
The Petitioners' Table || La Mesa de los Peticionarios
The Open Window || La Ventana Abierta
The Day of Accounts || El Día de las Cuentas
The Moderate Voice || La Voz Prudente
The Long Ladder || La Escalera Larga
The Steady Reform || La Reforma Constante
The Sunlight Club || El Círculo de la Luz del Sol
The Lanterns of Reason || Las Linternas de la Razón
The Public Ink || La Tinta Pública
The Clerks' Reform || La Reforma de los Escribientes
The Many Hands || Las Muchas Manos
The Citizens' Charter || La Carta de los Ciudadanos
The Fair Share Party || El Partido de la Parte Justa
The Common Bench || El Banco Común
The Young Quills || Las Plumas Jóvenes
The Sound Foundations || Los Cimientos Firmes
The Earnest Voice || La Voz Sincera
The Next Page || La Página Siguiente
The Party of Plain Dealing || El Partido del Trato Claro
The Lamp on the Table || La Lámpara sobre la Mesa
The Opening Door || La Puerta que se Abre

[reformers]
# order
order | have the council hold its sessions where any citizen may listen || lograr que el consejo celebre sus sesiones donde pueda escuchar cualquier ciudadano
order | write down the laws of the place so that nobody can twist them || poner por escrito las leyes del lugar para que nadie pueda torcerlas
order | end the sale of public offices to the highest bidder || acabar con la venta de los cargos públicos al mejor postor
order | make every official answer in public for what has been spent || obligar a cada funcionario a rendir cuentas en público de lo gastado
order | set a fixed term for the offices that are now held for life || fijar un plazo para los cargos que hoy se ocupan de por vida
order | replace the old custom of judging by favour with written rules || sustituir la vieja costumbre de juzgar por favor con reglas escritas
order | bring all disputes before a judge who has no friends among the parties || llevar todas las disputas ante un juez sin amigos entre las partes
!order | force a corrupt official to resign by leaking the accounts of the office || forzar la dimisión de un funcionario corrupto filtrando las cuentas de su oficina
# money
money | win a fairer tax that falls on wealth and not on bread || lograr un impuesto más justo que grave la riqueza y no el pan
money | cut the fees that officials charge for every common paper || recortar las tasas que cobran los funcionarios por cada papel común
money | have the books of the treasury read aloud once a year || conseguir que los libros de la tesorería se lean en voz alta una vez al año
money | stop the lord's house from borrowing against the town's income || impedir que la casa del señor pida préstamos con cargo a los ingresos del pueblo
money | end the tolls that let the old families grow rich || acabar con los peajes que enriquecen a las familias antiguas
money | open a savings box where the poor can keep a little safe || abrir una caja de ahorros donde los pobres guarden algo a salvo
money | fund a public school from the savings of cutting waste || financiar una escuela pública con lo ahorrado al recortar el despilfarro
# folk
folk | give every child of the town the chance to learn to read || dar a todos los niños del pueblo la oportunidad de aprender a leer
folk | win a voice in the council for the craft and farm families || conseguir un puesto en el consejo para las familias de oficio y de campo
folk | collect a thousand names on a petition for the new law || reunir un millar de firmas en una petición para la nueva ley
folk | hold meetings in every quarter so that all may speak || celebrar reuniones en cada barrio para que todos puedan hablar
folk | print and hand out a sheet of news that the powerful cannot stop || imprimir y repartir una hoja de noticias que los poderosos no puedan frenar
folk | protect the common folk from forced labour for the lord || proteger a la gente común del trabajo forzado para el señor
folk | train a young leader from among the poor to speak for them || formar a un joven líder de entre los pobres para que hable por ellos
folk | compromise with the old guard before the quarrel turns violent || pactar con la vieja guardia antes de que la disputa se vuelva violenta
!money | expose the tricks of a tax farmer who profits from the old rules || destapar las trampas de un recaudador que se beneficia de las viejas reglas
!order | shut down a rival party that has bought the goodwill of the council || acabar con un partido rival que ha comprado la buena voluntad del consejo
# land
land | open the common pasture again to all the families of the place || volver a abrir el pasto común a todas las familias del lugar
land | stop great houses from fencing in the land of the poor || impedir que las casas grandes cerquen la tierra de los pobres
land | divide an idle holding among those who will work it || repartir una heredad ociosa entre quienes quieran trabajarla
land | write a clear register of who owns every plot || redactar un registro claro de quién es dueño de cada parcela
land | end the old rights that let one family hold the best fields forever || acabar con los viejos derechos que dejan a una familia con las mejores tierras para siempre
# faith
faith | separate the temple's coin from the town's treasury || separar el dinero del templo de la tesorería del pueblo
faith | have the priests teach in the tongue that all can understand || lograr que los sacerdotes enseñen en la lengua que todos entienden
faith | persuade the temple to open its granaries in a bad year || persuadir al templo de que abra sus graneros en un mal año
faith | ask the faithful to judge their priests by their deeds || pedir a los fieles que juzguen a sus sacerdotes por sus actos
faith | wake the temple to its duty toward the poor || despertar al templo a su deber con los pobres
faith | ally with the pious who want cleaner temples and kinder priests || aliarse con los piadosos que desean templos más limpios y sacerdotes más amables
# secrets
secrets | gather proof of the bribes taken by the clerks of the council || reunir pruebas de los sobornos que cobran los escribientes del consejo
secrets | keep the names of the party's members from the lord's men || ocultar a los hombres del señor los nombres de los miembros del partido
!secrets | slip a spy among the old privileged families to hear their plans || colar a un espía entre las viejas familias privilegiadas para oír sus planes
!secrets | buy a clerk who will copy the papers the council wishes to bury || sobornar a un escribiente que copie los papeles que el consejo quiere enterrar
secrets | find out who pays for the rival pamphlets that attack the party || averiguar quién paga los panfletos rivales que atacan al partido
!secrets | plant a rumour about a rival reformer who is too popular || sembrar un rumor sobre un reformista rival demasiado popular

[reformers methods]
drawing up a petition and sending it round every house || redactando una petición y haciéndola circular por todas las casas
printing a sheet of news and leaving it on every doorstep || imprimiendo una hoja de noticias y dejándola en cada umbral
reading the laws aloud in the square on feast days || leyendo las leyes en voz alta en la plaza los días de fiesta
asking a plain question of the council at every meeting || haciendo una pregunta clara al consejo en cada sesión
organising a quiet march of citizens in their best clothes || organizando una marcha tranquila de ciudadanos con su mejor ropa
publishing the accounts of the party to shame the secretive || publicando las cuentas del partido para avergonzar a los reservados
sending polite letters to the lord before every protest || enviando cartas corteses al señor antes de cada protesta
teaching letters in the evenings to anyone who wants to learn || enseñando las letras por las tardes a quien quiera aprender
holding a debate in an inn so that all may hear both sides || celebrando un debate en una posada para que todos oigan ambas partes
collecting stories of unfair judgements and reading them out || recogiendo historias de juicios injustos y leyéndolas en voz alta
choosing a spokesperson who is liked by all sides || eligiendo a un portavoz que agrade a todos los bandos
nailing a list of demands to the door of the council || clavando una lista de peticiones en la puerta del consejo
appealing to the lord's good sense before any show of anger || apelando al buen juicio del señor antes de cualquier muestra de enfado
offering to help the council write the very laws it resists || ofreciéndose a ayudar al consejo a redactar las leyes que rechaza
writing songs about the corrupt that children sing in the streets || componiendo canciones sobre los corruptos que los niños cantan en las calles
building alliances with the learned and the craft families || tejiendo alianzas con los sabios y las familias de oficio
cutting a notch in a board for every promise broken by the officials || haciendo una muesca en una tabla por cada promesa que rompen los funcionarios
sending a delegation of respected elders to speak for the party || enviando a una delegación de ancianos respetados a hablar por el partido
reminding the powerful that old privileges are not eternal || recordando a los poderosos que los viejos privilegios no son eternos
visiting the poor to hear what the new law should fix first || visitando a los pobres para oír qué debe arreglar primero la nueva ley
copying the old charters by hand to show their true words || copiando a mano las viejas cartas para mostrar sus palabras exactas
taking every wrong to the council, one by one, politely || llevando cada agravio al consejo, uno a uno, con educación
holding a mock council in the street to show how it ought to work || celebrando un consejo de burla en la calle para mostrar cómo debería funcionar
buying the printing of a sheet with the savings of a hundred families || pagando la impresión de una hoja con los ahorros de cien familias
speaking at weddings and funerals to reach every family || hablando en bodas y funerales para llegar a todas las familias
threatening a boycott of the shops that cheat their customers || amenazando con boicotear los comercios que estafan a sus clientes
defending in court the poor who are accused unfairly || defendiendo ante el tribunal a los pobres acusados sin razón
writing a charter of rights and asking all to sign it || escribiendo una carta de derechos y pidiendo a todos que la firmen
refusing to answer insults, but answering every question || negándose a responder a los insultos, pero contestando a cada pregunta
sharing a loaf at every meeting to show equal rights || compartiendo una hogaza en cada reunión para mostrar la igualdad de derechos
reviewing the budget line by line and publishing the sums || revisando el presupuesto línea a línea y publicando las cifras
giving a young speaker a chance in every meeting || dando a un joven orador una oportunidad en cada reunión
presenting small reforms one at a time so none can resist all || presentando pequeñas reformas una a una para que nadie pueda resistirse a todas
getting an old and respected citizen to sign first || logrando que firme primero un ciudadano anciano y respetado
standing in the doorway of the council on the day of a vote || plantándose en la puerta del consejo el día de una votación
declining the gifts of the powerful to stay clean-handed || rechazando los regalos de los poderosos para mantener las manos limpias
making friends among the clerks who see the true books || haciéndose amigos de los escribientes que ven los libros verdaderos
carrying a copy of the law in the pocket for any quarrel || llevando en el bolsillo una copia de la ley para cualquier disputa
tallying every broken promise on a long scroll || contando cada promesa rota en un largo pergamino
inviting a quiet vote on every disputed point || proponiendo una votación tranquila sobre cada punto en disputa
leaving empty chairs in the meetings for those yet to join || dejando sillas vacías en las reuniones para quienes aún no se han unido

[foreigners phrase]
a council of foreign residents || un consejo de residentes extranjeros

[foreigners names]
The Strangers' Hearth || El Hogar de los Forasteros
The Far Lands Table || La Mesa de las Tierras Lejanas
The Council of the Guests || El Consejo de los Huéspedes
The House of Many Tongues || La Casa de las Muchas Lenguas
The Travellers' Lodge || La Hospedería de los Viajeros
The Guest Quarter Circle || El Círculo del Barrio de los Huéspedes
The Brothers from Abroad || Los Hermanos de Allende
The Other Shore || La Otra Orilla
The Lantern of the Newcomers || El Farol de los Recién Llegados
The Wanderers' Voice || La Voz de los Errantes
The Distant Flags || Las Banderas Lejanas
The Roof of Strangers || El Techo de los Extraños
The Settled Strangers || Los Forasteros Asentados
The Old Country Circle || El Círculo del País Viejo
The Southern Kin || La Parentela del Sur
The Eastern Kin || La Parentela del Este
The Northern Kin || La Parentela del Norte
The Western Kin || La Parentela del Oeste
The Mother Tongue Society || La Sociedad de la Lengua Materna
The Foreign Hand || La Mano Extranjera
The Resident Guests || Los Huéspedes Residentes
The Home Table Abroad || La Mesa del Hogar en el Extranjero
The Emigrants' Bench || El Banco de los Emigrantes
The Neighbours from Afar || Los Vecinos de Lejos
The Newcomers' Aid || La Ayuda de los Recién Llegados
The Long Journey Club || El Círculo del Largo Viaje
The Open Gate of Strangers || La Entrada Abierta de los Extraños
The House of Elsewhere || La Casa de Otra Parte
The Hearth Across the Sea || El Hogar Allende los Mares
The Strangers' Bench || El Banco de los Extraños
The Guests of the Town || Los Huéspedes del Pueblo
The Voice from Beyond || La Voz de Más Allá
The Travelled Elders || Los Ancianos Viajados
The Far-Off Feast || La Fiesta Lejana
The Companions of the Road || Los Compañeros del Camino
The Council of Other Lands || El Consejo de Otras Tierras
The Visitors' Company || La Compañía de los Visitantes
The Carried Customs || Las Costumbres Traídas
The Tongue and the Table || La Lengua y la Mesa
The Hosts of Strangers || Los Anfitriones de Extraños

[foreigners]
# folk
folk | keep alive the songs and feast days of the homeland far away || mantener vivas las canciones y las fiestas de la patria lejana
folk | teach the children of the community the language of their parents || enseñar a los niños de la comunidad la lengua de sus padres
folk | win the acceptance of the local people at the festival of the guests || ganarse la aceptación de la gente del lugar en la fiesta de los huéspedes
folk | help every newcomer find work and a bed in the first week || ayudar a cada recién llegado a encontrar trabajo y cama en la primera semana
folk | set up a house where travellers of the homeland always find a welcome || fundar una casa donde los viajeros de la patria siempre encuentren acogida
folk | marry a daughter into a local family without losing the old customs || casar a una hija con una familia del lugar sin perder las viejas costumbres
folk | stop local children from mocking the accent of the newcomers || evitar que los niños del lugar se burlen del acento de los recién llegados
folk | mend the quarrel between the community and a local family || arreglar la riña entre la comunidad y una familia del lugar
folk | bring over a family that was left behind in the homeland || traer a una familia que se quedó atrás en la patria
# money
money | keep the trade with the homeland in the hands of the community || mantener el comercio con la patria en manos de la comunidad
money | win a lower tax on goods that come from the homeland || conseguir un impuesto menor para las mercancías que llegan de la patria
money | pool the savings of the members into a fund for sudden need || juntar los ahorros de los socios en un fondo para necesidades urgentes
money | open a shop that sells the foods and cloth of the old country || abrir un comercio que venda las comidas y las telas del país de origen
money | send a share of the profits home to the families who stayed || enviar parte de las ganancias a las familias que se quedaron en casa
money | collect the debts owed to the community by local traders || cobrar las deudas que los comerciantes locales tienen con la comunidad
!money | corner the trade in one good from the homeland and set the price || acaparar el comercio de un producto de la patria y fijar el precio
# order
order | win for foreigners the same rights before the law as for natives || lograr para los extranjeros los mismos derechos ante la ley que para los naturales
order | name a representative whom the lord must receive in person || nombrar a un representante al que el señor deba recibir en persona
order | agree on rules of conduct so that the guests give no offence || acordar normas de conducta para que los huéspedes no den motivo de ofensa
order | have disputes between members judged by their own elders || conseguir que los ancianos de la comunidad juzguen las disputas entre socios
order | stop the watch from searching foreigners at every turn || impedir que la guardia registre a los extranjeros a cada paso
order | settle a quarrel between two families of the same homeland || zanjar una disputa entre dos familias de la misma patria
!order | break up a rival council that claims to speak for the same homeland || deshacer un consejo rival que dice hablar por la misma patria
!money | bring goods from the homeland past the toll without declaring them || pasar mercancías de la patria por el peaje sin declararlas
money | open a savings fund so that a poor member can return home to die || abrir una caja de ahorro para que un socio pobre pueda volver a morir a su tierra
order | keep the young of the community out of brawls with the locals || mantener a los jóvenes de la comunidad lejos de las peleas con los vecinos
# land
land | win the right to own a house inside the town || conseguir el derecho a poseer una casa dentro del pueblo
land | buy the street where the community already lives, house by house || comprar la calle donde ya vive la comunidad, casa por casa
land | rent a long field for the herds that come from the homeland || arrendar un campo largo para los rebaños que llegan de la patria
land | secure a burial ground where the dead may rest by their own rites || asegurar un cementerio donde los muertos descansen según sus propios ritos
land | keep the lodging house from being sold to a local lord || evitar que la hospedería se venda a un señor del lugar
!secrets | learn which local clerk sells the names of foreign traders || saber qué escribiente local vende los nombres de los comerciantes extranjeros
# faith
faith | build a small shrine to the saints of the homeland || levantar una pequeña capilla a los santos de la patria
faith | invite a priest from the homeland to bless the community || invitar a un sacerdote de la patria para bendecir a la comunidad
faith | keep the old feast days even when they fall on a working day || guardar las viejas fiestas aunque caigan en día de trabajo
faith | make peace between the community and the local temple || hacer las paces entre la comunidad y el templo local
faith | answer a preacher who calls the newcomers unclean || responder a un predicador que llama impuros a los recién llegados
# secrets
secrets | keep the names of the members from any official who would tax them || ocultar los nombres de los socios a cualquier funcionario que quiera gravarlos
secrets | find out who among the locals wishes the community to leave || averiguar quién entre los vecinos desea que la comunidad se marche
!secrets | pass letters across the border without the lord's men reading them || pasar cartas por la frontera sin que los hombres del señor las lean
!secrets | hide a fugitive from the homeland in a cellar of the community || esconder a un fugitivo de la patria en un sótano de la comunidad
!secrets | learn what the lord plans to do about foreign traders || saber qué piensa hacer el señor con los comerciantes extranjeros
secrets | keep the community's old songs and recipes within the community || reservar para la propia comunidad las viejas canciones y recetas

[foreigners methods]
speaking the old tongue at table and the local one in the street || hablando la lengua vieja en la mesa y la local en la calle
gathering in the lodging house on every feast day of the homeland || reuniéndose en la hospedería en cada fiesta de la patria
cooking the dishes of the old country for the curious neighbours || cocinando los platos del país de origen para los vecinos curiosos
choosing a spokesperson who speaks the local tongue well || eligiendo a un portavoz que hable bien la lengua del lugar
writing to the homeland by every caravan that leaves || escribiendo a la patria con cada caravana que sale
offering the first night's bed to any traveller from home || ofreciendo la primera noche de cama a cualquier viajero de la patria
settling quarrels among members before the local judge hears them || zanjando disputas entre socios antes de que las oiga el juez local
paying for the funeral of any member who dies poor || pagando el funeral de todo socio que muere pobre
inviting the local priests to share a meal || invitando a los sacerdotes del lugar a compartir una comida
teaching the local children a few words of the old tongue || enseñando a los niños del lugar unas palabras de la lengua vieja
sending gifts to the lord on every great day || enviando regalos al señor en cada gran día
wearing a small badge of the homeland on feast days || llevando una pequeña insignia de la patria en los días de fiesta
translating the contracts of members for a small fee || traduciendo los contratos de los socios por una pequeña cantidad
keeping a book of all the names and places of the families left behind || llevando un libro con los nombres y lugares de las familias que se quedaron
holding a yearly feast open to the whole town || celebrando cada año una fiesta abierta a todo el pueblo
sharing news from the road before anyone else hears it || compartiendo las noticias del camino antes de que las sepa nadie más
raising a small purse for any member in trouble with the law || reuniendo una bolsa para cualquier socio que tenga problemas con la ley
telling the old tales of the homeland to anyone who will listen || contando las viejas historias de la patria a quien quiera escuchar
hiring a local advocate to speak for the community || contratando a un abogado local para que hable por la comunidad
marking the houses of members so that guests find them easily || marcando las casas de los socios para que los huéspedes las encuentren fácilmente
trading favours with the local watch and the local tax collector || intercambiando favores con la guardia local y con el recaudador local
offering to buy the goods that the locals cannot sell || ofreciéndose a comprar las mercancías que los del lugar no logran vender
paying quietly the fines of members who break a local rule they did not know || pagando en silencio las multas de los socios que rompen una norma local que no conocían
bringing a gift of the homeland whenever visiting a local house || llevando un obsequio de la patria siempre que visita una casa del lugar
keeping the old marriage customs without offending the locals || guardando las viejas costumbres de boda sin ofender a los del lugar
giving shelter to a traveller who lost everything on the road || dando cobijo a un viajero que lo perdió todo en el camino
letting the elders speak first and the young translate || dejando hablar primero a los ancianos y traduciendo los jóvenes
writing the law of the town in the old tongue for the members || escribiendo la ley del pueblo en la lengua vieja para los socios
asking the locals to explain their customs, and learning them || pidiendo a los del lugar que expliquen sus costumbres y aprendiéndolas
accepting only members who can find two others to vouch for them || aceptando solo a socios que encuentren a dos más que respondan por ellos
passing the last coin of a fund to the poorest member || pasando la última moneda de un fondo al socio más pobre
meeting on the same night every month in the same place || reuniéndose la misma noche de cada mes en el mismo lugar
paying a local boy to carry messages between the houses || pagando a un chico del lugar para llevar mensajes entre las casas
waiting for the right moment to ask the lord for a favour || esperando el momento oportuno para pedir un favor al señor
singing a song from home at the end of every meeting || cantando una canción de casa al final de cada reunión
helping the locals in a fire or flood to earn their regard || ayudando a los vecinos en un incendio o una inundación para ganarse su aprecio
sending the cleverest child to learn the local law || mandando al niño más listo a aprender la ley local
using the old tongue for secrets and the new for business || usando la lengua vieja para los secretos y la nueva para los negocios
keeping a list of the trades that need hands from the homeland || llevando una lista de los oficios que necesitan manos de la patria
making the sign of the homeland on the doorpost at night || marcando la señal de la patria en el dintel por la noche

[widows phrase]
a circle of widows || un círculo de viudas

[widows names]
The Black Veil Circle || El Círculo del Velo Negro
The Widows of the Long Table || Las Viudas de la Mesa Larga
The Mourning Sisters || Las Hermanas del Luto
The Candle and Ring Society || La Sociedad de la Vela y el Anillo
The Ladies of the Empty Chair || Las Damas de la Silla Vacía
The Keepers of the Last Will || Las Guardianas de la Última Voluntad
The Sisters of the Second Spring || Las Hermanas de la Segunda Primavera
The Grey Shawls || Los Chales Grises
The Widows' Hearth || El Hogar de las Viudas
The Thimble and Thread Circle || El Círculo del Dedal y el Hilo
The Hands That Remember || Las Manos que Recuerdan
The Quiet Mistresses || Las Señoras Calladas
The Circle of the Faded Rose || El Círculo de la Rosa Marchita
The Sisters of the Open Door || Las Hermanas de la Puerta Abierta
The Dowry Keepers || Las Guardianas de las Dotes
The Patient Wives of Absent Men || Las Esposas Pacientes de los Hombres Ausentes
The Tea and Ledger Society || La Sociedad del Té y el Libro de Cuentas
The Veiled Council || El Consejo Velado
The Mothers of the Parish || Las Madres de la Parroquia
The Widows' Pledge || La Promesa de las Viudas
The Keys and Candles || Las Llaves y las Velas
The Lamp in the Window || La Lámpara de la Ventana
The Sisters of the Folded Hands || Las Hermanas de las Manos Juntas
The Fireside Circle || El Círculo del Fuego del Hogar
The Mourners' Table || La Mesa de las Plañideras
The Ribbons of Grey || Las Cintas Grises
The Gossip and Grace Society || La Sociedad del Cotilleo y la Gracia
The Black Thread Circle || El Círculo del Hilo Negro
The Ladies of the Late Hour || Las Damas de la Hora Tardía
The Heirs' Guardians || Las Tutoras de los Herederos
The Seven Winters Circle || El Círculo de los Siete Inviernos
The Rosewater Circle || El Círculo del Agua de Rosas
The Old Hearts Sisterhood || La Hermandad de los Viejos Corazones
The Widow Wardens || Las Guardianas Viudas
The Mending Circle || El Círculo del Remiendo
The Sisters of the Quiet Grave || Las Hermanas de la Tumba Callada
The Lace Cap Council || El Consejo de la Cofia de Encaje
The Wise Mistresses of the House || Las Sabias Señoras de la Casa
The Penny and Prayer Circle || El Círculo del Penique y la Oración
The Lonely Chairs || Las Sillas Solitarias

[widows]
# folk
folk | help a widow with no kin to feed the children || ayudar a una viuda sin parientes que den de comer a los niños
folk | make sure that every widow has a seat at the festival table || procurar que cada viuda tenga un sitio en la mesa de la fiesta
folk | teach the girls a trade so that they never depend on a husband || enseñar un oficio a las muchachas para que nunca dependan de un marido
folk | sit with the dying and speak the last words of comfort || acompañar a los moribundos y decirles las últimas palabras de consuelo
folk | find a roof for a widow thrown out of the late husband's house || encontrar un techo para una viuda echada de la casa del marido difunto
folk | arrange a good match for the young widow who wishes it || arreglar un buen casamiento para la joven viuda que lo desee
folk | bring the old and lonely a hot meal once a week || llevar una comida caliente a los viejos y solitarios una vez por semana
!folk | break up a marriage that an unkind husband will not end || deshacer un matrimonio que un marido cruel no quiere terminar
# money
money | win the pension that the lord promised to the widows of the lord's soldiers || conseguir la pensión que el señor prometió a las viudas de sus soldados
money | protect a widow's dowry from the creditors of the late husband || proteger la dote de una viuda de los acreedores del marido difunto
money | run the small trade that the late husband left without losing it || sacar adelante el pequeño negocio que dejó su marido sin perderlo
money | raise a fund to lend to widows at fair rates || reunir un fondo para prestar a las viudas a intereses justos
money | stop the relatives from taking the inheritance of the children || impedir que los parientes se queden con la herencia de los hijos
money | settle the debts of a dead husband without ruin || saldar las deudas de un marido muerto sin llegar a la ruina
money | win the right to carry on a craft under the late husband's name || ganar el derecho a continuar un oficio bajo el nombre del marido difunto
!money | take a share of the profits of the husband's partner who owes the family || quedarse con una parte de las ganancias del socio del marido que debe algo a la familia
land | keep the house and the garden that the widow was born in || conservar la casa y el huerto donde nació la viuda
land | win back the strip of field that the family lost with a death || recuperar la franja de campo que la familia perdió con una muerte
land | stop the brothers of a dead man from taking the children's farm || impedir que los hermanos de un difunto se queden con la granja de los hijos
land | win the right to keep sheep on the common as the men do || ganar el derecho a tener ovejas en el común igual que los hombres
land | divide the land of a dead husband fairly among the heirs || repartir las tierras de un marido difunto de forma justa entre los herederos
land | save a small plot to grow herbs and vegetables for the poor || reservar un pequeño huerto para cultivar hierbas y verduras para los pobres
!land | prove that a neighbour moved the boundary stone while the widow grieved || probar que un vecino movió el mojón mientras la viuda estaba de luto
!order | have a man who cheats the widows driven out of the settlement || hacer expulsar del lugar a un hombre que estafa a las viudas
# secrets
secrets | keep the secrets that the dead entrusted to their wives || guardar los secretos que los muertos confiaron a sus esposas
secrets | find out the real cause of a husband's death || averiguar la causa real de la muerte de un marido
secrets | learn what the late husband hid in the cellar || saber qué escondió el marido difunto en la bodega
secrets | keep quiet an old scandal of a good family || callar un viejo escándalo de una buena familia
secrets | learn who is the father of the child of a young widow || saber quién es el padre del hijo de una joven viuda
secrets | read the will before it is read in public || leer el testamento antes de que se lea en público
!secrets | find a debt that a powerful man would pay to hide || descubrir una deuda que un hombre poderoso pagaría por ocultar
!secrets | hide the proof that a death was not an accident || esconder la prueba de que una muerte no fue un accidente
# order
order | settle the quarrels of the family through the circle instead of the watch || zanjar las disputas de la familia por medio del círculo en vez de la guardia
order | see that no will is forged or changed after a death || procurar que ningún testamento se falsifique o se cambie tras una muerte
order | rule on who may speak at the mourning table first || decidir quién habla primero en la mesa del duelo
order | make the circle the court of last resort among the families || hacer del círculo el tribunal de última instancia entre las familias
order | stop gossip from ruining a girl before the wedding || impedir que el cotilleo arruine a una muchacha antes de la boda
order | keep a register of who has been wed, widowed and left a debt || llevar un registro de quién se ha casado, enviudado y dejado una deuda
order | set rules for how long a widow is bound to mourning || fijar reglas sobre cuánto tiempo debe guardar luto una viuda
# faith
faith | pray for the souls of every husband of the circle || rezar por las almas de cada marido del círculo
faith | light a candle at the shrine each evening for the lost || encender una vela en el santuario cada atardecer por los perdidos
faith | keep the graves of the circle's dead tidy and in flower || mantener cuidadas y con flores las tumbas de los muertos del círculo
faith | mark the day of each husband's death with a small feast || marcar el día de la muerte de cada marido con una pequeña fiesta
faith | ask the priests for a charity that they have forgotten || pedir a los sacerdotes una caridad que han olvidado
faith | stop a priest from taking too much for a burial || impedir que un sacerdote cobre demasiado por un entierro
faith | keep the vow of faith that the circle made long ago || mantener el voto de fe que hizo el círculo hace mucho tiempo

[widows methods]
meeting in the parlour of the eldest member each week || reuniéndose cada semana en el salón de la socia más anciana
sewing together as the news of the week passes between them || cosiendo en compañía mientras corren entre ellas las noticias de la semana
visiting every new widow on the third day after the burial || visitando a cada viuda nueva al tercer día del entierro
bringing a pot of food to a house in mourning || llevando una olla de comida a una casa en duelo
wearing a grey ribbon to mark the circle || llevando una cinta gris como señal del círculo
sharing the cost of a good lawyer in a dispute over an inheritance || repartiendo el coste de un buen abogado en una disputa de herencia
speaking for a widow before the council when fear keeps the widow silent || hablando por una viuda ante el consejo cuando el miedo la mantiene callada
writing a will for the widow who cannot write || redactando un testamento para la viuda que no sabe escribir
keeping a list of every promise the dead left unfulfilled || guardando una lista de cada promesa que los muertos dejaron sin cumplir
lending a spare room to a widow in need for a season || prestando una habitación libre a una viuda necesitada durante una estación
passing the news of the town from window to window || pasando las noticias del pueblo de ventana en ventana
reading the old letters of the dead husbands aloud || leyendo en voz alta las viejas cartas de los maridos difuntos
making the family look through the accounts in front of the circle || haciendo que la familia revise las cuentas ante el círculo
sending a delegation of grey haired women to a quarrelling house || enviando una delegación de mujeres canosas a una casa que riñe
taking tea at an hour that suits their talk || tomando el té a una hora que conviene a sus conversaciones
asking the priest to speak a word for a widow in need || pidiendo al sacerdote que diga una palabra a favor de una viuda necesitada
sitting together at the back of every funeral || sentándose en grupo al fondo de cada funeral
mending the clothes of the poor for nothing || remendando gratis la ropa de los pobres
paying a debt in secret so that a family keeps its name || pagando una deuda en secreto para que una familia conserve su nombre
keeping the keys to the cellar of a house in mourning || guardando las llaves de la bodega de una casa en duelo
setting out a plate for the dead at the feast of the year's end || poniendo un plato para los muertos en la fiesta de fin de año
knocking on the door of a house where the lamp is not lit || llamando a la puerta de una casa donde la lámpara no está encendida
pressing a coin into the hand of a child who has lost a parent || poniendo una moneda en la mano de un niño que ha perdido a un padre
sharing the work of laying out the dead || compartiendo el trabajo de amortajar a los muertos
visiting the ones who never come to the meetings || visitando a las que nunca vienen a las reuniones
telling a story of a dead husband in the kindest light || contando una historia de un marido difunto bajo la luz más amable
writing a petition and signing it with every name || redactando una petición y firmándola con todos los nombres
letting the oldest member settle a tie with the final word || dejando que la socia más anciana zanje un empate con la última palabra
looking over the account books of a failing family business || revisando los libros de cuentas de un negocio familiar en apuros
raising a loud complaint at the door of a harsh creditor || presentando una queja a voces en la puerta de un acreedor duro
weaving a story of virtue around a young widow's name || tejiendo una historia de virtud en torno al nombre de una viuda joven
passing a hat for the burial of a pauper || pasando el sombrero para el entierro de un indigente
teaching each other to read the small print of a contract || enseñándose unas a otras a leer la letra pequeña de un contrato
walking in a grey line behind the coffin || caminando en fila gris tras el ataúd
keeping the circle's purse in a locked box under a bed || guardando la bolsa del círculo en una caja cerrada bajo una cama
whispering a warning to a girl about to marry a bad man || susurrando una advertencia a una muchacha que va a casarse con un mal hombre
inviting a rich widow to pay for the next supper || invitando a una viuda rica a pagar la próxima cena
speaking with one voice when the circle has decided || hablando con una sola voz cuando el círculo ha decidido
keeping a store of black cloth for the unexpected || guardando una reserva de tela negra para lo inesperado
remembering the name and day of every husband lost || recordando el nombre y el día de cada marido perdido
[duellists phrase]
a school of duellists || una escuela de duelistas

[duellists names]
The School of the Silver Point || La Escuela de la Punta de Plata
The Brothers of the Third Parry || Los Hermanos de la Tercera Parada
The Masters of the Quick Blade || Los Maestros de la Hoja Veloz
The Order of the Open Guard || La Orden de la Guardia Abierta
The Fencing Fellowship of Old Varro || La Cofradía de Esgrima del Viejo Varro
The Lunge and Riposte Society || La Sociedad del Ataque y la Réplica
The Honour Blades || Las Hojas del Honor
The Dawn Duellists || Los Duelistas del Alba
The Grey Foil Masters || Los Maestros del Florete Gris
The Brotherhood of the Hand and Eye || La Hermandad de la Mano y el Ojo
The Disciples of the Steel Line || Los Discípulos de la Línea de Acero
The Guardians of the Gentle Art || Los Guardianes del Arte Gentil
The Cold Steel Circle || El Círculo del Acero Frío
The Sword Hand Brotherhood || La Hermandad de la Mano de Espada
The Pupils of the Last Master || Los Alumnos del Último Maestro
The Company of the Bared Blade || La Compañía de la Hoja Desnuda
The Practice Floor Society || La Sociedad del Suelo de Práctica
The Gentlemen of the Thrust || Los Caballeros de la Estocada
The Feint and Flourish || La Finta y el Floreo
The Blade and Ribbon Order || La Orden de la Hoja y la Cinta
The Quick and the Quiet || Los Rápidos y los Callados
The Ring of Honest Steel || El Círculo del Acero Honrado
The Masters of the Measure || Los Maestros de la Medida
The Sons of the Broken Sword || Los Hijos de la Espada Rota
The Fellows of the Wooden Foil || Los Compañeros del Florete de Madera
The Duelling Brotherhood of the Dawn Mist || La Hermandad de Duelo de la Niebla del Alba
The Blades of Good Name || Las Hojas del Buen Nombre
The Second Lunge || La Segunda Estocada
The Salute and the Stroke || El Saludo y la Estocada
The Sabre Brotherhood || La Hermandad del Sable
The School of the Smiling Edge || La Escuela del Filo Sonriente
The Order of the White Glove || La Orden del Guante Blanco
The Champions of the Open Field || Los Campeones del Campo Abierto
The Footwork Society || La Sociedad del Juego de Pies
The Heirs of Master Corvin || Los Herederos del Maestro Corvin
The Bare Knuckle Gentlemen || Los Caballeros de los Puños Desnudos
The Seconds' Table || La Mesa de los Padrinos
The Duellists of the Last Word || Los Duelistas de la Última Palabra
The Pale Edge Brotherhood || La Hermandad del Filo Pálido
The Steel and Silk Fellowship || La Cofradía del Acero y la Seda

[duellists]
# order
order | settle every dispute of honour in the school before it becomes a brawl || zanjar cada disputa de honor en la escuela antes de que se vuelva una riña
order | write the rules of a fair duel so that no one is murdered || redactar las reglas de un duelo justo para que nadie sea asesinado
order | keep the pupils from fighting in the street with live blades || impedir que los alumnos peleen en la calle con filo de verdad
order | win the lord's leave to hold duels at dawn on a fixed ground || ganar el permiso del señor para celebrar duelos al alba en un lugar fijo
order | make sure that a duel always has two seconds and a witness || procurar que un duelo tenga siempre dos padrinos y un testigo
order | make the school the only judge of a quarrel among its pupils || hacer de la escuela el único juez de las disputas entre sus alumnos
order | stop a duel to the death when the cause is only drink || detener un duelo a muerte cuando la causa es solo la bebida
!order | strike down a rival master in a duel that looks like a quarrel || abatir a un maestro rival en un duelo que parezca una disputa
# folk
folk | win the cheers of the whole place with a famous public bout || ganarse los vítores de todo el lugar con un célebre combate público
folk | teach the poor boys of the place to fight for free on one day a week || enseñar a los chicos pobres del lugar a pelear gratis un día a la semana
folk | defend a weaker person who has been insulted by a bully || defender a una persona más débil insultada por un matón
folk | be known as the school where the best fighters are made || ser conocidos como la escuela donde se forman los mejores luchadores
folk | give the young a place to spend their strength and their pride || dar a los jóvenes un lugar donde gastar su fuerza y su orgullo
folk | have a champion at every feast to take part in the contest || tener un campeón en cada fiesta que participe en el concurso
folk | honour the old duellists who can no longer lift a blade || honrar a los viejos duelistas que ya no pueden levantar una hoja
!folk | humble a proud noble before the whole crowd on the green || humillar a un noble orgulloso ante toda la multitud en la pradera
# money
money | win a rich noble as a patron who will pay for new blades || ganar a un noble rico como mecenas que pague hojas nuevas
money | raise the fee for lessons now that the school's name is known || subir la cuota de las lecciones ahora que el nombre de la escuela es conocido
money | take bets on the great bout of the year || aceptar apuestas en el gran combate del año
money | hire out the best pupils as bodyguards to rich travellers || alquilar a los mejores alumnos como escoltas a viajeros ricos
money | pay off the debts of a master who has fallen on hard times || pagar las deudas de un maestro que ha caído en desgracia
money | sell good blades to the young who cannot yet afford them || vender buenas hojas a los jóvenes que aún no pueden permitírselas
money | win a prize purse in the festival tournament || ganar una bolsa de premio en el torneo de la fiesta
!money | rig a duel so that the favourite loses and the school wins the bets || amañar un duelo para que pierda el favorito y la escuela gane las apuestas
# land
land | win a patch of level ground for a permanent practice yard || ganar un trozo de terreno llano para un patio de práctica permanente
land | defend the border of a neighbour's land against a rival's claim by a duel || defender el lindero de las tierras de un vecino contra la reclamación de un rival mediante un duelo
land | settle the question of a disputed field by a bout between champions || zanjar la cuestión de un campo disputado con un combate entre campeones
land | train the sons of the farmers to defend their own fields || adiestrar a los hijos de los granjeros para defender sus propios campos
land | win the grant of a field where no one else may fight || conseguir la concesión de un campo donde nadie más pueda pelear
land | carry the school's fame to the neighbouring settlements || llevar la fama de la escuela a los lugares vecinos
land | find a place for a second branch of the school beyond the edge of the place || hallar un sitio para una segunda sede de la escuela más allá del borde del lugar
# faith
faith | pray for the safe return of a pupil on the morning of a duel || rezar por el regreso sano y salvo de un alumno la mañana de un duelo
faith | bless the blades of every graduate at the shrine || bendecir las hojas de cada graduado en el santuario
faith | follow the old code that forbids striking a downed man || seguir el viejo código que prohíbe golpear a un hombre caído
faith | ask the priests to lift the ban on duels for the sake of honour || pedir a los sacerdotes que levanten la prohibición de los duelos por el honor
faith | put the sword of a dead master on the temple wall || colocar la espada de un maestro muerto en la pared del templo
faith | swear every pupil to fight only in a just cause || hacer jurar a cada alumno que solo luchará por una causa justa
faith | pay for the funeral of a pupil killed in a bout || pagar el funeral de un alumno muerto en un combate
# secrets
secrets | keep the secret thrust of the school from every other master || guardar el golpe secreto de la escuela de todos los demás maestros
!secrets | learn how a rival master wins every one of the rival's bouts || saber cómo un maestro rival gana todos los combates
secrets | find out who among the pupils has sold the school's tricks || descubrir quién entre los alumnos ha vendido los trucos de la escuela
secrets | keep quiet who really killed a man in the last duel || callar quién mató de verdad a un hombre en el último duelo
secrets | keep the master's old injury hidden so that no one will issue a challenge || ocultar la vieja herida del maestro para que nadie lance un desafío
!secrets | tamper with a rival's blade so that it breaks at the worst moment || manipular la hoja de un rival para que se rompa en el peor momento
!secrets | pay a servant to spy on a rival school's practice || pagar a un criado para espiar la práctica de una escuela rival

[duellists methods]
drilling the pupils on the practice floor before sunrise || adiestrando a los alumnos en el suelo de práctica antes de salir el sol
fighting with wooden blades before any steel is drawn || peleando con hojas de madera antes de desenvainar el acero
asking for a challenge to be put in writing || pidiendo que un desafío se ponga por escrito
sending a pair of seconds to speak for the injured party || enviando una pareja de padrinos para hablar por la parte ofendida
posting a list of the best duellists on the school door || colgando en la puerta de la escuela una lista de los mejores duelistas
sharpening and oiling every blade by hand || afilando y engrasando a mano cada hoja
demonstrating a feint in front of the festival crowd || mostrando una finta ante la multitud de la fiesta
keeping a book of every duel and its outcome || llevando un libro de cada duelo y su resultado
bowing deeply to every opponent before and after the bout || saludando con una gran reverencia a cada rival antes y después del combate
walking the ground at dawn to look for loose stones || recorriendo el terreno al alba en busca de piedras sueltas
choosing the weapon by the lot of a coin || eligiendo el arma por sorteo con una moneda
settling the quarrel with first blood rather than death || zanjando la disputa a primera sangre y no a muerte
wearing a white glove as the sign of the school || llevando un guante blanco como señal de la escuela
insisting that an insult be answered with words first || insistiendo en que un insulto se conteste primero con palabras
demanding an apology in front of witnesses || exigiendo una disculpa ante testigos
making the youngest pupil carry the master's blade || haciendo que el alumno más joven lleve la hoja del maestro
repairing the old practice dummies each season || reparando cada temporada los viejos maniquíes de práctica
challenging a rival master to a friendly match || retando a un maestro rival a un combate amistoso
inviting the nobles to watch the end of the year bout || invitando a los nobles a ver el combate de fin de año
teaching posture and breath before any blow || enseñando postura y respiración antes de cualquier golpe
holding a grudge for decades and a drink for an hour || guardando un rencor durante décadas y una copa durante una hora
sending the loser of a bout home with a bandage and a meal || mandando a casa al perdedor de un combate con una venda y una comida
writing letters of introduction for graduating pupils || escribiendo cartas de presentación para los alumnos que se gradúan
repeating the old rules of a duel before every fight || repitiendo las viejas reglas de un duelo antes de cada pelea
keeping the school's oldest blade over the door || manteniendo la hoja más antigua de la escuela sobre la puerta
testing a new pupil by making the newcomer stand still under a blade || probando a un alumno nuevo haciendo que se quede quieto bajo una hoja
fixing the day and hour so that the whole place can attend || fijando el día y la hora para que todo el lugar pueda asistir
covering a pupil's debts for a good performance || cubriendo las deudas de un alumno por una buena actuación
treating the wounded of both sides after a bout || atendiendo a los heridos de ambos bandos tras un combate
leaving a glove on the doorstep of a man who gave offence || dejando un guante en el umbral de un hombre que ofendió
wagering a month's pay on a trusted student || apostando la paga de un mes por un alumno de confianza
keeping a rival's weakness in a small notebook || guardando en un cuaderno pequeño la debilidad de un rival
giving a pupil a nickname after the first bout || poniendo un apodo a un alumno tras su primer combate
holding a practice bout between two old friends to show the way || organizando un combate de práctica entre dos viejos amigos para mostrar el camino
refusing a fight with a man who is drunk || rechazando una pelea con un hombre que está borracho
washing the blood from the floor with sand and vinegar || lavando la sangre del suelo con arena y vinagre
telling and retelling the story of the famous bout || contando y volviendo a contar la historia del célebre combate
making the pupils swear the oath at the end of each year || haciendo jurar a los alumnos el juramento al final de cada año
carrying a spare blade to lend to an unarmed opponent || llevando una hoja de repuesto para prestar a un rival desarmado
trading gossip with the seconds of rival schools || intercambiando chismes con los padrinos de escuelas rivales
[pilgrims phrase]
a brotherhood of pilgrims' hosts || una hermandad de hospederos de peregrinos

[pilgrims names]
The Hosts of the Weary Feet || Los Anfitriones de los Pies Cansados
The Brotherhood of the Open Door || La Hermandad de la Puerta Abierta
The Keepers of the Pilgrim's Bed || Los Guardianes del Lecho del Peregrino
The Staff and Scrip Society || La Sociedad del Bastón y el Zurrón
The Hospitallers of the Holy Road || Los Hospitalarios del Camino Santo
The Brothers of the Shell and Staff || Los Hermanos de la Concha y el Bastón
The Bread and Blanket Fellowship || La Cofradía del Pan y la Manta
The Warm Hearth for the Faithful || El Hogar Cálido para los Fieles
The Lamp by the Road || La Lámpara junto al Camino
The Hosts of the Long Walk || Los Hospederos de la Larga Caminata
The Pilgrim's Rest || El Descanso del Peregrino
The Last Mile Hosts || Los Anfitriones de la Última Milla
The Company of the Washed Feet || La Compañía de los Pies Lavados
The Faithful Innkeepers || Los Posaderos Fieles
The Shelter of the Holy Walkers || El Refugio de los Caminantes Santos
The Brothers of the Blessed Meal || Los Hermanos de la Comida Bendita
The Fellowship of the Soft Beds || La Cofradía de las Camas Blandas
The Door at Dusk || La Puerta al Anochecer
The Host and Guest Society || La Sociedad del Anfitrión y el Huésped
The Lanterns of the Pilgrim Way || Los Faroles de la Senda de los Peregrinos
The Fed and Sheltered || Los Alimentados y Cobijados
The Wayfarer's Table || La Mesa del Caminante
The Guardians of the Vigil || Los Guardianes de la Vigilia
The Brotherhood of the Pilgrim Feast || La Hermandad del Banquete del Peregrino
The Salt and Bread Brothers || Los Hermanos de la Sal y el Pan
The Shrine Road Hosts || Los Hospederos del Camino del Santuario
The Host of the Holy Day || El Anfitrión del Día Santo
The Charitable Keys || Las Llaves Caritativas
The Pilgrim's Friends || Los Amigos del Peregrino
The Order of the Footbath || La Orden del Lavapiés
The Kind Roofs || Los Techos Amables
The Company of the Evening Soup || La Compañía de la Sopa de la Tarde
The Fellowship of the Blessed Road || La Cofradía del Camino Bendito
The Holy Day Crowd Keepers || Los Guardianes de la Multitud del Día Santo
The Open Hand Hosts || Los Hospederos de la Mano Abierta
The Brothers of the Pilgrim Fire || Los Hermanos del Fuego del Peregrino
The Cloak and Cup Society || La Sociedad de la Capa y la Copa
The Roadside Hearth || El Hogar del Camino
The Hosts Who Never Close || Los Hospederos que Nunca Cierran
The Mercy and Meal Brotherhood || La Hermandad de la Misericordia y la Comida

[pilgrims]
# faith
faith | give a bed and a meal to every pilgrim who walks the holy road || dar cama y comida a todo peregrino que recorre el camino santo
faith | keep the old custom of washing the feet of the weary traveller || mantener la vieja costumbre de lavar los pies del viajero cansado
faith | show the relic to the pilgrims on the feast day with great ceremony || mostrar la reliquia a los peregrinos el día de fiesta con gran ceremonia
faith | gather the pilgrims for evening prayer before the meal || reunir a los peregrinos para la oración de la tarde antes de la comida
faith | bury with honour any pilgrim who dies in the place || enterrar con honra a cualquier peregrino que muera en el lugar
faith | defend the holy day from those who would make it a mere fair || defender el día santo de quienes lo convertirían en una simple feria
faith | send back a blessing to the holy place with every departing group || enviar una bendición al lugar santo con cada grupo que parte
faith | prove that a wonder claimed by an inn was true || probar que un prodigio atribuido a una posada fue cierto
!faith | spread the tale of a false miracle to draw more guests || difundir la historia de un falso milagro para atraer a más huéspedes
# money
money | fix a fair price for a bed and a meal during the holy season || fijar un precio justo para una cama y una comida durante la temporada santa
money | stop the inns from charging pilgrims double on the feast day || impedir que las posadas cobren el doble a los peregrinos el día de fiesta
money | win a share of the coin the pilgrims leave at the shrine || ganar una parte de la moneda que los peregrinos dejan en el santuario
money | sell small tokens of the holy day at a fair price || vender pequeñas medallas del día santo a un precio justo
money | bring in guests in the empty months of the year || atraer huéspedes en los meses vacíos del año
money | raise a fund for the pilgrims who arrive without a coin || reunir un fondo para los peregrinos que llegan sin una moneda
money | agree a rate with the carters who bring the groups from afar || acordar una tarifa con los carreteros que traen a los grupos de lejos
!money | quietly overcharge the rich pilgrim to feed the poor ones || cobrar de más en silencio al peregrino rico para alimentar a los pobres
# land
land | keep the holy road in good repair from the shrine to the last house || mantener en buen estado el camino santo desde el santuario hasta la última casa
land | win the field beside the road to camp the great crowds on the feast || ganar el campo junto al camino para acampar a las grandes multitudes en la fiesta
land | build a new hostel on the way where pilgrims have died of cold || levantar un nuevo albergue en el camino donde los peregrinos han muerto de frío
land | mark the safest path with a stone every few miles || señalar el sendero más seguro con una piedra cada pocas millas
land | share the use of a spring with the villagers on the feast days || compartir el uso de un manantial con los vecinos en los días de fiesta
land | keep the lord from taking the fields where the pilgrims sleep || impedir que el señor se quede con los campos donde duermen los peregrinos
land | plant fruit trees along the road for those who walk it || plantar árboles frutales a lo largo del camino para quienes lo recorren
# order
order | keep the pilgrim crowds in good order on the holy day || mantener en buen orden a las multitudes de peregrinos el día santo
order | make each inn take its turn to house the poorest guests || hacer que cada posada acoja por turno a los huéspedes más pobres
order | keep a register of every group and the day it arrived || llevar un registro de cada grupo y del día que llegó
order | warn the pilgrims against thieves who prey on the weary || advertir a los peregrinos contra los ladrones que acechan a los cansados
order | stop the fighting over beds on the busiest night of the year || acabar con las peleas por las camas en la noche más concurrida del año
order | teach the new hosts the rules of the brotherhood || enseñar las reglas de la hermandad a los nuevos anfitriones
order | make sure the sick are kept apart from the rest || procurar que los enfermos se mantengan separados del resto
!order | run out a rival inn that steals pilgrims by false promises || echar a una posada rival que roba peregrinos con falsas promesas
# secrets
!secrets | learn which pilgrims are nobles in disguise || saber qué peregrinos son nobles disfrazados
secrets | find out who among the guests is a thief using the holy walk as cover || descubrir quién entre los huéspedes es un ladrón que usa la peregrinación como tapadera
secrets | keep the identity of a runaway who hides among the pilgrims || mantener la identidad de un fugitivo que se oculta entre los peregrinos
secrets | learn the true reason a famous pilgrim walks the road || saber la verdadera razón por la que un peregrino famoso recorre el camino
secrets | hide that the famous relic of the place is a copy || ocultar que la célebre reliquia del lugar es una copia
!secrets | read the letters that pilgrims leave with the hosts || leer las cartas que los peregrinos dejan con los anfitriones
!secrets | pass on to a patron the confessions of the pilgrims overheard at night || pasar a un patrón las confesiones de los peregrinos oídas por la noche
# folk
folk | welcome every stranger as a guest and not as a burden || acoger a cada forastero como un invitado y no como una carga
folk | carry the sick pilgrims to the healer and care for them there || llevar a los peregrinos enfermos al sanador y cuidarlos allí
folk | send the children to guide the pilgrims through the last stretch || enviar a los niños a guiar a los peregrinos en el último tramo
folk | share the feast day meal with the poor of the place and the pilgrims || compartir la comida de la fiesta con los pobres del lugar y los peregrinos
folk | trade the stories of the road for a hot soup by the fire || intercambiar las historias del camino por una sopa caliente junto al fuego
folk | find the family of a pilgrim who has died far from home || encontrar a la familia de un peregrino que ha muerto lejos de casa
folk | lend a pair of sandals to a pilgrim whose feet are bleeding || prestar unas sandalias a un peregrino que tiene los pies sangrando

[pilgrims methods]
ringing a bell at dusk to guide the last pilgrims home || tocando una campana al anochecer para guiar a casa a los últimos peregrinos
washing and bandaging the feet of every arrival || lavando y vendando los pies de cada recién llegado
serving a thick soup from a great pot in the yard || sirviendo una sopa espesa de un gran caldero en el patio
laying straw beds in every barn when the crowd comes || tendiendo camas de paja en cada granero cuando llega la multitud
drawing a chalk mark on the door of a house with room to spare || dibujando una marca de tiza en la puerta de una casa con sitio de sobra
telling every group the tale of the holy place by the fire || contando a cada grupo la historia del lugar santo junto al fuego
sending the youngest to meet the pilgrims on the road || enviando a los más jóvenes a recibir a los peregrinos en el camino
writing the names of the pilgrims in a book of mercy || anotando los nombres de los peregrinos en un libro de misericordia
lending cloaks and blankets in the cold season || prestando capas y mantas en la estación fría
singing the old pilgrim songs at the evening table || cantando las viejas canciones de los peregrinos en la mesa de la tarde
dividing the crowd among the houses by lot || repartiendo a la multitud entre las casas por sorteo
pointing out the road and its dangers on a rough map || señalando el camino y sus peligros en un mapa tosco
sharing the cost of a feast day among all the hosts || repartiendo el coste del día de fiesta entre todos los anfitriones
laying out hot water and clean cloth at every door || dejando agua caliente y paños limpios en cada puerta
asking each pilgrim to say a prayer for the hosts of the place || pidiendo a cada peregrino que rece por los anfitriones del lugar
selling a small token to remember the road || vendiendo una pequeña medalla para recordar el camino
keeping a candle lit in the window through the holy season || manteniendo una vela encendida en la ventana durante toda la temporada santa
scolding the inns that water down the wine || regañando a las posadas que aguan el vino
mending the worn sandals of the poorest guests for free || remendando gratis las sandalias gastadas de los huéspedes más pobres
calling a meeting at the first sign of a bad season || convocando una reunión al primer signo de una mala temporada
settling each complaint with a hearty meal and a handshake || zanjando cada queja con una buena comida y un apretón de manos
paying a boy to carry water to the weary at the edge of the place || pagando a un chico para llevar agua a los cansados en el borde del lugar
leading a procession of lamps to the shrine on the eve of the holy day || guiando una procesión de lámparas hasta el santuario en la víspera del día santo
sharing a loaf at the table with the most unlikely guest || compartiendo una hogaza en la mesa con el huésped más inesperado
listening to the old pilgrims tell of the wonders on the road || escuchando a los viejos peregrinos contar los prodigios del camino
reciting a blessing for the sick while changing the bandage || recitando una bendición para los enfermos mientras cambian la venda
keeping an extra pot of soup on the fire all night || manteniendo al fuego una olla de sopa de más toda la noche
staying at the door and counting those who arrive || quedándose en la puerta y contando a los que llegan
asking the local priest to bless each group before it leaves || pidiendo al sacerdote local que bendiga a cada grupo antes de que parta
trading bed linen with the other hosts when a crowd arrives || intercambiando ropa de cama con los otros anfitriones cuando llega una multitud
sending news of the road to the next house on the way || enviando noticias del camino a la siguiente casa del trayecto
giving the pilgrim who is ill the best bed in the house || dando al peregrino enfermo la mejor cama de la casa
recording the wonders claimed by the pilgrims with a doubtful eye || anotando con ojo dudoso los prodigios que cuentan los peregrinos
hiding the best wine for the feast day only || escondiendo el mejor vino solo para el día de fiesta
helping the aged pilgrims up the last hill with a strong arm || ayudando a los peregrinos ancianos a subir la última cuesta con un brazo fuerte
hanging a lantern on the highest post of the road || colgando un farol en el poste más alto del camino
sweeping the yard and airing the rooms before every group || barriendo el patio y aireando las habitaciones antes de cada grupo
leaving the door unlatched through the whole holy season || dejando la puerta sin pasador durante toda la temporada santa
pouring a cup of wine for the one who finished the walk || sirviendo una copa de vino al que ha terminado el camino
carrying the heavy bags of the aged guests up the stairs || llevando los bultos pesados de los huéspedes ancianos por las escaleras
[loyalists phrase]
a party of the old dynasty's loyalists || un partido de leales a la antigua dinastía

[loyalists names]
The Faithful to the Old Line || Los Fieles a la Vieja Estirpe
The Sons of the Old Crown || Los Hijos de la Vieja Corona
The Hidden Banner || El Estandarte Oculto
The Toast of the Absent King || El Brindis del Rey Ausente
The Society of the Faded Portrait || La Sociedad del Retrato Descolorido
The Ever Loyal || Los Siempre Leales
The Keepers of the Old Oath || Los Guardianes del Viejo Juramento
The Brothers of the Broken Crown || Los Hermanos de la Corona Rota
The Rightful Heirs' Friends || Los Amigos de los Herederos Legítimos
The White Rose Circle || El Círculo de la Rosa Blanca
The Remembrancers || Los Rememoradores
The Old Colours || Los Viejos Colores
The Gold Thread Fellowship || La Hermandad del Hilo de Oro
The Last Vow || El Último Voto
The Silent Standard || El Pendón Silencioso
The Gentlemen of the Lost Cause || Los Caballeros de la Causa Perdida
The Order of the Seventh Candle || La Orden de la Séptima Vela
The True Blood Society || La Sociedad de la Sangre Auténtica
The Faithful Remnant || El Remanente Fiel
The Wine and Sword Club || El Club del Vino y la Espada
The Hall of Old Memories || El Salón de los Viejos Recuerdos
The Lion's Faithful || Los Fieles del León
The Heirs of the Fallen House || Los Herederos de la Casa Caída
The Silver Ring Conspiracy || La Conspiración del Anillo de Plata
The Friends of the Exiled Line || Los Amigos de la Línea Desterrada
The Unforgetting || Los que No Olvidan
The Crown Beyond the Water || La Corona más Allá del Agua
The Order of the Empty Throne || La Orden del Trono Vacío
The Sworn of the Old Day || Los Jurados del Viejo Día
The Banner Keepers || Los Guardabanderas
The Veterans of the Old War || Los Veteranos de la Vieja Guerra
The Dusty Sceptre || El Cetro Polvoriento
The Scarlet Cord || El Cordón Escarlata
The Watchers for the Return || Los Vigías del Regreso
The Brotherhood of the Hidden Seal || La Hermandad del Sello Oculto
The Return Society || La Sociedad del Retorno
The Wearers of the Old Badge || Los Portadores de la Vieja Insignia
The Rightful Cause || La Causa Legítima
The Ancient Allegiance || La Antigua Lealtad
The Memory of the Crown || La Memoria de la Corona
The Old Guard of the House || La Vieja Guardia de la Casa

[loyalists]
# money
money | gather a secret fund to support the rightful heir when the day comes || reunir un fondo secreto para sostener al heredero legítimo cuando llegue el día
money | recover the old rents and revenues that the new rulers have claimed || recuperar las viejas rentas y tributos que los nuevos gobernantes se han apropiado
money | pay the pensions of the old soldiers whom the new regime has forgotten || pagar las pensiones de los viejos soldados a quienes el nuevo régimen ha olvidado
money | buy back the treasures of the old court sold off by the new rulers || recomprar los tesoros de la vieja corte vendidos por los nuevos gobernantes
money | stop the taxes imposed by the new rulers that weigh on the old families || frenar los impuestos de los nuevos gobernantes que pesan sobre las viejas familias
money | find rich friends who still believe in the old line and its cause || encontrar amigos ricos que aún creen en la vieja estirpe y su causa
money | keep the old coinage in circulation as a quiet sign of the true loyalty || mantener en circulación la moneda antigua como una discreta señal de lealtad verdadera
!money | skim a share of the new tax collection to feed the cause in secret || desviar una parte de la recaudación de los nuevos impuestos para alimentar la causa en secreto
# land
land | restore the old lands and titles that were taken from loyal families || restituir las viejas tierras y títulos arrebatados a las familias leales
land | keep the ancestral grounds of the old line safe from the new rulers || proteger las tierras ancestrales de la vieja estirpe frente a los nuevos gobernantes
land | win back the fields that were confiscated after the fall of the old line || recobrar los campos confiscados tras la caída de la vieja estirpe
land | defend the borders as they were drawn in the days of the old line || defender las fronteras tal como se trazaron en tiempos de la vieja estirpe
land | give shelter on loyal land to those who fled the new regime || dar cobijo en tierras leales a quienes huyeron del nuevo régimen
land | make sure that no stranger buys the old family holdings at auction || asegurarse de que ningún forastero compre en subasta las viejas propiedades familiares
land | plant the old emblem on a hill where all can see it from afar || plantar el viejo emblema en una colina donde todos lo vean desde lejos
# faith
faith | keep the old rites of the crown alive in the temples that still remember || mantener vivos los viejos ritos de la corona en los templos que aún los recuerdan
faith | have the priests bless the rightful line again in public ceremonies || lograr que los sacerdotes vuelvan a bendecir la estirpe legítima en ceremonias públicas
faith | honour the tombs of the old rulers with flowers and quiet prayers || honrar las tumbas de los antiguos gobernantes con flores y oraciones discretas
faith | persuade the faithful that the new rulers hold their seat unlawfully || persuadir a los fieles de que los nuevos gobernantes ocupan su sitio sin derecho
faith | keep the sacred relics of the old line out of the new rulers' hands || mantener las reliquias sagradas de la vieja estirpe fuera del alcance de los nuevos gobernantes
faith | swear a holy oath of loyalty at the turning of each year || prestar un juramento sagrado de lealtad al comenzar cada año
# order
order | bring back the old laws that the new rulers have thrown out || devolver las viejas leyes que los nuevos gobernantes han derogado
order | restore the old offices and ranks to the families who once held them || restablecer los viejos cargos y rangos a las familias que los ejercieron
order | make the new rulers respect the old privileges of the loyal houses || obligar a los nuevos gobernantes a respetar los viejos privilegios de las casas leales
order | prepare a quiet network of loyal men for the day the old line returns || preparar una red discreta de hombres leales para el día en que regrese la vieja estirpe
order | train the young men of loyal families in the use of arms || instruir en el manejo de las armas a los jóvenes de las familias leales
order | persuade the guard to look away when the old banner is shown || persuadir a la guardia de que mire hacia otro lado cuando se muestre el viejo estandarte
order | keep order among the hotheads who want to rise too soon || mantener el orden entre los exaltados que quieren alzarse demasiado pronto
!order | plan the downfall of the officer who hunts down the old loyalists || planear la caída del oficial que persigue a los viejos leales
!secrets | bribe a gaoler to let a captured loyalist walk free in the night || sobornar a un carcelero para que deje salir libre de noche a un leal capturado
!land | spread word of a false hiding place to lure the hunters of loyalists away || difundir noticia de un falso escondite para alejar a los cazadores de leales
# secrets
secrets | keep the hiding place of the last heir from every spy and informer || mantener el escondite del último heredero lejos de espías y delatores
secrets | pass messages to the exiled line through a trusted traveller || hacer llegar mensajes a la línea desterrada a través de un viajero de confianza
secrets | hide the old portraits and flags behind false panels and in cellars || ocultar los viejos retratos y banderas tras falsos paneles y en sótanos
secrets | learn who among the new rulers might be won over to the old cause || saber cuál de los nuevos gobernantes podría ganarse para la vieja causa
secrets | spread a code of toasts and signs that only the true loyal understand || difundir un código de brindis y señales que solo los verdaderos leales entienden
secrets | find the last letter of the old ruler that proves the rightful line || hallar la última carta del antiguo gobernante que demuestra quién es el heredero
!secrets | place a loyal clerk inside the office of the new rulers' chancellor || colocar a un escribiente leal en el despacho del canciller de los nuevos gobernantes
!secrets | unmask the informer who sells the names of loyalists to the new rulers || desenmascarar al delator que vende los nombres de los leales a los nuevos gobernantes
# folk
folk | keep alive the songs and stories of the days of the old line || mantener vivas las canciones y relatos de los días de la vieja estirpe
folk | remind the common people that bread was cheaper in the old days || recordar a la gente común que el pan era más barato en los viejos tiempos
folk | help the families of loyal men who were ruined by the new regime || ayudar a las familias de los leales arruinados por el nuevo régimen
folk | gather the old folk who remember the golden age to tell it to the young || reunir a los ancianos que recuerdan la edad dorada para contársela a los jóvenes
folk | win over the common folk with feasts held on the old holy days || ganarse a la gente común con banquetes en los viejos días santos
folk | give the children of the poor the old rhymes about the true line || enseñar a los hijos de los pobres las viejas rimas sobre la estirpe verdadera

[loyalists methods]
raising a glass to the absent heir at every private supper || alzando una copa al heredero ausente en cada cena privada
hanging a faded portrait in a back room guarded by a curtain || colgando un retrato descolorido en una habitación trasera guardada por una cortina
meeting only in the houses of old families that have kept their standing || reuniéndose solo en las casas de viejas familias que han conservado su posición
wearing a small badge of the old colours hidden under the collar || llevando una pequeña insignia de los viejos colores oculta bajo el cuello
passing coded messages inside the lining of a travelling cloak || pasando mensajes cifrados en el forro de una capa de viaje
sending gifts to the exiled line on every feast of the old calendar || enviando regalos a la línea desterrada en cada fiesta del viejo calendario
telling the old stories to children at the fireside in the evening || contando las viejas historias a los niños junto al fuego por la noche
singing a forgotten anthem softly at the end of every meeting || cantando en voz baja un himno olvidado al final de cada reunión
swearing every newcomer on a worn sword that belonged to the old line || haciendo jurar a cada recién llegado sobre una espada gastada de la vieja estirpe
keeping a list of friends in every quarter who can be counted on || llevando una lista de amigos en cada barrio con quienes se puede contar
using the old calendar in private letters and dated receipts || usando el viejo calendario en cartas privadas y recibos fechados
placing a loyal man in every household of influence || colocando a un hombre leal en cada casa de influencia
polishing the old armour in the cellar on the night of the great anniversary || puliendo la vieja armadura en el sótano la noche del gran aniversario
hiding messages inside hollow candlesticks and cracked bottles || escondiendo mensajes dentro de candeleros huecos y botellas rotas
praising the new rulers aloud while mocking them in private || elogiando en voz alta a los nuevos gobernantes mientras se burlan de ellos en privado
visiting the graves of the old rulers on the night of the dead || visitando las tumbas de los antiguos gobernantes la noche de los difuntos
tracing the family trees of every noble to show who is truly loyal || trazando el árbol familiar de cada noble para saber quién es de verdad leal
stitching the old emblem into the hem of a dress or a cloak || cosiendo el viejo emblema en el dobladillo de un vestido o una capa
swapping a ring of silver as the only sign between members || intercambiando un anillo de plata como única señal entre los miembros
organising hunts and feasts that serve as cover for secret talks || organizando cacerías y banquetes que sirven de tapadera para conversaciones secretas
buying the silence of a few key clerks with gifts at midwinter || comprando el silencio de unos cuantos escribientes clave con regalos a mitad del invierno
asking the old soldiers to teach the young the ways of the old guard || pidiendo a los viejos soldados que enseñen a los jóvenes las costumbres de la antigua guardia
using a dull society of retired officers as a front for the cause || usando una aburrida sociedad de oficiales retirados como fachada de la causa
sending a coded song through the streets before any important day || enviando una canción cifrada por las calles antes de cualquier día importante
sharing the news of the exiled heir by word of mouth only || compartiendo las noticias del heredero desterrado solo de boca en boca
writing letters of complaint about the new rulers to the old court || escribiendo cartas de queja sobre los nuevos gobernantes a la antigua corte
guarding a secret archive of papers kept in a locked chest || custodiando un archivo secreto de papeles guardado en un cofre cerrado
preparing a list of men who could take up arms at a day's notice || preparando una lista de hombres que podrían tomar las armas con un día de aviso
teaching the toasts of the cause in the form of harmless drinking songs || enseñando los brindis de la causa en forma de inocentes canciones de taberna
paying for a priest to say prayers for the rightful line || pagando a un sacerdote para que rece por la línea legítima
keeping silence before strangers and patience before the cause is ready || guardando silencio ante extraños y paciencia hasta que la causa esté lista
repainting the old crest on a wall each time the new rulers wash it off || repintando el viejo escudo en una pared cada vez que los nuevos gobernantes lo borran
carrying the old flag folded in a chest to every secret gathering || llevando la vieja bandera plegada en un cofre a cada reunión secreta
sending a trusted widow to listen to the gossip of the new court || enviando a una viuda de confianza a escuchar los chismes de la nueva corte
telling doubters the stories of the cruelty of the new rulers || contando a los dudosos las historias de la crueldad de los nuevos gobernantes
lighting a single candle in the window on the old holy night || encendiendo una sola vela en la ventana la vieja noche santa
turning down every honour offered by the new rulers with a courteous bow || rechazando con una cortés reverencia cada honor que ofrecen los nuevos gobernantes
trading old coins that bear the face of the last true ruler || cambiando monedas viejas que llevan el rostro del último gobernante legítimo
smoothing the quarrels between the proud old families with careful words || suavizando las riñas entre las orgullosas familias antiguas con palabras cuidadosas
recording the names of the fallen for the great day of remembrance || anotando los nombres de los caídos para el gran día del recuerdo
[followers phrase]
a following of a wandering prophet || un séquito de un profeta errante

[followers names]
The Followers of the Barefoot Voice || Los Seguidores de la Voz Descalza
The Listeners || Los Oyentes
The Road of the Sign || El Camino de la Señal
The Children of the Coming Light || Los Hijos de la Luz Venidera
The Prophet's Walkers || Los Caminantes del Profeta
The Gathered of the Last Sermon || Los Reunidos del Último Sermón
The Faithful of the Dust Road || Los Fieles del Camino del Polvo
The Pilgrim Flock || El Rebaño Peregrino
The Hearers of the Word || Los Oidores de la Palabra
The Shepherd's Few || Los Pocos del Pastor
The Fasting Ones || Los que Ayunan
The Ash Brow Brethren || Los Hermanos de la Frente de Ceniza
The Gift Bearers || Los Portadores del Don
The Morning Star Company || La Compañía del Lucero del Alba
The Followers of the Cracked Staff || Los Seguidores del Bastón Agrietado
The Blessed Wanderers || Los Errantes Benditos
The Congregation of the Open Sky || La Congregación del Cielo Abierto
The Believers of the Seventh Dawn || Los Creyentes del Séptimo Amanecer
The Sackcloth Circle || El Círculo del Saco
The Open Hand || La Mano Abierta
The Waiting Ones || Los que Esperan
The Light Seekers || Los Buscadores de la Luz
The Pure of Heart || Los Puros de Corazón
The Voice in the Wilderness || La Voz en el Desierto
The Brethren of the Sign || Los Hermanos de la Señal
The Humble Flame || La Llama Humilde
The Vow of the Roads || El Voto de los Caminos
The Swept Hearth Society || La Sociedad del Hogar Barrido
The Followers of the Third Bell || Los Seguidores de la Tercera Campana
The Faithful Walk || El Camino Fiel
The Mantle of the Teacher || El Manto del Maestro
The Last Believers || Los Últimos Creyentes
The Humble Throng || La Multitud Humilde
The Companions of the Staff || Los Compañeros del Bastón
The Lamp Keepers of the Road || Los Cuidadores de la Lámpara del Camino
The Brothers of the Waking Dream || Los Hermanos del Sueño Despierto
The Barley and Salt Fellowship || La Hermandad de la Cebada y la Sal
The Friends of the Wanderer || Los Amigos del Errante
The Heralds of the Morrow || Los Heraldos del Mañana
The Folk of the Open Door || La Gente de la Puerta Abierta

[followers]
# money
money | give every coin of the offerings to the poor and keep none for the group || dar cada moneda de las ofrendas a los pobres y no quedarse con ninguna
money | feed the whole following from the gifts of the devout without begging || alimentar a todo el séquito con los dones de los devotos sin pedir limosna
money | collect enough to build a place where the prophet can speak in the dry season || reunir lo bastante para levantar un lugar donde el profeta hable en la estación seca
money | use the money given by the devout to buy bread and wool for the poor || usar el dinero de los devotos para comprar pan y lana para los pobres
money | pay off the debts of the faithful so that they may follow without fear || saldar las deudas de los fieles para que puedan seguir al profeta sin miedo
money | stop a few members from living off the gifts while the rest go hungry || impedir que unos pocos vivan de los dones mientras el resto pasa hambre
money | refuse the gold of the rich unless it comes without a request in return || rechazar el oro de los ricos salvo que llegue sin pedir nada a cambio
!money | quietly take a cut of the offerings for the prophet's closest circle || apartar discretamente una parte de las ofrendas para el círculo más cercano al profeta
!money | persuade a rich widow to sign over the family goods before the next sign appears || convencer a una viuda rica de que ceda sus bienes antes de que aparezca la próxima señal
# land
land | find a quiet field on the edge of town where the following may gather || encontrar un campo tranquilo a las afueras donde pueda reunirse el séquito
land | win permission to camp on common ground during the great gathering || lograr permiso para acampar en terreno comunal durante la gran reunión
land | walk the whole region and preach at every crossroads along the way || recorrer toda la comarca y predicar en cada cruce de caminos
land | plant a field of grain that the following will share with every traveller || sembrar un campo de grano que el séquito compartirá con cada viajero
land | settle at last on a patch of land that no lord claims || asentarse por fin en un pedazo de tierra que ningún señor reclame
land | be allowed to pass through the local lands without fines or questions || poder cruzar las tierras locales sin multas ni preguntas
land | mark the places where the prophet spoke with stones and simple signs || marcar los lugares donde habló el profeta con piedras y señales sencillas
# faith
faith | spread the prophet's words to every house in the settlement || difundir las palabras del profeta a cada casa del lugar
faith | prove that the miracles told of the prophet are no empty tales || probar que los milagros contados del profeta no son cuentos vacíos
faith | prepare the faithful for the sign the prophet says will appear soon || preparar a los fieles para la señal que según el profeta aparecerá pronto
faith | defend the teaching against priests who call it a dangerous error || defender la enseñanza frente a los sacerdotes que la llaman un error peligroso
faith | gather a great crowd at dawn to hear the prophet speak || reunir a una gran multitud al amanecer para oír hablar al profeta
faith | write down the sayings of the prophet before they are all forgotten || poner por escrito los dichos del profeta antes de que se olviden todos
faith | keep the fast the prophet asked for until the day of the sign || guardar el ayuno que pidió el profeta hasta el día de la señal
# order
order | settle the quarrel between the two who each claim to be the prophet's heir || zanjar la disputa entre los dos que se creen heredero del profeta
order | set clear rules for the following so that none take advantage of the faithful || fijar reglas claras para el séquito para que nadie abuse de los fieles
order | keep the crowd calm so that the watch has no reason to scatter it || mantener tranquila a la multitud para que la guardia no tenga motivos para dispersarla
order | decide who may speak for the prophet when the prophet is silent || decidir quién puede hablar por el profeta cuando este calla
order | calm the zealots who want to bring the sign by force || calmar a los fanáticos que quieren traer la señal por la fuerza
order | make peace with the temple so that the following is no longer seen as a threat || hacer las paces con el templo para que el séquito deje de verse como una amenaza
!order | silence the doubter in the ranks before the doubts spread || acallar al que duda en las filas antes de que las dudas se extiendan
!order | warn the prophet of a plot by the temple to arrest the following || advertir al profeta de una trama del templo para arrestar al séquito
# secrets
secrets | learn what the prophet truly saw on the night of the great vision || saber qué vio de verdad el profeta la noche de la gran visión
secrets | find out who among the followers is reporting to the temple || averiguar quién entre los seguidores informa al templo
secrets | keep hidden the place where the prophet rests when the crowds are too large || mantener oculto el lugar donde descansa el profeta cuando hay demasiada gente
secrets | decipher the dream that the prophet will not explain to anyone || descifrar el sueño que el profeta no quiere explicar a nadie
secrets | discover whether the prophet was once something else before the vision || descubrir si el profeta fue otra cosa antes de la visión
secrets | keep the real number of followers from the lord and the temple || ocultar al señor y al templo el verdadero número de seguidores
!secrets | stage a small wonder at dusk to stir the faith of the doubtful || montar un pequeño prodigio al anochecer para avivar la fe de los dudosos
!folk | drive away a rival preacher who is drawing off the crowds || echar a un predicador rival que está llevándose a las multitudes
# folk
folk | heal the sick of the poorest lanes with prayer, herbs and patience || sanar a los enfermos de los callejones más pobres con oración, hierbas y paciencia
folk | bring hope to the poor, who have heard only threats for years || llevar esperanza a los pobres, que durante años solo han oído amenazas
folk | take in the homeless who ask nothing more than a place to listen || acoger a los sin techo que no piden más que un lugar donde escuchar
folk | bring families that have quarrelled for years to share one table || lograr que familias enfrentadas durante años compartan una misma mesa
folk | share a meal with every stranger who comes in peace to the gathering || compartir una comida con cada forastero que llegue en paz a la reunión
folk | teach the children to sing the songs of the prophet's journey || enseñar a los niños a cantar las canciones del viaje del profeta

[followers methods]
walking barefoot from door to door to speak to every family || caminando descalzos de puerta en puerta para hablar con cada familia
gathering at dawn in a field outside the town to hear the sermon || reuniéndose al amanecer en un campo a las afueras para oír el sermón
sharing the little bread they have with every beggar they meet || compartiendo el poco pan que tienen con cada mendigo que encuentran
fasting as one body on the days the prophet marks as holy || ayunando en comunidad los días que el profeta señala como santos
carrying a simple wooden staff as the sign of the following || llevando un sencillo bastón de madera como señal del séquito
singing the prophet's songs on the road so that the whole street hears || cantando las canciones del profeta por el camino para que toda la calle las oiga
sitting in silence outside the temple until someone asks them why || sentándose en silencio ante el templo hasta que alguien les pregunte por qué
writing the sayings of the prophet on scraps and passing them out || escribiendo los dichos del profeta en retazos y repartiéndolos
telling the story of the first vision at every campfire || contando la historia de la primera visión en cada hoguera
laying hands on the sick and asking for nothing but a kind word || imponiendo las manos a los enfermos sin pedir más que una palabra amable
sleeping in the open to show how little they need || durmiendo al aire libre para demostrar lo poco que necesitan
making the sign of the faith before every meal and every journey || haciendo la señal de la fe antes de cada comida y cada viaje
washing the feet of every guest who comes to the gathering || lavando los pies a cada invitado que llega a la reunión
refusing every payment and every gift from the proud and powerful || rechazando todo pago y todo regalo de los soberbios y poderosos
lighting a lamp at every crossroads to mark the prophet's path || encendiendo una lámpara en cada cruce para señalar el camino del profeta
dividing into small groups that visit different parts of the settlement || dividiéndose en grupos pequeños que visitan distintas partes del lugar
answering every insult with a blessing and a bow || respondiendo a cada insulto con una bendición y una reverencia
reciting the prophet's words aloud at the dawn bell || recitando las palabras del profeta en voz alta al toque del alba
leaving a loaf of bread on the doorstep of the poorest homes || dejando una hogaza de pan en el umbral de los hogares más pobres
asking each newcomer to give up one thing they love || pidiendo a cada recién llegado que renuncie a algo que ama
sending a messenger ahead to every village on the prophet's way || enviando un mensajero por delante a cada aldea del camino del profeta
taking turns to keep watch over the prophet during the night || turnándose para velar al profeta durante la noche
wearing grey cloth tied with a plain cord || vistiendo tela gris atada con un cordón sencillo
speaking quietly of the sign to anyone who stops to listen || hablando en voz baja de la señal a todo el que se detiene a escuchar
preaching at the edge of the crowd on the busiest feast days || predicando al borde de la multitud en los días de fiesta más concurridos
bringing water to the weary on the hottest days of summer || llevando agua a los cansados en los días más calurosos del verano
mending the clothes of the poor and the ragged for free || remendando gratis la ropa de los pobres y los andrajosos
hearing the troubles of every visitor with great patience || escuchando con gran paciencia las penas de cada visitante
marking the doors of the faithful with a small drawing in chalk || marcando las puertas de los fieles con un pequeño dibujo de tiza
telling the tale of a healed child to anyone who doubts || contando la historia de un niño sanado a todo el que duda
refusing to carry any weapon, even against thieves on the road || negándose a llevar armas, incluso contra ladrones en el camino
asking the elders of the settlement for a place to rest and be heard || pidiendo a los ancianos del lugar un sitio donde descansar y ser escuchados
keeping a record of the number who come to each gathering || llevando un registro de cuántos acuden a cada reunión
meeting at midnight in a quiet place outside town when the priests are watching || reuniéndose a medianoche en un lugar apartado fuera del pueblo cuando los sacerdotes vigilan
praying aloud for the lord, the watch and even the doubters || rezando en voz alta por el señor, la guardia e incluso los incrédulos
holding a feast of bread and salt on the last night of the year || celebrando un banquete de pan y sal en la última noche del año
raising their hands together at the moment the prophet speaks of the sign || alzando las manos a la vez en el momento en que el profeta habla de la señal
answering any question about the prophet with a smile and a story || respondiendo a cualquier pregunta sobre el profeta con una sonrisa y un relato
spreading word of the prophet's coming among the villages || difundiendo la noticia de la llegada del profeta entre las aldeas
repeating three simple rules to every newcomer before the first meal || repitiendo tres reglas simples a cada recién llegado antes de la primera comida
[knights phrase]
a lodge of wandering knights || una logia de caballeros errantes

[knights names]
The Knights of the Long Road || Los Caballeros del Largo Camino
The Brothers of the Dented Shield || Los Hermanos del Escudo Abollado
The Errant Fellowship || La Hermandad Errante
The Order of the Broken Lance || La Orden de la Lanza Rota
The Riders of the Grey Mantle || Los Jinetes del Manto Gris
The Lodge of the Open Visor || La Logia de la Visera Alzada
The Knights of the Empty Saddle || Los Caballeros de la Silla Vacía
The Company of the Rusted Spur || La Compañía de la Espuela Oxidada
The Sworn Wayfarers || Los Caminantes Jurados
The Penniless Paladins || Los Paladines Sin Un Cuarto
The Sons of the Last Tourney || Los Hijos del Último Torneo
The Knights of the Faded Crest || Los Caballeros del Blasón Desvaído
The Order of the Wandering Blade || La Orden de la Espada Errante
The Brotherhood of the Open Road || La Hermandad del Camino Abierto
The Champions of the Lost Cause || Los Campeones de la Causa Perdida
The Knights of the Patched Cloak || Los Caballeros de la Capa Remendada
The Hearth-less Lords || Los Señores Sin Hogar
The Company of the Hollow Helm || La Compañía del Yelmo Hueco
The Sword and Vow Society || La Sociedad de la Espada y el Voto
The Free Lances of the Realm || Las Lanzas Libres del Reino
The Order of the Hunted Stag || La Orden del Ciervo Perseguido
The Bright Spurs || Las Espuelas Brillantes
The Knights of the Silver Chain || Los Caballeros de la Cadena de Plata
The Brethren of the Roadside Oath || Los Hermanos del Juramento del Camino
The Third Son's Lodge || La Logia del Tercer Hijo
The Pilgrim Swords || Las Espadas Peregrinas
The Banner Without a Lord || El Estandarte Sin Señor
The Wolf and Lantern Company || La Compañía del Lobo y la Linterna
The Weary Chivalry || La Caballería Cansada
The Knights of the Last Quest || Los Caballeros de la Última Búsqueda
The Bearers of the Torn Colours || Los Portadores de los Colores Rasgados
The Fellowship of the Hundred Roads || La Hermandad de los Cien Caminos
The Order of the Unhorsed || La Orden de los Desmontados
The Gilt Armour Lodge || La Logia de la Armadura Dorada
The Knights Who Wait || Los Caballeros que Esperan
The Honest Blade Club || El Círculo de la Hoja Honrada
The Heirs of the Lost Joust || Los Herederos de la Justa Perdida
The Mud and Iron Order || La Orden del Barro y el Hierro
The Last Chivalry || La Última Caballería
The Brothers of the Green Plume || Los Hermanos de la Pluma Verde

[knights]
# money
money | win a purse at the great tourney and pay the debts of every knight in the lodge || ganar una bolsa en el gran torneo y pagar las deudas de cada caballero de la logia
money | find a patron lord who will pay for armour, horses and a roof for the winter || encontrar a un señor protector que pague armaduras, caballos y un techo para el invierno
money | ransom a lodge brother taken captive on the last campaign || rescatar a un hermano de la logia capturado en la última campaña
money | collect the pay that a lord still owes for a long and dangerous service || cobrar la paga que un señor aún debe por un servicio largo y peligroso
money | earn the reward offered for the head of a notorious road bandit || ganar la recompensa ofrecida por la cabeza de un famoso bandolero del camino
money | stop pawning the family armour every time the lodge runs low on coin || dejar de empeñar la armadura de la familia cada vez que a la logia le falta dinero
money | sell a fine horse to pay for a worthy knight's funeral || vender un buen caballo para costear el funeral de un caballero digno
!money | take coin from a rich man to cheat in a tourney and hide the fix || aceptar dinero de un rico para amañar un torneo y ocultar el apaño
# land
land | win a grant of land from a grateful lord in return for faithful service || obtener una concesión de tierras de un señor agradecido a cambio de un servicio fiel
land | ride the borders of the region and guard the roads against raiders || recorrer los límites de la comarca y guardar los caminos contra los salteadores
land | find a holding where the old knights may rest in their last years || encontrar una finca donde los viejos caballeros descansen en sus últimos años
land | follow the trail of a lost companion across the farthest hills || seguir el rastro de un compañero perdido por las colinas más lejanas
land | claim a stretch of road and keep it safe for pilgrims and merchants || reclamar un tramo de camino y mantenerlo seguro para peregrinos y mercaderes
land | win back the family lands that were stolen from a member's father || recuperar las tierras de familia robadas al padre de un miembro
land | build a modest lodge house where wanderers can sleep in safety || levantar una sencilla casa de la logia donde los caminantes duerman a salvo
# faith
faith | complete a holy quest that the oldest knight swore to finish before death came || cumplir una búsqueda sagrada que el caballero más anciano juró terminar antes de morir
faith | keep the vigil of the night before a new knight is given the spurs || guardar la vigilia de la noche anterior a que se entreguen las espuelas a un nuevo caballero
faith | escort pilgrims safely along the holy road at the changing of the seasons || escoltar a los peregrinos sin peligro por el camino santo en el cambio de estaciones
faith | find a priest to bless the lodge's banner before the next campaign || encontrar a un sacerdote que bendiga el estandarte de la logia antes de la próxima campaña
faith | defend the weak in the name of the vows the knights have sworn || defender a los débiles en nombre de los votos que los caballeros han jurado
faith | bury the fallen with proper rites in a field that is truly blessed || enterrar a los caídos con los ritos debidos en un campo de verdad bendecido
# order
order | uphold the old code of chivalry when the new lords laugh at it || mantener el viejo código de caballería cuando los nuevos señores lo desprecian
order | settle fairly the quarrel of two knights who both claim the same quest || zanjar con justicia la disputa de dos caballeros que reclaman la misma búsqueda
order | keep strict rules about who may wear the lodge's colours || fijar normas estrictas sobre quién puede vestir los colores de la logia
order | train the young squires to ride, fight and keep their word || instruir a los jóvenes escuderos para que cabalguen, luchen y cumplan su palabra
order | keep the peace at every tourney so that no feud begins in the lists || mantener la paz en cada torneo para que no empiece ninguna enemistad en la liza
order | support the guard when raiders threaten the roads around the town || apoyar a la guardia cuando los salteadores amenacen los caminos cercanos
order | see that the weak knight is not shamed by the strong one || cuidar de que el caballero débil no sea humillado por el fuerte
!order | challenge the officer who has been insulting the lodge's honour in public || retar al oficial que ha ofendido en público el honor de la logia
!land | drive a rival lodge off the best stretch of road with threats and a show of steel || echar a una logia rival del mejor tramo de camino con amenazas y un despliegue de acero
# secrets
secrets | discover what happened to the companion who vanished on the last ride || descubrir qué le ocurrió al compañero que desapareció en la última cabalgada
secrets | learn the true name of the masked champion who wins every joust || conocer el verdadero nombre del campeón enmascarado que gana todas las justas
secrets | find the lost banner said to bring victory to whoever carries it || hallar el estandarte perdido que dicen que da la victoria a quien lo lleve
secrets | keep hidden that half the lodge is too poor to afford a horse || ocultar que la mitad de la logia es demasiado pobre para permitirse un caballo
secrets | decipher the old map that shows the way to a forgotten tomb of a hero || descifrar el viejo mapa que indica el camino a la tumba olvidada de un héroe
secrets | find the traitor who gave the lodge's plans to a rival lord || descubrir al traidor que entregó los planes de la logia a un señor rival
!secrets | spy on a lord who offers a post to a knight in return for betrayal || espiar a un señor que ofrece un puesto a un caballero a cambio de una traición
!secrets | forge a letter of introduction to enter the hall of a great noble || falsificar una carta de presentación para entrar en el salón de un gran noble
!folk | punish a false knight who has been fleecing the villagers in the lodge's name || castigar a un falso caballero que ha estado desplumando a los aldeanos en nombre de la logia
# folk
folk | defend the villagers from the beast that has taken sheep for three winters || defender a los aldeanos de la bestia que lleva tres inviernos llevándose ovejas
folk | win the respect of common folk who have seen too many false knights || ganarse el respeto de la gente común, que ha visto demasiados falsos caballeros
folk | give alms to the poor at every town on the road out of pride and duty || dar limosna a los pobres de cada pueblo del camino por orgullo y deber
folk | rescue a child stolen by bandits from a family that cannot pay || rescatar a un niño robado por bandidos a una familia que no puede pagar
folk | keep alive the old songs of heroes that the common people love || mantener vivas las viejas canciones de héroes que ama la gente común
folk | show the young that honour is worth more than a full purse || mostrar a los jóvenes que el honor vale más que una bolsa llena

[knights methods]
carving the lodge's mark on a roadside stone at every crossing || tallando la marca de la logia en una piedra del camino en cada cruce
watching the tourney lists for any sign of a cheat or a fixed bout || vigilando la liza del torneo por si hay señales de trampa o de un combate amañado
riding from town to town and asking for any deed that needs doing || cabalgando de pueblo en pueblo y preguntando por cualquier tarea que haga falta
polishing worn armour every morning so that it looks better than it is || puliendo cada mañana la armadura gastada para que parezca mejor de lo que es
swearing a new vow at every full moon and keeping it || jurando un nuevo voto en cada luna llena y cumpliéndolo
fighting in every tourney the lodge can reach on a tired horse || luchando en cada torneo al que la logia pueda llegar con un caballo cansado
sharing a single loaf and a single skin of wine on the road || compartiendo una sola hogaza y un solo odre de vino en el camino
telling tales of famous knights to children who gather around the fire || contando relatos de caballeros famosos a los niños que se reúnen junto al fuego
challenging the proudest knight in town to a fair match for honour only || retando al caballero más orgulloso del lugar a un combate limpio solo por honor
keeping a roll of every knight of the lodge and the deeds each has done || guardando un registro de cada caballero de la logia y de las hazañas de cada uno
teaching squires the long forms of the sword before the sun rises || enseñando a los escuderos las largas formas de la espada antes de salir el sol
carrying a letter of introduction to every lord who might give shelter || llevando una carta de presentación a cada señor que pueda dar cobijo
mending torn banners by candlelight in a borrowed room || remendando banderas rasgadas a la luz de una vela en una sala prestada
asking the old soldiers of the settlement about the paths of old wars || preguntando a los viejos soldados del lugar por los caminos de guerras pasadas
guarding the road at the hour when travellers are most in danger || guardando el camino en la hora en que los viajeros corren más peligro
wearing a small token of a lady or a lord inside the breastplate || llevando un pequeño recuerdo de una dama o un señor bajo la coraza
accepting every challenge made in good faith and none made in anger || aceptando todo desafío hecho de buena fe y ninguno hecho con ira
praising an opponent after a fair defeat before the whole crowd || elogiando a un rival tras una derrota limpia ante toda la multitud
writing songs about the lodge's deeds to be sung by the minstrels || componiendo canciones sobre las hazañas de la logia para que las canten los juglares
bringing the body of a fallen brother home across the long road || llevando a casa el cuerpo de un hermano caído por el largo camino
refusing payment from the poor and demanding it from the rich || rechazando el pago de los pobres y exigiéndolo a los ricos
sharpening swords on the same stone that their founders used || afilando espadas en la misma piedra que usaron sus fundadores
taking turns to stand guard over the horses at every halt || turnándose para guardar los caballos en cada parada
sending a young squire ahead to look for danger on the road || enviando por delante a un joven escudero para descubrir peligros en el camino
paying homage to the old tomb of the first knight of the lodge || rindiendo homenaje a la vieja tumba del primer caballero de la logia
sleeping in the open and trading blows with wooden swords at dawn || durmiendo al raso y cruzando golpes con espadas de madera al alba
hanging the broken lances of the fallen above the lodge's table || colgando las lanzas rotas de los caídos sobre la mesa de la logia
leaving the helmet visor open as a sign of honest intent || dejando alzada la visera del yelmo como señal de intención honesta
following the old rules of hospitality in every house they enter || siguiendo las viejas reglas de hospitalidad en cada casa en la que entran
raising a cup to every companion who is absent at the evening meal || alzando una copa por cada compañero ausente en la cena
begging a lord for a place by the fire for the winter months || pidiendo a un señor un sitio junto al fuego de su casa para los meses de invierno
telling the tale of the most shameful defeat so that none repeat it || contando la historia de la derrota más vergonzosa para que nadie la repita
taking in an orphan boy and teaching the boy how to hold a sword || acogiendo a un niño huérfano y enseñándole a empuñar una espada
counting the cost of each journey against the glory it may win || contando el coste de cada viaje frente a la gloria que pueda ganar
meeting every year in the same inn on the same night || reuniéndose cada año en la misma posada la misma noche
clashing with the watch when a brother is held on some foolish charge || chocando con la guardia cuando un hermano está preso por un cargo tonto
studying old songs and maps for hints of a forgotten quest || estudiando viejas canciones y mapas en busca de pistas de una búsqueda olvidada
speaking up for any person who is cruelly mocked in the street || hablando en favor de quien sea cruelmente burlado en la calle
tending to the hurt horses before the hurt knights || cuidando de los caballos heridos antes que de los caballeros heridos
preparing a ceremony of dubbing that is solemn despite the poverty || preparando una ceremonia de investidura que es solemne a pesar de la pobreza
"""
