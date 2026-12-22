"""The faction goals and methods of content version 6: 50 more of each for every kind.

One option a line, English and Spanish apart by `` || ``, in a block that starts with the header
``[kind]``; ``#`` lines name a theme and are skipped. A goal line starts with its theme and a
bar (``money | ...``); a ``!`` before the theme (``!secrets | ...``) marks a goal that a faction
would not say in public (spying, the ruin of a rival, a cover-up, a crime), which only a hidden
faction has. ``faction_goals`` appends each block to the version-1 list with ``added(6, ...)``,
so every index of versions 1 to 5 stays where it was, and the private goals of version 6 are
added to ``PRIVATE``. ``tests/test_faction_goals_more.py`` holds every line to the rules.

A goal is an infinitive read after "wants to" / "Quiere", "Its declared aim is to" / "Su objetivo
declarado es" and "For now it is working to" / "Por ahora trabaja para"; a method is a gerund
read after "works by" / "Actúa" and "it goes about it by".
"""

# (private, theme, English, Spanish)
NewGoal = tuple[bool, str, str, str]
# (English, Spanish)
NewMethod = tuple[str, str]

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

METHODS_TEXT = """
[burghers]
drafting its own rules and asking the authorities to approve them || redactando sus propias normas y pidiendo a las autoridades que las aprueben
paying the lawyers who argue its case before the officials || pagando a los abogados que defienden su causa ante los funcionarios
voting on every expense of the common chest || votando cada gasto de la caja común
keeping the standard weights in a house that nobody else may enter || guardando las pesas patrón en una casa donde no entra nadie más
joining together to refuse a tax that was never agreed || uniéndose para rechazar un impuesto que nunca se acordó
buying influence on the council one favour at a time || comprando influencia en el consejo, favor a favor
sending a delegation to the sovereign with gifts and grievances || enviando al soberano una comisión con regalos y quejas
sponsoring a clock or a statue with its name on it || costeando un reloj o una estatua con su nombre
calling every public meeting in the name of order || convocando cada reunión pública en nombre del orden
speaking for the whole community in a voice that nobody elected || hablando por toda la comunidad con una voz que nadie eligió
pooling money to hire a lawyer against the greatest landowners || juntando dinero para contratar a un abogado contra los grandes terratenientes
reviewing the books of every office it distrusts || revisando las cuentas de cada oficina de la que desconfía
paying the neighbourhood watch from its own funds and expecting favours || pagando la ronda vecinal con sus fondos y esperando favores
wearing the same fine cloth to every public occasion || vistiendo el mismo buen paño en cada acto público
buying the debts of a noble house, quietly || adquiriendo en silencio las deudas de una casa noble
asking the clergy to bless its undertakings, and its dues || pidiendo al clero que bendiga sus empresas y sus cuotas
opening its doors to a visiting delegation before the council can || abriendo sus puertas a una delegación visitante antes que el consejo
hosting dinners at which the powerful meet the useful || ofreciendo cenas donde los poderosos conocen a los útiles
trading its vote for a road repaired in its own district || cambiando su voto por un camino arreglado en su propio barrio
recording, in a neat hand, every promise a candidate makes || anotando con letra pulcra cada promesa de un candidato
sponsoring an annual feast at which its own are served first || patrocinando una fiesta anual en la que los suyos son servidos primero
making sure the best apprenticeships go to its own offspring || procurando que las mejores plazas de aprendiz vayan a su descendencia
lending to the artisans at a rate they can bear and no more || prestando a los artesanos a un interés soportable y nada más
founding a company of volunteers to keep order || fundando una compañía de voluntarios para mantener el orden
choosing its own representatives in a vote nobody else may watch || eligiendo a sus representantes en una votación que nadie más puede presenciar
remembering, at every renewal, who supported whom || recordando, en cada renovación, quién apoyó a quién
funding a public notice that praises the generosity of its donors || costeando un anuncio público que alaba la generosidad de sus donantes
buying up the houses that stand where the council means to build || comprando las casas donde el consejo piensa edificar
asking each member for a quarterly sum and a monthly favour || pidiendo a cada miembro una suma trimestral y un favor mensual
cultivating a reputation for fair dealing and strict bargains || cultivando fama de tratos justos y negocios estrictos
publishing the accounts of every project the council starts || publicando las cuentas de cada obra que el consejo emprende
naming a street, a lane or a bench after a generous donor || dando a una calle, un callejón o un banco el nombre de un donante generoso
working in small groups so that nothing can be pinned on all || trabajando en pequeños grupos para que no se pueda culpar a todos
turning every complaint against the powerful into a formal petition || convirtiendo cada queja contra los poderosos en una petición formal
inviting the council's clerks to dinner || invitando a cenar a los escribanos del consejo
dressing its offspring as if they were already rich || vistiendo a su descendencia como si ya fuera rica
pushing the authorities to adopt its measures and its fashions || empujando a las autoridades a adoptar sus medidas y sus modas
asking the guilds for a loan and a signature || pidiendo a los gremios un préstamo y una firma
refusing to pay for a festival it does not control || negándose a pagar una fiesta que no controla
sharing the cost of a lawsuit against negligent landlords || repartiendo el coste de un pleito contra propietarios negligentes
insisting that every contract be written down and witnessed || insistiendo en que cada contrato se escriba y se testifique
making a show of thrift in public and of splendour at home || haciendo gala de ahorro en público y de esplendor en casa
settling its dues to the church as loudly as it can || pagando sus diezmos a la iglesia con todo el ruido posible
lobbying the officials with small gifts at every turn || agasajando a los funcionarios con pequeños regalos a cada paso
holding its meetings in the same room so that all know where to find it || reuniéndose siempre en la misma sala para que todos sepan dónde encontrar a sus miembros
recommending its own for every opening in the public service || recomendando a los suyos para cada vacante del servicio público
selling its endorsement to the highest bidder || vendiendo su aval al mejor postor
keeping the poor in its debt and the powerful in its dinners || manteniendo a los pobres en deuda y a los poderosos en sus cenas
building a name for good sense by always taking its time to speak || ganando fama de sensatez por tardar siempre en hablar
making a pamphlet against a rival appear without a trace || haciendo aparecer un panfleto contra un rival sin dejar rastro
[caravaneers]
travelling in a long column so that thieves count the guards, not the loads || viajando en larga columna para que los ladrones cuenten los guardias y no las cargas
leaving a coded mark at every crossing for the caravans behind || dejando una marca cifrada en cada cruce para las caravanas que vienen detrás
rotating the lead wagon so that no one carries all the risk || turnando el carro delantero para que nadie cargue con todo el riesgo
selling news of the road to anyone with a coin || vendiendo noticias del camino a quien tenga una moneda
trading the same bale three times between camps || cambiando el mismo fardo tres veces entre campamentos
pitching camp in a ring and charging for the shelter within || montando el campamento en círculo y cobrando por el abrigo del interior
hiring guides from the places it crosses || contratando guías de los lugares que atraviesa
tasting the water before the beasts drink || probando el agua antes de que beban las bestias
bribing the toll collectors with the goods they like best || sobornando a los cobradores de peaje con las mercancías que más les gustan
swapping drivers with other caravans to confuse the pursuers || intercambiando conductores con otras caravanas para despistar a los perseguidores
keeping a written record of every well, ford and safe camp || llevando un registro escrito de cada pozo, vado y campamento seguro
selling a map of the road and a different one to its rival || vendiendo un mapa del camino y otro distinto a su rival
travelling by night when the patrols are few || viajando de noche cuando hay pocas patrullas
hiding its richest cargo under a pile of cheap goods || ocultando la carga más valiosa bajo un montón de mercancía barata
ferrying messages for anyone and reading them first || transportando mensajes para cualquiera y leyéndolos antes
splitting the profits of each trip by the weight of the share || repartiendo el beneficio de cada viaje según el peso de cada parte
leaving the sick and the lame at the nearest safe camp || dejando a los enfermos y cojos en el campamento seguro más cercano
shortening the route for a price and lengthening it for another || acortando la ruta por un precio y alargándola por otro
spreading tales of bandits ahead of its own approach || difundiendo cuentos de bandoleros antes de su llegada
paying a tithe to the road's holy places and a bribe to its thieves || pagando un diezmo a los lugares santos del camino y un soborno a sus ladrones
disguising a fine caravan as a poor one || disfrazando una buena caravana de pobre
hailing every other caravan by name at a distance || saludando a cada caravana por su nombre desde lejos
scattering coin at the edge of each settlement for its luck || esparciendo monedas a la entrada de cada lugar para tener suerte
breeding its own beasts and letting nobody else buy them || criando sus propias bestias y sin vender ninguna a nadie
switching the order of its wagons every night to confuse thieves || cambiando cada noche el orden de sus carros para confundir a los ladrones
learning a phrase of every language of the road || aprendiendo una frase de cada lengua del camino
carrying gifts for every settlement on the route and bringing small debts back || llevando regalos para cada lugar de la ruta y trayendo pequeñas deudas
sharing a cup of strong drink with every new traveller || compartiendo un trago fuerte con cada viajero nuevo
setting the order of the march by who paid for what || fijando el orden de marcha según quién ha pagado qué
trading cargo for secrets when a bargain is poor || trocando carga por secretos cuando un trato es malo
timing its arrival for the day before a feast || calculando su llegada para el día antes de una fiesta
towing an empty spare cart on every route || arrastrando un carro de repuesto vacío por cada ruta
taking the long way round to avoid a guard's attention || dando un rodeo largo para esquivar la atención de la guardia
telling every stranger the same stories about the last stop || contando a cada forastero las mismas historias sobre la última parada
changing the sign on its wagons at each border of the region || cambiando el emblema de sus carros en cada frontera de la región
leaving crates in the care of local friends for later || dejando cajas al cuidado de amigos locales para más adelante
trading in its own debts, which circulate like coin || comerciando con sus propias deudas, que circulan como monedas
waiting at a crossroads until a better offer arrives || esperando en una encrucijada hasta que llegue una oferta mejor
hauling the post of the great houses and marking who sends what || transportando el correo de las casas grandes y anotando quién envía qué
hiring the idle to carry what the beasts cannot || contratando a los ociosos para cargar lo que las bestias no pueden
sorting its cargo by how soon it spoils || ordenando la carga según lo que antes se estropea
keeping its drivers sober in the morning and happy at night || manteniendo a los conductores sobrios por la mañana y contentos por la noche
sending an advance rider to tell lies about its arrival || adelantando a un jinete que cuente mentiras sobre su llegada
naming a price at the start of a journey and a higher one at its end || fijando un precio al empezar el viaje y uno mayor al terminarlo
guiding fugitives across the hills for a modest fee || guiando a fugitivos por los montes por una tarifa módica
dividing the cargo into small lots so a single loss is not ruin || dividiendo la carga en pequeños lotes para que una pérdida no sea la ruina
telling fortunes at the campfire to learn about the people nearby || echando la buenaventura junto a la hoguera para enterarse de lo que pasa cerca
refusing to carry anything that cannot be burned, buried or sold quickly || evitando llevar nada que no pueda quemarse, enterrarse o venderse deprisa
meeting its rivals at a neutral camp to agree the prices || reuniéndose con sus rivales en un campamento neutral para acordar los precios
singing at the head of the column so that everyone ahead knows it is coming || cantando a la cabeza de la columna para que todos los de delante sepan que llega
[court]
whispering to the sovereign at the moment that matters most || susurrando al soberano en el momento que más importa
seeing that every petition crosses its desk before it reaches the throne || procurando que cada petición pase por su mesa antes de llegar al trono
dropping a name into conversation until it sounds like destiny || soltando un nombre en la conversación hasta que parece cosa del destino
arranging the order of precedence so that rivals face each other || ordenando las precedencias para que los rivales queden frente a frente
granting small honours to turn critics into allies || concediendo pequeños honores para convertir a los críticos en aliados
leaking an official decision a day before it is announced || filtrando una decisión oficial un día antes de anunciarla
wearing the sovereign's colours at every possible occasion || vistiendo los colores del soberano en cuanta ocasión se presenta
calling the sovereign's attention to a rival's failures || llamando la atención del soberano sobre los fracasos de un rival
buying the loyalty of the sovereign's guards with wine and promises || comprando la lealtad de la guardia del soberano con vino y promesas
sharing the sovereign's confidence with no one who might repeat it || confiando lo que dice el soberano solo a quien no pueda repetirlo
hiding an embarrassing report under a pile of good news || enterrando un informe embarazoso bajo una pila de buenas noticias
pushing its favourites forward at every public occasion || poniendo a sus favoritos en primera fila en cada acto público
trading office for votes at the next council || trocando cargos por votos en el próximo consejo
paying poets to sing its praises and scribes to ridicule its rivals || pagando a poetas para que le canten alabanzas y a escribas para que ridiculicen a sus rivales
accusing a rival of plotting, with no proof but plenty of witnesses || acusando a un rival de conspirar sin pruebas pero con muchos testigos
taking up a cause the sovereign has not yet noticed || adoptando una causa que el soberano aún no ha advertido
sending a fine gift to the household of a rival's patron || enviando un buen regalo a la casa del protector de un rival
filling the antechamber with its petitioners || llenando la antesala con sus peticionarios
inventing a ceremony whose rules favour its own || inventando una ceremonia cuyas reglas favorecen a los suyos
letting a rival's mistake speak for itself, and loudly || dejando que el error de un rival hable por sí solo, y alto
rewarding the messengers who bring it news first || recompensando a los mensajeros que le traen antes las noticias
offering its advice only when failure is almost certain || ofreciendo su consejo solo cuando el fracaso es casi seguro
quoting the sovereign's own words back to the sovereign || citando al soberano sus propias palabras
turning the formal rules of the court against those who ignore them || volviendo las reglas formales de la corte contra quienes las ignoran
dividing the sovereign's advisers by feeding each a different truth || dividiendo a los consejeros del soberano dando a cada uno una verdad distinta
keeping a ledger of slights, large and small, to be repaid in season || llevando un libro de agravios, grandes y pequeños, para saldarlos a su tiempo
sponsoring a feast and counting who does not come || patrocinando una fiesta y contando a quienes no acuden
weaving a rumour so gently that it seems to have no author || tejiendo un rumor con tanta suavidad que parece no tener autor
choosing what the sovereign hears first each day || escogiendo lo primero que oye el soberano cada día
presenting every defeat as a triumph of principle || presentando cada derrota como un triunfo de los principios
exchanging promises with every other party, and keeping few || intercambiando promesas con todos los demás bandos y cumpliendo pocas
raising a toast to the absent so that they are not forgotten, or blamed || brindando por los ausentes para que no los olviden, ni los culpen
calling in old favours at the exact moment they hurt most || cobrando favores antiguos en el instante en que más duelen
appointing its own in every minor office || nombrando a los suyos en cada cargo menor
making a public show of its piety before the sovereign || haciendo ostentación pública de su piedad ante el soberano
inviting the sovereign's relatives to dine and then sit in judgement || invitando a los parientes del soberano a cenar y luego a juzgar
pleading poverty in public and counting its gold in private || alegando pobreza en público y contando su oro en privado
learning every court custom better than those who invented it || aprendiendo cada costumbre de la corte mejor que quienes la inventaron
signing its letters with a flourish that only the sovereign knows || firmando sus cartas con un trazo que solo el soberano reconoce
taking the blame for a small mistake to avoid a large one || cargando con la culpa de un error pequeño para evitar uno grande
claiming a hero's welcome for every minor victory || reclamando una acogida de héroes por cada victoria menor
hiring the sovereign's favourite jesters || contratando a los bufones favoritos del soberano
praising the sovereign's choices until they cannot be undone || elogiando las decisiones del soberano hasta que ya no se pueden deshacer
following the sovereign's moods like the weather || siguiendo los humores del soberano como quien sigue el tiempo
selling access to the sovereign's ear for a gift || vendiendo por un obsequio el acceso al oído del soberano
lending money to the courtiers who are sure to be dismissed || prestando dinero a los cortesanos a los que seguro van a destituir
hosting readings and plays whose villains resemble its rivals || organizando lecturas y comedias cuyos villanos se parecen a sus rivales
forgetting, at convenient moments, to pass on a summons || olvidándose, en momentos convenientes, de transmitir una citación
letting the sovereign win every game of chance and skill || dejando ganar al soberano todas las partidas de azar y destreza
smoothing a quarrel between powerful houses and taking the credit || zanjando una disputa entre casas poderosas y llevándose el mérito
[criminal]
buying stolen goods at a fraction of their worth and reselling them far away || comprando géneros robados a una fracción de su valor y revendiéndolos lejos
lifting purses at every crowded gathering || robando bolsas en cada multitud
leaning on shopkeepers to pay for protection nobody asked for || presionando a los tenderos para que paguen una protección que nadie pidió
forging seals and permits that pass at a glance || falsificando sellos y permisos que pasan a primera vista
paying a regular sum to a clerk who loses records || pagando una suma fija a un escribano que pierde registros
leaving a favour owed in every house of influence || dejando un favor pendiente en cada casa de influencia
running dice and cards where the watch will not look || montando juegos de dados y cartas donde la guardia no mira
smuggling goods past the tax collectors in loads of firewood || pasando mercancía ante los recaudadores entre cargas de leña
sending whispers to a debtor's creditors before it collects || susurrando a los acreedores de un deudor antes de cobrar
making sure a witness remembers nothing || procurando que un testigo no recuerde nada
hawking forged relics and fake remedies to travellers || ofreciendo falsas reliquias y remedios falsos a los viajeros
paying beggars to watch the streets and report what they see || pagando a mendigos para que vigilen las calles y cuenten lo que ven
hiding stolen goods in the property of people who owe it || escondiendo lo robado en las propiedades de quienes le deben algo
marking the houses worth robbing with chalk and rags || marcando con tiza y trapos las casas que merece la pena robar
keeping an honest-looking trade as a front || manteniendo un oficio de aspecto honrado como pantalla
letting a rival's goods go missing on the road || dejando que se pierda por el camino la mercancía de un rival
buying the silence of those who have seen too much || comprando el silencio de quienes han visto demasiado
planting evidence on those who cross it || colocando pruebas falsas a quienes se le cruzan
drawing up debts in names that cannot be traced || extendiendo pagarés a nombre de personas imposibles de rastrear
sharing a little loot with the poor so they will warn it of the watch || repartiendo parte del botín entre los pobres para que le avisen de la guardia
training children in the arts of the light finger || enseñando a los niños las artes de la mano ligera
making the honest suspicious of one another || sembrando la desconfianza entre las gentes honradas
hiring people to start a quarrel in a crowd and then picking pockets || contratando a gente para armar una riña entre la multitud y robar en el revuelo
renting out hiding places by the night || alquilando escondites por noches
keeping the keys to doors that should be locked || guardando las llaves de puertas que deberían estar cerradas
tipping off the watch about its own rivals || avisando a la guardia sobre sus propios rivales
setting prices for crimes and keeping to them || fijando precios para los delitos y respetándolos
collecting dues from every thief who works on its ground || cobrando tributo a todo ladrón que trabaje en su territorio
giving a spare bed to anyone running from the law || ofreciendo una cama a quien huye de la ley
selling warnings of raids to those who can pay || vendiendo avisos de redadas a quienes pueden pagar
faking an accident to ruin a stubborn creditor || fingiendo un accidente para arruinar a un acreedor terco
trading information about the rich for the favour of the poor || cambiando información sobre los ricos por el favor de los pobres
watering the wine of those who owe it money || aguando el vino de quienes le deben dinero
pretending to be a lost cause until the day it strikes || haciéndose pasar por una causa perdida hasta el día en que ataca
using a trusted old trade as a place to hand over messages || usando un viejo oficio de confianza para pasar mensajes
blackmailing a minor official over a small, old shame || chantajeando a un funcionario menor por una vieja vergüenza sin importancia
insisting that every theft was done by someone else || insistiendo en que todos los robos los hizo otro
spreading false alarms to draw guards away from a job || difundiendo falsas alarmas para alejar a los guardias de un golpe
carving its sign in the doorframes of those it protects || tallando su marca en los marcos de las puertas de quienes protege
choosing its victims among those who dare not complain || eligiendo a sus víctimas entre quienes no se atreven a quejarse
lending out knives, picks and ladders for a share of the take || prestando cuchillos, ganzúas y escaleras a cambio de una parte del botín
passing an old debt to a stranger who will collect it harshly || pasando una vieja deuda a un desconocido que la cobrará con dureza
striking only when a whistle, a song or a shout gives the sign || golpeando solo cuando un silbido, una canción o un grito dan la señal
holding a secret hearing whenever a quarrel breaks out among its own || celebrando un juicio secreto cuando estalla una riña entre los suyos
paying for the freedom of a faithful member and for the silence of a weak one || pagando la libertad de un miembro fiel y el silencio de uno débil
keeping a spare identity ready for every member || teniendo preparada una identidad de repuesto para cada miembro
meeting on the holy days, when everyone is at prayer || reuniéndose en los días santos, cuando todos están rezando
making a gift of its silence to those who will owe it later || regalando su silencio a quienes se lo deberán después
finding the buried savings of the careless || encontrando los ahorros enterrados de los descuidados
recruiting the clever poor before honest work can || reclutando a los pobres ingeniosos antes de que lo haga el trabajo honrado
[farmers]
sowing and reaping together so that no one is left behind || sembrando y cosechando entre todos para que nadie se quede atrás
rotating who guards the barns at harvest || turnándose para vigilar los graneros durante la cosecha
storing seed in common against a bad year || guardando semilla en común para un mal año
marking each plot with stones that every neighbour knows || señalando cada parcela con piedras que conocen todos los vecinos
bargaining as one with every buyer who comes through || regateando a una sola voz con todo comprador que pasa
holding back the first of the harvest for the lean months || reservando lo primero de la cosecha para los meses flacos
trading labour for tools and tools for labour || cambiando trabajo por herramientas y herramientas por trabajo
passing on the weather lore of the old to the young || transmitiendo a los jóvenes el saber de los viejos sobre el tiempo
drawing lots for the best plots each spring || sorteando cada primavera las mejores parcelas
refusing the tithe in coin and paying it in kind || rechazando pagar el diezmo en moneda y entregándolo en especie
shunning anyone who lets another's animals go hungry || haciendo el vacío a quien deja pasar hambre al ganado ajeno
keeping the old measures of grain alive against new ones || conservando las viejas medidas de grano frente a las nuevas
lending a draught animal to a neighbour who has lost their own || prestando una bestia de tiro a quien ha perdido la suya
telling the buyers that the harvest is worse than it is || diciendo a los compradores que la cosecha es peor de lo que es
keeping a ledger of work owed and work repaid || llevando la cuenta del trabajo debido y del trabajo devuelto
sending the quickest young to learn from far-off fields || enviando a los jóvenes más listos a aprender en campos lejanos
cooking for all at the end of each harvest || cocinando para todos al final de cada cosecha
deciding where to sow by common vote || decidiendo por voto común dónde sembrar
leaving a share of the crop to the poorest households || dejando una parte de la cosecha a las casas más pobres
keeping the best seed for its own and selling the rest || guardando la mejor semilla para sí y vendiendo el resto
hiding part of the yield from the collectors || ocultando parte de la cosecha a los recaudadores
walking the boundaries together every spring || recorriendo los lindes entre todos cada primavera
settling disputes over straying animals at a shared meal || zanjando las disputas por animales sueltos en una comida compartida
clearing the ditches at the same time each year || limpiando las acequias a la misma hora cada año
tracking the phases of the moon to time every task || siguiendo las fases de la luna para fijar cada faena
marking the first furrow with a small ceremony || marcando el primer surco con una pequeña ceremonia
watching one another's fields during a wedding or a funeral || vigilando los campos ajenos durante una boda o un entierro
exchanging recipes, remedies and rumours at every meeting || intercambiando recetas, remedios y rumores en cada reunión
raising a scarecrow that looks like the tax collector || levantando un espantapájaros que se parece al recaudador
calling a meeting whenever a stranger asks about the land || convocando una reunión cada vez que un forastero pregunta por la tierra
holding back from selling until the price rises || aguantando sin vender hasta que suba el precio
cutting hay together on the first dry day || segando el heno entre todos el primer día seco
mending the tools of the poorest before its own || arreglando las herramientas de los más pobres antes que las propias
choosing a few trusted people to carry the grain to buyers || eligiendo a unas pocas personas de confianza para llevar el grano a los compradores
refusing outsiders any water, grain or shelter while a feud lasts || negando a los forasteros agua, grano y cobijo mientras dura una disputa
teaching the children to tell weeds from crops before letters || enseñando a los niños a distinguir la maleza del cultivo antes que las letras
counting the days between frosts and passing the tally on || contando los días entre heladas y transmitiendo la cuenta
sowing a field for the whole community every few years || sembrando un campo para toda la comunidad cada pocos años
wagering a few coins on the weather every spring || apostando unas monedas al tiempo cada primavera
slaughtering the fattest pig for the feast and sharing the meat || sacrificando el cerdo más gordo para la fiesta y repartiendo la carne
meeting by the fire to hear the oldest recall former years || reuniéndose junto al fuego para oír a los mayores recordar otros años
lending hands to the neighbour who is behind with the work || echando una mano al vecino que va atrasado con las faenas
reckoning the worth of a field in days of labour || calculando lo que vale un campo en jornadas de trabajo
leaving nothing written and remembering everything || evitando escribir nada y recordándolo todo
swearing an oath on a handful of soil || jurando sobre un puñado de tierra
protecting the harvest from thieves by turns || protegiendo la cosecha de los ladrones por turnos
letting the land lie fallow in a pattern that nobody explains || dejando la tierra en barbecho según un orden que nadie explica
paying the labourers in produce they prefer to coin || pagando a los jornaleros en el género que prefieren a la moneda
saving a jar of the best preserves for the day of triumph || reservando un tarro de las mejores conservas para el día del triunfo
sharing the news of every sale, good or bad, within the hour || compartiendo la noticia de cada venta, buena o mala, en menos de una hora
[guard]
questioning every stranger before they have found a bed || interrogando a todo forastero antes de que encuentre alojamiento
patrolling in pairs so that each watches the other || patrullando por parejas para que cada uno vigile al otro
fining the careless for what could have been a warning || multando a los descuidados por lo que pudo ser un aviso
keeping a ledger of every complaint, true or false || llevando un registro de cada queja, sea verdadera o falsa
sharing a drink with those who can tell it things || compartiendo bebida con quienes pueden contarle cosas
forbidding open knives and loud quarrels after dark || prohibiendo las armas a la vista y las riñas a voces después del anochecer
learning the habits of every house on its round || aprendiendo las costumbres de cada casa de su ronda
turning up at a crime before it has been reported || presentándose en el lugar de un delito antes de que lo denuncien
setting a curfew that it lifts for its friends || imponiendo un toque de queda que levanta para sus amigos
whistling to one another across the dark streets || silbándose unos a otros por las calles oscuras
knocking on doors at night and writing down who answers || llamando a las puertas de noche y anotando quién responde
taking witnesses aside before the story can be shared || apartando a los testigos antes de que se comparta la historia
turning the culprit over to the injured party for settlement || entregando al culpable a la parte agraviada para un arreglo
taking a coin from every bargain it overlooks || cobrando una moneda por cada trato al que hace la vista gorda
walking the same round at the same hour until nobody notices it || haciendo la misma ronda a la misma hora hasta que nadie repara en la ronda
making an example of the first offender of each season || escarmentando al primer infractor de cada temporada
keeping prisoners just long enough to learn their friends || reteniendo a los presos lo justo para conocer a sus amigos
letting the small thieves work and watching where they sell || dejando trabajar a los ladronzuelos y vigilando dónde venden
looking the other way whenever the right houses are involved || mirando hacia otro lado cuando intervienen las casas oportunas
dressing in plain clothes to listen in the crowd || vistiendo de paisano para escuchar entre la multitud
doubling the watch on days when money changes hands || duplicando la guardia los días en que cambia dinero de manos
checking the weights on the carts of anybody who annoys it || revisando las pesas de los carros de cualquiera que le moleste
sending a report to the powerful each evening || enviando cada tarde un informe a los poderosos
taking the side of the first neighbour who calls for help || tomando partido por el primer vecino que pide ayuda
making a point of knowing all the children by name || empeñándose en conocer por su nombre a todos los niños
shielding its own members from every complaint || protegiendo a los suyos de toda queja
beating the drum for a fine before the day is out || tocando el tambor para anunciar una multa antes de que acabe el día
lighting the torches early and putting them out late || encendiendo las antorchas pronto y apagándolas tarde
marking in chalk the houses it has searched || marcando con tiza las casas que ha registrado
trading the freedom of a thief for the name of a bigger one || cambiando la libertad de un ladrón por el nombre de otro mayor
stopping every cart at dusk and every traveller at dawn || deteniendo cada carro al anochecer y a cada viajero al amanecer
asking each newcomer to swear to keep the peace || pidiendo a cada recién llegado que jure mantener la paz
posting a notice for every wanted person, and for some who are not || colocando un cartel por cada buscado, y por algunos que no lo son
walking the sick home before they can be robbed || acompañando a casa a los enfermos antes de que los roben
refusing to arrest anyone on a feast day || negándose a detener a nadie en día de fiesta
training its dogs to know the usual offenders || adiestrando a sus perros para que reconozcan a los infractores habituales
trading favours for the right to be left alone || cambiando favores por el derecho a que se le deje en paz
promising the frightened that nothing will happen, and meaning it for some || prometiendo a los asustados que no pasará nada, y cumpliéndolo con unos pocos
holding drills where all can watch || haciendo ejercicios a la vista de todos
making the loudest troublemakers into its informants || convirtiendo en confidentes a los alborotadores más ruidosos
reporting only half of what it sees to the council || informando al consejo de solo la mitad de lo que ve
looking after the lost and the drunk, and charging their families || cuidando de los perdidos y los borrachos, y cobrando a sus familias
appointing a trusted member to every important household || destinando a un miembro de confianza a cada casa importante
choosing which law to enforce according to the season || escogiendo qué ley aplicar según la temporada
spreading word of its successes and burying its failures || difundiendo sus éxitos y enterrando sus fracasos
leaving a burning lamp in the windows of the houses it guards || dejando una lámpara encendida en las ventanas de las casas que vigila
keeping peace by quietly arranging who owes whom || manteniendo la paz mediante acuerdos discretos sobre quién debe a quién
reading the letters of suspects before they receive them || leyendo las cartas de los sospechosos antes de que las reciban
treating strangers sternly and friends gently || tratando con rigor a los forasteros y con indulgencia a los amigos
making an arrest to show it still can || haciendo una detención de vez en cuando para demostrar que aún puede
[guild]
inspecting every workshop's output and condemning the shoddy || inspeccionando lo que sale de cada taller y condenando lo chapucero
guarding the secrets of the craft among sworn members only || guardando los secretos del oficio solo entre socios juramentados
setting a test piece that every newcomer must finish || fijando una pieza de examen que todo recién llegado debe terminar
fining members who work on the holy days || multando a los socios que trabajan en días santos
pooling dues to bury members and feed the families they leave || juntando cuotas para enterrar a los socios y dar de comer a sus familias
sharing the cost of a lawsuit among all the members || repartiendo entre todos los socios el coste de un pleito
blacklisting suppliers who sell to those outside the guild || vetando a los proveedores que venden a quien no es del gremio
sealing every apprentice's contract with the guild's mark || sellando con la marca del gremio el contrato de cada aprendiz
sending a delegation to complain at every rise in prices || mandando una comisión a quejarse con cada subida de precios
lending out the guild's seal for a share of the profit || alquilando el sello del gremio a cambio de parte del beneficio
offering better pay to the best workers of a rival house || ofreciendo mejor paga a los mejores obreros de una casa rival
keeping a black book of every member's debts || llevando un libro negro con las deudas de cada socio
checking scales and measures on its own authority || revisando pesas y medidas por su propia autoridad
meeting behind closed doors before every public vote || reuniéndose a puerta cerrada antes de cada votación pública
teaching the trade slowly and only a little at a time || enseñando el oficio despacio y solo un poco cada vez
drawing lots for the biggest orders || echando a suertes los encargos más grandes
starving a defiant workshop of materials and customers || dejando sin materiales ni clientes a un taller rebelde
seating the most useful guests at the best table of its feasts || sentando a los invitados más útiles en la mejor mesa de sus banquetes
hiding its members' mistakes from the authorities || ocultando a las autoridades los errores de sus socios
forbidding members to talk prices with outsiders || prohibiendo a los socios hablar de precios con gente de fuera
raising its favourites to the top rank before they have earned it || subiendo de categoría a sus favoritos antes de que lo merezcan
auditing the accounts of each member without warning || revisando sin aviso las cuentas de cada socio
trading discounts for the loyalty of the largest customers || cambiando descuentos por la lealtad de los mayores clientes
passing the best commissions only to those who pay their dues || reservando los mejores encargos para quien paga sus cuotas
raising a banner at every public procession || alzando su estandarte en cada procesión pública
taking in the families of ruined members as its own || acogiendo como propias a las familias de los socios arruinados
lodging complaints against every new competitor || presentando quejas contra cada nuevo competidor
ordering members to buy only from one another || ordenando a los socios comprar solo entre sí
copying a rival's patterns and selling them cheaper || copiando los modelos de un rival y vendiéndolos más baratos
holding the keys to the shared stores of tools and stock || custodiando las llaves de los almacenes comunes de herramientas y género
writing the rules of the trade in a language few can read || redactando las normas del oficio en un lenguaje que pocos entienden
paying for the schooling of the children of members || costeando la instrucción de los niños de los socios
sending inspectors to arrive at the busiest hour || enviando inspectores a la hora de más trabajo
awarding a yearly prize that always goes to a friend || concediendo un premio anual que siempre cae en un amigo
making outsiders wait a year before they may sell a thing || haciendo esperar un año a los forasteros antes de dejarles vender nada
buying up the debts of the workshops that refuse to join || comprando las deudas de los talleres que no quieren unirse
pricing its work exactly like the dearest rival || fijando para su obra el precio exacto del rival más caro
lending money to young workshops and taking a share || prestando dinero a talleres jóvenes a cambio de una parte
making each member swear on the tools of the trade || haciendo jurar a cada socio sobre las herramientas del oficio
keeping the best patterns locked away from the apprentices || encerrando los mejores modelos lejos de los aprendices
mocking shoddy goods in public until their makers leave || ridiculizando en público el género malo hasta que su autor se va
trading in favours with the officials who grant permits || comerciando favores con los cargos que dan los permisos
letting a few members take the blame for all of them || dejando que unos pocos socios carguen con la culpa de todos
holding a yearly count of every tool and every debt || haciendo cada año un recuento de cada herramienta y cada deuda
sharing the news of every commission that goes astray || avisando de cada encargo que se tuerce
asking the customers of a rival to try its work for free || pidiendo a los clientes de un rival que prueben su obra gratis
promising work for life to those who keep silent || prometiendo trabajo de por vida a quienes callan
dividing the trade into districts and keeping to them || dividiendo el oficio en zonas y respetándolas
sending its oldest members to settle every dispute || enviando a sus socios más viejos a resolver cada disputa
turning away good workers who will not take the oath || rechazando a buenos obreros que no quieren prestar juramento
[household]
reading every letter that arrives before it is carried upstairs || leyendo cada carta que llega antes de subirla a los aposentos
learning the household's habits better than the household does || aprendiendo las costumbres de la casa mejor que la propia casa
arranging the seating so that rivals sit side by side || colocando a los invitados para que los rivales queden codo con codo
slowing the cleaning of rooms that hold secrets worth finding || retrasando la limpieza de las estancias que guardan secretos valiosos
pouring the wine a little more slowly for those who talk less || sirviendo el vino más despacio a quienes hablan menos
taking an extra loaf from every batch for its own table || apartando una hogaza de más de cada hornada para su mesa
telling visitors what the household would like them to think || diciendo a los visitantes lo que la casa quiere que piensen
listening at doors when the family argues || escuchando tras las puertas cuando la familia discute
letting the household's best linen go missing and turn up in the right place || dejando que la mejor ropa de cama desaparezca y aparezca donde conviene
trading favours with the servants of every great house nearby || intercambiando favores con el servicio de las casas grandes de la zona
arranging the guests' arrival so that rivals never meet || escalonando la llegada de los invitados para que los rivales no coincidan
carrying messages that do not appear in any letter || llevando mensajes que no aparecen en ninguna carta
saying at the right moment that whoever heads the house is unwell || diciendo en el momento justo que quien manda en la casa no se encuentra bien
keeping a secret stock of the household's best food || guardando una reserva secreta de lo mejor de la despensa
knowing which doors stay unlocked at night || sabiendo qué puertas quedan sin cerrar por la noche
hiding a spare key in the folds of the laundry || ocultando una llave de repuesto entre los pliegues de la colada
letting the family believe that it is indispensable || haciendo creer a la familia que es imprescindible
teaching the children of the house to ask for what they need || enseñando a los niños de la casa a pedir lo que necesitan
reporting the family's moods to the right visitors || contando el humor de la familia a las visitas adecuadas
ensuring that the candles last longer than the quarrels || procurando que las velas duren más que las discusiones
serving a poor wine to guests who are overstaying || sirviendo un vino malo a los invitados que se alargan
replacing a letter's seal and sending it on its way || cambiando el sello de una carta y despachándola
warming the house for the guests it favours and chilling it for the rest || caldeando la casa para los invitados que prefiere y enfriándola para los demás
mending the household's worn clothes with a hidden pocket || remendando la ropa gastada de la casa con un bolsillo escondido
sending the children of the household on errands that take them away || mandando a los niños de la casa a recados que los alejan
recording who comes and goes at what hour || anotando quién entra y sale a cada hora
planting rumours in the kitchen that reach the dining room || sembrando rumores en la cocina que llegan hasta el comedor
rationing the household's patience, which is always short || racionando la paciencia de la casa, que siempre escasea
asking for small raises, never large ones || pidiendo pequeñas subidas de paga, nunca grandes
sharing out the tasks so that no one sees the whole picture || repartiendo las tareas para que nadie vea el cuadro completo
withholding a reminder of a dull appointment || omitiendo el recordatorio de una cita aburrida
helping visitors find the way, in the wrong direction || ayudando a las visitas a encontrar el camino, en la dirección equivocada
making sure the best gossip reaches the household first || cuidando de que los mejores chismes lleguen primero a la casa
trading old clothes of the family for news from outside || cambiando ropas viejas de la familia por noticias de fuera
telling every guest a different version of the family's history || contando a cada invitado una versión distinta de la historia de la familia
keeping a list of every promise made at the table || llevando una lista de cada promesa hecha en la mesa
writing small notes in the margins of the household's accounts || escribiendo pequeñas notas al margen de las cuentas de la casa
leaving the doors ajar when a conversation is worth hearing || dejando las puertas entornadas cuando una conversación merece oírse
managing the household's debts and its tempers alike || administrando las deudas de la casa y también sus humores
timing the most important news for just after dinner || escogiendo para después de la cena las noticias más importantes
whispering a name into the right ear before a decision || susurrando un nombre al oído oportuno antes de una decisión
keeping the family's feuds fresh with a few quiet words || manteniendo vivas las rencillas de la familia con unas pocas palabras discretas
making the family's guests feel at home, and a little in debt || haciendo que los invitados de la familia se sientan en casa y algo en deuda
standing aside whenever it has not been asked to speak || apartándose siempre que no le piden hablar
turning a blind eye to small thefts that suit it || haciendo la vista gorda ante los hurtos que le convienen
watching the family's friends for signs of betrayal || vigilando a los amigos de la familia por si traicionan
hiding those who were dismissed until the storm passes || ocultando a los despedidos hasta que pase la tormenta
offering the right dish at the right moment || ofreciendo el plato adecuado en el momento adecuado
guarding the family's reputation with the household's silence || protegiendo la reputación de la familia con el silencio del servicio
recalling to the family, at tax time, how much it has done for them || recordando a la familia, a la hora de pagar, cuánto ha hecho por la casa
[merchants]
buying grain cheap in the plenty and selling it dear in the lean || comprando grano barato en la abundancia y vendiéndolo caro en la escasez
signing exclusive contracts with every supplier worth having || firmando contratos de exclusividad con cada proveedor que valga la pena
keeping two sets of accounts, one for the tax collector || llevando dos juegos de cuentas, uno para el recaudador
delaying its payments until its creditors grow desperate || retrasando sus pagos hasta que los acreedores se desesperan
rushing cargoes in early to flood a rival's customers || adelantando cargamentos para inundar a los clientes de un rival
offering credit to the careless and collecting from their families || dando crédito a los descuidados y cobrándoselo a sus familias
bribing the weighers to read a little light || sobornando a los pesadores para que marquen de menos
hoarding salt, oil and candles before a shortage || acaparando sal, aceite y velas antes de una escasez
paying farmers early and cheaply for the harvest to come || pagando pronto y poco a los campesinos por la cosecha futura
taking over a partner's share in a bad year || adquiriendo la parte de un socio en un mal año
spreading orders among many hands so that none can bargain || repartiendo los pedidos entre muchas manos para que ninguna pueda regatear
splitting the cost of a convoy with its competitors, then undercutting them || compartiendo con la competencia el coste de una escolta y rebajándola después
sealing every deal with a gift that must be returned || sellando cada trato con un regalo que obliga a devolver otro
cornering the supply of a single thing that everyone needs || acaparando la oferta de lo único que todos necesitan
selling on the strength of samples that the cargo never matches || vendiendo con muestras a las que la mercancía nunca se parece
telling each buyer that the last of the stock is kept for them || diciendo a cada comprador que le guarda lo último que queda
taking a cut from every deal it brokers || cobrando una parte de cada trato que media
letting its debtors work off what they owe in service || dejando que sus deudores paguen con trabajo lo que deben
reading the letters of rivals before the seals are mended || leyendo las cartas de los rivales antes de rehacer los sellos
raising prices a little each week until nobody notices || subiendo los precios un poco cada semana hasta que nadie lo nota
rescuing a failing business only to close it down || rescatando un negocio en quiebra solo para cerrarlo
sending cheap samples to the great houses and waiting for orders || enviando muestras baratas a las casas grandes y esperando pedidos
marking its goods up in lean years and down in fat ones || encareciendo el género en los años flacos y abaratándolo en los gordos
trading on a rumour before the rumour is spread || comerciando con un rumor antes de que se difunda
bidding for the same contract through three different names || pujando por el mismo contrato bajo tres nombres distintos
lending to the carters who work for its rivals || prestando a los carreteros que trabajan para sus rivales
guaranteeing a loan for a friend and calling it in at the worst moment || avalando el préstamo de un amigo y reclamándolo en el peor momento
pricing a bad batch as a bargain and a good one as a favour || vendiendo la partida mala como ganga y la buena como favor
refusing to sell on credit to anyone who has dealt with a rival || negándose a vender a crédito a quien ha tratado con un rival
learning what a business owes before offering to buy it || averiguando lo que debe un negocio antes de ofrecerse a comprarlo
sharing its profits with the officials who write the rules of trade || compartiendo ganancias con los cargos que dictan las normas del comercio
making a loss on purpose to drive a competitor out || perdiendo dinero a propósito para echar a un competidor
swapping goods for land when the owners are in need || cambiando mercancía por tierras cuando los dueños están apurados
paying its own debts in coin that has lost its weight || pagando sus deudas con moneda que ha perdido peso
sending a trusted agent to every important wedding and funeral || enviando a un agente de confianza a cada boda y entierro importante
promising to buy everything the nearby farms can produce for one season || prometiendo comprar todo lo que produzcan las granjas cercanas durante una temporada
giving long credit to those who will need more later || dando largo crédito a quienes necesitarán más después
keeping its warehouses full when others run low || manteniendo llenos sus almacenes cuando los demás los tienen vacíos
writing contracts in terms that only its own clerks understand || redactando contratos en términos que solo entienden sus propios escribanos
sitting on a debt until the debtor is worth more || guardando una deuda hasta que el deudor valga más
sinking a rival's name in whispers about late deliveries || hundiendo el nombre de un rival con murmuraciones sobre entregas tardías
joining a rival's venture and slowing it from within || uniéndose a la empresa de un rival para frenarla desde dentro
paying wages in goods rather than in coin || pagando los salarios en mercancía y no en moneda
slipping a favourable clause into every contract it drafts || colando una cláusula favorable en cada contrato que redacta
offering a just price to the first buyer and a high one to the rest || ofreciendo un precio justo al primer comprador y uno alto a los demás
holding its stock back to make a shortage out of nothing || reteniendo el género para crear una escasez de la nada
lending its name to small traders who need a guarantor || prestando su nombre a pequeños comerciantes que necesitan un fiador
taking what the desperate must sell and selling it back to them later || quedándose con lo que los desesperados deben vender y vendiéndoselo luego
remembering to be generous exactly where it will be seen || recordando mostrar generosidad justo donde se verá
timing every sale to the festival that makes people careless || ajustando cada venta a la fiesta que vuelve descuidada a la gente
[noble]
lending money to the great houses and taking their land as pledge || prestando dinero a las grandes casas y tomando sus tierras en prenda
arranging marriages years before the betrothed can object || concertando bodas años antes de que los prometidos puedan oponerse
keeping a family tree that proves whatever the house needs || guardando un árbol genealógico que prueba lo que la casa necesite
sending heirs to be raised in rival houses || enviando a los herederos a criarse en casas rivales
wearing the house's colours at every public gathering || luciendo los colores de la casa en cada acto público
granting ancient privileges to those who flatter them || concediendo antiguos privilegios a quienes los halagan
letting a feud sleep until it is useful again || dejando dormir una vieja querella hasta que vuelva a ser útil
carrying every quarrel before the judges, where its name counts || llevando cada disputa ante los jueces, donde su apellido pesa
holding a hunt each season and deciding the guest list with care || organizando una cacería cada temporada y cuidando la lista de invitados
passing off the house's debts as an honour owed to its friends || presentando las deudas de la casa como un honor que se debe a sus amigos
paying tenants in favours instead of in coin || pagando a los arrendatarios con favores y no con moneda
paying for masses so that the house is remembered in prayer || pagando oraciones para que la casa sea recordada en las oraciones
trading titles and honours with other families like cards || intercambiando títulos y honores con otras familias como si fueran naipes
speaking of the family's ancient glory whenever its fortune is questioned || hablando de la antigua gloria familiar cada vez que se cuestiona su fortuna
buying the loyalty of the household guard with promises of land || comprando la lealtad de la guardia doméstica con promesas de tierras
snubbing newcomers until they pay for admission || despreciando a los recién llegados hasta que pagan la entrada
buying up the notes of ruined cousins || adquiriendo con discreción los pagarés de primos arruinados
settling its quarrels within the family and parading its triumphs || zanjando sus riñas en familia y exhibiendo sus triunfos ante todos
lending its patronage to artists and its opinions to nobody || dando su mecenazgo a los artistas y sus opiniones a nadie
raising its tenants' rents just before each festival || subiendo la renta a los arrendatarios justo antes de cada fiesta
reminding the poorer families of their obligations at every meeting || recordando a las familias más pobres sus obligaciones en cada reunión
claiming old rights of way, hunting and grazing || reclamando viejos derechos de paso, de caza y de pasto
refusing to sit below a rival at any table || negándose a sentarse por debajo de un rival en ninguna mesa
spreading the house's emblem on everything it pays for || estampando el emblema de la casa en todo lo que paga
leaving its enemies out of the guest lists for a decade || dejando a sus enemigos fuera de las listas de invitados durante una década
marrying below itself when the family's money runs short || casándose por debajo de su rango cuando escasea el dinero de la familia
exchanging letters with every house of note, answering none quickly || escribiéndose con cada casa notable sin responder deprisa a ninguna
dressing its servants better than its rivals dress their guests || vistiendo a sus sirvientes mejor que los rivales a sus invitados
sponsoring tournaments that its own champions will win || patrocinando torneos que sus propios campeones ganarán
retaining the best lawyers so that no rival can hire them || reteniendo a los mejores abogados a sueldo para que nadie más los contrate
telling stories of its ancestors that grow with each telling || contando historias de sus antepasados que crecen cada vez que se cuentan
quarrelling with the church over the house's burial rights || disputando con la iglesia los derechos de enterramiento de la casa
making a show of charity at the door of every great house || haciendo ostentación de caridad a la puerta de cada casa grande
presenting a stranger of promise as a long-lost cousin || presentando a un forastero prometedor como primo largamente perdido
speaking for the interests of the land and meaning its own || hablando en nombre de la tierra y refiriéndose a la suya
hiding bad harvests from the creditors, and good ones from the tenants || ocultando las malas cosechas a los acreedores y las buenas a los arrendatarios
mortgaging the family silver for a single splendid feast || hipotecando la plata de la familia por un único banquete espléndido
making the most of every rumour about a rival's heirs || sacando partido de cada rumor sobre los herederos de un rival
keeping the household's oldest servants, who know every secret and say none || conservando a los sirvientes más antiguos, que saben todos los secretos y no dicen ninguno
swearing oaths of friendship in the morning and breaking them by dusk || jurando amistad por la mañana y rompiéndola al anochecer
insisting on the forms of address that are its due || exigiendo el trato que se le debe por rango
paying for a rival's feast and spoiling it with a quiet insult || pagando el banquete de un rival y estropeándolo con un insulto discreto
making sure a vacant office goes to a cousin's friend || procurando que un cargo vacante recaiga en el amigo de un primo
taking in the orphaned children of lesser houses as wards || acogiendo como pupilos a los huérfanos de casas menores
sending fine gifts to those who will soon need a favour || enviando buenos regalos a quienes pronto necesitarán un favor
delaying a debt of honour until the creditor is dead || aplazando una deuda de honor hasta que el acreedor muera
founding a charity named after the house and run by its relatives || fundando una obra de caridad con el nombre de la casa y dirigida por sus parientes
laughing loudest at the jokes of whoever holds the purse || riendo más fuerte los chistes de quien guarda la bolsa
hosting a rival's ruined heirs until they are grateful || hospedando a los herederos arruinados de un rival hasta que se muestren agradecidos
treating every public office as the family's due || tratando cada cargo público como un derecho de la familia
[popular]
drawing up a petition and gathering signs and thumbprints || redactando una petición y reuniendo firmas y huellas
meeting after dark where the watch does not pass || reuniéndose de noche donde no pasa la guardia
mocking the powerful in songs that everyone knows || burlándose de los poderosos con canciones que todos conocen
walking out of the workshops all on the same morning || saliendo de los talleres todos la misma mañana
pinning verses to doors that the officials must read || clavando versos en las puertas que los funcionarios deben leer
choosing a spokesperson who can be replaced overnight || eligiendo a una voz cantante que pueda ser sustituida de la noche a la mañana
asking each household for one coin to fund a lawyer || pidiendo una moneda a cada casa para pagar a un abogado
making a scene at every public ceremony || armando un escándalo en cada ceremonia pública
sharing news among neighbours before the authorities hear || pasando las noticias entre vecinos antes de que se enteren las autoridades
taking food to the families of those who are locked up || llevando comida a las familias de los encarcelados
shouting down a speaker who is not liked || abucheando a cualquier orador que no cae bien
leaving a black cloth on every door when a neighbour is wronged || colgando un paño negro en cada puerta cuando se agravia a un vecino
asking every official the same question until it is answered || repitiendo a cada funcionario la misma pregunta hasta que la contesta
spreading a rumour of strikes to frighten the employers || difundiendo el rumor de una huelga para asustar a los patronos
keeping a store of food for the day of need || guardando una reserva de comida para el día de la necesidad
watching the collectors and counting what they take || vigilando a los recaudadores y contando lo que se llevan
inviting the discontented to a meal and a song || invitando a los descontentos a una comida y una canción
turning a rejected plea into a rallying cry || convirtiendo una súplica rechazada en grito de guerra
wearing a coloured ribbon so that the like-minded know one another || llevando una cinta de color para reconocerse entre afines
making rude noises outside the house of an unpopular official || armando ruido ante la casa de un cargo impopular
refusing to buy from sellers who cheat the poor || negándose a comprar a los vendedores que estafan a los pobres
keeping a list of every wrong done to the common people || llevando una lista de cada agravio sufrido por el común
sending a few brave voices to speak before the council || mandando a unas pocas voces valientes a hablar ante el consejo
telling the same story in every house until it becomes the truth || contando la misma historia en cada casa hasta que se vuelve verdad
passing the hat for those who have lost a roof or a harvest || pasando la gorra por quienes han perdido su techo o su cosecha
dragging out a festival into a protest || alargando una fiesta hasta convertirla en protesta
teaching one another letters so that fewer are deceived || enseñándose unos a otros las letras para que no los engañen tanto
sharing tools and labour with whoever is in a fix || compartiendo herramientas y trabajo con quien está en apuros
forming a long line to block a road at a chosen hour || formando una larga fila para cortar un camino a una hora fijada
whispering the name of a hated official wherever it goes || susurrando el nombre de un cargo odiado allí por donde pasa
bringing a shared pot of stew to every gathering || trayendo una olla de guiso común a cada reunión
winning over a weary guard with a kind word || ganándose a un guardia cansado con una palabra amable
hiding in plain sight among the crowd at fairs and feasts || ocultándose a plena vista entre la multitud de ferias y fiestas
passing every rule through the mouth of the oldest person present || pasando cada norma por boca de la persona más anciana presente
sending a delegation to the seat of power, singing || enviando una delegación a la sede del poder, cantando
holding a mock trial of the official it despises || celebrando un juicio de burla contra el cargo al que desprecia
sewing banners at night for the next gathering || cosiendo estandartes de noche para la próxima reunión
asking each tradesperson to display a sign in the window || pidiendo a cada artesano que muestre una señal en la ventana
taking turns to guard a threatened neighbour's house || turnándose para vigilar la casa de un vecino amenazado
refusing to pay a new levy until it is explained || negándose a pagar un nuevo gravamen hasta que se explique
organising a feast that nobody is allowed to pay for || organizando un festín que nadie puede pagar
reciting the names of the dead at every meeting || recitando los nombres de los muertos en cada reunión
slowing the work of an unfair employer with endless questions || entorpeciendo el trabajo de un patrono injusto con preguntas interminables
making a hero of any who stands up to a bully || haciendo un héroe de quien planta cara a un abusón
forming a chain of messengers across the whole district || formando una cadena de mensajeros por toda la comarca
pointing out loudly that the rich eat while the poor wait || señalando en voz alta que los ricos comen mientras los pobres esperan
singing the same refrain when a door is closed in their faces || cantando el mismo estribillo cuando les cierran una puerta en las narices
avoiding anything in writing and trusting only the spoken word || evitando firmar nada y fiándose solo de la palabra dada
keeping a list of friendly officials, and of the others || llevando una lista de los cargos amigos y de los demás
befriending the children of the powerful || ganándose la amistad de los niños de los poderosos
[scholars]
copying a rare book by night and returning the original by day || copiando de noche un libro raro y devolviendo el original de día
settling an old argument with a new citation that nobody can check || zanjando una vieja discusión con una cita nueva que nadie puede comprobar
sending letters of introduction to every learned house in reach || enviando cartas de presentación a cada casa sabia a su alcance
publishing only the conclusions and never the proofs || publicando solo las conclusiones y nunca las pruebas
trading a lesson for a fragment of a lost text || cambiando una lección por un fragmento de un texto perdido
setting questions for the examinations that only its pupils can answer || planteando preguntas de examen que solo sus alumnos pueden responder
keeping the best star charts under lock and key || guardando bajo llave las mejores cartas del cielo
correcting the errors of rivals in public and its own in private || corrigiendo en público los errores de otros y en privado los propios
borrowing a rival's notes and returning them a little changed || tomando prestados los apuntes de un rival y devolviéndolos algo cambiados
asking a famous scholar to endorse an unfinished work || pidiendo a una celebridad del saber que avale una obra inacabada
paying copyists to write faster than they should || pagando a los copistas para que escriban más deprisa de lo debido
ranking every member by how many books they have read || clasificando a cada miembro según los libros que ha leído
collecting rumours of buried libraries and sunken cities || recopilando rumores de bibliotecas enterradas y ciudades hundidas
proving that the oldest account is the wrong one || demostrando que el relato más antiguo es el equivocado
asking pupils to bring one secret to each lesson || pidiendo a los alumnos que lleven un secreto a cada lección
trading in dead languages that nobody else dares to read || comerciando con lenguas muertas que nadie más se atreve a leer
refusing to teach what its patrons would not like to hear || negándose a enseñar lo que no gustaría oír a sus mecenas
giving prizes for ingenious proofs and for clever flattery alike || otorgando premios a las pruebas ingeniosas y a la adulación hábil por igual
sharing a poem or a riddle at every meeting so that the dull stay away || compartiendo un poema o un acertijo en cada reunión para ahuyentar a los torpes
mapping the roads and fields for anyone who will pay || trazando mapas de caminos y campos para quien pague
renaming old customs after the scholars who first described them || rebautizando viejas costumbres con el nombre de quienes las describieron
inviting travellers to tell their stories in return for a meal || invitando a los viajeros a contar sus historias a cambio de una comida
casting horoscopes that are kinder to its patrons || levantando horóscopos más amables con sus protectores
tracing the lineages of the great houses for a fee || rastreando los linajes de las casas grandes por un precio
selling the explanation of every strange event || vendiendo la explicación de cada suceso extraño
sorting every scrap and report into a catalogue only it can read || ordenando cada nota e informe en un catálogo que nadie más sabe leer
debating at length until the dull go home and the sharp remain || debatiendo largamente hasta que los torpes se van y quedan los agudos
vetting the work of those who apply to join || examinando con discreción la obra de quienes piden entrar
promising to find a cure and making notes while the patient waits || prometiendo hallar un remedio y tomando notas mientras el enfermo espera
building a name for accuracy by printing small corrections || labrándose fama de exactitud con pequeñas correcciones
shelving the dangerous books where only the trusted can reach || colocando los libros peligrosos donde solo llegan los de confianza
adding a handsome preface to someone else's discovery || añadiendo un prólogo vistoso al descubrimiento de otro
taking in a strange mind that is probably right || acogiendo a una mente extraña que probablemente acierta
exchanging gifts of ink and parchment with its allies || intercambiando regalos de tinta y pergamino con sus aliados
listing the mistakes of past leaders in its lessons || enumerando en sus lecciones los errores de los gobernantes pasados
exploring a ruin and publishing only the first chapter || explorando unas ruinas y publicando solo el primer capítulo
walking visitors through its collection with every wonder behind glass || guiando a los visitantes por su colección con cada maravilla tras un cristal
setting out a hard puzzle and rewarding the one who brings the better question || planteando un enigma difícil y premiando a quien traiga la mejor pregunta
finding a flaw in every sacred text without saying where it lies || encontrando un fallo en cada texto sagrado sin decir dónde está
writing a history in which the right people are remembered || escribiendo una historia en la que se recuerde a la gente adecuada
measuring everything and trusting only its own measurements || midiéndolo todo y fiándose solo de sus propias medidas
placing tutors in rich households to report on them || colocando preceptores en casas ricas para que informen sobre esas casas
leaving gaps in a record that only it can fill || dejando huecos en un registro que solo los suyos pueden llenar
translating every foreign letter that crosses the district || traduciendo cada carta extranjera que cruza la comarca
using the vocabulary of the trade to keep out the curious || usando la jerga del oficio para mantener fuera a los curiosos
sharing a discovery just late enough to be safe || compartiendo un descubrimiento justo lo bastante tarde para estar a salvo
testing unusual herbs on volunteers who do not quite volunteer || probando hierbas extrañas en voluntarios que no lo son del todo
sitting in on the trials of the lawyers to learn their craft || asistiendo a los pleitos de los abogados para aprender su arte
offering opinions on every matter, whether or not it was asked || opinando sobre todo, se lo pidan o no
lending its name to a book that it has not read || prestando su nombre a un libro que no ha leído
[temple]
ringing the faithful to prayer at an hour that suits its purposes || convocando a los fieles a la oración a la hora que más le conviene
lending the order's grain to those who will pledge their loyalty || prestando el grano de la orden a quienes juren lealtad
reading the holy texts in a tongue the faithful half understand || leyendo los textos sagrados en una lengua que los fieles entienden a medias
blessing the fields of those who give a tenth, and only those || bendiciendo los campos de quienes dan el diezmo, y solo esos
noting the sins that each family has confessed || anotando los pecados que ha confesado cada familia
offering the sick a place to die in peace, for a gift || ofreciendo a los enfermos un lugar donde morir en paz, a cambio de una dádiva
telling dreams of the faith's saints that the faithful are glad to hear || contando sueños de los santos de la fe que los fieles se alegran de oír
selling blessed trinkets to the grieving || vendiendo amuletos bendecidos a los afligidos
sending pilgrims home with stories that spread its fame || enviando a los peregrinos de vuelta con relatos que extienden su fama
copying holy writings by night and keeping some of them back || copiando escritos sagrados de noche y reservándose algunos
declaring a fast on the days that the rich can best afford || decretando ayuno en los días que a los ricos más les convienen
sheltering the weary who will later speak well of the faith || dando refugio a los cansados que luego hablarán bien de la fe
asking the dying to leave their land to the order || pidiendo a los moribundos que dejen sus tierras a la orden
weighing every grave wrong and every gift on the same scale || pesando en la misma balanza cada falta grave y cada ofrenda
telling the guilty that penance is cheaper than the law || diciendo a los culpables que la penitencia sale más barata que la ley
holding vigils that end with a collection || celebrando vigilias que terminan con una colecta
teaching the young the faith's songs before any other song || enseñando a los jóvenes los cantos de la fe antes que ningún otro
healing the sick with remedies that it will not describe || curando a los enfermos con remedios que no describe
keeping the holy days exactly as the order sets them || guardando las fiestas sagradas exactamente como las fija la orden
making peace between families and keeping a little of every fine || haciendo la paz entre familias y quedándose con parte de cada multa
preaching on one vice each season and neglecting the others || predicando sobre un vicio cada estación y descuidando los demás
bringing a relic to every great occasion || llevando una reliquia a cada gran ocasión
hearing grievances at the door and forgetting none || atendiendo agravios en la puerta y sin olvidar ninguno
granting sanctuary to the guilty and charging the pursuers || dando asilo a los culpables y cobrando a quienes los persiguen
visiting every sickbed with a prayer and a question || visitando cada lecho de enfermo con una oración y una pregunta
placing its novices as helpers in the great households || colocando a sus novicios como ayudantes en las casas grandes
sending out collectors of alms who ask for more than alms || mandando recolectores de limosnas que piden algo más que limosnas
turning the festivals of old gods into days of its own faith || convirtiendo las fiestas de los viejos dioses en días de su fe
praising the poor in every sermon and the generous more || alabando a los pobres en cada sermón y a los generosos más aún
promising rest to the departed in return for lasting gifts || prometiendo descanso a los difuntos a cambio de dones duraderos
reading out the names of those who gave, and of those who did not || leyendo en voz alta los nombres de quienes dieron y de quienes no
refusing to bless a marriage until old quarrels are mended || negándose a bendecir una boda hasta que se arreglen las viejas riñas
watching closely the doubts of the faithful || vigilando de cerca las dudas de los fieles
foretelling hard winters and good harvests, always hedged || vaticinando inviernos duros y buenas cosechas, siempre con reservas
inviting the wealthy to build in its name and be remembered || invitando a los ricos a edificar en su nombre y ser recordados
calling the doubters to a trial of faith with no way to pass || llamando a los escépticos a una prueba de fe que no se puede superar
answering every misfortune with a sermon and a bill || respondiendo a cada desgracia con un sermón y una factura
guarding the burial customs that bring it fees and respect || velando por las costumbres funerarias que le dan ingresos y respeto
confessing the dying and passing their secrets to the order || confesando a los moribundos y pasando sus secretos a la orden
setting penances that suit the needs of the order || imponiendo penitencias que convienen a las necesidades de la orden
healing the wounded after every brawl, asking nothing and remembering all || curando a los heridos tras cada pelea, sin preguntar nada y recordándolo todo
fasting before a feast so that the feast seems a miracle || ayunando antes de cada fiesta para que el banquete parezca un milagro
opening its doors to travellers who bring news || abriendo sus puertas a viajeros que traen noticias
lighting candles for a price at every altar of the faith || encendiendo velas, previo pago, en cada altar de la fe
exhorting the rich to give and the poor to wait || exhortando a los ricos a dar y a los pobres a esperar
reading omens in everyday trifles and telling the powerful || leyendo presagios en menudencias y contándoselos a los poderosos
visiting the condemned and offering them the faith's last comfort || visitando a los condenados y ofreciéndoles el último consuelo de la fe
making a saint of whoever the order finds useful || haciendo santo a quien la orden encuentra útil
singing at the funerals of the rich as loudly as it can || cantando en los funerales de los ricos lo más alto que puede
keeping the poor fed and the rich grateful || manteniendo alimentados a los pobres y agradecidos a los ricos
[veterans]
retelling old battles until the officers are tired of hearing them || contando viejas batallas hasta que a los oficiales les cansa oírlas
wearing its old badges in every public place || luciendo sus viejas insignias en cualquier lugar público
sharing the pay of the dead with their families || compartiendo la paga de los caídos con sus familias
taking the best seats at every muster || ocupando los mejores sitios en cada revista
refusing to serve under anyone who never faced the enemy || negándose a servir a las órdenes de quien nunca ha visto al enemigo
sending a deputation to the commander whenever pay is late || mandando una comisión al mando siempre que se retrasa la paga
drilling the young on the quiet, to the old tunes || adiestrando en silencio a los jóvenes con las viejas tonadas
saluting only those who have earned it || saludando solo a quien se lo ha ganado
speaking of the fallen in a way that shames the living || hablando de los caídos de un modo que avergüenza a los vivos
asking a favour of every comrade who has risen high || pidiendo un favor a cada camarada que ha ascendido
guarding the old weapons and the stories that go with them || custodiando las viejas armas y los relatos que las acompañan
keeping the sick comrades fed through the winter || manteniendo bien alimentados durante el invierno a los camaradas enfermos
giving one another nicknames that no outsider may use || poniéndose apodos que ningún forastero puede usar
settling grudges with fists behind closed doors and handshakes in public || zanjando rencillas a puñetazos a puerta cerrada y con apretones de manos en público
offering to take the hardest watch for the sake of a favour later || ofreciéndose a la guardia más dura a cambio de un favor después
lending a hand to anyone who served, whatever their side || echando una mano a cualquiera que sirvió, cualquiera que fuese su bando
keeping a map of the old camps and the people buried near them || guardando un mapa de los antiguos campamentos y de quienes yacen cerca
marching the long way round so that all can see the colours || desfilando por el camino largo para que todos vean los colores
exchanging a secret signal that only veterans know || intercambiando una señal secreta que solo los veteranos conocen
sharing out a hard-won loot according to old rules || repartiendo un botín duramente ganado según las reglas antiguas
inspecting new recruits before the officers can || examinando a los nuevos reclutas antes que los oficiales
telling the bored that nothing in peace compares to war || diciendo a los aburridos que nada en la paz se compara con la guerra
asking to be paid in stories as much as in coin || pidiendo que se les pague tanto en historias como en moneda
organising a mock battle every year, always won by the same side || organizando cada año una batalla fingida que gana siempre el mismo bando
cutting a notch in a post for each comrade lost || haciendo una muesca en un poste por cada camarada perdido
taking in the wounded of another campaign without questions || acogiendo sin preguntas a los heridos de otra campaña
drinking the health of those who cannot drink || brindando por la salud de quienes ya no pueden beber
making the most of every scar when asking for a favour || sacando partido de cada cicatriz al pedir un favor
handing down its tricks for surviving a siege || transmitiendo sus trucos para sobrevivir a un asedio
letting a few fierce members speak for all of them || dejando que unos pocos miembros fieros hablen por todos
refusing to discuss the worst days with outsiders || negándose a hablar de los peores días con ajenos
remembering every officer who left the ranks to save their own skin || recordando a cada oficial que abandonó las filas para salvarse
singing the old marching songs at the loudest hour || cantando las viejas marchas a la hora más ruidosa
rewarding those who share a hardship with a place at the table || premiando con un sitio a la mesa a quienes compartieron una penuria
guarding its own pensions more fiercely than the common good || defendiendo sus pensiones con más fiereza que el bien común
doing small repairs for its neighbours as a form of recruiting || haciendo pequeños arreglos a los vecinos como forma de reclutar
sharing the cost of a proper burial for any of its own || compartiendo el coste de un entierro digno para cualquiera de los suyos
hiding the weapons of its comrades when the law comes looking || escondiendo las armas de los camaradas cuando llega la ley
bringing a veteran forward to speak at each important meeting || llevando a un veterano a hablar en cada reunión importante
spreading tales of an old foe that might return || difundiendo cuentos de un viejo enemigo que podría volver
sleeping in the open once a year to keep in practice || durmiendo a la intemperie una vez al año para no perder la práctica
settling its quarrels with a wrestling match || resolviendo sus disputas con un combate de lucha
noting on a muster roll those who owe it a favour || anotando en una lista a quienes le deben un favor
guarding the doors of its friends during their festivals || guardando las puertas de sus amigos durante sus fiestas
making the soft recruits carry the loads of the hardened || haciendo que los reclutas blandos carguen con lo de los curtidos
hosting a feast for the anniversary of every victory || dando un banquete por cada aniversario de victoria
demanding a share in the choice of every new captain || exigiendo voz en la elección de cada nuevo capitán
holding a quiet vote on whether to obey the next order || votando en silencio si obedecer la próxima orden
spending its pensions on drink and generosity in equal parts || gastando sus pensiones en bebida y generosidad a partes iguales
swearing never to speak of a certain night || jurando no hablar jamás de cierta noche
"""


def _split(text: str) -> dict[str, list[str]]:
    """The lines of ``text`` by the kind of the block they are in."""
    blocks: dict[str, list[str]] = {}
    current: list[str] | None = None
    for line in text.splitlines():
        line = line.strip()
        if line.startswith("["):
            current = blocks.setdefault(line.strip("[] "), [])
        elif line and not line.startswith("#") and current is not None:
            current.append(line)
    return blocks


def _pair(line: str) -> tuple[str, str]:
    english, spanish = line.split(" || ")
    return english.strip(), spanish.strip()


def _goal(line: str) -> NewGoal:
    head, rest = line.split(" | ", 1)
    english, spanish = _pair(rest)
    return head.startswith("!"), head.lstrip("!").strip(), english, spanish


GOAL_BLOCKS: dict[str, list[NewGoal]] = {
    kind: [_goal(line) for line in lines] for kind, lines in _split(GOALS_TEXT).items()
}
METHOD_BLOCKS: dict[str, list[NewMethod]] = {
    kind: [_pair(line) for line in lines] for kind, lines in _split(METHODS_TEXT).items()
}
