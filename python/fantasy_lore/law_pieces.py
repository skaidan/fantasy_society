"""The laws of a place and the reasons for them: original pieces in English and Spanish.

One piece a line, ``theme conditions || English || Spanish``. The conditions are tokens of
``laws.law_tags``, separated by spaces (all must hold); ``a|b`` holds when either does, ``!a``
when ``a`` does not, and ``-`` means always. A law takes one of the reasons of its own theme.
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
war =arms war|fort|citadel || No one may sell arms to a stranger without a written permit. || Nadie puede vender armas a un forastero sin permiso escrito.
faith =holy_day temple || Nothing is bought or sold on the holy day. || En el día sagrado no se compra ni se vende.
land =timber forest || No tree may be felled for sale without the warden's mark. || No se puede talar un árbol para venderlo sin la marca del guardabosques.
land =seed_grain farm|plains || Seed grain may not be sold outside the place before sowing. || Antes de la siembra no se puede vender fuera el grano de simiente.
land =winter_food cold|tundra || In the deep of winter no food may leave the place. || En lo más crudo del invierno no puede salir comida del lugar.
market =strangers_retail fac:guild || No stranger may sell retail without the leave of {fac}. || Ningún forastero puede vender al menudeo sin licencia {de_fac}.
market =notary urban || A sale above a certain sum is void unless a notary writes it down. || Toda venta que pase de cierta suma es nula si no la anota un escribano.
walls =gates walls || No load may pass the gates once they are shut at dusk. || Ninguna carga puede cruzar las puertas una vez cerradas al anochecer.
court =royal_first capital_state|court || No one may sell a thing that a royal officer has asked to buy first. || No se puede vender a otro lo que un oficial real ha pedido comprar primero.
dues =harbour_dues port || No bale may touch the quay before the harbour dues are paid. || Ningún fardo puede tocar el muelle antes de pagar los derechos de puerto.
dues =toll road|crossroads|post || Every loaded beast pays the toll, and going round by the fields is a crime. || Toda bestia cargada paga portazgo, y rodear por los campos para evitarlo es delito.

# fire
fire - || No one may carry an open flame into a barn or a loft. || Nadie puede entrar con una llama descubierta en un granero o un pajar.
fire - || The hearths must be banked before the last bell. || Los hogares deben quedar cubiertos antes del último toque de campana.
fire urban || No thatch may be laid within the built-up streets. || No se puede techar con paja en las calles más apretadas.
fire - || Every household must keep a full bucket by the door from dusk to dawn. || Cada casa debe tener un cubo lleno junto a la puerta desde el anochecer hasta el alba.
fire - || Nobody may burn stubble when the wind blows towards the houses. || Nadie puede quemar rastrojos cuando el viento sopla hacia las casas.
fire forest || No campfire may be lit among the trees in the dry months. || No se puede encender hoguera entre los árboles en los meses secos.
fire urban || Bakers may not light their ovens before the watch has called the middle of the night. || Los panaderos no pueden encender el horno antes de que se cante la medianoche.

# water
water - || Nothing may be washed, gutted or dyed upstream of the drinking water. || No se puede lavar, destripar ni teñir nada aguas arriba de donde se bebe.
water river || The mill race may not be blocked, fished or swum in. || No se puede obstruir el canal del molino, ni pescar o bañarse en él.
water - || No well may be dug within twenty paces of a privy or a tannery. || No se puede abrir un pozo a menos de veinte pasos de una letrina o una curtiduría.
water desert || Drawing more than two skins a day from the common well is forbidden. || Está prohibido sacar más de dos odres al día del pozo común.
water swamp|wet || No one may cut the dikes or open a sluice without the leave of the whole street. || Nadie puede romper un dique ni abrir una compuerta sin permiso de toda la calle.
water cold|snow || The ice of the common pond may not be broken or sold. || No se puede romper ni vender el hielo de la charca común.

# sea
sea harbour || No boat may leave the harbour once the storm flag is up. || Ninguna barca puede salir del puerto con la bandera de temporal izada.
sea harbour || Ballast may not be thrown into the harbour. || No se puede arrojar lastre al agua del puerto.
sea harbour || Whistling on the quay is forbidden while the boats are out. || Está prohibido silbar en el muelle mientras las barcas están fuera.
quay coast|island || Whatever the sea casts up must be declared before anyone carries it home. || Todo lo que arroje el mar debe declararse antes de que nadie se lo lleve a casa.
sea harbour || No ship may land passengers who have not been looked over for sickness. || Ningún barco puede desembarcar pasajeros sin que antes los revisen por si traen enfermedad.
quay fish|harbour || The catch may not be sold from the boat: it goes to the slabs first. || La pesca no se vende desde la barca: antes pasa por los puestos.
quay river|port || No one may moor a boat where it shades the washing steps. || Nadie puede amarrar una barca donde estorbe a las lavanderas.

# walls
walls walls|fort || No one may build a hut, a shed or a ladder against the wall. || Nadie puede arrimar una choza, un cobertizo o una escalera a la muralla.
walls walls|fort|citadel || Sketching the walls or counting the towers is forbidden to strangers. || Los forasteros tienen prohibido dibujar las murallas o contar las torres.
walls walls|fort || Nobody may take stone from the old wall, even a fallen piece. || Nadie puede llevarse piedra de la muralla vieja, ni siquiera una caída.
walls walls|fort || Anyone outside the gates after the last bell stays outside until morning. || Quien esté fuera de las puertas tras el último toque se queda fuera hasta la mañana.

# war
blade fort|war|citadel || No one may wear a blade longer than a forearm inside the walls unless sworn to the garrison. || Nadie puede llevar dentro de las murallas una hoja más larga que un antebrazo si no ha jurado en la guarnición.
war fort|war || Sounding a horn without cause is forbidden, even as a joke. || Está prohibido tocar un cuerno sin motivo, ni siquiera en broma.
war fort|war|border || Lighting a fire on a hilltop without leave is treated as a signal to the enemy. || Encender fuego en un alto sin permiso se trata como una señal al enemigo.
war fort|war|border || Nobody may shelter a deserter, not even for one night. || Nadie puede esconder a un desertor, ni siquiera una noche.
blade - || No crossbow may be carried strung in the street. || No se puede llevar una ballesta armada por la calle.
blade - || Drawing steel at a wedding, a funeral or a market doubles the penalty. || Sacar el acero en una boda, un entierro o un mercado dobla el castigo.

# faith
faith temple|theocracy || No one may eat or haggle on the steps of a temple. || Nadie puede comer ni regatear en las escaleras de un templo.
faith temple|theocracy || Swearing a false oath by anything holy is a crime, even over a trifle. || Jurar en falso por algo sagrado es delito, aunque sea por una menudencia.
faith temple|theocracy || No work with a hammer may be done while the temple bell is sounding. || No se puede trabajar a martillo mientras suena la campana del templo.
faith deity || Nobody may mock {deity}, not even in a song at the tavern. || Nadie puede burlarse de {deity}, ni siquiera en una copla de taberna.
faith deity || No figure of {deity} may be made or sold without the clergy's mark. || No se puede hacer ni vender una figura de {deity} sin la marca del clero.
faith theocracy || Every grown person must show themselves at the rites of the new moon or send word why not. || Toda persona adulta debe dejarse ver en los ritos de luna nueva o mandar aviso de por qué no.
faith grove || No branch of the sacred grove may be cut, gathered or carried off, fallen or not. || No se puede cortar, recoger ni llevarse una rama del bosque sagrado, caída o no.
faith temple|theocracy || Selling charms within sight of the temple door is forbidden. || Está prohibido vender amuletos a la vista de la puerta del templo.
feast fest || No debt may be claimed on {day}. || No se puede reclamar ninguna deuda durante {day}.
feast fest || No blow may be struck during {day}: old quarrels must wait. || Nadie puede dar un golpe durante {day}: las viejas rencillas esperan.
feast fest || No one may be arrested while {feast} is being kept, unless blood has been spilt. || No se puede detener a nadie mientras se celebra {feast}, salvo que haya habido sangre.
feast fest || Working for pay during {day} is forbidden. || Está prohibido trabajar por un jornal durante {day}.

# market
market - || No one may buy up goods on the road before they reach the market. || Nadie puede acaparar mercancía en el camino antes de que llegue al mercado.
market - || A false weight or a short measure is broken in public. || Las pesas falsas y las medidas cortas se rompen en público.
market - || Bread may not be sold by eye: it must go on the scale if the buyer asks. || El pan no se vende a ojo: si el comprador lo pide, va a la balanza.
market urban|trade || No stall may be set up before the market bell rings. || No se puede montar un puesto antes de que suene la campana del mercado.
market trade|post !anarchy || Coins from outside must be changed at the official table and nowhere else. || La moneda de fuera se cambia en la mesa oficial y en ningún otro sitio.
market fac:merchants || No one may sell wholesale without telling {fac} the price first. || Nadie puede vender al por mayor sin avisar antes {a_fac} del precio.
guild fac:guild || Practising a trade without having served an apprenticeship is forbidden. || Está prohibido ejercer un oficio sin haber pasado por el aprendizaje.
market - || Watering wine or ale is a crime, and the barrel is poured into the street. || Aguar el vino o la cerveza es delito, y el barril se derrama en la calle.
guests inn|food|post|urban || No innkeeper may keep a traveller's baggage against a debt for more than a week. || Ningún posadero puede retener el equipaje de un viajero por una deuda más de una semana.

# order
order - || No one may shout, sing or bang pots in the street after the last bell. || Nadie puede gritar, cantar ni dar golpes en las calles después del último toque.
order - || Throwing slops from a window without calling out first is forbidden. || Está prohibido arrojar aguas sucias por la ventana sin avisar a voces.
order urban || No cart may be driven faster than a walking man through the streets. || Ningún carro puede ir por las calles más deprisa que una persona a pie.
order !anarchy || Dice for money may only be thrown under a roof with a licence. || A los dados por dinero solo se puede jugar bajo un techo con licencia.
order - || No one may go masked outside of a feast. || Nadie puede ir enmascarado fuera de las fiestas.
order - || Spreading a tale that empties the market is punished as theft. || Difundir un rumor que deje vacío el mercado se castiga como un robo.
order - || Anyone who finds a purse must cry it aloud three market days before keeping it. || Quien encuentre una bolsa debe pregonarlo tres días de mercado antes de quedársela.
order urban || No one may sleep in a doorway that is not their own. || Nadie puede dormir en un portal que no sea suyo.
order shanty || No new shack may be raised in the night and claimed in the morning. || No se puede levantar una chabola de noche y reclamarla por la mañana.
order rich|court || Commoners may not wear fur collars or gilded buckles. || La gente del común no puede llevar cuellos de piel ni hebillas doradas.
order lawless|shanty || Carrying a picklock is itself a crime, whatever it was for. || Llevar una ganzúa ya es delito, fuera para lo que fuera.
order anarchy || No one may claim to give orders in anyone's name but their own. || Nadie puede arrogarse el derecho de mandar en nombre de otros.
order leaderless|anarchy || Whoever starts a quarrel must pay for the drinks that end it. || Quien empieza una pelea paga las rondas con que se acaba.
order charismatic || No one may interrupt the leader's evening speech, not even to agree. || Nadie puede interrumpir el discurso vespertino de quien guía el lugar, ni para darle la razón.

# guests
guests - || A stranger who stays more than three nights must give a name to the host. || El forastero que pase más de tres noches debe dar su nombre a quien le hospeda.
guests - || Turning a traveller away from the door in a storm is forbidden. || Está prohibido negar la puerta a un viajero en plena tormenta.
guests post|travel|road || No one may charge a traveller for water from the trough. || Nadie puede cobrar a un viajero el agua del abrevadero.
guests fort|war|border || Strangers may not walk the streets after dark without a lantern and an escort. || Los forasteros no pueden andar de noche sin farol y sin acompañante.
guests - || A guest who eats at your table may not be seized under your roof. || A quien come en tu mesa no se le puede prender bajo tu techo.

# beasts
animals urban|walls || No one may keep a rooster inside the town. || Nadie puede tener un gallo dentro del pueblo.
animals - || A dog that has bitten twice may not be kept. || No se puede conservar un perro que haya mordido dos veces.
animals - || Pigs may not root loose in the streets. || Los cerdos no pueden andar hozando sueltos por las calles.
herd rural|farm|herd || Moving a boundary stone or letting a herd into another's field is a crime. || Mover un mojón o meter el ganado en campo ajeno es delito.
herd herd|farm || Nobody may shear or slaughter a beast whose ear mark has not been shown. || Nadie puede esquilar ni matar una res sin haber enseñado antes su marca.
herd forest || Hunting with snares near the paths is forbidden. || Está prohibido cazar con lazo cerca de los caminos.
herd rural || Bees that swarm belong to whoever follows them without crossing a ploughed field. || El enjambre es de quien lo siga sin pisar tierra arada.
animals stables|road|plains || Galloping past a house where someone lies sick is forbidden. || Está prohibido pasar al galope ante una casa donde hay un enfermo.

# land
land rural|farm || Gleaning is allowed to the poor, and no one may drive them off the stubble. || Espigar es derecho de los pobres, y nadie puede echarlos del rastrojo.
land mine || No one may enter a working of the mine without leaving a token at the mouth. || Nadie puede entrar en una galería sin dejar una ficha en la boca de la mina.
land mine || Carrying ore home in a pocket is theft, however small the stone. || Llevarse mineral a casa en el bolsillo es robo, por pequeña que sea la piedra.
land mountain || Shouting on the pass in the thaw is forbidden. || Está prohibido gritar en el paso durante el deshielo.
land forest|wood || No bark may be stripped from a living tree. || No se puede descortezar un árbol vivo.
land rural || No one may sell the common pasture, nor fence a piece of it. || Nadie puede vender el pasto común ni cercar un pedazo.

# dead
dead - || No grave may be opened after the earth has been trodden down. || No se puede abrir una tumba una vez pisada la tierra.
dead - || Speaking ill of the dead before the ninth day is forbidden. || Está prohibido hablar mal de un muerto antes del noveno día.
dead urban|walls || No one may be buried inside the walls. || No se puede enterrar a nadie dentro de las murallas.
will - || A will read without two witnesses is worth nothing. || Un testamento leído sin dos testigos no vale nada.

# faction
faction fac:guild || The marks of {fac} may not be copied on any ware. || No se puede imitar en ninguna mercancía la marca {de_fac}.
faction fac:noble || No one may hunt on the lands claimed by {fac}. || Nadie puede cazar en las tierras que reclama la gente {de_fac}.
faction fac:temple || Insulting the clergy of {fac} is punished as insulting the temple. || Insultar al clero {de_fac} se castiga como insultar al templo.
faction fac:watchmen || No one may run after being told to halt by {fac}. || Nadie puede echar a correr después del alto {de_fac}.
faction fac:healers || No one may sell a remedy without the leave of {fac}. || Nadie puede vender un remedio sin licencia {de_fac}.
faction fac:scholars || Burning or scraping a written page is forbidden at the request of {fac}. || Está prohibido quemar o raspar una hoja escrita, a petición {de_fac}.
night fac:smugglers|lawless || Carrying a covered lantern by the water or the back lanes after midnight is forbidden. || Está prohibido andar pasada la medianoche con un farol tapado por las orillas o los callejones.
faction fac:carters || No one may block the carters' yard, even with an empty handcart. || Nadie puede estorbar el patio de los carreteros, ni con una carretilla vacía.

# craft
smell craft|urban || Tanners and dyers may only work downwind of the houses. || Los curtidores y tintoreros solo pueden trabajar a sotavento de las casas.
craft craft|urban || A smith may not copy a key from a print in wax or clay. || Un herrero no puede copiar una llave a partir de un molde de cera o barro.
press learning|capital|city !anarchy || Printing or copying a lampoon about those who govern is forbidden. || Está prohibido imprimir o copiar libelos contra quienes gobiernan.
craft art|city|capital || No one may play an instrument under another's window for pay without leave. || Nadie puede tocar bajo ventana ajena por dinero sin permiso.
craft - || A builder whose wall falls within a year answers for whatever it breaks. || Quien levante un muro que caiga antes de un año responde de lo que rompa.
"""

# Why lines, ``theme conditions || English || Spanish``
WHYS = """
fire - || A fire that began in a hayloft is still remembered. || Todavía se recuerda un incendio que empezó en un pajar.
fire - || One bad night once cost a whole street its roofs. || Una mala noche dejó una vez sin tejados a toda una calle.
fire - || Water is slow to fetch, and flames are not. || El agua tarda en llegar y las llamas no.
fire forest || The woods are close, and they burn faster than anyone can run. || El bosque está cerca y arde más deprisa de lo que nadie corre.
fire - || The elders insist on it, having carried the buckets themselves. || Los mayores insisten en ello: a más de uno le tocó acarrear cubos.

water - || A bad summer of fevers was blamed on fouled water. || Un mal verano de fiebres se achacó al agua sucia.
water - || What one person fouls, the whole place drinks. || Lo que uno ensucia, todo el lugar se lo bebe.
water desert || Without the wells there would be no town at all. || Sin los pozos no habría pueblo.
water river|water || The mill, the washing and the cattle all depend on the same stream. || El molino, la colada y el ganado dependen de la misma corriente.
water - || A quarrel over water once ended with two families not speaking for a generation. || Una disputa por el agua dejó una vez a dos familias sin hablarse toda una generación.

sea harbour || A boat was lost this way, and the families have not forgotten. || Así se perdió una barca, y las familias no lo han olvidado.
sea harbour || The harbour silts up, and dredging it costs a fortune. || El puerto se ciega, y dragarlo cuesta una fortuna.
sea - || Sailors hold that the sea takes offence. || La gente de mar sostiene que el mar se ofende.
quay - || Too many sharp dealers once did their business on the water. || Demasiados vivos hacían antes sus tratos sobre el agua.
sea harbour || A fever once came ashore in a ship's hold. || Una fiebre llegó una vez a tierra en la bodega de un barco.

walls walls|fort || A raiding party once came over the wall by way of a shed roof. || Una partida saqueadora saltó una vez la muralla por el tejado de un cobertizo.
walls walls|fort|citadel || The wall is the one thing that has never let the place down. || La muralla es lo único que nunca ha fallado al lugar.
walls - || Spies have been caught before, or so it is told. || Ya se han pillado espías, o eso se cuenta.
walls - || Whoever breaks the watch's routine puts everyone to bed uneasy. || Quien rompe la rutina de la guardia quita el sueño a todos.

blade - || The last time blades came out in a crowd, the wrong man died. || La última vez que salieron las hojas entre la gente, murió quien no debía.
war war|fort|border || The border is near, and nobody wants to give the other side an excuse. || La frontera está cerca y nadie quiere dar una excusa al otro lado.
war - || A false alarm once sent half the garrison running in their nightshirts. || Una falsa alarma sacó una vez a media guarnición en camisa de dormir.
blade - || The commanders of an earlier time wrote it down, and no one has dared strike it out. || Lo dejaron escrito quienes mandaban en otro tiempo, y nadie se ha atrevido a tacharlo.

faith temple|theocracy || The clergy preach that it draws bad luck on everyone. || El clero predica que atrae la desgracia sobre todos.
faith temple|theocracy || The temple insists, and the temple keeps the records. || Lo exige el templo, y es el templo quien lleva los registros.
faith deity || The faithful believe {deity} is watching. || Los fieles creen que {deity} lo ve todo.
faith - || It has been so since before anyone can remember, and nobody wishes to be the first to test it. || Es así desde antes de que nadie tenga memoria, y nadie quiere ser el primero en probar suerte.
feast - || A feast was once ruined this way, and the year that followed was a lean one. || Así se estropeó una vez una fiesta, y el año que vino fue de vacas flacas.

market - || Buyers were cheated one time too many. || Ya se engañó demasiadas veces a los compradores.
market - || The honest sellers asked for it. || Lo pidieron los vendedores honrados.
market - || A bad winter showed what a few hoarders can do. || Un mal invierno enseñó lo que pueden hacer unos pocos acaparadores.
market trade|post|urban || The place lives by trade, and trade lives by trust. || El lugar vive del comercio, y el comercio vive de la confianza.
dues - || The money that comes of it pays for the street lamps and the watch. || Con lo que se recauda se pagan las luces y la guardia.
dues - || Whoever slips past leaves the neighbours to pay their share. || Quien se escabulle deja que los vecinos paguen su parte.
dues - || The coffers were once found empty when a wall needed mending. || Una vez hubo que reparar algo urgente y el arca estaba vacía.
market - || Honest trade needs someone to keep an eye on it. || El comercio honrado necesita quien lo vigile.
guild - || It protects those who paid for years to learn the work. || Protege a quienes pasaron años pagando por aprender el oficio.

order - || The neighbours complained until something was done. || El vecindario se quejó hasta que se hizo algo.
order - || It began with one incident that nobody will describe in full. || Empezó con un incidente que nadie quiere contar entero.
order - || It keeps small quarrels from turning into large ones. || Evita que las riñas pequeñas acaben en grandes.
order lawless || The troublemakers had grown too bold. || Los alborotadores se habían envalentonado demasiado.
order anarchy || People here agreed to few rules and mean to keep those. || La gente de aquí aceptó pocas normas y piensa cumplirlas.
order - || A ruler long dead disliked it, and the rule outlived the dislike. || A alguien que gobernó hace mucho le molestaba, y la norma sobrevivió al enfado.

guests - || A guest once turned out to be someone very important. || Un huésped resultó ser una vez alguien muy principal.
guests - || The place was saved by a stranger once and has not forgotten the debt. || Un forastero salvó una vez el lugar, y la deuda no se ha olvidado.
guests - || Good names travel along the road, and bad ones travel faster. || La buena fama viaja por los caminos, y la mala viaja más deprisa.
guests fort|war|border || Not every traveller comes for the reason they give. || No todos los viajeros vienen a lo que dicen.

animals - || A child was once hurt, and the rule dates from that week. || Una criatura salió herida una vez, y la norma es de aquella semana.
animals - || Loose animals were behind half the lawsuits. || Los animales sueltos estaban detrás de la mitad de los pleitos.
herd - || A herd is a family's whole fortune here. || Aquí un rebaño es toda la fortuna de una familia.
animals - || The neighbours had gone without sleep and patience long enough. || El vecindario ya había perdido bastante sueño y paciencia.

land - || The land feeds everyone, so everyone has a say in it. || La tierra da de comer a todos, así que todos opinan sobre ella.
land mine || The mine has taken lives, and order is how they are counted. || La mina ha costado vidas, y el orden es la forma de llevar la cuenta.
land - || Hunger made it law in a bad year. || El hambre lo convirtió en ley un mal año.
land - || The old boundaries were paid for in bruises. || Los viejos lindes se pagaron a golpes.

dead - || The families of the dead would not stand for anything less. || Las familias de los difuntos no habrían tolerado menos.
dead - || It is said that the restless ones walk otherwise. || Se dice que, si no, los muertos no descansan.

faction fac:guild|fac:noble|fac:temple|fac:watchmen|fac:healers|fac:scholars|fac:carters || It was passed at the request of {fac}, and such requests are not refused. || Se aprobó a petición {de_fac}, y esas peticiones no se rechazan.
faction - || A favour was owed, and this was how it was paid. || Se debía un favor, y así se pagó.
faction - || Nobody likes it except those it serves, and they are enough. || Solo gusta a quienes les sirve, y con ellos basta.
night - || The night trade had grown too bold. || El trajín nocturno se había envalentonado demasiado.
night - || Too many things changed hands in the dark. || Demasiadas cosas cambiaban de manos a oscuras.

feast - || Feasts are the one time the whole place is glad at once, and that is worth guarding. || La fiesta es el único momento en que todo el lugar está contento a la vez, y eso se cuida.
feast - || Nobody wants the year remembered for a quarrel. || Nadie quiere que del año se recuerde una bronca.

smell - || The stink was more than the neighbours would bear. || El vecindario no aguantaba más la peste.
craft - || A clever rogue once showed why it was needed. || Un pícaro muy listo enseñó una vez por qué hacía falta.
press - || Those who govern do not care to be laughed at. || A quienes gobiernan no les hace gracia que se rían de ellos.

court - || It is an old privilege, and privileges are not given up. || Es un privilegio antiguo, y los privilegios no se sueltan.
court - || The court has to eat too, and it likes to eat first. || La corte también come, y le gusta comer la primera.

quay - || Too much went home under a coat before anyone counted it. || Demasiadas cosas se iban a casa bajo el abrigo antes de que nadie las contara.
quay harbour || Room on the quay is scarce, and every yard of it is fought over. || El sitio en el muelle escasea y cada palmo se disputa.
herd - || Feuds over strayed beasts have outlived the beasts. || Los pleitos por reses extraviadas han durado más que las reses.
herd - || What one takes from the field, another goes without. || Lo que uno se lleva del campo, a otro le falta.
smell - || The water and the air of the whole street depend on it. || De ello dependen el agua y el aire de toda la calle.
press - || A verse once ended an official's career. || Una copla acabó una vez con la carrera de un funcionario.
will - || A dispute over an inheritance once split the whole place. || Un pleito por una herencia dividió una vez a todo el lugar.
will - || The dead cannot be asked what they meant. || A los muertos ya no se les puede preguntar qué querían decir.
guild - || The masters lobbied hard for it. || Los maestros se empeñaron mucho en ello.
"""
