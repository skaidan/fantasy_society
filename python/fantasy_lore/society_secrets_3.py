"""The secrets of content version 3: what somebody hides, for the game master only.

The same kind of list as ``society_secrets_2``: one option a line, English and Spanish apart by
`` || ``, a verb phrase in the third person read after the name and the trade of the person, with
``{he|she}`` marks for the gender of the person. Each one gives the game master a hook. The words
that other code reads keep their markers (``relation_render.FORBIDDEN``, the hidden past of
``world_ties``, the debts). ``society_wants`` appends them with ``added_pairs(3, ...)``;
``tests/test_society_more.py`` holds them to the rules.
"""

GENERAL = """
# money and petty crime
keeps two ledgers of the same business, and the honest one is buried in a flour sack || lleva dos cuentas del mismo negocio, y la verdadera está enterrada en un saco de harina
signs for a debtor who cannot get credit, and splits the loan with that debtor || responde por un deudor sin crédito y se reparte el préstamo con esa persona
once pocketed a collection taken for the loved ones of a dead friend and has since paid it back in secret, a coin at a time || se quedó una vez una colecta para los allegados de un amigo muerto y desde entonces la devuelve en secreto, moneda a moneda
sells charms against thieves, and has been robbed twice by the same one || vende amuletos contra ladrones, y el mismo ladrón le ha robado dos veces
is sewing gold thread into the hem of a coat, one stitch a month, for a day {he|she} will have to run || cose hilo de oro en el dobladillo de un abrigo, una puntada al mes, para un día en que tenga que huir
has been passing counterfeit coins in small purchases, always the same three shops || pasa moneda falsa en compras pequeñas, siempre en las mismas tres tiendas
took a loan in a dead friend's name, and the friend's heirs have begun to ask questions || pidió un préstamo a nombre de un amigo muerto, y los herederos del amigo han empezado a hacer preguntas
tells everybody the business is ruined, to avoid lending a single coin to the neighbours || cuenta a todos que el negocio está arruinado, para no prestar ni una moneda a los vecinos
buys the worst field in the valley every year, because a surveyor once whispered what lies under it || compra cada año el peor campo del valle, porque un agrimensor le susurró una vez lo que hay debajo
skims a little grain from every sack that crosses the scales and gives it to a woman left alone who has no idea || separa un poco de grano de cada saco que cruza la balanza y se lo da a una mujer sola que no lo sospecha
cannot account for a sum of silver that went missing from a shared chest, and suspects a friend || no sabe explicar una suma de plata que desapareció de un cofre común, y sospecha de un amigo
forged a receipt long ago to escape a fine and has lived in fear of an audit since || falsificó un recibo hace tiempo para librarse de una multa y desde entonces teme una inspección
trades in rumours of coming shortages, and starts them {himself|herself} before buying || comercia con rumores de escasez, y los empieza {él|ella} mismo antes de comprar
carries a purse with a false bottom and shows only the upper half to beggars and tax-takers alike || lleva una bolsa con doble fondo y solo enseña la parte de arriba, a mendigos y recaudadores por igual
gambles with a pair of dice that were a gift from a thief, and has never dared to check them || juega con un par de dados que le regaló un ladrón, y nunca se ha atrevido a revisarlos
took on a partner who does not exist, so as to have somebody to blame for every loss || se inventó un socio que no existe para tener a quién culpar de cada pérdida
once won a fortune at cards and gave most of it away that same night, and nobody knows to whom || ganó una vez una fortuna a las cartas y la regaló casi toda esa misma noche, y nadie sabe a quién
buys the same cheap cloth every season and sells it as a rare import from the south || compra cada temporada la misma tela barata y la vende como una rareza importada del sur
has been paying a scribe to forget a contract {he|she} signed in drink || paga a un escribano para que olvide un contrato que firmó {él|ella} borracho
has stored the savings of three neighbours in a single jar, and spent a tenth of it || guarda los ahorros de tres vecinos en una sola jarra, y se ha gastado una décima parte
keeps a ring of keys to houses that are not {his|her}, left with {him|her} by people who then moved away || guarda un manojo de llaves de casas que no son suyas, que le dejaron personas que luego se marcharon
rents out a barn that {he|she} does not own, to a tenant who has never met the true owner || alquila un granero que no es suyo a un inquilino que nunca ha visto al verdadero dueño
tips the scale with a thumb and calls it an old injury of the hand || inclina la balanza con el pulgar y lo achaca a una vieja lesión de la mano
owes a favour to a smuggler and repays it by leaving a certain gate unlocked on certain nights || debe un favor a un contrabandista y lo paga dejando cierta puerta sin cerrar en ciertas noches
is hoarding salt in a cellar and waiting for a hard winter to name the price || acapara sal en una bodega y espera a un invierno duro para fijar el precio
sold the same field of barley three times before it was sown, and the buyers will meet at harvest || vendió tres veces la misma cebada antes de sembrarla, y los compradores se encontrarán en la cosecha
has a tidy habit of leaving the last coin of every payment on the table, and a trick for taking it back || tiene la costumbre de dejar la última moneda de cada pago sobre la mesa, y un truco para recogerla
claims to be broke before a patron who would otherwise raise the rent || se declara {arruinado|arruinada} ante un patrón que de otro modo subiría el alquiler
makes a living by pointing out small faults in the goods of others and then buying them cheap || vive de señalar pequeños defectos en las mercancías ajenas y luego comprarlas baratas
embezzled a small fund meant for a bridge and has been patching the bridge by night to cover it || malversó un pequeño fondo para un puente y lo remienda de noche para disimularlo
was paid twice for the same job, once by each side of a quarrel, and has finished neither || cobró dos veces por el mismo encargo, una de cada bando de una disputa, y no ha terminado ninguno
lets the debts of friends grow quietly, hoping to be left the house in lieu of payment || deja crecer en silencio las deudas de los amigos, con la esperanza de quedarse con la casa en pago
has a wager with a rival over who will go broke first, and is cheating || tiene una apuesta con un rival sobre quién se arruinará primero, y hace trampa
buys fish from a poacher and sells it as the catch of a licensed boat || compra pescado a un furtivo y lo vende como captura de una barca con licencia
sends a share of every profit to an address in another land, and has never said whose it is || manda una parte de cada ganancia a una dirección de otra tierra, y nunca ha dicho de quién es
signed as a witness to a will that was altered after the ink dried || firmó como testigo de un testamento que se alteró después de secarse la tinta
collects old coins of a vanished realm and says they are worthless, so nobody will offer to buy them || colecciona monedas antiguas de un reino desaparecido y dice que no valen nada, para que nadie ofrezca comprarlas
never pays for the first round, and has spent years arranging never to be the one who has to || nunca paga la primera ronda, y lleva años organizándose para no ser {el que|la que} tenga que hacerlo
bought up the debts of a failing neighbour out of kindness, and now cannot afford to forgive them || compró las deudas de un vecino en apuros por bondad, y ahora no puede permitirse perdonarlas
has bought up the debts of a feud's losing side, and is deciding whether to call them in || ha comprado las deudas del bando perdedor de una enemistad, y duda si reclamarlas
stole a purse at a feast and found a letter inside that {he|she} cannot stop thinking about || robó una bolsa en una fiesta y encontró dentro una carta en la que no puede dejar de pensar
bribes the same ferryman each week to say nothing about who crosses at night || soborna cada semana al mismo barquero para que calle sobre quién cruza de noche
cheats a distant acquaintance of a yearly payment by moving house every spring || estafa a un conocido lejano con un pago anual mudándose cada primavera
takes a pinch from every offering plate and replaces it with a button of the same weight || toma un puñado de cada cepillo de limosnas y lo cambia por un botón del mismo peso
has quietly forgiven a thief who steals from {him|her} every week, and leaves the door unlatched || ha perdonado en silencio a un ladrón que le roba cada semana, y deja la puerta sin cerrar
sells maps of a safe road that goes by a robbers' camp, and takes a share from the robbers || vende planos de un camino seguro que pasa junto a un campamento de bandoleros, y cobra una parte a los bandoleros
keeps a purse of silver for a ransom nobody has yet demanded || guarda una bolsa de plata para un rescate que nadie ha pedido todavía
lied about the weight of a stolen ingot, so the thieves would not know it was worth more || mintió sobre el peso de un lingote robado, para que los ladrones no supieran que valía más
runs a small loan that no one else would give, at an interest that is not small || concede un pequeño préstamo que nadie más daría, con un interés que no es pequeño
pretends the old heirloom is lost, while it sits pawned in a distant shop || finge que la vieja reliquia se ha perdido, mientras está empeñada en una tienda lejana
# love and private life
writes a love letter every year to somebody who married another, and burns it at the first frost || escribe cada año una carta de amor a alguien que se casó con otra persona, y la quema con la primera helada
courts a person by leaving small repairs done at the door, and has never signed one || corteja a una persona dejando pequeños arreglos hechos en su puerta, y nunca ha firmado ninguno
kept the wedding dress of a match that never happened and airs it every spring || conserva el vestido de una boda que nunca se celebró y lo ventila cada primavera
asked for a hand in marriage and was refused, and has been telling people it was the other way round || pidió una mano en matrimonio y fue {rechazado|rechazada}, y cuenta a todos que fue al revés
walks past a certain window at dusk every day and has done so for six years || pasa por cierta ventana al anochecer todos los días desde hace seis años
is secretly promised to two people in two different valleys, and each thinks the other is a cousin || está en secreto {prometido|prometida} a dos personas de dos valles distintos, y cada una cree que la otra es un primo
lost {his|her} heart to a portrait and has been looking for its subject ever since || perdió el corazón por un retrato y desde entonces busca a la persona retratada
is engaged to somebody {he|she} cannot stand, to settle an old debt, and has told nobody || está {prometido|prometida} con alguien a quien no soporta, para saldar una vieja deuda, y no se lo ha dicho a nadie
is on warm terms with a rival's best friend and on cold ones with the rival, and keeps the two apart || se lleva bien con el mejor amigo de un rival y mal con el rival, y mantiene ambas cosas separadas
sends a servant to deliver messages to a person who has asked, twice, to be left alone || envía a un criado con mensajes a una persona que ha pedido, dos veces, que la dejen en paz
promised a friend, near the end of that friend's days, to look after a stranger, and has grown fonder of the stranger than is wise || prometió a una amiga, al final de sus días, cuidar de un desconocido, y le ha tomado más cariño del prudente
cannot decide between two suitors and has been pretending to be ill when either calls || no se decide entre dos pretendientes y finge estar {enfermo|enferma} cuando viene cualquiera de los dos
kisses the rim of a cup that a certain person used, and then washes it before anybody sees || besa el borde de una copa que usó cierta persona, y luego la lava antes de que nadie lo vea
has lost two sweethearts and swears to the neighbours that the third will be the last, and dreads it || ha perdido a dos amores y jura a los vecinos que el tercero será el último, y lo teme
met a stranger at a fair and gave a false trade, and has been writing to that person ever since || conoció a un forastero en una feria y le dio un oficio falso, y le escribe desde entonces
knows precisely which of two friends loves the other and says nothing, to keep both || sabe con exactitud cuál de dos amigos ama al otro y calla, para conservar a los dos
rejects every offer of marriage on a different excuse each time, so nobody guesses the real one || rechaza cada propuesta de matrimonio con una excusa distinta, para que nadie adivine la verdadera
sits by the bed of a rival's sick relative every week and has never told the rival || se sienta cada semana junto a la cama de un pariente enfermo de un rival y nunca se lo ha dicho al rival
once ran away on the eve of a wedding and came back a year later as if nothing had happened || huyó una vez la víspera de una boda y volvió un año después como si nada
sends the same song to three different people in three different languages || manda la misma canción a tres personas distintas en tres lenguas distintas
takes the long road home every night, only to pass a house where a light is kept burning || vuelve a casa cada noche por el camino largo, solo para pasar junto a una casa donde arde una luz
met a stranger at a ford once, only for a moment, and still looks for that face in every crowd || conoció a un forastero en un vado, solo un momento, y aún busca esa cara en cada multitud
refuses to dance, because the last time {he|she} danced the partner was never seen again || se niega a bailar, porque la última vez que bailó nadie volvió a ver a la pareja
has a ring in a drawer, bought for a proposal that was never made, and the intended is now married || tiene un anillo en un cajón, comprado para una propuesta que nunca hizo, y la destinataria ya está casada
pays the wedding costs of a friend's apprentice through a go-between so that no one thanks {him|her} || paga los gastos de boda del aprendiz de un amigo por medio de un intermediario para que nadie se lo agradezca
secretly pays for the schooling of a person raised in another house, and watches from a distance || paga en secreto la formación de una persona criada en otra casa, y la observa a distancia
sleeps in the doorway of a house where a former love now lives, on nights of heavy rain || duerme en el umbral de una casa donde vive un antiguo amor, en las noches de lluvia fuerte
has never spoken to the person {he|she} has loved for ten years, and sends bread to the door || nunca ha hablado con la persona a la que ama desde hace diez años, y le manda pan a la puerta
talks aloud to a lost love every evening, and has begun to hear the answers || habla en voz alta cada tarde con un amor perdido, y ha empezado a oír las respuestas
has been exchanging messages in a hollow stone with somebody {he|she} has never seen || intercambia mensajes en una piedra hueca con alguien a quien nunca ha visto
let a loved one believe that {he|she} was the cause of a quarrel that {he|she} started || dejó que un ser querido creyera ser culpable de una disputa que empezó {él|ella}
betrayed a friend's confidence out of jealousy and the friend has never found out || traicionó la confianza de un amigo por celos y el amigo nunca lo ha descubierto
keeps the love letters of a famous person, bought from a servant, and reads them aloud when alone || guarda las cartas de amor de una persona famosa, compradas a un criado, y las lee en voz alta a solas
lets a neighbour tell everybody that they are cousins, and they are not related at all || deja que una vecina diga a todos que son primos, y no tienen parentesco alguno
has fallen out of love with {his|her} own partner and hides it so well that the partner is the last to know || ha dejado de querer a su pareja y lo oculta tan bien que la pareja es la última en saberlo
has been waiting for a pledged love who left for the war, and the war ended years ago || espera a un amor prometido que se marchó a la guerra, y la guerra acabó hace años
once proposed in earnest to a person who laughed, and has avoided laughter ever since || se declaró una vez en serio a una persona que se rio, y desde entonces evita la risa
adores a person who once saved {his|her} life, and has been trying to repay the debt in ways that are not wanted || adora a una persona que le salvó la vida, y trata de pagarle con gestos que no se desean
invents a different lover for every wedding {he|she} attends, to avoid being matched up || se inventa un amante distinto para cada boda a la que asiste, para que no intenten emparejar{lo|la}
has two households under two names across a river, and the ferryman keeps count || tiene dos casas con dos nombres a un lado y otro de un río, y el barquero lleva la cuenta
tells nobody that the tune {he|she} plays at every feast was written for a lover long ago || no dice a nadie que la melodía que toca en cada fiesta se escribió para un amor de hace mucho
sits at the back of every wedding and weeps at the vows, and says it is the smoke || se sienta al fondo de todas las bodas y llora con los votos, y dice que es el humo
keeps a lock of a lover's hair in a locket that is empty to the eye and has told nobody how || guarda un mechón de un amor en un relicario que a la vista está vacío, y no ha dicho a nadie cómo
quarrelled with a twin over a suitor and the two have not spoken since, though they live side by side || se enemistó con un gemelo por un pretendiente y desde entonces no se hablan, aunque viven puerta con puerta
# a hidden past elsewhere (these carry the words that rule out old friends and kin)
was somebody else in another place, a bell-ringer who rang the alarm too late and fled the blame that followed || fue otra persona en otro lugar, {un campanero|una campanera} que tocó a rebato demasiado tarde y huyó de la culpa que siguió
was somebody else in another place, the keeper of a lighthouse that went dark one stormy night, and a ship with it || fue otra persona en otro lugar, {el farero|la farera} de un faro que se apagó una noche de tormenta, y un barco con él
was somebody else in another place, a cellarer of a great house who sold its best wine and left under a new name || fue otra persona en otro lugar, {un bodeguero|una bodeguera} de una gran casa que vendió su mejor vino y se marchó con un nombre nuevo
was somebody else in another place, a watchman who opened a postern to an army and has been counting the cost || fue otra persona en otro lugar, {un vigía|una vigía} que abrió un postigo a un ejército y desde entonces cuenta el precio
was somebody else in another place, a guide who led a caravan to ruin and has a new life on the proceeds || fue otra persona en otro lugar, {un guía|una guía} que llevó una caravana a la ruina y ahora vive una vida nueva con lo ganado
was somebody else in another place, a mason who built a secret passage for a lord and then vanished from the records || fue otra persona en otro lugar, {un albañil|una albañila} que construyó un pasadizo secreto para un señor y luego desapareció de los registros
# things seen, done and left unsaid
saw a stranger bury something in the hills by moonlight, and has told nobody and not dared to dig || vio a un forastero enterrar algo en las colinas a la luz de la luna, y no se lo ha dicho a nadie ni se ha atrevido a cavar
overheard two respected neighbours planning something at the well, and has told nobody || oyó a dos vecinos respetados tramar algo junto al pozo, y no se lo ha dicho a nadie
knows who broke the shrine window one night, and has told nobody because the culprit has since made amends || sabe quién rompió el ventanal del santuario una noche, y no se lo ha dicho a nadie porque el culpable ha enmendado su falta
has never told anyone that the famous rescue at the river was staged for a reward || nunca ha dicho a nadie que el famoso rescate en el río fue una puesta en escena para cobrar una recompensa
is the only one who knows where a drowned traveller's pack washed up, and has kept the contents || es la única persona que sabe dónde fue a parar el petate de un viajero ahogado, y se ha quedado con lo que había dentro
once found a stranger's body on the road, took the purse and buried the rest, and told nobody || halló una vez a un forastero muerto en el camino, le tomó la bolsa y enterró lo demás, y no se lo contó a nadie
let a fire spread to a rival's barn by not shouting soon enough, and has told nobody || dejó que un fuego se extendiera al granero de un rival por no gritar a tiempo, y no se lo ha dicho a nadie
was the third person at a meeting that never officially took place, and swore to forget it || fue la tercera persona en una reunión que oficialmente nunca se celebró, y juró olvidarla
signed a statement without reading it, and has been waiting for years to learn what it said || firmó una declaración sin leerla, y espera desde hace años saber qué decía
once switched two sealed packets by mistake, and the wrong people have been reading the wrong news || cambió una vez dos paquetes sellados por error, y desde entonces las personas equivocadas leen las noticias equivocadas
stood as a witness at a wedding that was invalid, and has told nobody || fue testigo en una boda que no era válida, y no se lo ha dicho a nadie
took a puppy from a litter that was meant to be drowned and has kept the whole business quiet || se llevó un cachorro de una camada que debía ahogarse y ha mantenido todo el asunto en silencio
found the missing heir's ring in a ditch and has told nobody, for the reward would go to a wicked relative || encontró el anillo del heredero desaparecido en una cuneta y no se lo ha dicho a nadie, porque la recompensa iría a un pariente malvado
overheard a stranger confess to a crime for which somebody else was punished, and has told nobody || oyó a un forastero confesar un delito por el que castigaron a otra persona, y no se lo ha dicho a nadie
was present when an old well was filled in, with something other than stones, and has told nobody || estaba presente cuando se rellenó un viejo pozo con algo distinto de piedras, y no se lo ha dicho a nadie
keeps a stranger's journal that was left behind at the door, and has read it all || guarda el diario de un forastero que se dejó a la puerta, y lo ha leído entero
knows that the new boundary wall is a hand's breadth into a neighbour's land and says nothing || sabe que el nuevo muro de lindero se mete un palmo en la tierra de un vecino, y no dice nada
left a gate open on purpose one night so that a prisoner could be rescued, and told nobody who helped || dejó una puerta abierta a propósito una noche para que rescataran a un preso, y no ha dicho a nadie quién ayudó
pulled a drowning rival out of the mill-race and has never mentioned it, for fear of being thanked || sacó a un rival que se ahogaba de la presa del molino y nunca lo ha mencionado, por miedo a que se lo agradezcan
surprised an apprentice stealing and swore not to tell, and the apprentice has since risen far || sorprendió a un aprendiz robando y juró no decirlo, y el aprendiz ha llegado muy lejos desde entonces
carried a wounded raider home once and has told nobody, for the raider was kin to a neighbour || llevó una vez a casa a un asaltante herido y no se lo ha dicho a nadie, porque el asaltante era pariente de un vecino
recognised a famous outlaw in a crowd and looked away, and is still not sure why || reconoció a un famoso proscrito entre la multitud y miró para otro lado, y aún no sabe por qué
lost a very important key and has a copy cut quietly in another place || perdió una llave muy importante y manda cortar en secreto una copia en otro lugar
copied out a friend's last words and edited them before reading them to the gathered neighbours || copió las últimas palabras de un amigo y las corrigió antes de leerlas a los vecinos reunidos
swore to a lie in a case about a stolen horse, and the horse has since been seen far away, alive and well || juró una mentira en un pleito por un caballo robado, y el caballo se ha visto después lejos, vivo y sano
has been collecting the names of all who were present at a certain feast, for a reason not yet clear || reúne los nombres de todos los presentes en cierto banquete, por un motivo que aún no está claro
saw a famous hero run from a fight and said nothing, and has lived on the favour ever since || vio a un famoso héroe huir de una pelea y no dijo nada, y desde entonces vive del favor
knows that a certain letter of thanks was written by the person it praises, and has told nobody || sabe que cierta carta de agradecimiento la escribió la propia persona elogiada, y no se lo ha dicho a nadie
was asked to hide a trunk for a week, and never saw its owner again, and has not opened it || le pidieron esconder un baúl una semana, y nunca volvió a ver a su dueño, y no lo ha abierto
once switched a cask of good wine for bad at a feast and has felt guilty about the toast that followed || cambió una vez un barril de buen vino por otro malo en un banquete y se siente culpable por el brindis que siguió
lied to a magistrate to protect a stranger, and the stranger has been back twice for another favour || mintió a un magistrado para proteger a un forastero, y el forastero ha vuelto dos veces a pedirle otro favor
has kept a neighbour's last request from the neighbour's loved ones because it would shame them || ha ocultado a los allegados de un vecino su última petición porque los avergonzaría
did not stop a quarrel that could have been stopped, and one of the quarrellers has not been seen since || no detuvo una riña que pudo detenerse, y uno de los contendientes no se ha vuelto a ver
spotted a forged seal on a document that everybody trusts, and kept it to {himself|herself} || descubrió un sello falsificado en un documento en el que todos confían, y se lo guardó para sí
promised a thief the stolen goods would be returned, and then used them to pay a debt || prometió a un ladrón que se devolverían los bienes robados, y luego los usó para pagar una deuda
saw somebody leave a body at the edge of the marsh and has never gone near the marsh again || vio a alguien dejar un cuerpo al borde de la ciénaga y no ha vuelto a acercarse a ella
poached a deer on land that was not {his|her} own, and has hidden the fact from the lord's gamekeeper for years || cazó furtivamente un ciervo en tierras ajenas, y ha ocultado el hecho al guardabosque del señor durante años
helped a runaway servant escape and gave the pursuers the wrong road, and has told nobody || ayudó a un criado fugitivo a escapar y dio a los perseguidores un camino equivocado, y no se lo ha dicho a nadie
found out who was selling the valley's secrets abroad and cannot bring {himself|herself} to name the traitor || descubrió quién vendía los secretos del valle en el extranjero y no se atreve a nombrar al traidor
# the unseen, the odd and the forbidden
speaks to a stone in the river at dawn, and the stone has started to answer in the voices of old friends || habla a una piedra del río al amanecer, y la piedra ha empezado a responder con voces de viejos amigos
keeps a lantern that burns without oil and never lights it where anybody can see || guarda una linterna que arde sin aceite y nunca la enciende donde la vea alguien
was promised a long life by a roadside spirit, and now suspects the price is somebody else's years || un espíritu del camino le prometió una vida larga, y ahora sospecha que el precio son los años de otra persona
casts a shadow that is a little too long, and avoids the evening sun for that reason || proyecta una sombra algo demasiado larga, y por eso evita el sol del atardecer
wears an iron ring that was blessed to keep something out, and the ring is wearing thin || lleva un anillo de hierro bendecido para mantener algo fuera, y el anillo se está desgastando
found a door in a hillside, opened it once, and has kept it closed with a boulder since || encontró una puerta en una ladera, la abrió una vez, y desde entonces la mantiene cerrada con una roca
has been given three wishes by a creature of the reeds and has spent two of them badly || una criatura de los juncos le concedió tres deseos, y ha malgastado dos
keeps a toad in a jar that predicts the weather better than any almanac, and fears it is hungry for more than flies || guarda un sapo en un tarro que predice el tiempo mejor que cualquier almanaque, y teme que tenga hambre de algo más que moscas
buried a lock of {his|her} own hair at a crossroads, to bind a promise that now chafes || enterró un mechón de su propio pelo en una encrucijada, para sellar una promesa que ahora le pesa
has heard a bell ringing under the lake, and does not know who is calling || ha oído una campana que repica bajo el lago, y no sabe quién llama
is visited each midwinter by a figure who sits by the fire and never speaks, and is afraid to ask who it is || cada solsticio de invierno lo visita una figura que se sienta junto al fuego y nunca habla, y no se atreve a preguntar quién es
can feel where water runs under the ground, and has been quietly selling the knowledge as luck || nota dónde corre el agua bajo la tierra, y vende ese saber en silencio como si fuera suerte
planted a seed from a ruin in the garden, and what grew has begun to lean toward the house || plantó en el huerto una semilla de unas ruinas, y lo que creció ha empezado a inclinarse hacia la casa
whispers to the bees about every birth and loss in the house, as the old custom demands, and has begun to hear them answer || cuenta a las abejas cada nacimiento y cada pérdida de la casa, como manda la vieja costumbre, y ha empezado a oírlas responder
owns a mirror that shows the room a day ahead, and has covered it with a sack || tiene un espejo que muestra la habitación con un día de adelanto, y lo ha cubierto con un saco
is sure that the old oak has moved closer to the door since the spring || está {seguro|segura} de que el viejo roble se ha acercado a la puerta desde la primavera
made a pact to be spared from the next bitter winter, and does not know what has been spared in {his|her} place || hizo un pacto para librarse del próximo invierno cruel y no sabe qué ha ocupado su lugar
hides a knotted cord that, when untied, brings a wind that sinks boats || esconde una cuerda anudada que, al desatarla, trae un viento que hunde barcas
carries a pebble from a battlefield that is always cold, and wraps it in wool against the fear || lleva un guijarro de un campo de batalla que siempre está frío, y lo envuelve en lana contra el miedo
lets a hungry spirit eat from {his|her} own plate each Sunday, and the plate comes back clean || deja que un espíritu hambriento coma de su plato cada domingo, y el plato vuelve limpio
once spoke aloud the name of something that should have stayed unnamed, and has not slept well since || pronunció una vez el nombre de algo que debió quedarse sin nombrar, y no ha dormido bien desde entonces
is the last who knows the words to wake a sleeping thing in the hills, and is trying to forget them || es {el último|la última} que sabe las palabras para despertar algo dormido en las colinas, y trata de olvidarlas
cannot enter a certain room in the house, and has told the others in it that it is full of junk || no puede entrar en cierta habitación de la casa, y ha dicho a los de casa que está llena de trastos
has an old scar that aches before every storm, and wonders what struck {him|her} || tiene una vieja cicatriz que duele antes de cada tormenta, y se pregunta qué fue lo que {lo|la} golpeó
unearthed a coffin while ploughing and reburied it in the night without looking inside || desenterró un ataúd mientras araba y lo volvió a enterrar de noche sin mirar dentro
has a cat that nobody else has ever seen, and feeds it from a bowl that always empties || tiene un gato que nadie más ha visto, y lo alimenta de un cuenco que siempre se vacía
passed a night in a barrow and came out with a fine knife and no memory of the hours between || pasó una noche en un túmulo y salió con un cuchillo fino y sin memoria de las horas intermedias
has been tracing a circle of salt around the bed since a stranger gave warning || traza un círculo de sal alrededor de la cama desde que un forastero le hizo una advertencia
has a lucky coin that always returns to the pocket, however many times it is spent || tiene una moneda de la suerte que siempre vuelve al bolsillo, por muchas veces que la gaste
dreams in a tongue that {he|she} has never learned, and wakes with new words in the mouth || sueña en una lengua que no ha aprendido nunca, y despierta con palabras nuevas en la boca
once took shelter in a hollow tree during a storm and found it already occupied || se refugió una vez en un árbol hueco durante una tormenta y lo encontró ya ocupado
keeps seven candles lit in the cellar on the first night of each month, in a pattern {he|she} does not understand || mantiene siete velas encendidas en la bodega la primera noche de cada mes, en un patrón que no entiende
has a knack for finding lost things, and has begun to find things that were never lost || tiene don para encontrar cosas perdidas, y ha empezado a encontrar cosas que nunca se perdieron
believes that a certain bird follows {him|her}, and has begun to leave it crumbs || cree que cierto pájaro {lo|la} sigue, y ha empezado a dejarle migas
has a pot that is never empty and a promise never to ask why || tiene una olla que nunca se vacía y una promesa de no preguntar por qué
broke a rule of hospitality once, and has been unlucky at every threshold since || quebrantó una vez una regla de hospitalidad, y desde entonces tiene mala suerte en cada umbral
holds the leaf of a tree that grows nowhere near here and cannot say how it came to {him|her} || conserva la hoja de un árbol que no crece cerca de aquí y no sabe decir cómo llegó a sus manos
pays a toll of salt each full moon at a certain ford, and has no idea to whom || paga un peaje de sal cada luna llena en cierto vado, y no sabe a quién
once told a spirit that {he|she} would give anything, and the spirit has not forgotten || dijo una vez a un espíritu que daría lo que fuera, y el espíritu no lo ha olvidado
wakes each spring with a different colour of hair at the roots, and dyes it before anybody sees || se despierta cada primavera con el nacimiento del pelo de otro color, y se lo tiñe antes de que nadie lo vea
is followed on certain nights by the sound of hooves with no horse || en ciertas noches {lo|la} sigue el sonido de unos cascos sin caballo
has a pet raven that speaks only in the voice of a neighbour long gone || tiene un cuervo que solo habla con la voz de un vecino que se fue hace mucho
cannot cross running water at night, and has built a very long way round to the mill || no puede cruzar agua corriente de noche, y ha tenido que hacerse un larguísimo rodeo hasta el molino
keeps the cut hair of every person in the house in a box, for a reason that the box knows || guarda en una caja el pelo cortado de cada persona de la casa, por un motivo que solo la caja conoce
fears the day the hawthorn in the yard flowers out of season, as it did before a bitter winter || teme el día en que el espino del patio florezca fuera de temporada, como hizo antes de un invierno cruel
opens a window every night at the stroke of three for something that has never quite come in || abre una ventana cada noche a las tres en punto para algo que nunca llega a entrar
has been bitten by something in the dark and has told nobody, for the wound heals too fast || ha sido {mordido|mordida} por algo en la oscuridad y no se lo ha dicho a nadie, porque la herida cura demasiado deprisa
makes a small offering at every gate, in case one of them is a boundary of something || deja una pequeña ofrenda en cada puerta, por si alguna es el límite de algo
has kept a vow of silence on certain days, and cannot say why without breaking it || guarda voto de silencio ciertos días, y no puede explicar por qué sin romperlo
sells fairy gold at the fair, and each year the coins are a little less golden || vende oro de hadas en la feria, y cada año las monedas son un poco menos doradas
# loyalties, politics and quiet power
carries messages between two factions that both think {he|she} is neutral, and is paid by each || lleva mensajes entre dos facciones que creen que es neutral, y cobra de ambas
has drafted the speech of a rival and made sure it contained one damning sentence || redactó el discurso de un rival y se aseguró de que contuviera una frase fatal
was offered a bribe and took it, then gave the money to the very person who had been wronged || le ofrecieron un soborno y lo aceptó, y luego dio el dinero a la persona misma que había sido perjudicada
sits on a committee that exists only on paper, and draws a stipend for it || forma parte de un comité que solo existe en el papel, y cobra una asignación por ello
spreads small lies about a popular leader, none that can be disproved, all that can be doubted || esparce pequeñas mentiras sobre un líder popular, ninguna que pueda desmentirse y todas que pueden ponerse en duda
secretly supports the faction that {he|she} loudly denounces, and has done for years || apoya en secreto a la facción que denuncia a voces, y lo ha hecho durante años
keeps a bag packed by the door in case the winds of power change || tiene un petate preparado junto a la puerta por si cambian los vientos del poder
once swung a vote by switching sides at the last moment, and lost a friend by it || decidió una votación cambiando de bando en el último instante, y perdió a un amigo por ello
dines weekly with the enemies of the one who pays {his|her} wages, and calls it listening || cena cada semana con los enemigos de quien le paga el sueldo, y lo llama escuchar
has promised to speak for a cause and secretly paid another to speak against it, to look fair || prometió hablar en favor de una causa y pagó en secreto a otro para que hablara en contra, para parecer imparcial
knows the real author of a famous decree and lets a lesser person take the credit || conoce al verdadero autor de un famoso decreto y deja que otra persona menor se lleve el mérito
bears a grudge against an official that is the real reason for a very public reform || guarda rencor a un funcionario, y ese es el verdadero motivo de una reforma muy pública
has a list of names to be favoured when {his|her} faction wins, and a shorter one for the opposite case || tiene una lista de nombres a favorecer cuando gane su facción, y otra más corta para el caso contrario
is kept informed by a servant in the household of an opponent, and treats that servant very well || {lo|la} mantiene {informado|informada} un criado de la casa de un adversario, y trata muy bien a ese criado
cast the deciding vote in an election and has never said which way, as both sides think it was theirs || dio el voto decisivo en una elección y nunca ha dicho en qué sentido, pues ambos bandos creen que fue suyo
helped write a law whose purpose was to ruin a single person, and the person has not noticed || ayudó a redactar una ley cuyo único fin era arruinar a una persona, y esa persona no se ha dado cuenta
has been quietly dismantling a rival's reputation with kind remarks that carry a sting || desmonta en silencio la reputación de un rival con comentarios amables que llevan aguijón
was given a title for a service that was never done, and has been doing it ever since to deserve it || recibió un título por un servicio que nunca prestó, y desde entonces lo presta para merecerlo
holds a position that is meant to be rotated each year and has arranged to be chosen again || ocupa un cargo que debe rotarse cada año y se las ha arreglado para que {lo|la} vuelvan a elegir
has an agreement with a bandit leader not to be robbed, in return for an unnamed favour || tiene un acuerdo con un jefe de bandoleros para que no lo roben, a cambio de un favor sin nombre
has offered to resign three times, on each occasion knowing it would be refused || ha ofrecido dimitir tres veces, sabiendo en cada ocasión que no se lo aceptarían
knows the date on which a certain proclamation is due and has been buying accordingly || sabe la fecha en que se publicará cierta proclama y compra en consecuencia
is bound to a prominent person by an old oath and has told nobody, to avoid being asked favours || está {unido|unida} a una persona destacada por un viejo juramento y no se lo ha dicho a nadie, para evitar que le pidan favores
intercepts the messages of a rival faction and sends them on a day late || intercepta los mensajes de una facción rival y los reenvía con un día de retraso
cultivates the friendship of three rival houses, and tells each the other two are dull || cultiva la amistad de tres casas rivales, y dice a cada una que las otras dos son aburridas
stays in office out of fear of what the successor would do, not out of any love of the work || sigue en el cargo por miedo a lo que haría su sucesor, no por amor al trabajo
has suppressed a petition from the poorest streets because it would have embarrassed a patron || ha frenado una petición de las calles más pobres porque habría avergonzado a un protector
lets the blame for an unpopular tax fall on an honest clerk || deja que la culpa de un impuesto impopular recaiga en un escribiente honrado
plays the fool at council meetings to make the others careless, and misses nothing || hace el tonto en las reuniones del consejo para que los demás se descuiden, y no se le escapa nada
has not been invited to the inner circle for years, and hides it by hinting at private talks || lleva años sin que {lo|la} inviten al círculo íntimo, y lo disimula insinuando conversaciones privadas
was framed and never learned by whom, and suspects the wrong person || fue víctima de una trampa y nunca supo quién se la tendió, y sospecha de la persona equivocada
joined a reform movement to spy on it, and has begun to believe in it || se unió a un movimiento de reforma para espiarlo, y ha empezado a creer en él
is quietly teaching a rising talent every trick of intrigue, to have a successor || enseña en silencio a un talento emergente todas las artes de la intriga, para tener un sucesor
keeps the minutes of the closed meetings in two versions: the true one and the one that is read out || lleva el acta de las reuniones cerradas en dos versiones: la verdadera y la que se lee en voz alta
once swore loyalty to two masters on the same day, in two different rooms || juró lealtad a dos amos el mismo día, en dos salas distintas
asked a favour of a powerful person and was told it would be remembered, and is afraid of what that means || pidió un favor a una persona poderosa y le dijeron que se recordaría, y teme lo que eso significa
sells small secrets of the great houses to a peddler who buys everything and tells it to everybody || vende pequeños secretos de las casas grandes a un buhonero que lo compra todo y se lo cuenta a todos
spoke against a policy in order to be proved wrong, and so be forgiven for an old mistake || habló en contra de una política para que le demostraran su error y así ser {perdonado|perdonada} por una vieja equivocación
has an enemy who is also a secret admirer, and keeps feeding the quarrel to keep the admirer near || tiene un enemigo que además es admirador secreto, y alimenta la disputa para mantenerlo cerca
has a standing invitation to a house nobody else is invited to, and never says what goes on there || tiene una invitación permanente a una casa a la que nadie más va, y nunca dice qué se hace allí
traded the vote of a whole street for a new well, and the street thinks the well was a gift || cambió el voto de toda una calle por un pozo nuevo, y la calle cree que el pozo fue un regalo
pledged to a cause under pressure, and has been quietly working to see it fail || se comprometió con una causa bajo presión, y trabaja en silencio para que fracase
# health and the body (these carry the words that keep their owner out of a love bond)
has an illness that makes {him|her} faint at the sight of fire, and has told everybody it is the heat || tiene una enfermedad que le hace desmayarse al ver el fuego, y ha dicho a todos que es el calor
has been told that the illness in {his|her} bones will not improve, and spends the days as if it would || le han dicho que la enfermedad de sus huesos no mejorará, y pasa los días como si fuera a mejorar
carries a slow illness and plans to hide it until the harvest is in || arrastra una enfermedad lenta y piensa ocultarla hasta que esté recogida la cosecha
pays a healer to say that an illness is only a passing chill, so as to keep a promise to travel || paga a un curandero para que diga que una enfermedad es solo un resfriado pasajero, para poder cumplir la promesa de un viaje
has an illness that dulls the memory, and keeps notes in the hat lining so nobody will guess || tiene una enfermedad que embota la memoria, y guarda notas en el forro del sombrero para que nadie lo adivine
has an illness that no one has recognised, and is secretly keeping a record of the symptoms || tiene una enfermedad que nadie ha reconocido, y lleva en secreto una cuenta de los síntomas
has a slow illness that is spreading from the left hand, and has begun to write with the right || tiene una enfermedad lenta que se extiende desde la mano izquierda, y ha empezado a escribir con la derecha
believes that an illness is a punishment for an old wrong, and has been paying the debt in labour || cree que una enfermedad es un castigo por una vieja falta, y paga la deuda con trabajo
tells nobody that the headaches have returned, since the last time they came, a post was lost || no dice a nadie que han vuelto los dolores de cabeza, porque la última vez perdió un puesto
has a fear of the dark that began after a long illness, and sleeps by a lamp turned low || tiene miedo a la oscuridad desde una larga enfermedad, y duerme junto a una lámpara baja
is going deaf in one ear, and has taught {himself|herself} always to stand on the left side || se está quedando {sordo|sorda} de un oído, y se ha enseñado a ponerse siempre a la izquierda
lost a tooth in a fight and replaced it with a carved one made of bone, and tells a different tale each time || perdió un diente en una pelea y lo sustituyó por uno tallado en hueso, y cuenta una historia distinta cada vez
walks with a stick only in private, and carries it in public as if it were a fashion || usa un bastón solo en privado, y en público lo lleva como si fuera una moda
faints at the sight of blood and has been making excuses for it all {his|her} life || se desmaya al ver sangre y lleva toda la vida poniendo excusas
is nearly always tired, and lies about how much sleep {he|she} has had || está casi siempre {cansado|cansada} y miente sobre cuánto ha dormido
stammers badly when alone and hardly at all in company, and cannot explain it || tartamudea mucho a solas y casi nada en compañía, y no sabe explicarlo
has a birthmark that other people read as a sign of ill omen, and always keeps it covered || tiene una marca de nacimiento que los demás toman por mal presagio, y siempre la lleva cubierta
has an illness of the stomach that allows only plain bread, and has to eat elsewhere in secret || tiene una enfermedad del estómago que solo permite pan sencillo, y tiene que comer a escondidas en otro sitio
suffers fits that last a moment and have taught {him|her} to sit down before they come || sufre ataques que duran un instante y le han enseñado a sentarse antes de que lleguen
has been given a tonic for an illness of the nerves and does not trust the one who gave it || le han dado un tónico para una enfermedad de los nervios y no se fía de quien se lo dio
nurses an illness in secret because the trade does not allow a sick hand || cuida una enfermedad en secreto porque el oficio no admite una mano enferma
dyes {his|her} hair every month to hide an illness that turned it white in a night || se tiñe el pelo cada mes para ocultar una enfermedad que lo volvió blanco en una noche
has a chest that rattles in the cold, and wishes for the warm months without saying so || tiene un pecho que silba con el frío, y desea los meses cálidos sin decirlo
has an illness that cools the blood, and sits close to the fire while swearing {he|she} is warm || tiene una enfermedad que enfría la sangre, y se sienta cerca del fuego mientras jura que no tiene frío
has stopped taking the draught that keeps an old illness away, and has not told anyone || ha dejado de tomar la pócima que mantiene a raya una vieja enfermedad, y no se lo ha dicho a nadie
# habits, vices and shame
counts every step of the stairs aloud when nobody is listening, and starts again after a mistake || cuenta en voz alta cada escalón de la escalera cuando nadie escucha, y empieza de nuevo si se equivoca
has never once admitted to being wrong, and keeps a private list of the times it would have been right to || nunca ha admitido estar {equivocado|equivocada}, y lleva una lista privada de las veces en que habría sido lo correcto
eavesdrops at the cellar hatch of a neighbour who is known to talk in {his|her} sleep || escucha junto a la trampilla de la bodega de un vecino que habla en sueños
cannot be trusted with a secret and has therefore devised a number of fake ones || no sabe guardar un secreto y por eso ha inventado varios falsos
slips a small keepsake into a sleeve at every host's house, and has never once been caught || se guarda un pequeño recuerdo en la manga en casa de cada anfitrión, y nunca {lo|la} han pillado
takes a sip from every cup left on the table at a feast and swears it is for safety || prueba un sorbo de cada copa que queda en la mesa de un banquete y jura que es por seguridad
talks to {himself|herself} in the mirror in the voice of a famous person || habla frente al espejo con la voz de un personaje famoso
plucks out {his|her} own eyebrows one by one in the dark, and hides the gaps behind a fringe || se arranca las cejas una a una en la oscuridad, y disimula los huecos con el flequillo
flies into a rage over a trifle and then spends a week in remorse that nobody sees || estalla en cólera por una nimiedad y luego pasa una semana de remordimiento que nadie ve
saves old string, bent nails and feathers with the secret hope that one day it will all be needed || guarda cuerdas viejas, clavos torcidos y plumas con la esperanza secreta de que algún día harán falta
shaves {his|her} own age by adding years to the story of every rival || se quita años a sí mismo sumando años a la historia de cada rival
borrows books and never returns them, and has a secret room that is nothing but borrowed || toma libros prestados y nunca los devuelve, y tiene un cuarto secreto que solo guarda cosas prestadas
dares not enter a certain street, because a creditor lives there and has a long memory || no se atreve a entrar en cierta calle, porque allí vive un acreedor de larga memoria
cannot pass a stranger's door without trying the latch, and has been caught once || no puede pasar ante la puerta de un extraño sin probar el pestillo, y una vez {lo|la} han pillado
exaggerates every illness to be visited by the sympathetic, and lives for the visits || exagera cada enfermedad para que lo visiten los compasivos, y vive para esas visitas
steals the sweetest fruit from a neighbour's tree and gives it back as a gift || roba la fruta más dulce del árbol de un vecino y se la devuelve como regalo
tells the same joke at every gathering and has never noticed that it falls flat || cuenta el mismo chiste en cada reunión y nunca ha notado que no hace gracia
lingers at every door to hear what is said once the guests have gone || se queda junto a cada puerta para oír lo que se dice cuando los invitados se han ido
is a coward with a sword and has been avoiding any contest that might need one || es cobarde con la espada y evita cualquier prueba que pudiera exigirla
takes a drop from every cask before it goes to its buyer, and tops it up with water || toma un trago de cada barril antes de que llegue a su comprador, y lo rellena con agua
lets a friend win at every game and resents it, and has never said so || deja ganar a un amigo en todos los juegos y lo resiente, y nunca lo ha dicho
sings very well and refuses to, because a rival once said it was a pity about the face || canta muy bien y se niega a hacerlo, porque un rival dijo una vez que era una lástima lo de la cara
keeps a bottle of a very rare spirit meant for a special day that always seems to pass || guarda una botella de un aguardiente rarísimo para un día especial que siempre parece pasar de largo
swears by a herbalist's remedies in public and takes the healer's in private || jura por los remedios de una herbolaria en público y toma los del curandero en privado
reads other people's mail with a heated knife, and reseals it with great skill || lee la correspondencia ajena con un cuchillo caliente, y la vuelve a sellar con gran destreza
covers every mirror in the house on the anniversary of an event {he|she} does not name || cubre todos los espejos de la casa en el aniversario de un suceso que no nombra
has memorised a long list of other people's weaknesses, and recites it to calm the nerves || se sabe de memoria una larga lista de debilidades ajenas, y la recita para calmar los nervios
cannot refuse a request from a certain person and has been used by that person ever since || no sabe negarse a un pedido de cierta persona, y esa persona se aprovecha desde entonces
has kept a diary that praises every neighbour, so as to be found a fine fellow when the time comes || lleva un diario que elogia a todos los vecinos, para parecer {un buen hombre|una buena mujer} cuando llegue el momento
has carried a grudge for decades about a game that was lost fairly || guarda un rencor de décadas por una partida que se perdió limpiamente
throws away the first loaf of every batch and tells nobody why || tira el primer pan de cada hornada y no dice a nadie por qué
can never remember a name and has devised a system of nicknames that is working poorly || nunca recuerda un nombre y ha ideado un sistema de apodos que funciona mal
chews a bitter root to keep from sleeping, and is on the third day || mastica una raíz amarga para no dormirse, y va por el tercer día
buys rounds of drink for strangers to be told that {he|she} is generous, and cannot afford it || invita a rondas a desconocidos para que digan que es {generoso|generosa}, y no puede permitírselo
loses at dice on purpose to win favour with a powerful man, and loses more than {he|she} wins || pierde a los dados a propósito para ganarse a un hombre poderoso, y pierde más de lo que gana
always sits with the back to the wall and has an excuse ready, which is never the true one || siempre se sienta de espaldas a la pared y tiene una excusa a mano, que nunca es la verdadera
has an unreasonable dislike of the colour yellow that began with a single bad summer || tiene una aversión irracional al amarillo que empezó con un solo verano malo
says grace before every meal in a made-up tongue, to seem pious || bendice la mesa antes de cada comida en una lengua inventada, para parecer devoto
talks in {his|her} sleep and has taken to sleeping in the barn to avoid being overheard || habla en sueños y ha empezado a dormir en el establo para que no {lo|la} oigan
cheats at solitaire and feels the shame of it || hace trampas jugando {solo|sola} y siente vergüenza
laughs nervously at solemn rites, and has learned to leave before the end || se ríe de puro nervio en los ritos solemnes, y ha aprendido a marcharse antes del final
keeps a tally of favours given on the inside of a cupboard door, and a longer one of favours owed to {him|her} || lleva en el interior de una puerta de alacena la cuenta de favores hechos, y otra más larga de los que le deben
hoards bread crusts in a drawer, against a famine that ended long ago || acumula cortezas de pan en un cajón, para una hambruna que acabó hace mucho
rehearses a conversation with an old rival for hours and never has it || ensaya durante horas una conversación con un viejo rival y nunca llega a tenerla
pretends not to understand a language that {he|she} speaks perfectly, to hear what is said || finge no entender una lengua que habla a la perfección, para oír lo que dicen
has a long-held belief that it is bad luck to finish anything, and has many things half done || cree desde hace tiempo que da mala suerte acabar nada, y tiene muchas cosas a medias
has told so many lies about the past that {he|she} has started to lose track of the real one || ha contado tantas mentiras sobre el pasado que ha empezado a perder el hilo del verdadero
sulks for days when somebody forgets a feast day, and says it is a chill || se enfurruña días enteros cuando alguien olvida una fiesta, y dice que es un resfriado
is boundlessly proud of a minor feat and tells it in a different way to each new listener || está muy {orgulloso|orgullosa} de una hazaña menor y la cuenta de modo distinto a cada oyente
# kindness that is hidden
reseeds a neighbour's field at night after a hailstorm, and lets the neighbour think the seed was left over || vuelve a sembrar de noche el campo de un vecino tras una granizada, y deja que crea que sobraba semilla
pardoned a debt years ago and still lets the debtor believe it is owed, to keep that person working hard || perdonó una deuda hace años y aún deja que el deudor crea que la debe, para que siga trabajando duro
pays a teacher to take in a pupil whose people cannot, and has told nobody || paga a un maestro para que acoja a un alumno cuya gente no puede, y no se lo ha dicho a nadie
sends a loaf and a jug of milk to the house of neighbours who have just lost somebody, and leaves no name || manda una hogaza y una jarra de leche a la casa de unos vecinos que acaban de perder a alguien, y no deja nombre
mends the shoes of the poorest at night and leaves them on the doorsteps || remienda de noche el calzado de los más pobres y lo deja en los umbrales
has built a bench beside the tomb of a stranger who has died, and tends it without ever telling whose it is || ha construido un banco junto a la tumba de un forastero que ha muerto, y lo cuida sin decir nunca de quién es
stands bail for strangers, and keeps a list of those who have run, and forgives them all || paga la fianza de desconocidos, y lleva la lista de quienes han huido, y los perdona a todos
gives away the best portion of every meal and says that {he|she} has already eaten || da la mejor ración de cada comida y dice que ya ha comido
left a purse on a stranger's doorstep once and watched from the shadows to see it taken in || dejó una vez una bolsa en el umbral de un desconocido y vigiló desde las sombras hasta que la recogió
teaches reading to labourers by night, against the wishes of the one who employs them || enseña a leer a los jornaleros por la noche, contra la voluntad de quien los emplea
rows a sick neighbour across the river each week and says it is for the fishing || lleva en barca a un vecino enfermo al otro lado del río cada semana y dice que es por la pesca
shelters a band of strangers in the loft and has told the others that the noises are rats || da cobijo a un grupo de forasteros en el desván, y ha dicho a los demás que los ruidos son ratas
leaves flowers each month at the tomb of a person who has died and left no kin, at an hour no one else would || deja flores cada mes en la tumba de una persona que ha muerto sin parientes, a una hora en que nadie más iría
covers the cost of a cure for a person who would be too ashamed to accept it || cubre el coste de una cura para una persona que se avergonzaría de aceptarla
whispers the answers to a struggling pupil during tests, and is thought the pupil's rival || susurra las respuestas a un alumno con dificultades durante los exámenes, y creen que es su rival
has a hidden fund for those whom misfortune strikes, and lies about where it comes from || tiene un fondo escondido para los golpeados por la desgracia, y miente sobre su origen
takes a rebuke meant for a friend and bears it without a word || recibe una reprimenda destinada a un amigo y la soporta sin decir nada
lets a rival's dog sleep by the hearth in winter, when the rival is away || deja dormir junto al hogar el perro de un rival durante el invierno, cuando el rival está fuera
makes a point of buying the wares of the one trader who is despised, and overpays || se empeña en comprar las mercancías del único comerciante al que desprecian, y paga de más
slipped a few written words of courage under the door of a person who was about to give up, and still has the pen || deslizó unas palabras de ánimo escritas bajo la puerta de una persona que estaba a punto de rendirse, y aún conserva la pluma
walks home a person who is afraid of the dark every evening, and has never said a word about it || acompaña a casa cada tarde a una persona que teme la oscuridad, y nunca ha dicho nada al respecto
stays up at night sewing a wedding dress for a bride who could not afford one || vela de noche cosiendo un vestido de novia para una novia que no podía pagarlo
quietly takes the blame for a spoiled batch so an anxious beginner will not be dismissed || asume en silencio la culpa de una hornada echada a perder para que no despidan a un principiante nervioso
has been hiding a gift for the whole street, to be given when the winter is at its worst || ha escondido un regalo para toda la calle, que dará cuando el invierno sea más duro
arranged for a rival to win a prize that the rival needed more than {he|she} did || arregló que un rival ganara un premio que necesitaba más que {él|ella}
brings a pot of broth to a house where somebody has been lost, and never stays to be thanked || lleva una olla de caldo a una casa donde se ha perdido a alguien, y nunca se queda a que se lo agradezcan
leaves a lamp lit at the crossroads each night for travellers, and pays for the oil in secret || deja una lámpara encendida en la encrucijada cada noche para los viajeros, y paga el aceite en secreto
gave the last of {his|her} savings to a stranger in need and has told nobody, even at home || dio el último dinero que le quedaba a un desconocido necesitado y no se lo ha dicho a nadie, ni en casa
quietly sees to it that an old couple's roof is mended every autumn || se ocupa en silencio de que se arregle cada otoño el tejado de una pareja anciana
whispers a good word for a stranger to every employer in the neighbourhood || susurra una buena palabra por un forastero a todos los que dan empleo en el vecindario
smuggles seed corn to a farmer whose fields have been ruined, and burns the sacks || pasa de contrabando grano de siembra a un campesino cuyos campos se han arruinado, y quema los sacos
has trained a stray dog to deliver food to an old hermit, and tells nobody || ha adiestrado a un perro callejero para llevar comida a un viejo ermitaño, y no se lo dice a nadie
# things, places and knowledge
owns a clock that has not been right since the night a certain friend left, and will not have it mended || tiene un reloj que no da bien la hora desde la noche en que se fue cierto amigo, y no deja que lo arreglen
has an old sea chest that nobody may touch and whose key hangs round the neck of a dog || tiene un viejo arcón marinero que nadie puede tocar, y cuya llave cuelga del cuello de un perro
holds the only surviving plan of the cellars under the guildhall, and has been selling glimpses || guarda el único plano que queda de los sótanos bajo la sede del gremio, y vende atisbos de él
keeps a stolen pair of boots under the stairs, and has never worn them or dared to give them back || guarda un par de botas robadas bajo la escalera, y nunca se las ha puesto ni se ha atrevido a devolverlas
has a hollow loaf of bread that holds the deed to a house, and eats a slice of it each time the deed is demanded || tiene una hogaza hueca que guarda la escritura de una casa, y cada vez que la reclaman se come una rebanada
knows the exact place where the old border stone was moved, and gets a fee not to say so || sabe el sitio exacto al que se movió la vieja piedra fronteriza, y cobra por no decirlo
found a battered helm in the mud, and hid it, because it bears a crest that is still hated || encontró un yelmo abollado en el barro y lo escondió, porque lleva un blasón que aún es odiado
has the key to a locked room in the great house, and has visited it by night more than once || tiene la llave de una habitación cerrada de la casa grande, y la ha visitado de noche más de una vez
stores a stranger's coffer of coins in the hearth and has promised on oath not to touch it || guarda en el hogar el cofre de monedas de un forastero y ha jurado no tocarlo
has the only copy of a song that was banned, and sings it to the cows || tiene la única copia de una canción prohibida, y se la canta a las vacas
holds a cracked bell, hidden in the barn, that once rang for a battle || guarda en el granero una campana rota que sonó una vez en una batalla
owns a painting of a stranger who looks uncannily like somebody else, and has hung it in the dark || posee un cuadro de un desconocido que se parece misteriosamente a otra persona, y lo ha colgado en la oscuridad
has the old tools of a trade that was banned long ago, and uses them when nobody is near || tiene las viejas herramientas de un oficio prohibido hace mucho, y las usa cuando no hay nadie cerca
keeps a stolen flag folded in a drawer, and cannot decide whether to burn it or return it || guarda una bandera robada doblada en un cajón, y no se decide entre quemarla o devolverla
knows which stones of the old bridge are loose, and which are the weight-bearing ones || sabe qué piedras del viejo puente están sueltas y cuáles son las que sostienen el peso
has the last jar of a dye that nobody can make any more, and uses a drop each year || tiene el último bote de un tinte que nadie sabe hacer ya, y usa una gota cada año
learned the layout of a certain estate by working there, and has been drawing it for somebody ever since || aprendió la disposición de cierta finca trabajando allí, y desde entonces la dibuja para alguien
has a small spyglass that shows what is happening in the great house, and spends the evenings with it || tiene un pequeño catalejo que muestra lo que ocurre en la casa grande, y pasa las tardes con él
keeps a barrel of old wine in the cellar, labelled as vinegar, for a day of reckoning || guarda un barril de vino viejo en la bodega, rotulado como vinagre, para un día de ajuste de cuentas
owns a belt of a famous robber and wears it under the shirt, for the thrill of it || posee el cinturón de un famoso ladrón y lo lleva bajo la camisa, por emoción
has the only key to the shed where the festival masks are kept, and wears them in the night || tiene la única llave del cobertizo donde están las máscaras de la fiesta, y se las pone de noche
knows the way into the old mine, which is supposed to have been sealed, and has been taking small things out || conoce la entrada de la vieja mina, que debía estar sellada, y saca de ella pequeñas cosas
has a crate marked as pottery that contains something else, and has no idea what || tiene un cajón marcado como alfarería que contiene otra cosa, y no sabe qué
has a vial of an ointment said to be a thousand years old, and has tried to sell it three times || tiene un frasco de un ungüento que dicen que tiene mil años, y ha intentado venderlo tres veces
keeps in the attic a wooden horse that belonged to somebody who has since become notorious || guarda en el desván un caballito de madera que perteneció a alguien que luego se hizo famoso por su mala fama
has a coat with many pockets, each of them containing a small thing belonging to someone else || tiene un abrigo con muchos bolsillos, y en cada uno una cosita que pertenece a otra persona
knows where the last wolves hide, and shields them from a hunt for a price || sabe dónde se esconden los últimos lobos, y los protege de una cacería a cambio de un pago
owns the deed to a plot of land beneath the sacred ground of another faith, and has not told them || posee la escritura de un terreno bajo el suelo sagrado de otra fe, y no se lo ha dicho a ellos
holds a song of a lost anchorage, which is sung nowhere else, and teaches it to nobody || conoce la canción de un fondeadero perdido, que no se canta en ningún otro sitio, y no se la enseña a nadie
keeps a basket of hens' eggs painted with signs that nobody should see, in a cupboard || guarda en una alacena un cesto de huevos pintados con signos que nadie debe ver
has the horn that once called a whole valley to arms, and polishes it every week || tiene el cuerno que convocó una vez a todo un valle a las armas, y lo pule cada semana
has inherited a door with no house attached to it, and has put it up in the barn || ha heredado una puerta sin casa, y la ha puesto en el establo
has a collection of twelve keys, and does not know what any of them open || tiene una colección de doce llaves y no sabe qué abre ninguna
keeps the ashes of a stranger in a jar on the mantel, and has told the house they are those of an uncle || guarda las cenizas de un desconocido en un tarro sobre la repisa, y ha dicho a los de casa que son las de un tío
was left a well, in a will, and has never found where it is, and is paid rent on it by a tenant || le dejaron un pozo en un testamento, y nunca ha encontrado dónde está, y un inquilino le paga renta por él
# the trade, the shop and the work
signs the work of a gifted journeyman and takes the fee, and the journeyman is too shy to protest || firma la obra de un oficial con talento y se queda con el pago, y el oficial es demasiado tímido para protestar
has been using stolen timber for years and has hidden the mark of the owner under a layer of paint || lleva años usando madera robada y ha tapado con pintura la marca del dueño
slashed the price of a rival's goods by spreading word that they spoil, and it is not true || rebajó el precio de las mercancías de un rival corriendo la voz de que se estropean, y no es cierto
knows that the guild's famous recipe was invented by a servant, and has the servant's notes || sabe que la famosa receta del gremio la inventó una sirvienta, y guarda las notas de ella
takes in work for a banned craftsman and sells it as {his|her} own || recibe encargos de un artesano vetado y los vende como propios
gives short weight on a Friday, when the buyers are in a hurry || da peso corto los viernes, cuando los compradores tienen prisa
has hired a crier to praise the wares at the door, and pays the crier in leftovers || contrató a un pregonero para que alabe la mercancía en la puerta, y le paga con sobras
works through the holy days, locked in, to finish an order that {he|she} promised for a date long gone || trabaja en los días sagrados, {encerrado|encerrada}, para terminar un encargo que prometió para una fecha ya pasada
is too proud to ask the apprentice how a new technique works and has been learning from a distance || es demasiado {orgulloso|orgullosa} para preguntar al aprendiz cómo funciona una técnica nueva, y aprende de lejos
runs a shop that loses coin each month, and is sustained by an unknown patron's coin || lleva un negocio que pierde dinero cada mes, y lo sostiene el dinero de un mecenas desconocido
once built something that fell down, and has paid the victims in secret for years || construyó una vez algo que se derrumbó, y lleva años pagando en secreto a las víctimas
holds the secret of a glaze that no other potter has, and has begun to forget the details || guarda el secreto de un vidriado que ningún otro alfarero tiene, y ha empezado a olvidar los detalles
undercuts the price of a friend's work and tells the friend that it is the fault of the wool || recorta el precio del trabajo de un amigo y le dice que es culpa de la lana
sharpens knives for the whole street and keeps a record of who has an enemy || afila cuchillos para toda la calle y apunta quién tiene un enemigo
has hidden the fact that the famous bridge was built by a convict who was {his|her} teacher || ha ocultado que el famoso puente lo construyó un presidiario que fue su maestro
claims a decade of experience and has done the work for three years || presume de diez años de experiencia y lleva tres haciendo el trabajo
steals designs from a foreign master by studying the goods that come over the pass || roba diseños de un maestro extranjero estudiando las mercancías que llegan por el paso
promised a masterpiece to a patron and has been turning out copies by the dozen instead || prometió una obra maestra a un mecenas y en su lugar fabrica copias por docenas
works only when somebody is watching, and pretends otherwise || solo trabaja cuando alguien {lo|la} mira, y finge lo contrario
has spent the apprenticeship fee of a pupil and gives lessons on credit || se ha gastado la cuota de un aprendiz y da lecciones a crédito
suspects that a bad batch of dye is poisoning a customer, and cannot afford to stop || sospecha que un lote malo de tinte está envenenando a una clienta, y no puede permitirse parar
tells everyone that the shop was inherited, though it was won in a wager || cuenta a todos que heredó la tienda, aunque la ganó en una apuesta
has a hidden hand in the trade who does the real work and is paid in goods, not coin || tiene a un ayudante oculto en el oficio que hace el trabajo de verdad y cobra en géneros, no en monedas
takes the best cut for {his|her} own table and sells the worst as a bargain to strangers || reserva el mejor corte para su propia mesa y vende el peor como ganga a los forasteros
secretly learned a second trade to move on when the first fails, and practises it in spare hours || aprendió en secreto un segundo oficio para pasarse a él si falla el primero, y lo practica a ratos
uses a measure that is a finger short, and gives a finger more to the one who notices || usa una medida un dedo más corta, y da un dedo más a quien lo nota
once promised a delivery for a wedding and failed, and has paid for it ever since, in silence || prometió una vez una entrega para una boda y no cumplió, y desde entonces lo paga en silencio
lent {his|her} best tools to a friend who has never returned them, and says they are being mended || prestó sus mejores herramientas a un amigo que nunca las ha devuelto, y dice que las están arreglando
is held in check by a guild that does not know that {he|she} has been breaking its rules for years || {lo|la} contiene un gremio que no sabe que lleva años rompiendo sus normas
dilutes the ink with water and swears it is the same quality, because the supplier raised the price || diluye la tinta con agua y jura que es de la misma calidad, porque el proveedor subió el precio
claims that all the work is done by hand, though a small device does the finest part || asegura que todo se hace a mano, aunque un pequeño ingenio hace la parte más fina
does shoddy repairs so that the customers will have to come back || hace reparaciones chapuceras para que los clientes tengan que volver
fakes the marks of a famous workshop on goods made at home || falsifica las marcas de un famoso taller en géneros hechos en casa
was cheated by a partner years ago and has become a worse cheat than the partner ever was || fue {estafado|estafada} por un socio hace años y se ha vuelto {un estafador|una estafadora} peor de lo que fue nunca el socio
has a store of fine old wood that was meant for a coffin, and has not used it || tiene una reserva de madera fina y vieja destinada a un ataúd, y no la ha usado
works day and night to pay for an error that nobody has noticed, and may never notice || trabaja día y noche para pagar un error que nadie ha notado, y quizá nunca lo advierta
has two shops under two names on two streets and plays one against the other in disputes || tiene dos tiendas con dos nombres en dos calles y enfrenta una con la otra en las disputas
only learned the true secret of the craft after the old master left, and wonders what else was left unsaid || solo conoció el verdadero secreto del oficio cuando se marchó el viejo maestro, y se pregunta qué más quedó sin decir
# other people, and who else is involved
is being repaid a favour by a neighbour who thinks it was a coincidence, and keeps it so || recibe la devolución de un favor de un vecino que cree que fue casualidad, y deja que lo siga creyendo
covers for a friend's nightly absences and has been told nothing about the reason || encubre las ausencias nocturnas de un amigo y no le han dicho el motivo
shares a rooftop with another person who thinks that nobody else knows about the place || comparte una azotea con otra persona que cree que nadie más conoce el lugar
has agreed to a duel for a friend's honour, and is hoping that the other party will fail to arrive || ha aceptado un duelo por el honor de un amigo, y espera que la otra parte no se presente
is the only person who knows that two bitter rivals share a godparent || es la única persona que sabe que dos rivales enconados comparten un padrino
has been feeding information to two merchants, each unaware that the other is a customer || pasa información a dos mercaderes, y cada uno ignora que el otro es cliente
has two ambitious apprentices and has told each that the other is not as talented || tiene dos aprendices ambiciosos y ha dicho a cada uno que el otro no tiene tanto talento
introduced a couple, and then spent years regretting it, and has said so to nobody || presentó a una pareja, y luego pasó años lamentándolo, y no se lo ha dicho a nadie
is the one who anonymously reports the faults of a certain official, and the official is a friend || es quien denuncia en anónimo los fallos de cierto funcionario, y el funcionario es un amigo
cannot stand a neighbour's laugh and has been making an effort to be loved by that neighbour || no soporta la risa de un vecino y se esfuerza por que ese vecino {lo|la} quiera
was rescued by an enemy in a flood, and has never told anyone, as the enemy was the cause of it || fue {rescatado|rescatada} por un enemigo en una inundación, y nunca se lo ha dicho a nadie, porque el enemigo la había causado
received a legacy from a stranger and does not know why, and is afraid to find out || recibió una herencia de un desconocido y no sabe por qué, y teme averiguarlo
owes {his|her} fame to a rival who deliberately attacked {him|her} in public || debe su fama a un rival que {lo|la} atacó adrede en público
lets a hated rival take an inheritance for granted, to keep the rival working || deja que un rival odiado dé por segura una herencia, para que siga trabajando
saw a famous friend leaving a house where that friend is not supposed to be, and never asked || vio salir a un amigo famoso de una casa donde no debería estar, y nunca preguntó
is secretly being sued by a distant relative, and has been hiding the summons in a hat || está siendo {demandado|demandada} en secreto por un pariente lejano, y esconde la citación en un sombrero
never explains why {he|she} has a standing quarrel with a respected figure, and the quarrel is the talk of the street || nunca explica por qué mantiene una disputa con una figura respetada, y la disputa es la comidilla de la calle
accepted the hospitality of a house for a month and has been dreading the visit of one of its members ever since || aceptó la hospitalidad de una casa durante un mes y desde entonces teme la visita de uno de sus miembros
has been spreading a rumour about a friend to protect a more serious secret of that friend || difunde un rumor sobre un amigo para proteger un secreto más serio de ese amigo
trains a neighbour's dog to bark at a particular visitor, because the visitor is a thief || adiestra al perro de un vecino para que ladre a cierto visitante, porque ese visitante es un ladrón
has promised to speak at a friend's wedding about a past that is not the true one || ha prometido hablar en la boda de un amigo de un pasado que no es el verdadero
keeps in touch with a former rival by sending unsigned notes of praise || mantiene el contacto con un antiguo rival enviándole notas de elogio sin firma
sees two people of rank quarrel in secret, and cannot decide whom to tell || ve discutir en secreto a dos personas de rango, y no sabe a quién contárselo
introduced a stranger to everyone on the street as a cousin and has been keeping up the pretence || presentó a un forastero a toda la calle como primo y mantiene la ficción
was the matchmaker of a union that has since gone badly, and sends gifts to apologise || fue {el casamentero|la casamentera} de una unión que ha ido mal, y manda regalos para disculparse
tells wild stories to a friend who believes every word, and has never told a true one || cuenta historias disparatadas a un amigo que se lo cree todo, y nunca ha contado una verdadera
once lost a bet to a neighbour and promised to do whatever was asked, and the neighbour has not yet asked || perdió una vez una apuesta con un vecino y prometió hacer lo que le pidiera, y el vecino aún no ha pedido nada
knows a neighbour's partner is not who they say, and has held the knowledge like a coal || sabe que la pareja de un vecino no es quien dice ser, y ha guardado el secreto como un ascua
carries a letter of introduction that was written by a person who is not a friend, and has not used it || lleva una carta de presentación escrita por alguien que no es amigo suyo, y no la ha usado
has made a promise to a rival with a deadly illness to forgive an old slight, and keeps it with difficulty || hizo una promesa a un rival con una enfermedad mortal de perdonar un viejo agravio, y la cumple con dificultad
agreed to keep a friend's secret in exchange for a favour, and the favour was never repaid || aceptó guardar el secreto de un amigo a cambio de un favor, y el favor nunca se devolvió
is jealous of a friend's good fortune and has been quietly sabotaging it || tiene celos de la buena fortuna de un amigo y la sabotea en silencio
protects a notorious neighbour from the sheriff's men, and takes a share of the proceeds || protege a un vecino de mala fama de los hombres del alguacil, y cobra una parte de las ganancias
# journeys, strangers and the road
walked out of a caravan in the night and left behind a cargo that is still waiting at a roadside cellar || se marchó de noche de una caravana y dejó una carga que sigue esperando en un sótano del camino
carries a map of a route that exists only in a dead friend's notes, and has not dared to follow it || lleva el mapa de una ruta que solo existe en las notas de un amigo muerto, y no se ha atrevido a seguirla
once gave a made-up surname at a border post and has kept to it on every crossing since || dio un apellido inventado en un puesto fronterizo una vez y se ha ceñido a él en cada cruce desde entonces
is waiting for a stranger who promised to return with news of {his|her} people, ten summers ago || espera a un forastero que prometió volver con noticias de los suyos, hace diez veranos
sold a stranger a horse, a bed and a lie about the road ahead, and has heard the stranger did not arrive || vendió a un forastero un caballo, una cama y una mentira sobre el camino, y ha oído que el forastero no llegó
has two sets of boots, one for the road and one for the house, and will not explain why || tiene dos pares de botas, uno para el camino y otro para la casa, y no explica por qué
keeps a stranger's saddlebag that was left behind in a storm and has not opened it, in case it holds a life || guarda una alforja de un forastero que quedó atrás en una tormenta y no la ha abierto, por si encierra una vida
walks the old pilgrim road barefoot each year, to pay for something that happened on it || recorre cada año {descalzo|descalza} el viejo camino de los peregrinos, para pagar algo que ocurrió en él
has followed a wandering priest for a season without ever being noticed, and copied down everything said || siguió a un sacerdote errante durante una temporada sin que {lo|la} notara, y apuntó todo lo que decía
once guided a fugitive over the pass and was paid in a jewel that has been cursed since || guió una vez a un fugitivo por el paso y le pagaron con una joya que está maldita desde entonces
keeps a tally of the bridges {he|she} has crossed, and fears the one that is left || lleva la cuenta de los puentes que ha cruzado, y teme el que queda
quarrelled with a travelling companion on the road and has told the story ten ways, none of them true || se peleó con un compañero de viaje en el camino y ha contado la historia de diez formas, ninguna verdadera
has a map with a place circled in red that {he|she} has been avoiding all {his|her} life || tiene un mapa con un lugar marcado en rojo que ha evitado toda su vida
once got lost for a week in the hills and came back with a story that is not the whole one || se perdió una semana en las colinas y volvió con una historia que no es la completa
sends a share of every harvest to a roadside shrine, and says it is for the birds || envía una parte de cada cosecha a un santuario del camino, y dice que es para los pájaros
abandoned a companion at a river crossing and has been paying a boatman to look for the missing person || abandonó a un compañero en un vado y paga a un barquero para que busque a esa persona
has a seat reserved on a ship that sails once a year, and has never taken it || tiene un asiento reservado en una nave que zarpa una vez al año, y nunca lo ha usado
travels twice a year to a place that nobody can find on the map, and returns with a different coat || viaja dos veces al año a un lugar que nadie halla en el mapa, y regresa con otro abrigo
once saved a rich traveller from robbers and was rewarded with a promise, and the promise is overdue || salvó una vez a un viajero rico de unos ladrones y recibió como premio una promesa, y la promesa ya vence
is carrying a stranger's seed in a pouch and has promised to plant it where it will never be found || lleva en una bolsita la semilla de un forastero y ha prometido plantarla donde nunca se encuentre
guards a bridge toll that should have been abolished, and keeps the money || vigila el peaje de un puente que debió abolirse, y se queda con el dinero
reached the end of a long road to find that the person {he|she} sought had left the day before || llegó al final de un largo camino y supo que la persona que buscaba se había ido el día anterior
has a stranger's address, and a letter to deliver, and has not found the courage || tiene la dirección de un forastero, y una carta que entregarle, y no ha encontrado el valor
leaves a different false trail every time {he|she} travels, in case somebody is following || deja un rastro falso distinto cada vez que viaja, por si alguien {lo|la} sigue
knows a ferryman who accepts payment only in secrets, and has paid with other people's || conoce a un barquero que solo acepta secretos como pago, y ha pagado con los de otros
turned down a place in a caravan going to a famous seat of learning, and has wondered ever since || rechazó un puesto en una caravana que iba a un famoso centro de estudios, y desde entonces se lo pregunta
keeps a pebble for every journey {he|she} did not finish, in a bag that is getting heavy || guarda un guijarro por cada viaje que no terminó, en una bolsa que cada vez pesa más
# animals, weather and the land
trained a falcon to steal from the lord's larder, and the falcon now steals on its own account || adiestró a un halcón para robar en la despensa del señor, y el halcón ahora roba por su cuenta
has a milch cow that gives twice what it should, and moves the herd to hide the fact || tiene una vaca lechera que da el doble de lo normal, y cambia el rebaño de sitio para que no se advierta
sets snares on the common land and blames the foxes when a neighbour finds one || pone lazos en el terreno comunal y culpa a los zorros cuando un vecino encuentra uno
drives {his|her} flock over a neighbour's pasture at night, to save the cost of grazing || lleva su rebaño de noche por el pasto de un vecino, para ahorrarse el coste del forraje
keeps a hive of bees in the cellar, against all rules, and sells the honey as wild || tiene una colmena en la bodega, contra toda norma, y vende la miel como silvestre
sold a lame horse as sound and has been avoiding the buyer's road since || vendió como sano un caballo cojo y desde entonces evita el camino del comprador
knows the field mice are devouring the common granary and has not reported it, for fear of blame || sabe que los ratones devoran el granero común y no lo ha denunciado, por miedo a que {lo|la} culpen
once let a dog take the blame for a broken fence that {he|she} had driven through || dejó una vez que un perro cargara con la culpa de una cerca rota por la que había pasado {él|ella} con el carro
keeps a wolf cub in the barn, fed on scraps, and tells the neighbours it is a large dog || cría un lobezno en el establo, alimentado con sobras, y dice a los vecinos que es un perro grande
has a favourite ewe with a name and a headstone, and will not have the shepherd eat mutton || tiene una oveja favorita con nombre y lápida, y no deja que el pastor coma cordero
can call the birds from the trees with a whistle, and has never done it in front of anyone || llama a los pájaros de los árboles con un silbido, y nunca lo ha hecho delante de nadie
deepens the stream at night to wash away a neighbour's boundary, and the neighbour blames the rain || ahonda el arroyo de noche para llevarse el lindero de un vecino, y el vecino culpa a la lluvia
has been selling a common spring's water to travellers and keeping the coins || vende a los viajeros el agua de un manantial comunal y se queda con las monedas
dammed a brook in a dry year, and downstream the mill has stopped without a word of why || represó un arroyo en un año seco, y río abajo el molino se ha parado sin que nadie sepa por qué
feeds a fox and its cubs in the winter and keeps the hens indoors, and will say nothing about it || da de comer a una zorra y a sus crías en invierno y mete las gallinas dentro, y no dice nada del asunto
reads the weather in the joints of {his|her} hands and is wrong, but nobody dares to say so || predice el tiempo por las articulaciones de las manos y se equivoca, pero nadie se atreve a decirlo
planted a wood on a hill to hide a barrow, and has pretended the trees were a gift || plantó un bosquecillo en una colina para ocultar un túmulo, y ha fingido que los árboles eran un regalo
brought down a stag in the lord's forest, and pays a poacher to carry the blame || abatió un ciervo en el bosque del señor, y paga a un cazador furtivo para que cargue con la culpa
tends the ruin of a mill that burned and says it was struck by lightning || cuida las ruinas de un molino que ardió y dice que lo alcanzó un rayo
finds mushrooms that make people see things, and sells them to travellers as tonic || recoge setas que hacen ver cosas y las vende a los viajeros como tónico
believes that the storm of last year was sent for something {he|she} did, and has begun to atone || cree que la tormenta del año pasado fue enviada por algo que hizo, y ha empezado a expiarlo
carries a seed pouch in the pocket and plants one in every empty plot, without leave || lleva una bolsita de semillas en el bolsillo y planta una en cada solar vacío, sin permiso
has been feeding a stray cat that is the pet of a person who has been missing for years || da de comer a un gato callejero que es la mascota de una persona desaparecida hace años
set a hedge afire to clear it and the blaze took a neighbour's stack of hay, and nobody knows || prendió fuego a un seto para despejarlo y el incendio se llevó el almiar de un vecino, y nadie lo sabe
keeps a goose that bites everyone but {him|her}, and has been training it to bite one person in particular || tiene un ganso que muerde a todos menos a {él|ella}, y lo adiestra para que muerda a una persona en concreto
brought in a stray lamb from the snow and passed it off as a new birth from the flock || recogió un cordero perdido en la nieve y lo hizo pasar por una cría nueva del rebaño
spoils the best crop of a rival by digging a drain at night || estropea la mejor cosecha de un rival cavando un desagüe de noche
# feasts, contests and performances
has won the archery prize at every feast for years by paying the one rival who could beat {him|her} || ha ganado el premio de tiro con arco en cada fiesta durante años pagando al único rival que podía vencer{lo|la}
learned the winning riddle of the festival from the judge's cook and recites it as {his|her} own || supo la adivinanza ganadora de la fiesta por la cocinera del juez y la recita como propia
has been rehearsing for a role in the midsummer play, and is dreadful, and the cast dare not tell {him|her} || ensaya un papel para la función de verano, y actúa fatal, y el reparto no se atreve a decírselo
enters the harvest contest each year with a vegetable grown by a neighbour, and splits the prize || presenta cada año al concurso de la cosecha una hortaliza cultivada por un vecino, y reparten el premio
once finished a race in first place by taking a shortcut that nobody saw, and has not run since || terminó una vez una carrera en primer lugar por un atajo que nadie vio, y no ha vuelto a correr
paid the minstrel to compose a ballad praising {him|her}, and the minstrel has quietly added a verse of mockery || pagó al juglar para que compusiera una balada en su honor, y el juglar ha añadido en silencio una estrofa burlona
drinks nothing at feasts, and has a flask of water that everybody thinks is spirit || no bebe nada en las fiestas, y lleva un frasco de agua que todos creen que es aguardiente
has a rule of never speaking before the third cup, and breaks it when nobody is looking || tiene la norma de no hablar antes de la tercera copa, y la rompe cuando nadie mira
leads the dance every year and is secretly in pain from an old injury, and will not sit || abre el baile cada año y sufre en secreto por una vieja lesión, y no se sienta
brings the same dish to every feast and takes it home untouched, and has started to be asked why || lleva el mismo plato a cada banquete y se lo lleva intacto, y han empezado a preguntarle por qué
once sang so badly at a feast that the hall emptied, and has gone about veiled since || cantó una vez tan mal en un banquete que la sala se vació, y desde entonces va con el rostro cubierto
placed a wager that a certain act would fail and then helped the act to fail || apostó a que cierto número fracasaría y luego ayudó a que fracasara
plays a fiddle without strings in a corner, in secret, as a memory of a lost player || toca un violín sin cuerdas en un rincón, en secreto, como recuerdo de un músico perdido
once forgot the words of a vow at a wedding and made up a new one that has since become custom || olvidó una vez las palabras de un voto en una boda e inventó otro que desde entonces es costumbre
keeps a mask from a festival of long ago, and wears it in private as a penance || guarda una máscara de una fiesta de hace mucho y la lleva en privado como penitencia
wins at every game of chance that is held in the open, and loses at all that are held indoors || gana en todo juego de azar al aire libre, y pierde en todos los que se hacen bajo techo
gave a speech at a wake and has been repeating it to every host since, in case it is wanted again || dio un discurso en un velatorio y lo repite a cada anfitrión desde entonces, por si vuelve a hacer falta
tells a long joke every time the mood sours, and is hurt that nobody now laughs || cuenta un chiste largo cada vez que decae el ánimo, y le duele que ya nadie se ría
loves a certain dance of the south and has to hide the fact that {he|she} does not know the steps || adora cierta danza del sur y tiene que ocultar que no sabe los pasos
promised a story to the whole street at the next gathering and has not thought of one || prometió una historia a toda la calle para la próxima reunión y no se le ha ocurrido ninguna
keeps the prize cup of a contest long abandoned, and polishes it on the day of the contest || guarda la copa de premio de un concurso abandonado hace tiempo, y la pule el día del concurso
stood in for a sick performer and was a sensation, and has been afraid to perform ever since || sustituyó a un artista enfermo y fue un éxito, y desde entonces teme actuar
paid a jester to mock a rival at every feast, and the jester has started to mock the payer || pagó a un bufón para burlarse de un rival en cada fiesta, y el bufón ha empezado a burlarse de quien paga
goes to every wake in the area for the food, and weeps with real talent || va a todos los velatorios de la zona por la comida, y llora con verdadero talento
learned a trick to swallow a sword that is only a clever blade, and has never had the heart to explain || aprendió un truco para tragar una espada que es solo una hoja ingeniosa, y nunca ha tenido valor para explicarlo
# grief, loss and what is carried (these carry the words that keep their owner out of a love bond)
still sets a place at table for a friend who has died, and puts the dishes away before anyone calls || sigue poniendo un cubierto en la mesa para un amigo que ha muerto, y recoge los platos antes de que llegue nadie
has never gone back to the room where a friend has died, and pays a neighbour to keep it aired || nunca ha vuelto a la habitación donde ha muerto un amigo, y paga a una vecina para que la ventile
writes to a friend who has died, and leaves the letters on the tomb under a flat stone || escribe a un amigo que ha muerto, y deja las cartas sobre la tumba bajo una piedra plana
blames {himself|herself} for the death of a travelling companion, though the person has died of an old illness || se culpa de la muerte de un compañero de viaje, aunque la persona murió de una vieja enfermedad
wears the coat of a dead friend and has altered it so that nobody will recognise it || lleva el abrigo de un amigo muerto y lo ha arreglado para que nadie lo reconozca
tells nobody that the whistle {he|she} carries was made by somebody who has died || no dice a nadie que el silbato que lleva lo hizo alguien que ha muerto
keeps the tools of a mentor who has died in a sealed box, and cannot bring {himself|herself} to use them || guarda las herramientas de un maestro que ha muerto en una caja sellada, y no se decide a usarlas
visits the tomb of a rival who has died and talks to it, bitter that the quarrel was left unfinished || visita la tumba de un rival que ha muerto y le habla, {amargado|amargada} porque la disputa quedó sin terminar
cannot bear the sight of a certain flower since a friend has died, and has had the whole garden dug up || no soporta la vista de cierta flor desde que murió un amigo, y ha mandado arrancar el jardín entero
was the last to see a friend alive, and tells nobody what was said || fue {el último|la última} en ver con vida a un amigo, y no dice a nadie lo que se dijo
pays for a candle each year for a stranger who has died, because the stranger died alone, and tells nobody why || paga una vela cada año por un forastero que ha muerto, porque el forastero murió solo, y no dice a nadie por qué
tells nobody about the dream in which a dead friend gives advice, and follows it || no dice a nadie el sueño en que un amigo muerto da consejos, y los sigue
has been feeding the birds at the window of a person who has died, because that person did || da de comer a los pájaros en la ventana de una persona que ha muerto, porque esa persona lo hacía
never speaks the name of a person who has died, and flinches whenever somebody else does || nunca pronuncia el nombre de una persona que ha muerto, y se estremece cuando otro lo dice
keeps a lamp lit through the night for a person who has died, and says the oil is cheap || mantiene encendida toda la noche una lámpara por una persona que ha muerto, y dice que el aceite es barato
sold the house of a person who has died and has been pretending that it was a gift to the neighbours || vendió la casa de una persona que ha muerto y finge que fue un regalo para los vecinos
has been hiding an illness that took several in the house before, and tells nobody that the signs have begun || oculta una enfermedad que se llevó antes a varios de su casa, y no dice a nadie que han empezado los síntomas
keeps a last wish of a friend who has died, and has been avoiding the one place it names || guarda el último deseo de un amigo que ha muerto, y evita el único lugar que nombra
laughs at the same old stories that a dead friend used to tell, and tells them wrong on purpose || se ríe de las mismas viejas historias que contaba un amigo muerto, y las cuenta mal a propósito
has been told of an illness that will keep {him|her} from the road for good, and tells nobody || le han dicho que una enfermedad le impedirá viajar para siempre, y no se lo dice a nadie
# ambition, pride and reputation
dreams of leading the whole community and has been quietly counting who would follow || sueña con dirigir a toda la comunidad y cuenta en silencio quiénes {lo|la} seguirían
borrows a famous name in the next valley to impress, and has never been to the place || se apropia de un nombre famoso del valle vecino para impresionar, y nunca ha estado allí
claims to be a distant cousin of the great house, and has a long pedigree painted to prove it || dice ser {primo lejano|prima lejana} de la casa grande, y ha hecho pintar un árbol genealógico para demostrarlo
is writing the story of a life that is not {his|her} own, with the hero's name swapped for {his|her} own || escribe la historia de una vida que no es la suya, con el nombre del héroe cambiado por el propio
has forbidden the retelling of a story in which {he|she} comes out poorly || ha prohibido que se cuente una historia en la que queda mal
dislikes being in anyone's shadow and has been undermining a gifted junior for that reason || no soporta estar a la sombra de nadie y por eso mina en silencio a un subordinado dotado
has built a modest reputation on a single deed, and has not repeated it in twenty years || ha levantado una modesta fama sobre una sola hazaña, y no la ha repetido en veinte años
rehearses a modest refusal of an honour that has not been offered || ensaya un modesto rechazo de un honor que nadie ha ofrecido
has been exaggerating a link with a hero, and the hero's heirs have begun to hear of it || exagera un vínculo con un héroe, y los herederos del héroe han empezado a enterarse
keeps a notebook of other people's opinions of {him|her}, and answers each one in the dark || guarda una libreta con las opiniones ajenas sobre {él|ella}, y contesta a cada una en la oscuridad
wants to be remembered for a work that others did, and has been buying up the credit || quiere que {lo|la} recuerden por una obra que hicieron otros, y va comprando los méritos
has quietly arranged for a statue of a stranger to be raised, in the hope that {his|her} own will follow || ha dispuesto en silencio que se erija la estatua de un desconocido, con la esperanza de que luego se erija la suya
turned down a high position out of fear that the work would show {his|her} limits || rechazó un puesto elevado por miedo a que el trabajo mostrara sus límites
is a self-made person of great fame and has lied about every step of the way up || es {un hombre hecho a sí mismo|una mujer hecha a sí misma} de gran fama y ha mentido en cada paso del ascenso
takes the long way round the square, so as not to be seen with a humble relation || da un rodeo por la plaza para que no {lo|la} vean con un pariente humilde
picked a name for a newborn to honour a patron, who has not noticed and would be appalled || eligió el nombre de un recién nacido para honrar a un protector, que no se ha dado cuenta y se horrorizaría
cannot abide being outdone and has been learning a rival's craft by night || no soporta que {lo|la} superen y aprende de noche el oficio de un rival
pretends to have been a great traveller and keeps a lock of foreign hair as proof || presume de ser {un gran viajero|una gran viajera} y guarda un mechón de pelo extranjero como prueba
turned a small misfortune into a legend and now depends on the audience for it || convirtió una pequeña desgracia en leyenda y ahora depende del público para sostenerla
courts the favour of a historian in the hope of being mentioned || corteja el favor de un cronista con la esperanza de que {lo|la} mencione
has promised a gift to a great hall and has been putting it off for years || ha prometido un obsequio a un gran salón y lo aplaza desde hace años
will not accept help, and has been struggling to hide how much it is needed || no acepta ayuda, y se esfuerza por ocultar cuánto la necesita
once took a prize that was due to another and has since worked to deserve it, to the other's amusement || se llevó una vez un premio que correspondía a otro y desde entonces trabaja para merecerlo, para diversión del otro
spends a fortune on a tomb that looks very fine from the road and is hollow || gasta una fortuna en un panteón que de lejos luce muy bien y está hueco
refuses to let the portrait painter show a certain scar, and has grown to hate every portrait || no deja que el pintor muestre cierta cicatriz, y ha acabado odiando todos los retratos
has told everybody that a very old sword is an heirloom from {his|her} forebears and bought it in a stall || ha dicho a todos que una espada muy vieja es una reliquia ancestral, y la compró en un puesto
is rarely right and always certain, and has been wrecking the plans of others for years || casi nunca acierta y siempre está {seguro|segura}, y lleva años estropeando los planes ajenos
keeps a ledger of every slight and has given up trying to add them up || lleva un registro de cada desaire y ha renunciado a sumarlos
has been claiming to be the author of a song everybody sings, and the real author is a deaf old man || se hace pasar por {el autor|la autora} de una canción que todos cantan, y el verdadero autor es un anciano sordo
has been given a nickname by everybody on the street that is a little cruel, and has begun to answer to it || tiene un apodo puesto por toda la calle que es algo cruel, y ha empezado a responder a él
# oaths, promises and debts of honour
swore at a bedside to protect a stranger's loved ones and has been doing it from a distance ever since || juró junto a una cama proteger a los allegados de un desconocido y desde entonces lo hace desde lejos
is bound by an oath that nobody else remembers, and has been quietly honouring it at great cost || está {atado|atada} por un juramento que nadie más recuerda, y lo cumple en silencio a un coste muy alto
gave {his|her} word to a rival that a certain thing would never be said, and keeps it, though it would clear {his|her} name || dio su palabra a un rival de que cierta cosa nunca se diría, y la cumple, aunque limpiaría su nombre
promised to marry a friend's sweetheart if the friend did not return, and the friend has returned || prometió casarse con el amor de un amigo si el amigo no volvía, y el amigo ha vuelto
is sworn to deliver an object to a person who is not named, and carries it everywhere || ha jurado entregar un objeto a una persona sin nombre, y lo lleva a todas partes
owes a life-debt to a person who has since become an enemy, and cannot find a way to settle it || debe la vida a una persona que luego se ha vuelto enemiga, y no encuentra cómo saldar la deuda
swore never to set foot in a certain house again, and has to walk a long way round to avoid it || juró no volver a pisar cierta casa, y tiene que dar un largo rodeo para evitarla
made a promise to an old teacher to keep a craft alive and has taught it to nobody || hizo una promesa a un viejo maestro de mantener vivo un oficio y no lo ha enseñado a nadie
has promised to say a certain name aloud at a certain place every year, and the place is far away || ha prometido decir en voz alta cierto nombre en cierto lugar cada año, y el lugar queda lejos
swore not to speak of a debt and has been smiling through the humiliation ever since || juró no hablar de una deuda y desde entonces sonríe a través de la humillación
agreed to a duel that is to be fought at the next leap year, and has been practising since || aceptó un duelo que se librará en el próximo año bisiesto, y desde entonces se entrena
has been waiting seven years for a person to repay a loan, and has given up caring about the money || espera desde hace siete años que alguien devuelva un préstamo, y ya no le importa el dinero
promised to return a borrowed sword to its owner's people, and cannot find them || prometió devolver una espada prestada a la gente de su dueño, y no la encuentra
has given a friend a sealed jar, to be opened if {he|she} should die, and regrets it || dio a un amigo un tarro sellado, para abrirlo si muere, y se arrepiente
vowed to give up gambling after a loss, and plays only on days that do not count || hizo voto de dejar el juego tras una pérdida, y solo juega en días que no cuentan
broke a promise to a dying relative and tells nobody, but acts as though it were kept || incumplió una promesa hecha a un pariente moribundo y no se lo dice a nadie, pero obra como si la hubiera cumplido
took an oath of silence for a year, which ended months ago, and has not dared to break it || hizo un voto de silencio por un año, que terminó hace meses, y no se ha atrevido a romperlo
swore to protect a person from a certain danger and has been inventing dangers to justify it || juró proteger a una persona de cierto peligro y se inventa peligros para justificarlo
has promised a favour to a person who has not yet asked, and wonders every day what it will be || ha prometido un favor a una persona que aún no lo ha pedido, y se pregunta cada día cuál será
pledged to forgive a debt on the day of a certain wedding, and has been trying to prevent the wedding || se comprometió a perdonar una deuda el día de cierta boda, y trata de evitar la boda
promised to burn the letters of a friend unread, and has read every one || prometió quemar sin leer las cartas de un amigo, y las ha leído todas
swore never to reveal who paid for a monument, and the monument is now being credited to someone else || juró no revelar quién pagó un monumento, y ahora el monumento se atribuye a otro
refuses to sit with a certain guest, for an oath that dates back to before either was born || se niega a sentarse con cierto invitado, por un juramento anterior al nacimiento de ambos
gave a stranger a lucky token and swore it would bring good fortune, and has been dogged by guilt since the stranger fell || dio a un forastero un amuleto y juró que traería suerte, y la culpa {lo|la} persigue desde que el forastero cayó
sold a promise of protection to a trembling neighbour and has not the means to keep it || vendió una promesa de protección a un vecino aterrado y no tiene medios para cumplirla
has sworn on a stone to tell the truth in one hour of every year, and spends the rest in lies || ha jurado sobre una piedra decir la verdad una hora al año, y pasa el resto en mentiras
holds an unpaid debt of honour, owed to a person who has died, and pays it to the heirs in kind || mantiene una deuda de honor sin pagar con una persona que ha muerto, y la paga en especie a los herederos
# the household and the doors of a house
has a second front door, behind a woodpile, which visitors are never told about || tiene una segunda puerta tras una leñera, de la que nunca se informa a los visitantes
keeps a cellar full of furniture that belongs to no one, left behind by lodgers who never came back || guarda una bodega llena de muebles que no son de nadie, dejados por huéspedes que nunca volvieron
rents a spare room to a lodger who pays well and never leaves the room, and has stopped asking || alquila un cuarto libre a un huésped que paga bien y nunca sale de él, y ha dejado de preguntar
hears footsteps overhead every night in a house that has no upper floor || oye pasos arriba cada noche en una casa que no tiene piso alto
has been sleeping in the kitchen for a year, because of what lies in the bedroom wall || duerme en la cocina desde hace un año, por lo que hay en la pared del dormitorio
repaired the chimney with stones from a wall that was not {his|her} to dismantle || arregló la chimenea con piedras de un muro que no le correspondía desmontar
shares the house with a lodger who has not paid in a year and who knows too much || comparte la casa con un huésped que no paga desde hace un año y que sabe demasiado
bricked up a window one night and has never explained why, even to those of the house || tapió una ventana una noche y nunca ha explicado por qué, ni a los de la casa
keeps a cupboard of neatly folded clothes for a person who is no longer there || guarda un armario de ropa bien doblada para una persona que ya no está
invites no one into the cellar and says it has been flooded since the spring || no invita a nadie a la bodega y dice que está inundada desde la primavera
polishes the same silver spoon every evening, and cannot say whose it was || pule cada tarde la misma cuchara de plata y no sabe decir de quién fue
sleeps with a knife under the bolster and a prayer on the lips, and has never needed either || duerme con un cuchillo bajo la almohada y una plegaria en los labios, y nunca ha necesitado ninguno
installed a lock on the inside of the pantry door and eats there when no one is looking || puso un cerrojo por dentro de la puerta de la despensa y come allí cuando nadie mira
has a standing quarrel with the neighbour over a wall, and has been rebuilding it at night || mantiene una disputa con el vecino por un muro, y lo reconstruye de noche
cleans a room in the house every day that no one is allowed to enter || limpia cada día una habitación de la casa a la que nadie puede entrar
hears the house settle each night and has begun to answer the creaks in the old language || oye asentarse la casa cada noche y ha empezado a responder a los crujidos en la lengua antigua
pays a neighbour to say that the house has always been {his|her} own, when it was won at dice || paga a un vecino para que diga que la casa siempre fue suya, cuando se ganó a los dados
inherited a house with a locked door in the cellar, and sleeps badly since the knocking started || heredó una casa con una puerta cerrada en la bodega, y duerme mal desde que empezaron los golpes
has trained the dog never to bark at one particular visitor, and says that the dog is simply shy || ha enseñado al perro a no ladrar a cierto visitante, y dice que el perro es tímido
puts a coin under every doorstep on the first night of the year, and has done so for decades || pone una moneda bajo cada umbral la primera noche del año, y lo hace desde hace décadas
turned an old wardrobe into a hiding place, and a stranger has been using it for months || convirtió un viejo armario en escondite, y un forastero lo usa desde hace meses
lets the hearth fire go out on a certain night each year, and sits in the dark until dawn || deja que el fuego del hogar se apague cierta noche cada año, y se sienta a oscuras hasta el amanecer
rehangs the same picture every season in a different room, in search of something || cuelga cada temporada el mismo cuadro en otra habitación, en busca de algo
tied a red thread on the gate to keep out a bad luck that arrived anyway || ató un hilo rojo a la verja para ahuyentar una mala suerte que llegó de todos modos
has moved the bed three times because of dreams, and has kept the dreams to {himself|herself} || ha cambiado de sitio la cama tres veces por culpa de sueños, y se ha guardado los sueños para sí
keeps the front step scrubbed white to hide the mark of something that was spilled there || mantiene el umbral fregado hasta dejarlo blanco para ocultar la mancha de algo que se derramó allí
# hidden talents, skills and small lies
speaks three languages well and pretends to know one, so as to listen in on foreigners || habla tres lenguas con soltura y finge conocer una sola, para escuchar a los extranjeros
is a gifted forger of handwriting and has been asked, twice, to do what {he|she} will not || es {un falsificador|una falsificadora} de letras con talento, y le han pedido dos veces algo que no hará
can pick any lock on the street and has promised the others in the house never to do it again || sabe abrir cualquier cerradura de la calle y ha prometido a los de casa no volver a hacerlo
is a fine swordsman in secret, and trains each dawn in a cellar so that nobody will ask for a duel || es {un excelente espadachín|una excelente espadachina} en secreto, y entrena cada alba en una bodega para que nadie le pida un duelo
learned a mage's cantrip from a book left on a bench and has been afraid to try the second page || aprendió un truco de mago de un libro olvidado en un banco y no se ha atrevido a probar la segunda página
is a lightning-fast reckoner who adds up sums in the head and then pretends to use the fingers || es {un calculador rapidísimo|una calculadora rapidísima} que suma de cabeza y luego finge usar los dedos
has perfect pitch and cannot bear the sound of the local choir, and hides it with a smile || tiene oído perfecto y no soporta el sonido del coro local, y lo disimula con una sonrisa
makes the best cheese in the valley and sells it under another's name, to avoid the envy of neighbours || hace el mejor queso del valle y lo vende bajo el nombre de otro, para evitar la envidia de los vecinos
is a natural mimic and has been taking the voice of a neighbour at night, only to hear the replies || es {un imitador nato|una imitadora nata} y de noche toma la voz de un vecino, solo para oír las respuestas
knows the history of every house in the area and uses it only to have something to dread || sabe la historia de cada casa de la zona y solo la usa para tener algo que temer
can read the stars better than the almanac, and says that the almanac told {him|her} || lee las estrellas mejor que el almanaque, y dice que se lo contó el almanaque
is better with figures than the accountant and has been secretly correcting the books for years || se maneja con las cifras mejor que el contable y corrige en secreto los libros desde hace años
was taught three trades and kept up only the one that pays least, for love of it || le enseñaron tres oficios y solo mantuvo el que menos paga, por cariño
can tell lies so well that {he|she} does not remember which is the truth, and often asks a friend || miente tan bien que no recuerda cuál es la verdad, y a menudo se lo pregunta a un amigo
has the gift of making people confess, and uses it only on the guilty, or says so || tiene el don de hacer confesar a la gente, y solo lo usa con los culpables, o eso dice
is secretly a very good cook and lets a bad one take the credit for the feast || es en secreto {un muy buen cocinero|una muy buena cocinera} y deja que {un mal cocinero|una mala cocinera} se lleve el mérito del banquete
has the knack of getting out of any knot, and learned it in a place {he|she} will not name || tiene maña para salir de cualquier nudo, y la aprendió en un lugar que no quiere nombrar
can dowse for lost coins and has found a neighbour's, and has kept the knowledge to {himself|herself} || sabe localizar monedas perdidas con una varilla y ha encontrado las de un vecino, y se lo ha callado
is far stronger than {he|she} lets it be known, and hides it in case it becomes a burden || es mucho más fuerte de lo que deja ver, y lo oculta por si se convierte en una carga
whistles tunes that nobody has heard, and has begun to wonder who taught {him|her} || silba melodías que nadie ha oído, y ha empezado a preguntarse quién se las enseñó
is a first-rate bluffer at cards and fears that the same skill has been used in more serious matters || es {un farolero|una farolera} de primera en las cartas y teme haber usado la misma destreza en asuntos más graves
can climb any wall and has been seen on the roof of a house where {he|she} has no business || trepa por cualquier muro y han visto a alguien en el tejado de una casa donde no tenía nada que hacer
has a prodigious memory, and cannot forget a single insult || tiene una memoria prodigiosa, y no olvida ni un solo agravio
knows how to read a seal at a glance and has quietly refused to say what some of them mean || sabe leer un sello de un vistazo y se niega en silencio a decir qué significan algunos
once drew an exact copy of the coat of arms of a house that has never forgiven {him|her} || dibujó una vez un escudo de armas exacto de una casa que nunca {lo|la} ha perdonado
"""

RULER = """
# the rule of a community (the secrets of the one who leads)
has quietly signed a pledge of obedience to a distant power, to be used only if the community is threatened || ha firmado en secreto una promesa de obediencia a un poder lejano, para usarla solo si la comunidad se ve amenazada
keeps a locked chest of petitions that were never answered, and cannot bring {himself|herself} to burn them || guarda un cofre cerrado con peticiones que nunca se respondieron, y no se decide a quemarlas
took the office through a single vote that was cast dubiously, and knows who cast it || obtuvo el cargo por un solo voto emitido de manera dudosa, y sabe quién lo emitió
quietly thinks the neighbouring leader is the better ruler, and has been quietly copying the neighbour's laws || piensa en privado que el gobernante vecino es mejor, y copia en silencio sus leyes
has a secret way out of the hall and has used it to avoid three quarrels and one visit || tiene una salida secreta de la sala de gobierno y la ha usado para evitar tres disputas y una visita
cannot decide between two candidates and has promised the office to both || no se decide entre dos candidatos y ha prometido el cargo a los dos
pays a spy in a rival community and has been feeding that spy false news on purpose || paga a un espía de una comunidad rival y le da noticias falsas a propósito
has been hiding the findings of an inspection that would have shut down a favourite scheme || oculta las conclusiones de una inspección que habría paralizado un proyecto favorito
once ordered a punishment that was later found to be wrong, and has quietly paid the victim ever since || ordenó una vez un castigo que luego resultó injusto, y desde entonces paga en silencio a la víctima
conceals that the great event of last year was a failure, by paying the witnesses to speak of a triumph || oculta que el gran suceso del año pasado fue un fracaso, pagando a los testigos para que hablen de un triunfo
dreads the day a certain old rival returns, because that rival knows how the office was really won || teme el día en que regrese cierto viejo rival, porque ese rival sabe cómo se ganó de verdad el cargo
has been using the common treasury to pay a private debt, and has marked every coin to put it back || usa el tesoro común para pagar una deuda privada, y ha marcado cada moneda para devolverla
rewards friends with offices that they cannot fill, and covers their mistakes at night || premia a los amigos con cargos que no saben desempeñar, y encubre sus errores de noche
made a promise to an adviser with a deadly illness, a promise so heavy that the successor has not been told || hizo a un consejero con una enfermedad mortal una promesa tan pesada que no se la ha contado al sucesor
has a second household in a neighbouring community and has been paying for it from the common purse || tiene una segunda casa en una comunidad vecina y la paga con la bolsa común
is wanted for a small crime elsewhere and has never been recognised, thanks to the heavy robes of office || {lo|la} buscan por un delito menor en otro lugar y nunca {lo|la} han reconocido, gracias a las pesadas vestiduras del cargo
signed a decree in haste that ruined a whole street, and has had no courage to repeal it || firmó un decreto con prisa que arruinó a toda una calle, y no ha tenido valor para derogarlo
believes the community would be better off without {him|her}, and has been training a replacement || cree que la comunidad estaría mejor sin {él|ella}, y ha estado formando a un sustituto
is afraid of a particular advisor and hides it by agreeing with everything {he|she} says || teme a un consejero y lo disimula dándole la razón en todo
ignores a standing order of the elders because it was made by somebody who is now an enemy || ignora una orden permanente de los ancianos porque la dictó alguien que ahora es enemigo
has thrown a rival's allies off the committees by moving the meetings to hours that suit only {himself|herself} || ha apartado de los comités a los aliados de un rival cambiando las reuniones a horas que solo le convienen
lets a favoured merchant ignore the tolls in return for a share, and has told nobody || deja a un mercader favorito eludir los peajes a cambio de una parte, y no se lo ha dicho a nadie
keeps a book of the debts that others owe the community and has quietly written many of them off || guarda un libro de lo que otros deben a la comunidad y ha anulado en silencio muchas de esas deudas
visits the poorest quarter in the guise of a pedlar to hear what is truly said || visita en la sombra el barrio más pobre con atuendo de buhonero para oír lo que de verdad se dice
has promised to step down at a certain festival and is hoping that everybody has forgotten || prometió dejar el cargo en cierta fiesta y espera que todos lo hayan olvidado
once pardoned a notorious offender in secret and has been receiving gifts from the offender's friends || indultó una vez a un delincuente famoso en secreto y recibe regalos de los amigos del indultado
holds a private grudge against the neighbouring community and has been letting the border roads decay || guarda un rencor privado a la comunidad vecina y deja que se deterioren los caminos de la frontera
has been tested by an outsider who offered a bribe, and reported neither the offer nor the offender || fue {puesto|puesta} a prueba por un forastero que ofreció un soborno, y no denunció ni la oferta ni al autor
inherited a debt of honour to a dynasty, and is repaying it with the power of the post || heredó una deuda de honor con una dinastía, y la paga con el poder del cargo
secretly asks the advice of a hermit who does not know that a ruler is listening || pide en secreto consejo a un ermitaño que no sabe que quien lo escucha gobierna
lacks the courage to refuse anyone to {his|her} face, and so says yes to things that cannot be done || le falta valor para negarse a nadie en la cara, y así dice que sí a cosas imposibles
"""

GUARD = """
# the watch, the law and the keys
sleeps through the watch on certain nights and has arranged for a friend to ring the hour in {his|her} place || duerme durante la ronda ciertas noches y ha dispuesto que un amigo toque la hora en su lugar
once locked up the wrong person and has kept the right one's name out of the record, out of shame || encerró una vez a la persona equivocada y ha mantenido fuera del registro el nombre de la acertada, por vergüenza
knows which of the officers sells the password of the night, and has not yet decided whether to buy it || sabe cuál de los oficiales vende la contraseña de la noche, y aún no ha decidido si comprarla
pockets the fines of small offenders and writes them down as warnings || se queda las multas de los infractores menores y las anota como advertencias
has lost the keys of the old cells and has been picking the locks each time to look as if nothing has happened || ha perdido las llaves de las celdas viejas y fuerza las cerraduras cada vez para que no parezca que pasa nada
has an old friend in the cells and has told the watch that the man is a stranger || tiene a un viejo amigo en las celdas y ha dicho a la guardia que es un desconocido
walks the round a different way each night, so that a certain person will not be met || hace la ronda por un camino distinto cada noche, para no tropezarse con cierta persona
once took the word of a notorious liar against an honest witness, and the honest one is still in disgrace || tomó una vez la palabra de un mentiroso notorio contra un testigo honrado, y el honrado sigue en desgracia
sells advice to criminals about the habits of the watch || vende a los delincuentes consejos sobre las costumbres de la guardia
has been blackmailed by a thief who saw something at the gate, and pays in unlocked doors || es {chantajeado|chantajeada} por un ladrón que vio algo en la puerta, y paga con puertas sin cerrar
has taken a bribe to look the other way for one night a year, on a night that falls soon || ha aceptado un soborno para mirar a otro lado una noche al año, y esa noche se acerca
has reported a crime that did not happen to cover for an absence from the post || denunció un delito que no ocurrió para justificar una ausencia del puesto
has sworn to protect a witness and has since lost track of the person entirely || juró proteger a un testigo y desde entonces ha perdido la pista de esa persona
borrows a weapon from the armoury every full moon and returns it clean, and will not say why || toma prestada un arma de la armería cada luna llena y la devuelve limpia, y no dice por qué
once let a drunken noble go free and received a favour that has hung over {him|her} ever since || soltó una vez a un noble borracho y recibió un favor que desde entonces pende sobre {él|ella}
dreads being sent to a certain post, where somebody {he|she} arrested years ago is now in command || teme que {lo|la} destinen a cierto puesto, donde manda ahora alguien a quien detuvo hace años
reads the sentences of the court twice, in case they were meant to be different, and has once been right || lee dos veces las sentencias del tribunal, por si se pensaron distintas, y una vez acertó
has an informant among the beggars and pays in bread, and the informant is lying for the bread || tiene un informante entre los mendigos al que paga con pan, y el informante miente por el pan
once planted evidence on a man who was guilty, and has never planted any since, nor forgiven {himself|herself} || plantó una vez pruebas contra un hombre culpable, y no ha vuelto a hacerlo ni se lo ha perdonado
carries the key to an old tunnel and has been using it to visit a prisoner || lleva la llave de un viejo túnel y la usa para visitar a un preso
is secretly afraid of the dark corridors of the lockup and has been avoiding the night shift || teme en secreto los corredores oscuros del calabozo y evita el turno de noche
knows that a certain official's seal has been forged, and has been waiting to be asked || sabe que el sello de cierto funcionario se ha falsificado, y espera que se lo pregunten
takes fines in the name of an official who does not exist and passes the money to a hidden friend || cobra multas en nombre de un funcionario que no existe y pasa el dinero a un amigo escondido
once followed a suspect for a month, and fell into the suspect's way of life, and has never been the same || siguió una vez a un sospechoso durante un mes, y cayó en su modo de vida, y nunca ha vuelto a ser {el mismo|la misma}
has hidden the belongings of a missing person in the guardroom and cannot bring {himself|herself} to hand them in || guarda en la sala de guardia las pertenencias de una persona desaparecida y no se decide a entregarlas
leaves a window of the watch house open for a person who comes at night for warmth, and says it is a draught || deja abierta una ventana del puesto para una persona que viene de noche a calentarse, y dice que es una corriente
is on the payroll of two houses at once, and dares not wear the badge of either || cobra de dos casas a la vez y no se atreve a llevar la insignia de ninguna
has quietly dropped a charge against a friend, and swapped the file for a fresh one || ha retirado en silencio un cargo contra un amigo, y ha cambiado el expediente por otro limpio
has promised a thief with a deadly illness to look after the thief's dog, and has been giving it the guardroom scraps || ha prometido a un ladrón con una enfermedad mortal cuidar de su perro, y le da las sobras de la sala de guardia
lets a lover in through the gate each night on the pretext of a regular patrol || deja entrar a un amante por la puerta cada noche con el pretexto de una ronda
has the evidence that would free a convict, and has been waiting for the right moment to bring it out || tiene la prueba que libraría a un condenado, y espera el momento oportuno para presentarla
"""

PRIEST = """
# the shrine, the rite and the flock
has kept a vigil every night for a year and has begun to fall asleep during it, and tells nobody || vela cada noche desde hace un año y ha empezado a dormirse durante la vigilia, y no se lo dice a nadie
once changed the words of a blessing by mistake and nothing bad happened, and doubts the whole rite since || cambió una vez las palabras de una bendición por error y no pasó nada malo, y desde entonces duda de todo el rito
hears the confessions of others and cannot stop repeating the best ones to the cat || oye las confesiones ajenas y no puede dejar de contar las mejores al gato
has hidden a heretical book behind the altar and reads it by candlelight || tiene un libro herético tras el altar y lo lee a la luz de una vela
once performed a rite for a person who did not belong to the faith, in secret, and has been blessed with dreams since || celebró una vez un rito en secreto para una persona que no era de la fe, y desde entonces tiene sueños
is paid by a patron to keep a certain prayer going, and keeps it going only on days when that patron is watching || cobra de un mecenas para mantener cierta plegaria, y solo la mantiene los días en que ese mecenas mira
sold a relic that was a fake and then discovered that the buyer was a believer, and has been paying the buyer back in prayers || vendió una reliquia falsa y descubrió después que el comprador era creyente, y se lo compensa con plegarias
has not told the faithful that the shrine's sacred spring has dried and is being fed from the common well || no ha dicho a los fieles que la fuente sagrada del santuario se secó y se rellena del pozo común
brings gifts to the faithful and then takes them back as offerings, to be given again || lleva regalos a los fieles y luego los recoge como ofrendas, para volver a darlos
has been mistaken for a holy person and has not corrected the error, because the awe is good for the shrine || {lo|la} han tomado por una persona santa y no ha corregido el error, porque el asombro conviene al santuario
believes the old gods are listening and the new ones are not, and prays to the first at dawn || cree que los viejos dioses escuchan y los nuevos no, y reza a los primeros al alba
has never actually experienced a vision, and has described them from a book || nunca ha tenido una visión de verdad, y las ha descrito copiándolas de un libro
has a sacred oath that prevents {him|her} from speaking about a crime that was confessed || tiene un juramento sagrado que le impide hablar de un crimen que se confesó
is stirring up a quarrel between two congregations, so that both will need {him|her} || fomenta una disputa entre dos congregaciones, para que las dos {lo|la} necesiten
keeps a hidden store of the offerings in case a lean year comes, and nobody knows that it is there || guarda una reserva escondida de las ofrendas por si llega un año flaco, y nadie sabe que existe
bribes a bell-ringer to ring at the wrong hour so as to cut short a sermon that is going badly || soborna a un campanero para que toque a destiempo y cortar un sermón que va mal
has a friend of another faith, and visits, hooded, on the feasts of that faith || tiene un amigo de otra fe, y lo visita {encapuchado|encapuchada} en las fiestas de esa fe
once sheltered a hunted man in the sanctuary and then gave the man up, and cannot forget the look that followed || dio asilo una vez a un perseguido en el santuario y luego lo entregó, y no olvida la mirada que lo siguió
is deeply afraid of the dark in the sanctuary at night and has a lamp lit by a servant who is bound to silence || teme profundamente la oscuridad del santuario por la noche y una criada, obligada a callar, le deja una lámpara encendida
pays a bard to make up a miracle in a song, and has begun to believe it || paga a un bardo para que invente un milagro en una canción, y ha empezado a creerlo
has been giving false comfort to the sick to keep them quiet, and has begun to doubt that it is false || da falso consuelo a los enfermos para que callen, y ha empezado a dudar de que sea falso
keeps a second set of holy robes for private feasts, which do not suit the order || guarda un segundo juego de vestiduras sagradas para fiestas privadas, que no corresponde a la orden
cannot remember the end of a certain prayer and has been mumbling to cover it || no recuerda el final de cierta plegaria y la murmura para disimularlo
has accepted a gift from a person who stole it, and has not said where it came from || aceptó un regalo de una persona que lo había robado, y no ha dicho de dónde vino
was promised a promotion by a patron for a favour that has not yet been asked || le prometió un ascenso un protector a cambio de un favor que aún no le han pedido
maintains that the stars forbid certain marriages, and has arranged the stars to suit a friend || sostiene que los astros prohíben ciertas bodas, y ha arreglado los astros para favorecer a un amigo
calls a feast day on the wrong date and has been hiding the mistake by moving the calendar || fijó una fiesta en la fecha equivocada y disimula el error cambiando el calendario
once told a lie in a sermon to stop a feud, and the lie has grown beyond its use || contó una mentira en un sermón para detener una enemistad, y la mentira ha crecido más allá de su utilidad
shares the shrine with an outcast that nobody else will see and says that the person is {his|her} cousin || comparte el santuario con un marginado al que nadie quiere ver y dice que es su primo
leaves the offering box unlocked on purpose, to see which of the faithful take from it || deja sin cerrar la caja de las ofrendas a propósito, para ver cuáles de los fieles toman de ella
"""

TRADER = """
# the stall, the scale and the shipment
ships a cargo of spoiled grain under the label of the best flour, and the first buyers have not yet complained || envía un cargamento de grano echado a perder con la etiqueta de la mejor harina, y los primeros compradores aún no se han quejado
has underpaid a supplier for so long that the supplier thinks it is the way of things || paga a un proveedor por debajo de lo debido, y desde hace tanto que este cree que así son las cosas
sells goods that were looted from a wreck and says they came from a shipment held up by bad weather || vende mercancías saqueadas de un naufragio y dice que son de un envío retrasado por el mal tiempo
puts the worst fruit at the bottom of every basket and the best on top, and has done for twenty years || pone la peor fruta al fondo de cada cesta y la mejor encima, y lo hace desde hace veinte años
has a regular customer who pays in goods that fell off somebody else's cart || tiene un cliente habitual que paga en géneros caídos del carro de otro
keeps a stock of weapons in the back room for whichever side asks first || guarda un surtido de armas en la trastienda para el bando que las pida primero
once sold the same warehouse to two buyers in two days and has left both with a claim on the other || vendió una vez el mismo almacén a dos compradores en dos días y ha dejado a ambos con un reclamo contra el otro
makes a point of being seen to give to the poor and quietly raises the prices the same week || cuida de que {lo|la} vean dar a los pobres y sube los precios discretamente la misma semana
has bribed an inspector to condemn a rival's goods, and the inspector is now asking for more || sobornó a un inspector para que condenara las mercancías de un rival, y el inspector ya pide más
has been smuggling spices past the toll under a cart of straw, and fears the toll-keeper's new dog || pasa especias de contrabando bajo un carro de paja, y teme al nuevo perro del guarda del peaje
sells a trusted brand of salt that is mostly sand, and keeps the real maker in poverty || vende una marca de sal de confianza que es en gran parte arena, y mantiene en la pobreza al verdadero fabricante
has been quietly buying the debts of a failing rival, with the aim of ruining the rival with a single call || compra en silencio las deudas de un rival en apuros, con el fin de arruinarlo de un solo reclamo
has bought up the debts of a neighbour and will let them stand while the neighbour stays loyal || ha comprado las deudas de un vecino y las dejará mientras el vecino siga siéndole leal
bribes the weighmaster at the quay and is bribed in turn by the weighmaster's rival || soborna al encargado de la báscula del muelle y a su vez {lo|la} soborna el rival de este
has given a false account of a lost shipment to the investors and has hidden the true cargo || ha dado a los inversores una cuenta falsa de un envío perdido y ha escondido la carga verdadera
keeps a locked room of goods that cannot be sold openly, and the key is on a chain round {his|her} neck || guarda una sala cerrada de mercancías que no pueden venderse abiertamente, y la llave cuelga de una cadena que lleva al cuello
has an exclusive contract with a supplier who is secretly the owner of a rival firm || tiene un contrato en exclusiva con un proveedor que es en secreto el dueño de una firma rival
has made a bargain with a bandit chief: safe passage for a share of the profits || ha hecho un trato con un jefe bandolero: paso seguro a cambio de una parte de los beneficios
trades in objects once owned by somebody who has died, and has cleaned each one carefully || comercia con objetos que fueron de alguien que ha muerto, y ha limpiado cada uno con cuidado
sells to the army and to its enemy and has kept careful records of both || vende al ejército y a su enemigo y ha llevado un registro cuidadoso de ambos
has underestimated a cargo on purpose to save on a tax, and the cargo is still at the bottom of the river || ha declarado de menos un cargamento para ahorrar un impuesto, y el cargamento sigue en el fondo del río
runs a false auction in which the highest bidder is always a friend || organiza una subasta falsa en la que el mejor postor es siempre un amigo
rented out the same stall to two vendors, and takes a bit of both || alquiló el mismo puesto a dos vendedores, y cobra un poco a los dos
passes off pebbles dyed blue as gems at a fair a long way from home || hace pasar guijarros teñidos de azul por gemas en una feria muy lejos de casa
buys cheap from desperate sellers who do not realise that the buyer has a standing order for ten times the price || compra barato a vendedores desesperados que no saben que el comprador tiene un encargo fijo a diez veces el precio
once ruined a partner with a clause that the partner did not understand, and sent the partner a gift for the festival || arruinó una vez a un socio con una cláusula que este no entendió, y le envió un regalo por la fiesta
claims to have a monopoly that was never granted, and the offended parties have not yet sued || afirma tener un monopolio que nunca se concedió, y los perjudicados aún no han presentado demanda
hides the goods of an outlaw in a warehouse and has been paid in advance || esconde en un almacén los bienes de un proscrito y ha cobrado por adelantado
owes {his|her} first stock to a theft that nobody has ever linked to {him|her} || debe su primer género a un robo que nadie ha relacionado con {él|ella}
has been marking up the cost of freight to customers while a carter secretly gives a rebate || recarga a los clientes el coste del transporte mientras un carretero le hace en secreto un descuento
changes the labels of rotten wine and sells it in another valley, a month's ride away || cambia las etiquetas de un vino picado y lo vende en otro valle, a un mes a caballo
"""

HEALER = """
# the sickroom, the herbs and the bedside
has a patient whom {he|she} has kept sick for years, because the patient's sponsor pays well to keep the patient comfortable || tiene un paciente al que mantiene enfermo desde hace años, porque el patrocinador del paciente paga bien para que esté cómodo
mixes a harmless draught for a person who believes it is a powerful one, and has seen the person recover || prepara una pócima inofensiva para una persona que cree que es potente, y la ha visto sanar
has the notes of a banned physician and uses them, with the pages renumbered || tiene los apuntes de un médico proscrito y los usa, con las páginas renumeradas
gave a patient the wrong herb after misreading a label, and the patient recovered, which has been a heavier burden than any failure || dio una hierba equivocada a un paciente tras leer mal una etiqueta, y el paciente se recuperó, lo que ha sido una carga más pesada que cualquier fracaso
is learning to treat an illness from a stranger's journal, with the stranger as the patient || aprende a tratar una enfermedad de un diario ajeno, con el forastero como paciente
once cured a person of rank by luck and has since been called upon for every sniffle of the household || curó una vez a una persona de rango por suerte y desde entonces la casa le llama por cada resfriado
has quietly stopped treating a certain house, whose people owe more than they can ever pay || ha dejado de atender en silencio a cierta casa, cuya gente debe más de lo que podrá pagar
keeps a cure for a rare illness secret, and has refused to sell it even to a person in dire need || guarda en secreto la cura de una rara enfermedad, y se ha negado a venderla incluso a quien la necesitaba con urgencia
sets bones badly on purpose for a rival's patients, and then offers to correct them for a fee || arma mal los huesos de los pacientes de un rival, y luego se ofrece a corregirlos por una tarifa
dares not enter a certain house, where a patient was lost and the people there still blame {him|her} || no se atreve a entrar en cierta casa, donde se perdió un paciente y aún {lo|la} culpan
has an illness of the hands that makes the work harder each year, and teaches an apprentice in haste || tiene una enfermedad de las manos que hace el trabajo más difícil cada año, y enseña con prisa a un aprendiz
has been testing new remedies on the poorest patients, who do not know it || prueba remedios nuevos con los pacientes más pobres, que no lo saben
treats a notorious outlaw by night and has told nobody who the patient was || trata de noche a un proscrito famoso y no ha dicho a nadie quién era el paciente
sells a charm against sickness that contains only dried flowers, and has done well from it || vende un amuleto contra la enfermedad que solo lleva flores secas, y le ha ido bien
has used a patient's secret as leverage, though it was never meant to be spoken || ha usado el secreto de un paciente como palanca, aunque nunca debía decirse
has hidden an old mistake behind a false diagnosis, and the diagnosis is now in the records of another healer || ha escondido un viejo error tras un diagnóstico falso, y el diagnóstico está ahora en las notas de otro curandero
has brewed a draught that makes people sleep for three days and has been using it to ease troubles, not cure them || ha preparado una pócima que hace dormir tres días y la usa para aliviar penas, no para curar
cannot tell the difference between two herbs and has been guessing for years, with some luck || no distingue dos hierbas entre sí y lleva años adivinando, con cierta suerte
was once asked for a draught that was not meant to heal and gave it, and has never been sure it was right || le pidieron una vez una pócima que no era para curar y la dio, y nunca ha estado {seguro|segura} de que fuera lo correcto
has been quietly cheating a wealthy patient with a long illness, who thinks the care is free || engaña en silencio a un paciente rico con una larga enfermedad, que cree que los cuidados son gratis
refuses to treat a certain person for an old wrong and has said to the house that nobody is available || se niega a tratar a cierta persona por un viejo agravio y ha dicho en su casa que no hay nadie disponible
makes house calls to a person who is not ill but is afraid of the end, and charges nothing || visita a domicilio a una persona que no está enferma pero teme el final, y no cobra nada
has a store of strong sleeping draughts that has been shrinking, and is not sure who has been taking them || tiene una reserva de somníferos fuertes que va menguando, y no sabe quién los toma
assisted at a birth in secret for a person who could not be seen to have one, and has kept the secret ever since || asistió en secreto un parto de una persona que no podía permitir que se supiera, y ha guardado el secreto desde entonces
believes that the cure of a certain illness is in a place that is forbidden, and has been going there at night || cree que la cura de cierta enfermedad está en un lugar prohibido, y va allí de noche
has put an end to a long illness with a mercy that the neighbours would not forgive, and has told nobody || puso fin a una larga enfermedad con una compasión que los vecinos no perdonarían, y no se lo ha dicho a nadie
has declared a house clean of a sickness that has not left it, so as to save its people from being shunned || ha declarado limpia de enfermedad una casa que no lo está, para que su gente no sea evitada
has given away every herb in the cupboard and has been collecting them again, one by one, from the fields || regaló todas las hierbas de la alacena y las va recogiendo de nuevo, una a una, en los campos
once refused payment from a person of power and was thereafter refused payment by everybody else || rechazó una vez el pago de una persona poderosa, y desde entonces todos los demás le niegan el pago
takes the credit for the recovery of patients whose own strength healed them || se atribuye la curación de pacientes a los que sanó su propia fuerza
"""

SOLDIER = """
# the camp, the march and the old wars
has a scar from a wound that was taken running away, and tells it as a charge || tiene una cicatriz de una herida recibida huyendo, y la cuenta como una carga
deserted once, was found, and was pardoned on a technicality that the officers have since regretted || desertó una vez, {lo|la} encontraron, y {lo|la} indultaron por un tecnicismo del que luego se arrepintieron los oficiales
carries a letter from a fallen comrade to the people who wait for it, and has never found the courage to deliver it || lleva una carta de un compañero caído para quienes la esperan, y nunca ha encontrado valor para entregarla
dozed on guard once and the camp was raided, and has never said who was truly on duty || se adormeció de guardia una vez y asaltaron el campamento, y nunca ha dicho quién estaba de verdad de turno
sells the broken weapons of the company as scrap and keeps the money in a boot || vende como chatarra las armas rotas de la compañía y guarda el dinero en una bota
keeps the helmet of an enemy who has died and has not told that man's people where it is || guarda el yelmo de un enemigo que ha muerto y no ha dicho a la gente de ese hombre dónde está
has been teaching a deserter's apprentice to fight and fears being asked about the lad's past || enseña a luchar al aprendiz de un desertor y teme que le pregunten por el pasado del muchacho
once refused an order to burn a farm and has been secretly sending the farmers help since || se negó una vez a una orden de quemar una granja y desde entonces envía ayuda en secreto a los granjeros
claims to have served under a famous general and has never been closer than a day's march || presume de haber servido a las órdenes de un general famoso y nunca estuvo a menos de una jornada
has lost the courage to draw a blade and has been avoiding a challenge from an old friend || ha perdido el valor para desenvainar y evita el desafío de un viejo amigo
once ran a message through the lines and was reported lost, and has never claimed the credit || cruzó una vez las líneas con un mensaje y {lo|la} dieron por perdido, y nunca ha reclamado el mérito
has stolen a fine saddle from the quartermaster and has been riding bareback in public ever since || robó una buena silla de montar al intendente y desde entonces monta a pelo en público
served on both sides of one war, in two different years, and keeps both scars || sirvió en los dos bandos de una misma guerra, en dos años distintos, y conserva las dos cicatrices
was ordered to guard a prisoner who turned out to be a friend, and let the friend go || le ordenaron vigilar a un preso que resultó ser un amigo, y lo dejó marchar
has been drawing the pay of a comrade who has died and sending it to those the comrade left behind || cobra la paga de un compañero que ha muerto y se la envía a los que dejó atrás
dreams of a battle that has not happened yet and wakes with the wounds of the dream on the skin || sueña con una batalla que aún no ha ocurrido y despierta con las heridas del sueño en la piel
has taken a vow never to kill again and has been fighting with the flat of the blade ever since || hizo voto de no volver a matar y desde entonces lucha con el plano de la hoja
has hidden a payroll chest that was lost in a retreat and has been spending it a coin at a time || escondió un cofre de paga que se perdió en una retirada y lo gasta moneda a moneda
was given up on in a field and walked home alone, and has told nobody how long it took || lo dieron por perdido en un campo y volvió a pie, {solo|sola}, y no ha dicho a nadie cuánto tardó
trains in secret a person who is forbidden to bear arms, and swears the person is only a servant || adiestra en secreto a una persona a la que se prohíbe llevar armas, y jura que solo es un criado
has a feud with a former officer who is now a respected figure, and the feud is unknown to all but two || mantiene una enemistad con un antiguo oficial que ahora es una figura respetada, y solo dos personas lo saben
broke ranks once to save a stranger and was flogged for it, and would do it again || rompió filas una vez para salvar a un forastero y {lo|la} azotaron por ello, y volvería a hacerlo
sold the battle plan of a campaign to a foreign agent, and watched it fail as promised || vendió el plan de una campaña a un agente extranjero, y lo vio fracasar como se había prometido
has kept a standing wager with a comrade on which of them will outlive the other, and has begun to lose || mantiene una apuesta con un camarada sobre cuál de los dos sobrevivirá al otro, y empieza a perder
is honoured every year for a deed that was in fact done by the one who stood beside {him|her}, who has died unthanked || es {homenajeado|homenajeada} cada año por una hazaña que en realidad hizo quien estaba a su lado, que ha muerto sin gracias
keeps in a pocket a lucky stone taken from a captured standard, and fears that it is not lucky || lleva en el bolsillo una piedra de la suerte tomada a un estandarte capturado, y teme que no dé suerte
never uses the sword {he|she} has carried for twenty years, which was borrowed and never returned || nunca usa la espada que lleva desde hace veinte años, que le prestaron y nunca devolvió
has found a body on the march and buried it where nobody will look, and told nobody why || halló un cuerpo en la marcha y lo enterró donde nadie mire, y no ha dicho a nadie por qué
has promised to keep an old comrade's secret and has begun to wonder who is owed the truth || prometió guardar el secreto de un viejo camarada y ha empezado a preguntarse a quién se debe la verdad
leads the marching songs, many of them written by a comrade who has died, and takes the credit || dirige los cantos de marcha, muchos escritos por un camarada que ha muerto, y se lleva el mérito
once let an enemy scout go because the scout was carrying a carved toy for somebody at home || dejó ir una vez a un explorador enemigo porque llevaba un juguete tallado para alguien en casa
"""
