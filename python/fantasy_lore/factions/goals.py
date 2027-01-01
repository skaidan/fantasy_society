"""What each kind of faction wants and how it goes about it, in English and Spanish.

A goal is something that can be won or lost soon, an infinitive ("buy every stall before the
fair"); a method is a gerund ("lending small sums that nobody can repay"). Both are written to
follow "wants to" / "wants to ... by" and "quiere" / "lo intenta" without changing a word, and
none of them claims a building, a river or a trade that the data of a settlement could deny.

Every goal has a ``theme``: money, land, faith, order, secrets or folk. Two factions can be
rivals only when their goals share a theme, so that the rivalry has something to collide on.
"""

from .methods import METHOD_BLOCKS, METHODS, _pair, _split
from .new_kinds import GOALS_10, METHODS_10

# More faction goals and methods: 50 of each for every kind.
#
# One option a line, English and Spanish apart by `` || ``, in a block that starts with the header
# ``[kind]``; ``#`` lines name a theme and are skipped. A goal line starts with its theme and a
# bar (``money | ...``); a ``!`` before the theme (``!secrets | ...``) marks a goal that a faction
# would not say in public (spying, the ruin of a rival, a cover-up, a crime), which only a hidden
# faction has. ``factions.goals`` appends each block to its first list, and the private goals of a
# block are added to ``PRIVATE``. ``tests/test_faction_goals_more.py`` holds every line to the rules.
#
# A goal is an infinitive read after "wants to" / "Quiere", "Its declared aim is to" / "Su objetivo
# declarado es" and "For now it is working to" / "Por ahora trabaja para"; a method is a gerund
# read after "works by" / "Actúa" and "it goes about it by".

# (private, theme, English, Spanish)
NewGoal = tuple[bool, str, str, str]

GOALS_TEXT = """
[guild]
# money
money | stop a rival workshop from underselling the guild's best line || impedir que un taller rival venda más barato que el gremio su mejor género
money | agree a fixed wage for journeymen before the harvest pulls them away || acordar un jornal fijo para los oficiales antes de que la cosecha se los lleve
money | buy raw materials in bulk so every member pays less || comprar materias primas al por mayor para que cada socio pague menos
money | collect the dues that members have let slide for two years || cobrar las cuotas que los socios han dejado atrasar durante dos años
money | win the contract to furnish the next great hall that is built here || ganar el encargo de amueblar el próximo gran salón que se construya aquí
money | pay off the loan that bought the guild's strongroom || saldar el préstamo con que se compró el arca fuerte del gremio
money | have the guild's stamp accepted as proof of quality at every fair || conseguir que el sello del gremio valga como garantía de calidad en todas las ferias
money | raise a fund that will keep the families of sick members fed || reunir un fondo que mantenga a las familias de los socios enfermos
money | get paid in coin and not in promises for the last large order || cobrar en moneda y no en promesas el último gran pedido
money | sell the guild's finished goods straight to buyers abroad || vender la obra acabada del gremio directamente a compradores de fuera
money | cap the rent that landlords may charge for a workshop || poner un tope al alquiler que los propietarios pueden pedir por un taller
money | corner the supply of one scarce dye or resin || acaparar la existencia de un tinte o una resina escasos
money | break the habit of paying journeymen in goods and not coin || acabar con la costumbre de pagar a los oficiales en especie y no en moneda
money | get a fair price for the guild's work from the great houses || lograr que las casas grandes paguen un precio justo por la obra del gremio
# order
order | have the standard measures of the guild adopted by every shop || hacer que todos los comercios adopten las medidas patrón del gremio
order | forbid any member to teach the craft to someone outside the guild || prohibir a los socios enseñar el oficio a quien no pertenezca al gremio
order | draw up a ranking of masters and make the others respect it || fijar un orden de maestros y hacer que los demás lo respeten
order | set the rules for the next masterpiece trial and see them kept || fijar las reglas de la próxima prueba de maestría y verlas cumplidas
order | settle a dispute between two masters before it divides the guild || zanjar una disputa entre dos maestros antes de que divida al gremio
order | have inspectors check the weight and quality of every member's goods || instituir inspectores que revisen el peso y la calidad del género de cada socio
order | punish the members who sell inferior work under the guild's mark || castigar a los socios que venden obra mala bajo el sello del gremio
order | decide who inherits the workshop of a master who left no heir || decidir quién hereda el taller de un maestro que no dejó descendencia
order | write down the guild's old customs before the last elders die || poner por escrito las viejas costumbres del gremio antes de que mueran los últimos ancianos
order | limit how many new workshops may open on a single street || limitar cuántos talleres nuevos pueden abrir en una misma calle
# land
land | acquire the lease of the yard where the guild stores its timber || adquirir el arrendamiento del patio donde el gremio guarda su madera
land | keep the noble houses from raising the rent on the workshops || impedir que las casas nobles suban el alquiler de los talleres
land | claim the empty lots behind the workshops for a drying yard || reclamar los solares vacíos tras los talleres para un secadero
land | win the right to cut timber for guild use at a low fee || ganar el derecho a cortar madera para uso del gremio por una tasa baja
land | buy the street where the oldest workshops stand || comprar la calle donde se alzan los talleres más antiguos
land | secure a plot outside the settlement for the guild's burial ground || asegurar un terreno a las afueras para el cementerio del gremio
# folk
folk | open a school where the children of members learn their letters || abrir una escuela donde los hijos de los socios aprendan a leer y escribir
folk | take apprentices from poor families and teach them for nothing || recibir como aprendices a hijos de familias pobres y formarlos gratis
folk | organise a procession that shows off the best work of every member || organizar un desfile que muestre lo mejor de la obra de cada socio
folk | win the goodwill of the townsfolk after a scandal of bad work || recuperar la simpatía de la gente tras un escándalo de mala obra
folk | host a contest of craft that draws visitors to the settlement || celebrar un concurso de oficio que atraiga visitantes al lugar
folk | find work for the journeymen who came here with nothing || dar trabajo a los oficiales que llegaron aquí sin nada
folk | mend the quarrel between the guild and the people of the next street || arreglar la riña entre el gremio y la gente de la calle de al lado
folk | keep young masters from leaving for richer towns || evitar que los jóvenes maestros se marchen a pueblos más ricos
# faith
faith | commission a shrine to the guild's patron in the main street || encargar un altar al patrón del gremio en la calle mayor
faith | keep the guild's feast day from being moved to the lord's calendar || impedir que la fiesta del gremio se cambie al calendario del señor
faith | win a blessing on the guild's new tools from the priests || conseguir que los sacerdotes bendigan las herramientas nuevas del gremio
faith | pay for a candle to burn all winter for every member who died || costear una vela que arda todo el invierno por cada socio fallecido
faith | hold the oath-taking of new masters in the old shrine again || volver a celebrar en el viejo santuario el juramento de los nuevos maestros
faith | stop a preacher from calling the guild's trade shameful || detener a un predicador que tacha de vergonzoso el oficio del gremio
# secrets
secrets | discover the formula behind a rival's famous glaze || descubrir la fórmula del famoso esmalte de un rival
secrets | keep the guild's best technique from leaving the settlement || evitar que la mejor técnica del gremio salga del lugar
!secrets | find out which master has been passing the guild's methods to a rival || averiguar qué maestro pasa los métodos del gremio a un rival
!secrets | hide from the inspectors that the stock does not match the books || ocultar a los inspectores que las existencias no cuadran con los libros
!money | burn the stock of a rival workshop on the night before a big sale || quemar las existencias de un taller rival la víspera de una gran venta
!order | silence a journeyman who knows how the guild fixed its last election || acallar a un oficial que sabe cómo amañó el gremio su última elección

[merchants]
# money
money | secure the exclusive sale of salt before the next shortage || asegurar la venta en exclusiva de la sal antes de la próxima escasez
money | lend to the stallholders at the fair and take their goods as pledge || prestar a los feriantes y quedarse con sus mercancías en prenda
money | open an account with a house of exchange in the next city || abrir una cuenta con una casa de cambio de la ciudad vecina
money | outbid a rival company for the wool of the whole district || ofrecer más que una compañía rival por la lana de toda la comarca
money | settle in full the debts owed by its three worst customers || cobrar de una vez las deudas de sus tres peores clientes
money | build a stock of grain to sell at a high price when the winter bites || reunir una reserva de grano para venderla cara cuando apriete el invierno
money | insure its caravans against bandits at a price it can bear || asegurar sus caravanas contra bandoleros a un precio que pueda pagar
money | get paid at last for the cargo that the lord's steward took || cobrar por fin la carga que se llevó el mayordomo del señor
!money | fix the price of candles across the whole settlement || fijar el precio de las velas en todo el lugar
money | win the lease on the weighing house that every seller must use || ganar el arriendo de la casa de pesas que todo vendedor debe usar
money | see its own coin weights accepted over the old ones || lograr que se acepten sus pesas de moneda en lugar de las antiguas
money | find a new supplier before the old one doubles its price || encontrar otro proveedor antes de que el actual duplique sus precios
money | sell spice and cloth to the households that have never bought from it || vender especias y paños a las casas que nunca le han comprado
money | buy a ship's worth of goods at the next fair and sell it all at home || comprar un cargamento entero en la próxima feria y venderlo todo aquí
money | bring the money lenders to accept its notes of credit || conseguir que los prestamistas acepten sus pagarés
money | stop customers from taking the goods and paying next season || impedir que los clientes se lleven la mercancía y paguen la temporada siguiente
!money | raise the price of grain by holding back stock || subir el precio del grano reteniendo existencias
money | strike a deal with the guild so neither undercuts the other || cerrar un trato con el gremio para que ninguno rebaje los precios del otro
# land
land | rent the best stalls along the main street for a decade || alquilar por diez años los mejores puestos de la calle mayor
land | win a camping ground for its wagons outside the settlement || conseguir un campamento para sus carros fuera del lugar
land | buy the lots around the crossroads before the road is paved || comprar los solares junto al cruce antes de que se pavimente el camino
land | turn a ruined house into a warehouse of its own || convertir una casa en ruinas en un almacén propio
land | take over the orchard that will not bear fruit and cannot be sold || quedarse con el huerto que no da fruto y que nadie logra vender
!land | buy the farms of the families who owe it money || comprar las granjas de las familias que le deben dinero
land | claim the right of passage over a road that is under dispute || reclamar el derecho de paso por un camino en disputa
# order
order | have a fixed set of weights and measures sworn before the courts || lograr que unas pesas y medidas fijas se juren ante los tribunales
order | get the merchants' guild courts to settle disputes in its favour || conseguir que los tribunales mercantiles resuelvan los pleitos a su favor
order | see the toll collectors replaced by people it can trust || reemplazar a los recaudadores de peaje por gente de su confianza
order | write a rule that every sale above a certain sum needs a witness || dictar una norma que exija un testigo en toda venta de cierta cuantía
!order | keep the watch from searching its warehouses without a warrant || evitar que la guardia registre sus almacenes sin una orden
!order | have a competitor's licence taken away on a technicality || conseguir que retiren la licencia de un competidor por un tecnicismo
!order | bribe the tax assessors to value its stock at half || sobornar a los tasadores de impuestos para que valoren sus existencias en la mitad
# folk
folk | host a feast for every trader who has always dealt honestly with the company || ofrecer un banquete a todo comerciante que siempre haya tratado con honradez a la compañía
folk | win the favour of the townsfolk by selling grain cheap in a lean year || ganarse el favor de la gente vendiendo barato el grano en un año de escasez
folk | sponsor the festival so that its name is on every banner || patrocinar la fiesta para que su nombre aparezca en todos los estandartes
folk | marry one of its younger partners into an old landed family || casar a uno de sus socios jóvenes con una antigua familia terrateniente
folk | take on the sons and daughters of the tradesmen it has ruined || contratar a los hijos de los artesanos que ha arruinado
folk | take on the patronage of the almshouse and the poor who fill it || asumir el patronazgo del hospicio y de los pobres que lo llenan
# secrets
!secrets | learn which route a rival caravan will take this season || saber qué ruta tomará esta temporada una caravana rival
secrets | track down the forger who has been copying its seal || dar con el falsificador que copia su sello
!secrets | find out what its main supplier tells the competition || averiguar qué cuenta su principal proveedor a la competencia
!secrets | plant a clerk in a rival's counting-house to copy its ledgers || colocar a un escribiente en la contaduría de un rival para copiar sus libros
!secrets | bury the evidence that it sold spoiled goods || enterrar las pruebas de que vendió género podrido
secrets | decode the price lists that foreign merchants send in cipher || descifrar las listas de precios que los mercaderes extranjeros envían en clave
# faith
faith | pay for the feast of the traders' patron so that none can say it is cheap || costear la fiesta del patrón de los comerciantes para que nadie la llame mezquina
faith | fund a chapel for travellers at the edge of the settlement || financiar una capilla para viajeros a las afueras del lugar
faith | have the priests bless its scales and its seals || conseguir que los sacerdotes bendigan sus balanzas y sus sellos
faith | win a place of honour at the temple for its leading partners || obtener un puesto de honor en el templo para sus socios principales
faith | give to the poor on the holy days so that the temple speaks well of the trade || dar a los pobres en los días santos para que el templo hable bien del negocio
faith | stop a preacher who says that profit is theft || detener a un predicador que dice que el beneficio es un robo

[noble]
# land
land | recover the meadow that a neighbouring family took in a bad year || recuperar el prado que una familia vecina se quedó en un mal año
land | settle the boundary with the next estate before the spring ploughing || fijar el lindero con la finca vecina antes de la labranza de primavera
land | buy out the tenants who farm the best fields on the estate || comprar la parte de los arrendatarios que cultivan los mejores campos de la finca
land | have the old hunting rights of the house confirmed in writing || lograr que se confirmen por escrito los viejos derechos de caza de la casa
land | rebuild the manor house that the last winter damaged || reconstruir la casa solariega que dañó el último invierno
land | keep the family's lands whole when the elder dies || mantener enteras las tierras de la familia cuando muera el cabeza de casa
land | plant the empty hillside with vines and build a name on the wine || plantar de viñas la ladera vacía y hacerse un nombre con el vino
land | get a ruling that the common woodland belongs to the house || obtener un fallo que declare el bosque comunal propiedad de la casa
land | win a grant of the lands that the crown has left unclaimed || lograr que se le concedan las tierras que la corona dejó sin dueño
land | stop a lender from foreclosing on the family's farms || impedir que un prestamista ejecute las granjas de la familia
# order
order | see the house's seal required on every contract made in the district || conseguir que el sello de la casa se exija en todo contrato de la comarca
order | have a younger sibling set aside from the line of succession || apartar de la línea de sucesión a un hermano menor
order | gain a seat on the council that advises the ruler || obtener un puesto en el consejo que aconseja a quien gobierna
order | keep the oldest customs of precedence at the feast table || mantener las viejas costumbres de precedencia en la mesa del banquete
order | win recognition of a title that the crown stopped using || lograr el reconocimiento de un título que la corona dejó de usar
order | stop the new families from taking pews in the front of the church || impedir que las familias nuevas ocupen los bancos delanteros de la iglesia
order | have a household knight made captain of the local levy || hacer que un caballero de la casa sea nombrado capitán de la leva local
order | bring a rebellious cousin back under the head of the house || someter de nuevo a la autoridad del cabeza de casa a un primo rebelde
order | see an old judgement against an ancestor formally overturned || lograr que se anule formalmente una vieja sentencia contra un antepasado
order | reconcile the quarrelling branches of the family before the funeral || reconciliar a las ramas enfrentadas de la familia antes del funeral
!order | have a rival claimant to the title declared illegitimate || conseguir que declaren ilegítimo a un aspirante rival al título
!order | disgrace a steward who knows too much about the house's debts || desacreditar a un mayordomo que sabe demasiado sobre las deudas de la casa
# folk
folk | find a good match for the eldest child before the season ends || encontrar un buen partido para el primogénito antes de que acabe la temporada
folk | host a great hunt that all the neighbouring houses will remember || organizar una gran cacería que recuerden todas las casas vecinas
folk | send the clever children of the tenants to be schooled at the house's cost || enviar a educar a costa de la casa a los hijos listos de los arrendatarios
folk | win back the affection of the tenants after a harsh winter || recuperar el cariño de los arrendatarios tras un invierno duro
folk | make the house's yearly feast the one that everyone wants to be invited to || lograr que la fiesta anual de la casa sea la que todos quieran ver invitados
folk | take in the orphans of a house that was ruined || acoger a los huérfanos de una casa arruinada
folk | find a patron at court for a promising young relative || encontrar un protector en la corte para un joven pariente con talento
folk | settle a quarrel between two tenants before it ends in blood || zanjar una riña entre dos arrendatarios antes de que acabe en sangre
folk | take a famous poet or musician into the house's service || tomar a su servicio a un poeta o músico famoso
# money
money | stop the sale of the family silver to pay a gambling debt || impedir que se venda la plata de la familia para pagar una deuda de juego
money | raise the rents without losing a single tenant || subir los arriendos sin perder a un solo arrendatario
money | marry into a house that is rich but has a poor name || emparentar con una casa rica pero de mal nombre
money | win a pension from the crown for the house's old service || conseguir de la corona una pensión por los viejos servicios de la casa
money | pay the dowry that the house promised and cannot afford || pagar la dote que la casa prometió y no puede costear
money | lease the mills and ovens to one tenant who pays on time || arrendar los molinos y hornos a un solo arrendatario que pague a tiempo
money | collect the fees the house is owed for the use of its roads || cobrar las tasas que se deben a la casa por el uso de sus caminos
# secrets
secrets | prove that a neighbouring family forged its deed of nobility || probar que una familia vecina falsificó su título de nobleza
secrets | find the will that an uncle hid before dying || encontrar el testamento que un tío ocultó antes de morir
secrets | learn which house the ruler favours in the next appointment || saber a qué casa favorece el gobernante en el próximo nombramiento
!secrets | hide the true parentage of the heir from the court || ocultar a la corte la verdadera filiación del heredero
!secrets | buy a servant of a rival house to report on its guests || sobornar a un criado de una casa rival para que informe sobre sus invitados
!secrets | recover love letters that could ruin a marriage alliance || recuperar unas cartas de amor que podrían arruinar una alianza matrimonial
# faith
faith | build a family chapel and fill it with the tombs of the ancestors || construir una capilla familiar y llenarla con las tumbas de los antepasados
faith | pay for a new bell at the church the house has always served || pagar una campana nueva para la iglesia que la casa siempre ha servido
faith | have an ancestor named a saint of the local church || conseguir que un antepasado sea proclamado santo por la iglesia local
faith | keep the house's seat at the great feast of the harvest || conservar el asiento de la casa en la gran fiesta de la cosecha
faith | found a chantry where prayers are said for the dead of the family || fundar una capellanía donde se rece por los muertos de la familia
faith | return a stolen relic to the church and be thanked in public || devolver una reliquia robada a la iglesia y recibir las gracias en público

[temple]
# faith
faith | restore the old procession through the streets on the day of the saint || restablecer la antigua procesión por las calles el día del santo
faith | ordain two new priests before the elder ones die out || ordenar a dos nuevos sacerdotes antes de que mueran los más ancianos
faith | have a relic brought from the mother house for the great feast || traer una reliquia de la casa madre para la gran fiesta
faith | convert the family that still keeps the old gods in secret || convertir a la familia que aún venera en secreto a los viejos dioses
faith | bring pilgrims to the shrine with a promise of healing || atraer peregrinos al santuario con la promesa de una curación
faith | see the vows of the new initiates sworn before the whole congregation || ver cómo los nuevos novicios juran sus votos ante toda la comunidad
faith | hold a vigil that lasts the whole night of the winter feast || celebrar una vigilia que dure toda la noche de la fiesta de invierno
faith | rebuild the roof of the sanctuary before the rains come back || rehacer el tejado del santuario antes de que vuelvan las lluvias
faith | teach the people the old hymns that were nearly forgotten || enseñar al pueblo los viejos himnos que casi se olvidaron
faith | bury the dead of the poor with the full rites for once || enterrar a los muertos de los pobres con todos los ritos por una vez
faith | stop the shrine of a rival cult from drawing the crowds || impedir que el santuario de un culto rival atraiga a las multitudes
faith | have a miracle that happened here recognised by the church || lograr que la iglesia reconozca un milagro ocurrido aquí
# order
order | keep the calendar of fasts and feasts observed in every house || lograr que se respete el calendario de ayunos y fiestas en todas las casas
order | have a heretical text withdrawn from the hands of the people || retirar de las manos del pueblo un texto herético
order | choose who will lead the order when the senior priest dies || elegir quién guiará a la orden cuando muera el sacerdote mayor
order | forbid trade on the holy days || prohibir el comercio los días santos
order | settle a dispute over who may ring the bell || zanjar una disputa sobre quién puede tocar la campana
order | have a lapsed brother brought back to the rule || hacer que un hermano caído vuelva a la regla
order | see a bishop's visit pass without a single complaint being made || conseguir que la visita del obispo transcurra sin una sola queja
order | make the council swear its oaths on the order's book || hacer que el consejo jure sobre el libro de la orden
# folk
folk | feed every hungry household for the length of the winter feast || dar de comer a toda casa con hambre durante la fiesta de invierno
folk | teach the village children their letters from the holy book || enseñar a los niños sus primeras letras con el libro sagrado
folk | tend the sick during the next fever || cuidar a los enfermos durante la próxima fiebre
folk | marry the couples who have been waiting for a priest || casar a las parejas que esperan a un sacerdote
folk | visit and comfort the prisoners before the next judgement || visitar y consolar a los presos antes del próximo juicio
folk | take in the orphans left by the last winter || acoger a los huérfanos que dejó el último invierno
folk | win over the young people who skip the services || ganarse a los jóvenes que faltan a los oficios
folk | mend the old quarrel between two families who will not share a pew || arreglar la vieja riña entre dos familias que no comparten banco
folk | give shelter to travellers on the road during the storms || dar cobijo a los viajeros del camino durante las tormentas
folk | open the doors of the sanctuary to the poor on the day of alms || abrir las puertas del santuario a los pobres el día de la limosna
# money
money | raise enough from the faithful to cast a new bell || reunir entre los fieles lo bastante para fundir una campana nueva
money | stop the lord from taking a share of the offerings || impedir que el señor se quede con una parte de las ofrendas
money | sell the indulgences that the bishop has allowed || vender las indulgencias que ha permitido el obispo
money | have the fees for weddings and burials accepted without complaint || lograr que las tarifas de bodas y entierros se acepten sin quejas
money | pay off the debt incurred to build the sanctuary || saldar la deuda contraída para construir el santuario
# land
land | keep the glebe lands that a neighbour is trying to buy || conservar las tierras de la iglesia que un vecino quiere comprar
land | win a garden where the herbs for the sick can be grown || conseguir un huerto donde cultivar las hierbas para los enfermos
land | extend the burial ground before it is full || ampliar el cementerio antes de que se llene
land | have a hermitage built on the hill for those who seek silence || levantar una ermita en el monte para quienes buscan el silencio
land | reclaim the shrine that stands on land now owned by a stranger || recuperar el santuario que se alza en tierras de un extraño
# secrets
secrets | find the lost hymnal that holds the true words of the old rite || hallar el himnario perdido que guarda las palabras verdaderas del viejo rito
secrets | learn the name of the one who defaced the holy images || saber quién profanó las imágenes sagradas
secrets | decide whether the visions of a young initiate are true || decidir si son verdaderas las visiones de una joven novicia
!secrets | hide the order's quarrel with the bishop from the congregation || ocultar a los fieles el pleito de la orden con el obispo
!secrets | hush up the scandal of a priest who broke the vows of chastity || acallar el escándalo de un sacerdote que quebrantó el voto de castidad
!secrets | keep the faithful from learning that a famous relic is false || evitar que los fieles sepan que una reliquia famosa es falsa
order | have the order's own court judge the offences of its priests || lograr que el tribunal de la orden juzgue las faltas de sus sacerdotes
money | recover the offerings that vanished from the alms box || recuperar las ofrendas que desaparecieron del cepillo de limosnas
faith | have the main feast moved to a day when the fields are idle || trasladar la fiesta mayor a un día en que los campos descansen
!order | silence a preacher who exposes the wealth of the order || silenciar a un predicador que denuncia la riqueza de la orden

[criminal]
# money
money | fence a haul of silver before its owners start asking questions || colocar un botín de plata antes de que sus dueños empiecen a preguntar
money | run the dice games at the next fair under its own rules || llevar los juegos de dados de la próxima feria con sus propias reglas
money | smuggle in a load of untaxed wine before the roads are watched || introducir una carga de vino sin gravar antes de que vigilen los caminos
money | collect the debts that moneylenders will not chase themselves || cobrar las deudas que los prestamistas no se atreven a reclamar
money | take a cut of every cargo that leaves by the main road || llevarse una parte de cada cargamento que sale por el camino principal
money | get a rich traveller to lose a fortune at cards || conseguir que un viajero rico pierda una fortuna a las cartas
!money | steal the payroll of the garrison before it reaches the pay table || robar la paga de la guarnición antes de que llegue a la mesa de pagos
money | sell protection to every shop that has been robbed twice || vender protección a cada tienda a la que han robado dos veces
money | make the pawnbrokers pay a tithe for being left alone || hacer que los prestamistas de prendas paguen un diezmo por que los dejen en paz
!money | forge a set of coins that will pass in a distant town || falsificar un juego de monedas que pasen por buenas en una ciudad lejana
money | rob the wagon that carries the lord's rents || asaltar el carro que lleva las rentas del señor
money | buy up the stolen goods that others cannot sell || comprar los objetos robados que otros no logran vender
!money | burn down a shop whose owner refuses to pay || incendiar una tienda cuyo dueño se niega a pagar
!money | cheat a trusting clerk out of the money chest of the firm || estafar a un escribiente confiado y quedarse con el cofre de la casa comercial
money | pay off the lender who holds the lease on its best hideout || pagar al prestamista que tiene el arrendamiento de su mejor escondite
money | sell forged passes to those who need to leave in a hurry || vender salvoconductos falsos a quienes necesitan marcharse deprisa
# order
order | get a trusted lawyer appointed to defend its members at trial || lograr que designen a un abogado de confianza para defender a sus miembros
order | find out which judge can be bought before the next trial || averiguar qué juez se puede comprar antes del próximo juicio
order | settle the dispute with a rival band without a knife being drawn || zanjar la disputa con una banda rival sin que se saque un cuchillo
order | persuade the watch to look away on the night of the festival || convencer a la guardia de que mire hacia otro lado la noche de la fiesta
order | enforce a truce between the bands that quarrel over the same street || imponer una tregua entre las bandas que se pelean por una misma calle
order | keep its younger members from stealing from the wrong people || evitar que sus miembros jóvenes roben a quien no deben
!order | frighten an informer out of the settlement before the trial || espantar de aquí a un soplón antes del juicio
!order | leave a warning on the front door of a magistrate's own house || dejar un aviso en la puerta de la casa de un magistrado
!order | free its prisoners by forging an order of release || liberar a sus presos falsificando una orden de excarcelación
order | bring an independent thief under the band's rules || someter a las reglas de la banda a un ladrón independiente
# secrets
secrets | find out which of its members has been talking to the watch || descubrir cuál de sus miembros ha hablado con la guardia
secrets | learn where the watch keeps the evidence that it has seized || saber dónde guarda la guardia las pruebas que ha confiscado
secrets | track down the lookout who sold a hideout || dar con el vigía que vendió un escondite
secrets | map the routes of the patrols so the band can slip between them || trazar las rondas de las patrullas para colarse entre ellas
secrets | find out who is hiring a rival band, and for what || averiguar quién contrata a una banda rival, y para qué
secrets | learn the habits of the richest house in the settlement || conocer las costumbres de la casa más rica del lugar
!secrets | blackmail a respectable person with a secret that was bought || chantajear a una persona respetable con un secreto que se compró
!secrets | steal the keys of a counting-house and copy them || robar las llaves de una contaduría y copiarlas
!secrets | plant a spy in the household of a magistrate || colocar a un espía en el servicio de un magistrado
# land
land | take a derelict warehouse as a new hideout || ocupar un almacén abandonado como nuevo escondite
land | buy a respectable shopfront to hide its business behind || comprar un comercio respetable para ocultar tras su fachada los negocios de la banda
land | dig a tunnel between two cellars so cargo can move unseen || cavar un túnel entre dos sótanos para mover mercancía sin ser vistos
land | take over the stretch of road where the travellers are easy prey || adueñarse del tramo del camino donde los viajeros son presa fácil
land | set up a camp where no one will think to look || montar un campamento donde a nadie se le ocurra mirar
# folk
folk | win the love of the poor by giving away part of the take || ganarse el cariño de los pobres regalando parte del botín
folk | recruit the street children before the watch finds them work || reclutar a los niños de la calle antes de que la guardia les dé trabajo
folk | pay for the funeral of a fallen member in full style || pagar a lo grande el funeral de un miembro caído
folk | find honest work for a member who wants to leave the band || encontrar un oficio honrado para un miembro que quiere dejar la banda
folk | throw a feast at which every neighbour owes a favour || dar un banquete tras el cual todo vecino quede en deuda
folk | make a folk hero of a thief who escaped the gallows || convertir en héroe popular a un ladrón que se escapó de la horca
# faith
faith | rob the offering box of a rich shrine and leave no trace || vaciar la caja de ofrendas de un santuario rico sin dejar rastro
faith | keep the old thieves' saint's day without the watch noticing || celebrar el día del santo de los ladrones sin que la guardia se entere
faith | get a priest to bless the band's work and ask no questions || lograr que un sacerdote bendiga el trabajo de la banda sin hacer preguntas
faith | buy the silence of the priest who knows its confessions || comprar el silencio del sacerdote que conoce sus confesiones

[guard]
# order
order | put an end to the brawls that follow every payday || acabar con las peleas que siguen a cada día de paga
order | recruit ten more sworn watchers before the winter || reclutar a diez vigilantes jurados más antes del invierno
order | close the taverns that stay open after the curfew bell || cerrar las tabernas que siguen abiertas tras el toque de queda
order | check the weights and measures of every stall before the fair || revisar las pesas y medidas de cada puesto antes de la feria
order | catch the pickpockets who work the crowd on feast days || atrapar a los carteristas que trabajan entre la multitud los días de fiesta
order | post a watcher at the road each night that travellers arrive late || apostar un vigilante en el camino cada noche en que lleguen viajeros tarde
order | put an end to the duels that the young nobles fight at dawn || acabar con los duelos que los jóvenes nobles libran al amanecer
order | settle the quarrels between the watch and the soldiers of the lord || poner fin a las disputas entre la guardia y los soldados del señor
order | keep drunken travellers from sleeping in the street || impedir que los viajeros ebrios duerman en la calle
order | arrest the poachers who set snares in the lord's coverts || detener a los furtivos que ponen lazos en los cotos del señor
order | force the gangs of youths to give up the clubs and the knives || obligar a las pandillas de jóvenes a entregar los garrotes y los cuchillos
order | write out the rules of the watch so that no recruit can claim ignorance || poner por escrito las reglas de la guardia para que ningún recluta alegue ignorancia
order | check every stranger who arrives before nightfall || registrar a todo forastero que llegue antes de anochecer
order | keep the festival crowds from spilling into the fields || evitar que las multitudes de la fiesta se desborden hacia los campos
order | bring a violent drunk to trial after three complaints || llevar a juicio a un borracho violento tras tres denuncias
order | quell the fights between rival families before somebody dies || sofocar las peleas entre familias rivales antes de que muera alguien
order | clear the beggars who block the doors of the temple || apartar a los mendigos que obstruyen las puertas del templo
order | have fire buckets and ladders ready in every street || tener cubos y escaleras contra incendios listos en cada calle
order | pursue a thief who has been seen on the roof of three houses || perseguir a un ladrón al que han visto en los tejados de tres casas
# folk
folk | train the older boys of the poor streets to carry messages for the watch || adiestrar a los chicos mayores de las calles pobres para llevar recados a la guardia
folk | pay the widows of the watchers who fell in the line of duty || pagar a las viudas de los vigilantes caídos en acto de servicio
folk | be seen to treat the poor and the rich alike || lograr que se vea que trata igual al pobre y al rico
folk | walk the streets every evening so that people feel safe || recorrer las calles cada tarde para que la gente se sienta segura
folk | win the trust of the shopkeepers in the poorest street || ganarse la confianza de los tenderos de la calle más pobre
folk | find homes for the lost children that the watch keeps picking up || encontrar hogar a los niños perdidos que la guardia recoge
folk | take the families of the jailed under its protection until the trial || poner bajo su protección a las familias de los presos hasta el juicio
# money
money | get new boots, cloaks and lanterns for the night watchers || conseguir botas, capas y faroles nuevos para los vigilantes de noche
money | win an extra month's pay for the watch at midwinter || conseguir una paga extra para la guardia en pleno invierno
money | have a share of the fines go to the watch fund || lograr que una parte de las multas vaya al fondo de la guardia
money | repair the old bell that calls the watch to arms || reparar la vieja campana que llama a las armas a la guardia
money | stop the officers from taking gifts from the merchants || impedir que los oficiales acepten regalos de los mercaderes
# land
land | build a small watch-house at the busiest crossing || construir una pequeña casa de guardia en el cruce más transitado
land | win a patch of ground by the road for a training yard || ganar un solar junto al camino para un patio de instrucción
land | clear the abandoned houses where the outlaws shelter || despejar las casas abandonadas donde se refugian los forajidos
land | keep the roads out of the settlement free of ambush || mantener libres de emboscadas los caminos que salen del lugar
land | take over the old warehouse for use as a lock-up || adueñarse del viejo almacén para usarlo como calabozo
# faith
faith | keep the sanctuary safe on the day of the great pilgrimage || mantener a salvo el santuario el día de la gran peregrinación
faith | hold a service for the fallen of the watch at the shrine || oficiar un acto por los caídos de la guardia en el santuario
faith | guard the holy relic when it is carried through the streets || custodiar la reliquia sagrada cuando recorra las calles
faith | swear the new recruits on the holy book and see that they mean it || tomar juramento a los nuevos reclutas sobre el libro sagrado y asegurarse de que lo dicen en serio
faith | make the priests agree not to shelter people the watch is seeking || lograr que los sacerdotes acepten no dar asilo a quienes busca la guardia
# secrets
secrets | find out who broke into the records house last month || descubrir quién entró en el archivo el mes pasado
secrets | learn where the stolen goods are being stored || saber dónde se guardan los bienes robados
secrets | find the source of the fake coins that have been circulating || hallar el origen de las monedas falsas que circulan
secrets | decode the signs that the thieves chalk on the doors || descifrar las señales que los ladrones marcan con tiza en las puertas
!secrets | catch an officer who sells information to the thieves || atrapar a un oficial que vende información a los ladrones
!secrets | find out which of the magistrates is paid by a gang || averiguar cuál de los magistrados cobra de una banda
!secrets | keep the true cause of a prisoner's death out of the records || mantener fuera de los registros la verdadera causa de la muerte de un preso
!secrets | watch the house of a person who is suspected but has not been charged || vigilar la casa de una persona sospechosa a la que aún no se acusa
!order | bury the report on an officer who beat a witness || enterrar el informe sobre un oficial que golpeó a un testigo

[scholars]
# secrets
secrets | translate the old charter that the lord's clerks cannot read || traducir la vieja carta que los escribientes del señor no saben leer
secrets | map the stars of the southern sky before the comet fades || cartografiar las estrellas del cielo del sur antes de que el cometa se apague
secrets | find the missing volume of a famous set of chronicles || hallar el volumen que falta de una famosa serie de crónicas
secrets | prove who really wrote a celebrated poem || demostrar quién escribió de verdad un poema célebre
secrets | catalogue the whole collection before the damp ruins it || catalogar toda la colección antes de que la humedad la arruine
secrets | explain the strange marks cut into a stone in a field || explicar las extrañas marcas talladas en una piedra de un campo
secrets | rebuild the formula of a lost medicine from its fragments || reconstruir a partir de fragmentos la fórmula de una medicina perdida
secrets | settle the question of the true date of the founding || zanjar la cuestión de la fecha real de la fundación
secrets | record the songs of the old people before they are gone || registrar las canciones de los ancianos antes de que desaparezcan
secrets | compare the three copies of the law and find where they differ || comparar las tres copias de la ley y ver en qué difieren
secrets | learn the language of a stranger who came from beyond the mountains || aprender la lengua de un extranjero llegado de más allá de las montañas
secrets | find out why a well-known book was banned || averiguar por qué prohibieron un libro muy conocido
secrets | track the changes that were made to the chronicle of the district || seguir la pista de los cambios hechos a la crónica de la comarca
secrets | watch the day the sun goes dark and compare it with the predictions || observar el día en que el sol se oscurece y compararlo con las predicciones
!secrets | steal a rival's notes before the findings are published || robar los apuntes de un rival antes de que se publiquen sus hallazgos
!secrets | keep the archive's most dangerous book out of reach of the curious || mantener el libro más peligroso del archivo fuera del alcance de los curiosos
!secrets | hide that a famous discovery was copied from another's work || ocultar que un famoso descubrimiento se copió del trabajo de otro
# folk
folk | teach the apprentices of the workshops to read and count || enseñar a leer y a contar a los aprendices de los talleres
folk | give a public lecture on the stars that the whole settlement attends || dar una conferencia pública sobre los astros a la que acuda todo el lugar
folk | answer the questions that people write to the school || responder a las preguntas que la gente escribe a la escuela
folk | find a home for the books that a dead scholar left behind || dar casa a los libros que dejó un sabio fallecido
folk | win over the villagers who think the school practises witchcraft || convencer a los aldeanos de que la escuela no practica brujería
folk | bring a famous teacher to give lessons for one season || traer a un maestro famoso para que dé clases una temporada
# money
money | sell copies of the school's best texts to travellers || vender a los viajeros copias de los mejores textos de la escuela
money | win a grant to buy ink, parchment and candles for the year || ganar una ayuda para comprar tinta, pergamino y velas durante el año
money | recover the fees that the students never paid || cobrar las matrículas que los alumnos nunca pagaron
money | pay a copyist to finish the book before the buyer leaves || pagar a un copista para que termine el libro antes de que se marche el comprador
money | stop a rival school from charging less for the same lessons || impedir que una escuela rival cobre menos por las mismas lecciones
money | find a patron to endow a chair for the study of the law || encontrar un mecenas que dote una cátedra de estudios de derecho
money | pay a debt to the stationer who threatens to sell the books || saldar una deuda con el librero que amenaza con vender los libros
# faith
faith | reconcile the old texts with the teachings of the temple || conciliar los textos antiguos con las enseñanzas del templo
faith | prove that the prophecy that frightens the people has been misread || probar que se ha leído mal la profecía que asusta a la gente
faith | translate the holy book into the common speech || traducir el libro sagrado a la lengua común
faith | rebut a preacher who says that learning is a vice || rebatir a un predicador que dice que el estudio es un vicio
faith | win the blessing of the priests for the school's new building || lograr la bendición de los sacerdotes para la nueva sede de la escuela
faith | discover the true story of the saint who is honoured here || descubrir la verdadera historia del santo al que aquí se venera
# land
land | acquire the field behind the school for the herb garden || adquirir el campo de detrás de la escuela para el huerto de hierbas
land | keep the old library from being pulled down for the sake of a road || evitar que derriben la vieja biblioteca para abrir un camino
land | secure a quiet house far from the noise for the most serious study || asegurar una casa tranquila y apartada del ruido para el estudio más serio
land | dig at the old ruin before the farmer ploughs it up || excavar en las viejas ruinas antes de que el labrador las arrase con el arado
land | have the site of an ancient battle protected from the plough || lograr que el lugar de una antigua batalla se proteja del arado
land | build an observatory on the highest ground that can be bought || construir un observatorio en el terreno más alto que se pueda comprar
# order
order | draw up the rules of the school and see them obeyed || redactar las reglas de la escuela y hacer que se cumplan
order | advise the lord on the new law of inheritance || asesorar al señor sobre la nueva ley de herencias
order | resolve the quarrel between two masters over who owns a discovery || resolver la disputa entre dos maestros sobre a quién pertenece un descubrimiento
order | introduce a single system of weights taught in every school || introducir un sistema único de pesas que se enseñe en todas las escuelas
order | have the calendar corrected so that the feasts fall on the right days || corregir el calendario para que las fiestas caigan en los días justos
order | have a student who cheated on the examination dismissed || expulsar a un alumno que hizo trampa en el examen
order | settle the order of seats at the learned disputations || fijar el orden de asientos en las disputas de los sabios
order | see the school's rulings accepted as binding by the courts || lograr que los tribunales acepten como vinculantes los dictámenes de la escuela

[popular]
# money
money | stop the bakers from cutting the loaves and keeping the price || impedir que los panaderos recorten las hogazas sin bajar el precio
money | get the tax on salt dropped before the winter || lograr que se suprima el impuesto de la sal antes del invierno
money | raise a purse for the family of a worker hurt on the job || reunir una colecta para la familia de un obrero herido en el trabajo
money | force the landlords to mend the roofs before the rains || obligar a los propietarios a arreglar los tejados antes de las lluvias
money | win a fair wage for the day labourers at harvest || conseguir un jornal justo para los braceros durante la cosecha
money | start a common fund to lend to those who cannot borrow elsewhere || crear una caja común que preste a quienes no pueden pedir en otra parte
money | make the moneylenders cut the interest on small loans || hacer que los prestamistas rebajen el interés de los préstamos pequeños
money | buy grain together and share it out among the poor streets || comprar grano entre todos y repartirlo por las calles pobres
money | end the practice of paying the poor in tokens that only one shop accepts || acabar con la costumbre de pagar a los pobres con fichas que solo admite una tienda
money | recover the wages that a builder ran off with || recuperar los jornales que un constructor se llevó al marcharse
# land
land | win the right to glean the fields after the harvest || ganar el derecho a espigar los campos tras la cosecha
land | keep the old rights of the poor to gather wood and graze a cow || mantener los viejos derechos de los pobres a recoger leña y apacentar una vaca
land | open a plot of land to grow vegetables for the whole street || abrir un terreno para cultivar hortalizas para toda la calle
land | stop the great house from closing the lane that leads to the common pasture || impedir que la casa grande cierre el callejón que lleva al pasto comunal
land | save the poor quarter from being pulled down for a grand house || salvar el barrio pobre de que lo derriben para levantar una casa suntuosa
land | claim the empty houses for families that have none || reclamar las casas vacías para las familias que no tienen ninguna
land | keep the commons open for the animals of every household || mantener abiertos los pastos comunes para los animales de todas las casas
land | have a proper road laid through the poor side of the settlement || conseguir un camino decente a través de la parte pobre del lugar
# order
order | see an unjust verdict against a neighbour reversed || lograr que se revoque un veredicto injusto contra un vecino
order | have the tax collectors stop taking more than is owed || hacer que los recaudadores dejen de cobrar más de lo debido
order | win a say in the choice of the people who judge the district || conseguir voz en la elección de quienes juzgan a la comarca
order | stop the watch from beating people held for questioning || impedir que la guardia golpee a quienes retiene para interrogar
order | bring a guilty official to answer in public || hacer que un funcionario culpable dé cuentas en público
order | have the old right of petition put back in the book of laws || recuperar en el libro de leyes el viejo derecho de petición
order | make the rich pay for the damage their servants cause || hacer que los ricos paguen los daños que causan sus criados
order | keep soldiers from lodging in the houses of the poor || evitar que los soldados se alojen en las casas de los pobres
# folk
folk | take in the families who lost their homes in the last storm || acoger a las familias que perdieron la casa en la última tormenta
folk | hold a dance for the whole settlement on the longest night || organizar un baile para todo el lugar en la noche más larga
folk | teach the poor to read in the evenings || enseñar a leer a los pobres por las tardes
folk | find work for the people who came in from the burnt villages || encontrar trabajo a la gente llegada de las aldeas quemadas
folk | nurse the sick poor who no priest or healer will visit || cuidar de los pobres enfermos a los que ningún sacerdote ni curandero visita
folk | give the returning soldiers a place at the common table || dar un sitio en la mesa común a los soldados que regresan
folk | free a debtor who is rotting in the jail || sacar de la cárcel a un deudor que se pudre allí
folk | make peace between the quarrelling neighbours of one street || hacer las paces entre los vecinos enemistados de una calle
folk | give the old and the lonely a hot meal once a week || dar a los ancianos y a los solitarios una comida caliente a la semana
folk | arrange a fair burial for a pauper whom no one claims || dar un entierro digno a un indigente al que nadie reclama
# faith
faith | have the poor's own feast restored to the calendar || restituir al calendario la fiesta propia de los pobres
faith | keep the festival of fools from being banned || evitar que se prohíba la fiesta de los locos
faith | win a chapel where the poor are not made to stand at the back || lograr una capilla donde no manden al fondo a los pobres
faith | ask the priest to bury the poor without a fee || pedir al sacerdote que entierre sin cobrar a los pobres
faith | carry the old saint's image round the streets as the poor have always done || pasear la imagen del viejo santo por las calles como siempre han hecho los pobres
faith | stop a preacher who says that poverty is a punishment || detener a un predicador que dice que la pobreza es un castigo
faith | share out the alms that the temple has been hoarding || repartir las limosnas que el templo ha ido acumulando
# secrets
secrets | find out what the lord's steward does with the poll tax || averiguar qué hace el mayordomo del señor con el impuesto por cabeza
secrets | learn which merchants are hiding grain to push up the price || saber qué mercaderes ocultan grano para subir el precio
secrets | discover who sold the names of the protesters to the watch || descubrir quién vendió a la guardia los nombres de los manifestantes
secrets | publish the names of those who bought the false weights || dar a conocer los nombres de quienes compraron las pesas falsas
!secrets | copy the key to the storehouse of the lord's grain || copiar la llave del almacén del grano del señor
!order | prepare a riot that will force the lord to listen || preparar un motín que obligue al señor a escuchar
!money | slip stolen coin into the hands of the poorest streets || hacer llegar monedas robadas a las calles más pobres

[farmers]
# land
land | clear the stones from the new field before the sowing || despedregar el campo nuevo antes de la siembra
land | fence the young orchard against the neighbours' goats || cercar el huerto joven contra las cabras de los vecinos
land | divide the common meadow fairly among the families || repartir con justicia el prado común entre las familias
land | rebuild the barn that burned before the grain comes in || reconstruir el granero que ardió antes de que entre el grano
land | get the owner to sell the strip of land that cuts the village in two || lograr que el dueño venda la franja de tierra que parte el pueblo en dos
land | plough the fallow land that the lord left idle || arar las tierras en barbecho que el señor dejó ociosas
land | keep a stranger from buying the best field and leaving it empty || impedir que un forastero compre el mejor campo y lo deje yermo
land | drain the low field that floods every spring || drenar el campo bajo que se inunda cada primavera
land | re-plant the field that the wind stripped bare || replantar el campo que el viento dejó pelado
land | win back the strip of land that was lost in a bad year || recuperar la franja de tierra que se perdió en un mal año
land | set up a drying floor where the grain can be threshed in any weather || montar una era cubierta donde trillar el grano con cualquier tiempo
land | keep the sheep from the barley || mantener las ovejas lejos de la cebada
land | stake out the boundaries of every plot before the dispute begins again || amojonar los lindes de cada parcela antes de que empiece otra disputa
land | give each young couple a plot of their own to farm || dar a cada pareja joven una parcela propia que labrar
land | protect the beehives from the great house's hunting dogs || proteger las colmenas de los perros de caza de la casa grande
# money
money | sell the wool together instead of one fleece at a time || vender la lana entre todos y no vellón a vellón
money | save enough seed grain for the next sowing || guardar grano de siembra suficiente para la próxima temporada
money | stop the buyers from lowering the price at the last minute || impedir que los compradores bajen el precio a última hora
money | pay the lord's rent in goods this year and not in coin || pagar este año la renta del señor en especie y no en moneda
money | buy a good ox that the whole village can share || comprar un buen buey que pueda compartir todo el pueblo
money | win a better price for the cheese by selling it as one brand || conseguir mejor precio por el queso vendiéndolo todos con una sola marca
money | get through the winter without selling the breeding stock || pasar el invierno sin vender el ganado de cría
money | avoid the tax on the livestock that go to the fair || librarse del impuesto sobre el ganado que va a la feria
money | get the lord to lower the share that the lord takes of every harvest || conseguir que el señor rebaje la parte que se lleva de cada cosecha
# folk
folk | find the village's best singer a place at the harvest festival || dar un sitio en la fiesta de la cosecha a quien mejor canta del pueblo
folk | keep the young from leaving for the city || evitar que los jóvenes se marchen a la ciudad
folk | help the widowed bring in the crop that they cannot reap alone || ayudar a las viudas a recoger la cosecha que no pueden segar por sí mismas
folk | build a hall where the village can meet when it rains || construir un salón donde el pueblo pueda reunirse cuando llueva
folk | welcome the families from the burned farms and give them seed || acoger a las familias de las granjas quemadas y darles semilla
folk | share the labour of the harvest so that nobody falls behind || compartir el trabajo de la siega para que nadie se retrase
folk | teach the children the old songs for the sowing and reaping || enseñar a los niños las viejas canciones de la siembra y la siega
# order
order | choose a new headman who will not take sides || elegir a un nuevo jefe del concejo que no tome partido
order | have the old law on straying cattle obeyed again || lograr que se vuelva a cumplir la vieja ley sobre el ganado extraviado
order | stop the lord's men from taking more than the customary share || impedir que la gente del señor se lleve más de la parte acostumbrada
order | settle the turns for using the oven and the press || fijar los turnos para usar el horno y el lagar
order | punish whoever has been stealing from the barns || castigar a quien ha estado robando en los graneros
order | keep the village's rules from being changed by newcomers || evitar que los recién llegados cambien las reglas del pueblo
# faith
faith | bless the fields on the old day of the year || bendecir los campos en el viejo día del año
faith | keep the last sheaf for the harvest spirit as the elders did || guardar la última gavilla para el espíritu de la cosecha como hacían los ancianos
faith | ask the priest to pray for rain || pedir al sacerdote que rece pidiendo lluvia
faith | have the shrine at the crossroads repaired by spring || reparar antes de la primavera el santuario del cruce de caminos
faith | stop the new custom of working on the day of rest || frenar la nueva costumbre de trabajar el día de descanso
faith | light the bonfires on the eve of the longest day as always || encender las hogueras en la víspera del día más largo como siempre
faith | have a stolen village bell brought home || recuperar la campana del pueblo que se llevaron
# secrets
secrets | learn who has been poisoning the cattle || saber quién ha estado envenenando el ganado
secrets | learn why the crop failed in one field and not in the next || saber por qué se perdió la cosecha en un campo y no en el de al lado
secrets | find out who is telling the buyers the harvest is poor || averiguar quién dice a los compradores que la cosecha es mala
secrets | uncover where the missing seed grain has gone || descubrir adónde ha ido el grano de siembra desaparecido
!secrets | hide the fact that the village has been selling to a smuggler || ocultar que el pueblo ha vendido a un contrabandista
!secrets | keep the lord from learning how much the village really harvested || evitar que el señor sepa cuánto cosechó de verdad el pueblo

[caravaneers]
# money
money | win the contract to carry the lord's grain to the far fairs || ganar el contrato para llevar el grano del señor a las ferias lejanas
money | buy cheap fodder for the oxen before the roads freeze || comprar forraje barato para los bueyes antes de que se hielen los caminos
money | sell the northern cloth at the price the southern fairs pay || vender el paño del norte al precio que pagan las ferias del sur
money | load every wagon with a paying cargo for the return trip || cargar cada carro con una mercancía de pago para el viaje de vuelta
money | put an end to the innkeepers who charge three times the fair price || acabar con los posaderos que cobran el triple del precio justo
money | recover the money advanced to a merchant who has vanished || recuperar el dinero adelantado a un mercader que ha desaparecido
money | share the cost of a better road guide among five companies || repartir entre cinco compañías el coste de un guía mejor para el camino
money | pay the tolls once for the whole season instead of at each post || pagar los peajes una vez para toda la temporada y no en cada puesto
money | strike a bargain with the farmers for a regular supply of salt meat || cerrar un trato con los granjeros para un suministro regular de cecina
money | demand payment in advance from the customer who failed to pay last time || exigir el pago por adelantado al cliente que no pagó la última vez
money | pick up a lucrative load of dyes before a rival company hears of it || hacerse con un cargamento muy rentable de tintes antes de que lo sepa una compañía rival
money | sell off the lame mules before they cost more than they are worth || vender las mulas cojas antes de que cuesten más de lo que valen
# order
order | keep the drivers from cheating the customers on weight || evitar que los conductores engañen a los clientes con el peso
order | agree a rule of the road for who gives way on the narrow stretches || acordar una norma del camino sobre quién cede el paso en los tramos estrechos
order | train the younger drivers before they lose a wagon || formar a los conductores jóvenes antes de que pierdan un carro
order | settle the quarrel between two companies over the best camping place || zanjar la riña entre dos compañías por el mejor lugar de acampada
order | have the toll collectors give a receipt for every payment || conseguir que los recaudadores de peaje den recibo de cada pago
order | name a single leader for the whole convoy before it sets out || nombrar un solo jefe para toda la caravana antes de que parta
order | stop strangers from joining the convoy without a guarantee || impedir que los extraños se unan a la caravana sin un aval
order | punish the driver who left a wagon behind in danger || castigar al conductor que dejó atrás un carro en peligro
order | have the customs officials agree on a single list of fees || lograr que los aduaneros acuerden una única lista de tasas
order | obtain safe-conduct papers for every driver of the company || obtener salvoconductos para todos los conductores de la compañía
# land
land | keep the best camping spot on the old route free of squatters || mantener libre de ocupantes el mejor lugar de acampada de la vieja ruta
land | build stables at the half-way stage of the long road || construir caballerizas a mitad de camino en la ruta larga
land | hold a patch of pasture where the animals can rest || asegurar un pasto donde descansen los animales
land | clear a shortcut that saves two days on the long road || abrir un atajo que ahorre dos días en el camino largo
land | buy the yard where the wagons are mended || comprar el patio donde se reparan los carros
land | find a safe place to leave the wagons for the winter || encontrar un lugar seguro donde dejar los carros durante el invierno
land | get permission to cross the lord's land in place of the long detour || lograr permiso para cruzar las tierras del señor y evitar el largo rodeo
land | rebuild the way-station that was burned by raiders || reconstruir el puesto de descanso que quemaron unos salteadores
# folk
folk | find the families of the drivers who never came home from the last trip || dar con las familias de los conductores que no volvieron del último viaje
folk | carry a priest to the settlements that have none || llevar a un sacerdote a los poblados que no tienen ninguno
folk | win a good name among the villagers along the route || ganarse buena fama entre los aldeanos de la ruta
folk | offer free passage to pilgrims for the festival || ofrecer pasaje gratuito a los peregrinos durante la fiesta
folk | take on the orphans of the road as wagon boys and girls || tomar a los huérfanos del camino como ayudantes de carro
folk | keep the company together after the death of whoever founded it || mantener unida a la compañía tras la muerte de quien la fundó
folk | win over the young people who dream of going on the road || ganarse a los jóvenes que sueñan con echarse al camino
# secrets
secrets | learn where the thieves rest between raids on the road || saber dónde descansan los ladrones entre asalto y asalto
secrets | discover how the toll collectors know what each wagon carries || descubrir cómo saben los recaudadores qué lleva cada carro
secrets | find out which customs official can be talked into leniency || averiguar a qué aduanero se puede convencer de que sea indulgente
secrets | follow the rival company's wagons to find its source of supply || seguir los carros de la compañía rival hasta dar con su fuente de suministro
secrets | chart a new route that no raider knows || trazar una ruta nueva que ningún salteador conozca
!secrets | hide contraband under the false floors of the wagons || ocultar contrabando bajo los dobles fondos de los carros
!secrets | keep the guide's debts from the other drivers || ocultar a los demás conductores las deudas del guía
# faith
faith | pay for prayers for the safe return of the convoy || pagar oraciones por el regreso a salvo de la caravana
faith | place a lamp at each shrine along the route || poner una lámpara en cada santuario de la ruta
faith | carry the holy relic to the far shrine as promised || llevar la reliquia sagrada al santuario lejano como se prometió
faith | have the wagons blessed before the first journey of the season || hacer bendecir los carros antes del primer viaje de la temporada
money | cut the cost of repairs by training one driver as a wheelwright || abaratar las reparaciones formando a un conductor como carretero
faith | keep a wayside shrine for the dead who fell on the road || cuidar un santuario junto al camino para los muertos que cayeron en la ruta

[veterans]
# money
money | claim the pensions that the crown owes to the disabled soldiers || reclamar las pensiones que la corona debe a los soldados lisiados
money | sell the captured banners to a collector before the debts fall due || vender los estandartes capturados a un coleccionista antes de que venzan las deudas
money | win a fair share of the plunder that was taken in the last war || lograr una parte justa del botín que se tomó en la última guerra
money | find paid work as guards for the veterans who have none || encontrar trabajo de guardias a los veteranos que no lo tienen
money | win the contract to guard the next big shipment of coin || ganar el contrato para escoltar el próximo gran envío de moneda
money | raise the money to bury the old comrades who died poor || reunir dinero para enterrar a los viejos camaradas que murieron pobres
money | have the unpaid wages of the garrison counted and paid || lograr que se cuenten y se paguen los sueldos atrasados de la guarnición
money | open a tavern whose profits keep the old soldiers fed || abrir una taberna cuyos beneficios mantengan a los viejos soldados
# order
order | keep the drills of the old company alive among the young || mantener vivos entre los jóvenes los ejercicios de la vieja compañía
order | win a place for the oldest soldiers at the head of every parade || conseguir un lugar para los soldados más viejos al frente de todo desfile
order | settle who commands the militia when the lord is away || decidir quién manda la milicia cuando el señor está ausente
order | have the garrison's rule of seniority respected again || hacer que se respete otra vez la regla de antigüedad de la guarnición
order | keep a hot-headed captain from picking a fight with the neighbours || impedir que un capitán impulsivo se enfrente a los vecinos
order | stop the deserters from being treated as heroes || evitar que a los desertores se les trate como a héroes
order | prevent the new officers from changing the watch's duty roster || impedir que los nuevos oficiales cambien los turnos de guardia
order | have an unjust sentence on an old comrade overturned || lograr que se anule una sentencia injusta contra un viejo camarada
order | recall the old veterans to the banner in time of need || llamar de nuevo a filas a los veteranos en caso de necesidad
order | keep the militia's weapons locked up between musters || mantener bajo llave las armas de la milicia entre una leva y otra
order | train the village youths in the use of the pike and the bow || adiestrar a los jóvenes del pueblo en el uso de la pica y el arco
order | hold the lord to the promise that was made before the battle || exigir al señor el cumplimiento de la promesa hecha antes de la batalla
# land
land | be granted the farms of the families who fled the war || obtener las granjas de las familias que huyeron de la guerra
land | build a hall for the veterans at the edge of the settlement || construir una casa para los veteranos a las afueras del lugar
land | keep the old drill ground from being sold for building || evitar que se venda el viejo campo de instrucción para edificar
land | win a field to grow food for the old soldiers || ganar un campo para cultivar alimentos para los viejos soldados
land | settle the veterans on a stretch of fallow land || asentar a los veteranos en un tramo de tierra en barbecho
land | rebuild the lookout post on the road that leads out of the district || reconstruir el puesto de vigía del camino que sale de la comarca
land | fence off the graves of the fallen so no one ploughs them || cercar las tumbas de los caídos para que ningún arado las toque
land | claim the old camp as a home for the lame || reclamar el viejo campamento como hogar de los lisiados
# folk
folk | find a spouse for each soldier who came home without one || buscar pareja a cada soldado que volvió solo
folk | teach the children that a good soldier keeps a promise || enseñar a los niños que un buen soldado cumple su palabra
folk | open a house for the soldiers who cannot go home || abrir una casa para los soldados que no pueden volver al hogar
folk | win back the respect of the townsfolk after a night of brawling || recuperar el respeto de la gente tras una noche de peleas
folk | hold a feast on the anniversary of the great victory || celebrar un banquete en el aniversario de la gran victoria
folk | care for the orphans of the soldiers who fell || cuidar de los huérfanos de los soldados caídos
folk | tell the true story of the battle to the children || contar a los niños la verdadera historia de la batalla
folk | take the sick and those who came back broken in mind into the care of the veterans || acoger al cuidado de los veteranos a los enfermos y a los que volvieron con la mente quebrada
# faith
faith | carve the names of the fallen of the last campaign into a stone || grabar en una piedra los nombres de los caídos de la última campaña
faith | hold a vigil for the fallen on the eve of the great feast || guardar una vigilia por los caídos en la víspera de la gran fiesta
faith | keep the war god's shrine from being abandoned || evitar que abandonen el santuario del dios de la guerra
faith | have the sword of a famous captain blessed and kept in the temple || hacer bendecir la espada de un capitán famoso y guardarla en el templo
faith | bring home the bones of the fallen from the old battlefield || traer a casa los huesos de los caídos del antiguo campo de batalla
faith | have the names of the dead called out at every feast || lograr que en cada fiesta se pronuncien los nombres de los muertos
faith | keep the soldiers' chapel open to anyone who wants to pray || mantener abierta la capilla de los soldados para quien quiera rezar
# secrets
secrets | unmask whoever handed the garrison's plans to the enemy || desenmascarar a quien entregó al enemigo los planes de la guarnición
secrets | learn what happened to the company that vanished on the march || saber qué fue de la compañía que desapareció durante la marcha
secrets | find out who profited from the army's missing supplies || averiguar quién se benefició de los suministros desaparecidos del ejército
secrets | recover the war records that the clerks hid || recuperar los registros de guerra que ocultaron los escribientes
secrets | learn who really gave the order on the day of the disaster || saber quién dio de verdad la orden el día del desastre
!secrets | keep the old captain's cowardice from becoming known || evitar que se sepa la cobardía del viejo capitán
!order | watch the lord's new recruits for signs of disloyalty || vigilar a los nuevos reclutas del señor por si hay indicios de deslealtad

[household]
# order
order | see that the new cook is given the keys to the pantry || conseguir que a la nueva cocinera se le confíen las llaves de la despensa
order | draw up a fair roster for the long nights of the feast || fijar un reparto justo de turnos para las largas noches de la fiesta
order | have the quarrelling maids and grooms separated before the guests arrive || separar a las criadas y los mozos de cuadra que riñen antes de que lleguen los invitados
order | keep the heir's tutor from being replaced by the steward's nephew || evitar que el sobrino del mayordomo reemplace al preceptor del heredero
order | decide who sits where at the great dinner || decidir quién se sienta dónde en la gran cena
order | stop a footman from carrying tales to the neighbours || impedir que un lacayo lleve chismes a los vecinos
order | have the new rules of the house read out and obeyed || hacer que se proclamen y se cumplan las nuevas normas de la casa
order | keep the household from taking sides in the family quarrel || evitar que el servicio tome partido en la disputa familiar
order | secure an agreement for the housekeeper's succession || asegurar un acuerdo sobre la sucesión de la ama de llaves
!order | have a rival servant accused of theft || conseguir que acusen de robo a un criado rival
!order | silence the maid who saw who left the garden at night || acallar a la criada que vio quién salió del jardín de noche
# money
money | have the household's wages paid before the feast, not after || cobrar los salarios de la casa antes de la fiesta y no después
money | find a cheaper supplier of candles and wine || encontrar un proveedor más barato de velas y vino
money | stop the steward from selling the old furniture || impedir que el mayordomo venda los muebles antiguos
money | win a raise for the cook who has fed the house for twenty years || conseguir un aumento para la cocinera que lleva veinte años alimentando a la casa
money | save enough from the wages to buy a small plot || ahorrar de los salarios lo bastante para comprar un pequeño terreno
money | pay off the tailor who threatens to stop supplying the household || saldar la cuenta del sastre que amenaza con dejar de servir a la casa
money | have the master pay the bills that have piled up || lograr que el amo pague las cuentas que se han acumulado
money | win a share of the tips that the guests leave || conseguir una parte de las propinas que dejan los invitados
money | cut the waste in the kitchen before the accounts are reviewed || recortar el despilfarro de la cocina antes de que revisen las cuentas
!money | sell the family's old silver in secret and replace it with plate || vender en secreto la antigua plata de la familia y sustituirla por una imitación
!money | skim a little from every purchase the house makes || quedarse con un poco de cada compra que hace la casa
# folk
folk | make the new servants feel welcome in the house || lograr que los nuevos criados se sientan bien recibidos en la casa
folk | arrange a wedding between two servants of the house || organizar una boda entre dos criados de la casa
folk | find a school place for the child of the laundress || conseguir plaza en una escuela para el hijo de la lavandera
folk | win the love of the young heirs of the house || ganarse el cariño de los jóvenes herederos de la casa
folk | host a day on which the servants dine at the family's table || organizar un día en que los criados cenen en la mesa de la familia
folk | find a place for the old gardener who can no longer work || buscar un sitio para el viejo jardinero que ya no puede trabajar
folk | teach the kitchen boy to read and write || enseñar a leer y escribir al pinche de cocina
folk | nurse the old master through the last illness || cuidar al viejo amo durante su última enfermedad
# land
land | win the right to live in the cottage at the end of the garden || conseguir el derecho a vivir en la casita del fondo del jardín
land | keep the kitchen garden from being turned into a lawn || evitar que el huerto de la cocina se convierta en un césped
land | secure the best rooms in the east wing for the senior servants || asegurar las mejores habitaciones del ala este para los criados veteranos
land | rebuild the roof of the servants' quarters before the rains || reparar el tejado de las dependencias del servicio antes de las lluvias
# faith
faith | keep the household's lamp burning at the family shrine || mantener encendida la lámpara de la casa en el altar familiar
faith | have a priest called to bless the new-born child of the house || hacer venir a un sacerdote para bendecir al recién nacido de la casa
faith | make sure the family attends every service in the right order || conseguir que la familia asista a todos los oficios en el orden debido
faith | have the saint of the house honoured on the saint's day || lograr que se honre al santo de la casa en su día
faith | keep the old superstitions about the house from dying out || evitar que mueran las viejas supersticiones sobre la casa
faith | arrange the funeral of the old master as was asked of the family || organizar el funeral del viejo amo como se pidió a la familia
# secrets
secrets | learn which guest is stealing the small silver spoons || saber qué invitado roba las cucharillas de plata
secrets | find out what the visitors say when they think the servants are deaf || averiguar qué dicen los visitantes cuando creen que el servicio es sordo
secrets | discover why the cellar door is always locked || descubrir por qué la puerta de la bodega siempre está cerrada
secrets | learn who has been leaving the notes under the pillows || saber quién deja las notas bajo las almohadas
!secrets | read the letters that come for the lady of the house || leer las cartas que llegan para la señora de la casa
!secrets | find out who the master meets in the night || averiguar con quién se ve el amo por la noche
!secrets | keep the cook's affair with a groom out of the house's talk || evitar que el romance de la cocinera con un mozo llegue a las habladurías
!secrets | take the blame for the missing jewel away from the steward || descargar al mayordomo de la culpa por la joya desaparecida
!land | move a trusted cousin into the empty rooms above the stables || instalar a un primo de confianza en las habitaciones vacías sobre las caballerizas
!order | arrange that the steward is blamed for the debts of the master || lograr que se culpe al mayordomo de las deudas del amo

[burghers]
# money
money | get the tax on trade split fairly between the large and the small shops || repartir con justicia el impuesto sobre el comercio entre las tiendas grandes y las pequeñas
money | build a common fund to rebuild after the next fire || crear un fondo común para reconstruir tras el próximo incendio
money | win a charter that lets the city set its own tolls || ganar una carta que permita a la ciudad fijar sus propios peajes
money | settle the city's debt to the lender before the interest doubles it || saldar la deuda de la ciudad con el prestamista antes de que el interés la duplique
money | pay the city's soldiers from the burghers' own purse and win a say over them || pagar a los soldados de la ciudad con la bolsa de los burgueses y ganar voz sobre ellos
money | see the guilds' dues collected in a single payment || lograr que las cuotas de los gremios se cobren en un solo pago
money | open the strongroom of the city treasury to an audit || someter a una auditoría el arca de la tesorería de la ciudad
money | buy up the city's debts from the foreign bankers || comprar las deudas de la ciudad a los banqueros extranjeros
money | fix a fair price for the standard loaf and stand by it || fijar un precio justo para la hogaza común y mantenerlo
money | win a right to coin the small change that the city lacks || conseguir el derecho de acuñar la calderilla que falta en la ciudad
# order
order | have the council meet in public and publish what it decides || lograr que el concejo se reúna en público y publique lo que decide
order | name a single magistrate to rule on disputes between traders || nombrar a un solo magistrado que resuelva los pleitos entre comerciantes
order | see that no great house escapes the city's taxes || conseguir que ninguna casa grande se libre de los impuestos de la ciudad
order | draw up a code of the streets about noise, rubbish and fire || redactar un código de las calles sobre ruido, basura y fuego
order | limit how many offices one family may hold || limitar cuántos cargos puede ocupar una misma familia
order | have the city's seal given only on the vote of the council || conseguir que el sello de la ciudad solo se dé por voto del concejo
order | keep strangers from setting up shops without leave || impedir que los forasteros abran tiendas sin permiso
order | insist that every great household pay for the watch in its own street || exigir que cada casa grande pague la guardia de su propia calle
order | settle the quarrel between the old families and the new rich || zanjar el pleito entre las familias antiguas y los nuevos ricos
order | put the keys of the strongbox in more than one hand || poner las llaves del arca en más de una mano
order | demand that the lord confirm the old privileges of the city || exigir que el señor confirme los viejos privilegios de la ciudad
# folk
folk | found a school in the city that does not charge the poor || fundar en la ciudad una escuela que no cobre a los pobres
folk | give the city a proper bell and a clock || dotar a la ciudad de una buena campana y un reloj
folk | put on a pageant that tells the story of the city's founding || montar un desfile que cuente la fundación de la ciudad
folk | clear the beggars from the great street without cruelty || sacar a los mendigos de la calle mayor sin crueldad
folk | win the loyalty of the apprentices who riot each spring || ganarse la lealtad de los aprendices que se amotinan cada primavera
folk | host the envoys of a friendly city with all due honour || recibir con todos los honores a los enviados de una ciudad amiga
folk | build almshouses for the old of the guilds || construir hospicios para los ancianos de los gremios
folk | fit street lamps along the poorest streets || poner faroles en las calles más pobres
# land
land | have the empty lots inside the city sold and built upon || conseguir que se vendan y se edifiquen los solares vacíos de la ciudad
land | stop the great houses from closing streets that were always open || impedir que las casas grandes cierren calles que siempre estuvieron abiertas
land | clear the slum that has grown against the oldest houses || despejar el barrio miserable que ha crecido junto a las casas más antiguas
land | give the city a public garden where the burghers may walk || dar a la ciudad un jardín público donde paseen los burgueses
land | reclaim the street that a great house built over || reclamar la calle sobre la que construyó una casa grande
land | claim the waste ground outside the city for new workshops || reclamar los terrenos baldíos de las afueras para nuevos talleres
land | keep the lord's builders out of the old quarter || mantener a los constructores del señor fuera del barrio viejo
# faith
faith | pay for a great church that will make the city famous || pagar una gran iglesia que haga famosa a la ciudad
faith | keep the city's patron saint's day above all other festivals || mantener el día del santo patrón de la ciudad por encima de las demás fiestas
faith | win a bishop's blessing for the burghers' new hall || ganar la bendición de un obispo para el nuevo salón de los burgueses
faith | have a chapel for each of the guilds in the great church || lograr una capilla para cada gremio en la gran iglesia
faith | bring a famous preacher to the city for the feast || traer a un famoso predicador a la ciudad para la fiesta
faith | keep the temple's property out of the city's tax rolls || mantener los bienes del templo fuera de los registros de impuestos de la ciudad
# secrets
secrets | find out who among the councillors sells votes || averiguar qué concejales venden su voto
secrets | learn how much the great houses really owe the city || saber cuánto deben de verdad las casas grandes a la ciudad
secrets | find the missing pages of the register of the city || encontrar las páginas que faltan del registro de la ciudad
secrets | uncover who has been forging the city's weights || descubrir quién falsifica las pesas de la ciudad
!secrets | learn what the lord's agents say in the council || enterarse de lo que dicen en el concejo los agentes del señor
!secrets | keep the true cost of the new hall out of the public accounts || mantener el coste real del nuevo salón fuera de las cuentas públicas
!secrets | buy the silence of the clerk who found the error in the accounts || comprar el silencio del escribiente que halló el error en las cuentas
money | agree a fair share of the profits with the foreign traders who use the city || acordar un reparto justo de beneficios con los comerciantes extranjeros que usan la ciudad

[court]
# order
order | see its patron named chief minister before the new session of the court || ver nombrado primer ministro a su patrón antes de la nueva sesión de la corte
order | have the sovereign's confessor replaced with someone more friendly || lograr que el confesor del soberano sea sustituido por alguien más afín
order | keep the rival party from seating one of its own on the council || impedir que el bando rival coloque a uno de los suyos en el consejo
order | win the right to bring petitioners before the sovereign || ganar el derecho de presentar a los suplicantes ante el soberano
order | reform the order of precedence in its own favour || reformar el orden de precedencia a su favor
order | see a hostile general recalled from the field || conseguir que se llame del frente a un general hostil
order | secure a seat on the royal council for a new ally || asegurar un puesto en el consejo real para un nuevo aliado
order | win the post of master of ceremonies for the next coronation || ganar el cargo de maestro de ceremonias en la próxima coronación
order | have the new law of succession drafted by its own lawyers || lograr que sus propios juristas redacten la nueva ley de sucesión
order | stop an unwelcome treaty before the envoys sign it || frenar un tratado inconveniente antes de que lo firmen los enviados
order | have the chancellor's seal used only with its consent || conseguir que el sello del canciller solo se use con su consentimiento
order | win a pardon for a friend condemned for treason || obtener el indulto de un amigo condenado por traición
!order | have a rival minister blamed for the last disaster || hacer que culpen a un ministro rival del último desastre
!order | keep a scandal from reaching the sovereign's ears || evitar que un escándalo llegue a oídos del soberano
!order | arrange for a rival's appointment to be quietly lost in the post || lograr que el nombramiento de un rival se extravíe sin ruido por el camino
# money
money | win the farm of the salt tax for the next ten years || ganar el arrendamiento del impuesto de la sal por diez años más
money | have the debts of the crown to its supporters paid first || conseguir que se paguen primero las deudas de la corona con sus partidarios
money | win the contract to coin the realm's small change || ganar el contrato para acuñar la calderilla del reino
!money | see the court's expenses cut and its own pensions spared || lograr que se recorten los gastos de la corte y se respeten sus pensiones
money | gain a monopoly of the court's supplies of cloth and wine || obtener el monopolio del suministro de paños y vinos para la corte
money | win a loan for the crown that makes the lender a friend || conseguir un préstamo para la corona que convierta al prestamista en amigo
!money | have the fines of a disgraced family given to its own treasury || lograr que las multas de una familia en desgracia vayan a su propia tesorería
!money | divert the money for the army's winter quarters into a private chest || desviar el dinero de los cuarteles de invierno del ejército hacia un cofre privado
!money | arrange the quiet sale of a minor office to the highest bidder || organizar la venta discreta de un cargo menor al mejor postor
# folk
folk | find a famous musician to play at the sovereign's birthday || encontrar un músico famoso para que toque en el cumpleaños del soberano
folk | arrange a hunt at which the court meets the leading families of the district || organizar una cacería en la que la corte conozca a las familias principales de la comarca
folk | win the goodwill of the common people by feeding them on feast days || ganarse la simpatía del pueblo dándole de comer en los días de fiesta
folk | host a grand ball that will be talked about for a year || dar un gran baile del que se hable durante un año
folk | find places at court for the younger sons of loyal houses || buscar plaza en la corte para los hijos menores de las casas leales
folk | reconcile two great families whose quarrel divides the court || reconciliar a dos grandes familias cuya disputa divide la corte
folk | welcome the envoys of a distant kingdom with a banquet || recibir con un banquete a los enviados de un reino lejano
# land
land | win the grant of a rich estate that has no heir || lograr la concesión de una rica finca sin heredero
land | have the crown's hunting forest opened to its friends || conseguir que el coto real de caza se abra a sus amigos
land | win the governorship of a rich province for a favourite || ganar el gobierno de una provincia rica para un favorito
land | keep the royal lands from being divided between the heirs || impedir que las tierras reales se repartan entre los herederos
# faith
faith | see a loyal priest named confessor of the whole court || ver a un sacerdote leal nombrado confesor de toda la corte
faith | have a day of prayer proclaimed for the sovereign's recovery || lograr que se proclame un día de oración por la recuperación del soberano
faith | win the blessing of the church for a controversial marriage || ganar la bendición de la iglesia para un matrimonio polémico
faith | keep a rival's chapel from being the court's favourite || impedir que la capilla de un rival sea la favorita de la corte
faith | bring a relic to the court for the coronation || llevar una reliquia a la corte para la coronación
faith | have the sovereign take the oath in its own temple || conseguir que el soberano preste juramento en su propio templo
# secrets
secrets | discover who is writing the verses that mock the sovereign || descubrir quién escribe los versos que se burlan del soberano
secrets | learn the real terms of the secret treaty || conocer las condiciones reales del tratado secreto
secrets | find out which minister is selling secrets to the neighbouring crown || averiguar qué ministro vende secretos a la corona vecina
secrets | find the lost will of the old sovereign || encontrar el testamento perdido del viejo soberano
secrets | uncover who forged the signature on the order of arrest || descubrir quién falsificó la firma de la orden de arresto
secrets | learn what the chancellor keeps in the locked cabinet || saber qué guarda el canciller en el gabinete cerrado
!secrets | open the letters of the foreign envoys before they are delivered || abrir las cartas de los enviados extranjeros antes de entregarlas
!secrets | pay a page to carry whispers from the private rooms || pagar a un paje para que traiga murmullos de las salas privadas
!secrets | bribe a physician to say how long the sovereign has to live || sobornar a un médico para que diga cuánto tiempo le queda al soberano
"""


def _goal(line: str) -> NewGoal:
    head, rest = line.split(" | ", 1)
    english, spanish = _pair(rest)
    return head.startswith("!"), head.lstrip("!").strip(), english, spanish


GOAL_BLOCKS: dict[str, list[NewGoal]] = {
    kind: [_goal(line) for line in lines] for kind, lines in _split(GOALS_TEXT).items()
}


# (theme, English, Spanish)
Goal = tuple[str, str, str]

GOALS: dict[str, list[Goal]] = {}

GOALS["guild"] = [
    (
        "money",
        "set one price for every workshop before the next fair",
        "fijar un precio único para todos los talleres antes de la próxima feria",
    ),
    (
        "money",
        "keep outsiders from selling cheap goods in the market",
        "impedir que los forasteros vendan género barato en el mercado",
    ),
    (
        "order",
        "pass a rule that only members may take on apprentices",
        "lograr una norma que reserve a los socios el tomar aprendices",
    ),
    (
        "land",
        "buy the sites of the workshops before their price rises",
        "comprar los solares de los talleres antes de que suban de precio",
    ),
    (
        "folk",
        "win a seat where the rules of the place are made",
        "conseguir un puesto donde se dictan las normas del lugar",
    ),
    (
        "money",
        "recover the tools that were seized for an old debt",
        "recuperar las herramientas embargadas por una vieja deuda",
    ),
    (
        "secrets",
        "learn how a rival workshop makes its best work",
        "averiguar cómo hace su mejor obra un taller rival",
    ),
    (
        "folk",
        "raise a hall for the guild before the year is out",
        "levantar una sede para el gremio antes de que acabe el año",
    ),
    (
        "faith",
        "make the guild's patron day a holiday for everybody",
        "lograr que el día del patrón del gremio sea fiesta para todos",
    ),
    (
        "money",
        "force the merchants to pay the old price for finished work",
        "obligar a los mercaderes a pagar el precio de siempre por la obra acabada",
    ),
]

GOALS["merchants"] = [
    (
        "money",
        "buy up the whole stock of one trade before the season",
        "acaparar todo el género de un oficio antes de la temporada",
    ),
    (
        "money",
        "win the contract to supply the settlement through the winter",
        "conseguir el contrato de abastecer el lugar durante el invierno",
    ),
    (
        "land",
        "take over the best sites along the main road",
        "hacerse con los mejores solares junto al camino principal",
    ),
    (
        "order",
        "have the tolls lowered for its own caravans",
        "lograr que bajen los peajes para sus caravanas",
    ),
    (
        "money",
        "call in the debts of three smaller traders at once",
        "reclamar a la vez las deudas de tres comerciantes menores",
    ),
    (
        "secrets",
        "learn what a rival company has paid for its next cargo",
        "averiguar cuánto ha pagado una compañía rival por su próximo cargamento",
    ),
    (
        "folk",
        "see one of its own named to the body that rules the market",
        "ver a uno de los suyos en el cuerpo que manda en el mercado",
    ),
    (
        "money",
        "ruin a rival's good name before the next big sale",
        "arruinar el buen nombre de un rival antes de la próxima gran venta",
    ),
    ("land", "buy the warehouses that stand empty", "comprar los almacenes que están vacíos"),
    (
        "money",
        "agree one exchange rate for foreign coin and make it stick",
        "acordar un cambio único para la moneda extranjera e imponerlo",
    ),
]

GOALS["noble"] = [
    (
        "land",
        "win back the lands lost in an old lawsuit",
        "recuperar las tierras perdidas en un viejo pleito",
    ),
    (
        "order",
        "see an heir of the house confirmed before the year ends",
        "ver confirmado a un heredero de la casa antes de que acabe el año",
    ),
    (
        "folk",
        "arrange a marriage that brings the house a better name",
        "concertar un matrimonio que dé a la casa mejor nombre",
    ),
    ("order", "keep the ruling seat inside the family", "mantener el mando dentro de la familia"),
    (
        "money",
        "have the house's old tax exemption recognised again",
        "lograr que vuelva a reconocerse la antigua exención de impuestos de la casa",
    ),
    (
        "secrets",
        "find the papers that prove an old claim",
        "encontrar los papeles que prueban un viejo derecho",
    ),
    (
        "land",
        "close the common paths that cross the house's fields",
        "cerrar los caminos comunes que cruzan las tierras de la casa",
    ),
    (
        "faith",
        "have the house's founder honoured with a feast day",
        "conseguir que se honre al fundador de la casa con una fiesta",
    ),
    (
        "folk",
        "bring the best apprentices into the house's service",
        "llevar a los mejores aprendices al servicio de la casa",
    ),
    (
        "order",
        "put one of its own at the head of the guard",
        "poner a uno de los suyos al frente de la guardia",
    ),
]

GOALS["temple"] = [
    (
        "faith",
        "finish the new sanctuary before the feast of the dead",
        "terminar el nuevo santuario antes de la fiesta de los difuntos",
    ),
    (
        "faith",
        "bring back to worship the families who stopped coming",
        "devolver al culto a las familias que dejaron de venir",
    ),
    (
        "order",
        "have the order's calendar adopted for market days",
        "conseguir que el calendario de la orden rija los días de mercado",
    ),
    (
        "money",
        "collect the tithes that are three years overdue",
        "cobrar los diezmos atrasados desde hace tres años",
    ),
    (
        "land",
        "keep the order's fields out of the hands of lenders",
        "librar las tierras de la orden de los prestamistas",
    ),
    (
        "folk",
        "open a house for the sick and the old before winter",
        "abrir una casa para enfermos y ancianos antes del invierno",
    ),
    (
        "secrets",
        "recover a book that went missing in the last generation",
        "recuperar un libro que se perdió en la generación pasada",
    ),
    (
        "faith",
        "put down a preacher who teaches against the order",
        "acallar a un predicador que enseña contra la orden",
    ),
    (
        "order",
        "see the order's oaths accepted in the courts",
        "lograr que los tribunales admitan los juramentos de la orden",
    ),
    (
        "folk",
        "settle a feud between two families before the next feast",
        "poner fin a una enemistad entre dos familias antes de la próxima fiesta",
    ),
]

GOALS["criminal"] = [
    (
        "money",
        "control every game of chance before the next fair",
        "controlar todos los juegos de azar antes de la próxima feria",
    ),
    (
        "order",
        "get one of its own out of the cells before the trial",
        "sacar a uno de los suyos del calabozo antes del juicio",
    ),
    (
        "money",
        "take the protection money of the market stalls",
        "quedarse con el dinero de la protección de los puestos del mercado",
    ),
    (
        "secrets",
        "find out who has been informing on its shipments",
        "descubrir quién ha estado delatando sus cargamentos",
    ),
    (
        "land",
        "take over the empty houses at the edge of the settlement",
        "ocupar las casas vacías de las afueras",
    ),
    (
        "money",
        "move a cargo of stolen goods before it can be traced",
        "dar salida a un cargamento robado antes de que lo rastreen",
    ),
    (
        "folk",
        "win the poor of one street away from the watch",
        "ganarse a los pobres de una calle frente a la guardia",
    ),
    ("order", "put one of the watch on its payroll", "meter a uno de la guardia en su nómina"),
    (
        "secrets",
        "get hold of a ledger that names its friends",
        "hacerse con un libro de cuentas que nombra a sus amigos",
    ),
    (
        "money",
        "force a rival band out of the night trade",
        "echar a una banda rival del negocio de la noche",
    ),
]

GOALS["guard"] = [
    (
        "order",
        "stop the thefts that began this season",
        "acabar con los robos que empezaron esta temporada",
    ),
    (
        "order",
        "have the night patrols doubled before the fair",
        "lograr que se doblen las rondas de noche antes de la feria",
    ),
    (
        "money",
        "win back the pay that was cut last year",
        "recuperar la paga que se recortó el año pasado",
    ),
    (
        "order",
        "catch whoever has been breaking the locks of the stores",
        "dar con quien ha estado forzando las cerraduras de los almacenes",
    ),
    (
        "folk",
        "make the settlement trust the watch again",
        "lograr que el lugar vuelva a fiarse de la guardia",
    ),
    (
        "secrets",
        "find out who sells the watch's rounds to outsiders",
        "averiguar quién vende a forasteros las rondas de la guardia",
    ),
    (
        "land",
        "get a proper barracks built at the edge of the settlement",
        "conseguir que se construya un cuartel digno en las afueras",
    ),
    (
        "order",
        "keep armed strangers out of the market",
        "mantener a los forasteros armados fuera del mercado",
    ),
    (
        "faith",
        "have the watch's fallen honoured every year",
        "conseguir que se honre cada año a los caídos de la guardia",
    ),
    (
        "order",
        "arrest somebody whom everyone knows and nobody names",
        "detener a alguien a quien todos conocen y nadie nombra",
    ),
]

GOALS["scholars"] = [
    (
        "secrets",
        "decipher a text that nobody here has been able to read",
        "descifrar un texto que nadie de aquí ha podido leer",
    ),
    (
        "secrets",
        "copy a book before its owner takes it away",
        "copiar un libro antes de que su dueño se lo lleve",
    ),
    (
        "folk",
        "open a school for the children of the poor",
        "abrir una escuela para los hijos de los pobres",
    ),
    (
        "money",
        "obtain a patron who will pay for one more year of study",
        "conseguir un mecenas que pague otro año de estudio",
    ),
    (
        "faith",
        "prove that an old miracle had a natural cause",
        "demostrar que un viejo milagro tuvo una causa natural",
    ),
    (
        "land",
        "keep the site of its work from being sold",
        "evitar que se venda el lugar donde trabaja",
    ),
    (
        "secrets",
        "recover the notes of a master who died without heirs",
        "recuperar los apuntes de un maestro que murió sin herederos",
    ),
    (
        "order",
        "be allowed to advise on the rules that the settlement makes",
        "que se le permita aconsejar sobre las normas que dicta el lugar",
    ),
    (
        "secrets",
        "learn who has been tearing pages out of the records",
        "descubrir quién arranca páginas de los registros",
    ),
    (
        "money",
        "sell its maps and almanacs to every traveller",
        "vender sus mapas y almanaques a todo viajero",
    ),
]

GOALS["popular"] = [
    (
        "money",
        "force the price of bread down before winter",
        "bajar el precio del pan antes del invierno",
    ),
    (
        "land",
        "open the closed common land to everyone again",
        "volver a abrir a todos las tierras comunales cerradas",
    ),
    (
        "order",
        "get the unfair fines of the last year cancelled",
        "lograr que se anulen las multas injustas del año pasado",
    ),
    (
        "folk",
        "choose one of its own to speak for the poor",
        "elegir a uno de los suyos para hablar en nombre de los pobres",
    ),
    (
        "money",
        "have the rents of the poorest houses lowered",
        "lograr que bajen los alquileres de las casas más pobres",
    ),
    (
        "order",
        "free the people who were jailed after the last protest",
        "liberar a los encarcelados tras la última protesta",
    ),
    (
        "secrets",
        "make public how the settlement's money is spent",
        "hacer público en qué se gasta el dinero del lugar",
    ),
    (
        "folk",
        "set up a common kitchen before the cold comes",
        "montar una cocina común antes de que llegue el frío",
    ),
    ("faith", "stop the rich from ending a festival", "evitar que los ricos acaben con una fiesta"),
    (
        "land",
        "stop the eviction of the families on one street",
        "detener el desahucio de las familias de una calle",
    ),
]

GOALS["farmers"] = [
    ("land", "keep the common pasture from being fenced", "evitar que cierren el pasto comunal"),
    (
        "money",
        "agree a fair price for the next harvest before the buyers arrive",
        "pactar un precio justo para la próxima cosecha antes de que lleguen los compradores",
    ),
    (
        "land",
        "settle a boundary quarrel that has lasted two generations",
        "zanjar una disputa de lindes que dura dos generaciones",
    ),
    ("folk", "build a shared store for the winter", "construir un almacén común para el invierno"),
    (
        "order",
        "have the village's old rule on water use obeyed again",
        "lograr que vuelva a cumplirse la vieja norma sobre el uso del agua",
    ),
    (
        "money",
        "pay off the debt that all the families owe to one lender",
        "saldar la deuda que todas las familias tienen con un mismo prestamista",
    ),
    (
        "faith",
        "hold the harvest feast on the old day, not the new one",
        "celebrar la fiesta de la cosecha en el día de siempre y no en el nuevo",
    ),
    (
        "folk",
        "take on newcomers without losing the village's customs",
        "acoger a los recién llegados sin perder las costumbres del pueblo",
    ),
    (
        "land",
        "buy the field that its owner wants to sell to a stranger",
        "comprar el campo que su dueño quiere vender a un forastero",
    ),
    (
        "secrets",
        "find out who has been moving the boundary stones",
        "descubrir quién mueve los mojones",
    ),
]

GOALS["caravaneers"] = [
    (
        "money",
        "win the right to unload first at the market",
        "ganar el derecho a descargar primero en el mercado",
    ),
    (
        "order",
        "have the tolls on the main road lowered",
        "lograr que bajen los peajes del camino principal",
    ),
    (
        "land",
        "get a safe camping ground near the post",
        "conseguir un lugar seguro para acampar junto al puesto",
    ),
    (
        "money",
        "keep the price of fodder from rising before the big caravans",
        "evitar que suba el forraje antes de las grandes caravanas",
    ),
    (
        "secrets",
        "learn which routes the bandits have been using",
        "averiguar qué rutas han usado los bandidos",
    ),
    (
        "order",
        "hire guards that will not run at the first arrow",
        "contratar guardias que no huyan a la primera flecha",
    ),
    (
        "money",
        "agree one rate for carrying goods and make every driver keep it",
        "acordar una tarifa única de transporte y hacer que todos la respeten",
    ),
    (
        "folk",
        "be paid fairly for the last three shipments",
        "cobrar lo justo por los tres últimos envíos",
    ),
    (
        "secrets",
        "find out who tells the bandits when a rich caravan leaves",
        "saber quién avisa a los bandidos cuando sale una caravana rica",
    ),
    (
        "land",
        "keep the best wells for those who drive the oldest routes",
        "reservar los mejores pozos para quienes recorren las rutas más antiguas",
    ),
]

GOALS["veterans"] = [
    (
        "money",
        "be paid the arrears that were promised after the last campaign",
        "cobrar los atrasos prometidos tras la última campaña",
    ),
    (
        "order",
        "have the oldest soldiers excused from the night watch",
        "lograr que los soldados más viejos queden libres de la guardia nocturna",
    ),
    (
        "folk",
        "get a pension for the widows of the fallen",
        "conseguir una pensión para las viudas de los caídos",
    ),
    (
        "order",
        "keep a young officer from changing the old drills",
        "evitar que un joven oficial cambie los viejos ejercicios",
    ),
    (
        "secrets",
        "find out who sold the garrison's orders to the other side",
        "averiguar quién vendió las órdenes de la guarnición al otro bando",
    ),
    (
        "faith",
        "raise a stone for the dead of the last siege",
        "levantar una piedra por los muertos del último asedio",
    ),
    (
        "land",
        "be granted the fields that were promised in lieu of pay",
        "recibir los campos prometidos en lugar de paga",
    ),
    (
        "order",
        "stop the newest recruits from being posted to the safest walls",
        "impedir que los reclutas más nuevos sean destinados a los muros más seguros",
    ),
    (
        "money",
        "recover the chest of pay that went missing on the road",
        "recuperar el cofre de la paga que desapareció en el camino",
    ),
    (
        "folk",
        "see a respected sergeant promoted at last",
        "ver por fin ascendido a un sargento respetado",
    ),
]

GOALS["household"] = [
    (
        "order",
        "keep a favourite steward from being dismissed",
        "evitar que despidan a un mayordomo apreciado",
    ),
    (
        "money",
        "see the household's wages paid on time again",
        "conseguir que vuelvan a pagarse a tiempo los salarios de la casa",
    ),
    (
        "secrets",
        "find out who is copying the household's letters",
        "descubrir quién copia las cartas de la casa",
    ),
    (
        "folk",
        "arrange a marriage into a family of better standing",
        "concertar un matrimonio con una familia de mejor posición",
    ),
    (
        "land",
        "keep the best rooms of the house for its own",
        "conservar las mejores estancias de la casa para los suyos",
    ),
    (
        "order",
        "have a trusted cousin named to look after the accounts",
        "lograr que se nombre a un primo de confianza para llevar las cuentas",
    ),
    (
        "money",
        "stop the sale of the household's old silver",
        "impedir la venta de la vieja plata de la casa",
    ),
    (
        "faith",
        "keep the household's old rites from being dropped",
        "evitar que se abandonen los viejos ritos de la casa",
    ),
    (
        "secrets",
        "learn what the head of the house intends to do about the inheritance",
        "saber qué piensa hacer con la herencia quien manda en la casa",
    ),
    (
        "folk",
        "win the favour of the person who really decides",
        "ganarse el favor de quien de verdad decide",
    ),
]

GOALS["burghers"] = [
    (
        "money",
        "pay for new paving of the main streets before the rains",
        "pagar el nuevo empedrado de las calles principales antes de las lluvias",
    ),
    (
        "order",
        "have the city's rules written down where everyone can read them",
        "lograr que las normas de la ciudad se escriban donde todos puedan leerlas",
    ),
    (
        "money",
        "cut the taxes that fall on the workshops",
        "reducir los impuestos que pesan sobre los talleres",
    ),
    (
        "folk",
        "win a say in who is named to the city's offices",
        "tener voz a la hora de repartir los cargos de la ciudad",
    ),
    (
        "land",
        "stop the great houses from buying the whole of one street",
        "impedir que las grandes casas compren una calle entera",
    ),
    (
        "order",
        "have the watch answer to the burghers and not to the great houses",
        "hacer que la guardia responda ante los vecinos y no ante las grandes casas",
    ),
    (
        "secrets",
        "see the city's accounts opened to inspection",
        "lograr que se abran a inspección las cuentas de la ciudad",
    ),
    (
        "money",
        "build a shared market hall before the next fair",
        "construir una lonja común antes de la próxima feria",
    ),
    (
        "faith",
        "keep the city's old holidays from being shortened",
        "evitar que se acorten las viejas fiestas de la ciudad",
    ),
    (
        "folk",
        "raise a fund for the families ruined by the last fire",
        "reunir una colecta para las familias arruinadas por el último incendio",
    ),
]

GOALS["court"] = [
    (
        "order",
        "have its candidate named to the highest office before the year turns",
        "lograr que su candidato sea nombrado para el cargo más alto antes de que acabe el año",
    ),
    (
        "money",
        "take over the collection of the realm's taxes in one province",
        "hacerse con el cobro de los impuestos de una provincia",
    ),
    (
        "secrets",
        "learn what the other parties say in front of the sovereign",
        "saber qué dicen los otros bandos ante el soberano",
    ),
    (
        "folk",
        "see a marriage made that ties two great families together",
        "ver concertado un matrimonio que una a dos grandes familias",
    ),
    (
        "order",
        "keep a hated minister from being dismissed or promoted",
        "evitar que un ministro odiado sea destituido o ascendido",
    ),
    (
        "land",
        "be granted the lands of a family that has fallen from favour",
        "recibir las tierras de una familia caída en desgracia",
    ),
    (
        "faith",
        "see the court's chaplain named to the highest church seat",
        "ver a su capellán nombrado para la sede religiosa más alta",
    ),
    (
        "secrets",
        "uncover who has been writing the anonymous letters",
        "descubrir quién escribe las cartas anónimas",
    ),
    (
        "order",
        "get the army's pay approved without the other parties' help",
        "conseguir que se apruebe la paga del ejército sin ayuda de los demás bandos",
    ),
    (
        "money",
        "win the sole right to supply the court's table",
        "ganar el derecho exclusivo de abastecer la mesa de la corte",
    ),
]

KINDS = tuple(GOALS)

# Goals that a faction would not say in public (spying, ruin, a cover-up): only a hidden faction
# has them, and the game master section tells them. Indexes into ``GOALS[kind]``.
PRIVATE: dict[str, frozenset[int]] = {
    "guild": frozenset({6}),
    "merchants": frozenset({0, 4, 5, 7}),
    "temple": frozenset({7}),
    "criminal": frozenset({3, 5, 7, 8}),
    "guard": frozenset({5, 9}),
    "scholars": frozenset({4}),
    "veterans": frozenset({4}),
    "household": frozenset({2, 8, 9}),
    "court": frozenset({2, 4}),
}

# 50 more goals and 50 more methods for every kind, after the first ones; the new goals that only
# a hidden faction may have join ``PRIVATE`` under their own indexes.
for _kind in KINDS:
    _private = set(PRIVATE.get(_kind, frozenset()))
    for _is_private, _theme, _en, _es in GOAL_BLOCKS[_kind]:
        if _is_private:
            _private.add(len(GOALS[_kind]))
        GOALS[_kind].append((_theme, _en, _es))
    PRIVATE[_kind] = frozenset(_private)
    METHODS[_kind] += [method for method in METHOD_BLOCKS[_kind]]

# Sixteen more kinds of faction
NEW_KINDS = tuple(GOALS_10)

for _kind in NEW_KINDS:
    _private = set()
    GOALS[_kind] = []
    for _is_private, _theme, _en, _es in GOALS_10[_kind]:
        if _is_private:
            _private.add(len(GOALS[_kind]))
        GOALS[_kind].append((_theme, _en, _es))
    PRIVATE[_kind] = frozenset(_private)
    METHODS[_kind] = [method for method in METHODS_10[_kind]]

ALL_KINDS = KINDS + NEW_KINDS


def public_goals(kind: str) -> list[tuple[str, str, str]]:
    """The goals that a faction of this kind can state openly."""
    return [g for i, g in enumerate(GOALS[kind]) if i not in PRIVATE.get(kind, frozenset())]
