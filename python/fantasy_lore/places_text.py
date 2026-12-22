"""Traits and stories of notable places, per family, as (English, Spanish) pairs.

A trait is what you notice on arriving; a story is what is told about the place. Both are
written about the place itself and never state anything about the settlement it stands in (its
size, wealth, water, walls, war, age, roads, other establishments or number of guards), and
they name people only by role, so any trait goes with any story of its family and any
settlement. Pair ``k`` says the same in both languages.
"""

from .content import added_pairs
from .places_text_8 import STORIES_8, TRAITS_8

TRAITS: dict[str, list[tuple[str, str]]] = {}
STORIES: dict[str, list[tuple[str, str]]] = {}

TRAITS["tavern"] = [
    (
        "Every chair has legs of a different length, and the regulars know which to take.",
        "Cada silla tiene las patas de un largo distinto, y los habituales saben cuál elegir.",
    ),
    (
        "The tavern keeper rings a cracked bell once for every stranger who walks in.",
        "Quien atiende la taberna toca una campana rajada una vez por cada forastero que entra.",
    ),
    (
        "Nobody drinks standing: a stool is pushed under you before you can order.",
        "Aquí nadie bebe de pie: te empujan un taburete antes de que pidas.",
    ),
    (
        "The only soup is whatever the day's first customer brings in a pot.",
        "La única sopa es la que trae en una olla el primer cliente del día.",
    ),
    (
        "Coins go into a clay jar by the door instead of into a hand, and nobody counts them.",
        "Las monedas se echan en una jarra de barro junto a la puerta en vez de entregarse, y nadie las cuenta.",
    ),
    (
        "The walls are covered in chalk tallies left by drinkers who swear they will settle up by spring.",
        "Las paredes están cubiertas de rayas de tiza de bebedores que juran saldar la cuenta en primavera.",
    ),
    (
        "Dice are forbidden, but there is always a game of knucklebones going in the corner.",
        "Los dados están prohibidos, pero en el rincón siempre hay una partida de tabas.",
    ),
    (
        "A one-eyed cat sleeps on the best seat by the fire, and nobody moves it.",
        "Un gato tuerto duerme en el mejor asiento junto al fuego, y nadie lo mueve.",
    ),
    (
        "The ale comes in mismatched mugs, and each regular has one that nobody else may touch.",
        "La cerveza llega en jarras desparejadas, y cada habitual tiene una que nadie más puede tocar.",
    ),
    (
        "Singing is welcome, but the last verse must be a rude one or the room falls silent.",
        "Se puede cantar, pero el último verso tiene que ser grosero o la sala enmudece.",
    ),
    (
        "A single cloak hangs on a hook by the fire, and nobody has ever claimed it.",
        "Una única capa cuelga de un gancho junto al fuego, y nadie la ha reclamado nunca.",
    ),
    (
        "The tavern keeper greets strangers with a question instead of a drink and writes the answer on a slate.",
        "Quien atiende la taberna recibe a los forasteros con una pregunta en vez de una bebida y anota la respuesta en una pizarra.",
    ),
]
STORIES["tavern"] = [
    (
        "The cellar is said to hold a barrel sealed by the first owner, who left word that it be opened only when someone wins a wager that nobody remembers making.",
        "Se dice que en la bodega hay un barril sellado por el primer dueño, que dejó escrito que solo se abriera cuando alguien ganara una apuesta que nadie recuerda haber hecho.",
    ),
    (
        "A traveller once paid his bill with a map folded into the shape of a bird. It still hangs behind the bar, and nobody has managed to unfold it.",
        "Un viajero pagó una vez su cuenta con un mapa plegado en forma de pájaro. Sigue colgado tras la barra, y nadie ha logrado desdoblarlo.",
    ),
    (
        "The founder won the house at cards and lost it the next night, only to win it back by sunrise; the stakes are still written on the beams.",
        "El fundador ganó la casa a las cartas y la perdió a la noche siguiente, para recuperarla antes del amanecer; las apuestas siguen escritas en las vigas.",
    ),
    (
        "A quarrel over a stew once ended with both sides sharing the pot, and the recipe has not changed since.",
        "Una disputa por un guiso acabó una vez con los dos bandos compartiendo la olla, y la receta no ha cambiado desde entonces.",
    ),
    (
        "The back room is kept for a family that stopped coming years ago, and the owners still lay the table on the first night of every month.",
        "El reservado se guarda para una familia que dejó de venir hace años, y los dueños aún ponen la mesa la primera noche de cada mes.",
    ),
    (
        "A bard who drank here for a season left an unfinished song behind, and whoever adds a verse drinks free that night.",
        "Un bardo que bebió aquí durante una temporada dejó una canción sin acabar, y quien añade un verso bebe gratis esa noche.",
    ),
    (
        "The tavern keeper's grandmother is said to have talked a bandit out of robbing the place by serving him dinner; he came back every year to eat.",
        "Se cuenta que la abuela de quien atiende la taberna disuadió a un bandido de robar el local sirviéndole la cena; él volvió cada año a comer.",
    ),
    (
        "Under one floorboard lies a purse that belonged to nobody. The owners leave it where it is and say it keeps the luck of the house.",
        "Bajo una tabla del suelo hay una bolsa que no era de nadie. Los dueños la dejan donde está y dicen que guarda la suerte de la casa.",
    ),
    (
        "The house was built around an old tree that still pushes through the roof, and every attempt to cut it has been followed by a bad winter.",
        "La casa se levantó alrededor de un árbol viejo que aún atraviesa el tejado, y cada intento de talarlo ha sido seguido de un mal invierno.",
    ),
    (
        "A wedding party once stayed three days to wait out a storm, and the couple's initials are carved into every table.",
        "Una boda se quedó una vez tres días esperando a que pasara una tormenta, y las iniciales de los novios están grabadas en todas las mesas.",
    ),
    (
        "The house ale follows a recipe the first owner swore she bought from a stranger in exchange for a promise she never explained.",
        "La cerveza de la casa sigue una receta que la primera dueña juraba haber comprado a un desconocido a cambio de una promesa que nunca explicó.",
    ),
    (
        "A debt of one silver piece has passed from owner to owner for generations, and the book that records it is the best-kept thing in the house.",
        "Una deuda de una pieza de plata ha pasado de dueño a dueño durante generaciones, y el libro que la anota es lo mejor guardado de la casa.",
    ),
]

TRAITS["inn"] = [
    (
        "The innkeeper never rents the room at the end of the corridor, and charges double to anyone who asks why.",
        "Quien lleva la posada nunca alquila la habitación del fondo del pasillo, y cobra el doble a quien pregunta por qué.",
    ),
    (
        "Every guest finds a candle and a pinch of salt on the pillow, and the house insists they be left untouched until morning.",
        "Cada huésped encuentra una vela y una pizca de sal sobre la almohada, y la casa pide que no se toquen hasta la mañana.",
    ),
    (
        "The stairs creak in a fixed order, so the regulars can tell who is coming up by the tune.",
        "Los escalones crujen siempre en el mismo orden, y los habituales saben quién sube por la melodía.",
    ),
    (
        "Boots are left at the door in a long row, and the innkeeper knows whose is whose without looking.",
        "Las botas se dejan en la puerta en una larga hilera, y quien lleva la posada sabe de quién es cada par sin mirar.",
    ),
    (
        "A lamp burns in the window all night, and the innkeeper refuses to say who it is for.",
        "Una lámpara arde toda la noche en la ventana, y quien lleva la posada se niega a decir para quién.",
    ),
    (
        "Beds are priced by how close they sit to the hearth, and the cheapest is under the stairs.",
        "Las camas se pagan según su cercanía al hogar, y la más barata está bajo la escalera.",
    ),
    (
        "A shelf in the common room holds odd belongings left behind by guests, each with a ribbon and a date.",
        "Un estante de la sala común guarda objetos olvidados por los huéspedes, cada uno con una cinta y una fecha.",
    ),
    (
        "Breakfast is served on a single long table, and sitting anywhere but the end is thought rude.",
        "El desayuno se sirve en una sola mesa larga, y sentarse en cualquier sitio que no sea la cabecera se considera una descortesía.",
    ),
    (
        "The doors have no locks, only a small brass bell that rings if they are opened in the night.",
        "Las puertas no tienen cerradura, solo una campanilla de latón que suena si se abren de noche.",
    ),
    (
        "The beams are hung with dried herbs and old keys, and guests are asked to add one of their own.",
        "De las vigas cuelgan hierbas secas y llaves viejas, y se pide a los huéspedes que añadan una propia.",
    ),
    (
        "Quiet falls at the stroke of the third hour past dusk, and the innkeeper counts it by tapping a spoon on a jug.",
        "El silencio llega a la tercera hora tras el anochecer, y quien lleva la posada lo marca golpeando una cuchara contra una jarra.",
    ),
    (
        "The innkeeper keeps a guest book in which the last page is always left blank on purpose.",
        "Quien lleva la posada guarda un libro de huéspedes cuya última página siempre se deja en blanco a propósito.",
    ),
]
STORIES["inn"] = [
    (
        "Years ago a guest left without paying and sent the money back, doubled, with a note thanking the house for a bed he had never slept in.",
        "Hace años un huésped se marchó sin pagar y devolvió el dinero, duplicado, con una nota que agradecía a la casa una cama en la que nunca había dormido.",
    ),
    (
        "The founder meant to build a stable and ran out of timber halfway, which is why the largest room slopes toward one corner.",
        "El fundador quería construir un establo y se quedó sin madera a medias, y por eso la sala mayor se inclina hacia una esquina.",
    ),
    (
        "A scholar rented one room for a single night and stayed a winter, paying in lessons for the innkeeper's children.",
        "Una erudita alquiló una habitación por una sola noche y se quedó todo un invierno, pagando con lecciones para los hijos de quien lleva la posada.",
    ),
    (
        "The hearthstone came from a ruin the first owner would never name, and guests who sleep close to it often dream of the same long staircase.",
        "La piedra del hogar procede de unas ruinas que el primer dueño nunca quiso nombrar, y los huéspedes que duermen cerca de ella sueñan a menudo con la misma escalera larga.",
    ),
    (
        "Two rival merchants were once kept here by a storm for a week and left as partners; their quarrel is still told as the house's best joke.",
        "Dos mercaderes rivales quedaron una vez retenidos aquí por una tormenta durante una semana y se marcharon como socios; su disputa se cuenta aún como el mejor chiste de la casa.",
    ),
    (
        "The sign was painted by a guest who could not pay, and the owners refuse to repaint it because the faded animal on it looks different to everyone.",
        "El letrero lo pintó un huésped que no podía pagar, y los dueños se niegan a repintarlo porque el animal desvaído que lleva parece distinto a cada persona.",
    ),
    (
        "A courier died in the corner room many years ago, and every letter he carried was delivered by the house in the following seasons.",
        "Un mensajero murió hace muchos años en la habitación de la esquina, y la casa entregó en las temporadas siguientes todas las cartas que llevaba.",
    ),
    (
        "The innkeeper's family has kept the same ledger for four generations, and in it every guest's name is followed by a single word describing them.",
        "La familia de quien lleva la posada mantiene el mismo libro de cuentas desde hace cuatro generaciones, y en él cada nombre de huésped va seguido de una sola palabra que lo describe.",
    ),
    (
        "A wedding was held in the common room when a downpour spoiled the feast planned outdoors, and the couple return every year to sleep in the same bed.",
        "Una boda se celebró en la sala común cuando un chaparrón estropeó el banquete previsto al aire libre, y los novios vuelven cada año a dormir en la misma cama.",
    ),
    (
        "Somebody once hid a coin in every room, and the owners have found all but one in all these years.",
        "Alguien escondió una vez una moneda en cada habitación, y los dueños han encontrado todas menos una en todos estos años.",
    ),
    (
        "A fire in the kitchen was put out by guests who passed buckets hand to hand, and the burn mark on the ceiling is shown as a badge of honour.",
        "Un fuego en la cocina lo apagaron los huéspedes pasándose cubos de mano en mano, y la marca de quemadura del techo se enseña como una medalla de honor.",
    ),
    (
        "It is said that the house once sheltered a stranger who left a seed in the garden, and the tree that grew from it bears fruit no one can name.",
        "Se dice que la casa dio cobijo a un desconocido que dejó una semilla en el huerto, y el árbol que nació de ella da frutos que nadie sabe nombrar.",
    ),
]

TRAITS["smith"] = [
    (
        "The hammer falls in a slow, uneven rhythm that the neighbours say is a tune.",
        "El martillo cae con un ritmo lento e irregular que los vecinos aseguran que es una melodía.",
    ),
    (
        "A horseshoe nailed above the door is worn smooth, because every customer touches it on the way in.",
        "Una herradura clavada sobre la puerta está lisa de desgaste, porque todo el que entra la toca.",
    ),
    (
        "The smith works with the shutters open and answers questions only between two strikes.",
        "Quien lleva la forja trabaja con las contraventanas abiertas y solo responde entre dos golpes.",
    ),
    (
        "Finished pieces are quenched in a trough that smells faintly of apples.",
        "Las piezas terminadas se templan en un abrevadero que huele ligeramente a manzana.",
    ),
    (
        "Every blade leaves the forge with a tiny mark hidden near the hilt, and the smith will not say what it means.",
        "Cada hoja sale de la forja con una marca diminuta escondida junto a la empuñadura, y quien lleva la forja no quiere decir qué significa.",
    ),
    (
        "An anvil older than the building sits in the yard, and children are dared to lift its rusted chain.",
        "En el patio hay un yunque más viejo que el edificio, y a los niños los retan a levantar su cadena oxidada.",
    ),
    (
        "Charcoal is stacked to the rafters, and the smith sorts it by size in a ritual nobody else may help with.",
        "El carbón se apila hasta las vigas, y quien lleva la forja lo clasifica por tamaños en un rito en el que nadie más puede ayudar.",
    ),
    (
        "The apprentice sweeps the same patch of floor every hour, and the smith insists it is not for cleanliness.",
        "El aprendiz barre el mismo trozo de suelo cada hora, y quien lleva la forja insiste en que no es por limpieza.",
    ),
    (
        "A row of bent nails hangs by the door, each labelled with the name of the mistake that made it.",
        "Junto a la puerta cuelga una hilera de clavos torcidos, cada uno con una etiqueta que nombra el error que lo torció.",
    ),
    (
        "No order is taken after dusk, and the forge is banked with a prayer-like muttering.",
        "No se acepta ningún encargo tras el anochecer, y la forja se cubre de ceniza entre murmullos casi de oración.",
    ),
    (
        "The smith charges by weight for iron and by silence for repairs, giving a discount to customers who do not complain.",
        "Quien lleva la forja cobra el hierro por peso y las reparaciones por silencio, y hace descuento a quien no se queja.",
    ),
    (
        "Every tool in the shop hangs from its own carved peg, and a missing one is noticed before the customer is.",
        "Cada herramienta del taller cuelga de su propia clavija tallada, y quien lleva la forja nota si falta una antes que al cliente.",
    ),
]
STORIES["smith"] = [
    (
        "The forge was lit with a coal carried from the founder's old workshop, and the owners swear it has never gone fully cold since.",
        "La forja se encendió con un carbón traído del antiguo taller del fundador, y los dueños juran que desde entonces nunca se ha apagado del todo.",
    ),
    (
        "A knife made here long ago was given away at a funeral and is said to have turned up in three different hands since.",
        "Un cuchillo fabricado aquí hace tiempo se regaló en un funeral y se cuenta que ha aparecido desde entonces en tres manos distintas.",
    ),
    (
        "The smith's grandfather once forged a bell for a hall that never paid, and kept it; it still rings under the rafters when the wind is right.",
        "El abuelo de quien lleva la forja forjó una vez una campana para un salón que nunca pagó, y se la quedó; todavía suena bajo las vigas cuando el viento es propicio.",
    ),
    (
        "A stranger left an unfinished sword on the anvil and promised to return; the smith has oiled it every season since and refuses to touch the blade's edge.",
        "Un desconocido dejó una espada sin acabar sobre el yunque y prometió volver; quien lleva la forja la ha engrasado cada temporada desde entonces y se niega a tocar el filo.",
    ),
    (
        "The family rule says that no tool is ever sold new: each hammer is lent for a year first, so the owner can learn whether the hand fits the haft.",
        "La regla de la familia dice que ninguna herramienta se vende nueva: cada martillo se presta un año antes, para saber si la mano se ajusta al mango.",
    ),
    (
        "Once, a fire in the next building was stopped when the smith opened the quench trough and let it run through the street.",
        "Una vez un fuego en el edificio vecino se detuvo cuando quien lleva la forja abrió el abrevadero y dejó correr el agua por la calle.",
    ),
    (
        "A set of iron hinges here was made for a door that no longer exists, and the owners keep them oiled in case it is ever found.",
        "Aquí se hizo un juego de bisagras de hierro para una puerta que ya no existe, y los dueños las mantienen engrasadas por si algún día aparece.",
    ),
    (
        "The first owner is said to have paid for the forge by shoeing a single stubborn mule that nobody else could hold.",
        "Se cuenta que la primera dueña pagó la forja herrando a una única mula obstinada que nadie más lograba sujetar.",
    ),
    (
        "A lost key was forged anew here from a drawing made on a napkin, and the lock it opened was never found.",
        "Aquí se forjó de nuevo una llave perdida a partir de un dibujo hecho en una servilleta, y la cerradura que abría nunca apareció.",
    ),
    (
        "The smith's family always keeps one finished piece unsold on the wall, saying it belongs to a customer who has not been born yet.",
        "La familia de quien lleva la forja guarda siempre una pieza terminada sin vender en la pared, y dice que pertenece a un cliente que todavía no ha nacido.",
    ),
    (
        "A clumsy apprentice once dropped a glowing bar into the water barrel, and the odd grey shine it took is now the forge's trademark.",
        "Un aprendiz torpe dejó caer una vez una barra incandescente en el barril de agua, y el extraño brillo gris que tomó es ahora la marca de la forja.",
    ),
    (
        "The doorframe carries a notch for every year the forge has been lit, cut by a different hand each time.",
        "El marco de la puerta lleva una muesca por cada año que la forja ha estado encendida, cortada cada vez por una mano distinta.",
    ),
]

TRAITS["healer"] = [
    (
        "Bundles of drying herbs hang from every beam, and the smell reaches the street before the door does.",
        "De cada viga cuelgan manojos de hierbas secándose, y el olor llega a la calle antes que la puerta.",
    ),
    (
        "Patients wait on a bench carved with the names of the ailments the house has cured, and a few are crossed out.",
        "Los pacientes esperan en un banco grabado con los nombres de los males que la casa ha curado, y algunos están tachados.",
    ),
    (
        "The keeper washes both hands in a bowl of vinegar before saying a single word.",
        "Quien atiende la casa se lava las dos manos en un cuenco de vinagre antes de pronunciar una sola palabra.",
    ),
    (
        "A jar of honey sits on the counter, and every visitor is made to taste a spoonful whether they are ill or not.",
        "Un tarro de miel descansa en el mostrador, y todo visitante debe probar una cucharada esté enfermo o no.",
    ),
    (
        "The windows are covered in paper cut into small stars, so the light falls in speckles on the floor.",
        "Las ventanas están cubiertas de papel recortado en pequeñas estrellas, de modo que la luz cae en motas sobre el suelo.",
    ),
    (
        "Bills are paid in whatever the patient can spare: a basket of eggs, a mended roof, a day of company.",
        "Las cuentas se pagan con lo que el paciente pueda dar: una cesta de huevos, un tejado arreglado, un día de compañía.",
    ),
    (
        "A small garden grows by the door, with each bed fenced and labelled in a hand too neat to be rushed.",
        "Junto a la puerta crece un huertecillo cuyos bancales están vallados y rotulados con una letra demasiado cuidada para ser apresurada.",
    ),
    (
        "A brass scale on the counter weighs everything, even the keeper's tea, down to the last grain.",
        "Una balanza de latón sobre el mostrador pesa todo, hasta el té de quien atiende la casa, hasta el último grano.",
    ),
    (
        "The keeper hums while working and stops only when the news is bad.",
        "Quien atiende la casa tararea mientras trabaja y solo se detiene cuando las noticias son malas.",
    ),
    (
        "Shelves of unlabelled jars line the walls, and the keeper finds the right one in the dark without hesitation.",
        "Las paredes están cubiertas de estantes con tarros sin etiqueta, y quien atiende la casa encuentra el correcto a oscuras sin dudar.",
    ),
    (
        "No one is turned away at night, but a bell must be rung three times, and the keeper answers only the third.",
        "Nadie es rechazado de noche, pero hay que tocar la campana tres veces, y quien atiende la casa solo responde a la tercera.",
    ),
    (
        "A cot always stands ready by the stove, made up with fresh linen that has never been used.",
        "Junto a la estufa siempre hay un catre preparado, con ropa blanca limpia que nunca ha sido usada.",
    ),
]
STORIES["healer"] = [
    (
        "The first keeper here learned the trade from a patient who turned out to be a better physician than anyone had suspected.",
        "La primera encargada de aquí aprendió el oficio de una paciente que resultó ser mejor médica de lo que nadie sospechaba.",
    ),
    (
        "A fever once spread through the neighbouring houses, and the keeper is said to have gone door to door for nine nights without sleeping.",
        "Una fiebre se extendió una vez por las casas vecinas, y se dice que quien atiende la casa fue de puerta en puerta durante nueve noches sin dormir.",
    ),
    (
        "The recipe for the house tonic has been copied many times, and every copy fails: the keeper says it needs the hands as well as the herbs.",
        "La receta del tónico de la casa se ha copiado muchas veces, y todas las copias fallan: quien atiende la casa dice que hacen falta las manos además de las hierbas.",
    ),
    (
        "A patient once left a sealed letter 'to be opened when I am forgotten,' and it sits unopened in a drawer.",
        "Un paciente dejó una vez una carta sellada «para abrir cuando me hayan olvidado», y descansa sin abrir en un cajón.",
    ),
    (
        "The keeper's mother refused to charge anyone who could not walk in, and the custom has become a quiet rule of the house.",
        "La madre de quien atiende la casa se negaba a cobrar a quien no podía entrar por su propio pie, y la costumbre se ha convertido en una regla discreta de la casa.",
    ),
    (
        "A wanderer once paid with a single seed that grew into the tall shrub by the door; its leaves are used in the house's most sought remedy.",
        "Un vagabundo pagó una vez con una sola semilla que se convirtió en el arbusto alto de la puerta; sus hojas se usan en el remedio más buscado de la casa.",
    ),
    (
        "It is said that the keeper once set a bone so cleanly that the patient, a juggler, went back to work the same evening.",
        "Se cuenta que quien atiende la casa recompuso una vez un hueso con tanta limpieza que el paciente, un malabarista, volvió a trabajar esa misma tarde.",
    ),
    (
        "A ledger of every illness treated here is kept, but the pages are written in a cipher that only three people ever learned.",
        "Aquí se guarda un registro de todas las enfermedades tratadas, pero las páginas están escritas en una clave que solo tres personas llegaron a aprender.",
    ),
    (
        "A child brought in barely breathing was nursed back to health here and still sends a present each year, always a sprig of something green.",
        "Una niña llegó casi sin aliento y se recuperó aquí; todavía envía un regalo cada año, siempre una ramita de algo verde.",
    ),
    (
        "The keeper's apprentice once mixed two remedies by mistake and cured a cough that had lasted a decade, and was forbidden to repeat it.",
        "La aprendiz de quien atiende la casa mezcló una vez dos remedios por error y curó una tos que duraba una década, y se le prohibió repetirlo.",
    ),
    (
        "A traveling doctor who sneered at the herbs stayed a week, left with a cough cured, and has been writing letters of apology ever since.",
        "Un médico itinerante que se burlaba de las hierbas se quedó una semana, se fue con la tos curada, y desde entonces escribe cartas de disculpa.",
    ),
    (
        "The house keeps a small plot of earth where nothing is planted, because the keeper who founded it said every garden needs one bed to rest.",
        "La casa guarda un pequeño trozo de tierra donde no se planta nada, porque quien la fundó decía que todo huerto necesita un bancal que descanse.",
    ),
]

TRAITS["temple"] = [
    (
        "A single bell hangs in the hall, and it is rung only by whoever arrives first each morning.",
        "En el salón cuelga una única campana, que solo toca quien llega primero cada mañana.",
    ),
    (
        "Worshippers leave their shoes in neat pairs at the threshold, and the pairs are never mixed up.",
        "Los fieles dejan los zapatos en pares ordenados en el umbral, y los pares nunca se mezclan.",
    ),
    (
        "The floor is worn into two shallow grooves where generations have walked to the same spot.",
        "El suelo está gastado en dos surcos poco profundos por donde generaciones han caminado hasta el mismo punto.",
    ),
    (
        "The air smells of beeswax and cold stone, and the priest speaks softly even outside the hours of service.",
        "El aire huele a cera de abeja y a piedra fría, y quien oficia habla en voz baja incluso fuera de las horas del culto.",
    ),
    (
        "Candles are lit in rows, one for each person the congregation has promised to remember, and the rows grow longer each year.",
        "Las velas se encienden en filas, una por cada persona a la que la comunidad ha prometido recordar, y las filas se alargan cada año.",
    ),
    (
        "A wooden chest by the door takes offerings of any kind, and the priest records each one in a small book.",
        "Un cofre de madera junto a la puerta recibe ofrendas de cualquier clase, y quien oficia anota cada una en un librito.",
    ),
    (
        "The windows are filled with panes of different colours, none matching, mended over the years with whatever glass could be found.",
        "Las ventanas están llenas de cristales de colores distintos que no combinan, remendados con los años con el vidrio que se ha podido conseguir.",
    ),
    (
        "Visitors are asked to say one true thing aloud before entering, and the priest never comments on it.",
        "Se pide a los visitantes que digan en voz alta una cosa verdadera antes de entrar, y quien oficia nunca la comenta.",
    ),
    (
        "A stone bench along the wall is kept free for the weary, and no one is asked why they are there.",
        "Un banco de piedra a lo largo del muro se guarda libre para los cansados, y a nadie se le pregunta por qué está allí.",
    ),
    (
        "The doors stand open from dawn until the last light, and no one remembers them ever being barred.",
        "Las puertas están abiertas desde el alba hasta la última luz, y nadie recuerda que se hayan atrancado nunca.",
    ),
    (
        "An old tapestry covers one wall, so faded that the faithful tell three different versions of what it shows.",
        "Un viejo tapiz cubre un muro, tan desvaído que los fieles cuentan tres versiones distintas de lo que representa.",
    ),
    (
        "Hymns are sung without instruments, and a dropped note is greeted with a gentle laugh rather than a frown.",
        "Los himnos se cantan sin instrumentos, y una nota fallida se recibe con una risa suave en vez de un ceño fruncido.",
    ),
]
STORIES["temple"] = [
    (
        "The first stone was laid by a builder who had lost everything, and the faithful say each new wall she raised held up the one before it.",
        "La primera piedra la puso una constructora que lo había perdido todo, y los fieles dicen que cada muro nuevo que levantó sostuvo al anterior.",
    ),
    (
        "A vow made here by two quarrelling families is still read aloud on the same day each year, and neither family remembers the cause of the quarrel.",
        "Un voto hecho aquí por dos familias enemistadas se lee todavía en voz alta el mismo día cada año, y ninguna familia recuerda la causa de la disputa.",
    ),
    (
        "Beneath the altar lies a box that the congregation has agreed never to open, and the agreement is renewed with a new signature every generation.",
        "Bajo el altar hay una caja que la comunidad ha acordado no abrir nunca, y el acuerdo se renueva con una firma nueva cada generación.",
    ),
    (
        "A lamp here has been kept burning since before the oldest priest was born, and a sacristan's only duty is to trim it.",
        "Aquí se mantiene una lámpara encendida desde antes de que naciera la persona de más edad que oficia, y la única tarea del sacristán es despabilarla.",
    ),
    (
        "A stranger once gave the temple a heavy book in a language nobody reads, and each priest takes a turn guessing what it says.",
        "Un desconocido regaló una vez al templo un libro pesado en una lengua que nadie lee, y cada oficiante prueba por turnos a adivinar qué dice.",
    ),
    (
        "A storm tore the roof away one night, and the faithful held the service in the open air; the custom of a yearly outdoor day began that morning.",
        "Una tormenta arrancó el tejado una noche, y los fieles celebraron el oficio al aire libre; la costumbre de un día anual a cielo abierto empezó esa mañana.",
    ),
    (
        "It is told that the founder walked a long way carrying a single stone, and the stone now serves as the threshold.",
        "Se cuenta que el fundador caminó mucho cargando una sola piedra, y la piedra sirve ahora de umbral.",
    ),
    (
        "A choir that once quarrelled so badly it split in two now sings the same hymn from opposite ends of the hall, and the echo between them is considered holy.",
        "Un coro que se enemistó tanto que se dividió en dos canta ahora el mismo himno desde los extremos opuestos del salón, y el eco entre ambos se considera sagrado.",
    ),
    (
        "The priest's robe is patched with cloth from every family of the congregation, so that nobody is ever missing from the service.",
        "La túnica de quien oficia está remendada con tela de todas las familias de la comunidad, para que nadie falte nunca al oficio.",
    ),
    (
        "A thief once hid in the rafters overnight and left at dawn, leaving behind everything he had stolen elsewhere; the goods were returned to their owners.",
        "Un ladrón se escondió una vez entre las vigas durante la noche y se fue al amanecer, dejando todo lo que había robado en otra parte; los bienes fueron devueltos a sus dueños.",
    ),
    (
        "A carved door was meant for a larger building, and it has been fitted here sideways ever since; the faithful say this is why prayers are heard.",
        "Una puerta tallada estaba pensada para un edificio mayor, y desde entonces se ha colocado aquí de lado; los fieles dicen que por eso se oyen las plegarias.",
    ),
    (
        "On the longest night, the entire congregation brings a spoonful of oil to refill the lamps, and no one counts how much each person gives.",
        "En la noche más larga, toda la comunidad trae una cucharada de aceite para rellenar las lámparas, y nadie cuenta cuánto da cada cual.",
    ),
]

TRAITS["shrine"] = [
    (
        "A ring of smooth stones surrounds it, each left by a visitor and each, they say, carrying a wish.",
        "Lo rodea un círculo de piedras lisas, cada una dejada por un visitante y cada una, dicen, con un deseo.",
    ),
    (
        "Ribbons of every colour are tied to a nearby branch, and the oldest have faded to the colour of ash.",
        "En una rama cercana hay atadas cintas de todos los colores, y las más viejas han palidecido hasta el color de la ceniza.",
    ),
    (
        "A small bowl of water is always full, and no one has ever been seen filling it.",
        "Un pequeño cuenco de agua siempre está lleno, y nunca se ha visto a nadie llenarlo.",
    ),
    (
        "Visitors touch the stone with two fingers and then their lips, a gesture so old nobody knows its meaning.",
        "Los visitantes tocan la piedra con dos dedos y luego se los llevan a los labios, un gesto tan antiguo que nadie sabe qué significa.",
    ),
    (
        "A single candle burns in a niche, sheltered from the wind by a clay hood blackened with soot.",
        "Una sola vela arde en un nicho, protegida del viento por una caperuza de barro ennegrecida de hollín.",
    ),
    (
        "Fresh flowers appear every morning, and everyone is certain somebody else is leaving them.",
        "Cada mañana aparecen flores frescas, y todos están seguros de que las deja otro.",
    ),
    (
        "A carved face, worn almost smooth by hands, looks out from the stone, and children claim it changes expression.",
        "Un rostro tallado, casi liso por el roce de las manos, mira desde la piedra, y los niños aseguran que cambia de expresión.",
    ),
    (
        "Coins are pressed into the cracks of the base, and the oldest are so worn their faces cannot be told.",
        "Las monedas se hunden en las grietas de la base, y las más viejas están tan gastadas que no se distingue su cara.",
    ),
    (
        "A faded cloth, tied around it each year, forms a thick band the colour of the seasons.",
        "Una tela desvaída, atada cada año a su alrededor, forma una gruesa banda del color de las estaciones.",
    ),
    (
        "The ground in front is worn bare in the shape of a kneeling figure.",
        "El suelo delante está desgastado hasta quedar pelado con la forma de una figura arrodillada.",
    ),
    (
        "Nobody speaks aloud within a few paces of it, and even the dogs seem to lower their voices.",
        "Nadie habla en voz alta a pocos pasos de allí, y hasta los perros parecen bajar la voz.",
    ),
    (
        "Small figures of clay, no bigger than a thumb, are left in rows on a ledge, each one a little different.",
        "Figuritas de barro, no mayores que un pulgar, se dejan en hilera en una repisa, cada una un poco distinta.",
    ),
]
STORIES["shrine"] = [
    (
        "It is said to mark the spot where a stranger once sat down to rest and was never seen to rise, though no one agrees on which direction he came from.",
        "Se dice que marca el lugar donde un desconocido se sentó una vez a descansar y no se le vio levantarse, aunque nadie se pone de acuerdo sobre de dónde vino.",
    ),
    (
        "A man who moved it three times found the stone back in place each spring, and eventually built a fence around it.",
        "Un hombre que la movió tres veces encontró la piedra de nuevo en su sitio cada primavera, y acabó levantando una cerca a su alrededor.",
    ),
    (
        "Its first keeper was a child who said a voice asked her to look after it; she tended it for sixty years and never explained.",
        "Su primera guardiana fue una niña que decía que una voz le había pedido que lo cuidara; lo atendió durante sesenta años y nunca dio explicaciones.",
    ),
    (
        "People leave messages for the dead folded into small squares and slipped into a crack, and the crack never seems to fill.",
        "La gente deja mensajes para los muertos doblados en cuadraditos y metidos en una grieta, y la grieta nunca parece llenarse.",
    ),
    (
        "A feud between two families was ended when each found the other's offering at the foot of the shrine on the same morning.",
        "Una enemistad entre dos familias terminó cuando cada una encontró la ofrenda de la otra a los pies del santuario la misma mañana.",
    ),
    (
        "Travellers believe a coin left here brings them home safely, and a small purse is emptied each year to pay for the upkeep of the place.",
        "Los viajeros creen que una moneda dejada aquí los trae de vuelta sanos, y cada año se vacía una bolsita para pagar el mantenimiento del lugar.",
    ),
    (
        "A craftsman carved the first figure after a dream and spent the rest of his life unable to remember its face, which he said was the point.",
        "Un artesano talló la primera figura tras un sueño y pasó el resto de su vida sin poder recordar su rostro, lo cual, decía, era la gracia.",
    ),
    (
        "Once a year, the people nearby gather here to share a meal, and the first mouthful is always set aside for whoever is absent.",
        "Una vez al año la gente de los alrededores se reúne aquí para compartir una comida, y el primer bocado se aparta siempre para quien falta.",
    ),
    (
        "It was nearly torn down once, and the workmen who came to do it left without a word and refused their wages.",
        "Estuvo a punto de derribarse una vez, y los obreros que fueron a hacerlo se marcharon sin una palabra y rechazaron su paga.",
    ),
    (
        "A line of old marks scratched into its base is read by the keepers as a calendar, though no one has found a year that matches.",
        "Una línea de marcas antiguas rascadas en su base la leen los guardianes como un calendario, aunque nadie ha encontrado un año que coincida.",
    ),
    (
        "A promise whispered here is said to be kept more often than a promise written down.",
        "Se dice que una promesa susurrada aquí se cumple con más frecuencia que una escrita.",
    ),
    (
        "The keeper changes with every generation, chosen not by blood but by whoever is found sitting beside it one dawn.",
        "Cada generación cambia quien cuida el santuario, y no se elige por la sangre sino por quien se encuentra sentado a su lado un amanecer.",
    ),
]

TRAITS["grove"] = [
    (
        "The trees lean slightly toward a clearing at the centre, as if listening.",
        "Los árboles se inclinan ligeramente hacia un claro central, como si escucharan.",
    ),
    (
        "Strips of cloth hang from the low branches, each knotted in a pattern that belongs to one family.",
        "De las ramas bajas cuelgan tiras de tela, cada una anudada con un dibujo propio de una familia.",
    ),
    (
        "No axe, knife or saw is allowed beyond the first oak, and a basket of fallen wood stands there for those who need it.",
        "Más allá del primer roble no se permite hacha, cuchillo ni sierra, y allí hay una cesta de leña caída para quien la necesite.",
    ),
    (
        "A ring of moss-covered stones lies at the centre, and nothing grows inside it but grass.",
        "En el centro hay un círculo de piedras cubiertas de musgo, y dentro de él no crece más que hierba.",
    ),
    (
        "Birds are strangely quiet near the oldest trunk, and loud everywhere else.",
        "Los pájaros callan de forma extraña junto al tronco más viejo, y arman jaleo en todas partes menos ahí.",
    ),
    (
        "A path of pale stepping stones winds in, laid so that it can only be walked slowly.",
        "Un sendero de losas claras serpentea hacia dentro, colocado de modo que solo se puede recorrer despacio.",
    ),
    (
        "Visitors bring a small gift of seed or grain and scatter it at the roots before saying anything.",
        "Los visitantes traen un pequeño regalo de semilla o grano y lo esparcen entre las raíces antes de decir nada.",
    ),
    (
        "A hollow trunk serves as a cupboard for candle stubs, flints and folded notes, and nobody has ever stolen from it.",
        "Un tronco hueco hace de alacena para cabos de vela, pedernales y notas dobladas, y nadie ha robado nunca de él.",
    ),
]
STORIES["grove"] = [
    (
        "The oldest tree is said to have grown from a staff planted by the first keeper, who wished only to rest and never walked again.",
        "Se dice que el árbol más viejo creció de un bastón que plantó el primer guardián, que solo quería descansar y no volvió a caminar.",
    ),
    (
        "Every attempt to chart the grove gives a different count of trees, and the keepers take it as a sign that the grove does not like being measured.",
        "Cada intento de levantar un plano de la arboleda da una cuenta de árboles distinta, y los guardianes lo toman como señal de que no le gusta que la midan.",
    ),
    (
        "A bitter dispute over firewood ended here when both sides found a single fallen limb large enough for the two households.",
        "Una agria disputa por la leña terminó aquí cuando ambas partes hallaron una sola rama caída lo bastante grande para las dos casas.",
    ),
    (
        "A lost child once wandered in at dusk and walked out at dawn with a story that no one could repeat the same way twice.",
        "Un niño perdido entró una vez al anochecer y salió al amanecer con un relato que nadie lograba repetir igual dos veces.",
    ),
    (
        "A lightning-struck trunk was carved into a bench by the keepers, and the first person to sit there is said to have laughed for an hour.",
        "Un tronco alcanzado por un rayo lo tallaron los guardianes como banco, y se dice que la primera persona que se sentó en él rió durante una hora.",
    ),
    (
        "Each newborn in the keeper's family has a sapling planted for them, and the grove has never once refused one.",
        "Por cada recién nacido de la familia de quien cuida la arboleda se planta un retoño, y la arboleda no ha rechazado ninguno jamás.",
    ),
    (
        "Songs sung here are said to be heard again a year later, hummed by someone who never learned them.",
        "Se dice que las canciones cantadas aquí vuelven a oírse un año después, tarareadas por alguien que nunca las aprendió.",
    ),
    (
        "An old agreement forbids anyone from building within a bowshot of the outer trees, and the agreement is read out every spring.",
        "Un viejo acuerdo prohíbe a cualquiera construir a un tiro de arco de los árboles exteriores, y el acuerdo se lee cada primavera.",
    ),
]

TRAITS["bank"] = [
    (
        "Coins are counted aloud in a dull voice, and everyone in the room is expected to count along silently.",
        "Las monedas se cuentan en voz alta con voz monótona, y se espera que todos en la sala cuenten en silencio.",
    ),
    (
        "A heavy iron door stands propped open all day, with a brass plate on it that has been polished past legibility.",
        "Una pesada puerta de hierro permanece abierta todo el día, con una placa de latón pulida hasta no poder leerse.",
    ),
    (
        "Every clerk wears a pair of cotton gloves, and the ledger is never touched with bare hands.",
        "Cada empleado lleva guantes de algodón, y el libro de cuentas nunca se toca con las manos desnudas.",
    ),
    (
        "A scale stands at the counter, and visitors are weighed in coin only after they have been weighed up in the eye.",
        "Una balanza preside el mostrador, y a los visitantes se les pesa en moneda solo tras haberlos pesado con la mirada.",
    ),
    (
        "A tall clock ticks loudly in the hall, and customers say it is set five minutes slow so that no one feels rushed.",
        "Un reloj alto marca con fuerza el tiempo en el vestíbulo, y los clientes dicen que va cinco minutos atrasado para que nadie se sienta apurado.",
    ),
    (
        "Tea is offered before any business, and refusing it is thought to be a small insult.",
        "Se ofrece té antes de cualquier asunto, y rechazarlo se considera una pequeña ofensa.",
    ),
    (
        "Receipts are written in two colours of ink, and the owner is proud of knowing which shade belongs to which year.",
        "Los recibos se escriben con dos colores de tinta, y quien lleva el banco se enorgullece de saber qué tono corresponde a cada año.",
    ),
    (
        "A single stool is placed before the counter, and it is the owner's quiet way of telling borrowers to sit down.",
        "Un único taburete se coloca ante el mostrador, y es la manera discreta de quien lleva el banco de decir a los deudores que se sienten.",
    ),
]
STORIES["bank"] = [
    (
        "The founder started with a single purse and a reputation for returning more than was lent, and the first ledger still lies open on the counter.",
        "El fundador empezó con una sola bolsa y fama de devolver más de lo prestado, y el primer libro de cuentas sigue abierto sobre el mostrador.",
    ),
    (
        "A debtor once repaid a loan with a rare book rather than coin, and the book has remained in the vault, unread, ever since.",
        "Un deudor saldó una vez un préstamo con un libro raro en lugar de moneda, y el libro permanece desde entonces en la cámara, sin leer.",
    ),
    (
        "A locksmith was hired to make a vault that nobody could open, and nobody has, including the locksmith, who died before writing down how.",
        "Se contrató a un cerrajero para hacer una cámara que nadie pudiera abrir, y nadie ha podido, ni siquiera el cerrajero, que murió sin anotar cómo.",
    ),
    (
        "The rule that no loan is made on a Monday dates from a mistake the founder never lived down.",
        "La regla de no conceder préstamos en lunes viene de un error que el fundador nunca logró olvidar.",
    ),
    (
        "A forged note was once passed here so skilfully that the owner framed it, and a placard beside it reads 'better than ours'.",
        "Aquí se coló una vez un pagaré falso con tanta habilidad que quien lleva el banco lo enmarcó, y un cartel a su lado dice «mejor que los nuestros».",
    ),
    (
        "It is said that the vault holds a pledge so old that nobody remembers who gave it or what it was meant to secure.",
        "Se dice que la cámara guarda una prenda tan antigua que nadie recuerda quién la dio ni qué debía garantizar.",
    ),
    (
        "Customers whisper that a debt written in green ink has never once gone unpaid, and nobody has ever dared to ask why.",
        "Los clientes susurran que una deuda escrita con tinta verde no ha quedado jamás sin pagar, y nadie se ha atrevido a preguntar por qué.",
    ),
    (
        "A fire once threatened the building, and the owner saved the ledgers first and the furniture after, a choice the neighbours still discuss.",
        "Un incendio amenazó una vez el edificio, y quien lleva el banco salvó primero los libros de cuentas y después los muebles, una decisión que los vecinos aún comentan.",
    ),
]

TRAITS["scribe"] = [
    (
        "Every surface is covered in sheets of paper held down by stones, and the scribe can find any of them without looking up.",
        "Todas las superficies están cubiertas de hojas sujetas con piedras, y quien lleva el despacho encuentra cualquiera sin levantar la vista.",
    ),
    (
        "The scribe writes with a left hand stained blue to the wrist and refuses to explain why.",
        "Quien lleva el despacho escribe con la mano izquierda teñida de azul hasta la muñeca y se niega a explicar por qué.",
    ),
    (
        "A jar of quills, each trimmed differently, stands by the door, and each customer is invited to choose one.",
        "Un tarro de plumas, cada una cortada de manera distinta, está junto a la puerta, y se invita a cada cliente a elegir una.",
    ),
    (
        "The room smells of lamp oil and damp paper, and a thin cat patrols the shelves for mice.",
        "La sala huele a aceite de lámpara y a papel húmedo, y un gato flaco patrulla los estantes en busca de ratones.",
    ),
    (
        "Letters are read aloud to those who cannot read, and the scribe never repeats what was said once the door has closed.",
        "Las cartas se leen en voz alta a quien no sabe leer, y quien lleva el despacho nunca repite lo dicho una vez cerrada la puerta.",
    ),
    (
        "Charges depend on the length of the message and on whether it is good news; bad news costs a little more.",
        "El precio depende de la longitud del mensaje y de si es buena noticia; las malas cuestan un poco más.",
    ),
    (
        "A small wooden hand on the wall points at a clock that is always a few minutes wrong.",
        "Una pequeña mano de madera en la pared señala un reloj que siempre anda unos minutos desacertado.",
    ),
    (
        "Quiet is enforced with a raised finger, and a crooked sign says that coughing is allowed only in the margins.",
        "El silencio se impone con un dedo alzado, y un cartel torcido dice que solo se puede toser en los márgenes.",
    ),
]
STORIES["scribe"] = [
    (
        "A single page once changed hands here three times in a day, and the story of how the same letter came to be written by three people still amuses the regulars.",
        "Una sola hoja cambió aquí de manos tres veces en un día, y la historia de cómo la misma carta acabó escrita por tres personas sigue divirtiendo a los habituales.",
    ),
    (
        "The first scribe taught himself letters from a gravestone and thought for years that every word ended with a date.",
        "El primer escriba aprendió las letras de una lápida y creyó durante años que todas las palabras acababan en una fecha.",
    ),
    (
        "A will drafted here once contained a single typographical error that took two families a generation to untangle.",
        "Un testamento redactado aquí contenía una sola errata que dos familias tardaron una generación en desenredar.",
    ),
    (
        "It is said that one shelf holds copies of letters never delivered, and that the scribe keeps them out of stubbornness rather than hope.",
        "Se dice que un estante guarda copias de cartas nunca entregadas, y que quien lleva el despacho las conserva por terquedad más que por esperanza.",
    ),
    (
        "A love letter written here in one language, for a lover who spoke another, was reportedly answered by the post in a third.",
        "Una carta de amor escrita aquí en una lengua, para un amante que hablaba otra, fue respondida, según cuentan, en una tercera.",
    ),
    (
        "An apprentice once copied a map so faithfully that the original was thrown away, and the copy has been consulted ever since.",
        "Un aprendiz copió una vez un mapa con tanta fidelidad que se tiró el original, y desde entonces se consulta la copia.",
    ),
    (
        "A stranger paid to have a blank page sealed and kept, and asked that it be handed over only to a person who could say what was written on it.",
        "Un desconocido pagó para que se sellara y guardara una página en blanco, y pidió que solo se entregara a quien supiera decir qué ponía en ella.",
    ),
    (
        "The inkwell on the desk has been refilled for so many years that it is said to hold a few drops from the very first batch.",
        "El tintero del escritorio se ha rellenado durante tantos años que se dice que guarda unas gotas de la primera tanda.",
    ),
]

TRAITS["library"] = [
    (
        "Shelves climb to the ceiling, and a single ladder on wheels is shared by everyone who comes in.",
        "Los estantes suben hasta el techo, y una única escalera con ruedas la comparten todos los que entran.",
    ),
    (
        "Readers must sign a slate before taking a book down, and wipe it clean when they put it back.",
        "Los lectores deben firmar una pizarra antes de bajar un libro, y borrarla al devolverlo.",
    ),
    (
        "A reading table is carved with the initials of everyone who has fallen asleep at it.",
        "Una mesa de lectura lleva grabadas las iniciales de todos los que se han quedado dormidos en ella.",
    ),
    (
        "The air is dry and smells of old leather, and a small stove is lit only for the hour before dusk.",
        "El aire es seco y huele a cuero viejo, y una pequeña estufa solo se enciende la hora previa al anochecer.",
    ),
    (
        "Books are chained to the shelves in one corner and freely lent in another, and the librarian will not explain the difference.",
        "En un rincón los libros están encadenados a los estantes y en otro se prestan libremente, y quien lleva la biblioteca no explica la diferencia.",
    ),
    (
        "A hand-drawn map of the shelves hangs by the door, and half of it is crossed out and redrawn.",
        "Un mapa dibujado a mano de los estantes cuelga junto a la puerta, y la mitad está tachada y vuelta a dibujar.",
    ),
    (
        "Whispering is permitted, but each whisper is answered by the creak of a particular floorboard.",
        "Se permite susurrar, pero cada susurro recibe como respuesta el crujido de una tabla concreta del suelo.",
    ),
    (
        "A bowl of dried flowers sits at the desk, each one pressed from a day when a book was returned late.",
        "Un cuenco de flores secas descansa en el mostrador, cada una prensada de un día en que se devolvió un libro con retraso.",
    ),
]
STORIES["library"] = [
    (
        "The collection began with a single trunk of books abandoned by a traveller, and the first keeper read them all before deciding what to do.",
        "La colección empezó con un baúl de libros abandonado por un viajero, y el primer bibliotecario los leyó todos antes de decidir qué hacer.",
    ),
    (
        "One volume has been missing for decades, and the keepers have left its place on the shelf empty out of stubborn hope.",
        "Un volumen lleva décadas desaparecido, y los bibliotecarios han dejado su hueco vacío en el estante por pura terquedad esperanzada.",
    ),
    (
        "A reader once found a letter pressed between two pages, addressed to whoever would read the book next; the answers fill a second volume.",
        "Un lector encontró una vez una carta entre dos páginas, dirigida a quien leyera el libro después; las respuestas llenan un segundo volumen.",
    ),
    (
        "A scholar who spent a season here bequeathed his entire notebook, and the keepers refuse to catalogue it so that it may never be called finished.",
        "Un erudito que pasó aquí una temporada legó todo su cuaderno, y los bibliotecarios se niegan a catalogarlo para que nunca pueda llamarse acabado.",
    ),
    (
        "Once, a dispute over the meaning of a single word was settled here by opening three dictionaries, none of which agreed.",
        "Una disputa sobre el significado de una sola palabra se zanjó aquí abriendo tres diccionarios, que no coincidían en nada.",
    ),
    (
        "The oldest book is read aloud on one night of the year, and attendance is considered a duty rather than a pleasure.",
        "El libro más antiguo se lee en voz alta una noche del año, y asistir se considera un deber más que un placer.",
    ),
    (
        "A child once hid in the stacks for two days with a lantern and a loaf, and the keepers say she now knows every shelf by heart.",
        "Una niña se escondió una vez entre las estanterías dos días con un farol y una hogaza, y los bibliotecarios dicen que hoy conoce cada estante de memoria.",
    ),
    (
        "The reading lamps are all different, donated by the readers themselves, and are said to be lit in a particular order that nobody wrote down.",
        "Las lámparas de lectura son todas distintas, regaladas por los propios lectores, y se dice que se encienden en un orden concreto que nadie escribió.",
    ),
]

TRAITS["mage"] = [
    (
        "Jars of coloured powder line the windowsill, and the head of the house forbids anyone from shaking them.",
        "Tarros de polvos de colores alinean el alféizar, y quien dirige la casa prohíbe que nadie los agite.",
    ),
    (
        "A faint smell of burnt sugar hangs in the air, and the candles burn a slightly different colour each hour.",
        "En el aire flota un leve olor a azúcar quemado, y las velas arden con un color ligeramente distinto cada hora.",
    ),
    (
        "A brass instrument with too many dials ticks on a shelf, and its readings are written daily on a slate.",
        "En un estante tictaquea un instrumento de latón con demasiados diales, y sus lecturas se anotan cada día en una pizarra.",
    ),
    (
        "The door has three different handles, and only one of them opens it.",
        "La puerta tiene tres tiradores distintos, y solo uno de ellos la abre.",
    ),
    (
        "Visitors are asked to leave their rings at the door, in a dish that is never emptied.",
        "Se pide a los visitantes que dejen los anillos en la puerta, en un plato que nunca se vacía.",
    ),
    (
        "A stuffed owl in the corner has a slightly different expression every day, and the head of the house says it is a coincidence.",
        "Una lechuza disecada en el rincón tiene cada día una expresión algo distinta, y quien dirige la casa dice que es casualidad.",
    ),
    (
        "A chalk circle is drawn on the floor each morning and scrubbed away each night, and nobody may step inside it.",
        "Cada mañana se traza un círculo de tiza en el suelo y cada noche se borra, y nadie puede pisar dentro.",
    ),
    (
        "Questions are answered with a question, and the head of the house keeps a tally of how many were truly useful.",
        "Las preguntas se responden con otra pregunta, y quien dirige la casa lleva la cuenta de cuántas fueron realmente útiles.",
    ),
]
STORIES["mage"] = [
    (
        "An experiment gone wrong once turned every candle in the house blue for a month, and the owners kept the blue candles as a precaution.",
        "Un experimento fallido volvió azules todas las velas de la casa durante un mes, y los dueños conservaron las velas azules por precaución.",
    ),
    (
        "The house was founded by a student who failed an examination elsewhere and set out to prove the examiners wrong; the examiners still send letters.",
        "La casa la fundó un estudiante que suspendió un examen en otro sitio y se propuso demostrar que los examinadores se equivocaban; los examinadores aún escriben cartas.",
    ),
    (
        "A locked cabinet in the back is said to hold an object that was never ordered and never collected, and nobody remembers who left it.",
        "Se dice que un armario cerrado del fondo guarda un objeto que nunca se encargó ni se recogió, y nadie recuerda quién lo dejó.",
    ),
    (
        "A customer once paid in full for a charm that, he insisted, never worked, and has come back every year since to complain.",
        "Un cliente pagó una vez por completo un amuleto que, según insistía, nunca funcionó, y desde entonces vuelve cada año a quejarse.",
    ),
    (
        "A feud with a neighbouring house of the trade ended when both sides discovered they had been writing the same book in secret.",
        "Una enemistad con otra casa del oficio terminó cuando ambas descubrieron que escribían en secreto el mismo libro.",
    ),
    (
        "The previous head of the house vanished one afternoon, leaving a half-finished spell on the table; it has been added to by each successor and is still unfinished.",
        "Quien dirigía la casa antes desapareció una tarde dejando un hechizo a medias sobre la mesa; cada relevo ha añadido algo y sigue inacabado.",
    ),
    (
        "A child's lost tooth was turned into a ring here once, and the ring is still said to bring a particular kind of luck.",
        "Aquí se convirtió una vez el diente perdido de un niño en un anillo, y se dice que el anillo todavía da cierta clase de suerte.",
    ),
    (
        "The sign above the door has changed its wording three times without anyone repainting it, and the owners claim not to mind.",
        "El letrero sobre la puerta ha cambiado de texto tres veces sin que nadie lo repintara, y los dueños aseguran que no les importa.",
    ),
]

TRAITS["stables"] = [
    (
        "Each stall has a name board, and the names are the horses' own as well as the previous tenants'.",
        "Cada cuadra tiene una tablilla con nombre, y los nombres son los de los caballos y también los de los inquilinos anteriores.",
    ),
    (
        "The air smells of hay and warm leather, and the ostler hums a different tune to every animal.",
        "El aire huele a heno y a cuero tibio, y quien cuida las cuadras canturrea una melodía distinta a cada animal.",
    ),
    (
        "A battered saddle hangs by the door and is never for sale, however much is offered.",
        "Una silla de montar maltrecha cuelga junto a la puerta y nunca está en venta, por mucho que se ofrezca.",
    ),
    (
        "Every animal is groomed before being fed, and the ostler says that anyone who rushes the order will be refused service.",
        "A cada animal se le cepilla antes de darle de comer, y quien cuida las cuadras dice que a quien altere el orden se le negará el servicio.",
    ),
    (
        "A line of horseshoes nailed along the beam records every beast that has died here of old age.",
        "Una hilera de herraduras clavadas en la viga recuerda a cada animal que ha muerto aquí de viejo.",
    ),
    (
        "A scruffy goat roams the yard and calms the nervous horses, and is treated with the greatest respect.",
        "Una cabra desaliñada deambula por el patio y calma a los caballos nerviosos, y se la trata con el mayor respeto.",
    ),
    (
        "A water trough carved from a single block of stone stands in the yard, and nobody remembers how it got there.",
        "En el patio hay un abrevadero tallado en un solo bloque de piedra, y nadie recuerda cómo llegó allí.",
    ),
    (
        "The ostler knows each animal by its footfall alone and calls its name before it comes through the gate.",
        "Quien cuida las cuadras reconoce a cada animal solo por sus pasos y dice su nombre antes de que cruce la puerta.",
    ),
]
STORIES["stables"] = [
    (
        "A mare left here by a traveller who never returned is said to have raised three generations of foals, each with the same white sock.",
        "Se cuenta que una yegua dejada aquí por un viajero que no volvió crio tres generaciones de potros, todos con la misma calceta blanca.",
    ),
    (
        "The first ostler won the place in a wager by taming a mule nobody else could mount.",
        "El primer mozo ganó el lugar en una apuesta domando una mula que nadie más lograba montar.",
    ),
    (
        "A fire once started in the hayloft, and every animal was led out before the alarm was raised, as if they had known.",
        "Una vez empezó un fuego en el pajar, y todos los animales fueron sacados antes de dar la alarma, como si lo hubieran sabido.",
    ),
    (
        "A foal born in the dark of the year is said to have been named by the whole house voting, and it was quite the argument.",
        "Se dice que un potro nacido en lo más oscuro del año fue bautizado por votación de toda la casa, y la discusión fue considerable.",
    ),
    (
        "A rider once paid for a month's feed with a sealed box and never came back; the owners have never opened it.",
        "Un jinete pagó una vez un mes de pienso con una caja sellada y no volvió; los dueños nunca la han abierto.",
    ),
    (
        "The oldest stall is kept empty on purpose, and visitors are told it is reserved for an animal that has not yet arrived.",
        "La cuadra más antigua se mantiene vacía a propósito, y a los visitantes se les dice que está reservada para un animal que aún no ha llegado.",
    ),
    (
        "A runaway horse once carried its drunken rider home through the dark, and the rider paid to have its name carved above the door.",
        "Un caballo desbocado llevó una vez a su jinete borracho a casa en plena oscuridad, y el jinete pagó para que su nombre se tallara sobre la puerta.",
    ),
    (
        "The ostler's family has a rule that no animal is ever sold without being asked how it feels about it, and the buyers have learned to wait for the answer.",
        "La familia de quien cuida las cuadras tiene como norma que ningún animal se vende sin preguntarle qué opina, y los compradores han aprendido a esperar la respuesta.",
    ),
]

TRAITS["travel"] = [
    (
        "A great map of rubbed leather covers one wall, with pins of many colours and a few holes where pins have been lost.",
        "Un gran mapa de cuero gastado cubre una pared, con alfileres de muchos colores y algunos agujeros donde se han perdido.",
    ),
    (
        "A row of worn packs sits by the door, each labelled with the name of its former owner and the date it was left.",
        "Una fila de mochilas gastadas descansa junto a la puerta, cada una con el nombre de su antiguo dueño y la fecha en que se dejó.",
    ),
    (
        "A bell hangs by the door and is rung once at every departure, whatever the hour.",
        "Una campana cuelga junto a la puerta y se toca una vez en cada partida, a cualquier hora.",
    ),
    (
        "The guide's boots, resoled so many times that nobody knows their original leather, sit on a shelf like a trophy.",
        "Las botas de quien guía a los viajeros, remontadas tantas veces que nadie conoce su cuero original, descansan en un estante como un trofeo.",
    ),
    (
        "A chalkboard lists the day's departures, and a thick line is drawn under the one that is never allowed to leave late.",
        "Una pizarra enumera las salidas del día, y una línea gruesa subraya la que nunca puede salir con retraso.",
    ),
    (
        "A chest of lost gloves, hats and umbrellas stands in the hall, and any traveller is welcome to borrow one.",
        "En el vestíbulo hay un arcón de guantes, sombreros y paraguas perdidos, y cualquier viajero puede tomar uno prestado.",
    ),
    (
        "Charges are quoted in days rather than coin, and the clerk adjusts them with a wink according to the traveller's patience.",
        "Los precios se dan en días en vez de en monedas, y el empleado los ajusta con un guiño según la paciencia del viajero.",
    ),
    (
        "A small shrine to lost travellers sits on the counter: a lamp, a cup and a folded scrap of cloth.",
        "En el mostrador hay un pequeño altar a los viajeros perdidos: una lámpara, una copa y un trozo de tela doblado.",
    ),
]
STORIES["travel"] = [
    (
        "The firm began when a pair of strangers disagreed over a route so politely that they ended up taking both, in turns.",
        "La casa nació cuando dos desconocidos discreparon sobre una ruta con tanta cortesía que acabaron tomando las dos, por turnos.",
    ),
    (
        "A party once set off with the most careful plans and returned a month early, carrying a goat and no explanation.",
        "Un grupo partió una vez con los planes más cuidadosos y regresó un mes antes, con una cabra y sin explicación.",
    ),
    (
        "The oldest guide here is said never to have lost a traveller, though a few have chosen to stay behind on the way.",
        "Se dice que el guía más veterano nunca ha perdido a un viajero, aunque algunos han decidido quedarse por el camino.",
    ),
    (
        "A ledger of every journey is kept, and the final page of each entry carries a single word chosen by the traveller on return.",
        "Se guarda un registro de cada viaje, y la última página de cada entrada lleva una sola palabra elegida por el viajero al volver.",
    ),
    (
        "A trader once left a crate here for safekeeping and never collected it; the staff air it every spring, just in case.",
        "Un comerciante dejó una vez un cajón en custodia y nunca lo recogió; el personal lo ventila cada primavera, por si acaso.",
    ),
    (
        "An argument between two guides over a shortcut ended in a challenge to a race, and the loser has paid for the winner's supper ever since.",
        "Una discusión entre dos guías por un atajo acabó en un reto de carrera, y el perdedor paga desde entonces la cena del ganador.",
    ),
    (
        "The first of its guides was a child who walked the whole route barefoot to win a bet, and the habit of beginning every journey with a rest has stuck.",
        "El primero de sus guías fue un niño que recorrió toda la ruta descalzo para ganar una apuesta, y quedó la costumbre de empezar cada viaje con un descanso.",
    ),
    (
        "A rival once tried to buy the firm and was shown the ledger; he bought a ticket instead and has been a customer ever since.",
        "Un rival intentó una vez comprar la casa y le enseñaron el registro; compró un pasaje en su lugar y es cliente desde entonces.",
    ),
]

TRAITS["food"] = [
    (
        "The day's first batch is set on the sill, and the neighbours say they can tell the hour by the smell.",
        "La primera hornada del día se pone en el alféizar, y los vecinos dicen que saben la hora por el olor.",
    ),
    (
        "A chalkboard lists today's goods in a hand that wobbles whenever the owner is in a good mood.",
        "Una pizarra enumera los productos del día con una letra que tiembla cada vez que quien lleva el negocio está de buen humor.",
    ),
    (
        "Every customer is given a taste of something before being asked what they want.",
        "A cada cliente se le da a probar algo antes de preguntarle qué quiere.",
    ),
    (
        "Hooks, hams, braids of onions and strings of dried peppers hang so thickly that tall visitors must duck.",
        "De los ganchos cuelgan jamones, trenzas de cebolla y ristras de pimientos secos tan apretados que los visitantes altos deben agacharse.",
    ),
    (
        "The owner weighs everything twice, once for the customer and once, quietly, for the house.",
        "Quien lleva el negocio lo pesa todo dos veces, una para el cliente y otra, discretamente, para la casa.",
    ),
    (
        "A bench by the door is reserved for anyone who has nothing to pay, and they are served last but never least.",
        "Un banco junto a la puerta se reserva para quien no tiene con qué pagar, a quien se sirve el último pero nunca el peor.",
    ),
    (
        "The floor is dusted with flour or sawdust, depending on the day of the week, and customers learn to read it.",
        "El suelo se espolvorea con harina o serrín según el día de la semana, y los clientes aprenden a interpretarlo.",
    ),
    (
        "A small iron bell announces fresh goods, and a rival bell somewhere nearby always answers a moment later.",
        "Una pequeña campana de hierro anuncia lo recién hecho, y una campana rival, en algún lugar cercano, siempre responde un instante después.",
    ),
]
STORIES["food"] = [
    (
        "The recipe for the house's best loaf was won at cards and has never been written down, only passed from mouth to ear.",
        "La receta del mejor producto de la casa se ganó a las cartas y nunca se ha escrito, solo se pasa de boca en oído.",
    ),
    (
        "A feast was once ordered for a hundred guests with a single day's notice, and the owners still treat it as the finest week of their working lives.",
        "Una vez se encargó un banquete para cien invitados con un solo día de aviso, y los dueños aún lo tratan como la mejor semana de su vida laboral.",
    ),
    (
        "A thief who broke in one night left a note thanking the owners for the pie he found on the table, and a coin to pay for it.",
        "Un ladrón que entró una noche dejó una nota agradeciendo a los dueños el pastel hallado en la mesa, y una moneda para pagarlo.",
    ),
    (
        "A feud between two families was reportedly settled over a single basket of warm bread carried between their doors.",
        "Se cuenta que una enemistad entre dos familias se resolvió con un único cesto de pan caliente llevado de una puerta a otra.",
    ),
    (
        "The first owner is said to have begun with a borrowed oven and a single sack of flour, and the sack is hung on the wall as a trophy.",
        "Se dice que el primer dueño empezó con un horno prestado y un único saco de harina, y el saco cuelga de la pared como trofeo.",
    ),
    (
        "A child's bet that she could eat more than the owner led to a contest still told every year, and the owner has never admitted the result.",
        "La apuesta de una niña de que comería más que quien lleva el negocio dio lugar a un concurso que se cuenta cada año, y esa persona nunca ha admitido el resultado.",
    ),
    (
        "A fire in the oven once burned for three days without being tended, and the owner swears the bread that came out of it was the best ever made.",
        "Un fuego del horno ardió una vez tres días sin atenderse, y quien lleva el negocio jura que el pan que salió de él fue el mejor jamás hecho.",
    ),
    (
        "A traveller once gave a handful of unfamiliar seeds in payment, and what grew from them still flavours one of the house's dishes.",
        "Un viajero pagó una vez con un puñado de semillas desconocidas, y lo que creció de ellas aún da sabor a uno de los platos de la casa.",
    ),
]

TRAITS["stores"] = [
    (
        "Every shelf is labelled in two hands, and the quartermaster notes the difference as a matter of pride.",
        "Cada estante está rotulado con dos letras distintas, y quien lleva el almacén señala la diferencia con orgullo.",
    ),
    (
        "Goods are signed out in a thick book, and the quartermaster reads the previous entry aloud before writing a new one.",
        "Los pertrechos se entregan contra firma en un libro grueso, y quien lleva el almacén lee en voz alta la entrada anterior antes de escribir una nueva.",
    ),
    (
        "The air smells of oiled leather and tallow, and lanterns hang from every beam in orderly rows.",
        "El aire huele a cuero engrasado y a sebo, y de cada viga cuelgan farolillos en filas ordenadas.",
    ),
    (
        "A brass scale and a notched ruler hang at the door, and no one is exempt from being measured.",
        "Una balanza de latón y una regla con muescas cuelgan en la puerta, y nadie se libra de ser medido.",
    ),
    (
        "A tin of boiled sweets sits by the counter and is refilled only for those who return their equipment clean.",
        "Una lata de caramelos descansa junto al mostrador y solo se rellena para quienes devuelven su equipo limpio.",
    ),
    (
        "A battered cart is parked in the corner, and nobody is allowed to say what it is waiting for.",
        "Un carro maltrecho está aparcado en un rincón, y nadie puede decir qué espera.",
    ),
    (
        "The quartermaster counts everything twice and never trusts a number that came out the same way both times.",
        "Quien lleva el almacén lo cuenta todo dos veces y nunca se fía de un número que haya salido igual en ambas.",
    ),
    (
        "A chart on the wall shows where each item is stored, and the quartermaster is the only one who understands it.",
        "Un cuadro en la pared muestra dónde está cada cosa, y quien lleva el almacén es el único que lo entiende.",
    ),
]
STORIES["stores"] = [
    (
        "A shipment once arrived with a single extra crate nobody had ordered; it has been opened three times and always held something different.",
        "Una vez llegó un envío con un cajón extra que nadie había pedido; se ha abierto tres veces y cada vez contenía algo distinto.",
    ),
    (
        "The first quartermaster is said to have kept the stores in order by memory alone, and the written inventory was drawn up only after she was gone.",
        "Se dice que la primera intendente mantuvo los pertrechos en orden solo de memoria, y el inventario escrito se hizo cuando ya no estaba.",
    ),
    (
        "A shortage of lamp oil once forced the keepers to ration light, and the custom of beginning each meeting in the dark outlived the shortage.",
        "Una escasez de aceite de lámpara obligó una vez a racionar la luz, y la costumbre de empezar cada reunión a oscuras sobrevivió a la escasez.",
    ),
    (
        "An old coat hangs in the corner, said to belong to the last person who ever asked for something the stores could not supply.",
        "En un rincón cuelga un abrigo viejo, que según se dice perteneció a la última persona que pidió algo que los pertrechos no pudieron proporcionar.",
    ),
    (
        "A clerk's error once sent a hundred pairs of boots to the wrong place, and the mistake has been the stores' favourite cautionary tale since.",
        "El error de un empleado envió una vez cien pares de botas al lugar equivocado, y desde entonces ese fallo es la historia de advertencia favorita de los pertrechos.",
    ),
    (
        "A locked cupboard holds the quartermaster's private ledger, and it is said that no two entries agree on the price of salt.",
        "Un armario cerrado guarda el libro privado de quien lleva el almacén, y se dice que no hay dos anotaciones que coincidan en el precio de la sal.",
    ),
    (
        "The quartermaster's rule that nothing leaves without a signature once held up a visiting dignitary for an hour, to everyone's quiet delight.",
        "La norma de quien lleva el almacén de que nada sale sin firma retuvo una vez una hora a un dignatario de visita, para deleite silencioso de todos.",
    ),
    (
        "A spare key to everything hangs on a nail, and the quartermaster has refused for years to say what it opens.",
        "Una llave maestra cuelga de un clavo, y quien lleva el almacén se niega desde hace años a decir qué abre.",
    ),
]

TRAITS["craft"] = [
    (
        "Half-finished work covers the benches, and every piece wears a tag with the name of the person who asked for it.",
        "Trabajos a medias cubren los bancos, y cada pieza lleva una etiqueta con el nombre de quien la encargó.",
    ),
    (
        "The maker works with the door open and talks to the work as if it could answer.",
        "Quien lleva el taller trabaja con la puerta abierta y habla a la obra como si pudiera responder.",
    ),
    (
        "A shelf of rejected pieces stands above the bench, kept as a reminder, and every one of them is better than most things for sale elsewhere.",
        "Sobre el banco hay un estante de piezas rechazadas, guardadas como recordatorio, y cada una es mejor que la mayoría de lo que se vende en otras partes.",
    ),
    (
        "Tools hang on a board in the exact shape of their own outline, so that a missing one leaves a plain gap.",
        "Las herramientas cuelgan de un tablero con el contorno dibujado de cada una, de modo que si falta alguna queda un hueco evidente.",
    ),
    (
        "The maker will not take a commission without first being told who it is for and what they are like.",
        "Quien lleva el taller no acepta un encargo sin que antes le digan para quién es y cómo es esa persona.",
    ),
    (
        "A wall of samples is kept at eye level, and each is labelled with the year and the mistake that taught the most.",
        "Una pared de muestras se mantiene a la altura de los ojos, cada una rotulada con el año y el error del que más se aprendió.",
    ),
    (
        "The workshop smells of shavings, wax and a faint hint of burnt toast that nobody can explain.",
        "El taller huele a virutas, cera y un ligero aroma a tostada quemada que nadie sabe explicar.",
    ),
    (
        "Customers are asked to sit and watch the work for a moment before they speak, and many leave without asking anything.",
        "Se pide a los clientes que se sienten a mirar el trabajo un momento antes de hablar, y muchos se marchan sin preguntar nada.",
    ),
]
STORIES["craft"] = [
    (
        "The founder's masterpiece was sold on the day it was finished to a buyer who paid in cash and never gave a name, and the founder has been trying to make another like it ever since.",
        "La obra maestra de la fundadora se vendió el día en que se terminó a un comprador que pagó en efectivo y no dio nombre, y desde entonces intenta hacer otra igual.",
    ),
    (
        "A single order once took four years to complete, and the customer, when she finally returned, said it was the first time she had been early.",
        "Un solo encargo tardó cuatro años en completarse, y la clienta, cuando por fin volvió, dijo que era la primera vez que llegaba pronto.",
    ),
    (
        "A rival once tried to hire away the maker's apprentice, and the apprentice declined on the grounds that the rival's tools were arranged badly.",
        "Un rival intentó una vez llevarse al aprendiz de quien lleva el taller, y el aprendiz declinó alegando que las herramientas del rival estaban mal ordenadas.",
    ),
    (
        "An old bench in the corner is said to have been carved by the maker's grandmother, and nobody has ever dared to lean on it.",
        "Se dice que un viejo banco del rincón lo talló la abuela de quien lleva el taller, y nadie se ha atrevido nunca a apoyarse en él.",
    ),
    (
        "A fire once destroyed the shop's stock, and the neighbours came the next morning each carrying one thing for the maker to begin again.",
        "Un fuego destruyó una vez las existencias del taller, y a la mañana siguiente los vecinos llegaron cada uno con una cosa para que quien lleva el taller empezara de nuevo.",
    ),
    (
        "It is said that a piece made here and lost long ago turns up in different places, and each time its owner swears they bought it new.",
        "Se dice que una pieza hecha aquí y perdida hace mucho aparece en distintos lugares, y cada vez su dueño jura que la compró nueva.",
    ),
    (
        "The maker once refused an enormous commission because the customer insisted on being rushed, and the story of the refusal is now the shop's best advertisement.",
        "Quien lleva el taller rechazó una vez un encargo enorme porque el cliente insistía en que se hiciera con prisa, y la historia del rechazo es hoy el mejor anuncio del taller.",
    ),
    (
        "The first thing ever made here was an apology, in the form of a small carved box, to a neighbour who never opened it.",
        "Lo primero que se hizo aquí fue una disculpa, en forma de pequeña caja tallada, para un vecino que nunca la abrió.",
    ),
]

TRAITS["guards"] = [
    (
        "A row of cloaks in one colour hangs by the door, and the hired hands change them only when the cloth wears through.",
        "Una hilera de capas de un mismo color cuelga junto a la puerta, y los contratados solo las cambian cuando la tela se gasta.",
    ),
    (
        "The recruiter asks every client three questions and writes down only the answer to the third.",
        "Quien dirige la compañía hace tres preguntas a cada cliente y solo anota la respuesta a la tercera.",
    ),
    (
        "A battered drum stands in the corner and is struck once at the start of every contract.",
        "Un tambor abollado reposa en un rincón y se toca una vez al comienzo de cada contrato.",
    ),
    (
        "Each hired hand carries a small wooden token with a number, and the recruiter knows every token by weight.",
        "Cada contratado lleva una pequeña ficha de madera con un número, y quien dirige la compañía reconoce cada ficha por el peso.",
    ),
    (
        "Boots are polished to a shine in the entrance, and the polish is applied in full view of every customer.",
        "Las botas se lustran hasta brillar en la entrada, y se hace a la vista de todos los clientes.",
    ),
    (
        "A chart of rotations covers one wall, and the recruiter will only discuss it with clients who have read it first.",
        "Un cuadro de turnos cubre una pared, y quien dirige la compañía solo lo comenta con los clientes que lo han leído antes.",
    ),
    (
        "A list of rules hangs by the counter, and the first of them is that no job is ever started on an empty stomach.",
        "Junto al mostrador cuelga una lista de reglas, y la primera es que nunca se empieza un trabajo con el estómago vacío.",
    ),
    (
        "A tin cup sits on the counter for tips, and the recruiter swears every coin in it goes to a different cause each week.",
        "Una taza de hojalata está sobre el mostrador para las propinas, y quien dirige la compañía jura que cada moneda va a una causa distinta cada semana.",
    ),
]
STORIES["guards"] = [
    (
        "The company was founded by two people who met guarding the same door from opposite sides, and who agreed afterwards that it had been a very polite quarrel.",
        "La compañía la fundaron dos personas que se conocieron vigilando la misma puerta desde lados opuestos, y que acordaron luego que había sido una disputa muy educada.",
    ),
    (
        "A job once ended after a single night when the hired hands discovered that the thing they were guarding was a very large cat.",
        "Un trabajo terminó una vez tras una sola noche, cuando los contratados descubrieron que lo que custodiaban era un gato muy grande.",
    ),
    (
        "A contract here once ran for twenty years, and the guarded party reportedly left each guard a hand-written note on their last day.",
        "Un contrato de aquí duró una vez veinte años, y la parte custodiada dejó, según cuentan, una nota manuscrita a cada guardia el último día.",
    ),
    (
        "A client once tried to hire the whole company to guard a rumour, and the recruiter took the money and wrote a very good rumour in return.",
        "Un cliente intentó una vez contratar a toda la compañía para custodiar un rumor, y quien dirige la compañía aceptó el dinero y escribió a cambio un muy buen rumor.",
    ),
    (
        "The first captain is said to have carried the same worn pouch for thirty years, and nobody knows what it held, because it was buried with her.",
        "Se dice que la primera capitana llevó la misma bolsita gastada durante treinta años, y nadie sabe qué contenía, porque se enterró con ella.",
    ),
    (
        "A duel between two members was settled here by letting each guard the other's door for a night, and the habit of swapping posts remains.",
        "Un duelo entre dos miembros se resolvió aquí dejando que cada uno custodiara la puerta del otro una noche, y la costumbre de intercambiar puestos permanece.",
    ),
    (
        "A refused job is recorded in a book of its own, and the recruiter reads from it aloud each year as a kind of warning.",
        "Un trabajo rechazado se anota en un libro aparte, y quien dirige la compañía lo lee en voz alta cada año como una especie de advertencia.",
    ),
    (
        "Once, a company ghost story was told so often that a new recruit was found guarding an empty room, certain somebody had told him to.",
        "Una vez la historia de fantasmas de la compañía se contó tanto que se halló a un recluta vigilando una sala vacía, convencido de que alguien se lo había ordenado.",
    ),
]

TRAITS["intrigue"] = [
    (
        "The door has no sign, only a small chalk mark that changes position every few days.",
        "La puerta no tiene letrero, solo una pequeña marca de tiza que cambia de sitio cada pocos días.",
    ),
    (
        "A single candle burns in the window of a room otherwise kept dark, and visitors are expected to ask no questions about it.",
        "Una sola vela arde en la ventana de una sala que por lo demás se mantiene a oscuras, y no se espera que los visitantes pregunten por ella.",
    ),
    (
        "Visitors are asked to sit with their backs to the wall, and the chairs are arranged so that there is no other way to sit.",
        "Se pide a los visitantes que se sienten de espaldas a la pared, y las sillas están dispuestas de modo que no hay otra manera de sentarse.",
    ),
    (
        "The conversation begins with a remark about the weather, and the whole thing is over by the time the second remark is made.",
        "La conversación empieza con un comentario sobre el tiempo, y todo ha terminado cuando se hace el segundo.",
    ),
    (
        "A deck of cards lies on the table, and no one ever deals them.",
        "Sobre la mesa hay una baraja, y nadie reparte nunca.",
    ),
    (
        "Anyone who enters is offered a drink they did not ask for, and what they do with it is noted.",
        "A quien entra se le ofrece una bebida que no pidió, y lo que haga con ella se anota.",
    ),
    (
        "A tidy shelf of identical grey books stands by the door, and the owner says each one is blank.",
        "Junto a la puerta hay un estante ordenado de libros grises idénticos, y quien regenta el local dice que todos están en blanco.",
    ),
    (
        "The owner wears gloves indoors and out, and keeps a cat that is said to know all the secrets of the house.",
        "Quien regenta el local usa guantes dentro y fuera, y tiene un gato que, según se dice, conoce todos los secretos de la casa.",
    ),
]
STORIES["intrigue"] = [
    (
        "The house began as an ordinary shop and grew into something else when the owner got in the habit of listening more than selling.",
        "La casa empezó como una tienda corriente y se convirtió en otra cosa cuando quien regenta el local se acostumbró a escuchar más que a vender.",
    ),
    (
        "A well-known liar once came here to buy a lie for a friend, and left with the truth, free of charge, which he considered an insult.",
        "Un conocido mentiroso vino aquí a comprar una mentira para un amigo, y se fue con la verdad, gratis, lo cual consideró un insulto.",
    ),
    (
        "It is said that the owner has never forgotten a face and has never spoken a name aloud, and that the two facts are related.",
        "Se dice que quien regenta el local no ha olvidado nunca un rostro ni ha pronunciado nunca un nombre en voz alta, y que ambos hechos están relacionados.",
    ),
    (
        "A burglar who broke in one night found nothing to steal but a note on the table that read 'next time, use the door', and has been a regular since.",
        "Un ladrón que entró una noche no encontró nada que robar salvo una nota en la mesa que decía «la próxima vez, usa la puerta», y es cliente habitual desde entonces.",
    ),
    (
        "A feud between two rival houses was started here by a single misheard whisper and ended, years later, by a second one.",
        "Una enemistad entre dos casas rivales empezó aquí por un solo susurro mal oído y terminó, años después, por un segundo.",
    ),
    (
        "A stranger once left a sealed packet to be sold to the highest bidder and never returned; the packet has not been sold, and no one admits to wanting it.",
        "Un desconocido dejó una vez un paquete sellado para venderlo al mejor postor y no regresó; el paquete no se ha vendido, y nadie admite quererlo.",
    ),
    (
        "A map pinned to the back wall is said to show the places where every secret of the house is hidden, though half of it is deliberately wrong.",
        "Se dice que un mapa clavado en la pared del fondo muestra dónde está escondido cada secreto de la casa, aunque la mitad es deliberadamente falsa.",
    ),
    (
        "An investigator once spent a month here asking questions and left having been asked far more, and wrote a book about the experience that nobody believes.",
        "Una investigadora pasó aquí un mes haciendo preguntas y se fue habiendo respondido muchas más, y escribió un libro sobre la experiencia que nadie cree.",
    ),
]

# Content version 8 appends many more traits and stories to every family, after the version-1
# lists, so that the index of each older text stays what it was
for _family, _block in TRAITS_8.items():
    TRAITS[_family] += added_pairs(8, _block)
for _family, _block in STORIES_8.items():
    STORIES[_family] += added_pairs(8, _block)
