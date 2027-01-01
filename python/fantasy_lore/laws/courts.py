"""Who judges, how crimes are punished and how it really works: original pieces.

The formats are those of ``laws.pieces``. ``COURTS`` and ``EXTRA_COURTS`` and ``EVIDENCE`` and the
practice lines are ``conditions || English || Spanish``. ``CRIMES`` is ``severity tags
conditions || English || Spanish`` and ``PUNISHMENTS`` is ``severities conditions || English ||
Spanish`` (the ``{fine}`` mark is the money; ``crime:x`` asks for a crime with the tag ``x``). The
marks are ``{town}``, ``{fac}``, ``{judge}`` and ``{feast}``, with the Spanish ``{de_town}``,
``{de_fac}`` and ``{a_fac}``.
"""

from __future__ import annotations

# Who judges, where and when
COURTS = """
crown|lord|republic|council urban !anarchy !theocracy || A salaried magistrate sits in the hall by the market two mornings a week. || Un magistrado a sueldo se sienta dos mañanas por semana en la sala junto al mercado.
crown !anarchy !leaderless !theocracy || A judge named by the crown hears cases in the gatehouse when the roads let one get through. || Un juez nombrado por la corona oye las causas en la casa de la puerta cuando los caminos le dejan llegar.
crown urban !anarchy !theocracy || The crown's court sits at dawn on the first day of each month, and latecomers wait a month. || El tribunal real se reúne al alba el primer día de cada mes, y quien llega tarde espera un mes.
lord !anarchy !theocracy || The lord's steward judges at the great table of the manor, with the accused standing. || El mayordomo del señor juzga en la gran mesa de la casa solariega, con el acusado en pie.
lord !anarchy !theocracy || The head of the ruling house hears every case in person, between breakfast and the noon bell. || La cabeza de la casa que gobierna oye en persona cada causa, entre el desayuno y las campanadas del mediodía.
lord rural !anarchy !theocracy || Judgement is given under the old tree by whoever holds the elder's staff. || El juicio se dicta bajo el árbol viejo por quien tenga en la mano el bastón del anciano.
council !anarchy !theocracy || Three members of the council, drawn by lot, judge in the meeting room after the evening meal. || Tres miembros del consejo, sacados a suertes, juzgan en la sala de reuniones después de la cena.
council|leaderless rural !anarchy !theocracy || A council of the oldest householders meets at the threshing floor when there is something to settle. || Un consejo de los vecinos de más edad se junta en la era cuando hay algo que resolver.
council !anarchy !theocracy || The whole council sits on anything worse than a broken window, and talks until it agrees. || El consejo entero juzga todo lo que pase de una ventana rota, y habla hasta ponerse de acuerdo.
republic !anarchy !theocracy || An elected judge serves one year in the public hall and may not be chosen twice running. || Un juez electo sirve un año en la sala pública y no puede repetir dos seguidos.
republic !anarchy !theocracy || A jury of twelve neighbours, drawn from the tax rolls, decides guilt; a clerk fixes the penalty. || Un jurado de doce vecinos, sacados del padrón, decide la culpa; un escribano fija la pena.
republic|council urban !anarchy !theocracy || The benches of the public hall fill on market days, when the court sits with the doors open. || Los días de mercado, cuando el tribunal juzga a puertas abiertas, los bancos de la sala pública se llenan.
theocracy || Temple judges in grey sit on the temple steps after the morning rite. || Unos jueces del templo vestidos de gris se sientan en sus escaleras tras el rito de la mañana.
theocracy || The high clergy judge in the cloister, and a sentence is read out as a lesson. || El alto clero juzga en el claustro, y la sentencia se lee como una lección.
temple|theocracy !anarchy !crown !republic !council !lord !military !city !capital || The eldest of the temple hears disputes in a side chapel, and most people accept the answer. || Quien preside el templo oye las disputas en una capilla lateral, y casi todo el mundo acepta la respuesta.
military|fort !anarchy || The commander judges at the foot of the keep at evening muster, briefly and without appeal. || El comandante juzga al pie de la torre en el pase de lista de la tarde, sin rodeos ni apelación.
military|fort !anarchy || A court of two officers and one sergeant sits in the guardroom, civilians and soldiers alike. || Un tribunal de dos oficiales y un sargento juzga en el cuerpo de guardia a soldados y vecinos por igual.
merchant !anarchy || The richest trader of the place judges at the counting table, and fines go into a common chest. || El mercader más rico del lugar juzga sobre la mesa de cuentas, y las multas van a un arca común.
merchant|trade|post !anarchy || A panel of three traders rules on quarrels between sunset and closing time. || Un tribunal de tres comerciantes resuelve las riñas entre la puesta de sol y el cierre.
underworld || A man everyone calls the arbiter hears cases in the back room of a tavern. || Un hombre al que todos llaman el árbitro oye las causas en la trastienda de una taberna.
underworld || Nothing is written down: whoever runs the night business decides, and word goes round by dawn. || No se escribe nada: decide quien lleva los negocios de la noche, y al alba ya lo sabe todo el mundo.
charismatic|autocracy !anarchy || The one who leads the place hears both sides walking, and decides before reaching the other end of the street. || Quien manda en el lugar escucha a las dos partes mientras camina, y decide antes de llegar al final de la calle.
autocracy !anarchy || A single appointed officer judges every case in a closed room, and posts the verdict on a board. || Un único oficial nombrado juzga cada causa a puerta cerrada y clava el veredicto en una tabla.
anarchy|leaderless || There is no judge: the neighbours gather where the roads meet and decide by shouting and show of hands. || No hay juez: el vecindario se junta donde se cruzan los caminos y decide a voces y a mano alzada.
anarchy || Whoever can raise the most friends settles the matter, and calls it justice. || Zanja el asunto quien reúne más amigos, y lo llama justicia.
anarchy || Each side picks an arbiter, the two arbiters pick a third, and the three sit on a woodpile until done. || Cada parte elige un árbitro, los dos eligen a un tercero y los tres se sientan sobre una pila de leña hasta acabar.
anarchy|leaderless || A general assembly in the barn hears anyone who wants to speak, and it may last all night. || Una asamblea en el granero oye a quien quiera hablar, y puede durar toda la noche.
leaderless lawless|anarchy || The strongest arm of the place gives the word, and few argue with it twice. || El brazo más fuerte del lugar dicta la última palabra, y pocos se la discuten dos veces.
sheriff !anarchy || The sheriff settles small matters on the spot and takes the serious ones to the nearest hall of justice. || El alguacil resuelve las menudencias en el acto y lleva los casos graves a la sala de justicia más cercana.
watch village|hamlet !anarchy || The captain of the watch and two elders judge at the well on the day after the offence. || El capitán de la guardia y dos ancianos juzgan junto al pozo al día siguiente del delito.
capital !anarchy || Judges in red caps sit in the high court, one bench for each kind of crime. || Jueces con bonete rojo ocupan el alto tribunal, con un estrado para cada clase de delito.
city|capital !anarchy || Each quarter has its own magistrate, and the grave cases go up to the central court. || Cada barrio tiene su propio magistrado, y los casos graves suben al tribunal central.
rural !anarchy !theocracy || A circuit judge passes through with the seasons, and the accused wait for the thaw or the harvest. || Un juez ambulante pasa con las estaciones, y los acusados esperan al deshielo o a la siega.
harbour !anarchy || A harbour master judges offences on the water from a desk that faces the quay. || El capitán del puerto juzga las faltas de mar desde una mesa que mira al muelle.
crossroads|post !anarchy || The keeper of the post holds court in the common room, with the travellers as audience. || Quien regenta la posta celebra juicio en la sala común, con los viajeros de público.
mine !anarchy || The overseer of the diggings judges at the pit head before the shift goes down. || El capataz de la explotación juzga en la bocamina antes de que baje el turno.
"""

# A second court, for some people only
EXTRA_COURTS = """
fac:guild || Members of {fac} are judged first by their own masters, and only the worst goes further. || A la gente {de_fac} la juzgan primero sus propios maestros, y solo lo más grave va más allá.
fac:noble || A member of {fac} may ask to be heard by a court of their equals. || Quien pertenezca {a_fac} puede pedir que lo juzgue un tribunal de sus iguales.
temple|theocracy || Anything sworn on a holy thing goes to the temple, whoever judges the rest. || Todo lo jurado sobre algo sagrado pasa al templo, juzgue quien juzgue lo demás.
military|fort || Soldiers answer to the garrison and not to the town. || Los soldados responden ante la guarnición y no ante el pueblo.
harbour || Quarrels between crews are left to the captains, who meet on a neutral deck. || Las riñas entre tripulaciones quedan en manos de los patrones, que se reúnen en una cubierta neutral.
fac:carters|fac:merchants || Disputes between traders are left to {fac}, and take a single sitting. || Las disputas entre tratantes quedan en manos {de_fac} y se ven en una sola sesión.
- || A duel of staves may still settle a matter of honour if both sides ask and the elders agree. || Un duelo a bastones todavía puede zanjar un asunto de honor si ambas partes lo piden y los mayores aceptan.
- || A wronged party may accept a payment and drop the case, and many do. || La parte agraviada puede aceptar un pago y retirar la denuncia, y muchos lo hacen.
crown !anarchy || A sentence of death needs the seal of the crown before it is carried out. || Una pena de muerte necesita el sello de la corona antes de ejecutarse.
republic|council !anarchy !theocracy || A condemned person may appeal once to the full assembly. || Quien resulte condenado puede apelar una vez ante la asamblea en pleno.
"""

# How evidence and witnesses work
EVIDENCE = """
- || Two witnesses who agree are enough; one is only gossip. || Bastan dos testigos que coincidan; uno solo es habladuría.
- || Anyone may speak, but a liar pays the penalty the accused would have paid. || Cualquiera puede declarar, pero quien mienta carga con la pena que habría caído sobre el acusado.
- || The accused speaks last and may call a friend to vouch for them. || El acusado habla el último y puede pedir a alguien que responda por él.
- || What was found on the person counts for more than what anyone says about it. || Lo que se le encuentre encima pesa más que lo que nadie diga.
- || A good name is evidence: neighbours swear to it in a row. || La buena fama es prueba: los vecinos la juran en fila.
temple|theocracy || Witnesses swear with a hand on the altar cloth, and few dare lie that way. || Los testigos juran con la mano sobre el paño del altar, y pocos se atreven a mentir así.
temple|theocracy rural || When no one saw, the accused drinks bitter water before the clergy and sleeps on it. || Si nadie lo vio, el acusado bebe agua amarga ante el clero y duerme con ella en el cuerpo.
urban || Written contracts and account books are preferred to anyone's memory. || Los contratos escritos y los libros de cuentas valen más que la memoria de nadie.
watch !anarchy || The word of the watch counts as two witnesses. || La palabra de la guardia vale por dos testigos.
noenf || Whoever catches the culprit brings them in, and the catching is half the proof. || Quien atrapa al culpable lo trae, y haberlo atrapado ya es media prueba.
strong|military || A confession is wanted above all, and the questioning can go on for days. || Lo que se busca ante todo es la confesión, y el interrogatorio puede durar días.
anarchy|leaderless || Proof is whatever the crowd believes, so a good speaker is worth a lot. || Es prueba lo que la multitud se crea, así que saber hablar vale mucho.
rural || Tracks, broken branches and the barking of dogs are all heard as witnesses. || Huellas, ramas rotas y ladridos se escuchan como testigos.
fac:scholars || A scholar is called to read seals and compare handwriting. || Se llama a un erudito para leer sellos y comparar letras.
trade|post || A stranger's word needs a local to stand surety for it. || La palabra de un forastero necesita que alguien del lugar responda por ella.
learning|capital || Advocates may be hired, and the good ones cost more than the fine. || Se puede contratar abogado, y los buenos cuestan más que la multa.
"""

# Crime: severity (1 petty to 4 capital), tags, conditions
CRIMES = """
1 order - || Brawling in the street || Pelearse en la calle
1 order - || Public drunkenness || Embriaguez pública
1 order,victim - || Insulting a neighbour before witnesses || Insultar a un vecino ante testigos
1 order - || Breaking the night peace || Alborotar de noche
1 theft,victim - || Stealing bread or food || Robar pan o comida
1 order urban|village || Fouling the street || Ensuciar la calle
1 land,victim rural || Letting beasts into another's field || Meter ganado en campo ajeno
1 trade,goods,measure,market,victim - || Selling short measure || Vender de menos
1 faith temple|theocracy || Disrespect at the temple || Faltar al respeto en el templo
2 theft - || Picking a pocket || Robar bolsas
2 theft - || Stealing tools || Robar herramientas
2 violence,injury - || Striking someone and drawing blood || Herir a alguien a golpes
2 trade,market - || Passing false coin || Pasar moneda falsa
2 trade,goods,market,craft fac:guild|craft || Selling shoddy work as good || Vender obra mala como buena
2 trade,goods road|post|port|trade || Dodging the toll or the dues || Esquivar el peaje o los derechos
2 order !noenf !anarchy || Resisting the watch || Resistirse a la guardia
2 faith temple|theocracy || Breaking a holy day || Profanar un día sagrado
2 land forest || Poaching or cutting protected timber || Cazar o talar en vedado
2 order - || Breaking a sworn promise of peace || Romper una paz jurada
3 theft - || Burglary of a house || Allanar una casa para robar
3 theft horse|rural|post|road|stables|plains || Stealing a horse || Robar un caballo
3 theft herd|farm|rural || Stealing cattle || Robar ganado
3 violence - || Maiming someone || Dejar lisiado a alguien
3 trade trade|urban || Forging a seal or a contract || Falsificar un sello o un contrato
3 order !anarchy !noenf || Bribing an officer of the watch || Sobornar a un oficial de la guardia
3 sea,theft harbour || Cutting a boat adrift or stealing nets || Soltar una barca o robar redes
3 trade,goods lawless|fac:smugglers|harbour|border || Smuggling || El contrabando
3 faith,theft temple|theocracy || Robbing a temple || Robar en un templo
4 violence - || Murder || El asesinato
4 violence - || Setting fire to a house or a barn || Incendiar una casa o un granero
4 violence - || Poisoning a well || Envenenar un pozo
4 order !anarchy || Treason || La traición
4 violence road|trade|post || Robbery with violence on the road || El asalto a mano armada en los caminos
4 war war|fort|border || Desertion or opening a gate to an enemy || Desertar o abrir una puerta al enemigo
4 faith theocracy || Open heresy || La herejía declarada
4 sea harbour || Piracy or wrecking || La piratería o provocar naufragios
"""

PUNISHMENTS = """
1 - || a fine of {fine} || multa de {fine}
1 !anarchy || a fine of {fine} and an apology in public || multa de {fine} y disculpa en público
1 !anarchy urban|village || a morning in the stocks || una mañana en el cepo
1 !anarchy || an afternoon on the pillory with a sign round the neck || una tarde en la picota con un cartel al cuello
1 crime:victim || a day of work for whoever was wronged || un día de trabajo para la persona perjudicada
1 !anarchy !noenf || a night locked in the guardhouse || una noche encerrado en el cuerpo de guardia
1 crime:order || paying a round of ale to all who saw it || pagar una ronda a cuantos lo vieron
1 !noenf urban || sweeping the market square for three days || barrer la plaza del mercado durante tres días
1 temple|theocracy theocracy|crime:faith crime:faith|crime:order|crime:violence || a day of penance, barefoot at the temple door || un día de penitencia, descalzo ante la puerta del templo
1 anarchy|leaderless || a scolding before everyone and a promise to make it good || una reprimenda delante de todos y la promesa de enmendarlo
1 2 crime:goods || a fine of {fine} and the loss of the goods || multa de {fine} y pérdida de la mercancía
1 crime:measure || the broken measure hung over the stall for a month || la medida rota colgada sobre el puesto durante un mes
2 crime:theft || a fine of {fine} and the return of what was taken || multa de {fine} y devolución de lo quitado
2 !anarchy || a fine of {fine} or a week of work for the town || multa de {fine} o una semana de trabajo para el pueblo
2 !anarchy || two days in the stocks on market days || dos días de mercado en el cepo
2 !anarchy strong|military|fort|lawless || ten lashes in the square || diez azotes en la plaza
2 !anarchy || a month of work on the roads || un mes de trabajo en los caminos
2 walls|fort !anarchy || a fortnight of labour on the walls || quince días de trabajo en la muralla
2 harbour !anarchy || a fortnight mending nets and quays || quince días remendando redes y muelles
2 mine !anarchy || a fortnight at the worst face of the mine || quince días en el peor frente de la mina
2 temple|theocracy theocracy|crime:faith crime:faith|crime:order|crime:violence || a fine of {fine} to the temple and a public penance || multa de {fine} para el templo y penitencia pública
2 crime:theft || twice the value in coin or in work, to the one who was wronged || el doble del valor, en moneda o en trabajo, a la persona perjudicada
2 crime:craft|crime:measure fac:guild || expulsion from the trade for a year || expulsión del oficio durante un año
2 crime:market || a ban from the market until spring || prohibición de pisar el mercado hasta la primavera
2 crime:injury || a fine of {fine} paid to the injured, and the cost of the healer || multa de {fine} para el herido, más lo que cueste curarle
2 anarchy|leaderless || a fine of {fine} and nobody trading with them until it is paid || multa de {fine} y nadie le vende nada hasta que pague
3 - || a fine of {fine} and a year of work to pay it off || multa de {fine} y un año de trabajo para saldarla
3 !anarchy || a flogging and a fine of {fine} || azotes y multa de {fine}
3 !anarchy strong|lawless|crown|lord|military || a brand on the hand, where all can see it || una marca a fuego en la mano, a la vista de todos
3 - || exile for seven years || destierro por siete años
3 !anarchy walls|fort || a year of labour on the walls in irons || un año de trabajo en la muralla con grilletes
3 harbour !anarchy || two years at the oars of the harbour boats || dos años al remo en las barcas del puerto
3 mine !anarchy || three years down the mine || tres años bajando a la mina
3 !anarchy || a year in the lock-up on bread and water || un año de calabozo a pan y agua
3 temple|theocracy theocracy|crime:faith crime:faith|crime:order|crime:violence || a pilgrimage on foot and a fine of {fine} to the temple || peregrinación a pie y multa de {fine} para el templo
3 anarchy|leaderless || being driven out with what they can carry || expulsión con lo que pueda llevar encima
3 crime:theft || restitution of {fine} and a public declaration of guilt || restitución de {fine} y confesión pública de la culpa
3 military|fort !anarchy || the worst duties of the garrison for two years, unpaid || los peores turnos de la guarnición durante dos años, sin paga
3 lawless|underworld || the loss of a finger, though only in the worst cases || la pérdida de un dedo, aunque solo en los casos peores
4 !anarchy || the gallows || la horca
4 !anarchy republic|council|merchant || exile for life, with the goods forfeited || destierro de por vida y pérdida de los bienes
4 !anarchy walls|fort|mine|harbour || forced labour for life || trabajos forzados de por vida
4 theocracy || being handed to the temple for life, to atone in silence || entrega de por vida al templo, para expiar en silencio
4 anarchy|leaderless || exile on pain of death, agreed by all || destierro bajo pena de muerte, acordado entre todos
4 anarchy || whatever the crowd decides that night || lo que la multitud decida esa noche
4 !anarchy strong|military|fort|crown|lord|lawless || the gallows, and the body shown at the gate for a day || la horca, y el cuerpo expuesto un día en la puerta
4 !anarchy !crime:faith temple || death, unless the temple grants sanctuary and lifelong exile instead || la muerte, salvo que el templo conceda asilo y la cambie por destierro perpetuo
4 underworld || a disappearance that nobody investigates || una desaparición que nadie investiga
4 harbour crime:sea || the gibbet on the headland || la horca en la punta del puerto
4 - || banishment and the burning of their name from the rolls || destierro y borrado de su nombre de los registros
"""

# How it really works: what everyone knows
PRACTICE = """
- || A coin in the right palm can turn a night in the lock-up into a warning. || Una moneda en la mano oportuna convierte una noche de calabozo en una advertencia.
noble || The children of the noble houses are rarely seen in the stocks. || A los hijos de las casas nobles rara vez se les ve en el cepo.
fac:guild || A guild member gets the benefit of the doubt, and then some. || A quien es del gremio se le concede el beneficio de la duda, y bastante más.
poor || The poor pay in work what others pay in coin, so the same law weighs very differently. || Los pobres pagan en trabajo lo que otros pagan en moneda, así que la misma ley pesa muy distinto.
rich || Money buys a good speaker, and a good speaker buys a lot. || El dinero compra un buen orador, y un buen orador consigue mucho.
watch quiet || The watch mostly looks the other way over small things and saves its effort for the large ones. || La guardia suele hacer la vista gorda con las pequeñeces y reserva el esfuerzo para lo grande.
lawless || Half the offences never reach a court, because nobody dares to name the culprit. || La mitad de los delitos no llega a juicio, porque nadie se atreve a señalar al culpable.
lawless || The law is strict on paper and tired in the street. || La ley es severa sobre el papel y va cansada por la calle.
quiet || Cases are so few that a trial is a day out for the whole place. || Hay tan pocos casos que un juicio es una fiesta para todo el lugar.
quiet || Most matters are settled with a handshake before anyone is formally accused. || La mayoría de los asuntos se arreglan con un apretón de manos antes de que nadie acuse formalmente.
- || Strangers feel the full weight of the law, and neighbours feel about half. || Al forastero le cae todo el peso de la ley; al vecino, más o menos la mitad.
- || A plea from the victim's family can soften a sentence a great deal. || Si la familia de la víctima intercede, la pena se ablanda mucho.
- || Whoever confesses early usually gets off with less. || Quien confiesa pronto suele salir mejor parado.
strong || The penalties are harsh so that they need not be used often. || Las penas son duras para que haga falta aplicarlas pocas veces.
noenf || With no watch to speak of, the law is only as strong as the neighbours who back it. || Sin guardia de la que hablar, la ley vale lo que valgan los vecinos que la respalden.
temple|theocracy || Anyone who reaches the temple door in time is safe for three nights. || Quien alcanza a tiempo la puerta del templo está a salvo tres noches.
trade|post || Foreign merchants are fined rather than locked up, since a locked merchant spends nothing. || A los mercaderes de fuera se les multa en vez de encerrarlos, porque encerrados no gastan.
military|fort || A soldier's offence tends to be settled quietly inside the garrison. || Las faltas de un soldado suelen arreglarse sin ruido dentro de la guarnición.
anarchy || Whoever has friends is innocent, and whoever has none is in trouble. || Quien tiene amigos es inocente; quien no los tiene, está perdido.
crown|lord || A petition to whoever rules can undo any sentence, if it gets there before the sentence is done. || Una súplica a quien gobierna puede deshacer cualquier sentencia, si llega antes de que se cumpla.
republic|council !theocracy || Sentences grow softer in the weeks before an election or a new council. || Las sentencias se ablandan en las semanas previas a una elección o a un consejo nuevo.
fest || Around {feast}, offenders are often let go with a warning so as not to spoil the mood. || En torno {a_feast} a menudo se suelta a los infractores con un aviso, por no aguar la fiesta.
"""

# Who is bought: for the game master only
SECRET_PRACTICE = """
fac:criminal || Money from {fac} decides certain cases, and they are lost. || El dinero {de_fac} hace que ciertas causas se pierdan.
fac:criminal watch || Several of the watch draw a second wage from {fac}. || Varios de la guardia cobran un segundo sueldo {de_fac}.
fac:criminal || No witness against {fac} has lasted long enough to testify twice. || Ningún testigo contra {fac} ha durado lo bastante para declarar dos veces.
fac:smugglers watch || The silence of the watch is bought with a share of each night's cargo, paid by {fac}. || El silencio de la guardia se compra con una parte de cada carga nocturna {de_fac}.
hid || Among those who judge there is at least one friend of {fac}. || Entre quienes juzgan hay al menos un amigo {de_fac}.
hid || Evidence against {fac} has a way of going missing. || Las pruebas contra {fac} tienen la costumbre de extraviarse.
lawman || {judge} takes money to forget what was seen. || {judge} cobra por olvidar lo que ha visto.
lawman noble || {judge} owes a debt to one of the great families and never rules against it. || {judge} debe un favor a una de las grandes familias y nunca falla en su contra.
lawman || {judge} has a relative in trouble, and someone knows it and uses it. || {judge} tiene a alguien de la familia en apuros, y hay quien lo sabe y lo aprovecha.
lawless !anarchy || The lock-up door opens for anyone who can pay the jailer's price. || La puerta del calabozo se abre para quien pueda pagar el precio del carcelero.
lawless || Confiscated goods are quietly sold back to their owners, at a profit. || La mercancía requisada se revende en silencio a sus dueños, con ganancia.
temple|theocracy lawless || Pardons can be had from the temple for a generous enough offering. || El templo concede indultos a cambio de una ofrenda lo bastante generosa.
noble || A son of one of the great houses was behind a crime that another man paid for. || Un hijo de una gran casa estuvo detrás de un delito que pagó otra persona.
rich || Two of the richest households keep a list of who has been paid and how much. || Dos de las casas más ricas guardan una lista de a quién se ha pagado y cuánto.
fac:guild lawless || The masters of the guild settle which of their own will be found guilty before the hearing begins. || Los maestros del gremio deciden antes de la vista cuál de los suyos saldrá culpable.
"""
