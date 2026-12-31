"""The laws of a place and the reasons for them: original pieces in English and Spanish.

One law a line, ``theme conditions || English || Spanish``, and under it its own reasons, one a
line, ``+ English || Spanish``: a reason is written for one law only. The conditions are tokens of
``laws.law_tags``, separated by spaces (all must hold); ``a|b`` holds when either does, ``!a``
when ``a`` does not, and ``-`` means always. The theme keeps one list from repeating itself.
The marks are ``{town}``, ``{feast}``, ``{deity}`` and ``{fac}``; the Spanish also has
``{de_town}``, ``{de_feast}``, ``{de_fac}`` and ``{a_fac}``. ``docs/LAWS.md`` tells the rest.
"""

from __future__ import annotations

# The laws that say what a note on the trade says: they are on the list whenever the note is.
# The text is how the English note starts, or a phrase of it.
NOTE_LAWS = {
    "Water is rationed to caravans": "wells",
    "Selling arms to strangers": "arms",
    "Nothing is bought or sold on the holy day": "holy_day",
    "Cutting and selling timber": "timber",
    "Seed grain may not be sold": "seed_grain",
    "Food is not allowed to leave": "winter_food",
    "no stranger sells retail": "strangers_retail",
    "Sales above a certain sum": "notary",
    "The gates close at dusk": "gates",
    "Royal officers may buy first": "royal_first",
    "Harbour dues are collected": "harbour_dues",
    "A toll is taken at the entrance": "toll",
}

LAWS = """
# The laws the trade notes also tell: the key stands after "=".
water =wells desert || Water may not be sold anywhere but at the wells. || No se puede vender agua fuera de los pozos.
+ Sales away from the wells once left the poorest paying double for muddy water. || Cuando se vendía lejos de los pozos, los más pobres acababan pagando el doble por agua turbia.
+ The wells are where anyone can see what is being drawn and how clean it is. || En los pozos cualquiera puede ver cuánta agua se saca y lo limpia que está.
war =arms war|fort|citadel || No one may sell arms to a stranger without a written permit. || Nadie puede vender armas a un forastero sin permiso escrito.
+ A blade sold to a passing stranger once came back in a raid. || Un arma vendida a un forastero de paso volvió una vez en un asalto.
+ Those in command want to know who carries what. || Quienes mandan quieren saber quién lleva qué.
faith =holy_day temple || Nothing is bought or sold on the holy day. || En el día sagrado no se compra ni se vende.
+ The day is given to the rites, and the scales would draw people away. || El día se dedica a los ritos, y las balanzas apartarían a la gente de ellos.
+ A market once held on that day ended badly, and nobody has wanted to try again. || Un mercado abierto en ese día acabó mal, y nadie ha querido repetirlo.
land =timber forest || No tree may be felled for sale without the warden's mark. || No se puede talar un árbol para venderlo sin la marca del guardabosques.
+ Whole slopes were once stripped bare for quick money. || Hubo un tiempo en que se pelaron laderas enteras por dinero rápido.
+ The warden's mark tells which trees can be spared. || La marca del guardabosques señala qué árboles se pueden perder.
land =seed_grain farm|plains || Seed grain may not be sold outside the place before sowing. || Antes de la siembra no se puede vender fuera el grano de simiente.
+ One spring there was nothing left to sow. || Una primavera no quedó nada que sembrar.
land =winter_food cold|tundra || In the deep of winter no food may leave the place. || En lo más crudo del invierno no puede salir comida del lugar.
+ A trader once bought up the stores, and the thaw came late. || Un tratante compró una vez las reservas, y el deshielo llegó tarde.
market =strangers_retail fac:guild || No stranger may sell retail without the leave of {fac}. || Ningún forastero puede vender al menudeo sin licencia {de_fac}.
+ The masters do not mean to be undersold at their own door. || Los maestros no piensan dejar que les vendan más barato en su propia puerta.
+ A pedlar once sold bad goods and was gone before anyone noticed. || Un buhonero vendió una vez género malo y se esfumó antes de que nadie se diera cuenta.
market =notary urban || A sale above a certain sum is void unless a notary writes it down. || Toda venta que pase de cierta suma es nula si no la anota un escribano.
+ Too many bargains ended with two versions of the price. || Demasiados tratos acababan con dos versiones del precio.
+ A written record settles what memory would not. || Lo escrito zanja lo que la memoria no zanjaría.
walls =gates walls || No load may pass the gates once they are shut at dusk. || Ninguna carga puede cruzar las puertas una vez cerradas al anochecer.
+ Goods slipped in after dark paid nothing and were never looked at. || Lo que entraba de noche no pagaba nada y nadie lo revisaba.
+ The guard cannot search a cart properly by lantern light. || A la luz de un farol la guardia no puede registrar bien un carro.
court =royal_first capital_state|court || No one may sell a thing that a royal officer has asked to buy first. || No se puede vender a otro lo que un oficial real ha pedido comprar primero.
+ The court claims the first pick, and it is an old privilege. || La corte reclama elegir la primera, y es un privilegio antiguo.
dues =harbour_dues port || No bale may touch the quay before the harbour dues are paid. || Ningún fardo puede tocar el muelle antes de pagar los derechos de puerto.
+ Cargo once landed tended to vanish before the dues were counted. || La carga desembarcada solía desaparecer antes de que se contaran los derechos.
dues =toll road|crossroads|post || Every loaded beast pays the toll, and going round by the fields is a crime. || Toda bestia cargada paga portazgo, y rodear por los campos para evitarlo es delito.
+ The toll mends the way that the beasts wear down. || El portazgo arregla el camino que las bestias desgastan.
+ Whoever slips past leaves the neighbours to pay their share. || Quien se escabulle deja que los vecinos paguen su parte.

# fire
fire - || No one may carry an open flame into a barn or a loft. || Nadie puede entrar con una llama descubierta en un granero o un pajar.
+ A lantern kicked over in the straw cost a whole winter's fodder. || Un farol volcado en la paja costó el forraje de todo un invierno.
fire - || The hearths must be banked before the last bell. || Los hogares deben quedar cubiertos antes del último toque de campana.
+ A spark from a fire left burning once took half a street. || Una chispa de un fuego que quedó encendido se llevó media calle.
fire urban || No thatch may be laid within the built-up streets. || No se puede techar con paja en las calles más apretadas.
+ Fire ran from roof to roof before anyone could fetch water. || El fuego corrió de tejado en tejado antes de que nadie trajera agua.
fire - || Every household must keep a full bucket by the door from dusk to dawn. || Cada casa debe tener un cubo lleno junto a la puerta desde el anochecer hasta el alba.
+ The first bucket thrown is worth twenty that come later. || El primer cubo que se lanza vale por veinte de los que llegan después.
fire - || Nobody may burn stubble when the wind blows towards the houses. || Nadie puede quemar rastrojos cuando el viento sopla hacia las casas.
+ A field fire once reached the houses before supper. || Un fuego de rastrojos llegó una vez a las casas antes de la cena.
fire forest || No campfire may be lit among the trees in the dry months. || No se puede encender hoguera entre los árboles en los meses secos.
+ The woods are dry then, and they burn faster than anyone can run. || El bosque está seco entonces y arde más deprisa de lo que nadie corre.
fire urban || Bakers may not light their ovens before the watch has called the middle of the night. || Los panaderos no pueden encender el horno antes de que se cante la medianoche.
+ A baker who lit early and dozed off is still spoken of. || Todavía se habla de un panadero que encendió temprano y se quedó dormido.

# water
water - || Nothing may be washed, gutted or dyed upstream of the drinking water. || No se puede lavar, destripar ni teñir nada aguas arriba de donde se bebe.
+ What one person fouls, everyone below drinks. || Lo que uno ensucia, se lo beben todos los de abajo.
water river || The mill race may not be blocked, fished or swum in. || No se puede obstruir el canal del molino, ni pescar o bañarse en él.
+ When the wheel stops, there is no flour. || Si se para la rueda, no hay harina.
water - || No well may be dug within twenty paces of a privy or a tannery. || No se puede abrir un pozo a menos de veinte pasos de una letrina o una curtiduría.
+ A summer of fevers was traced to a well beside a cesspit. || Un verano de fiebres se achacó a un pozo pegado a un pozo negro.
water desert || Drawing more than two skins a day from the common well is forbidden. || Está prohibido sacar más de dos odres al día del pozo común.
+ In a dry year the well nearly gave out. || Un año seco el pozo estuvo a punto de agotarse.
water swamp|wet || No one may cut the dikes or open a sluice without the leave of the whole street. || Nadie puede romper un dique ni abrir una compuerta sin permiso de toda la calle.
+ One sluice opened at night flooded the neighbours' floors. || Una compuerta abierta de noche anegó las casas de los vecinos.
water cold|snow || The ice of the common pond may not be broken or sold. || No se puede romper ni vender el hielo de la charca común.
+ The ice is stored for the sick, and there is never enough. || El hielo se guarda para los enfermos y nunca sobra.

# sea
sea harbour || No boat may leave the harbour once the storm flag is up. || Ninguna barca puede salir del puerto con la bandera de temporal izada.
+ A crew went out against the flag and did not come back. || Una tripulación salió con la bandera izada y no volvió.
sea harbour || Ballast may not be thrown into the harbour. || No se puede arrojar lastre al agua del puerto.
+ The harbour silts up, and dredging it costs a fortune. || El puerto se ciega, y dragarlo cuesta una fortuna.
sea harbour || Whistling on the quay is forbidden while the boats are out. || Está prohibido silbar en el muelle mientras las barcas están fuera.
+ Sailors hold that whistling calls up the wind. || La gente de mar sostiene que silbar llama al viento.
quay coast|island || Whatever the sea casts up must be declared before anyone carries it home. || Todo lo que arroje el mar debe declararse antes de que nadie se lo lleve a casa.
+ Too many finds went home under a coat, and their owners came asking. || Demasiados hallazgos se iban a casa bajo el abrigo, y luego venían los dueños a preguntar.
sea harbour || No ship may land passengers who have not been looked over for sickness. || Ningún barco puede desembarcar pasajeros sin que antes los revisen por si traen enfermedad.
+ A fever once came ashore with a ship's passengers. || Una fiebre bajó una vez a tierra con el pasaje de un barco.
quay fish|harbour || The catch may not be sold from the boat: it goes to the slabs first. || La pesca no se vende desde la barca: antes pasa por los puestos.
+ On the slabs everyone sees the weight and the freshness. || En los puestos todo el mundo ve el peso y la frescura.
quay river|port || No one may moor a boat where it shades the washing steps. || Nadie puede amarrar una barca donde estorbe a las lavanderas.
+ The washers lost a morning's linen to a swinging hull. || Las lavanderas perdieron una vez la colada de la mañana por el vaivén de un casco.
+ The washing steps are few, and people need to reach the water. || Los lavaderos son pocos, y hace falta llegar al agua.

# walls
walls walls|fort || No one may build a hut, a shed or a ladder against the wall. || Nadie puede arrimar una choza, un cobertizo o una escalera a la muralla.
+ A raiding party once came over the wall by way of a shed roof. || Una partida saqueadora saltó una vez la muralla por el tejado de un cobertizo.
walls walls|fort|citadel || Sketching the walls or counting the towers is forbidden to strangers. || Los forasteros tienen prohibido dibujar las murallas o contar las torres.
+ A drawing of the defences is worth good money to an enemy. || Un dibujo de las defensas vale buen dinero para un enemigo.
walls walls|fort || Nobody may take stone from the old wall, even a fallen piece. || Nadie puede llevarse piedra de la muralla vieja, ni siquiera una caída.
+ A stretch once fell where too many stones had gone missing. || Un tramo se derrumbó una vez donde faltaban demasiadas piedras.
walls walls|fort || Anyone outside the gates after the last bell stays outside until morning. || Quien esté fuera de las puertas tras el último toque se queda fuera hasta la mañana.
+ Once the bar was lifted for a friend who was not alone. || Una vez se levantó la tranca para un amigo que no venía solo.

# war
blade fort|war|citadel || No one may wear a blade longer than a forearm inside the walls unless sworn to the garrison. || Nadie puede llevar dentro de las murallas una hoja más larga que un antebrazo si no ha jurado en la guarnición.
+ The last time long blades came out in a crowd, the wrong man died. || La última vez que salieron hojas largas entre la gente, murió quien no debía.
war fort|war || Sounding a horn without cause is forbidden, even as a joke. || Está prohibido tocar un cuerno sin motivo, ni siquiera en broma.
+ A false alarm once sent everyone running in their nightshirts. || Una falsa alarma sacó una vez a todo el mundo a la calle en camisa de dormir.
war fort|war|border || Lighting a fire on a hilltop without leave is treated as a signal to the enemy. || Encender fuego en un alto sin permiso se trata como una señal al enemigo.
+ A shepherd's fire was once read as a signal, and arms were called out. || La hoguera de un pastor se tomó una vez por una señal y se llamó a las armas.
war fort|war|border || Nobody may shelter a deserter, not even for one night. || Nadie puede esconder a un desertor, ni siquiera una noche.
+ Those who come looking for a deserter do not ask politely. || Quienes vienen a buscar a un desertor no preguntan con buenos modos.
blade - || No crossbow may be carried strung in the street. || No se puede llevar una ballesta armada por la calle.
+ A strung crossbow went off in a crowd once. || Una ballesta armada se disparó una vez entre la gente.
blade - || Drawing steel at a wedding, a funeral or a market doubles the penalty. || Sacar el acero en una boda, un entierro o un mercado dobla el castigo.
+ A burial once turned into a second one that way. || Así un entierro acabó una vez en dos.

# faith
faith temple|theocracy || No one may eat or haggle on the steps of a temple. || Nadie puede comer ni regatear en las escaleras de un templo.
+ The steps are where people wait to pray, not to trade. || Las escaleras son para quienes esperan para rezar, no para hacer tratos.
faith temple|theocracy || Swearing a false oath by anything holy is a crime, even over a trifle. || Jurar en falso por algo sagrado es delito, aunque sea por una menudencia.
+ If oaths can be broken, no bargain or testimony is safe. || Si se puede jurar en falso, no hay trato ni testimonio seguro.
faith temple|theocracy || No work with a hammer may be done while the temple bell is sounding. || No se puede trabajar a martillo mientras suena la campana del templo.
+ The bell calls people to prayer, and hammers drown it out. || La campana llama a rezar, y los martillos la tapan.
faith deity || Nobody may mock {deity}, not even in a song at the tavern. || Nadie puede burlarse de {deity}, ni siquiera en una copla de taberna.
+ The faithful take it as an insult to themselves, and fights followed. || Los fieles se lo toman como un insulto propio, y hubo peleas.
faith deity || No figure of {deity} may be made or sold without the clergy's mark. || No se puede hacer ni vender una figura de {deity} sin la marca del clero.
+ Crude copies were being sold, and the clergy would not stand for it. || Se vendían copias burdas, y el clero no quiso tolerarlo.
faith theocracy || Every grown person must show themselves at the rites of the new moon or send word why not. || Toda persona adulta debe dejarse ver en los ritos de luna nueva o mandar aviso de por qué no.
+ Those who govern the faith like to know who is missing and why. || A quienes gobiernan la fe les gusta saber quién falta y por qué.
faith grove || No branch of the sacred grove may be cut, gathered or carried off, fallen or not. || No se puede cortar, recoger ni llevarse una rama del bosque sagrado, caída o no.
+ The grove is held to be alive and to remember. || Se tiene al bosque por un ser vivo y con memoria.
faith temple|theocracy || Selling charms within sight of the temple door is forbidden. || Está prohibido vender amuletos a la vista de la puerta del templo.
+ Pilgrims were being sold trinkets as if the temple had blessed them. || A los peregrinos les vendían baratijas como si el templo las hubiera bendecido.
feast fest || No debt may be claimed on {day}. || No se puede reclamar ninguna deuda durante {day}.
+ A feast was once ruined by a creditor at the table. || Un acreedor sentado a la mesa estropeó una vez una fiesta.
feast fest || No blow may be struck during {day}: old quarrels must wait. || Nadie puede dar un golpe durante {day}: las viejas rencillas esperan.
+ It is the one day when both sides of every quarrel share the street. || Es el único día en que los dos bandos de cada riña comparten la calle.
feast fest || No one may be arrested while {feast} is being kept, unless blood has been spilt. || No se puede detener a nadie mientras se celebra {feast}, salvo que haya habido sangre.
+ Nobody would come to the feast if the law came with them. || Nadie iría a la fiesta si la justicia fuera detrás.
feast fest || Working for pay during {day} is forbidden. || Está prohibido trabajar por un jornal durante {day}.
+ Those who worked left the others to do the feast's chores alone. || Quienes trabajaban dejaban a los demás solos con las tareas de la fiesta.

# market
market - || No one may buy up goods on the road before they reach the market. || Nadie puede acaparar mercancía en el camino antes de que llegue al mercado.
+ A few hoarders once held the whole market to ransom. || Unos pocos acaparadores tuvieron una vez al mercado entero en sus manos.
market - || A false weight or a short measure is broken in public. || Las pesas falsas y las medidas cortas se rompen en público.
+ Buyers were cheated one time too many. || Ya se engañó demasiadas veces a los compradores.
market - || Bread may not be sold by eye: it must go on the scale if the buyer asks. || El pan no se vende a ojo: si el comprador lo pide, va a la balanza.
+ The loaves kept shrinking while the price did not. || Las hogazas menguaban y el precio no.
market urban|trade || No stall may be set up before the market bell rings. || No se puede montar un puesto antes de que suene la campana del mercado.
+ Early sellers took the best spots and the best buyers. || Los madrugadores se quedaban con los mejores sitios y los mejores compradores.
market trade|post !anarchy || Coins from outside must be changed at the official table and nowhere else. || La moneda de fuera se cambia en la mesa oficial y en ningún otro sitio.
+ Clipped and false coins came in with strangers. || Con los forasteros entraba moneda recortada y falsa.
market fac:merchants || No one may sell wholesale without telling {fac} the price first. || Nadie puede vender al por mayor sin avisar antes {a_fac} del precio.
+ The merchants will not be surprised by a glut. || Los mercaderes no quieren que un exceso de género les pille por sorpresa.
guild fac:guild || Practising a trade without having served an apprenticeship is forbidden. || Está prohibido ejercer un oficio sin haber pasado por el aprendizaje.
+ Bad work by untrained hands shames the whole craft. || El mal trabajo de manos sin formar deja en mal lugar a todo el oficio.
market - || Watering wine or ale is a crime, and the barrel is poured into the street. || Aguar el vino o la cerveza es delito, y el barril se derrama en la calle.
+ An innkeeper once watered a wedding's wine, and it has not been forgotten. || Un tabernero aguó una vez el vino de una boda, y no se ha olvidado.
guests inn|food|post|urban || No innkeeper may keep a traveller's baggage against a debt for more than a week. || Ningún posadero puede retener el equipaje de un viajero por una deuda más de una semana.
+ Travellers stranded without their things ended up as everyone's burden. || Los viajeros que se quedaban sin sus cosas acababan siendo una carga para todos.

# order
order - || No one may shout, sing or bang pots in the street after the last bell. || Nadie puede gritar, cantar ni dar golpes en las calles después del último toque.
+ The neighbours complained until something was done. || El vecindario se quejó hasta que se hizo algo.
order - || Throwing slops from a window without calling out first is forbidden. || Está prohibido arrojar aguas sucias por la ventana sin avisar a voces.
+ Someone important was drenched once. || Una vez acabó empapado alguien muy principal.
order urban || No cart may be driven faster than a walking man through the streets. || Ningún carro puede ir por las calles más deprisa que una persona a pie.
+ A child was knocked down in a narrow street. || Una criatura fue atropellada en una calle estrecha.
order !anarchy || Dice for money may only be thrown under a roof with a licence. || A los dados por dinero solo se puede jugar bajo un techo con licencia.
+ Games in the open ended in knives. || Las partidas al raso acababan a cuchilladas.
order - || No one may go masked outside of a feast. || Nadie puede ir enmascarado fuera de las fiestas.
+ A theft was once done by someone nobody could name. || Una vez robó alguien a quien nadie pudo reconocer.
order - || Spreading a tale that empties the market is punished as theft. || Difundir un rumor que deje vacío el mercado se castiga como un robo.
+ A rumour of fever once left the sellers with everything unsold. || Un rumor de fiebres dejó una vez a los vendedores con todo sin vender.
order - || Anyone who finds a purse must cry it aloud three market days before keeping it. || Quien encuentre una bolsa debe pregonarlo tres días de mercado antes de quedársela.
+ The owner deserves the chance to hear of it. || El dueño merece tener ocasión de enterarse.
order urban || No one may sleep in a doorway that is not their own. || Nadie puede dormir en un portal que no sea suyo.
+ Householders tripped over strangers on their own thresholds. || La gente tropezaba con desconocidos en su propio umbral.
order shanty || No new shack may be raised in the night and claimed in the morning. || No se puede levantar una chabola de noche y reclamarla por la mañana.
+ Lanes vanished overnight and carts could not pass. || Desaparecían callejones de la noche a la mañana y no pasaban los carros.
order rich|court || Commoners may not wear fur collars or gilded buckles. || La gente del común no puede llevar cuellos de piel ni hebillas doradas.
+ Those of rank wish to be told apart at a glance. || La gente de rango quiere que se la distinga a simple vista.
order lawless|shanty || Carrying a picklock is itself a crime, whatever it was for. || Llevar una ganzúa ya es delito, fuera para lo que fuera.
+ Nobody has ever given a good reason for having one. || Nadie ha dado nunca una buena razón para llevar una.
order anarchy || No one may claim to give orders in anyone's name but their own. || Nadie puede arrogarse el derecho de mandar en nombre de otros.
+ Somebody tried it once, and it took a winter to undo. || Alguien lo intentó una vez, y deshacerlo costó un invierno.
order leaderless|anarchy || Whoever starts a quarrel must pay for the drinks that end it. || Quien empieza una pelea paga las rondas con que se acaba.
+ It is the cheapest way to make enemies sit down together. || Es la forma más barata de sentar juntos a dos enemigos.
order charismatic || No one may interrupt the leader's evening speech, not even to agree. || Nadie puede interrumpir el discurso vespertino de quien guía el lugar, ni para darle la razón.
+ The one who leads holds that a place that cannot listen cannot stay together. || Quien guía el lugar sostiene que un pueblo que no sabe escuchar no se mantiene unido.

# guests
guests - || A stranger who stays more than three nights must give a name to the host. || El forastero que pase más de tres noches debe dar su nombre a quien le hospeda.
+ If trouble follows a guest, people want a name to give. || Si detrás de un huésped vienen problemas, conviene tener un nombre que dar.
guests - || Turning a traveller away from the door in a storm is forbidden. || Está prohibido negar la puerta a un viajero en plena tormenta.
+ A traveller was once found frozen a few steps from a lit window. || Una vez hallaron a un viajero muerto de frío a pocos pasos de una ventana encendida.
guests post|travel|road || No one may charge a traveller for water from the trough. || Nadie puede cobrar a un viajero el agua del abrevadero.
+ Good names travel along the road, and bad ones travel faster. || La buena fama viaja por los caminos, y la mala viaja más deprisa.
guests fort|war|border || Strangers may not walk the streets after dark without a lantern and an escort. || Los forasteros no pueden andar de noche sin farol y sin acompañante.
+ Not every traveller comes for the reason they give. || No todos los viajeros vienen a lo que dicen.
guests - || A guest who eats at your table may not be seized under your roof. || A quien come en tu mesa no se le puede prender bajo tu techo.
+ To share bread is to promise safety, and the promise binds everyone. || Compartir el pan es prometer amparo, y la promesa obliga a todos.

# beasts
animals urban|walls || No one may keep a rooster inside the town. || Nadie puede tener un gallo dentro del pueblo.
+ The neighbours had lost enough sleep. || El vecindario ya había perdido bastante sueño.
animals - || A dog that has bitten twice may not be kept. || No se puede conservar un perro que haya mordido dos veces.
+ A child was badly bitten by a dog that everyone knew about. || Un perro del que todos estaban avisados mordió de gravedad a una criatura.
animals - || Pigs may not root loose in the streets. || Los cerdos no pueden andar hozando sueltos por las calles.
+ A loose sow once brought down a stall and the old woman behind it. || Una cerda suelta derribó una vez un puesto y a la anciana que lo atendía.
herd rural|farm|herd || Moving a boundary stone or letting a herd into another's field is a crime. || Mover un mojón o meter el ganado en campo ajeno es delito.
+ The old boundaries were paid for in bruises. || Los viejos lindes se pagaron a golpes.
herd herd|farm || Nobody may shear or slaughter a beast whose ear mark has not been shown. || Nadie puede esquilar ni matar una res sin haber enseñado antes su marca.
+ Stolen beasts used to vanish into the pot before the owner came. || Las reses robadas acababan en la olla antes de que llegara el dueño.
herd forest || Hunting with snares near the paths is forbidden. || Está prohibido cazar con lazo cerca de los caminos.
+ A walker lost the use of a foot to a snare. || Un caminante se quedó cojo por culpa de un lazo.
herd rural || Bees that swarm belong to whoever follows them without crossing a ploughed field. || El enjambre es de quien lo siga sin pisar tierra arada.
+ Honey is worth quarrelling over, and crops are not for trampling. || La miel da para pelearse, y los sembrados no son para pisarlos.
animals stables|road|plains || Galloping past a house where someone lies sick is forbidden. || Está prohibido pasar al galope ante una casa donde hay un enfermo.
+ The sick need quiet, and a startled household once lost one of its own. || Los enfermos necesitan calma, y una casa perdió a uno de los suyos por un sobresalto.

# land
land rural|farm || Gleaning is allowed to the poor, and no one may drive them off the stubble. || Espigar es derecho de los pobres, y nadie puede echarlos del rastrojo.
+ In hard years the stubble is what keeps some families alive. || En los años malos el rastrojo es lo que mantiene con vida a algunas familias.
land mine || No one may enter a working of the mine without leaving a token at the mouth. || Nadie puede entrar en una galería sin dejar una ficha en la boca de la mina.
+ After a cave-in, the tokens tell who is still below. || Tras un derrumbe, las fichas dicen quién sigue abajo.
land mine || Carrying ore home in a pocket is theft, however small the stone. || Llevarse mineral a casa en el bolsillo es robo, por pequeña que sea la piedra.
+ Small stones in many pockets add up to a cartload. || Muchas piedrecitas en muchos bolsillos suman una carretada.
land mountain || Shouting on the pass in the thaw is forbidden. || Está prohibido gritar en el paso durante el deshielo.
+ A shout once brought the snow down on a string of mules. || Un grito echó una vez la nieve encima de una recua de mulas.
land forest|wood || No bark may be stripped from a living tree. || No se puede descortezar un árbol vivo.
+ A stripped tree dies standing, and the wood is lost. || Un árbol descortezado muere en pie, y la madera se pierde.
land rural || No one may sell the common pasture, nor fence a piece of it. || Nadie puede vender el pasto común ni cercar un pedazo.
+ Without the common, the poorest could not keep a single goat. || Sin el pasto común, los más pobres no podrían mantener ni una cabra.

# dead
dead - || No grave may be opened after the earth has been trodden down. || No se puede abrir una tumba una vez pisada la tierra.
+ Grave robbers came by night once, and the families stood guard for a month. || Unos ladrones de tumbas vinieron una noche, y las familias montaron guardia un mes.
dead - || Speaking ill of the dead before the ninth day is forbidden. || Está prohibido hablar mal de un muerto antes del noveno día.
+ It is said that the dead can still hear until then. || Se dice que hasta entonces los muertos todavía oyen.
dead urban|walls || No one may be buried inside the walls. || No se puede enterrar a nadie dentro de las murallas.
+ A sickness was once blamed on graves too near the houses. || Una vez se achacó una enfermedad a las tumbas demasiado cerca de las casas.
will - || A will read without two witnesses is worth nothing. || Un testamento leído sin dos testigos no vale nada.
+ A forged will once split a family for a generation. || Un testamento falso dividió una vez a una familia durante una generación.

# faction
faction fac:guild || The marks of {fac} may not be copied on any ware. || No se puede imitar en ninguna mercancía la marca {de_fac}.
+ Poor copies were passed off as their work. || Se hacían pasar por suyas imitaciones malas.
faction fac:noble || No one may hunt on the lands claimed by {fac}. || Nadie puede cazar en las tierras que reclama la gente {de_fac}.
+ The claim is old, and they enforce it with more zeal than the deer deserve. || El derecho es antiguo, y lo hacen valer con más celo del que merecen los venados.
faction fac:temple || Insulting the clergy of {fac} is punished as insulting the temple. || Insultar al clero {de_fac} se castiga como insultar al templo.
+ A mocking song once led to a brawl at the temple door. || Una copla de burla acabó una vez en una trifulca a la puerta del templo.
faction fac:watchmen || No one may run after being told to halt by {fac}. || Nadie puede echar a correr después del alto {de_fac}.
+ Too many culprits were lost in the lanes. || Demasiados culpables se perdían por los callejones.
faction fac:healers || No one may sell a remedy without the leave of {fac}. || Nadie puede vender un remedio sin licencia {de_fac}.
+ A quack's tonic once put a whole family to bed. || El tónico de un charlatán dejó una vez en cama a toda una familia.
faction fac:scholars || Burning or scraping a written page is forbidden at the request of {fac}. || Está prohibido quemar o raspar una hoja escrita, a petición {de_fac}.
+ A deed scraped clean once cost a widow her house. || Una escritura raspada le costó una vez la casa a una viuda.
night fac:smugglers|lawless || Carrying a covered lantern by the water or the back lanes after midnight is forbidden. || Está prohibido andar pasada la medianoche con un farol tapado por las orillas o los callejones.
+ Too many things changed hands in the dark. || Demasiadas cosas cambiaban de manos a oscuras.
faction fac:carters || No one may block the carters' yard, even with an empty handcart. || Nadie puede estorbar el patio de los carreteros, ni con una carretilla vacía.
+ A cart that cannot turn holds up every load behind it. || Un carro que no puede girar detiene todas las cargas que vienen detrás.

# craft
smell craft|urban || Tanners and dyers may only work downwind of the houses. || Los curtidores y tintoreros solo pueden trabajar a sotavento de las casas.
+ The stink was more than the neighbours would bear. || El vecindario no aguantaba más la peste.
craft craft|urban || A smith may not copy a key from a print in wax or clay. || Un herrero no puede copiar una llave a partir de un molde de cera o barro.
+ A strongbox was once emptied without a scratch on its lock. || Una vez vaciaron un arcón sin un solo arañazo en la cerradura.
press learning|capital|city !anarchy || Printing or copying a lampoon about those who govern is forbidden. || Está prohibido imprimir o copiar libelos contra quienes gobiernan.
+ A verse once ended an official's career. || Una copla acabó una vez con la carrera de un funcionario.
craft art|city|capital || No one may play an instrument under another's window for pay without leave. || Nadie puede tocar bajo ventana ajena por dinero sin permiso.
+ Some players would only stop when paid to go away. || Algunos músicos solo paraban si se les pagaba por marcharse.
craft - || A builder whose wall falls within a year answers for whatever it breaks. || Quien levante un muro que caiga antes de un año responde de lo que rompa.
+ A new wall came down on a family's kitchen. || Un muro recién levantado se vino abajo sobre la cocina de una familia.
"""
