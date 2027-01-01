"""Why two people, two factions or a faction and a person are bound: the reasons of a relation.

``REASONS[(kind, pair)]`` holds pairs (English, Spanish). ``pair`` is ``pp`` (person and
person), ``ff`` (faction and faction), ``fp`` (a faction and a person: the faction is the source)
or ``pf`` (a person and a faction: the person is the source, as in "loyal to" and "owes").

Slots: ``<a>`` is the source and ``<b>`` the target, as written; for a faction there are also
``<a_l>`` (with its article in lower case: "the Grey Ledger" / "el Libro Gris"), ``<a_de>``
("of the Grey Ledger" / "del Libro Gris") and ``<a_a>`` ("to the Grey Ledger" / "al Libro
Gris"). A person's gender shows in ``{masculine|feminine}`` for the source and
``[masculine|feminine]`` for the target. A reason is a whole sentence about both, true whether
it is known or not, and it says nothing about a trait, a motivation or a secret of its own.
"""

from ..lore_blocks import pairs

# More relation reasons: 32 for each list of ``factions.relation_reasons``.
#
# One reason a line, English and Spanish apart by `` || ``, in a block that starts with the header
# ``[kind pair]`` of its list; ``#`` lines name a theme and are skipped. ``factions.relation_reasons``
# appends each block to its first list. The slots and the gender marks are those described in
# ``factions.relation_reasons``; ``tests/test_relation_reasons_more.py`` holds every line to the rules.

TEXT = """
[alliance pp]
# work and trade
<a> and <b> rebuilt a burned workshop between them, and neither has ever sent the other a bill. || <a> y <b> reconstruyeron a medias un taller quemado, y ni <a> ni <b> han pasado nunca la cuenta a la otra persona.
<a> and <b> bought a field in halves and have never once argued about the boundary. || <a> y <b> compraron un campo a medias y nunca han discutido por el lindero.
<a> and <b> pooled their savings to buy an ox, and the ox has outlived two quarrels. || <a> y <b> juntaron sus ahorros para comprar un buey, y el buey ha sobrevivido a dos disputas.
<a> sold <b> a tool at cost price, and <b> has sent {him|her} a steady stream of customers. || <a> vendió una herramienta a <b> al precio de coste, y desde entonces <b> le manda clientes sin parar.
<a> and <b> have stalls side by side at the fair, and each minds the other's when one is called away. || <a> y <b> tienen puestos contiguos en la feria, y cada cual vigila el puesto ajeno cuando tiene que ausentarse.
<a> and <b> agreed long ago never to bid against each other at an auction, and both keep to it. || <a> y <b> acordaron hace tiempo no pujar entre sí en las subastas, y lo han cumplido siempre.
<a> and <b> keep one purse for their trips to the far fairs and have never counted what is in it. || <a> y <b> llevan una sola bolsa en sus viajes a las ferias lejanas y nunca han contado lo que hay dentro.
<a> and <b> were bound to the same master as apprentices and still tell the same stories about those years. || <a> y <b> fueron aprendices del mismo maestro y todavía cuentan las mismas historias de aquellos años.
<a> and <b> sat up through a long night of reckoning so that the books would balance, and neither blamed the other. || <a> y <b> pasaron en vela una larga noche de cuentas para que los libros cuadraran, y ni <a> ni <b> culparon a la otra persona.
<a> and <b> trade seedlings every spring and swear that their orchards taste alike. || <a> y <b> intercambian esquejes cada primavera y juran que sus huertos saben igual.
# a rescue, a fire, a hard time
When fire took <b>'s stock, <a> opened a storeroom and asked for nothing. || Cuando el fuego se llevó las existencias de <b>, <a> abrió un almacén y no pidió nada.
<a> kept <b>'s animals alive while <b> lay in bed with fever, and <b> mended <a>'s roof the spring after. || <a> mantuvo con vida a los animales de <b> mientras <b> guardaba cama con fiebre, y la primavera siguiente <b> arregló el tejado de <a>.
<a> sheltered <b> from a storm on a bad road, and they dine at the same table on that date each year. || <a> dio cobijo a <b> durante una tormenta en un mal camino, y cada año se sientan a cenar a la misma mesa ese día.
<a> hid <b>'s family during a night of riot, and the door of <b>'s house has been open to <a> ever since. || <a> escondió a la familia de <b> durante una noche de disturbios, y desde entonces la puerta de <b> está siempre abierta para <a>.
<a> and <b> walked three days to recover a stolen cart and came home with the cart and a lasting respect. || <a> y <b> caminaron tres días para recuperar un carro robado y volvieron con el carro y con un respeto duradero.
<a> and <b> carried the coffin of a mutual friend on their shoulders, and that day made them almost kin. || <a> y <b> llevaron al hombro el féretro de un amigo común, y aquel día casi se hicieron parientes.
# the law and the court
An accusation of theft against <a> fell apart when <b> swore where <a> had spent that night. || Una acusación de robo contra <a> se vino abajo cuando <b> juró dónde había pasado <a> aquella noche.
<a> and <b> faced the same charge before the court, and each waited at the door for the other's verdict. || <a> y <b> se enfrentaron al mismo cargo ante el tribunal, y cada cual esperó a la puerta el veredicto de la otra persona.
<a> and <b> have vouched for each other before the merchants of the next valley. || <a> y <b> se han avalado mutuamente ante los mercaderes del valle vecino.
# family, wedding, faith
<a> stood witness at <b>'s wedding, and <b> was godparent to the first child of <a>. || <a> fue testigo de la boda de <b>, y <b> fue [padrino|madrina] del primer hijo de <a>.
<a> taught <b>'s eldest to ride, and <b> has mended the tools of <a> without charge since. || <a> enseñó a montar al hijo mayor de <b>, y <b> arregla desde entonces las herramientas de <a> sin cobrar.
<a> and <b> keep the same household god and light its lamp on the same night each year. || <a> y <b> veneran al mismo dios del hogar y encienden su lámpara la misma noche cada año.
<a> and <b> go on the same pilgrimage every spring and carry each other's offerings. || <a> y <b> hacen cada primavera la misma peregrinación y se llevan mutuamente las ofrendas.
A bell paid for by <a> and <b> hangs in the shrine, and each insists on paying half of every repair. || En el santuario cuelga una campana pagada por <a> y por <b>, y cada cual insiste en pagar la mitad de cada reparación.
<a> and <b> each married into a family that hates the other's, and their friendship has survived it. || <a> y <b> se casaron con miembros de familias enemistadas entre sí, y su amistad ha sobrevivido a ello.
# a past event, a game, a custom
<a> taught <b> the rules of a hard game, and they have played it on every holiday. || <a> enseñó a <b> las reglas de un juego difícil, y lo juegan cada día de fiesta.
<a> and <b> sing in the same choir and arrive early to sit side by side. || <a> y <b> cantan en el mismo coro y llegan pronto para sentarse lado a lado.
<a> and <b> argue on opposite sides at every meeting and share a jug afterwards. || <a> y <b> discuten en bandos opuestos en cada reunión y comparten una jarra después.
<a> and <b> are the only people who remember how the old festival was done, and they teach it to the young each year. || <a> y <b> son las únicas personas que recuerdan cómo se hacía la fiesta antigua, y cada año se la enseñan a los jóvenes.
<a> and <b> take turns to keep the watch-fire on the hill at every harvest. || <a> y <b> se turnan para mantener la hoguera de la colina en cada cosecha.
<a> and <b> split the cost of a rented cart that was lost, and called it the price of a friendship. || <a> y <b> se repartieron el coste de un carro alquilado que se perdió, y lo llamaron el precio de una amistad.
<a> and <b> brought in a neighbour's last sheaves by moonlight, and the only pay was thanks. || <a> y <b> recogieron a la luz de la luna las últimas gavillas de un vecino, y el único pago fueron las gracias.

[alliance ff]
<a> and <b> keep a joint chest to pay for a feast that both claim as their own. || <a> y <b> sostienen un arca común para costear una fiesta que reclaman como propia.
<a> and <b> have met under one roof since a single fire took both their halls, and neither has looked for another. || <a> y <b> se reúnen bajo un mismo techo desde que un único incendio se llevó sus dos sedes, y no han buscado otra.
<a> sends its youngest members to learn from <b>, and <b> sends its own to learn from <a>. || <a> envía a sus miembros más jóvenes a aprender con <b>, y <b> envía a los suyos a aprender con <a>.
<a> and <b> pay one watchman between them to guard what neither could guard alone. || <a> y <b> pagan a un mismo vigilante para guardar lo que no podrían guardar por separado.
<a> and <b> drew up one petition between them, and each signed first on its own copy. || <a> y <b> redactaron una sola petición, y cada cual firmó primero en su copia.
<a> stood surety for <b> before those who rule, and <b> has never given it cause to regret it. || <a> salió como garante de <b> ante quienes mandan, y <b> nunca le ha dado motivos para lamentarlo.
<a> and <b> fought a fire in the same row of houses side by side, and still argue over who arrived first. || <a> y <b> apagaron a la vez un incendio en una misma hilera de casas, y todavía discuten quién llegó primero.
<a> and <b> share a patron and keep each other informed of what that patron says. || <a> y <b> comparten un mismo mecenas y se cuentan lo que dice.
<a> and <b> divide the harvest banquet: <a> brings the meat and <b> the music. || <a> y <b> se reparten el banquete de la cosecha: <a> pone la carne y <b> la música.
<a> and <b> walked behind one banner in the last great procession, and a few of their members still wear both colours. || <a> y <b> desfilaron tras un mismo estandarte en la última gran procesión, y algunos de sus miembros todavía llevan ambos colores.
<a> and <b> have an understanding that neither will recruit from the other's ranks. || <a> y <b> han pactado no captar gente de las filas ajenas.
<a> and <b> pay one person between them to argue their cases before the court. || <a> y <b> pagan a una misma persona para que defienda sus pleitos ante el tribunal.
<a> and <b> keep a burial plot in common, and the members of each tend the graves of the other. || <a> y <b> comparten un terreno de sepultura, y los miembros de cada cual cuidan las tumbas de la otra parte.
<a> and <b> joined forces to win a contract too large for either group, and have never said who contributed more. || <a> y <b> unieron fuerzas para ganar un contrato demasiado grande para cualquiera de los dos grupos, y nunca han dicho quién aportó más.
<a> and <b> planted a single hedge between their lands and trim it in turns. || <a> y <b> plantaron un único seto entre sus tierras y lo podan por turnos.
<a> and <b> sent a joint complaint about the road toll and got a hearing they would not have had apart. || <a> y <b> presentaron una queja conjunta por el peaje del camino y consiguieron una audiencia que por separado no habrían tenido.
<a> and <b> have kept the peace of a single street for a generation, each on its own side of it. || <a> y <b> han guardado la paz de una misma calle durante una generación, cada cual en su acera.
<a> and <b> founded a school together, and each still names one of its teachers. || <a> y <b> fundaron una escuela entre las dos partes, y cada cual sigue eligiendo a uno de sus maestros.
<a> and <b> have never needed a written pact: a word at the door was enough. || <a> y <b> nunca han necesitado un pacto escrito: basta con una palabra en la puerta.
<a> shares its schedule of night guards with <b> so that every lane has a lantern lit. || <a> comparte con <b> sus turnos de vigilancia nocturna para que cada callejón tenga una linterna encendida.
<a> and <b> are named in the same generous will, and share its bequest equally. || <a> y <b> figuran a la vez en el testamento de una persona generosa y se reparten a partes iguales lo que dejó.
<a> and <b> pooled their grain in a bad harvest, and nobody remembers who gave more. || <a> y <b> juntaron su grano en una mala cosecha, y ya nadie recuerda quién puso más.
<a> and <b> use the same signal: three knocks mean friends. || <a> y <b> usan la misma contraseña: tres golpes significan amistad.
<a> and <b> drill their recruits on the same field, and on feast days the recruits form a single team. || <a> y <b> entrenan a sus reclutas en el mismo campo, y en los días de fiesta sus reclutas forman un solo equipo.
<a> and <b> bargained for a lower price together and split the saving. || <a> y <b> regatearon un precio más bajo a la vez y se repartieron el ahorro.
<a> and <b> speak well of each other to strangers, and the strangers have noticed. || <a> y <b> se elogian ante los forasteros, y los forasteros se han dado cuenta.
Each founding day, <a> sends a loaf to <b> and <b> sends a cheese to <a>. || Cada año, en el día de su fundación, <a> envía una hogaza a <b> y <b> envía un queso a <a>.
<a> and <b> keep each other's goods dry and safe when the roads are bad. || <a> y <b> se guardan mutuamente las mercancías, secas y a salvo, cuando los caminos están malos.
The members of <a> and <b> have intermarried so often that few of them could say which they belong to. || Los miembros de <a> y de <b> se han casado tanto entre sí que pocos sabrían decir a cuál pertenecen.
<a> and <b> argue every year over who will host their shared feast, and both attend. || <a> y <b> discuten cada año sobre quién organizará la fiesta que comparten, y a la fiesta acuden las dos partes.
<a> and <b> lent each other their best craftsmen for a season, and the craft of each improved. || <a> y <b> se prestaron sus mejores artesanos durante una temporada, y el oficio de cada cual mejoró.
<a> and <b> pay one offering to the temple between them, and the priests have stopped asking who gave more. || <a> y <b> pagan a medias una sola ofrenda al templo, y los sacerdotes han dejado de preguntar quién dio más.

[alliance fp]
<b> speaks for <a_l> whenever it must be heard in council. || <b> habla en nombre <a_de> cuando hay que hacerse oír en el consejo.
<a> opened its hall for the wedding of <b> when nobody else would. || <a> abrió su sede para la boda de <b> cuando nadie más quiso.
<b> teaches a trade to the children of the members of <a_l>, and <a> pays what it can. || <b> enseña un oficio a los hijos de los miembros <a_de>, y <a> paga lo que puede.
<b> carried messages for <a_l> through a winter of closed roads and took no fee. || <b> llevó mensajes <a_de> durante un invierno de caminos cortados y no cobró nada.
<a> stood bail for <b> after a night in the cells, and [he|she] has been on its side since. || <a> pagó la fianza de <b> tras una noche en el calabozo, y desde entonces <b> está de su parte.
<b> is the only outsider with a seat at the meetings of <a_l>. || <b> es la única persona de fuera con asiento en las reuniones <a_de>.
<a> mends <b>'s tools without charge, and <b> praises the work at every door. || <a> arregla las herramientas de <b> sin cobrar, y <b> elogia ese trabajo en todas las puertas.
<b> was married in the hall of <a_l> and defends the place whenever it is slighted. || <b> se casó en la sede <a_de> y defiende ese lugar cada vez que lo desprecian.
<b> tends the sick among the members of <a_l>, and <a> keeps [his|her] larder full in return. || <b> cuida de los miembros enfermos <a_de>, y <a> le mantiene llena la despensa a cambio.
<a> backed <b> in a dispute over a boundary stone, and the stone stands where <b> said. || <a> respaldó a <b> en una disputa por un mojón, y el mojón sigue donde dijo <b>.
<b> gave <a_l> its first meeting room, and <a> has not forgotten. || <b> cedió <a_a> su primera sala de reuniones, y <a> no lo ha olvidado.
<b> grew up in a household of <a_l> and calls its members cousins. || <b> se crió en una casa <a_de> y llama primos a sus miembros.
<a> sends <b> the first of everything it makes, and <b> pays in good word. || <a> envía a <b> lo primero de todo lo que produce, y <b> lo paga con buena fama.
<b> warned <a_l> of an inspection an hour before it came, and everything was found in order. || <b> avisó <a_a> de una inspección una hora antes de que llegara, y todo se encontró en orden.
<a> kept watch over <b>'s house all through the winter that <b> was away. || <a> vigiló la casa de <b> durante todo el invierno que <b> pasó fuera.
<b> carved the sign of <a_l> that hangs over its door. || <b> talló el rótulo <a_de> que cuelga sobre su puerta.
<a> keeps a seat of honour for <b> at its yearly feast, and nobody else is allowed to take it. || <a> reserva a <b> un asiento de honor en su fiesta anual, y nadie más puede ocuparlo.
<b> was among the first to join <a_l> and is still first to arrive at its meetings. || <b> fue de las primeras personas en unirse <a_a> y sigue siendo [el primero|la primera] en llegar a sus reuniones.
<b> pleads with the guard for the members of <a_l> whenever they are held. || <b> intercede ante la guardia por los miembros <a_de> cada vez que los detienen.
<a> shares its stores with <b> in lean weeks, and <b> tells it what is heard on the roads. || <a> comparte sus provisiones con <b> en las semanas flacas, y <b> le cuenta lo que se oye por los caminos.
<b> carried the records of <a_l> out of a burning hall, and its members call [him|her] a friend of the house. || <b> sacó de un salón en llamas los registros <a_de>, y sus miembros [lo|la] llaman [amigo|amiga] de la casa.
<a> gave work to <b>'s family when the harvest failed. || <a> dio trabajo a la familia de <b> cuando fracasó la cosecha.
<b> cooks for every gathering of <a_l> and will take nothing but thanks. || <b> cocina en todas las reuniones <a_de> y no acepta más paga que el agradecimiento.
<a> defends <b> against slander wherever its members drink. || <a> defiende a <b> de las habladurías allí donde beben sus miembros.
<b>'s family sheltered the founders of <a_l> in their first winter. || La familia de <b> dio cobijo a los fundadores <a_de> en su primer invierno.
<b> keeps the keys of the storehouse of <a_l>. || <b> guarda las llaves del almacén <a_de>.
<a> pays a teacher for the children of <b>'s street, and <b> sends it volunteers whenever it asks. || <a> paga a un maestro para los niños de la calle de <b>, y <b> le manda voluntarios cuando los pide.
<b> brought a dispute to <a_l> to settle and kept to its verdict although it went against [his|her] own interest. || <b> llevó una disputa ante <a> para que la resolviera y acató el fallo aunque iba en contra de su propio interés.
<a> has named <b> a member of honour, with a sash and no dues. || <a> ha nombrado a <b> miembro de honor, con banda y sin cuotas.
<b> lights the festival lamp of <a_l> each year, an honour given to few. || <b> enciende cada año la lámpara de fiesta <a_de>, un honor que se concede a pocos.
<a> paid the fine when <b> was caught in the street after curfew carrying its messages. || <a> pagó la multa cuando sorprendieron a <b> en la calle pasado el toque de queda llevando sus mensajes.
<b> knows every member of <a_l> by name and greets each one in the street. || <b> conoce por su nombre a cada miembro <a_de> y saluda a cada cual por la calle.
[debt pp]
<a> owes <b> the price of a cow that died while <a> had it in keeping. || <a> debe a <b> el precio de una vaca que murió cuando <a> la tenía a su cargo.
<a> borrowed the cost of a wedding feast from <b> and pays it back a coin at a time. || <a> pidió prestado a <b> el coste de un banquete de bodas y lo devuelve moneda a moneda.
<b> paid the fine that kept <a> out of the stocks, and <a> is working it off by the week. || <b> pagó la multa que libró a <a> del cepo, y <a> la va saldando semana a semana.
<a> promised <b> the first lamb of every spring for three years, and the third spring is coming. || <a> prometió a <b> el primer cordero de cada primavera durante tres años, y la tercera primavera está al caer.
<a> broke <b>'s plough and promised to replace it, but has not yet done so. || <a> rompió el arado de <b> y prometió reponerlo, pero aún no lo ha hecho.
<a> owes <b> a season of labour for the seed grain that kept {his|her} family fed. || <a> debe a <b> una temporada de trabajo a cambio del grano de siembra que alimentó a su familia.
<b> paid the damages of a tavern brawl that <a> started, and keeps the receipt. || <b> pagó los destrozos de una pelea de taberna que empezó <a>, y conserva el recibo.
<a> owes <b> a cartload of firewood from the winter when {his|her} own ran out. || <a> debe a <b> un carro de leña de aquel invierno en que se le acabó la suya.
<a> borrowed a ring from <b> for a wedding and never returned it. || <a> pidió prestado a <b> un anillo para una boda y nunca lo devolvió.
<a> still owes <b> the wages for a roof that <b> raised in a single week. || <a> aún debe a <b> el jornal de un tejado que <b> levantó en una semana.
<a> bought <b>'s share of a bakery on credit, and the instalments fall due with every full moon. || <a> compró a crédito la parte de <b> en una panadería, y los plazos vencen con cada luna llena.
<b> cared for the mother of <a> through the final winter of that life, and <a> says no payment could be enough. || <b> cuidó a la madre de <a> durante su último invierno, y <a> dice que ningún pago bastaría.
<a> promised <b> a share of whatever the old farm fetched, and <b> is still waiting for it. || <a> prometió a <b> una parte de lo que diera la venta de la vieja granja, y <b> sigue esperándola.
<a> owes <b> a day's work for every day that <b> covered a post during an illness. || <a> debe a <b> un día de trabajo por cada día que <b> cubrió un puesto durante una enfermedad.
<b> redeemed an heirloom that <a> had pawned, and keeps it on a shelf until <a> pays. || <b> redimió una reliquia que <a> había empeñado, y la guarda en un estante hasta que <a> pague.
<a> owes <b> three bushels of barley, kept on a notched stick of which each holds half. || <a> debe a <b> tres fanegas de cebada, anotadas en una vara con muescas de la que cada cual guarda una mitad.
<b> paid for the cart that brought the family of <a> here, and the sum is still unsettled. || <b> pagó el carro que trajo hasta aquí a la familia de <a>, y la suma sigue sin saldarse.
<b> paid off the creditors of <a>, who now owes the money to <b> alone. || <b> pagó a los acreedores de <a>, que ahora solo debe dinero a <b>.
The herd of <a> trampled <b>'s crop, and <a> agreed to pay in labour. || El ganado de <a> pisoteó el sembrado de <b>, y <a> acordó pagar con trabajo.
<b> spoke for <a> in court, and <a> promised a favour in return, to be chosen by <b> at will. || <b> declaró a favor de <a> ante el tribunal, y <a> prometió un favor a cambio, que <b> escogerá cuando quiera.
<a> owes <b> for the labour of rebuilding a garden wall that the cart of <a> knocked down. || <a> debe a <b> el trabajo de reconstruir un muro de huerto que derribó el carro de <a>.
<b> taught <a> a trade for a fee that falls due when <a> opens a workshop of {his|her} own. || <b> enseñó un oficio a <a> a cambio de una cuota que vencerá cuando <a> abra un taller propio.
<a> lost <b>'s deposit when a deal collapsed and has not yet paid it back. || <a> perdió el anticipo de <b> cuando se hundió un trato, y todavía no se lo ha devuelto.
<a> borrowed <b>'s best coat for a hearing and returned it scorched, and a new one is still owed. || <a> pidió prestado a <b> su mejor abrigo para una vista y lo devolvió chamuscado, y queda por pagar uno nuevo.
<b> paid the bonesetter who mended the leg of <a>, and the bill is still open. || <b> pagó al curandero que compuso la pierna de <a>, y la cuenta sigue abierta.
<a> sold a field that was half <b>'s and owes <b> the difference. || <a> vendió un campo que era a medias de <b> y le debe la parte que le correspondía.
<a> pays <b> a loaf a week for the use of an oven and is a month behind. || <a> paga a <b> una hogaza a la semana por el uso de un horno, y ya debe un mes de hogazas.
<b> hired a pleader to defend <a>, and <a> has not yet paid the fee. || <b> contrató a un abogado para defender a <a>, y <a> aún no ha pagado los honorarios.
<a> was given a year to repay <b> and is in the thirteenth month. || <a> tenía un año para pagar a <b> y ya va por el mes trece.
<a> sold <b> a cow that turned out to be barren, and owes the price back. || <a> vendió a <b> una vaca que resultó estéril, y debe devolver el precio.
<b> let <a> sleep in the barn for a winter, and <a> promised to repay the lodging in labour. || <b> dejó dormir a <a> en el granero durante un invierno, y <a> prometió pagar el alojamiento con trabajo.
<b> lent <a> a loom for a season and wants back either the loom or the cloth. || <b> prestó un telar a <a> por una temporada y quiere recuperar el telar o la tela.

[debt pf]
<a> owes <b_l> a share of every harvest until a loan is cleared. || <a> debe a <b> una parte de cada cosecha hasta saldar un préstamo.
<a> pledged the profits of {his|her} next three fairs to <b_l> against a loan. || <a> comprometió las ganancias de sus tres próximas ferias a <b> como garantía de un préstamo.
<b> paid the ransom that freed <a> from bandits, and <a> repays it in service. || <b> pagó el rescate que libró a <a> de unos bandidos, y <a> lo devuelve con servicios.
<b> bought <a> new tools after a fire, and <a> repays it out of every job. || <b> compró herramientas nuevas para <a> tras un incendio, y <a> se las va pagando con cada encargo.
<a> owes <b_l> three months' rent on a workshop that <b> owns. || <a> debe a <b> tres meses de alquiler de un taller que pertenece a <b>.
<a> stood surety to <b_l> for a brother who then left, and pays the debt in the brother's place. || <a> avaló ante <b> a un hermano que luego se marchó, y paga la deuda en su lugar.
<b> gave <a> seed grain on credit after a blight, due at the next harvest. || <b> dio a <a> grano de siembra a crédito tras una plaga, que vence en la próxima cosecha.
<b> may call on <a> for one day's work each month until a debt is paid. || <b> puede reclamar a <a> un día de trabajo cada mes hasta que se pague una deuda.
<a> sold {his|her} flock to <b_l> and leases it back, paying a little each season. || <a> vendió su rebaño a <b> y se lo alquila de vuelta, pagando un poco cada temporada.
<a> has run up a slate at shops kept by members of <b_l> that nobody wants to mention. || <a> ha acumulado una cuenta pendiente en tiendas de miembros <b_de> que nadie quiere mencionar.
<b> bought <a> out of the debtors' cells, and the sum binds <a> to <b> until it is repaid. || <b> sacó a <a> del calabozo de deudores pagando la suma, y <a> queda en deuda con <b> hasta que se la devuelva.
<a> promised <b_l> a year of service from {his|her} best apprentice to settle a debt. || <a> prometió a <b> un año de servicio de su mejor aprendiz para saldar una deuda.
<a> borrowed from <b_l> the money to open a shop and has paid back only the interest. || <a> pidió prestado a <b> el dinero para abrir un negocio y solo ha pagado los intereses.
<a> lost a lawsuit and <b> paid the damages, so the sum now stands in the name of <a>. || <a> perdió un pleito y <b> pagó la indemnización, así que la suma está ahora a nombre de <a>.
<a> owes <b_l> the price of a horse that carried {him|her} out of danger. || <a> debe a <b> el precio de un caballo que le sacó de un apuro.
The family of <a> has paid interest to <b_l> for two generations, and nobody remembers the sum borrowed. || La familia de <a> paga intereses a <b> desde hace dos generaciones, y nadie recuerda la suma prestada.
<a> pawned {his|her} best coat to <b_l> and borrows it back for every feast, returning it the next morning. || <a> empeñó su mejor abrigo a <b> y lo recupera en cada fiesta, devolviéndolo a la mañana siguiente.
<a> never paid for three years' use of the storehouse of <b_l>, and the bill has been sent twice. || <a> nunca pagó los tres años que usó el almacén <b_de>, y la factura ya se ha enviado dos veces.
<a> owes <b_l> twelve days of work every year and no longer remembers the loan behind it. || <a> debe a <b> doce jornadas de trabajo cada año y ya no recuerda el préstamo que las originó.
<b> sent a healer who cured <a>, and the fee is still unpaid. || <b> envió a un curandero que sanó a <a>, y la tarifa sigue sin pagarse.
<a> agreed to serve at every feast of <b_l> for a year to clear a debt. || <a> acordó servir en todas las fiestas <b_de> durante un año para saldar una deuda.
<a> cannot leave until a debt to <b_l> is settled. || <a> no puede marcharse hasta saldar una deuda con <b>.
<a> inherited from {his|her} father a debt to <b_l> whose size nobody will tell {him|her}. || <a> heredó de su padre una deuda con <b> cuya cuantía nadie quiere decirle.
<a> owes <b_l> a barrel of ale each midsummer for a feast ruined long ago. || <a> debe a <b> un barril de cerveza cada solsticio de verano por una fiesta que arruinó hace mucho.
<a> took a loan from <b_l> on the promise to speak well of that group in public. || <a> aceptó un préstamo de <b> a cambio de hablar bien de ese grupo en público.
<b> entrusted <a> with a cartload of goods that never came back, and the loss was put on the account of <a>. || <b> confió a <a> un carro de mercancías que no volvió, y la pérdida se anotó en la cuenta de <a>.
<b> paid for rebuilding the barn of <a> after a fire, and <a> signed a note for the sum. || <b> pagó la reconstrucción del granero de <a> tras un incendio, y <a> firmó un pagaré por la suma.
<a> owes <b_l> forty silver pieces and a promise to attend its next meeting. || <a> debe a <b> cuarenta monedas de plata y la promesa de asistir a su próxima reunión.
<b> let land to <a> at a rent that rises every year. || <b> arrendó una tierra a <a> con una renta que sube cada año.
<a> must repay <b_l> what it spent on {his|her} apprenticeship, one coin in ten. || <a> debe devolver a <b> lo que se gastó en su aprendizaje, una moneda de cada diez.
<a> sold a harvest to <b_l> before it ripened, and the weather has made it hard to deliver. || <a> vendió a <b> una cosecha antes de que madurara, y el tiempo no ha ayudado a entregarla.
<a> was fined by the court, <b> lent the sum, and the collectors now call on <a> each month. || El tribunal multó a <a>, <b> prestó la suma, y los cobradores visitan ahora a <a> cada mes.

[debt ff]
<a> rents its meeting hall from <b> and is two quarters behind. || <a> alquila su sede a <b> y lleva dos trimestres de retraso.
<a> owes <b_l> the grain of a bad harvest, to be repaid in kind. || <a> adeuda a <b> el grano de una mala cosecha, que debe pagarse en especie.
<b> paid the fine that would have broken <a_l> up, and holds its charter as surety. || <b> pagó la multa que habría disuelto a <a>, y guarda su carta como garantía.
<a> bought the right to use the sign of <b_l> and pays for it each year. || <a> compró el derecho a usar el emblema <b_de> y lo paga cada año.
<a> still owes <b_l> the cost of a feast it held and could not pay for. || <a> aún debe a <b> el coste de un banquete que dio sin poder pagarlo.
<a> lost a lawsuit to <b_l> and pays the damages in yearly portions. || <a> perdió un pleito contra <b> y paga la indemnización en plazos anuales.
<a> borrowed three of the best members of <b_l> for a season and has not paid their wages. || <a> tomó prestados a tres de los mejores miembros <b_de> durante una temporada y no ha pagado sus jornales.
<a> pays <b_l> a yearly tribute of candles that began as a single payment. || <a> paga a <b> un tributo anual de velas que empezó siendo un pago único.
<b> bought the building where <a_l> meets, and <a> pays the rent in instalments. || <b> compró el edificio donde se reúne <a>, y <a> paga el alquiler a plazos.
<a> has not yet paid <b_l> for the tools lent to rebuild after the fire. || <a> aún no ha pagado a <b> las herramientas que le prestó para reconstruir tras el incendio.
<a> signed over the profits of its yearly feast to <b_l> for three years. || <a> cedió a <b> los beneficios de su fiesta anual durante tres años.
<a> was founded with money from <b_l> that has never been repaid in full. || <a> se fundó con dinero de <b> que nunca se ha devuelto del todo.
<a> must send <b_l> a dozen strong hands at each harvest until an old loan is paid. || <a> debe enviar a <b> una docena de brazos fuertes en cada cosecha hasta pagar un viejo préstamo.
<b> paid the costs of the last trial of <a_l>, and the account is still not settled. || <b> pagó las costas del último juicio <a_de>, y la cuenta sigue sin saldarse.
<a> owes <b_l> a cask of lamp oil each season for a favour from long ago. || <a> debe a <b> un barril de aceite para lámparas cada temporada por un viejo favor.
<a> borrowed the banner of <b_l> for a procession, and the cloth was lost. || <a> pidió prestado el estandarte <b_de> para una procesión, y la tela se perdió.
<a> owes <b_l> compensation for a stall that its members wrecked at a fair. || <a> debe una compensación a <b> por un puesto que sus miembros destrozaron en una feria.
<a> offered <b_l> a vote at its council as the price of a loan, and the vote has never been counted. || <a> ofreció a <b> voto en su consejo como precio de un préstamo, y ese voto nunca se ha contado.
<a> has paid <b_l> only half of what was agreed for the use of its well. || <a> ha pagado a <b> solo la mitad de lo acordado por usar su pozo.
<a> owes <b_l> thirty days of labour from each of its members, a debt older than anyone who leads it now. || <a> debe a <b> treinta días de trabajo de cada uno de sus miembros, una deuda más antigua que quienes la dirigen hoy.
<a> sold <b_l> the whole of its year's output and has delivered only half. || <a> vendió a <b> toda su producción de un año y solo ha entregado la mitad.
<a> promised the road would be safe for the carts of <b_l>, and <b> still claims the price of what was lost. || <a> prometió que el camino sería seguro para los carros <b_de>, y <b> aún reclama el precio de lo perdido.
<b> holds the keys of the storeroom of <a_l> against a loan. || <b> guarda las llaves del almacén <a_de> en garantía de un préstamo.
<b> says that the silver given to <a_l> was a loan, and has witnesses to prove it. || <b> sostiene que la plata entregada <a_a> fue un préstamo, y tiene testigos.
<a> hands <b_l> a part of every fee it charges, to repay the loan it was born with. || <a> entrega a <b> una parte de cada cuota que cobra, para devolver el préstamo con que nació.
<a> agreed to send its best cook to every feast of <b_l> until a debt of honour is paid. || <a> acordó enviar a su mejor cocinero a cada banquete <b_de> hasta saldar una deuda de honor.
<a> still owes <b_l> for the timber with which its hall was raised. || <a> aún debe a <b> la madera con que se levantó su sede.
<a> mortgaged its share of the common pasture to <b_l>. || <a> hipotecó a <b> su parte del pasto común.
<a> owes <b_l> the interest on a loan whose original sum was forgiven long ago. || <a> debe a <b> los intereses de un préstamo cuyo capital se perdonó hace mucho.
<a> promised <b_l> a share of any inheritance it receives, and a will has just been read. || <a> prometió a <b> una parte de cualquier herencia que reciba, y acaba de leerse un testamento.
<a> failed to deliver the wax that <b_l> paid for in advance. || <a> no entregó la cera que <b> pagó por adelantado.
<a> must ask <b_l> for leave before spending more than ten silver pieces, until a loan is repaid. || <a> debe pedir permiso a <b> antes de gastar más de diez monedas de plata, hasta devolver un préstamo.

[rivalry pp]
<a> and <b> bid for the same plot of land, and the auction ended in a shouting match. || <a> y <b> pujaron por el mismo solar, y la subasta acabó a gritos.
<a> and <b> keep rival stalls, and each swears that the other waters the wine. || <a> y <b> tienen puestos rivales, y cada cual jura que la otra persona aguó el vino.
<a> was chosen over <b> to lead the feast, and <b> has organised a better one. || Eligieron a <a> antes que a <b> para dirigir la fiesta, y <b> ha organizado otra mejor.
<a> and <b> trained under the same teacher, and each claims to have got more out of it. || <a> y <b> se formaron con el mismo maestro, y cada cual dice haber sacado más provecho.
<a> and <b> ran for the same office, and the count was disputed. || <a> y <b> se presentaron al mismo cargo, y el recuento se discutió.
<a> accuses <b> of moving a boundary stone by a hand's breadth. || <a> acusa a <b> de haber movido un mojón un palmo.
<a> and <b> breed rival lines of hounds, and the pups are never allowed to meet. || <a> y <b> crían líneas rivales de perros, y los cachorros nunca se encuentran.
<a> married the person <b> had been courting, and the two have not spoken since. || <a> se casó con la persona a quien cortejaba <b>, y desde entonces no se hablan.
<a> and <b> compete for the favour of those who rule with gifts that grow larger every year. || <a> y <b> compiten por el favor de quienes mandan con regalos que son mayores cada año.
<a> and <b> sing the same part in the choir, and each thinks the other flat. || <a> y <b> cantan la misma voz en el coro, y cada cual cree que la otra persona desafina.
<a> beat <b> at the yearly games, and <b> demands a rematch every year. || <a> venció a <b> en los juegos anuales, y <b> exige una revancha cada año.
<a> and <b> each claim to have first cleared the old path to the high pasture. || <a> y <b> afirman cada cual haber abierto el viejo sendero hacia el pasto de altura.
<a> and <b> bake for the same feast, and nobody can say whose loaves are better, which is the whole difficulty. || <a> y <b> hornean para la misma fiesta, y nadie sabe decir qué hogazas son mejores, que es justo el problema.
<b> opened a shop selling exactly what <a> sells, three doors down. || <b> abrió un negocio que vende justo lo que vende <a>, tres puertas más allá.
<a> won a lawsuit against <b> over a fence, and <b> put up another. || <a> ganó un pleito contra <b> por una cerca, y <b> levantó otra.
<a> and <b> excel at the same craft, and each says the other copies. || <a> y <b> sobresalen en el mismo oficio, y cada cual dice que la otra persona le copia.
Two different people appointed <a> and <b> to the same post, and neither of the two will yield. || Dos personas distintas nombraron a <a> y a <b> para un mismo puesto, y ninguna de las dos cede.
<a> and <b> have not spoken since an argument over whose turn it was to tend the festival lamp. || <a> y <b> no se dirigen la palabra desde una disputa sobre a quién le tocaba cuidar la lámpara de la fiesta.
<a> has twice outbid <b> for the same fields, and <b> keeps count. || <a> ha superado dos veces la oferta de <b> por los mismos campos, y <b> lleva la cuenta.
<a> and <b> tell different tales of who saved the harvest of the wet year. || <a> y <b> cuentan versiones distintas de quién salvó la cosecha del año lluvioso.
<b> hired away the best apprentice of <a> with a higher wage. || <b> se llevó al mejor aprendiz de <a> con un jornal más alto.
<a> and <b> sit on opposite sides of the hall at every gathering, and nobody dares seat them together. || <a> y <b> se sientan en lados opuestos del salón en cada reunión, y nadie intenta acercar sus sillas.
<a> and <b> inherited the same farm in halves, and neither <a> nor <b> will sell to the other. || <a> y <b> heredaron una misma granja a medias, y ni <a> ni <b> quieren venderle su mitad a la otra parte.
<a> and <b> both claim the same turn on the festival stage, and the programme cannot begin until one gives way. || <a> y <b> reclaman el mismo turno en el escenario de la fiesta, y el programa no puede empezar hasta que una de las dos personas ceda.
<a> and <b> keep orchards on either side of a hedge and compete for the first ripe fruit of the year. || <a> y <b> tienen huertos a ambos lados de un seto y compiten por la primera fruta madura de cada año.
<a> reports <b> to the watch whenever the lantern at <b>'s door is unlit. || <a> avisa a la guardia cada vez que el farol de la puerta de <b> está apagado.
<a> and <b> trade insulting verses at every wedding, to the delight of the guests. || <a> y <b> intercambian versos mordaces en cada boda, para deleite de los invitados.
<a> and <b> each swear that the other's measure is short, and the weigh-master has been called twice. || <a> y <b> juran cada cual que la medida de la otra persona es corta, y se ha llamado dos veces al pesador.
<a> says <b> sold a sick horse to a cousin of <a>, and <b> says the horse was sound. || <a> dice que <b> vendió un caballo enfermo a un primo suyo, y <b> dice que estaba sano.
<a> and <b> stood on opposite sides of a trial, and each believes the verdict was won. || <a> y <b> estuvieron en bandos opuestos de un juicio, y cada cual cree haberlo ganado.
<a> built a second storey that blocks the light of <b>'s window, and <b> answered with a higher fence. || <a> levantó un piso que quita la luz a la ventana de <b>, y <b> ha respondido con una valla más alta.
<a> and <b> compete to be the one the elders consult first. || <a> y <b> compiten por ser a quien los ancianos consultan primero.

[rivalry ff]
<a> and <b> each claim the right to open the feast, and the last two feasts began twice. || <a> y <b> reclaman el derecho a abrir la fiesta, y las dos últimas comenzaron dos veces.
<a> and <b> have stolen each other's best members so often that a few have changed sides twice. || <a> y <b> se han arrebatado a sus mejores miembros tantas veces que algunos han cambiado de bando dos veces.
Whenever <a> hangs a new sign, <b> hangs a larger one beside it. || Cada vez que <a> cuelga un rótulo nuevo, <b> cuelga uno más grande a su lado.
<a> and <b> disagree about how the festival money should be spent and keep separate accounts. || <a> y <b> discrepan sobre cómo gastar el dinero de la fiesta, y llevan cuentas por separado.
<a> and <b> compete at the yearly games, and the losing side has not paid its forfeit in three years. || <a> y <b> compiten en los juegos anuales, y el bando perdedor lleva tres años sin pagar su prenda.
<a> and <b> each hold a charter for the same duty, signed by different hands. || <a> y <b> poseen cartas para el mismo cometido, firmadas por manos distintas.
<a> and <b> both claim the same night of the week for their meetings, and the dispute is years old. || <a> y <b> reclaman la misma noche de la semana para sus reuniones, y la disputa tiene años.
<a> and <b> outbid each other for every skilled hire, and wages have risen because of it. || <a> y <b> se superan en ofertas por cada contratación de importancia, y los salarios han subido por ello.
Members of <a_l> and <b_l> keep to different taverns, and the taverns have learned to charge for the privilege. || Los miembros <a_de> y <b_de> frecuentan tabernas distintas, y las tabernas han aprendido a cobrar por ello.
<a> and <b> each tell newcomers that the other side is nearly bankrupt. || <a> y <b> cuentan a los recién llegados que la otra parte está casi en la ruina.
<a> and <b> argue over which of them gave the first stone to the shrine. || <a> y <b> discuten sobre quién puso la primera piedra del santuario.
<a> and <b> sponsor rival teams in the yearly contest, and the stakes have gone from silver to land. || <a> y <b> patrocinan equipos rivales en el concurso anual, y las apuestas han pasado de la plata a las tierras.
<a> and <b> each fenced a part of the common pasture, and the fences meet at a line nobody agreed on. || <a> y <b> cercaron cada cual una parte del pasto común, y las cercas se encuentran en una línea que nadie acordó.
<a> and <b> hire rival bands for the festival, and the bands have started to quarrel too. || <a> y <b> contratan músicos rivales para la fiesta, y los músicos también han empezado a pelearse.
<a> and <b> both say they are the keepers of the old customs. || <a> y <b> dicen ser quienes guardan las viejas costumbres.
<a> and <b> accuse each other of inflating the number of members. || <a> y <b> se acusan de inflar el número de sus miembros.
<a> and <b> wrote to the same patron, and each asked for the share of the other. || <a> y <b> escribieron al mismo mecenas, y cada cual pidió la parte del rival.
<a> shuts its door to anyone who has eaten at the table of <b_l>. || <a> cierra su puerta a quien haya comido en la mesa <b_de>.
A fight at a fair between members of <a_l> and <b_l> cost two stalls and a cart, and the bill is disputed. || Una pelea en una feria entre miembros <a_de> y <b_de> costó dos puestos y un carro, y la factura se discute.
<a> and <b> were each founded to do what the other now does, or so each says. || <a> y <b> nacieron cada cual para lo que hoy hace su rival, o eso dice cada parte.
<a> and <b> wear the same colour of cloth and quarrel over who wore it first. || <a> y <b> visten el mismo color de tela y discuten quién lo lució primero.
<a> forbids its members to marry anyone from <b_l>, and some have. || <a> prohíbe a sus miembros casarse con gente <b_de>, y algunos lo han hecho.
<a> and <b> compete to make the greatest gift to the temple each year. || <a> y <b> compiten por hacer el mayor donativo al templo cada año.
<b> opened a hall on the street where <a_l> already keeps its own. || <b> abrió una sede en la misma calle donde ya tiene la suya <a>.
<a> and <b> watch each other's doors, each with a lookout of its own. || <a> y <b> vigilan mutuamente su puerta, cada cual con un centinela propio.
<a> and <b> disagree over which of the two groups an old charter was written for. || <a> y <b> discrepan sobre a cuál de los dos grupos iba dirigida una vieja carta.
<a> and <b> undercut each other's prices every spring until one side gives in. || <a> y <b> se rebajan los precios cada primavera hasta que alguna de las partes cede.
<a> and <b> argue over who has the right to ring the bell at dawn. || <a> y <b> discuten por quién tiene derecho a tañer la campana del alba.
<a> and <b> compete to rebuild the same ruined hall, and each says the plan of the other would fall down within a year. || <a> y <b> compiten por reconstruir el mismo edificio en ruinas, y cada cual dice que el plan de la otra parte se vendría abajo en un año.
<a> and <b> fight each harvest over the same seasonal workers. || <a> y <b> se disputan cada cosecha a los mismos jornaleros temporeros.
<a> and <b> were once a single group, split by a vote that was never recounted. || <a> y <b> fueron un solo grupo, partido por una votación que nunca se recontó.
<a> and <b> keep taking an old chair of honour from one hall to the other. || <a> y <b> se llevan una y otra vez de una sede a otra una vieja silla de honor.

[rivalry fp]
<a> and <b> both want the old hall by the square for their own meetings. || <a> y <b> quieren para sí el viejo salón de la plaza.
<a> refused to admit <b>, who now teaches the same craft to other people. || <a> se negó a admitir a <b>, que ahora enseña el mismo oficio a otras personas.
<b> left <a_l> to open a rival workshop two doors down. || <b> dejó a <a> para abrir un taller rival a dos puertas.
<a> has twice put forward a candidate against <b>. || <a> ha presentado dos veces a un candidato contra <b>.
<b> won the favour of the patron whom <a_l> had been courting for years. || <b> se ganó el favor del mecenas al que cortejaba <a> desde hacía años.
<a> publicly dismissed the work of <b>, and <b> has answered with better. || <a> despreció en público el trabajo de <b>, y <b> ha contestado con otro mejor.
<b> refuses to pay the dues that <a_l> says everyone in the trade must pay. || <b> se niega a pagar las cuotas que <a> dice que deben pagar todos los del oficio.
<a> sells below cost whatever <b> sells, and has done so for a year. || <a> vende por debajo del coste lo mismo que vende <b>, y lleva un año haciéndolo.
<b> was a member of <a_l> and took its best customers on leaving. || <b> fue miembro <a_de> y se llevó a sus mejores clientes al marcharse.
<a> and <b> have argued over who should speak first at the yearly assembly. || <a> y <b> han discutido sobre quién debe hablar primero en la asamblea anual.
<a> and <b> have both applied to hold the keys of the same storehouse. || <a> y <b> han pedido las llaves del mismo almacén.
The council chose <b> over the candidate of <a_l>. || El consejo eligió a <b> frente al candidato <a_de>.
<b> reported a short measure at a stall of <a_l>, and the fine split its members. || <b> denunció una medida corta en un puesto <a_de>, y la multa dividió a sus miembros.
<a> and <b> both claim to speak for the poorer streets. || <a> y <b> dicen hablar en nombre de las calles más pobres.
<a> has outbid <b> for the best stall at three fairs running. || <a> ha superado la oferta de <b> por el mejor puesto en tres ferias seguidas.
<b> sits on the court that fined <a_l> last year. || <b> forma parte del tribunal que multó <a_a> el año pasado.
<a> and <b> keep rival lists of who is owed what. || <a> y <b> llevan listas rivales de quién debe qué a quién.
<b> keeps a school that draws pupils from the families of <a_l>. || <b> lleva una escuela que atrae a hijos de familias <a_de>.
<a> says the festival is its own, and <b> has been running it for ten years. || <a> dice que la fiesta es suya, y <b> lleva diez años organizándola.
<b> won a lawsuit that cost <a_l> a quarter of its land. || <b> ganó un pleito que costó <a_a> la cuarta parte de sus tierras.
<a> let it be known that no member would be seen with <b>. || <a> hizo saber que ninguno de sus miembros se dejaría ver con <b>.
<b> built a bigger house than the one <a_l> keeps as its hall. || <b> levantó una casa más grande que la sede <a_de>.
<a> asked the court to remove <b> from the post, and the court refused. || <a> pidió al tribunal que apartara a <b> de su cargo, y el tribunal se negó.
<b> beat <a_l> at its own yearly contest, and the loss is still remembered. || <b> venció a <a> en su propio concurso anual, y la derrota aún se recuerda.
<a> and <b> run each other down in the same taverns, on alternate nights. || <a> y <b> se desprestigian mutuamente en las mismas tabernas, en noches alternas.
<a> blocked the petition of <b> to the council twice. || <a> bloqueó dos veces la petición de <b> ante el consejo.
<b> trained with <a_l> and then said in public what the training was worth. || <b> se formó con <a> y luego dijo en público lo que valía esa formación.
<a> asked its members to buy nothing from <b>, and some still do by night. || <a> pidió a sus miembros que no compren nada a <b>, y algunos aun así compran de noche.
<b> accepted an office that <a_l> had held for three generations. || <b> aceptó un cargo que <a> ocupaba desde hacía tres generaciones.
<a> and <b> each paid for a different bell for the same tower. || <a> y <b> han pagado campanas distintas para la misma torre.
<b> told the council that <a_l> charges too much for what it does. || <b> dijo al consejo que <a> cobra demasiado por lo que hace.
<a> and <b> each claim the same bequest, left for the good of the place. || <a> y <b> reclaman el mismo legado, dejado «para el bien del lugar».
[love pp]
<a> and <b> walk to the shrine on every seventh day, though they pray to different gods. || <a> y <b> caminan hasta el santuario cada séptimo día, aunque rezan a dioses distintos.
<a> carves a small gift for <b> every midwinter. || <a> talla un pequeño regalo para <b> cada pleno invierno.
There were wedding promises for <a> and for <b> with other people, and both were broken. || Había promesas de boda para <a> y para <b> con otras personas, y las dos se rompieron.
<a> knows the sound of <b>'s step and looks up before the door opens. || <a> reconoce los pasos de <b> y alza la vista antes de que se abra la puerta.
<b> went away for a year to learn a craft, and <a> kept a candle in the window every night. || <b> se marchó un año lejos a aprender un oficio, y <a> mantuvo una vela en la ventana cada noche.
<a> and <b> have promised each other a wedding, and it waits only on the harvest. || <a> y <b> se han dado palabra de matrimonio, y la boda solo espera a la cosecha.
<a> and <b> share a bench at the back of the temple and a silence that nobody interrupts. || <a> y <b> comparten un banco al fondo del templo y un silencio que nadie interrumpe.
<a> and <b> keep a pressed flower from the day they met. || <a> y <b> guardan una flor prensada del día en que se conocieron.
<b> taught <a> to dance at a harvest feast, and neither <a> nor <b> has danced with anyone else since. || <b> enseñó a bailar a <a> en una fiesta de la cosecha, y desde entonces ni <a> ni <b> bailan con nadie más.
<a> and <b> grew up in neighbouring houses and know each other's laugh from three streets away. || <a> y <b> se criaron en casas contiguas y se reconocen la risa desde tres calles de distancia.
<a> brings <b> soup on every cold evening, and <b> returns the empty pot with a small gift inside. || <a> lleva sopa a <b> cada tarde fría, y <b> devuelve la olla vacía con un pequeño regalo dentro.
<a> and <b> exchanged rings beside the festival fire. || <a> y <b> intercambiaron anillos junto a la hoguera de la fiesta.
<a> and <b> turn up at every christening just to stand side by side. || <a> y <b> acuden a todos los bautizos solo para estar lado a lado.
<a> keeps <b>'s lamp full of oil all winter without being asked. || <a> mantiene llena de aceite la lámpara de <b> todo el invierno sin que nadie se lo pida.
<a> and <b> each wear half of a broken coin on a cord. || <a> y <b> llevan cada cual una mitad de una moneda partida, colgada de un cordón.
<b> walked all night through a storm to be at the side of <a> when the news came. || <b> caminó toda la noche bajo una tormenta para estar junto a <a> cuando llegó la noticia.
<a> and <b> have parted twice, and both times were back in each other's company within the week. || <a> y <b> se separaron dos veces, y las dos veces volvieron a verse en menos de una semana.
<a> has learned by heart the songs that <b> hums while working. || <a> se sabe de memoria las canciones que <b> tararea mientras trabaja.
Whenever <b> goes to a far fair, <a> waits at the bend of the road at dusk. || Siempre que <b> va a una feria lejana, <a> espera al anochecer en la curva del camino.
<a> and <b> are fond of each other, and the whole street has known it for a year. || <a> y <b> se quieren, y toda la calle lo sabe desde hace un año.
<a> and <b> argue about nothing, loudly, and are never so content as while they do. || <a> y <b> discuten por nada, a voces, y nunca están más a gusto que mientras lo hacen.
<a> and <b> planted two trees on the day they met, and the branches now meet over the fence. || <a> y <b> plantaron dos árboles el día en que se conocieron, y las ramas ya se juntan sobre la cerca.
<a> asked <b>'s family for [his|her] hand and was refused, and asks again every year. || <a> pidió la mano de <b> a su familia y se la negaron, y vuelve a pedirla cada año.
<b> sewed a ribbon of luck into the hem of <a>'s coat, and <a> will wear no other. || <b> cosió una cinta de buena suerte en el dobladillo del abrigo de <a>, y <a> no se pone otro.
<a> and <b> met when each reached for the last loaf on a stall, and nobody took it. || <a> y <b> se conocieron cuando cada cual alargó la mano hacia la última hogaza de un puesto, y nadie la cogió.
<a> and <b> have a signal in the window: a lit lamp means come. || <a> y <b> tienen una señal en la ventana: una lámpara encendida significa «ven».
<a> and <b> played in the same street as children and still call each other by the pet names of then. || <a> y <b> jugaron de niños en la misma calle, y todavía se llaman por los motes de entonces.
<a> carries <b>'s heavy baskets home from the stalls and says it is nothing. || <a> lleva a casa las pesadas cestas de <b> desde los puestos y dice que no es nada.
<a> and <b> lost their way on the hill one autumn evening, and those lost hours were the best of the year. || <a> y <b> se perdieron una tarde de otoño en el monte, y aquellas horas perdidas fueron las mejores del año.
<a> and <b> sit on the same side at every wedding, so that nobody can say they sat apart. || <a> y <b> se sientan en el mismo lado en todas las bodas, para que nadie pueda decir que se sentaron lejos.
<a> and <b> hold hands under the table at every council supper. || <a> y <b> se cogen de la mano bajo la mesa en cada cena del consejo.
<a> and <b> have sworn to rest in the same plot. || <a> y <b> han jurado descansar en la misma sepultura.

[blackmail pp]
<a> saw <b> cheat at dice in a game that mattered, and keeps quiet only while <b> pays. || <a> vio a <b> hacer trampa a los dados en una partida importante, y calla solo mientras <b> pague.
<a> holds a note of debt signed by <b>'s late father, and threatens to call it in. || <a> guarda un pagaré firmado por el difunto padre de <b>, y amenaza con cobrarlo.
<a> knows that <b> forged a signature on a will, and mentions it whenever it is useful. || <a> sabe que <b> falsificó una firma en un testamento, y lo recuerda siempre que le conviene.
<a> kept the receipt that proves <b> paid a witness to lie. || <a> conserva el recibo que prueba que <b> pagó a un testigo para que mintiera.
<a> knows where <b> was on the night of the fire, and with whom. || <a> sabe dónde estaba <b> la noche del incendio, y con quién.
<a> found the plan <b> drew up to leave with the common fund, and sells silence by the month. || <a> encontró el plan que <b> trazó para marcharse con el fondo común, y vende su silencio por meses.
<a> holds proof that <b>'s claim to [his|her] land is false. || <a> tiene pruebas de que la reclamación de <b> sobre sus tierras es falsa.
<a> saw <b> push a man down the stairs of an inn, and the man has limped ever since. || <a> vio a <b> empujar a un hombre por la escalera de una posada, y el hombre cojea desde entonces.
<a> keeps a letter from <b> promising a verdict in return for a payment. || <a> guarda una carta de <b> en que promete una sentencia a cambio de un pago.
<a> knows that the weights of <b> weigh less than the stamp says. || <a> sabe que las pesas de <b> pesan menos de lo que marca el sello.
<a> found out that <b> sold a stolen horse, and has not reported [him|her]. || <a> descubrió que <b> vendió un caballo robado, y no [lo|la] ha denunciado.
<a> has the second key to <b>'s strongbox and knows what lies inside. || <a> tiene la segunda llave del cofre de <b> y sabe lo que hay dentro.
<a> overheard <b> promise the same field to two buyers. || <a> oyó a <b> prometer el mismo campo a dos compradores.
<a> knows that <b> was not at the vigil that [he|she] claims to have kept. || <a> sabe que <b> no estuvo en la vigilia que dice haber guardado.
<a> has a witness who saw <b> burn a neighbour's hayrick. || <a> tiene un testigo que vio a <b> quemar el pajar de un vecino.
<a> knows that <b> never finished the apprenticeship that [he|she] says [he|she] served. || <a> sabe que <b> nunca terminó el aprendizaje que dice haber cumplido.
<a> has the diary of <b>'s late spouse, which names things best left unnamed. || <a> tiene el diario del cónyuge difunto de <b>, donde constan cosas que es mejor no nombrar.
<a> knows what <b> said of those who rule at a supper heavy with wine. || <a> sabe lo que <b> dijo de quienes mandan en una cena regada de vino.
<a> knows that <b> took money from both sides of a lawsuit. || <a> sabe que <b> cobró de ambas partes en un pleito.
<a> holds a bill signed by <b> for a purchase that [he|she] hid from [his|her] family. || <a> posee una factura firmada por <b> por una compra que ocultó a su familia.
<a> saw <b> hand a purse to the clerk of the tax collector, and the tax on <b>'s goods fell that year. || <a> vio a <b> entregar una bolsa al escribiente del recaudador, y ese año bajaron los impuestos de <b>.
<a> knows that the grain <b> gives to the poor each winter was taken from a tithe barn. || <a> sabe que el grano que <b> reparte entre los pobres cada invierno salió de un granero del diezmo.
<a> keeps the ledger page that shows <b> was paid by a rival. || <a> guarda la página de cuentas que muestra que a <b> le pagaba un rival.
<a> knows that <b> swore falsely before the court about a boundary. || <a> sabe que <b> juró en falso ante el tribunal sobre un lindero.
<a> knows that <b> left a debtor in a cell for a debt that was already paid. || <a> sabe que <b> dejó a un deudor en el calabozo por una deuda que ya estaba pagada.
<a> saw <b> meet an enemy's envoy in a barn at night. || <a> vio a <b> reunirse de noche en un granero con el enviado de un enemigo.
<a> knows that the tree of ancestors <b> boasts of was forged. || <a> sabe que el árbol de antepasados del que presume <b> está falsificado.
<a> keeps a confession that <b> wrote during a fever, and uses it when it is needed. || <a> guarda una confesión que <b> escribió durante unas fiebres, y la usa cuando hace falta.
<a> was paid to keep quiet about a collapse caused by the shoddy work of <b>, and is still being paid. || <a> cobró por callar sobre un derrumbe causado por la mala obra de <b>, y sigue cobrando.
<a> carries a note in the hand of <b> that begs a loan from a rival. || <a> lleva encima una nota de puño y letra de <b> en que pide un préstamo a un rival.
<a> knows that the goods <b> reported lost in the fire sit in a barn that nobody visits. || <a> sabe que las mercancías que <b> declaró perdidas en el incendio están en un granero que nadie visita.
<a> overheard <b> rehearsing the story that [he|she] later told the magistrate. || <a> oyó a <b> ensayar la historia que luego contó al magistrado.

[blackmail fp]
<a> holds a record that <b> took a bribe, and shows it whenever <b> resists. || <a> guarda un registro de que <b> aceptó un soborno, y lo muestra cuando <b> se resiste.
<a> paid the fine that cleared the name of <b> and has kept the receipt as a lever. || <a> pagó la multa que limpió el nombre de <b> y conserva el recibo como palanca.
<a> found where <b> hides [his|her] savings from the tax collector, and makes use of it. || <a> descubrió dónde oculta <b> sus ahorros al recaudador, y se vale de ello.
<a> holds a letter showing that the first success of <b> was bought. || <a> guarda una carta que muestra que el primer éxito de <b> fue comprado.
<a> knows that <b> slipped away from a duty on a day that mattered. || <a> sabe que <b> faltó a su deber el día en que más importaba.
<a> keeps a sworn statement from a witness who saw <b> at the scene of a theft. || <a> conserva la declaración jurada de un testigo que vio a <b> en el lugar de un robo.
<a> has extended credit to <b> until <b> can refuse it nothing. || <a> ha ido dando crédito a <b> hasta que <b> ya no puede negarle nada.
<a> knows that the family of <b> changed its name long ago to hide a crime. || <a> sabe que la familia de <b> cambió de apellido hace mucho para ocultar un delito.
<a> keeps the oath-roll on which <b> swore loyalty to another group. || <a> guarda el rollo de juramentos donde <b> prestó lealtad a otro grupo.
<a> has a drawing of the forged seal that <b> used. || <a> tiene el dibujo del sello falso que usó <b>.
<a> could reveal that <b> still sees a person [he|she] was forbidden to meet. || <a> podría revelar que <b> sigue viendo a una persona con quien tenía prohibido encontrarse.
<a> knows that <b> mixes chaff into the flour sold to the poor. || <a> sabe que <b> mezcla paja en la harina que vende a los pobres.
<a> watched <b> sell a part of the common land that was not [his|her] to sell. || <a> vio cómo <b> vendía una parte del terreno común que no le pertenecía.
<a> has proof that <b> pocketed a donation meant for the shrine. || <a> tiene pruebas de que <b> se quedó con un donativo destinado al santuario.
<a> learned from a former servant of <b> what lies buried under the cellar floor. || <a> supo por un antiguo criado de <b> qué hay enterrado bajo el suelo de su bodega.
<a> had copies made of the letters that <b> thought [he|she] had burned. || <a> hizo copias de las cartas que <b> creía haber quemado.
<a> can show that the fortune of <b> began with a stolen cart. || <a> puede demostrar que la fortuna de <b> empezó con un carro robado.
<a> has noted every time <b> bent the law at a hearing. || <a> ha anotado cada vez que <b> torció la ley en una vista.
<a> knows that <b> abandoned a post in the midst of a fire to save [his|her] own things. || <a> sabe que <b> abandonó su puesto en pleno incendio para salvar sus cosas.
<a> keeps the ring that <b> pawned to pay a gambling debt. || <a> guarda el anillo que <b> empeñó para pagar una deuda de juego.
<a> sold <b> a favour long ago, and the price is renewed every year. || <a> vendió un favor a <b> hace tiempo, y el precio se renueva cada año.
<a> knows that <b> is not the heir [he|she] claims to be. || <a> sabe que <b> no es [el heredero|la heredera] que dice ser.
<a> can prove that <b> wrote the song that mocked those who rule. || <a> puede probar que fue <b> quien escribió la canción que se burlaba de quienes mandan.
<a> has a record of the night <b> left a prisoner's cell unlocked. || <a> tiene constancia de la noche en que <b> dejó abierta la celda de un preso.
<a> knows whom <b> met on the road to arrange the sale of stolen goods. || <a> sabe con quién se vio <b> en el camino para arreglar la venta de unas mercancías robadas.
<a> holds a bond signed by <b> that gives away [his|her] house if the signer is ever caught lying. || <a> posee un contrato firmado por <b> que cede su casa si le sorprenden mintiendo.
<a> hid <b> for a week after a brawl that got out of hand, and has never let [him|her] forget it. || <a> ocultó a <b> una semana tras una pelea que se les fue de las manos, y nunca le ha dejado olvidarlo.
<a> knows that <b> once gave the watch the names of neighbours. || <a> sabe que <b> dio a la guardia los nombres de unos vecinos.
<a> knows the truth about the harvest accounts that <b> presented. || <a> conoce la verdad sobre las cuentas de la última cosecha que presentó <b>.
<a> keeps the name of <b> off a list of those who dodged the levy, for a price. || <a> mantiene el nombre de <b> fuera de la lista de quienes eludieron la leva, a cambio de un precio.
<a> keeps the cloak that <b> left behind at the scene of a fire. || <a> guarda la capa que <b> dejó atrás en el lugar de un incendio.
<a> pays for the silence of a witness who could ruin <b>. || <a> paga el silencio de un testigo que podría arruinar a <b>.

[loyalty pf]
<b> sheltered the family of <a> through a hard winter, and <a> speaks of <b> as family. || <b> dio cobijo a la familia de <a> durante un invierno duro, y <a> habla de <b> como de su propia familia.
<a> was raised in a house of <b_l> after being orphaned. || <a> se crió en una casa <b_de> tras quedarse sin padres.
<a> wears the badge of <b_l> under {his|her} coat even where it is not welcome. || <a> lleva bajo el abrigo la insignia <b_de> incluso donde no es bien recibida.
<a> has refused two better-paid posts to stay with <b_l>. || <a> rechazó dos puestos mejor pagados para seguir con <b>.
<a> has taught {his|her} children the songs of <b_l>. || <a> ha enseñado a sus hijos las canciones <b_de>.
<b> taught <a> a trade, and <a> repays it by training those who come after. || <b> enseñó un oficio a <a>, y <a> lo devuelve formando a quienes vienen detrás.
<a> pays the dues of <b_l> out of {his|her} own pocket when funds run short. || <a> paga de su bolsillo las cuotas <b_de> cuando falta dinero.
<a> spent a week in the cells rather than say where a member of <b_l> was. || <a> pasó una semana en el calabozo antes que decir dónde estaba un miembro <b_de>.
<a> has marched in every procession of <b_l> and has missed no feast. || <a> ha desfilado en cada procesión <b_de> y no ha faltado a ninguna fiesta.
<a> was healed by a member of <b_l> when nobody else would come near, and remembers who it was. || Un miembro <b_de> curó a <a> cuando nadie más quiso acercarse, y <a> recuerda quién fue.
<a> goes to every gathering of <b_l> though it costs {him|her} a day's pay. || <a> asiste a cada reunión <b_de> aunque le cueste un día de jornal.
<a> signed the founding roll of <b_l> and has kept its rules since. || <a> firmó el acta de fundación <b_de> y desde entonces cumple sus normas.
<a> defends <b_l> in every argument at {his|her} own table. || <a> defiende a <b> en cada discusión de su propia mesa.
<a> named {his|her} first child after a founder of <b_l>. || <a> puso a su primer hijo el nombre de un fundador <b_de>.
<a> hid a wounded member of <b_l> in {his|her} cellar for a month. || <a> escondió en su sótano a un miembro herido <b_de> durante un mes.
<a> gives <b_l> a tenth of everything {he|she} earns, though nobody asked. || <a> entrega a <b> la décima parte de lo que gana, aunque nadie se lo pidió.
<a> defended the name of <b_l> with {his|her} fists when it was insulted. || <a> defendió a puñetazos el nombre <b_de> cuando lo insultaron.
<a> was among the founders of <b_l> and remembers its first meeting in a barn. || <a> fue de quienes fundaron <b_l> y recuerda su primera reunión en un granero.
<a> works for <b_l> at half the pay {he|she} could get elsewhere. || <a> trabaja para <b> por la mitad de lo que podría ganar en otra parte.
<a> keeps the oath {he|she} swore to <b_l> on a night of lamps, though it was never written down. || <a> cumple el juramento que hizo a <b> en una noche de lámparas, aunque nunca se puso por escrito.
<a> took the blame for a mistake of <b_l> and said nothing. || <a> cargó con la culpa de un error <b_de> y no dijo nada.
<a> walks a day's journey each month to attend the meetings of <b_l>. || <a> recorre cada mes un día de camino para asistir a las reuniones <b_de>.
<b> gave <a> {his|her} first customers, and <a> sends every newcomer back to <b>. || <b> dio a <a> sus primeros clientes, y <a> le devuelve a cada recién llegado.
<a> refused a bribe to leave <b_l> and warned its leaders at once. || <a> rechazó un soborno para abandonar a <b> y avisó enseguida a sus dirigentes.
<a> keeps the accounts of <b_l> without charge. || <a> lleva las cuentas <b_de> sin cobrar.
<a> has sat at the same table as the members of <b_l> since {his|her} youth. || <a> come en la misma mesa que los miembros <b_de> desde su juventud.
<a> dresses in the colours of <b_l> on feast days. || <a> viste los colores <b_de> en los días de fiesta.
<a> mends the banners of <b_l> every spring. || <a> remienda cada primavera los estandartes <b_de>.
<a> lent {his|her} barn to <b_l> for all its meetings in a bad year. || <a> prestó su granero a <b> para todas sus reuniones de un año malo.
<a> swore at {his|her} father's grave never to work against <b_l>. || <a> juró ante la tumba de su padre no obrar nunca contra <b>.
<a> was the first to join <b_l> after the quarrel that founded it, when it had no friends. || <a> fue la primera persona en unirse <b_a> tras la disputa fundacional, cuando no tenía amigos.
<a> pays for a candle every year for the founders of <b_l>. || <a> paga cada año una vela por los fundadores <b_de>.

[loyalty pp]
<b> hired <a> on the day {he|she} arrived, and <a> has never looked for work elsewhere. || <b> contrató a <a> el día en que llegó, y <a> nunca ha buscado trabajo en otra parte.
<a> was married in <b>'s house, and counts <b>'s family as {his|her} own. || <a> se casó en casa de <b> y cuenta a la familia de <b> como la suya.
<a> carries the errands of <b> to anyone at any hour. || <a> lleva los recados de <b> a cualquier persona y a cualquier hora.
<a> followed <b> here from a faraway place, leaving a home behind. || <a> siguió a <b> hasta aquí desde un lugar lejano, dejando atrás su casa.
<b> taught <a> {his|her} craft, and <a> still calls <b> teacher. || <b> enseñó su oficio a <a>, y <a> todavía llama [maestro|maestra] a <b>.
<a> sided with <b> in a vote that cost {him|her} friends. || <a> se puso de parte de <b> en una votación que le costó amistades.
<a> ran <b>'s business for a season while <b> was away, and brought back every coin. || <a> llevó el negocio de <b> durante una temporada de ausencia, y devolvió hasta la última moneda.
<b> spoke at the burial of <a>'s father, and <a> remembers every word. || <b> habló en el entierro del padre de <a>, y <a> recuerda cada palabra.
<a> refuses to buy from anyone who has cheated <b>. || <a> se niega a comprar a quien haya engañado a <b>.
<a> and <b> served in the same watch, and <a> would take a blow for <b> again. || <a> y <b> sirvieron en la misma guardia, y <a> volvería a recibir un golpe por <b>.
<a> kept <b>'s children safe during a riot. || <a> protegió a los hijos de <b> durante un tumulto.
<b> let <a> speak at a council when nobody listened, and <a> has never spoken against <b>. || <b> dejó hablar a <a> en un consejo cuando nadie le hacía caso, y <a> nunca ha hablado en contra de <b>.
<a> refused to sign a petition against <b> and has signed none since. || <a> se negó a firmar una petición contra <b>, y desde entonces no firma ninguna.
<a> has worked beside <b> for twenty years and never taken a day off without asking leave. || <a> trabaja con <b> desde hace veinte años y nunca ha tomado un día libre sin pedirle permiso.
<a> walked to the next valley to fetch a healer for a child of <b>. || <a> caminó hasta el valle vecino a buscar un curandero para un hijo de <b>.
<a> never speaks of <b> without taking off {his|her} hat. || <a> nunca habla de <b> sin quitarse el sombrero.
<a> was once <b>'s apprentice and still stands when <b> enters a room. || <a> fue aprendiz de <b> y todavía se pone en pie cuando <b> entra en una sala.
<a> hid <b> from creditors in a haystack for two nights. || <a> escondió a <b> de unos acreedores en un pajar durante dos noches.
<a> agreed to serve <b> for seven years in return for a place to live. || <a> aceptó servir a <b> siete años a cambio de un lugar donde vivir.
<a> lets nobody say a word against <b> in {his|her} presence. || <a> no permite que nadie hable mal de <b> en su presencia.
<b> found work for every member of <a>'s family, and <a> remembers each name. || <b> dio trabajo a cada miembro de la familia de <a>, y <a> recuerda todos los nombres.
<b> trusts <a> with the key to the strongbox, and <a> has never given cause for regret. || <b> confía a <a> la llave del arcón, y <a> nunca le ha dado motivo para arrepentirse.
<a> took a beating meant for <b> and asked for nothing in return. || <a> recibió una paliza destinada a <b> y no pidió nada a cambio.
<b> pulled <a> out of a burning barn, and <a> shows thanks in every small thing. || <b> sacó a <a> de un granero en llamas, y <a> lo agradece con cada pequeño gesto.
<a> has volunteered for every job that <b> disliked giving out. || <a> se ha ofrecido para cada tarea que <b> no quería encargar.
<a> introduces {himself|herself} everywhere as one of <b>'s people. || <a> se presenta en todas partes como gente de <b>.
<a> kept guard all night before the door of <b> when threats were made. || <a> montó guardia toda una noche ante la puerta de <b> cuando llegaron las amenazas.
<a> came back after years away only because <b> asked. || <a> volvió tras años fuera solo porque <b> se lo pidió.
<a> pays <b>'s fines before <b> hears of them. || <a> paga las multas de <b> antes de que <b> se entere.
<a> still lights a candle on the day <b>'s mother died. || <a> sigue encendiendo una vela el día en que murió la madre de <b>.
<a> has carried <b>'s banner in three processions. || <a> ha llevado el estandarte de <b> en tres procesiones.
<a> and <b> swore the same oath on the same night, and <a> still counts it binding. || <a> y <b> prestaron un mismo juramento en una misma noche, y <a> todavía lo considera vinculante.
[old_grudge pp]
<a> has never forgiven <b> for selling a family heirloom without asking. || <a> no ha perdonado a <b> que vendiera una reliquia de familia sin preguntar.
<b> let <a> face the magistrate without company. || <b> dejó que <a> compareciera ante el magistrado sin compañía.
<b> left <a> off the guest list of a wedding, and the slight is still remembered. || <b> dejó a <a> fuera de la lista de invitados de una boda, y el desaire aún se recuerda.
<a> and <b> divided the flock of a dead uncle and still disagree about the count. || <a> y <b> se repartieron el rebaño de un tío difunto, y todavía discrepan sobre el reparto.
<b> won a prize that <a> had trained for a whole year to win. || <b> ganó un premio para el que <a> se había preparado durante un año.
<b> returned a borrowed horse lame, and <a> has not lent anything since. || <b> devolvió cojo el caballo que <a> le había prestado, y <a> no ha vuelto a prestar nada.
One word from <b> was enough to have <a> dismissed, and <a> never learned why. || Una palabra de <b> bastó para que despidieran a <a>, que nunca supo por qué.
<b> danced with the sweetheart of <a> at the harvest feast, and the engagement ended that night. || <b> bailó con la pareja de <a> en la fiesta de la cosecha, y el compromiso se acabó esa noche.
<a> and <b> fought over an inheritance that the court gave to a third cousin. || <a> y <b> se pelearon por una herencia que el tribunal dio a un tercer pariente.
<b> broke a promise to build a cart for <a>, and <a> had to carry the harvest home on foot. || <b> incumplió la promesa de construir un carro para <a>, y <a> tuvo que acarrear la cosecha a pie.
<a> was blamed for a mistake of <b> at a trial and spent a month in the cells. || Culparon a <a> de un error de <b> en un juicio, y <a> pasó un mes en el calabozo.
<b> repeated in public what <a> said in grief at a funeral. || <b> repitió en público lo que <a> dijo en un funeral, aún en pleno duelo.
<b> never returned the visit that <a> made when <b>'s house burned. || <b> nunca devolvió la visita que <a> le hizo cuando se quemó la casa de <b>.
<a> had to sell {his|her} best field to cover a bill that <b> ran up. || <a> tuvo que vender su mejor campo para cubrir una cuenta que dejó <b>.
<b> corrected <a> before the whole congregation on a point of law, and was right, which is the worst of it. || <b> corrigió a <a> ante toda la congregación en una cuestión de ley, y tenía razón, que es lo peor.
<a> and <b> sat on the same jury, and <b> swayed it against the family of <a>. || <a> y <b> formaron parte del mismo jurado, y <b> lo inclinó en contra de la familia de <a>.
<b> raised a fence across the path that <a> used to walk to the temple. || <b> levantó una cerca sobre el sendero que <a> usaba para ir al templo.
<a> believes that <b> took credit for an act of courage that was <a>'s. || <a> cree que <b> se atribuyó una hazaña que era de <a>.
<b> laughed when <a> forgot the words of a song at a feast, and the laughter spread. || <b> se rio cuando <a> olvidó la letra de una canción en una fiesta, y la risa se contagió.
<b> sold <a> a sick ox and never apologised. || <b> vendió un buey enfermo a <a> y nunca pidió perdón.
<a> and <b> were close until they quarrelled over a clause in a will. || <a> y <b> fueron muy cercanos hasta que discutieron por una cláusula de un testamento.
<b> wrote the verse that the whole place still sings about the bad luck of <a>. || <b> escribió el verso con que todo el lugar canta aún la mala suerte de <a>.
<a> and <b> quarrelled over where to bury a shared grandparent, and the grave gets no visit from either branch. || <a> y <b> discutieron dónde enterrar a un abuelo común, y la tumba no recibe visitas de ninguna de las dos ramas.
<b> knocked down the lean-to that <a> had built against a shared wall. || <b> derribó el cobertizo que <a> había levantado contra el muro compartido.
<b> refused to honour the last wish of <a>'s mother. || <b> se negó a cumplir el último deseo de la madre de <a>.
The temple chose a kinsman of <b> for the post that <a> had been waiting for. || El templo eligió a un pariente de <b> para el puesto que esperaba <a>.
<b> spread a rumour that <a>'s bread was short in weight, and the bakery never recovered. || <b> corrió el rumor de que el pan de <a> pesaba poco, y la panadería no se recuperó.
<b>'s dog bit <a>, and <a> was told it was <a>'s own fault. || El perro de <b> mordió a <a>, y a <a> le dijeron que fue culpa suya.
<b> kept silent about what became of <a>'s brother. || <b> calló lo que le ocurrió al hermano de <a>.
<a> and <b> shared a house after a fire, and the parting was bitter. || <a> y <b> compartieron casa tras un incendio, y la despedida fue amarga.
<b> refused to sell <a> the one plot that would have completed {his|her} field. || <b> se negó a vender a <a> la parcela que habría completado su campo.
<b> blamed <a> in a letter to the lord for a tax that went missing. || <b> culpó a <a> ante el señor de un impuesto que desapareció.

[old_grudge ff]
<a> and <b> split over the name of the festival and have celebrated it on different days since. || <a> y <b> se separaron por el nombre de la fiesta, y desde entonces la celebran en días distintos.
<b> took the seat that <a_l> had held by custom at the yearly assembly. || <b> ocupó el asiento que por costumbre tenía <a> en la asamblea anual.
<a> remembers that <b> once refused its members shelter in a storm. || <a> recuerda que <b> negó cobijo a sus miembros durante una tormenta.
<a> and <b> have not sat at the same table since a wedding between their families ended in a brawl. || <a> y <b> no se sientan a la misma mesa desde que una boda entre sus familias acabó a golpes.
<a> blames <b> for the fire that destroyed its hall, though nothing was proved. || <a> culpa a <b> del incendio que destruyó su sede, aunque nada se probó.
<b> undercut <a_l> at a fair when it was most in need. || <b> vendió por debajo de los precios de <a> en una feria, cuando <a> más lo necesitaba.
<a> and <b> trace themselves to one founder, and each says the other betrayed that founder's wishes. || <a> y <b> remontan su origen a una misma persona fundadora, y cada cual dice que la otra parte traicionó su voluntad.
<a> was left out of the agreement that <b> signed with the authorities. || <a> quedó fuera del acuerdo que <b> firmó con las autoridades.
<b> turned the patron of <a_l> against it in a single supper. || <b> puso al mecenas de <a> en su contra en una sola cena.
<a> has not forgiven <b> for a sentence on one of its members that <b> could have softened. || <a> no ha perdonado a <b> la condena de uno de sus miembros, que pudo haber suavizado.
<b> copied the craft of <a_l> and sold it cheaper. || <b> copió el oficio <a_de> y lo vendió más barato.
<a> and <b> disagree over who owes what for the rebuilding after a fire, and the sums keep growing. || <a> y <b> discrepan sobre quién debe qué por la reconstrucción tras un incendio, y las sumas siguen creciendo.
<a> held the funeral of a member that <b> refused to attend. || <a> celebró el funeral de un miembro al que <b> se negó a asistir.
<b> refused to lend its banner for the burial of a founder of <a_l>. || <b> se negó a prestar su estandarte para el entierro de un fundador <a_de>.
<a> lost a lawsuit against <b> that its members still call a theft. || <a> perdió un pleito contra <b> que sus miembros aún llaman robo.
<a> and <b> broke apart over whether to swear loyalty to the new ruler. || <a> y <b> rompieron por discrepar sobre jurar lealtad al nuevo gobernante.
<a> remembers a winter in which <b> sold grain at triple the price. || <a> recuerda un invierno en que <b> vendió el grano al triple.
At the founding of <a_l>, <b> was left out, and every anniversary reopens the wound. || En la fundación <a_de> se dejó fuera a <b>, y cada aniversario reabre la herida.
<a> and <b> fought over a stray herd that was never found. || <a> y <b> se pelearon por un rebaño perdido que nunca apareció.
<b> won the charter that <a_l> had paid to obtain. || <b> obtuvo la carta por la que <a> había pagado.
<a> remembers the day <b> turned its members out of a hall rented in good faith. || <a> recuerda el día en que <b> echó a sus miembros de una sala alquilada de buena fe.
The founders of <a_l> and <b_l> quarrelled over a bell, and it was never hung. || Los fundadores <a_de> y <b_de> se pelearon por una campana, y nunca se colgó.
<a> says that <b> began the quarrel with a joke at the expense of its leaders. || <a> dice que <b> empezó la disputa con una burla a costa de sus dirigentes.
<b> drove <a_l> out of the hall they once shared, in a year of famine. || <b> expulsó a <a> de la sala que antes compartían, en un año de hambruna.
<a> and <b> have not spoken since a trial in which each blamed the other. || <a> y <b> no se hablan desde un juicio en que cada cual culpó a la otra parte.
<b> bought the land that <a_l> had saved for years to buy. || <b> compró la tierra para la que <a> llevaba años ahorrando.
<a> teaches its young that <b> played it false, and <b> teaches the same about <a>. || <a> enseña a sus jóvenes que <b> le hizo trampa, y <b> enseña lo mismo sobre <a>.
<a> and <b> split a common fund, and each thinks it got the lesser share. || <a> y <b> se repartieron un fondo común, y cada cual cree haber recibido la parte menor.
<b> burned the banner of <a_l> during a riot. || <b> quemó el estandarte <a_de> durante un motín.
<a> and <b> disagree over which side broke a truce that held for ten years. || <a> y <b> discrepan sobre cuál de las dos partes rompió una tregua que duró diez años.
<a> sent <b> condolences after a loss, and <b> answered with an invoice. || <a> envió el pésame a <b> tras una pérdida, y <b> contestó con una factura.
<b> told the authorities where <a_l> kept its stores. || <b> dijo a las autoridades dónde guardaba sus provisiones <a>.

[old_grudge fp]
<a> has not forgiven <b> for a funeral speech that insulted its dead. || <a> no ha perdonado a <b> un discurso en un funeral que ofendió a sus muertos.
<b> sold the old meeting house of <a_l> for timber. || <b> vendió la vieja casa de reuniones <a_de> para sacar madera.
<a> remembers that <b> voted against it in the vote that decided its fate. || <a> recuerda que <b> votó en contra en la votación que decidió su suerte.
<b> was a trusted hand of <a_l> until one hard word ended it. || <b> fue de confianza <a_de> hasta que una palabra dura puso fin a todo.
<a> will not forget that <b> struck it a poor bargain in a time of need. || <a> no olvida que <b> le impuso un trato abusivo cuando más lo necesitaba.
<a> blames <b> for a harvest feast that failed after months of preparation. || <a> culpa a <b> de que fracasara una fiesta de la cosecha tras meses de preparativos.
<b> built a house over the graves of the founders of <a_l>. || <b> construyó una casa sobre las tumbas de los fundadores <a_de>.
<b> mocked the old rites of <a_l> before the whole place. || <b> se burló de los viejos ritos <a_de> ante todo el lugar.
<a> says that <b> kept a keepsake that belongs to its dead. || <a> dice que <b> se quedó con un recuerdo que pertenece a sus muertos.
The people chose <b> for a post that members of <a_l> had always held. || Eligieron a <b> para un puesto que siempre habían ocupado miembros <a_de>.
<a> lost a valuable horse to <b> in a game and still disputes the rules. || <a> perdió un caballo de valor ante <b> en un juego y aún discute las reglas.
<b> scattered the opening banquet of <a_l> with a prank, and <a> has not laughed since. || <b> dispersó con una broma el banquete de inauguración <a_de>, y <a> no se ha reído desde entonces.
<b> left a post unwatched on the night one of the halls of <a_l> was robbed. || <b> dejó su puesto sin vigilancia la noche en que robaron una de las salas <a_de>.
<a> has not forgotten that <b> ended an old friendship with its leaders in a single letter. || <a> no ha olvidado que <b> puso fin por carta a una vieja amistad con sus dirigentes.
<a> blames <b> for the cold that its poor suffered after a tax was raised. || <a> culpa a <b> del frío que pasaron sus pobres tras una subida de impuestos.
<b> promised a field to <a_l> and then sold it twice. || <b> prometió un campo <a_a> y luego lo vendió dos veces.
It still stings <a> that <b> hosted its rivals for a whole season. || A <a> todavía le escuece que <b> hospedara a sus rivales durante toda una temporada.
<b> said in council that <a_l> had never been needed. || <b> dijo en el consejo que <a> nunca había hecho falta.
<a> keeps a tally of what the family of <b> took from it over three generations. || <a> lleva la cuenta de lo que la familia de <b> le quitó durante tres generaciones.
<b> refused to give evidence when a member of <a_l> was wrongly accused. || <b> se negó a declarar cuando acusaron injustamente a un miembro <a_de>.
<b> took the best apprentice of <a_l> halfway through the training. || <b> se llevó al mejor aprendiz <a_de> a mitad de su formación.
<a> still sings a song about <b> that is not kind. || <a> aún canta una canción sobre <b> que no es amable.
<b> spoiled a wedding that <a_l> had spent a year planning. || <b> estropeó una boda que <a> llevaba un año preparando.
<a> has never accepted the ruling that <b> gave in a dispute over its boundary. || <a> nunca ha aceptado el fallo que dio <b> en una disputa sobre sus lindes.
<b> took the first place at the memorial for the dead of <a_l>. || <b> ocupó el primer lugar en la ceremonia por los muertos <a_de>.
<a> remembers a promise that <b> made at harvest and broke by midwinter. || <a> recuerda una promesa que <b> hizo en la cosecha y rompió antes del solsticio de invierno.
<b> turned a delegation of <a_l> away at the door in front of strangers. || <b> despidió en la puerta a una delegación <a_de> delante de extraños.
<a> holds <b> responsible for the death of one of its members, though the court cleared [him|her]. || <a> hace responsable a <b> de la muerte de uno de sus miembros, aunque el tribunal [lo|la] absolvió.
<b> lent a barn to a rival of <a_l> for a meeting that undid a deal. || <b> prestó su granero a un rival <a_de> para una reunión que deshizo un trato.
<a> never forgave <b> for leaving the founding feast before the toast. || <a> nunca perdonó a <b> que se marchara del banquete de fundación antes del brindis.
<b> kept the key to a hall that <a_l> says it was owed. || <b> se quedó con la llave de una sala que <a> dice que le correspondía.
<a> blames <b> for a rumour that cost it three good members. || <a> culpa a <b> de un rumor que le costó tres buenos miembros.

[shared_secret pp]
<a> and <b> buried a stranger who died on the road and never reported it. || <a> y <b> enterraron a un forastero que murió en el camino y nunca lo declararon.
One of the elders' tales about the founding is false, and <a> and <b> can say which. || Una de las historias de los ancianos sobre la fundación es falsa, y <a> y <b> podrían decir cuál.
<a> and <b> opened a sealed grave once and agreed to close it again. || <a> y <b> abrieron una vez una tumba sellada y acordaron volver a cerrarla.
<a> and <b> saw the same light on the hill on the night the herds went mad, and have compared notes. || <a> y <b> vieron la misma luz en la colina la noche en que enloqueció el ganado, y han comparado lo visto.
<a> and <b> forged the same signature once, for a good reason. || <a> y <b> falsificaron una vez la misma firma, por una buena razón.
<a> and <b> hid a runaway for a month and sent the person on in a cart of straw. || <a> y <b> escondieron a un fugitivo durante un mes y lo sacaron del lugar en un carro de paja.
<a> and <b> watched a respected official take a bribe and said nothing. || <a> y <b> vieron cómo un funcionario respetado aceptaba un soborno y no dijeron nada.
<a> and <b> know who really started the fire that was blamed on a beggar. || <a> y <b> saben quién provocó de verdad el incendio que se achacó a un mendigo.
A wedding was called off at the last hour, and only <a> and <b> know why. || Una boda se canceló en el último momento, y solo <a> y <b> saben por qué.
<a> and <b> carry the same scar from a night they agreed to forget. || <a> y <b> llevan la misma cicatriz de una noche que acordaron olvidar.
<a> and <b> took the load of an abandoned cart and split it equally. || <a> y <b> se quedaron con la carga de un carro abandonado y la repartieron a partes iguales.
<a> and <b> gave the watch a false name to protect a third person. || <a> y <b> dieron a la guardia un nombre falso para proteger a una tercera persona.
<a> and <b> know what is carved under the altar and have never said. || <a> y <b> saben qué hay grabado bajo el altar y nunca lo han dicho.
<a> and <b> lost a neighbour's ox and swore that wolves took it. || <a> y <b> perdieron el buey de un vecino y juraron que se lo llevaron los lobos.
<a> and <b> know a way into the cellars of the old hall. || <a> y <b> conocen una entrada a los sótanos del viejo salón.
<a> and <b> each keep half of a torn map. || <a> y <b> guardan cada cual una mitad de un mismo mapa roto.
<a> and <b> drank with a man on the night before the man vanished. || <a> y <b> bebieron con un hombre la noche antes de que desapareciera.
<a> and <b> have agreed that the thing in the cellar was a trick of the light. || <a> y <b> han acordado que lo del sótano fue un juego de luces.
<a> and <b> both know what the old priest whispered at the end, and have not repeated it. || <a> y <b> saben lo que el viejo sacerdote susurró al final, y no lo han repetido.
<a> and <b> watched a duel that officially never took place. || <a> y <b> presenciaron un duelo que oficialmente nunca tuvo lugar.
<a> and <b> sold the same relic twice and split the profit. || <a> y <b> vendieron dos veces la misma reliquia y se repartieron la ganancia.
A boundary stone was moved one night, and <a> and <b> know who moved it. || Una noche movieron un mojón, y <a> y <b> saben quién lo hizo.
<a> and <b> left a purse on a doorstep every month for a year, and nobody has guessed. || <a> y <b> dejaron una bolsa en un umbral cada mes durante un año, y nadie lo ha adivinado.
<a> and <b> have an old bargain with someone in the next valley that nobody names. || <a> y <b> tienen un viejo trato con alguien del valle vecino que nadie nombra.
A door in the old hall opens to a knock that nobody has been taught but <a> and <b>. || Una puerta del viejo salón se abre con una contraseña que solo conocen <a> y <b>.
<a> and <b> saw a ghost one night, or agreed that they had. || <a> y <b> vieron un fantasma una noche, o acordaron haberlo visto.
<a> and <b> read the same letter, which was meant for somebody else. || <a> y <b> leyeron la misma carta, que iba dirigida a otra persona.
<a> and <b> took the blame for a broken statue that they had not broken. || <a> y <b> cargaron con la culpa de una estatua rota que no habían roto.
<a> and <b> lit a signal fire on the wrong night, and the consequences were hushed up. || <a> y <b> encendieron una hoguera de señales la noche equivocada, y las consecuencias se silenciaron.
<a> and <b> dug something up and buried it again, and the ground was never quite the same. || <a> y <b> desenterraron algo y lo volvieron a enterrar, y el suelo no quedó igual.
The hermit on the hill gave a real name to <a> and <b> once, and they have not repeated it. || El ermitaño del monte dio su verdadero nombre a <a> y a <b> una vez, y no lo han repetido.
<a> and <b> heard the confession of a condemned thief and swore never to repeat it. || <a> y <b> oyeron la confesión de un ladrón condenado y juraron no repetirla.
"""


def _split(text: str) -> dict[tuple[str, str], str]:
    """The blocks of ``TEXT`` by (kind, pair)."""
    blocks: dict[tuple[str, str], list[str]] = {}
    current: list[str] | None = None
    for line in text.splitlines():
        if line.startswith("["):
            kind, pair = line.strip("[] ").split()
            current = blocks.setdefault((kind, pair), [])
        elif current is not None:
            current.append(line)
    return {key: "\n".join(lines) for key, lines in blocks.items()}


BLOCKS = _split(TEXT)


Reason = tuple[str, str]

REASONS: dict[tuple[str, str], list[Reason]] = {}

REASONS["alliance", "pp"] = [
    (
        "<a> and <b> served together through a hard winter and have backed each other ever since.",
        "<a> y <b> compartieron un invierno muy duro y desde entonces se respaldan.",
    ),
    (
        "<a> and <b> have closed deals on a handshake for years.",
        "<a> y <b> llevan años cerrando tratos con un apretón de manos.",
    ),
    (
        "<a> spoke up for <b> when nobody else would, and [he|she] has returned the favour more than once.",
        "<a> salió en defensa de <b> cuando nadie más lo hacía, y [él|ella] ha devuelto el favor más de una vez.",
    ),
    (
        "<a> and <b> want the same things for the settlement and have learned to ask for them together.",
        "<a> y <b> quieren lo mismo para el lugar y han aprendido a pedirlo a la vez.",
    ),
    (
        "<a> and <b> grew up on neighbouring streets and still settle their affairs over the same table.",
        "<a> y <b> se criaron en calles vecinas y todavía arreglan sus asuntos en la misma mesa.",
    ),
    (
        "A bad year brought <a> and <b> together, and the arrangement has outlasted it.",
        "Un mal año unió a <a> y a <b>, y el acuerdo ha durado más que el año.",
    ),
    (
        "<a> and <b> share out work that neither could carry alone, and each speaks well of the other.",
        "<a> y <b> se reparten un trabajo que sería demasiado para una sola persona, y se elogian mutuamente.",
    ),
    (
        "<a> and <b> were both passed over for the same post and agreed that it would not happen again.",
        "Cuando pasaron por alto a <a> y a <b> para el mismo puesto, se juraron que no volvería a ocurrir.",
    ),
]

REASONS["alliance", "ff"] = [
    (
        "<a> and <b> sit at the same table whenever something is to be shared out.",
        "<a> y <b> se sientan a la misma mesa cuando hay algo que repartir.",
    ),
    (
        "<a> and <b> have agreed not to meddle in each other's business, and the agreement has held.",
        "<a> y <b> han acordado no meterse en los asuntos del otro, y el acuerdo se mantiene.",
    ),
    (
        "<a> and <b> have a rival in common, and a common rival makes quick friends.",
        "<a> y <b> tienen un rival en común, y un rival común hace amistades rápidas.",
    ),
    (
        "<a> and <b> trade favours in an account that neither keeps entirely clean.",
        "<a> y <b> se intercambian favores en una cuenta que ninguno lleva del todo limpia.",
    ),
    (
        "<a> and <b> once faced the same threat and still keep the date.",
        "<a> y <b> hicieron frente a una misma amenaza y todavía recuerdan la fecha.",
    ),
    (
        "<a> lends its strength to <b_l> in the market, and <b> lends its name in return.",
        "<a> presta su fuerza <b_a> en el mercado, y a cambio <b> le presta su nombre.",
    ),
    (
        "<a> and <b> divide the settlement between them and call it order.",
        "<a> y <b> se reparten el lugar y lo llaman orden.",
    ),
    (
        "<a> and <b> need each other to get anything past those who say no.",
        "<a> y <b> se necesitan para sacar adelante algo frente a quienes dicen que no.",
    ),
]

REASONS["alliance", "fp"] = [
    (
        "<a> backs <b> in every vote, and [he|she] does not forget whose voice that is.",
        "<a> apoya a <b> en cada votación, y [él|ella] no olvida de quién es esa voz.",
    ),
    (
        "<b> has been a friend of <a_l> since before it had a name.",
        "<b> es [amigo|amiga] <a_de> desde antes de que tuviera nombre.",
    ),
    (
        "<a> has made <b> its voice with those who rule.",
        "<a> ha hecho de <b> su voz ante quienes mandan.",
    ),
    (
        "<b> and <a> share a rival, and that is enough.",
        "<b> y <a> tienen un rival en común, y con eso basta.",
    ),
    (
        "<a> pays for <b>'s dinners, and [he|she] pays back in attention.",
        "<a> paga las cenas de <b>, y [él|ella] lo devuelve con atenciones.",
    ),
    (
        "<b> once saved a member of <a_l> from a fine and never charged for it.",
        "<b> libró de una multa a un miembro <a_de> y nunca cobró por ello.",
    ),
    ("<b> and <a> want the same road mended.", "<b> y <a> quieren que se arregle el mismo camino."),
    (
        "<a> gave <b> a place at its table when nobody else did.",
        "<a> dio a <b> un sitio en su mesa cuando nadie más lo hizo.",
    ),
]

REASONS["debt", "pp"] = [
    (
        "<a> owes <b> a large sum from a venture that went wrong, and both pretend it is small.",
        "<a> debe a <b> una suma considerable de un negocio que salió mal, y hacen como si fuera poca cosa.",
    ),
    (
        "<b> paid for the burial of somebody dear to <a>, and {he|she} has been repaying it ever since.",
        "<b> pagó el entierro de alguien querido para <a>, y {él|ella} lleva años devolviéndolo.",
    ),
    (
        "<a> borrowed from <b> the money to start out and has not yet finished paying it back.",
        "<a> pidió prestado a <b> el dinero para empezar y aún no ha acabado de devolverlo.",
    ),
    (
        "<b> lent <a> a horse and a cart on the worst day of the year, and the favour has not been settled.",
        "<b> prestó un caballo y un carro a <a> el peor día del año, y el favor sigue sin saldarse.",
    ),
    (
        "<a> lost a wager to <b> and pays a little every month.",
        "<a> perdió una apuesta con <b> y va pagando un poco cada mes.",
    ),
    (
        "<a> owes <b> a debt of honour for a lie that [he|she] once told on {his|her} behalf.",
        "<a> está en deuda de honor con <b> por una mentira que [él|ella] dijo una vez en su favor.",
    ),
    (
        "<b> vouched for <a> when {he|she} arrived with nothing, and mentions it now and then.",
        "<b> respondió por <a> cuando llegó sin nada, y se lo recuerda de vez en cuando.",
    ),
    (
        "<a> still owes <b> the price of a window broken years ago, and the sum has grown.",
        "<a> sigue debiendo a <b> el precio de un cristal roto hace años, y la suma ha crecido.",
    ),
]

REASONS["debt", "pf"] = [
    (
        "<a> is behind with a loan, and <b> has been patient so far.",
        "<a> va {atrasado|atrasada} con un préstamo, y <b> ha tenido paciencia hasta ahora.",
    ),
    (
        "<b> helped <a> to set up in business and expects not to be forgotten.",
        "<b> ayudó a <a> a montar su negocio y espera que no se lo olvide.",
    ),
    (
        "<a> owes a favour to <b_l> from a bad winter.",
        "<a> debe un favor <b_a> de un mal invierno.",
    ),
    (
        "<b> paid for <a>'s training and has been calling on {him|her} ever since.",
        "<b> pagó la formación de <a>, y desde entonces le pide cosas.",
    ),
    (
        "<a> signed a note to <b_l> that falls due at the next fair.",
        "<a> firmó un pagaré <b_a> que vence en la próxima feria.",
    ),
    (
        "<a> borrowed a horse, a cart and a good name from <b_l> and has returned only the horse.",
        "<a> pidió <b_a> un caballo, un carro y un buen nombre, y solo ha devuelto el caballo.",
    ),
    (
        "<b> keeps the deeds of <a>'s home as surety for a loan.",
        "<b> guarda las escrituras de la casa de <a> como garantía de un préstamo.",
    ),
    (
        "<a> promised <b_l> a share of the next good year and has not yet had one.",
        "<a> prometió <b_a> una parte del próximo buen año, y todavía no ha tenido ninguno.",
    ),
]

REASONS["debt", "ff"] = [
    (
        "<a> borrowed heavily from <b_l> in a bad year and is still paying.",
        "<a> pidió mucho dinero prestado <b_a> en un mal año y aún sigue pagando.",
    ),
    (
        "<a> owes <b_l> favours from the time it was weak, and <b> has a long memory.",
        "<a> debe favores <b_a> de cuando era débil, y <b> tiene buena memoria.",
    ),
    (
        "<a> holds its meeting place on terms that <b> set.",
        "<a> ocupa su lugar de reunión en las condiciones que fijó <b>.",
    ),
    (
        "<b> covered the funeral costs of those <a_l> lost in a bad year and has not yet asked for repayment.",
        "<b> pagó los entierros de los miembros <a_de> muertos en un mal año y aún no ha pedido que se lo devuelvan.",
    ),
    (
        "<a> signed a paper for <b_l> that it now wishes it had read.",
        "<a> firmó con <b_l> un papel que ahora desearía haber leído.",
    ),
    (
        "<b> supplied <a_l> on credit through a hard winter.",
        "<b> abasteció a crédito <a_a> durante un invierno duro.",
    ),
    (
        "<a> pays <b_l> a share every year and calls it a gift.",
        "<a> paga cada año una parte <b_a> y lo llama regalo.",
    ),
    (
        "<a> promised <b_l> a favour in return for a loan, and the day to pay is near.",
        "<a> prometió un favor <b_a> a cambio de un préstamo, y se acerca la fecha de pagarlo.",
    ),
]

REASONS["rivalry", "pp"] = [
    (
        "<a> and <b> want the same customers and have said so in public.",
        "<a> y <b> se disputan la misma clientela y lo han dicho en público.",
    ),
    (
        "<a> and <b> have argued for years over a party wall, and neither will give an inch.",
        "<a> y <b> llevan años discutiendo por una pared medianera, y ninguno cede un palmo.",
    ),
    (
        "<a> and <b> were equals until one of them prospered, and they have not been since.",
        "<a> y <b> iban a la par hasta que la suerte se inclinó de un lado, y desde entonces compiten.",
    ),
    (
        "<a> thinks <b> took the credit for work that was not [his|her].",
        "<a> cree que <b> se atribuyó un trabajo que no era suyo.",
    ),
    (
        "<a> and <b> compete every year to lay the best table at the same feast.",
        "Cada año <a> y <b> compiten por poner la mejor mesa en la misma fiesta.",
    ),
    (
        "<b> spoke against <a> at an important meeting, and {he|she} has the date written down.",
        "<b> habló contra <a> en una reunión importante, y {él|ella} tiene anotada la fecha.",
    ),
    (
        "<a> thinks <b> should have left the settlement long ago, and the feeling is mutual.",
        "<a> cree que <b> debería haberse ido del lugar hace tiempo, y el sentimiento es mutuo.",
    ),
    (
        "The quarrel of <a> and <b> began as a joke at a wedding and no longer has a name.",
        "La pelea entre <a> y <b> empezó como una broma en una boda y ya no tiene nombre.",
    ),
]

REASONS["rivalry", "ff"] = [
    (
        "<a> and <b> go after the same people, and each sees the other as the obstacle.",
        "<a> y <b> van detrás de la misma gente, y cada bando ve en el otro el estorbo.",
    ),
    (
        "<a> accuses <b_l> of cheating and <b> accuses <a_l> of lying; both are partly right.",
        "<a> acusa <b_a> de hacer trampas y <b> acusa <a_a> de mentir; las dos partes tienen algo de razón.",
    ),
    (
        "Members of <a_l> and <b_l> cross the street rather than greet each other.",
        "Los miembros <a_de> y <b_de> cruzan la calle antes que saludarse.",
    ),
    (
        "<a> and <b> have bid against each other for everything that came up this year.",
        "<a> y <b> han pujado una contra otra por todo lo que ha salido este año.",
    ),
    (
        "Years ago <a> took away the best members of <b_l>, and <b> has been waiting for the right moment.",
        "Hace años <a> se llevó a los mejores miembros <b_de>, y desde entonces <b> espera el momento justo.",
    ),
    (
        "<a> and <b> tell the settlement opposite stories about the same event.",
        "<a> y <b> cuentan al lugar historias opuestas sobre un mismo suceso.",
    ),
    (
        "Neither <a> nor <b> doubts that the other will be gone within a year.",
        "Ni <a> ni <b> dudan de que el otro bando habrá desaparecido en un año.",
    ),
    (
        "<a> and <b> both want to be the first resort of the settlement when there is trouble.",
        "<a> y <b> pugnan por ser el primer recurso del lugar cuando hay un problema.",
    ),
]

REASONS["rivalry", "fp"] = [
    (
        "<a> has set itself against <b> at every chance this year.",
        "<a> se ha puesto en contra de <b> a la menor ocasión este año.",
    ),
    (
        "<b> once refused <a> a favour in public, and it has not forgotten.",
        "<b> negó en público un favor a <a>, y no lo ha olvidado.",
    ),
    (
        "<b> thinks <a> has too much say in the settlement, and says so.",
        "<b> opina que <a> tiene demasiado peso en el lugar, y lo dice.",
    ),
    (
        "<a> would like to see <b> out of [his|her] post.",
        "<a> querría ver a <b> fuera de su puesto.",
    ),
    (
        "<b> keeps a private list of the mistakes of <a_l>.",
        "<b> lleva una lista privada de los errores <a_de>.",
    ),
    (
        "<a> and <b> compete to be the first resort of the people.",
        "<a> y <b> compiten por ser el primer recurso de la gente.",
    ),
    (
        "<b> has refused every invitation of <a_l> for three years.",
        "<b> lleva tres años rechazando todas las invitaciones <a_de>.",
    ),
    (
        "<a> blames <b> for a loss that it has never made good.",
        "<a> culpa a <b> de una pérdida que nunca ha compensado.",
    ),
]

REASONS["love", "pp"] = [
    (
        "<a> and <b> have been fond of each other since a long night watching over a sick friend.",
        "<a> y <b> se quieren desde una larga noche en que velaron a un amigo enfermo.",
    ),
    (
        "<a> and <b> meet on the same bench each evening and talk until the lamps are lit.",
        "<a> y <b> se encuentran cada tarde en el mismo banco y hablan hasta que encienden los faroles.",
    ),
    (
        "<a> and <b> met again after years apart and are giving each other a second chance.",
        "<a> y <b> volvieron a encontrarse tras años de separación y se están dando una segunda oportunidad.",
    ),
    (
        "<a> writes to <b> every week although they live a few streets apart.",
        "<a> escribe cada semana a <b> aunque viven a pocas calles de distancia.",
    ),
    (
        "<b> nursed <a> through a long illness, and the two have been inseparable since.",
        "<b> cuidó a <a> durante una larga enfermedad, y desde entonces no se separan.",
    ),
    (
        "<a> and <b> share a laugh that nobody else understands.",
        "<a> y <b> comparten una risa que nadie más entiende.",
    ),
    (
        "<a> and <b> were friends first, and nobody can say when that changed.",
        "Lo de <a> y <b> empezó como una amistad, y nadie sabría decir cuándo cambió la cosa.",
    ),
    (
        "<a> and <b> dance the same dance at every feast and leave before the music ends.",
        "<a> y <b> bailan la misma pieza en cada fiesta y se marchan antes de que acabe la música.",
    ),
]

REASONS["blackmail", "pp"] = [
    (
        "<a> knows what <b> did on a night years ago and reminds [him|her] of it whenever a favour is needed.",
        "<a> sabe lo que hizo <b> una noche de hace años y se lo recuerda cada vez que necesita un favor.",
    ),
    (
        "<b> would pay dearly for a letter in [his|her] own hand that <a> keeps locked away.",
        "<b> pagaría muy caro por una carta de su puño y letra que <a> guarda bajo llave.",
    ),
    (
        "<a> saw <b> take something that was not [his|her] and has kept quiet in return for small things.",
        "<a> vio a <b> llevarse algo que no era suyo y calla a cambio de pequeñas cosas.",
    ),
    (
        "<a> has the proof that <b>'s accounts do not add up and asks for only a little at a time.",
        "<a> tiene la prueba de que las cuentas de <b> no cuadran, y solo le pide un poco cada vez.",
    ),
    (
        "<b> once broke an oath, and <a> is the only one who can prove it.",
        "<b> rompió una vez un juramento, y <a> es la única persona que puede probarlo.",
    ),
    (
        "<a> knows who <b> really is, and [he|she] pays to keep it that way.",
        "<a> sabe quién es en realidad <b>, y [él|ella] paga para que siga siendo así.",
    ),
    (
        "<a> kept the note that <b> wrote in anger and brings it out when a vote is close.",
        "<a> guardó la nota que <b> escribió con rabia y la saca a relucir cuando una votación anda reñida.",
    ),
    (
        "<a> will keep quiet about <b>'s lapse for as long as [he|she] votes as asked.",
        "<a> callará el desliz de <b> mientras [él|ella] vote como se le pide.",
    ),
]

REASONS["blackmail", "fp"] = [
    (
        "<a> knows an old debt of <b> that would shame [him|her] before the whole settlement.",
        "<a> conoce una vieja deuda de <b> que [lo|la] avergonzaría ante todo el lugar.",
    ),
    (
        "<a> holds a signed paper that <b> would rather nobody read.",
        "<a> guarda un papel firmado que <b> preferiría que nadie leyera.",
    ),
    (
        "Some members of <a_l> saw <b> where [he|she] should not have been and have let [him|her] know.",
        "Algunos miembros <a_de> vieron a <b> donde no debía estar, y se lo han hecho saber.",
    ),
    (
        "<a> has the only copy of a contract that <b> signed under another name.",
        "<a> tiene la única copia de un contrato que <b> firmó con otro nombre.",
    ),
    (
        "<b> asked <a> for a favour once, and <a> has never stopped collecting on it.",
        "<b> pidió un favor a <a> una vez, y <a> no ha dejado de cobrárselo.",
    ),
    (
        "<a> can prove that <b> lied about where [he|she] was on a certain night.",
        "<a> puede probar que <b> mintió sobre dónde estaba una noche concreta.",
    ),
    (
        "<a> pays <b>'s debts, and [he|she] pays back in signatures and silence.",
        "<a> paga las deudas de <b>, y [él|ella] se las devuelve con firmas y silencio.",
    ),
    (
        "<a> keeps a record of every promise <b> has broken and shows it only to [him|her].",
        "<a> lleva la cuenta de cada promesa que <b> ha roto y solo se la enseña a [él|ella].",
    ),
]

REASONS["loyalty", "pf"] = [
    (
        "<b> fed <a> through a hard year, and {he|she} has not forgotten it.",
        "<b> dio de comer a <a> en un año duro, y {él|ella} no lo ha olvidado.",
    ),
    (
        "<a> never joined <b_l>, but would speak up for it before anyone.",
        "<a> nunca entró en <b_l>, pero daría la cara por ello ante cualquiera.",
    ),
    (
        "<a> learned a trade from a member of <b_l> and speaks well of all the rest.",
        "<a> aprendió un oficio de un miembro <b_de> y habla bien de todos los demás.",
    ),
    (
        "<b> defended <a> before the whole settlement once, and {he|she} has not forgotten it.",
        "<b> defendió a <a> una vez ante todo el lugar, y {él|ella} no lo ha olvidado.",
    ),
    (
        "<a> keeps the colours of <b_l> on the door and does not say why.",
        "<a> lleva en la puerta los colores <b_de> y no explica por qué.",
    ),
    (
        "<a> gave <b_l> a promise on a bad day and keeps it.",
        "<a> hizo una promesa <b_a> un mal día y la cumple.",
    ),
    (
        "<a> sends the best of everything {he|she} makes to <b_l>, for old times' sake.",
        "<a> manda lo mejor de lo que hace <b_a>, por los viejos tiempos.",
    ),
    (
        "<a> has turned down every offer from the rivals of <b_l>.",
        "<a> ha rechazado todas las ofertas de los rivales <b_de>.",
    ),
]

REASONS["loyalty", "pp"] = [
    (
        "<a> has been on <b>'s side for many years and cannot imagine taking another.",
        "<a> lleva muchos años del lado de <b> y no concibe estar en otro.",
    ),
    (
        "<b> gave <a> a first chance when nobody else would, and {he|she} repays it with loyalty.",
        "<b> dio una primera oportunidad a <a> cuando nadie más quiso, y {él|ella} se lo agradece con lealtad.",
    ),
    (
        "<a> has stood at <b>'s side through two disasters, and will through the next.",
        "<a> ha estado al lado de <b> en dos desastres, y estará en el siguiente.",
    ),
    (
        "<a> carries out <b>'s orders before they are fully given.",
        "<a> cumple las órdenes de <b> antes de que acaben de darse.",
    ),
    (
        "<a> would lie to anyone for <b>, and has.",
        "<a> mentiría a cualquiera por <b>, y ya lo ha hecho.",
    ),
    (
        "<a> believes that <b> is the only one who sees what the settlement needs.",
        "<a> cree que <b> es la única persona que ve lo que necesita el lugar.",
    ),
    (
        "<b> sat with <a> through the worst week of {his|her} life.",
        "<b> acompañó a <a> durante la peor semana de su vida.",
    ),
    (
        "<a> keeps <b>'s confidences, and has never had to be asked twice.",
        "<a> guarda las confidencias de <b>, y nunca ha hecho falta pedírselo dos veces.",
    ),
]

REASONS["old_grudge", "pp"] = [
    (
        "<a> has not forgiven <b> for a harsh word said at a funeral.",
        "<a> no ha perdonado a <b> una palabra dura dicha en un entierro.",
    ),
    (
        "Years ago <b> took a place that <a> had been promised.",
        "Hace años <b> ocupó un puesto que habían prometido a <a>.",
    ),
    (
        "<a> and <b> were partners once, and how it ended is not discussed.",
        "<a> y <b> tuvieron un negocio en común, y no se habla de cómo acabó.",
    ),
    (
        "<b> sold something that had belonged to the one who taught <a>, and {he|she} has kept count of the years.",
        "<b> vendió algo que había sido de quien enseñó a <a>, y {él|ella} lleva la cuenta de los años.",
    ),
    (
        "<a> was blamed for a fire that <b> could have prevented.",
        "Culparon a <a> de un incendio que <b> pudo evitar.",
    ),
    (
        "<a> still crosses the street to avoid <b>, after twenty years.",
        "<a> todavía cruza la calle para no encontrarse con <b>, veinte años después.",
    ),
    (
        "<a> and <b> fell out over a borrowed book that never came back.",
        "<a> y <b> se enemistaron por un libro prestado que nunca volvió.",
    ),
    (
        "<a> thinks <b> should have spoken up for {him|her} at the hearing, and [he|she] did not.",
        "<a> cree que <b> debió hablar en su favor en la vista, y no lo hizo.",
    ),
]

REASONS["old_grudge", "ff"] = [
    (
        "<a> and <b> have not worked together since an argument over a will.",
        "<a> y <b> no colaboran desde una discusión por un testamento.",
    ),
    (
        "<a> still resents a promise that <b> broke a generation ago.",
        "<a> sigue guardando rencor por una promesa que <b> rompió hace una generación.",
    ),
    (
        "<a> and <b> parted ways long ago, and each side tells it differently.",
        "<a> y <b> se separaron hace mucho, y cada parte lo cuenta de otra manera.",
    ),
    (
        "A fire once broke out where <a_l> meets, and somebody from <b_l> was seen leaving.",
        "Una vez hubo un fuego donde se reúne <a_l>, y vieron salir de allí a alguien <b_de>.",
    ),
    (
        "<b> took a contract that <a> had spent a year trying to win.",
        "<b> se quedó un contrato que <a> llevaba un año intentando ganar.",
    ),
    (
        "The founders of <a_l> and <b_l> fell out, and the quarrel has outlived them.",
        "Quienes fundaron <a> y <b> se enemistaron, y la enemistad les ha sobrevivido.",
    ),
    (
        "<a> has never forgiven <b_l> for a night when it was left to face the trouble without help.",
        "<a> no ha perdonado <b_a> una noche en que se quedó sin ayuda ante el problema.",
    ),
    (
        "<a> and <b> still dispute which of them rightly owns a banner.",
        "<a> y <b> aún se disputan a quién pertenece una bandera.",
    ),
]

REASONS["old_grudge", "fp"] = [
    (
        "<a> has held a grudge against <b> since a quarrel years ago.",
        "<a> guarda rencor a <b> desde una disputa de hace años.",
    ),
    (
        "<b> deserted <a_l> in a hard year, and has never been forgiven.",
        "<b> abandonó <a_a> en un año duro, y nunca se lo han perdonado.",
    ),
    (
        "<b> testified against a member of <a_l> long ago.",
        "<b> declaró hace mucho contra un miembro <a_de>.",
    ),
    (
        "<a> blames <b> for the collapse of its early plans.",
        "<a> culpa a <b> de que sus primeros planes se vinieran abajo.",
    ),
    (
        "<b> once made a joke at the expense of <a_l>, and the joke is still told.",
        "<b> hizo una vez una broma a costa <a_de>, y la broma todavía se cuenta.",
    ),
    (
        "<a> remembers every insult of <b>, and they are not few.",
        "<a> recuerda todos los insultos de <b>, que no son pocos.",
    ),
    (
        "<b> refused to join <a_l> when asked, and was shamed for it.",
        "<b> se negó a unirse <a_a> cuando se lo pidieron, y lo avergonzaron por ello.",
    ),
    (
        "<a> has never forgiven <b> for a lawsuit that cost it a year's earnings.",
        "<a> no ha perdonado a <b> un pleito que le costó los ingresos de un año.",
    ),
]

REASONS["shared_secret", "pp"] = [
    (
        "<a> and <b> both know where something was buried, and neither will say what.",
        "<a> y <b> saben dónde se enterró algo, y ninguno dice qué.",
    ),
    (
        "<a> and <b> were the only ones present at an event that nobody has ever explained.",
        "<a> y <b> fueron los únicos presentes en un suceso que nunca se ha explicado.",
    ),
    (
        "<a> and <b> agreed on a lie once, and it has held for years.",
        "<a> y <b> acordaron una vez una mentira, y lleva años en pie.",
    ),
    (
        "<a> and <b> swore never to speak of the night of the storm.",
        "<a> y <b> juraron no hablar nunca de la noche de la tormenta.",
    ),
    (
        "<a> and <b> each have a key to a place that is officially closed.",
        "<a> y <b> tienen cada uno llave de un lugar que oficialmente está cerrado.",
    ),
    (
        "<a> and <b> shared out a find that should have been reported.",
        "<a> y <b> se repartieron un hallazgo que debieron declarar.",
    ),
    (
        "<a> knows what <b> knows, and the other way round, and they greet each other very politely.",
        "<a> sabe lo que sabe <b>, y al revés, y se saludan con mucha educación.",
    ),
    (
        "<a> and <b> keep a hiding place that neither has told anyone about.",
        "<a> y <b> comparten un escondite del que ninguno ha hablado con nadie.",
    ),
]

# More reasons, after the first ones
for _key, _block in BLOCKS.items():
    REASONS[_key] += pairs(_block)

# The pairs that each kind can join
PAIRS: dict[str, tuple[str, ...]] = {
    "alliance": ("pp", "ff", "fp"),
    "debt": ("pp", "pf", "ff"),
    "rivalry": ("pp", "ff", "fp"),
    "love": ("pp",),
    "blackmail": ("pp", "fp"),
    "loyalty": ("pf", "pp"),
    "old_grudge": ("pp", "ff", "fp"),
    "shared_secret": ("pp",),
}

KINDS = tuple(PAIRS)

# Kinds that are always secret
ALWAYS_SECRET = ("blackmail", "shared_secret")

# Kinds that have a direction: the source owes, blackmails or is loyal to the target
DIRECTED = ("debt", "blackmail", "loyalty")
