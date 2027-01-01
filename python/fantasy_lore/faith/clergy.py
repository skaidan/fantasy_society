"""Who serves a faith and how it gets along with the people (the format of ``pieces``).

Tags here also say the size (village, post, villa, city, capital, fort), ``home`` for a settlement
without a place of worship, ``clergy`` when someone of the sheet serves the faith, and what the
laws read of the place (poor, rich, lawless, theocracy, crown, leaderless, anarchy).
"""

# How the clergy is organised, by size
ORDER = """
village|post !home || One person does all of it: rites, burials, advice and the sweeping. || Una sola persona lo hace todo: ritos, entierros, consejos y la escoba.
village|post !home || The rites rest on a lone servant of the faith who also has a trade or a plot to tend. || Los ritos recaen en una sola persona que además tiene oficio o huerto que atender.
village|post !home || There is no hierarchy to speak of; whoever serves answers to the neighbours first. || No hay jerarquía que valga: quien sirve responde primero ante los vecinos.
village|post !home || The office passes to whoever the last one taught, if the village agrees. || El cargo pasa a quien enseñó la persona anterior, si el vecindario está conforme.
village|post !home || Serving the faith here means being woken at any hour for a birth or a death. || Servir aquí a la fe significa que te despierten a cualquier hora por un parto o una muerte.
post !home || The one who serves also keeps a bench and a blanket for travellers with nowhere to pray. || Quien sirve guarda además un banco y una manta para viajeros sin dónde rezar.
villa !home || A small household serves the faith: one who leads and a few neighbours who help by turns. || Sirve a la fe una casa pequeña: alguien que dirige y unos vecinos que ayudan por turnos.
villa !home || The leader of the rites keeps the calendar, and lay helpers keep everything else. || Quien dirige los ritos lleva el calendario, y los ayudantes seglares todo lo demás.
villa !home || Two or three families take it in turns to sponsor the rites, and expect to be consulted. || Dos o tres familias se turnan para costear los ritos y esperan que se les consulte.
villa !home || One seat of the faith serves the villa and the farms about it, with long walks on feast days. || Una sola sede de la fe atiende la villa y las alquerías, con largas caminatas en fiestas.
villa !home || Novices come for a year to learn the rites and most go back to their fields. || Llegan novicios un año a aprender los ritos y casi todos vuelven a sus campos.
villa !home || Decisions are taken by the one who serves and a bench of three elders. || Decide quien sirve junto con un banco de tres ancianos.
city !home || A chapter of clergy shares the rites by districts and meets weekly to disagree. || Un cabildo se reparte los ritos por distritos y se reúne cada semana para discrepar.
city !home || The chapter has a senior voice, a treasurer and a good many people waiting for either post. || El cabildo tiene una voz principal, un tesorero y no poca gente esperando uno de los dos puestos.
city !home || Each district has its own house of prayer and its own temper; the chapter tries to make them sing alike. || Cada distrito tiene su casa de oración y su genio, y el cabildo intenta que canten igual.
city !home || Orders of lay brothers and sisters run the sickbeds and the soup, under the chapter's eye. || Cofradías de seglares llevan las camas de enfermos y la sopa bajo la mirada del cabildo.
city !home || Promotion goes by years served, which keeps the young ones restless. || Se asciende por antigüedad, lo que tiene inquietos a los jóvenes.
city !home || The clergy run a school in which reading is taught along with the rites. || El clero lleva una escuela donde se enseña a leer junto con los ritos.
capital !home || A high seat rules the faith from here, with a council under it and letters going out to every province. || Una sede suprema rige la fe desde aquí, con un consejo debajo y cartas a todas las provincias.
capital !home || The high seat appoints, judges its own and keeps an archive that few are allowed to read. || La sede suprema nombra, juzga a los suyos y guarda un archivo que pocos pueden leer.
capital !home || There are ranks within ranks, and a newcomer spends a year learning whom to bow to. || Hay rangos dentro de los rangos, y quien llega pasa un año aprendiendo a quién inclinarse.
capital !home || The head of the faith is chosen behind closed doors, and the city bets on it. || Quien encabeza la fe se elige a puerta cerrada, y la ciudad hace apuestas.
capital !home || Envoys of the high seat sit at court, and envoys of the court are never far from the high seat. || La sede suprema tiene enviados en la corte, y la corte nunca anda lejos de la sede.
capital !home || The high seat trains the clergy of lesser towns and sends the awkward ones farthest. || La sede forma al clero de los pueblos y manda más lejos a los incómodos.
fort !home || The chaplaincy answers to the garrison, under orders like everyone else. || La capellanía depende de la guarnición y está a las órdenes como todo el mundo.
fort !home || The chaplaincy is a posting: it lasts as long as the command says. || La capellanía es un destino: dura lo que diga el mando.
fort !home || Rites are held at the change of guard so that every shift can attend one. || Los ritos se celebran en el relevo para que cada turno asista a alguno.
fort !home || Serving the faith here means hearing soldiers out, writing their letters and burying them. || Servir aquí a la fe es escuchar a los soldados, escribirles las cartas y enterrarlos.
fort !home || Between chaplaincy and command there is a plain rule: one does not give the other's orders. || Entre capellanía y mando hay una regla clara: ninguno da las órdenes del otro.
fort !home || The rites are a duty on the roster, and veterans lend a hand with them. || Los ritos figuran en el cuadrante como un servicio más, y los veteranos echan una mano.
home || No priest lives here: the eldest of each house leads the words at table. || Aquí no vive ningún sacerdote: en cada casa dirige las palabras la persona de más edad.
home || Nobody holds an office; whoever remembers the words best says them. || Nadie tiene cargo: dice las palabras quien mejor las recuerda.
home || Without clergy, the rites are a household matter, learned by watching. || Sin clero, los ritos son cosa de cada casa y se aprenden mirando.
"""

WEAR = """
!home || For the rites they wear an undyed robe with one coloured cord. || Para los ritos visten una túnica sin teñir con un cordón de color.
!home || They are known by a short cape and a lamp token on the chest. || Se les conoce por una capa corta y una lamparilla colgada al pecho.
!home || Their one mark is a sash, taken off for ordinary work. || Su única señal es una faja, que se quitan para el trabajo diario.
!home || They go bareheaded in every weather while serving. || Mientras sirven van sin cubrirse, haga el tiempo que haga.
!home || They dress in grey, patched where it wears, and make no apology for it. || Visten de gris, remendado donde se gasta, y no se disculpan por ello.
!home rich|capital|city || On great days the vestments are heavy with stitched thread that took years to finish. || En los grandes días las vestiduras pesan de tanto bordado, que llevó años.
!home fort || Over the mail goes a plain white band, and that is all the vestment there is. || Sobre la cota va una banda blanca lisa, y no hay más vestidura.
!home spirits|folk || A string of small things from the land hangs at the neck: a seed, a shell, a pierced stone. || Del cuello cuelgan cosillas de la tierra: una semilla, una concha, una piedra agujereada.
!home underground || A lamp is worn on the brow even where there is light enough. || Llevan un candil en la frente incluso donde sobra luz.
home || Whoever leads wears a clean cloth over the shoulder, and that is all. || Quien dirige se pone un paño limpio al hombro, y nada más.
"""

PAY = """
!home !fort || They are paid in kind: eggs, firewood, a share of the baking. || Cobran en especie: huevos, leña y una parte del horno.
!home !fort || A tenth of the harvest or of the takings is theirs, and is seldom given in full. || Les toca un diezmo de la cosecha o de las ventas, que rara vez llega entero.
!home !fort || They live on fees for weddings, burials and blessings, posted on the door. || Viven de las tarifas por bodas, entierros y bendiciones, clavadas en la puerta.
!home !fort || An endowment of fields and rents keeps them, and the accounts are a sore point. || Los mantiene una dotación de campos y rentas, y las cuentas escuecen.
!home !fort poor || There is no wage at all; households feed them by turns. || No hay sueldo: las casas les dan de comer por turnos.
!home city|capital || They draw a stipend from the treasury of the faith, larger the higher the rank. || Perciben una asignación del tesoro de la fe, mayor cuanto más alto el rango.
!home fort || They draw a soldier's pay and an extra measure of wine for burials. || Cobran paga de soldado y una ración más de vino por cada entierro.
!home fort || Their pay comes with the garrison's, and as late. || La paga les llega con la de la guarnición y con el mismo retraso.
!home trade|post || Travellers' offerings make up most of their living, which rises and falls with the road. || Viven sobre todo de las ofrendas de viajeros, que suben y bajan con el camino.
home || Nobody is paid; the one who leads is served first at the meal. || Nadie cobra: a quien dirige se le sirve primero.
"""

# How the faith and the people get along: the mood, then the conditions
MOODS = """
devout !home || Most people here mean what they say at their prayers, and the clergy are trusted with quarrels. || Aquí casi todos rezan de corazón, y se confían las riñas al clero.
devout - || The faith is part of the day like bread: nobody remarks on it, and nobody skips it. || La fe forma parte del día como el pan: nadie la comenta y nadie se la salta.
devout home || Every household keeps the words with care, and teaches them before letters. || Cada casa cuida las palabras y las enseña antes que las letras.
lukewarm !home || People turn up for births, burials and feasts, and have other things to do otherwise. || La gente acude a nacimientos, entierros y fiestas; el resto del tiempo tiene otras cosas.
lukewarm - || The faith is respected the way an old relative is: warmly, briefly and not too often. || A la fe se la respeta como a un pariente viejo: con cariño, un rato y no muy a menudo.
lukewarm home || The words are said when someone falls ill and forgotten when the harvest is good. || Las palabras se dicen cuando alguien enferma y se olvidan cuando la cosecha es buena.
split !home || Half the people want the rites as they were and half as they are now, and they sit apart. || Medio pueblo quiere los ritos de antes y medio los de ahora, y se sientan separados.
split - || Old and young do not agree on what the faith asks, and meals have suffered for it. || Mayores y jóvenes no se ponen de acuerdo en lo que pide la fe, y las comidas lo han notado.
split home || Two families teach the words differently and each is sure the other has them wrong. || Dos familias enseñan las palabras de distinta manera y cada una está segura de que la otra se equivoca.
resentful !home || People grumble at what the clergy collect and pay it late, short or in bruised fruit. || La gente rezonga por lo que recauda el clero y paga tarde, de menos o con fruta golpeada.
resentful !home || The faithful still believe; it is the collectors they cannot abide. || Los fieles siguen creyendo; a quienes no tragan es a los recaudadores.
resentful !home poor || Hungry households see full storerooms behind the house of prayer, and they talk. || Las casas con hambre ven llenos los almacenes de la casa de oración, y hablan.
rival !home || Another teaching is winning listeners, and the clergy have begun to name names. || Otra enseñanza gana oyentes, y el clero ha empezado a dar nombres.
rival !home || A preacher of another reading fills a room every week, not far from the house of prayer. || Un predicador de otra lectura llena una sala cada semana, no lejos de la casa de oración.
rival !home cult|heresy || This faith is the newcomer, and the older one has friends who have not given up. || Esta fe es la recién llegada, y la anterior tiene amigos que no se han rendido.
court !home !leaderless !anarchy || Those who govern lean on the faith: decrees are read from its doorstep. || Quien gobierna se apoya en la fe: los bandos se leen desde su umbral.
court !home theocracy || Faith and rule are one house here, and doubting either is awkward. || Aquí fe y gobierno son una sola casa, y dudar de cualquiera de los dos es incómodo.
court !home !leaderless !anarchy || The rulers pay for the great rites and expect to be praised in them. || Los gobernantes pagan los grandes ritos y esperan que en ellos se les alabe.
"""

SIGNS = """
devout !home || The step of the house of prayer is worn hollow and swept daily. || El escalón de la casa de oración está hundido de tanto pisarlo y se barre a diario.
devout - || Shops shut for the holy days without being told. || Las tiendas cierran en los días santos sin que nadie lo mande.
devout - || People touch the doorframe and murmur before setting out. || La gente toca el marco de la puerta y murmura antes de salir.
devout - || Children play at holding rites, with great seriousness. || Los niños juegan a celebrar ritos con mucha seriedad.
lukewarm !home || The roof of the house of prayer has waited two years for a collection. || El tejado de la casa de oración lleva dos años esperando una colecta.
lukewarm - || The holy words are mumbled by people who plainly know only the ending. || Las palabras santas las farfulla gente que solo se sabe el final.
lukewarm - || The market does its best trade on the quietest holy day. || El mercado vende más que nunca en el día santo más callado.
lukewarm - || Candles are lit and left by people already walking away. || Las velas las encienden y las dejan quienes ya se están yendo.
split - || Feast days are kept twice, a week apart, by people who share a wall. || Las fiestas se celebran dos veces, con una semana de diferencia, entre gente que comparte tabique.
split - || A painted word on a wall has been scrubbed off and painted again. || Una palabra pintada en un muro se ha borrado y se ha vuelto a pintar.
split - || Some greet with the old blessing and some pointedly do not. || Unos saludan con la bendición antigua y otros, adrede, no.
split !home || Burials have become the place where the argument starts again. || Los entierros se han vuelto el sitio donde la discusión vuelve a empezar.
resentful !home || The offering bowl holds buttons and clipped coins. || En el cuenco de las ofrendas aparecen botones y monedas recortadas.
resentful !home || A rude song about a well-fed priest is popular and no one admits to writing it. || Corre una copla grosera sobre un cura bien cebado y nadie admite haberla escrito.
resentful !home || Sacks of tithe grain arrive with stones at the bottom. || Los sacos del diezmo llegan con piedras en el fondo.
resentful !home || Households hide a hen or two before the collector calls. || Las casas esconden alguna gallina antes de que pase quien recauda.
rival !home || Chalk marks on certain doors show where the other meetings are. || Unas marcas de tiza en ciertas puertas señalan dónde son las otras reuniones.
rival !home || The clergy count heads at the rites and write down the gaps. || El clero cuenta cabezas en los ritos y apunta los huecos.
rival !home || Two blessings are offered for every newborn, and families choose in private. || A cada recién nacido se le ofrecen dos bendiciones, y las familias eligen en privado.
rival !home || Pamphlets turn up under doors and are burned in public. || Aparecen hojas bajo las puertas y se queman en público.
court !home !leaderless !anarchy || The best seats at the rites go by rank and not by who arrives first. || Los mejores sitios en los ritos se dan por rango y no por llegada.
court !home !leaderless !anarchy || Clergy are seen leaving the ruler's door at odd hours. || Se ve al clero salir de la casa de quien gobierna a horas raras.
court !home !leaderless !anarchy || Sermons have lately agreed very closely with the latest decree. || Los sermones coinciden últimamente muchísimo con el último bando.
court !home !leaderless !anarchy || A new bell bears the donor's name in larger letters than the blessing. || Una campana nueva lleva el nombre del donante en letras mayores que la bendición.
"""
