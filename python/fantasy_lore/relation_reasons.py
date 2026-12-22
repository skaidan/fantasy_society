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

from .content import added_pairs
from .relation_reasons_5 import BLOCKS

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

# Content version 5: more reasons, after every earlier one so that no index of versions 1 to 4 moves
for _key, _block in BLOCKS.items():
    REASONS[_key] += added_pairs(5, _block)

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
