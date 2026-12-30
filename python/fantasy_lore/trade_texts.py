"""The lines of the trade section (content version 21).

A line is ``conditions || English || Spanish``. The conditions are words separated by spaces that
must all hold (``a,b``: one of them; ``!a``: it must not hold); they are the tags of the place
(``prices.price_tags``) and a few of the choice (``district``, ``known``, ``r:road``...).

A line agrees with its good through marks: ``{it}``/``{It}`` (it, them), ``{is}`` (is, are),
``{s}`` and ``{es}`` (the ending of an English verb of the good), ``{lo}`` (lo, la, los, las),
``{n}`` (the plural of a Spanish verb), ``{o}`` (o, a, os, as), ``{el}`` (él, ella, ellos,
ellas), ``{le}`` (le, les), ``{ser}`` (es, son), ``{pl}`` (the Spanish plural "s"), ``{much}``
(much, many) and ``{good}`` (the name of the good). ``{to}`` and ``{from_}`` are the
partner with its preposition ("to Porto", "al pueblo"), ``{name}`` the partner alone, ``{district}``
a district of the map and
``{of_district}`` the same after "de". All the text is original.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Line:
    need: tuple[tuple[str, ...], ...]
    avoid: tuple[str, ...]
    en: str
    es: str
    since: int = 1  # a later version appends with ``content.added``


def _lines(block: str) -> tuple[Line, ...]:
    found = []
    for row in block.strip().splitlines():
        conditions, en, es = (part.strip() for part in row.split("||"))
        need, avoid = [], []
        for word in conditions.split():
            if word.startswith("!"):
                avoid.append(word[1:])
            else:
                need.append(tuple(word.split(",")))
        found.append(Line(tuple(need), tuple(avoid), en, es))
    return tuple(found)


# -- who makes a good, or where ----------------------------------------------------------------

MAKE: dict[str, tuple[Line, ...]] = {
    "food": _lines("""
 || the households around put by more than they can use themselves || las casas de los alrededores guardan más de lo que gastan
 || whole families live by {it} from one season to the next || hay familias enteras que viven de {el} de una estación a otra
 || the smallholders bring {it} in by the basket || los pequeños labradores {lo} traen en cestos
 || the best of the year goes straight into the storehouses || lo mejor del año va derecho a los almacenes
 || the steadings within half a day's walk send {it} in || llega{n} de las alquerías que quedan a media jornada
 || the old hands teach the young how to tell good from bad || los viejos enseñan a los jóvenes a distinguir lo bueno de lo malo
 || women and children do much of the sorting at home || buena parte se escoge en casa, entre mujeres y niños
 || the harvest decides how much there is to spare || la cosecha decide cuánto sobra cada año
 district || a few families in {district} see to {it} || unas cuantas familias {of_district} {lo} tienen a su cargo
 farm || the farms beyond the last houses send {it} in every week || las granjas de más allá de las últimas casas {lo} mandan cada semana
 plains || the open fields give more than the place needs || los campos abiertos dan más de lo que el lugar necesita
 valley || the terraces of the valley are tended with care for {it} || los bancales del valle se cuidan con esmero para sacar{lo}
 river || the plots on the river bank yield well || las huertas de la ribera rinden bien
 temple || the temple takes a measure of {it} before anyone sells || el templo aparta una medida antes de que nadie venda
 village || nearly every yard in the village has a hand in this || casi no hay corral en el pueblo que no ponga su parte
 urban || middlemen gather {it} from the country and grade {it} behind the walls of their stores || los intermediarios {lo} juntan en el campo y {lo} clasifican en sus almacenes
"""),
    "cellar": _lines("""
 || {It} rest{s} in cool cellars until a buyer comes || reposa{n} en bodegas frescas hasta que aparece comprador
 || a handful of families keep their method to themselves || un puñado de familias guarda el secreto de su elaboración
 || the casks are filled, tapped and filled again all year || los toneles se llenan, se catan y se vuelven a llenar todo el año
 || the smell gives away half the back streets || el olor delata media docena de callejones
 || every maker swears the neighbour's is watered down || cada elaborador jura que el vecino rebaja lo suyo con agua
 || the taverns buy the first of {it} and argue about the rest || las tabernas compran lo primero y discuten por lo demás
 || the press and the vats are shared and booked by turns || la prensa y las cubas son comunes y se piden por turnos
 || the older batches fetch a far better price than the new || las partidas viejas se pagan mucho mejor que las nuevas
 district || the cellars of {district} hold most of {it} || las bodegas {of_district} guardan casi tod{o}
 farm,valley,plains || what the fields give is turned into something that keeps || lo que da el campo se convierte en algo que aguanta
 temple || part of every batch is owed to the temple cellar || una parte de cada tanda se debe a la bodega del templo
 inn,post || the innkeepers make their own and sell what their guests leave || los posaderos {lo} elaboran ellos mismos y venden lo que no gastan sus huéspedes
 urban || licensed houses make {it} under the eye of the authorities || {lo} elaboran casas con licencia, bajo la mirada de las autoridades
"""),
    "sea": _lines("""
 || the catch is cleaned and salted the same day || la captura se limpia y se sala el mismo día
 || the whole waterfront smells of it from dawn || toda la orilla huele a {good} desde el alba
 || the crews share the take by old custom || las cuadrillas se reparten las ganancias según una vieja costumbre
 || the women who clean and salt {it} set the pace of the work || las mujeres que {lo} limpian y {lo} salan marcan el ritmo del trabajo
 || racks of {it} dry in the wind behind the houses || detrás de las casas se secan al viento hileras enteras
 || bad weather can stop the supply for a week || el mal tiempo puede cortar el suministro una semana
 coast || the boats go out on the night tide for {it} || las barcas salen con la marea de la noche a buscar{lo}
 coast || the families along the shore have no other living || las familias de la costa no viven de otra cosa
 river !coast || {It} {is} netted in the slow water below the landing || se saca{n} con redes en el remanso, aguas abajo del embarcadero
 port || {It} {is} weighed on the quay as soon as the hulls touch || se pesa{n} en el muelle en cuanto atracan las barcas
 lakefolk || {It} come{s} out of the lakes in wicker traps || sale{n} de los lagos en nasas de mimbre
 island || the island has little else to offer, but plenty of this || la isla tiene poco más que ofrecer, pero {lo} da de sobra
 district || the sheds of {district} take the whole catch || los cobertizos {of_district} se quedan con toda la captura
"""),
    "hunt": _lines("""
 || trappers bring {it} in and argue over every price || los tramperos {lo} traen y regatean cada moneda
 || the supply depends on the hunters, and the hunters depend on the weather || todo depende de los cazadores, y los cazadores dependen del tiempo
 || the hunting grounds are passed from parent to child || los cotos pasan de padres a hijos
 || a good winter fills the sheds and a bad one empties them || un buen invierno llena los cobertizos y uno malo los vacía
 || the skinners work in a yard downwind of everyone || los desolladores trabajan en un corral donde el viento se lleva el olor
 || few know the trails where the best is found || pocos conocen las veredas donde está lo mejor
 || the hunters come down with {it} at the start of each month || los cazadores {lo} bajan a primeros de mes
 || {It} {is} cured slowly over low smoke || se cura{n} despacio con humo flojo
 || the lord's foresters take their share first || los guardabosques del señor se cobran primero su parte
 forest || the deep woods supply {it}, to those who dare go in || {lo} da la espesura a quien se atreve a entrar
 mountain || {It} come{s} down from the high ground on men's backs || baja{n} de las cumbres a hombros
 cold,tundra || the cold makes {it} better than any from the south || con el frío sale{n} mejor que nada de lo que llega del sur
 plains,grass || riders take {it} on the open grassland || los jinetes {lo} consiguen en los pastizales abiertos
"""),
    "livestock": _lines("""
 || the herds are counted and marked each spring || los rebaños se cuentan y se marcan cada primavera
 || breeders keep their best stock out of sight of buyers || los criadores esconden sus mejores ejemplares a los compradores
 || drovers bring the beasts down for sale in the autumn || los arrieros bajan las reatas en otoño para venderlas
 || every animal carries the brand of the family that raised it || cada animal lleva el hierro de la familia que lo crió
 || buyers check teeth and hooves before talking money || los compradores miran dientes y cascos antes de hablar de dinero
 || the pens fill up days before the sale || los cercados se llenan días antes de la venta
 || a sick beast can ruin a whole season's trade || un animal enfermo puede arruinar la venta de todo un año
 || the herders sleep beside the animals when thieves are about || los pastores duermen junto a las bestias cuando rondan ladrones
 plains,grass || the grassland all around is good for breeding || los pastos de alrededor son buenos para la cría
 mountain || the beasts summer on the high pastures and winter below || las reses veranean en los pastos altos e invernan abajo
 herd || the breeding lines here are known far off || las estirpes de aquí tienen fama lejos
 nomad || the clans raise the animals on the move || los clanes {lo} crían de camino
 river || the beasts are watered and fattened on the river meadows || las reses abrevan y engordan en los prados de la ribera
 farm || the farms raise the animals alongside their crops || las granjas {lo} crían junto a sus cultivos
"""),
    "wood": _lines("""
 || the cutters work in gangs and are paid by the load || las cuadrillas trabajan a destajo, a tanto la carga
 || {It} {is} stacked to season for a year before anyone buys || se apila{n} un año a secar antes de que nadie {lo} compre
 || sledges and mules drag {it} down to the yards || los mulos y las narrias {lo} bajan arrastrando hasta los patios
 || the right to take {it} is leased every few years || el derecho a sacar{lo} se arrienda cada pocos años
 || the yards measure {it} with a notched pole || en los patios {lo} miden con una vara de muescas
 || the work is slow and heavy and pays just enough || es un trabajo lento y pesado que da para ir tirando
 || smoke and sawdust mark the places of work || el humo y el serrín delatan dónde se trabaja
 forest || the woods around supply {it}, a stand at a time || los bosques de alrededor {lo} dan, tramo a tramo
 forest || the foresters' guild decides which trees may fall || el gremio de leñadores decide qué árboles caen
 mountain || the slopes above the place supply {it} || se saca{n} de las laderas que dominan el lugar
 river || rafts of {it} wait at the bank for high water || las almadías esperan en la orilla a que crezca el agua
 district || the yards of {district} are piled high with {it} || los patios {of_district} están a rebosar
 hot || {It} {is} worked in the early hours, before the heat || se trabaja{n} de madrugada, antes de que apriete el calor
 cold || the hard work is done in winter, when the ground is hard || lo duro se hace en invierno, con la tierra dura
"""),
    "stone": _lines("""
 || {It} {is} dug by hand and sorted at the mouth of the workings || se saca{n} a mano y se escoge{n} a la boca del tajo
 || the diggers are a closed lot and marry among themselves || la gente del tajo es cerrada y se casa entre sí
 || carts wait in line for {it} at the end of each week || los carros hacen cola para cargar{lo} al final de cada semana
 || every load is checked for rubble hidden underneath || cada carga se revisa por si lleva escombro debajo
 || the workings have swallowed a few careless men || el tajo se ha tragado a más de un descuidado
 || the dust gets into the bread || el polvo se mete hasta en el pan
 || {It} {is} measured by the basket, and the baskets are inspected || se mide{n} por espuertas, y las espuertas se inspeccionan
 || an old concession says who may dig and where || una vieja concesión dice quién puede excavar y dónde
 mountain || the workings are high up the valley || los tajos están valle arriba
 mine || the diggings are what keeps the place alive || las excavaciones son lo que mantiene vivo el lugar
 coast || {It} come{s} from the flats along the shore || se saca{n} de los llanos de la costa
 desert || {It} {is} cut and carried in the cool of the night || se corta{n} y se acarrea{n} con el fresco de la noche
 river || {It} {is} loaded on the river, below the workings || se carga{n} en el río, aguas abajo del tajo
 district || the masters of {district} hold the rights to {it} || los maestros {of_district} tienen los derechos
"""),
    "metal": _lines("""
 || the furnaces burn through the night when an order is large || los hornos arden toda la noche cuando hay un pedido grande
 || nothing leaves before {it} {is} stamped || nada sale sin su sello
 || the assayer weighs every piece and trusts no other scale || el ensayador pesa cada pieza y no se fía de otra balanza
 || the smelters guard their recipes like a family debt || los fundidores guardan sus mezclas como una deuda de familia
 || a strong room holds {it} until the escort is ready || una cámara con buena cerradura {lo} guarda hasta que la escolta está lista
 || the work is hot, loud and well paid || el trabajo es ardiente, ruidoso y bien pagado
 || clerks write every piece down twice || los escribientes apuntan cada pieza dos veces
 || buyers send their own testers before paying || los compradores mandan a sus propios catadores antes de pagar
 || the charcoal {it} take{s} costs nearly as much as the ore || el carbón que gasta{n} cuesta casi tanto como el mineral
 mountain,mine || {It} come{s} down from the shafts up the valley || baja{n} de las galerías de valle arriba
 mine || three generations have worked the same seams for {it} || tres generaciones han trabajado las mismas vetas
 !no_smith || the smiths keep what they need and sell the rest || los herreros se quedan lo que necesitan y venden el resto
 district || the forges of {district} turn {it} out || las forjas {of_district} {lo} producen
"""),
    "cloth": _lines("""
 || {It} {is} worked at home, in the hours left over from other work || se trabaja{n} en casa, en las horas que dejan libres otras labores
 || the merchants put out the raw stuff and collect the finished work || los mercaderes reparten la materia y recogen la labor hecha
 || you can hear the looms and the mallets from the street || desde la calle se oyen telares y mazos
 || a mark on each bundle says whose hands made it || una marca en cada fardo dice de qué manos salió
 || the washing and dressing keep a whole lane busy || el lavado y el apresto dan trabajo a una calle entera
 || apprentices learn the first year on what nobody will buy || los aprendices pasan el primer año con lo que nadie va a comprar
 || an inspector rejects anything short of measure || un veedor rechaza todo lo que no dé la medida
 || {It} {is} baled tight to keep out the damp || se embala{n} en fardos apretados para que no entre la humedad
 || widows run several of the best workshops || varios de los mejores talleres los llevan viudas
 district || the workshops of {district} have made their name with {it} || los talleres {of_district} se han ganado la fama con {el}
 herd || it begins with the flocks on the hills around || todo empieza en los rebaños de los montes de alrededor
 river || the rinsing is done in the river, downstream of the drinking water || se aclara{n} en el río, aguas abajo del agua de beber
 urban || the guild fixes the width, the weight and the price || el gremio fija el ancho, el peso y el precio
 cold || the long winters leave plenty of time for the work || los inviernos largos dejan tiempo de sobra para la labor
"""),
    "luxury": _lines("""
 || only a few hands are trusted with {it} || solo unas pocas manos pueden tocar{lo}
 || {It} {is} sorted by lamplight behind a barred door || se escoge{n} a la luz de un candil, tras una puerta atrancada
 || a small box of {it} is worth a season's wages || una caja pequeña de {good} vale el jornal de una temporada
 || the dealers speak of {it} in whispers and in grades || los tratantes hablan de {el} en voz baja y por calidades
 || the best pieces are spoken for before they are ready || las mejores piezas están apalabradas antes de estar listas
 || forgeries turn up often enough that buyers bring an expert || las falsificaciones menudean tanto que se compra con un perito al lado
 || {It} travel{s} in sealed packets and careful ledgers || viaja{n} en paquetes lacrados y queda{n} en libros llevados con cuidado
 || one old house has handled {it} for as long as anyone remembers || una casa antigua se encarga de {el} desde que se tiene memoria
 || the makers are paid badly for something sold dear || quienes {lo} producen cobran poco por algo que se vende caro
 district || the back rooms of {district} deal in {it} || las trastiendas {of_district} comercian con {el}
 urban || rich households buy the first choice || las casas ricas compran lo más selecto
 temple || the temple buys the finest and blesses the rest || el templo compra lo mejor y bendice lo demás
 trade,port || factors from far off keep an agent here just for this || hay factores de lejos que tienen aquí un agente solo para eso
"""),
    "learning": _lines("""
 || patient hands turn out a little at a time || unas manos pacientes sacan adelante tandas muy pequeñas
 || a single careless candle could end the whole stock || una vela descuidada podría acabar con todas las existencias
 || {It} {is} kept high and dry, away from mice || se guarda{n} en alto y en seco, lejos de los ratones
 || orders are taken months ahead || los encargos se apuntan con meses de antelación
 || the masters sign their work and dislike being hurried || los maestros firman su trabajo y no soportan las prisas
 || buyers are scholars, clerks and the occasional spy || compran sabios, escribanos y algún que otro espía
 || the censor glances at what leaves || el censor echa un vistazo a lo que sale
 || the work takes good water, good light and a quiet street || la labor pide buena agua, buena luz y una calle tranquila
 || rags, skins and gall are bought in from all about || se compran trapos, pieles y agallas en toda la comarca
 learning || the schools here could not work without {it} || las escuelas de aquí no podrían trabajar sin {el}
 temple || the temple scriptorium does the finest of {it} || el escritorio del templo hace lo más fino
 district || a lane in {district} lives by {it} || una calle {of_district} vive de {el}
 urban || the law courts alone would keep the makers busy || solo con los tribunales ya tendrían trabajo de sobra
"""),
    "craft": _lines("""
 || the workshops turn {it} out to order || los talleres {lo} hacen por encargo
 || a master and a few apprentices do what a town expects of ten || un maestro y unos pocos aprendices hacen el trabajo de diez
 || each piece is stamped so that faults can be traced || cada pieza va marcada para saber a quién reclamar
 || the makers borrow from the buyers to get materials || los artesanos piden adelantos a los compradores para el material
 || {It} {is} packed in straw and counted twice || se embala{n} en paja y se cuenta{n} dos veces
 || the trade is taught only inside the family || el oficio solo se enseña dentro de la familia
 || orders pile up whenever there is talk of war or a wedding || los encargos se amontonan en cuanto se habla de guerra o de boda
 || a sound reputation brings buyers who ask for the maker by name || la buena fama trae compradores que preguntan por el artesano por su nombre
 || nothing leaves before the guild has looked it over || nada sale sin que el gremio le haya echado un ojo
 || hammering and cursing start at first light || los martillazos y los juramentos empiezan con el primer sol
 craft || {It} {is} the pride of the local workshops || {ser} el orgullo de los talleres del lugar
 district || the artisans of {district} make {it} || los artesanos {of_district} {lo} fabrican
 port,coast || the yards by the water keep the makers busy || los astilleros de la orilla dan mucho trabajo a los artesanos
 war,citadel || the garrison is the first and worst-paying customer || la guarnición es el primer cliente y el que peor paga
"""),
    "captive": _lines("""
 || people are held in locked sheds and sold as property || hay personas encerradas en barracones que se venden como si fueran cosas
 || debtors and prisoners of raids end up on the block || deudores y cautivos de las correrías acaban en la tarima
 || the pens are kept out of sight of the main street || los encierros quedan fuera de la vista de la calle principal
 || it is lawful here, and many look away || aquí es legal, y muchos miran hacia otro lado
 || the dealers are rich and nobody's friends || los tratantes son ricos y no tienen amigos
 || guards watch the doors and the families who come asking || los guardias vigilan las puertas y a las familias que vienen a preguntar
 || every sale is written down, names included or not || cada venta queda anotada, con nombre o sin nombre
 || some in the place would end it, and say so quietly || hay quien querría ponerle fin, y lo dice en voz baja
 || runaways are hunted for a reward || por quien huye se ofrece recompensa
 || freed captives live at the edge of the place and remember || los libertos viven en las afueras y no olvidan
 || the auction is short and nobody lingers || la subasta es breve y nadie se entretiene
 || chains are made and mended next door || en la casa de al lado se forjan y remiendan cadenas
"""),
    "other": _lines("""
 || the people here have their own way of making {it} || la gente de aquí tiene su propia forma de hacer{lo}
 || this is a local matter that outsiders rarely understand || es cosa del lugar que los forasteros apenas entienden
 || a few households know how to get {it} right || unas pocas casas saben dar{le} el punto
 || {It} {has} earned the place a small name || le ha{n} dado al lugar cierto nombre
 || the work goes on quietly all year || la labor sigue sin ruido todo el año
 || nobody remembers who started it || nadie recuerda quién empezó
 || those who make {it} are wary of questions || quienes {lo} hacen recelan de las preguntas
 || more hands take this up every few years || cada pocos años se apunta más gente al oficio
 || {It} {is} gathered up and sold in lots || se junta{n} y se vende{n} por lotes
 || the money pays for much of what the place cannot make || con {el} se paga buena parte de lo que aquí no se hace
 || the method is older than the oldest house || el método es más viejo que la casa más antigua
 || buyers come asking for {it} by name || los compradores vienen preguntando por {el}
"""),
}  # fmt: skip

# -- where a good goes -------------------------------------------------------------------------

SEND = _lines("""
 || the surplus goes {to} || lo que sobra va {to}
 || buyers {from_} come for {it} || vienen compradores {from_} a buscar{lo}
 || most of {it} end{s} up sold {to} || casi tod{o} se acaba{n} vendiendo {to}
 || there are steady orders {from_} || hay pedidos fijos {from_}
 || the best lots are saved for {name} || las mejores partidas se reservan para {name}
 || the dealers count on {name} to take {it} || los tratantes cuentan con {name} para colocar{lo}
 !beasts || they send {it} {to} whenever there is enough to load || {lo} mandan {to} en cuanto hay para una carga
 || traders pay for {it} in advance and take {it} {to} || los mercaderes {lo} pagan por adelantado y se {lo} llevan {to}
 r:road || {It} leave{s} by road {to} || sale{n} por el camino rumbo {to}
 r:road !beasts || loaded carts take the road {to} every few days || cada pocos días salen carros cargados por el camino {to}
 r:road !beasts || carters haul {it} by road {to} || los carreteros {lo} acarrean por el camino hasta {name}
 r:road || the road {to} carries the greater part || por el camino {to} se va la mayor parte
 r:trail !beasts || mule trains carry {it} {to} over the trail || las recuas {lo} llevan {to} por el sendero
 r:trail !beasts || {It} go{es} on pack animals {to}, by a rough trail || va{n} a lomo de bestia {to}, por un mal sendero
 r:trail !beasts || the trail {to} allows only what a mule can bear, so they pack {it} small || el sendero {to} solo admite lo que aguanta un mulo, así que {lo} embalan en fardos pequeños
 r:trail !beasts || once the trail is dry, packers set out {to} || cuando el sendero se seca, los arrieros salen {to}
 r:sea || ships carry {it} over the sea {to} || los barcos {lo} llevan por mar {to}
 r:sea || {It} wait{s} on the quay for the next ship {from_} || espera{n} en el muelle el siguiente barco {from_}
 r:sea !beasts || they stow {it} in the holds and sail {to} || {lo} estiban en las bodegas y ponen rumbo {to}
 r:sea || coasting ships make the run {to} when the wind allows || los barcos de cabotaje hacen la travesía {to} cuando el viento deja
 r:river way:down || {It} go{es} by water {to} || va{n} por agua {to}
 r:river way:down || barges float {it} {to} on the current || las barcazas {lo} llevan {to} a favor de la corriente
 r:river way:down || the current does the carrying, all the way {to} || la corriente se encarga del porte hasta llegar {to}
 r:river || at high water the boats take {it} {to} || con el río crecido, las barcas {lo} llevan {to}
 r:river || the boatmen carry {it} {to} || los barqueros {lo} llevan {to}
 r:river way:up || barges are poled {to} with {it} || las barcazas {lo} llevan {to} a fuerza de pértiga
 r:river way:up || {It} go{es} by water {to}, slowly, against the current || va{n} por agua {to}, despacio, contra la corriente
 r:river way:up || the boatmen haul {it} {to} against the current || los barqueros {lo} remolcan {to} contra la corriente
 r:road beasts || {It} {is} walked {to} along the road || hace{n} a pie el camino hasta {name}
 r:trail beasts || {It} {is} driven over the trail {to} || recorre{n} a pie el sendero {to}
""")

OWN = _lines("""
 || {It} {is} sold in {square} || se vende{n} en {square}
 || {It} never travel{s} far: {square} takes the lot || no viaja{n} lejos: {square} {lo} absorbe por entero
 || the stalls of {square} are the only outlet needed || los puestos de {square} bastan como salida
 || buyers find {it} on market days in {square} || los compradores {lo} encuentran los días de mercado en {square}
 || they sell {it} retail in {square} || {lo} venden al menudeo en {square}
 || what is offered in {square} rarely lasts till noon || lo que se ofrece en {square} rara vez llega al mediodía
 || the haggling over {it} in {square} is half the entertainment || el regateo en {square} es la mitad del espectáculo
 !beasts || the neighbours carry {it} to {square} in baskets and barrows || los vecinos {lo} llevan en cestas y carretillas hasta {square}
 || {It} go{es} no farther than {square} || no pasa{n} de {square}
 || dealers meet in {square} to settle the price || los tratantes se juntan en {square} para fijar el precio
 || most households get their share straight from {square} || casi todas las casas se surten directamente en {square}
 || whatever is made finds a buyer in {square} || todo lo que se produce encuentra comprador en {square}
""")

# -- where captives go and come from: told soberly -----------------------------------------------

CAPTIVE_SEND = _lines("""
 || they are taken {to} under guard || se {lo} llevan {to} con escolta
 || dealers {from_} come to buy || vienen tratantes {from_} a comprar
 || the sales are agreed beforehand with buyers {from_} || las ventas se apalabran de antemano con compradores {from_}
""")
CAPTIVE_OWN = _lines("""
 || they are sold in {square}, in front of anyone who cares to look || se venden en {square}, a la vista de quien quiera mirar
 || the sales are held in a corner of {square} || las ventas se hacen en un rincón de {square}
""")
CAPTIVE_BUY = _lines("""
 || they are brought in chains {from_} || llegan encadenad{o}s {from_}
 || dealers {from_} bring them under guard || los tratantes {from_} {lo} traen con escolta
""")
CAPTIVE_BUY_OWN = _lines("""
 || they are bought at auction in {square} || se compran en subasta en {square}
 || those who want labour buy {it} in {square}, and few ask where {it} came from || quien busca brazos {lo} compra en {square}, y pocos preguntan de dónde viene{n}
""")

# -- where a good comes from -------------------------------------------------------------------

BUY = _lines("""
 || {It} {has} to be brought in {from_} || hay que traer{lo} {from_}
 || nobody here makes enough, so more come{s} {from_} || aquí no se produce{n} bastante{pl}, así que se trae{n} {from_}
 || the storekeepers order {it} {from_} || los tenderos hacen sus pedidos {from_}
 || supplies arrive {from_}, never quite on time || las remesas llegan {from_}, nunca del todo a tiempo
 !beasts || what the place uses is mostly {from_} || casi todo lo que se gasta aquí viene {from_}
 || dealers {from_} bring {it} and leave with full purses || los tratantes {from_} {lo} traen y se van con la bolsa llena
 || without the trade with {name} there would be none || sin el trato con {name} no habría existencias
 || people pay whatever is asked for {it}, grumbling about {name} || se paga lo que pidan, refunfuñando contra {name}
 || the place buys {it} {from_} || el lugar {lo} compra {from_}
 || an agent goes to {name} twice a season to buy {it} || un agente va dos veces por temporada {to} a comprar{lo}
 r:road !beasts || carts bring {it} by road {from_} || los carros {lo} traen por el camino {from_}
 r:road || {It} come{s} up the road {from_} and {is} gone within days || llega{n} por el camino {from_} y en pocos días no queda{n}
 r:road || the carriers on the road {from_} charge dearly || los porteadores del camino {from_} cobran caro el viaje
 r:road || when rain closes the road {from_}, prices jump || cuando la lluvia corta el camino {from_}, los precios se disparan
 r:trail !beasts || pack mules bring {it} over the trail {from_} || las mulas {lo} traen por el sendero {from_}
 r:trail !beasts || {It} arrive{s} {from_} in small loads, along a narrow trail || llega{n} {from_} en cargas pequeñas, por un sendero estrecho
 r:trail || a snowed or flooded trail {from_} means doing without || si el sendero {from_} se anega o se cierra, toca apañarse sin {el}
 r:sea || {It} come{s} by sea {from_} || llega{n} por mar {from_}
 r:sea || the ship {from_} is watched for from the quay || desde el muelle se otea el barco {from_}
 r:sea || cargoes {from_} are unloaded and sold on the spot || los cargamentos {from_} se descargan y se venden allí mismo
 r:river || {It} come{s} by boat {from_} || llega{n} en barca {from_}
 r:river way:down || barges {from_} bring {it}, poling against the current || las barcazas {from_} {lo} traen a fuerza de pértiga
 r:river way:up || {It} come{s} down on the current {from_} || baja{n} con la corriente {from_}
 r:road beasts || {It} walk{s} in {from_} by road || llega{n} por su propio pie {from_}
 r:trail beasts || {It} {is} driven {from_} over a narrow trail || llega{n} {from_} a pie, por un sendero estrecho
""")

BUY_OWN = _lines("""
 || {It} {has} to be bought in {square}, at whatever the day asks || hay que comprar{lo} en {square}, al precio del día
 || the stalls of {square} supply {it} || {lo} surten los puestos de {square}
 || outside sellers bring {it} to {square} || los vendedores de fuera {lo} traen a {square}
 || people stock up on market days in {square} || la gente se abastece los días de mercado en {square}
 || households buy {it} in {square}, a little at a time || las casas {lo} compran en {square}, poco a poco
 || there {is} never {much} of {it} in {square} || en {square} nunca sobra{n}
 || whoever arrives late at {square} goes without || quien llega tarde a {square} se queda sin nada
 || the shops get {it} from the dealers in {square} || las tiendas {lo} consiguen de los tratantes de {square}
 || what comes to {square} is bought before the stalls are up || lo que llega a {square} se vende antes de montar los puestos
 || its price in {square} is a daily complaint || su precio en {square} es motivo de queja diaria
""")

# said after a good that is made here and bought as well
SHORT = _lines("""
 || what is made here is not enough || lo que se saca aquí no basta
 || the local supply runs out long before the year does || la producción propia se acaba mucho antes que el año
""")

# -- what only passes through ------------------------------------------------------------------

THROUGH = _lines("""
 || {It} come{s} in {from_} and go{es} straight out again {to} || entra{n} {from_} y vuelve{n} a salir {to}
 !many || warehouses hold {it} a few days between {name} and {other} || pasa{n} unos días en los almacenes, entre {name} y {other}
 || nobody here uses {it}, but plenty live off moving {it} {from_} {to} || aquí nadie {lo} gasta, pero muchos viven de mover{lo} {from_} {to}
 || brokers buy {it} {from_} and sell {it} on {to} without ever unpacking {it} || los corredores {lo} compran {from_} y {lo} revenden {to} sin llegar a desembalar{lo}
 || {It} change{s} hands here on the way {from_} {to} || aquí cambia{n} de manos en el viaje {from_} {to}
 || porters unload {it} {from_} and load {it} again for {other} || los mozos {lo} descargan al llegar {from_} y {lo} vuelven a cargar para {other}
 || the place takes a cut of everything bound {from_} {to} || el lugar saca tajada de todo lo que va {from_} {to}
 !many || {It} wait{s} here for an escort between {name} and {other} || espera{n} aquí escolta entre {name} y {other}
 port || {It} {is} moved from hold to cart on the quay, {from_} {to} || en el muelle pasa{n} de la bodega al carro, {from_} {to}
 || the inns are full of those who carry {it} {from_} {to} || las posadas se llenan de quienes {lo} llevan {from_} {to}
""")

# -- the partners of a settlement with no world ------------------------------------------------

# conditions || English || Spanish || route
_PLACES = """
 !desert !underground || the villages round about || las aldeas de los alrededores || road
 !underground || the nearest market town || la villa de mercado más cercana || road
 || a city several days off || una ciudad a varios días de viaje || road
 mountain,valley || the hill villages || los pueblos de la sierra || trail
 mountain || the far side of the pass || el otro lado del puerto de montaña || trail
 forest || the clearings deeper in the woods || los claros del interior del bosque || trail
 desert || the oasis towns || los pueblos de los oasis || trail
 desert || the caravan stations || los caravasares || road
 cold,tundra || the winter camps || los campamentos de invierno || trail
 swamp || the stilt hamlets of the marsh || los caseríos sobre pilotes de la ciénaga || trail
 plains,grass || the herding camps || los campamentos de pastores || trail
 plains,farm || the farming towns of the lowlands || los pueblos labradores del llano || road
 border || the lands across the border || las tierras del otro lado de la frontera || road
 underground || the surface towns || los pueblos de la superficie || road
 underground || the deeper halls || las galerías más hondas || trail
 river || the river towns downstream || los pueblos de río abajo || river down
 river || the landings upriver || los embarcaderos de río arriba || river up
 coast || the fishing harbours along the shore || los puertos pesqueros de la costa || sea
 coast || a port two days away || un puerto a dos días de viaje || road
 port || the ports across the water || los puertos del otro lado del mar || sea
 island || the mainland || tierra firme || sea
 crossroads,post || the far towns along the highway || los pueblos lejanos de la calzada || road
"""


@dataclass(frozen=True)
class Spot:
    line: Line
    route: str
    since: int = 1


PLACES = tuple(
    Spot(_lines(" || ".join(row.split("||")[:3]))[0], row.split("||")[3].strip())
    for row in _PLACES.strip().splitlines()
)

# -- the trade notes ---------------------------------------------------------------------------

# who holds the trade: ``{of}`` and ``{to_f}`` are a faction with "of"/"de" and "to"/"a"
HOLDER = {
    "merchants": _lines("""
 || The trade is in the hands of {name}: nothing large is bought without their knowing. || El comercio está en manos {of}: no hay compra grande sin su conocimiento.
 || Anyone who wants to sell in quantity has to speak {to_f} first. || Quien quiera vender al por mayor tiene que hablar antes {to_f}.
 || The warehouses, the scales and most of the carts belong {to_f}. || Los almacenes, las balanzas y casi todos los carros pertenecen {to_f}.
 || Credit comes {from_f}, and so does the price of almost everything. || El crédito viene {of}, y también el precio de casi todo.
"""),
    "guild": _lines("""
 || By charter, no stranger sells retail here without the leave of {name}. || Por fuero, ningún forastero vende al menudeo sin licencia {of}.
 || Weights and quality are checked by the people {of}, who fine without hurry and without mercy. || Las pesas y la calidad las revisa la gente {of}, que multa sin prisa y sin piedad.
 || A seal {from_f} on a bale is worth more than any promise. || Un sello {of} en un fardo vale más que cualquier promesa.
"""),
    "noble": _lines("""
 || The best contracts go to friends {of}, and everyone knows it. || Los mejores contratos son para los amigos {of}, y lo sabe todo el mundo.
 || The great storehouse and the right to weigh belong {to_f}. || El gran almacén y el derecho de pesaje pertenecen {to_f}.
 || A tenth of what is stored goes {to_f} by old right. || Una décima parte de lo almacenado va {to_f} por derecho antiguo.
"""),
    "temple": _lines("""
 || The measures used in every sale are kept in the care {of}. || Las medidas que se usan en cada venta las custodia la gente {of}.
 || Loans for a season's buying are most often had {from_f}. || Los préstamos para la compra de temporada suelen salir {of}.
"""),
    "criminal": _lines("""
 crime || Half of what moves here pays a quiet fee {to_f}, or does not move again. || La mitad de lo que se mueve aquí paga una cuota discreta {to_f}, o no vuelve a moverse.
 || Carters who refuse the protection {of} tend to lose a wheel, or worse. || Los carreteros que rechazan la protección {of} suelen perder una rueda, o algo peor.
"""),
}  # fmt: skip

# smuggling and the hidden hand: for the game master only
SECRET = _lines("""
 || Much comes in after dark and never sees a ledger. || Mucho entra de noche y no pasa por ningún libro.
 || Smugglers move the dearest goods, and some of the watch are paid to look elsewhere. || Los contrabandistas mueven lo más caro, y parte de la guardia cobra por mirar a otro lado.
 || Two sets of accounts are common, and the true one is under a floorboard. || Lo corriente es llevar dos cuentas, y la buena está bajo una tabla del suelo.
 river || Flat boats slip past the toll after midnight. || Las barcas planas se cuelan por el peaje pasada la medianoche.
 coast || Small craft land cargo in the coves and nobody counts it. || Hay chalupas que desembarcan en las calas fardos que nadie cuenta.
 || False bottoms in carts are built by a wheelwright who asks no questions. || Los dobles fondos de los carros los hace un carretero que no pregunta.
 || Whoever informs on the night trade does not stay healthy long. || Quien delata el trajín nocturno no conserva la salud mucho tiempo.
 || A respected dealer is the main buyer of stolen loads. || Un tratante muy respetado es el principal comprador de cargas robadas.
""")
HIDDEN = _lines("""
 || Behind the honest stalls, the real hand on the trade is that {of}. || Tras los puestos honrados, quien de verdad mueve el comercio es la gente {of}.
 || Prices are settled in private by people {of} before the market opens. || Los precios se pactan en privado entre gente {of} antes de que abra el mercado.
""")

# a note on scarcity, tolls and custom, from the facts of the place
NOTE = _lines("""
 || Debts are settled after the harvest, and a bad year leaves many unpaid. || Las deudas se saldan tras la cosecha, y un mal año deja muchas sin pagar.
 || Barter is still common: a day's work for a sack, a kid for a pot. || Aún se trueca mucho: un jornal por un saco, un cabrito por una olla.
 || Strangers are asked to pay in coin and in full. || A los forasteros se les pide pago en moneda y al contado.
 || A handshake before two witnesses binds a sale here. || Aquí un apretón de manos ante dos testigos cierra una venta.
 road,crossroads,post || A toll is taken at the entrance on every loaded beast. || En la entrada se cobra portazgo por cada bestia cargada.
 river || The crossing fee is paid by weight, and the ferryman's scale is generous to himself. || El paso del río se paga al peso, y la balanza del barquero barre para casa.
 port || Harbour dues are collected before a single bale is landed. || Los derechos de puerto se cobran antes de bajar un solo fardo.
 desert || Water is rationed to caravans, and selling it outside the wells is forbidden. || A las caravanas se les raciona el agua, y venderla fuera de los pozos está prohibido.
 cold,tundra || Food is not allowed to leave in the deep of winter. || En lo más crudo del invierno está prohibido sacar comida.
 mountain || When snow closes the passes, salt and oil are worth double. || Cuando la nieve cierra los pasos, la sal y el aceite valen el doble.
 war,fort,citadel || Selling arms to strangers is forbidden without a written permit. || Está prohibido vender armas a forasteros sin permiso escrito.
 isolated || Few sellers make it this far, so anything from outside is haggled over fiercely. || Pocos vendedores llegan hasta aquí, y todo lo de fuera se regatea con saña.
 village || There is no broker: each family sells its own and buys what it can. || No hay corredores: cada familia vende lo suyo y compra lo que puede.
 urban || Sales above a certain sum must be written down by a notary. || Las ventas que pasan de cierta suma se anotan ante escribano.
 temple || Nothing is bought or sold on the holy day, and the rule is kept. || En el día sagrado no se compra ni se vende, y la norma se cumple.
 forest || Cutting and selling timber without the warden's mark is a serious offence. || Cortar y vender madera sin la marca del guardabosques es falta grave.
 !no_smith || Iron is the one thing nobody will give credit for. || Lo único que nadie fía es el hierro.
 farm,plains || Seed grain may not be sold outside the place before sowing. || Antes de la siembra no se puede vender fuera el grano de simiente.
 walls || The gates close at dusk, and late loads pay to sleep outside. || Las puertas se cierran al anochecer, y las cargas rezagadas pagan por dormir fuera.
 capital_state,court || Royal officers may buy first, at a price of their own choosing. || Los oficiales reales tienen derecho de compra preferente, al precio que ellos fijan.
""")

# the market of an Azgaar world: what it holds dear and cheap, and the tax of the state
DEAR_CHEAP = _lines("""
 || At the market of {market}, prices run high for {dear} and low for {cheap}. || En el mercado de {market} andan por las nubes los precios de {dear}, y por los suelos los de {cheap}.
 || Buyers at the market of {market} complain about the price of {dear} and take cheap {cheap} for granted. || En el mercado de {market} todo el mundo se queja de los precios de {dear}, y nadie agradece lo baratos que salen los de {cheap}.
 || The market of {market} is a good place to sell {dear} and to buy {cheap}. || El mercado de {market} es buen sitio para vender {dear} y para comprar {cheap}.
""")
DEAR_ONLY = _lines("""
 || At the market of {market}, prices run high for {dear}. || En el mercado de {market} los precios de {dear} andan por las nubes.
 || Whoever brings {dear} to the market of {market} goes home content. || Quien lleva {dear} al mercado de {market} vuelve contento.
""")
CHEAP_ONLY = _lines("""
 || At the market of {market}, prices run low for {cheap}. || En el mercado de {market} los precios de {cheap} andan por los suelos.
 || The market of {market} is so full of {cheap} that sellers quarrel over buyers. || El mercado de {market} está tan lleno de {cheap} que los vendedores se disputan a los compradores.
""")
TAX = _lines("""
 || The state takes a sales tax of {tax} on every deal. || El Estado se queda un {tax} de cada venta.
 || Every sale pays the state {tax}, and the clerks are diligent. || Cada venta paga al Estado un {tax}, y los recaudadores no descuidan ni una.
 || A tax of {tax} on sales goes to the coffers of the state. || Un impuesto del {tax} sobre las ventas va a las arcas del Estado.
""")
NO_TAX = _lines("""
 || No sales tax is levied here. || Aquí las ventas no pagan impuesto.
""")
