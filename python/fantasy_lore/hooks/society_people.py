"""Texts of the rumours about relations, roles and joins (see ``hooks.society_rumours``).

Each variant is (rumour EN, rumour ES, truth EN, truth ES). ``<a>`` is the person the rumour
speaks of and ``<b>`` the other end; ``{he|she}`` agrees with ``a`` and ``[he|she]`` with ``b``.
A secret relation is told by a symptom about ``a`` alone, and never names ``b``.
"""

from .society_blocks import Text, block

Texts = tuple[tuple[str, str, str, str], ...]

# (kind, known) -> variants; for a secret relation the rumour never names <b>
RELATIONS: dict[tuple[str, bool], Texts] = {
    ("alliance", True): (
        (
            "<a> and <b> are always the first to arrive at each other's door and the last to "
            "leave.",
            "<a> y <b> son siempre ((los primeros|las primeras)) en llegar cuando hay visita "
            "en la otra casa, y ((los últimos|las últimas)) en irse.",
            "Whatever the old reason, today they hold each other up because each needs the "
            "other to keep what each has. If one falls, so does the other; ask a favour of "
            "either and you will owe both.",
            "Sea cual sea el motivo antiguo, hoy se sostienen porque se necesitan para "
            "conservar lo que tienen. Si cae <a>, caerá <b>; quien pida un favor a cualquiera "
            "contraerá una deuda con ((los dos|las dos)).",
        ),
        (
            "People say <a> never signs anything without hearing <b> first.",
            "Dicen que <a> no firma nada sin consultarlo antes con <b>.",
            "It is true, and <b> knows it: [he|she] has steered <a>'s decisions for years and "
            "<a> prefers it so. If <b> leaves or changes sides, <a> will be lost, and several "
            "people are waiting for that day.",
            "Es cierto, y <b> lo sabe: lleva años encauzando las decisiones de <a>, y a <a> le "
            "conviene que sea así. Si <b> se marchara o cambiase de bando, <a> se quedaría sin "
            "rumbo, y hay quien espera ese día.",
        ),
    ),
    ("alliance", False): (
        (
            "<a> was seen three evenings this month at the back door of a house that is not "
            "{his|her} own.",
            "Han visto a <a> entrar tres tardes este mes por la puerta trasera de una casa que "
            "no es la suya.",
            "<a> and <b> have a pact that neither admits, because each would lose by being "
            "seen with the other. Follow <a> and you find <b>; threaten one and the other will "
            "appear to defend {him|her}.",
            "<a> y <b> tienen un pacto que jamás admitirán, porque saldrían perdiendo si se "
            "supiera. Quien siga a <a> encontrará a <b>; quien amenace a <a> verá aparecer a "
            "<b> en su defensa.",
        ),
        (
            "<a> has begun to turn down invitations on the same nights, and nobody knows what "
            "keeps {him|her} busy.",
            "<a> rechaza invitaciones siempre las mismas noches, y nadie sabe qué {lo|la} ocupa.",
            "On those nights <a> sits with <b>, and between them they plan what neither could "
            "do alone. Follow {him|her} and you will see them; tell the wrong ear and both "
            "will deny everything.",
            "Esas noches <a> se reúne con <b>, y preparan lo que nadie podría hacer por su "
            "cuenta. Quien le siga los pasos descubrirá la reunión; quien lo cuente al oído "
            "equivocado oirá cómo lo niegan todo.",
        ),
    ),
    ("debt", True): (
        (
            "Everybody knows <a> is in <b>'s debt, and <b> never seems in a hurry to settle it.",
            "Todo el mundo sabe que <a> está en deuda con <b>, y <b> nunca parece tener prisa "
            "por saldarla.",
            "<reason> By now <b> prefers to keep it open, because while it lasts <a> listens. "
            "If somebody settles it for <a>, <b> will lose that hold and look for another way "
            "to tie {him|her} down.",
            "<reason> A estas alturas <b> prefiere mantenerla abierta porque, mientras dure, "
            "<a> escucha. Si alguien la salda en nombre de <a>, <b> perderá esa ventaja y "
            "buscará otro modo de {atarlo|atarla}.",
        ),
        (
            "Before dawn <a> was seen leaving something on <b>'s doorstep, and was gone before "
            "anyone woke.",
            "Antes del alba vieron a <a> dejar algo ante la puerta de <b> y marcharse sin llamar.",
            "It is one more small repayment, and <b> pretends not to notice. <reason> Somebody "
            "to whom <b> owes money has asked after this very debt; if it is called in at "
            "once, <a> cannot meet it.",
            "Es otro pequeño pago a cuenta, y <b> finge no darse cuenta. <reason> Alguien a "
            "quien <b> debe dinero ha preguntado por esta deuda; si se reclama de golpe, <a> "
            "no podrá afrontarla.",
        ),
    ),
    ("debt", False): (
        (
            "A messenger comes to <a>'s door every week and leaves with a small package that "
            "<a> will not name.",
            "Cada semana un mensajero llama a la puerta de <a> y se va con un paquete pequeño "
            "que <a> no quiere nombrar.",
            "The package is for <b>, on account of an old debt. <reason> It is a small, "
            "regular repayment that leaves no trace, in the hope of finishing before anyone "
            "asks. Stop the messenger and the debt grows; follow the messenger and <b> will "
            "notice.",
            "El paquete es para <b>, a cuenta de una vieja deuda. <reason> Es un pago pequeño, "
            "regular y que no deja rastro, con la esperanza de acabar antes de que alguien "
            "pregunte. Si se detiene al mensajero, la deuda crece; si se le sigue, <b> se dará "
            "cuenta.",
        ),
        (
            "<a> has begun to do somebody's errands at odd hours, and will not say whose.",
            "<a> ha empezado a hacer recados a horas extrañas, y no quiere decir para quién.",
            "They are for <b>, who collects an old debt in favours instead of coin. <reason> "
            "If the pattern is noticed both lose face; if <a> refuses, <b> may call the debt "
            "in public.",
            "Son para <b>, que se cobra una vieja deuda en favores y no en monedas. <reason> "
            "Si alguien se fija, quedarán mal ((los dos|las dos)); si <a> se niega, <b> puede "
            "reclamar la deuda en público.",
        ),
    ),
    ("rivalry", True): (
        (
            "<a> and <b> have not spoken since the last market day, and each tells it differently.",
            "<a> y <b> no se hablan desde el último día de mercado, y cada cual lo cuenta a su "
            "manera.",
            "The quarrel is real but smaller than it looks, and somebody who profits from it "
            "keeps it alive with stories carried to both sides. Reconcile them and lose a "
            "useful informant; fan it and one of them will do something rash.",
            "La disputa es real, pero menor de lo que parece, y alguien a quien le conviene la "
            "mantiene viva llevando cuentos de una casa a la otra. Con la paz se pierde a un "
            "informante útil; si la disputa se aviva, <a> o <b> cometerá una imprudencia.",
        ),
        (
            "Whenever <a> proposes something, <b> proposes the opposite, and people have "
            "started betting on it.",
            "Cuando <a> propone algo, <b> propone lo contrario, y ya hay quien apuesta por ello.",
            "Beneath the habit there is a real grievance. <reason> Whoever settles that will "
            "have both as friends; whoever uses it will have both as enemies.",
            "Bajo la costumbre hay un agravio real. <reason> Quien lo resuelva se ganará la "
            "amistad de <a> y de <b>; quien lo aproveche, su enemistad.",
        ),
    ),
    ("rivalry", False): (
        (
            "<a> has started to miss public gatherings that {he|she} never used to miss.",
            "<a> ha empezado a faltar a reuniones públicas a las que antes no faltaba nunca.",
            "<a> avoids the places where <b> is likely to appear. The quarrel is private and "
            "bitter, and neither wants it known because both depend on the same people; a "
            "public clash would force everyone to take sides.",
            "<a> evita los lugares donde puede aparecer <b>. La disputa es privada y amarga, y "
            "nadie más debe saberlo, porque <a> y <b> dependen de la misma gente; un choque "
            "público obligaría a todos a tomar partido.",
        ),
        (
            "Two of <a>'s oldest friends were left off the guest list this season, with no "
            "reason given.",
            "A dos de los amigos más antiguos de <a> los han dejado fuera de la lista de "
            "invitados esta temporada, sin dar motivo.",
            "They sided with <b> in a quarrel that few know about, and <a> cut them off. <b> "
            "is quietly gathering those <a> has dropped. Win them over and you will hear both "
            "versions.",
            "Se pusieron del lado de <b> en una disputa que pocos conocen, y <a> rompió con "
            "ellos. <b> va reuniendo en silencio a los que <a> ha dejado atrás. Quien se los "
            "gane oirá las dos versiones.",
        ),
    ),
    ("love", True): (
        (
            "<a> and <b> are seen together so often that the neighbours have stopped counting.",
            "A <a> y a <b> se les ve ((juntos|juntas)) tan a menudo que los vecinos ya han "
            "perdido la cuenta.",
            "It is true, and it makes life harder for both: each has duties and a name to "
            "keep, and the bond puts them at risk. A rival may use it against them; a friend "
            "may cover for them.",
            "Es cierto, y les complica la vida: tienen obligaciones y un buen nombre que "
            "cuidar, y la relación los pone en juego. Un rival puede usarlo en su contra; un "
            "amigo puede cubrirles las espaldas.",
        ),
        (
            "There is talk that <a> and <b> will announce something before the next feast.",
            "Se dice que <a> y <b> darán una noticia antes de la próxima fiesta.",
            "Both mean it, but something stands in the way: a duty, a family or a promise made "
            "earlier. Nothing will be announced unless somebody removes the obstacle, and "
            "somebody would rather it were not removed.",
            "Lo quieren de verdad, pero algo se interpone: un deber, una familia o una promesa "
            "anterior. No se anunciará nada si nadie aparta el obstáculo, y hay quien prefiere "
            "que no se aparte.",
        ),
    ),
    ("love", False): (
        (
            "<a> has taken to going home the long way, and comes back with a smile that "
            "{he|she} does not explain.",
            "A <a> se le ve volver a casa por el camino largo, con una sonrisa que no explica.",
            "<a> is seeing <b>, and both want it private for reasons of their own. A leak "
            "would cost one of them more than gossip: whoever learns it holds something "
            "precious to both.",
            "<a> se ve con <b>, y tienen sus razones para guardarlo en secreto. Si se supiera, "
            "les costaría algo más que habladurías: quien lo descubra tendrá en sus manos algo "
            "muy valioso para <a> y para <b>.",
        ),
        (
            "A letter for <a> arrives every week in the same careful hand, and <a> burns it "
            "after reading.",
            "Cada semana llega una carta para <a>, siempre con la misma letra cuidada, y <a> "
            "la quema después de leerla.",
            "The letters are from <b>, who signs nothing. If one falls into other hands, "
            "whoever holds it has a lever on both; if the hand is recognised, the whole "
            "settlement will know.",
            "Las cartas son de <b>, que no firma nada. Si una cayera en otras manos, quien la "
            "tuviera tendría con qué presionar a <a> y a <b>; si se reconociera la letra, lo "
            "sabría todo el lugar.",
        ),
    ),
    ("loyalty", True): (
        (
            "<a> has defended <b> in every argument for years, even when it cost {him|her}.",
            "<a> lleva años defendiendo a <b> en todas las discusiones, incluso cuando le ha "
            "costado caro.",
            "The loyalty is real and old. <reason> <b> knows how much <a> would give and has "
            "begun to ask for more than is fair. If <a> sees it, the loyalty will break hard; "
            "if <b> asks for something truly wrong, <a> will do it.",
            "La lealtad es real y antigua. <reason> <b> sabe cuánto daría <a> y ha empezado a "
            "pedir más de lo justo. Si <a> se da cuenta, la lealtad se romperá con violencia; "
            "si <b> pide algo muy injusto, <a> lo hará.",
        ),
        (
            "Offers have come to <a> from elsewhere, and <a> keeps refusing them for <b>'s sake.",
            "<a> ha recibido ofertas de fuera y las rechaza una tras otra por no dejar a <b>.",
            "Three offers so far, the last from someone who knows exactly whom to approach. "
            "<a> has not told <b>. If <b> learns it, [he|she] will be moved; if the other side "
            "learns that the price is not money, they will find it.",
            "Van tres ofertas, la última de alguien que sabe muy bien a quién dirigirse. <a> "
            "no se lo ha contado a <b>. Si <b> se entera, se emocionará; si la otra parte "
            "descubre que el precio no es el dinero, lo encontrará.",
        ),
    ),
    ("loyalty", False): (
        (
            "<a> stood up for somebody whom nobody expected {him|her} to defend, and would not "
            "say why when asked.",
            "<a> salió en defensa de alguien a quien nadie esperaba que defendiera, y no quiso "
            "explicar por qué.",
            "It was <b>, or somebody <b> cares about, and the loyalty behind it has never been "
            "made public. <reason> <a> would do anything for [him|her] except admit it. Press "
            "<a> and the secret comes out; press <b> and <a> will come running.",
            "Era <b>, o alguien a quien <b> aprecia, y la lealtad que hay detrás nunca se ha "
            "hecho pública. <reason> <a> haría cualquier cosa por [él|ella], salvo admitirlo. "
            "Si se presiona a <a>, el secreto saldrá a la luz; si se presiona a <b>, <a> "
            "acudirá corriendo.",
        ),
        (
            "<a> has turned down three offers elsewhere, always saying that it is a private "
            "matter.",
            "<a> ha rechazado tres ofertas de fuera, siempre diciendo que es un asunto privado.",
            "The private matter is <b>: <a> will not leave while <b> needs {him|her}, and says "
            "nothing so that nobody can use it. Offer <b> a better life far from here and <a> "
            "will go along; threaten <b> and <a> will break cover.",
            "El asunto privado es <b>: <a> no se irá mientras <b> {lo|la} necesite, y calla "
            "para que nadie lo aproveche. Si a <b> le ofrecen una vida mejor lejos de aquí, "
            "<a> se irá también; si alguien amenaza a <b>, <a> dará la cara.",
        ),
    ),
    ("old_grudge", True): (
        (
            "<a> and <b> still cross the street to avoid each other, and everybody has an "
            "opinion about who should give way.",
            "<a> y <b> aún cruzan la calle para no encontrarse, y todo el mundo opina sobre "
            "quién debería ceder.",
            "They remember perfectly. <reason> Neither will make the first move. Whoever "
            "brings them to one table earns a favour from both; whoever picks a side inherits "
            "the quarrel.",
            "No han olvidado nada. <reason> Nadie dará el primer paso. Quien consiga sentar a "
            "<a> y a <b> a la misma mesa se ganará el favor de ((los dos|las dos)); quien tome "
            "partido heredará la disputa.",
        ),
        (
            "Every year at the same feast <a> and <b> sit at opposite ends and leave before "
            "the toast.",
            "Cada año, en la misma fiesta, <a> y <b> se sientan en extremos opuestos y se van "
            "antes del brindis.",
            "The old injury has never healed, and this year somebody has decided to use it: "
            "that person wants them both at the same table for reasons of their own. Go along "
            "and you serve that plan; refuse and the feud stays frozen.",
            "La vieja herida nunca se ha cerrado, y este año alguien ha decidido aprovecharla: "
            "quiere que <a> y <b> compartan mesa, por motivos propios. Quien le siga el juego "
            "servirá a su plan; si nadie lo hace, la enemistad sigue congelada.",
        ),
    ),
    ("old_grudge", False): (
        (
            "<a> goes pale whenever a certain name is mentioned, and changes the subject.",
            "<a> se queda {pálido|pálida} cuando alguien menciona cierto nombre, y cambia de tema.",
            "The name is <b>. Long ago something happened that <a> has never forgiven nor "
            "mentioned, and <b> may not even know. Whoever gets <a> to speak will learn why, "
            "and will hold something over both.",
            "El nombre es <b>. Hace mucho ocurrió algo que <a> nunca ha perdonado ni contado, "
            "y puede que <b> ni lo sepa. Quien consiga que <a> hable sabrá por qué, y tendrá "
            "algo contra ((los dos|las dos)).",
        ),
        (
            "<a> has been buying back, piece by piece, something that once belonged to "
            "{his|her} family, and will not say from whom.",
            "<a> lleva tiempo recomprando, pieza a pieza, algo que fue de su familia, y no "
            "dice a quién.",
            "From <b>, who took it long ago and sells slowly to enjoy it. The last piece is "
            "the one that matters, and <b> knows it. Help <a> and make an enemy; warn <b> and "
            "the last piece vanishes.",
            "A <b>, que se lo quedó hace mucho y vende despacio para disfrutarlo. La última "
            "pieza es la que importa, y <b> lo sabe. Ayudar a <a> supone ganarse un enemigo; "
            "avisar a <b> hará desaparecer la última pieza.",
        ),
    ),
    ("blackmail", False): (
        (
            "<a> has begun to decide in ways that favour somebody else, against everything "
            "{he|she} used to say, and sleeps badly.",
            "<a> ha empezado a decidir de un modo que favorece a otro, contra todo lo que "
            "decía antes, y duerme mal.",
            "<b> holds something over <a>, and <a> yields because the alternative is worse. "
            "One more demand and <a> will break down or strike back. Expose <b> and <a> is "
            "free and grateful; clumsy help will make <b> publish it.",
            "<b> tiene algo contra <a>, y <a> cede porque la alternativa es peor. Una "
            "exigencia más y <a> se vendrá abajo o devolverá el golpe. Si se descubre a <b>, "
            "<a> quedará {libre y agradecido|libre y agradecida}; una ayuda torpe hará que <b> "
            "lo publique.",
        ),
        (
            "<a> was seen leaving a purse in a place nobody would think of, and returning "
            "empty-handed.",
            "Vieron a <a> dejar una bolsa en un lugar en el que nadie pensaría, y volver con "
            "las manos vacías.",
            "It is a payment to <b>, who asks for money while the threat lasts and for favours "
            "when money runs out. Watch the place and you will see who collects; the day <a> "
            "stops paying, <b> will talk.",
            "Es un pago a <b>, que pide dinero mientras dure la amenaza y favores cuando se "
            "acabe el dinero. Quien vigile el lugar verá quién recoge; el día que <a> deje de "
            "pagar, <b> hablará.",
        ),
    ),
    ("shared_secret", False): (
        (
            "<a> falls silent whenever a certain night of last year is mentioned.",
            "<a> se queda en silencio cada vez que alguien menciona cierta noche del año pasado.",
            "<a> and <b> share what happened that night. <reason> Each depends on the other's "
            "silence, and if one speaks both fall. Whoever gets one of them drunk or desperate "
            "may learn it.",
            "<a> y <b> saben lo que pasó aquella noche. <reason> Dependen de su mutuo "
            "silencio: si <a> habla, <b> cae también, y al revés. Quien consiga que <a> o <b> "
            "beba de más podrá enterarse.",
        ),
        (
            "<a> keeps a key to a locked place that nobody has ever seen opened.",
            "<a> guarda la llave de un lugar cerrado que nadie ha visto abrir.",
            "<a> and <b> use it to meet, and what is inside binds them. <reason> If somebody "
            "forces the lock, both will say it was always empty.",
            "<a> y <b> lo usan para verse, y lo que hay dentro es cosa de ((los dos|las dos)). "
            "<reason> Si alguien fuerza la cerradura, dirán que siempre estuvo vacío.",
        ),
    ),
}

# The second template of the kinds that are always secret
RELATIONS_B: dict[str, Texts] = {
    "blackmail": (
        (
            "<a> has stopped going to the place {he|she} used to visit every week, and no one "
            "has been told why.",
            "<a> ha dejado de ir al sitio que visitaba cada semana, y a nadie le han dicho por "
            "qué.",
            "<b> asked for it as part of a price. <reason> <a> obeys to keep the rest quiet. "
            "Whoever offers <a> a way out without exposing the secret will gain a loyal ally.",
            "<b> lo pidió como parte de un precio. <reason> <a> obedece para que lo demás siga "
            "callado. Quien ofrezca a <a> una salida sin exponer el secreto ganará un aliado "
            "leal.",
        ),
        (
            "Somebody has slipped a note under <a>'s door twice this month, and <a> has had "
            "the locks changed.",
            "Alguien ha dejado una nota bajo la puerta de <a> dos veces este mes, y <a> ha "
            "cambiado las cerraduras.",
            "The notes are from <b>, and changing the locks will not stop them. <a> is close "
            "to doing something desperate. Help in time and <a> talks; arrive late and the "
            "settlement will be asked to choose a side.",
            "Las notas son de <b>, y cambiar las cerraduras no las detendrá. <a> está a punto "
            "de hacer algo desesperado. Si se le ayuda a tiempo, hablará; si se llega tarde, "
            "el lugar tendrá que tomar partido.",
        ),
    ),
    "shared_secret": (
        (
            "<a> answers every question about last winter with another question.",
            "<a> responde con otra pregunta a cualquier pregunta sobre el invierno pasado.",
            "<a> and <b> agreed on what to say, and both keep to it. <reason> The story has "
            "one weak point, and each fears the other will crack there first.",
            "<a> y <b> acordaron qué decir, y se atienen a ello. <reason> La historia tiene un "
            "punto débil: <a> teme que <b> ceda ahí, y <b> teme lo mismo de <a>.",
        ),
        (
            "<a> burned something in the yard last week, and the smoke smelled of old paper.",
            "<a> quemó algo en el patio la semana pasada, y el humo olía a papel viejo.",
            "It was proof of what <a> and <b> share. <reason> There was a second copy, and <b> "
            "has it. Find it first and you hold them both; tell either and the other will hear "
            "before nightfall.",
            "Era la prueba de lo que comparten <a> y <b>. <reason> Había una segunda copia, y "
            "la tiene <b>. Quien la encuentre primero tendrá en sus manos a <a> y a <b>; y lo "
            "que se le cuente a <a> lo sabrá <b> antes del anochecer.",
        ),
    ),
}

ROLES: dict[str, Texts] = {
    "ruler": (
        (
            "The lights in <a>'s window burn until dawn, and the household says nothing.",
            "La luz de la ventana de <a> no se apaga hasta el alba, y en la casa nadie dice nada.",
            "<a> sleeps little because {he|she} wants to <motive>, and every decision is "
            "weighed against it. A petitioner who touches that wish will be heard; one who "
            "ignores it will wait forever.",
            "<a> duerme poco porque quiere <motive>, y cada decisión se sopesa con ese deseo. "
            "Quien toque ese punto será escuchado; quien lo ignore esperará en vano.",
        ),
        (
            "People say <a> no longer receives petitioners on market day and sends a steward "
            "instead.",
            "Dicen que <a> ya no recibe a los solicitantes el día de mercado y manda en su "
            "lugar a un administrador.",
            "<a> is not hiding: {he|she} is busy with what {he|she} most wants, which is to "
            "<motive>. The steward is a stopgap, and petitions that pile up will go to "
            "somebody else, since there is always someone willing.",
            "<a> no se esconde: está {ocupado|ocupada} en lo que más desea, que es <motive>. "
            "El administrador es un parche, y las peticiones que se acumulen irán a parar a "
            "otra persona, pues siempre hay alguien dispuesto.",
        ),
    ),
    "councillor": (
        (
            "At the last council meeting <a> spoke for the first time in a year, and the "
            "others fell silent.",
            "En la última reunión del consejo <a> habló por primera vez en un año, y los demás "
            "callaron.",
            "<a> will no longer stay quiet: {he|she} wants to <motive> and has begun to count "
            "votes. The rest do not yet know whether to fear or to follow. Whoever is courted "
            "first will name a price.",
            "<a> ya no se quedará {callado|callada}: quiere <motive> y ha empezado a contar "
            "votos. Los demás aún no saben si temer o seguir. Quien sea cortejado primero "
            "pondrá precio.",
        ),
        (
            "They say a seat on the council will change hands soon, and <a> is seen in new "
            "company.",
            "Dicen que un puesto del consejo cambiará pronto de manos, y a <a> se le ve en "
            "compañía nueva.",
            "Nothing is certain, but <a> is sounding out support to <motive>, and the new "
            "company is part of it. If the seat does change hands, the balance of the council "
            "moves with it.",
            "Nada es seguro, pero <a> está tanteando apoyos para <motive>, y la compañía nueva "
            "forma parte de ello. Si el puesto cambia de manos, el equilibrio del consejo se "
            "moverá con él.",
        ),
    ),
    "informal_leader": (
        (
            "When a quarrel breaks out in the street, people send for <a> before they send for "
            "anyone with a title.",
            "Cuando estalla una disputa en la calle, mandan llamar a <a> antes que a nadie con "
            "título.",
            "<a> holds no office and has never wanted one, but {he|she} wants to <motive>, and "
            "the goodwill of the street is the lever. Those who fall out with <a> find doors "
            "closed without anybody saying why.",
            "<a> no ocupa cargo alguno ni lo ha querido, pero quiere <motive>, y la buena "
            "voluntad de la calle es su palanca. A quienes se enemistan con <a> se les cierran "
            "las puertas sin que nadie diga por qué.",
        ),
        (
            "Three families have asked <a> to speak for them, and <a> has said neither yes nor no.",
            "Tres familias han pedido a <a> que hable en su nombre, y <a> no ha dicho ni sí ni no.",
            "<a> is weighing it against {his|her} own wish to <motive>. Speak for them and "
            "{he|she} gains weight but must carry their quarrel; refuse and the three will "
            "look for a worse spokesperson.",
            "<a> lo sopesa frente a su deseo de <motive>. Si habla en su nombre, ganará peso "
            "pero cargará con su disputa; si se niega, las tres familias buscarán a alguien "
            "peor.",
        ),
    ),
    "law": (
        (
            "Whoever was last arrested here was let go the same night, and the watch will not "
            "say why.",
            "A quien detuvieron la última vez lo soltaron esa misma noche, y la guardia no "
            "quiere decir por qué.",
            "<a> let the prisoner go, and the reason is bound up with what {he|she} wants "
            "most: to <motive>. The charge would have exposed the wrong person, or a matter "
            "better left closed. If it is reopened, not everybody will stand by {him|her}.",
            "<a> soltó al detenido, y el motivo tiene que ver con lo que más desea: <motive>. "
            "La acusación habría dejado al descubierto a la persona equivocada, o un asunto "
            "mejor cerrado. Si se reabre el caso, no todos respaldarán a <a>.",
        ),
        (
            "<a> has begun to walk the rounds alone, at hours when nobody expects {him|her}.",
            "<a> ha empezado a hacer las rondas {solo|sola}, a horas en que nadie {lo|la} espera.",
            "<a> is looking for something and suspects somebody in the watch, so {he|she} "
            "wants no witnesses; at the same time {he|she} wants to <motive>. A solitary "
            "patrol is an invitation to trouble, and somebody has noticed.",
            "<a> busca algo y sospecha de alguien de la guardia, así que no quiere testigos; "
            "al mismo tiempo quiere <motive>. Una ronda en solitario invita a los problemas, y "
            "alguien se ha dado cuenta.",
        ),
    ),
    "officer": (
        (
            "The garrison says <a> has been drilling a handful of soldiers apart from the rest.",
            "En la guarnición dicen que <a> entrena aparte a un puñado de soldados.",
            "<a> is shaping a loyal core because {he|she} wants to <motive>, and does not "
            "trust the orders from above to allow it. If the commander learns of it, it counts "
            "as insubordination; if the core grows, as something worse.",
            "<a> forma un núcleo leal porque quiere <motive>, y no se fía de que las órdenes "
            "de arriba lo permitan. Si el mando se entera, será insubordinación; si el núcleo "
            "crece, algo peor.",
        ),
        (
            "<a> was heard arguing behind a closed door, and was on duty the next morning as "
            "if nothing had happened.",
            "Oyeron a <a> discutir tras una puerta cerrada, y a la mañana siguiente estaba de "
            "servicio como si nada.",
            "<a> argued over what {he|she} wants most, to <motive>, and lost. The loss was "
            "bitter, and bitter officers sell their silence. Offer <a> a way to win and you "
            "gain a loyal soldier.",
            "<a> discutió por lo que más quiere, <motive>, y perdió. Fue una derrota amarga, y "
            "los oficiales amargados venden su silencio. Quien ofrezca a <a> un modo de ganar "
            "se hará con un soldado leal.",
        ),
    ),
    "worship": (
        (
            "The faithful say <a> has changed the order of the service, and nobody dares ask why.",
            "Los fieles dicen que <a> ha cambiado el orden del oficio, y nadie se atreve a "
            "preguntar por qué.",
            "<a> wants to <motive>, and the new order serves that aim. Some elders see heresy, "
            "others relief. If the change stands, a rival of the faith will use it; if it is "
            "undone, <a> will lose the faithful's trust.",
            "<a> quiere <motive>, y el nuevo orden sirve a ese fin. Algunos mayores ven "
            "herejía y otros alivio. Si el cambio se mantiene, un rival de la fe lo "
            "aprovechará; si se deshace, <a> perderá la confianza de los fieles.",
        ),
        (
            "<a> gave away more this winter than the offerings could cover, and the alms box "
            "has not been counted.",
            "<a> ha repartido este invierno más de lo que cubrían las ofrendas, y nadie ha "
            "contado la caja de limosnas.",
            "<a> pays the difference from {his|her} own purse, because {he|she} wants to "
            "<motive> and sees no other way. The purse is nearly empty. Help quietly and "
            "{he|she} will remember it; leave it and {he|she} will accept help from worse "
            "hands.",
            "<a> paga la diferencia de su bolsillo, porque quiere <motive> y no ve otra "
            "manera. El bolsillo está casi vacío. Quien ayude con discreción contará con su "
            "gratitud; si nadie lo hace, <a> aceptará ayuda de peores manos.",
        ),
    ),
    "keeper": (
        (
            "Those who go to <p> say <a> has started closing early, and gives no reason.",
            "Quienes frecuentan <p> dicen que <a> ha empezado a cerrar temprano, sin dar motivo.",
            "<a> closes early to spend the evenings on what {he|she} most wants, which is to "
            "<motive>. The place loses custom and a rival has noticed. Whoever finds help for "
            "the counter, or brings the custom back, will be remembered.",
            "<a> cierra temprano para dedicar las tardes a lo que más desea, que es <motive>. "
            "El negocio pierde clientela y un rival se ha dado cuenta. Quien encuentre a "
            "alguien que atienda por las tardes, o recupere la clientela, contará con su "
            "gratitud.",
        ),
        (
            "Somebody has been leaving things at <p> at night, and <a>, who runs it, pretends "
            "not to see.",
            "Alguien deja cosas en <p> por la noche, y <a>, al frente del negocio, finge no verlo.",
            "<a> knows who it is and accepts the gifts because {he|she} wants to <motive>, and "
            "they help. The giver expects something in return and has not yet said what. "
            "Whoever finds out first will have a say in it.",
            "<a> sabe quién es y acepta los regalos porque quiere <motive>, y le ayudan. Quien "
            "los deja espera algo a cambio y aún no ha dicho qué. Quien lo descubra primero "
            "tendrá voz en ello.",
        ),
    ),
}

JOINS: dict[str, Texts] = {
    "leader_and_ruler": (
        (
            "People say <f> is waiting for <b> to make a mistake.",
            "Dicen que <f> espera a que <b> cometa un error.",
            "It is not true that <f> wants to topple anyone: it wants to <goal>, and for that "
            "it needs a decision from <b>, who has not yet made up {his|her} mind. Whoever "
            "reaches <b> first will shape that decision, and <a> knows it.",
            "No es cierto que <f> quiera derribar a nadie: quiere <goal>, y para ello necesita "
            "una decisión de <b>, que aún no se ha decidido. Quien llegue antes a <b> moldeará "
            "esa decisión, y <a> lo sabe.",
        ),
        (
            "<a>, who leads <f>, was seen leaving <b>'s house by the kitchen door.",
            "Vieron a <a>, que dirige <f>, salir de casa de <b> por la puerta de la cocina.",
            "<a> went to ask a favour for <f>: to <goal>. <b> said neither yes nor no, and the "
            "rumour that they are in league is the best thing that could happen to <f>, so <a> "
            "does not deny it. A denial from <b> would undo it.",
            "<a> fue a pedir un favor para <f>: <goal>. <b> no dijo ni sí ni no, y el rumor de "
            "que están conchabados es lo mejor que podía pasarle a <f>, así que <a> no lo "
            "desmiente. Un desmentido de <b> lo desharía.",
        ),
    ),
    "member_place": (
        (
            "Members of <f> are seen at <p> every evening, whatever the weather.",
            "Cada tarde se ve a miembros <f_de> en <p>, haga el tiempo que haga.",
            "<a> belongs to <f> and runs <p>, and the evening meetings serve its aim: to "
            "<goal>. The place is a convenient front. If it closes or changes hands, <f> must "
            "find another, and its rivals would be glad.",
            "<a> pertenece a <f> y lleva <p>, y las reuniones de la tarde sirven a su fin: "
            "<goal>. El local es una tapadera cómoda. Si cierra o cambia de manos, <f> tendrá "
            "que buscar otro, y sus rivales se alegrarían.",
        ),
        (
            "A new lock was fitted to a back room of <p> and nobody will say who has the key.",
            "Han puesto una cerradura nueva a una trastienda <p_de> y nadie dice quién tiene "
            "la llave.",
            "The key is held by <a>, who runs <p> and belongs to <f>; the room holds what <f> "
            "needs for its aim: to <goal>. A burglar would find something valuable and "
            "something dangerous; a friend would be asked to keep watch.",
            "La llave la tiene <a>, que lleva <p> y pertenece a <f>; la sala guarda lo que <f> "
            "necesita para su fin: <goal>. Un ladrón encontraría algo valioso y algo "
            "peligroso; a un amigo le pedirían que vigile.",
        ),
    ),
    "two_families": (
        (
            "People watch the <fam_a> and <fam_b> households: when one has a guest, the other "
            "knows within the hour.",
            "La gente vigila a las familias <fam_a> y <fam_b>: cuando una tiene un invitado, "
            "la otra lo sabe en menos de una hora.",
            "Each family keeps a servant who reports to the other, and each believes it is the "
            "only one that listens. The tie between <a> and <b> is known to all, but not what "
            "each asks of the other in private. Use the servants to carry a message, or turn "
            "them to carry a lie.",
            "Cada familia tiene un criado que informa a la otra, y cada una cree ser la única "
            "que escucha. El vínculo entre <a> y <b> lo conoce todo el mundo, pero no lo que "
            "cada cual le pide al otro en privado. Los criados servirían para hacer llegar un "
            "mensaje, o una mentira si alguien se los gana.",
        ),
        (
            "Both the <fam_a> and the <fam_b> families sent a gift to the same feast, and "
            "everybody has an opinion about which was better.",
            "Las familias <fam_a> y <fam_b> mandaron un regalo a la misma fiesta, y todo el "
            "mundo tiene una opinión sobre cuál fue mejor.",
            "The gifts were a message between <a> and <b>, and only they understood it. If a "
            "third party reads it right, it holds the key to both families; if it reads it "
            "wrong, it may cause a quarrel between them.",
            "Los regalos eran un mensaje entre <a> y <b>, y nadie más lo entendió. Si un "
            "tercero lo interpreta bien, tendrá la llave de ambas familias; si lo interpreta "
            "mal, puede provocar un enfrentamiento entre ellas.",
        ),
    ),
}


# Rumours about the relations between two people (see ``hooks.society_blocks``).
#
# One block for each (kind, known) of ``hooks.society_people.RELATIONS``. For a secret relation the
# rumour names only ``<a>`` and the truth names ``<b>``; ``<reason>`` is the stored reason, a whole
# sentence that names both people, so the lines around it must fit any reason of the kind.

RELATIONS_4: dict[tuple[str, bool], list[Text]] = {}

RELATIONS_4[("alliance", True)] = block(
    """
<a> and <b> bought a cart between them, and by now nobody can say whose it is. || <a> y <b> compraron un carro entre los dos, y a estas alturas nadie sabe de quién es. || It is true, and the cart is only the part that shows: they share a purse, and each can empty it without asking. So far neither has, but whoever is owed by one is in practice owed by both. Offer a very good price for the cart and see which of them answers first. || Es cierto, y el carro es solo la parte visible: comparten una bolsa y cualquiera de los dos puede vaciarla sin preguntar. Hasta ahora ninguno lo ha hecho, pero a quien le debe uno le deben, en la práctica, ((los dos|las dos)). Quien ofrezca un precio muy bueno por el carro verá cuál de ellos responde primero.
When <a> is called to answer for something, <b> is always found in the front row. || Cuando llaman a <a> a dar cuentas de algo, <b> siempre está sentad[o|a] en primera fila. || Half true. <b> comes to listen, not to defend: [he|she] is collecting every word <a> says so that nobody can twist it later. <a> is grateful and does not know that <b> writes it all down. If those notes are read by the wrong person, they prove the alliance and a good deal more. || En parte. <b> va a escuchar, no a defender: recoge cada palabra de <a> para que luego nadie pueda tergiversarla. <a> lo agradece y no sabe que <b> lo anota todo. Si esas notas las lee quien no debe, probarán la alianza y bastante más.
Whoever offends <a> finds <b> at the door next morning, and the other way round. || Quien ofende a <a> encuentra a <b> en su puerta a la mañana siguiente, y al revés. || It is true, and it is a rule between them rather than a feeling: each has sworn to answer for the other's grievances without asking whether they are fair. A clever enemy could stage an offence against one to draw the other into the open. || Es cierto, y es una regla entre ellos más que un sentimiento: cada cual ha jurado responder por los agravios del otro sin preguntar si son justos. Un enemigo astuto podría fingir una ofensa a uno para sacar al otro a la luz.
<a> and <b> paid for a feast for the whole street, and neither will say whose idea it was. || <a> y <b> costearon una fiesta para toda la calle, y ninguno quiere decir de quién fue la idea. || Both wanted a crowd to see them together before a decision that needs the street's goodwill. The feast was cheap compared with what they hope to win. If it goes badly, the decision will go badly too. || Los dos querían que mucha gente los viera ((juntos|juntas)) antes de una decisión que necesita la buena voluntad de la calle. La fiesta salió barata comparada con lo que esperan ganar. Si sale mal, la decisión saldrá mal también.
A debt collector who knocked on <a>'s door was turned away by <b>, who happened to be passing. || Un cobrador que llamó a la puerta de <a> fue despachado por <b>, que pasaba por allí. || <b> was not passing: [he|she] was waiting. They have agreed that an attack on the purse of one is met by both. The collector has gone to tell those who sent him, and they will come back with more patience or with other friends. || <b> no pasaba por allí: esperaba. Han acordado que un ataque a la bolsa de uno lo responden los dos. El cobrador ha ido a contárselo a quienes lo enviaron, y volverán con más paciencia o con otros amigos.
<a> and <b> never sit on the same side of the table when something is put to the vote, and yet always vote alike. || <a> y <b> no se sientan nunca en el mismo lado de la mesa cuando hay votación, y aun así votan siempre igual. || They do it on purpose so that nobody calls them a bloc: the seats are the show and the votes are the plan. Whoever sits between them hears everything they decide; whoever offers one of them a price finds that the other has already refused it. || Lo hacen a propósito para que nadie hable de un bloque: los asientos son la función y los votos son el plan. Quien se siente entre ellos oirá todo lo que deciden; a quien ofrezca un precio a uno le dirán que el otro ya lo ha rechazado.
<a> and <b> have stopped borrowing from anybody else, and the lenders are puzzled. || <a> y <b> han dejado de pedir prestado a nadie más, y los prestamistas están desconcertados. || They lend to each other for nothing, and have done so long enough that a third purse is no longer needed. The lenders want to know what the two are saving for. So do others. || Se prestan el uno al otro sin cobrar, y llevan tanto tiempo haciéndolo que ya no necesitan una tercera bolsa. Los prestamistas quieren saber para qué ahorran. Y no son los únicos.
Each of <a> and <b> has a key to the other's house, they say, and uses it. || Dicen que <a> y <b> tienen cada uno la llave de la casa del otro, y que la usan. || False in the detail and true in the spirit: they have no keys, but each knows where the other hides the spare, and has used it in an emergency. A thief who learns those hiding places learns the best-guarded houses of the quarter. || Falso en el detalle y cierto en el fondo: no tienen llaves, pero cada cual sabe dónde esconde la de repuesto el otro, y la ha usado en una urgencia. Un ladrón que descubra esos escondites conocerá las casas mejor guardadas del barrio.
""",
)

RELATIONS_4[("alliance", False)] = block(
    """
<a> leaves a lamp in the window on certain nights and puts it out before the watch passes. || <a> deja una lámpara en la ventana ciertas noches y la apaga antes de que pase la ronda. || The lamp is a signal for <b>: lit means come, dark means stay away. Neither wants the watch to ask who answers it. Put out the lamp at the wrong moment and you will see <b> arrive anyway, to find out why. || La lámpara es una señal para <b>: encendida significa que venga, apagada que no se acerque. Ninguno quiere que la ronda pregunte quién responde. Quien apague la lámpara en mal momento verá llegar a <b> de todos modos, a averiguar qué pasa.
<a> has begun to buy two of everything, and gives one away without saying to whom. || <a> ha empezado a comprar dos de todo y regala uno sin decir a quién. || The second one goes to <b>, who cannot be seen shopping from <a>'s sellers. Each supplies the other with what the other's trade refuses to sell. Ask the sellers and you learn that the orders always arrive in matching pairs. || El segundo va para <b>, a quien no conviene que vean comprando a los proveedores de <a>. Cada uno surte al otro de lo que el gremio del otro se niega a vender. Quien pregunte a los vendedores sabrá que los pedidos siempre llegan por parejas.
A boy was paid a coin by <a> to carry an empty basket to a house across the settlement and to say nothing about it. || <a> pagó una moneda a un chico para que llevara una cesta vacía a una casa al otro lado del lugar y no dijera nada. || The basket was not empty: it held a message folded into the wicker, for <b>. They use children because nobody listens to them. Catch the boy and you hold the thread of an alliance that neither would admit. || La cesta no estaba vacía: llevaba un mensaje doblado entre el mimbre, para <b>. Usan a los niños porque nadie les presta atención. Quien atrape al chico tendrá el hilo de una alianza que ninguno de los dos admitiría.
<a> was seen talking to a hooded figure at the edge of the settlement, and both parted in different directions. || Vieron a <a> hablando con una figura encapuchada a las afueras, y cada cual se fue por su lado. || The figure was <b>, who cannot be seen with <a> by daylight. Each brings to the meeting what the other lacks: news for one, a favour for the other. A watcher who follows the wrong one learns nothing; one who follows both learns everything. || La figura era <b>, a quien no conviene que vean con <a> a plena luz. Cada cual lleva a la cita lo que le falta al otro: noticias uno, un favor el otro. Quien siga al equivocado no sabrá nada; quien siga a los dos lo sabrá todo.
<a> has taught a child a little rhyme and asked the child to sing it under a certain window. || <a> ha enseñado una cancioncilla a un niño y le ha pedido que la cante bajo cierta ventana. || The rhyme is a password between <a> and <b>, and the window is <b>'s. When it is sung, <b> knows that <a> is on the way with news. If somebody else teaches the child a second stanza, the alliance gets a false message. || La cancioncilla es una contraseña entre <a> y <b>, y la ventana es la de <b>. Cuando suena, <b> sabe que <a> va de camino con noticias. Si alguien enseña al niño una segunda estrofa, la alianza recibirá un mensaje falso.
<a> has arrived late to the same gathering three times, each time with mud on the boots from the same side of the settlement. || <a> ha llegado tarde tres veces a la misma reunión, siempre con barro en las botas del mismo lado del lugar. || <a> comes from <b>'s house by the back path, where the two settle in private what they will say in public. They disagree out loud on purpose. Mud, a path and a late hour are all it takes to guess the pact. || <a> viene de casa de <b> por el sendero de atrás, donde acuerdan a solas lo que dirán en público. Discrepan en voz alta a propósito. Con el barro, el sendero y la hora tardía basta para adivinar el pacto.
<a> was heard ordering supper for two in a locked room, and told the cook not to ask. || Oyeron a <a> encargar una cena para dos en una sala cerrada, y decirle a quien cocina que no pregunte. || The second plate is for <b>, who comes in through the yard after dark. They talk for hours and leave nothing on the table. The cook knows more than {he|she} says and could be bought, or frightened, into telling. || El segundo plato es para <b>, que entra por el patio cuando ya es de noche. Hablan durante horas y no dejan nada en la mesa. Quien cocina sabe más de lo que dice y podría contarlo si le pagan o le asustan.
Whenever a rival of <a> has a small setback, <a> is the first to send a kind word, and some find the timing odd. || Cada vez que un rival de <a> sufre un pequeño contratiempo, <a> es el primero en mandar unas palabras amables, y a algunos les extraña lo oportuno. || The timing is odd because <b> arranges the setbacks: a late delivery, a lost letter, a wheel that comes loose. <a> only sends the kind word, and truly has no part in the rest. Prove that, and <a> breaks with <b>; fail to, and the damage grows. || Resulta oportuno porque <b> arregla los contratiempos: una entrega que se retrasa, una carta que se pierde, una rueda que se suelta. <a> solo manda las palabras amables y no tiene parte en lo demás. Si se prueba, <a> romperá con <b>; si no, el daño irá a más.
""",
)

RELATIONS_4[("debt", True)] = block(
    """
<a> pays for every round when <b> is at the table, and <b> lets <a>. || <a> paga todas las rondas cuando <b> está en la mesa, y <b> se lo permite. || It is interest in kind. <reason> <a> thinks the rounds keep the account square, but <b> keeps another account, in which rounds count for nothing and favours for everything. The day <b> asks a favour, <a> will learn how large the debt really is. || Es un interés en especie. <reason> <a> cree que las rondas mantienen las cuentas al día, pero <b> lleva otra cuenta, en la que las rondas no valen nada y los favores lo valen todo. El día que <b> pida un favor, <a> sabrá lo grande que es de verdad la deuda.
It is said that <b>'s name is on the deed to <a>'s house, though <a> still lives in it. || Dicen que el nombre de <b> figura en la escritura de la casa de <a>, aunque <a> siga viviendo en ella. || The deed is only a guarantee. <reason> <b> has never claimed the house and says so loudly, which is what makes <a> uneasy. If the house changes hands for any reason, the guarantee goes with it. || La escritura es solo una garantía. <reason> <b> nunca ha reclamado la casa y lo repite en voz alta, que es lo que inquieta a <a>. Si la casa cambia de manos por la razón que sea, la garantía irá con ella.
<a> gives way to <b> on every narrow path, even on days when <b> is plainly in the wrong. || <a> cede el paso a <b> en todos los senderos estrechos, incluso los días en que <b> no lleva razón. || The courtesy is a habit of owing. <reason> <b> has stopped noticing it, which is why <a> has started to resent it. A small public humiliation of <b> would bring out whatever <a> has kept in. || La cortesía es la costumbre de deber. <reason> <b> ha dejado de darse cuenta, y por eso <a> ha empezado a resentirla. Una pequeña humillación pública de <b> sacaría lo que <a> lleva guardado.
<a> has promised <b> the best of next season's work, and half the settlement has already offered more for it. || <a> ha prometido a <b> lo mejor de su trabajo de la próxima temporada, y media población ya ha ofrecido más por ello. || The promise is the interest on the debt, and <a> cannot sell it elsewhere. <reason> A rival buyer who paid <b> off would get the work and a grateful <a>, or a resentful one, depending on how it was done. || La promesa es el interés de la deuda, y <a> no puede vendérselo a otro. <reason> Un comprador rival que pagara a <b> se llevaría el trabajo y un <a> agradecid{o|a}, o rencoros{o|a}, según cómo se hiciera.
Whenever <b> falls ill, <a> neglects everything to nurse [him|her], and people say it is love. || Cada vez que <b> enferma, <a> lo deja todo para cuidar[lo|la], y la gente dice que es amor. || It is not love but debt, and <a> has begun to wonder whether the nursing will ever be enough. <reason> <b> does nothing to correct the gossip, which hides the debt very well. || No es amor sino deuda, y <a> ha empezado a preguntarse si con los cuidados bastará alguna vez. <reason> <b> no hace nada por corregir los chismes, que ocultan muy bien la deuda.
<a> still carries the receipt for a debt that <b> forgave years ago, and shows it to anyone who asks. || <a> aún lleva encima el recibo de una deuda que <b> perdonó hace años, y se lo enseña a quien se lo pida. || The receipt is a false comfort: <b> forgave the debt only before witnesses who have since left. <reason> If <b> ever wants it back, the receipt will be worth exactly as much as those witnesses. || El recibo es un falso consuelo: <b> perdonó la deuda solo ante testigos que ya se han marchado. <reason> Si <b> alguna vez la reclama, el recibo valdrá lo mismo que esos testigos.
People joke that <a> works for <b> for nothing, and <a> does not laugh. || La gente bromea con que <a> trabaja gratis para <b>, y <a> no se ríe. || <a> works off the debt by the day, and <b> is careful to keep the count in {his|her} head instead of on paper. <reason> Make <b> write it down and the debt has an end; make <a> ask for the count and there will be a quarrel. || <a> va saldando la deuda por días, y <b> cuida de llevar la cuenta de memoria y no por escrito. <reason> Si se consigue que <b> la ponga por escrito, la deuda tendrá fin; si <a> pide la cuenta, habrá disputa.
<a> sold a good horse last week for much less than it was worth, and it was <b> who got the money. || <a> vendió la semana pasada un buen caballo por mucho menos de lo que valía, y fue <b> quien se quedó con el dinero. || It was a forced sale to meet a payment that could not wait. <reason> <a> hopes nobody has noticed that the horse was needed for the harvest. Buy the horse back and <a> will be in your debt instead. || Fue una venta forzosa para afrontar un pago que no podía esperar. <reason> <a> espera que nadie se haya dado cuenta de que necesitaba el caballo para la cosecha. Quien lo recompre lo tendrá como deudor en lugar de <b>.
""",
)

RELATIONS_4[("debt", False)] = block(
    """
<a> counts coins at night behind a shuttered window, and always ends one coin short. || <a> cuenta monedas de noche tras una ventana cerrada, y siempre le falta una. || The missing coin is the interest due to <b>, one coin a week, which <a> has never missed. <reason> Anybody who leaves a coin on the sill one night will find it gone, and <b> will know that somebody knows. || La moneda que falta es el interés debido a <b>, una por semana, que <a> nunca ha dejado de pagar. <reason> Quien deje una moneda en el alféizar una noche la verá desaparecer, y <b> sabrá que alguien sabe.
<a> was seen carrying a family keepsake to a back door at dusk and coming back without it. || Vieron a <a> llevar un recuerdo de familia a una puerta trasera al anochecer y volver sin él. || The keepsake is pledged to <b> as a guarantee. <reason> <a> means to redeem it before the season ends and has told nobody. Redeem it first and <a> is yours, or not, depending on what you want in return. || El recuerdo es una prenda en garantía para <b>. <reason> <a> piensa rescatarlo antes de que acabe la temporada y no se lo ha dicho a nadie. Quien lo rescate antes tendrá a <a> de su parte, o no, según lo que pida a cambio.
<a> has stopped buying new clothes, and wears the same patched coat everywhere. || <a> ha dejado de comprar ropa nueva y lleva a todas partes el mismo abrigo remendado. || Everything <a> can spare goes to <b>. <reason> The coat has become a proof that nobody questions: those who see it feel sorry and ask nothing. If <a> is seen buying cloth, people will ask where the money comes from. || Todo lo que <a> puede ahorrar va a parar a <b>. <reason> El abrigo se ha vuelto una prueba que nadie cuestiona: quien lo ve siente lástima y no pregunta. Si ven a <a> comprando tela, la gente preguntará de dónde sale el dinero.
A letter in a clerk's hand reaches <a> on the first day of every month, and <a> goes pale on reading it. || El primer día de cada mes llega a <a> una carta de letra de escribiente, y <a> se pone pálid{o|a} al leerla. || The letter is a reckoning from <b>'s steward, and the figure rises a little every month. <reason> If one of the letters is lost, <b> will send a visit in person, which <a> fears more. || La carta es un recuento del administrador de <b>, y la cifra sube un poco cada mes. <reason> Si una de las cartas se pierde, <b> enviará una visita en persona, que es lo que más teme <a>.
<a> turns down every gift, even a loaf of bread, saying that {he|she} already owes enough. || <a> rechaza todos los regalos, hasta una hogaza de pan, diciendo que ya debe bastante. || The debt is to <b>, and <a> will take nothing that could be counted against it. <reason> It makes <a> look proud when it is only afraid. A gift offered in a way that cannot be counted would break the fear. || La deuda es con <b>, y <a> no aceptará nada que pueda sumarse a ella. <reason> Eso hace que <a> parezca orgullos{o|a}, cuando solo tiene miedo. Un regalo que no pudiera contarse rompería ese miedo.
<a> has begun to sleep in the workshop and to let {his|her} own bed to a lodger. || <a> ha empezado a dormir en el taller y a alquilar su propia cama a un huésped. || The rent goes to <b>, a coin at a time, and the lodger knows nothing about it. <reason> A lodger who asks too many questions will find that the room is let no more. || El alquiler va a parar a <b>, moneda a moneda, y el huésped no sabe nada. <reason> Un huésped que haga demasiadas preguntas verá que la habitación ya no se alquila.
Somebody pays <a>'s tab at the tavern every week, and <a> pretends not to know who. || Alguien paga cada semana la cuenta de <a> en la taberna, y <a> finge no saber quién. || It is <b>, and <a> knows perfectly well. Each kindness is one more entry in the book that <b> keeps. <reason> If <a> refuses to drink on credit, <b> will find a gentler way to remind {him|her} of the sum. || Es <b>, y <a> lo sabe de sobra. Cada amabilidad es una anotación más en el libro de <b>. <reason> Si <a> se niega a beber a crédito, <b> encontrará un modo más suave de recordarle la suma.
<a> has asked three times this year for more time to deliver something, and nobody knows what. || <a> ha pedido tres veces este año más plazo para entregar algo, y nadie sabe qué. || What is late is a payment, not a delivery, and the person who grants the time is <b>. <reason> A fourth request will not be granted for free. A witness to the fourth would make <b> either harsher or kinder. || Lo que se retrasa es un pago, no una entrega, y quien concede el plazo es <b>. <reason> Una cuarta petición no se concederá gratis. Un testigo de la cuarta haría a <b> más duro o más amable.
""",
)

RELATIONS_4[("rivalry", True)] = block(
    """
<a> and <b> opened stalls on opposite sides of the square, and the customers are made to choose a side. || <a> y <b> han puesto puestos en lados opuestos de la plaza, y a la clientela la obligan a elegir bando. || The rivalry is half staged: both profit from the crowd it draws. But a real insult hides under the show, and when it surfaces the show will stop. Whoever brings the two to the same table could earn both their gratitude and their fury. || La rivalidad es en parte teatro: a los dos les conviene la gente que atrae. Pero bajo la función hay un insulto de verdad, y cuando salga a la luz la función terminará. Quien siente a ((los dos|las dos)) a la misma mesa se ganará su gratitud y su furia a partes iguales.
Neither <a> nor <b> will pass the other the salt, and the whole inn has noticed. || Ni <a> ni <b> quieren pasarse la sal, y toda la posada se ha dado cuenta. || It is a ritual by now, not a grudge: they play at enemies because the street enjoys it and tips well. A real enemy of either could use the game as cover, since nobody would believe the quarrel was real. || Ya es un ritual, no un rencor: juegan a ser enemigos porque a la calle le divierte y deja buenas propinas. Un enemigo de verdad de cualquiera de los dos podría usar el juego como tapadera, porque nadie creería que la disputa fuese en serio.
<a> and <b> have promised to settle their quarrel with a footrace on the first day of spring, and wagers are being taken. || <a> y <b> han prometido zanjar su disputa con una carrera a pie el primer día de primavera, y ya se aceptan apuestas. || <b> proposed the race as a way to save face, and <a> accepted for the same reason. Neither can afford to lose it. A rigged race would be a quiet way to buy the loser's goodwill, or a loud way to end a friendship that never began. || <b> propuso la carrera para salvar la cara, y <a> aceptó por lo mismo. Ninguno puede permitirse perder. Amañarla sería un modo discreto de ganarse la buena voluntad del perdedor, o ruidoso de acabar con una amistad que nunca empezó.
<a> has started copying everything <b> does, a week late, and <b> has noticed. || <a> ha empezado a copiar todo lo que hace <b>, con una semana de retraso, y <b> se ha dado cuenta. || <b> is setting traps: a new habit announced and never practised, to see whether <a> follows it. <a> follows every time. The game is cruel enough that a single honest warning would make <a> an ally for life. || <b> está tendiendo trampas: anuncia una costumbre nueva y no la practica, para ver si <a> la imita. <a> la imita siempre. El juego es lo bastante cruel como para que una advertencia sincera convierta a <a> en un aliado de por vida.
People say <a> and <b> were once the closest of friends, and nobody remembers what ended it. || Dicen que <a> y <b> fueron los mejores amigos, y que nadie recuerda qué lo acabó. || False: they were never friends, and the story was invented by somebody who wants the quarrel to look old and therefore unmendable. The real cause is recent and could still be mended by a plain apology. || Falso: nunca fueron amigos, y la historia la inventó alguien a quien le interesa que la disputa parezca antigua y, por tanto, irreparable. La causa real es reciente y aún podría arreglarse con una disculpa sincera.
<a> keeps a ledger of every slight from <b>, and they say it is thicker than the parish book. || Dicen que <a> lleva un registro de todos los desaires de <b> y que es más grueso que el libro de la parroquia. || The ledger exists but is thinner than people claim: <a> exaggerates the story to everyone, and the book is the proof. <b> keeps one too, and would trade it for peace if the other did the same. || El registro existe, pero es más delgado de lo que cuentan: <a> exagera la historia ante todos, y el libro es la prueba. <b> lleva otro, y lo cambiaría por la paz si <a> hiciera lo mismo.
Somebody neutral was asked to judge between <a> and <b>, and has begged off three times. || Han pedido a alguien imparcial que juzgue entre <a> y <b>, y ya se ha excusado tres veces. || The judge knows something about both that would settle it, and cannot say it without ruining the one who would lose. <a> and <b> sense it and press harder. If the judge is pushed, the secret will reach the street before the verdict does. || El juez sabe de ambos algo que lo resolvería, y no puede decirlo sin arruinar a quien perdiera. <a> y <b> lo intuyen y aprietan más. Si se presiona al juez, el secreto llegará a la calle antes que el veredicto.
When <a> wins at anything, <b> bakes for the whole street, and when <b> wins, <a> does, and the street has never been so well fed. || Cuando <a> gana en algo, <b> hornea para toda la calle, y cuando gana <b>, lo hace <a>, y la calle nunca había comido tan bien. || It is a contest of generosity that hides a real fight over the street's loyalty, which neither can afford to lose in public. The bread is good; the cause is not. When the flour runs short, the contest will turn ugly. || Es un torneo de generosidad que esconde una lucha real por la lealtad de la calle, que ninguno puede permitirse perder en público. El pan es bueno; la causa, no. Cuando falte harina, el torneo se pondrá feo.
""",
)

RELATIONS_4[("rivalry", False)] = block(
    """
<a> has stopped greeting a certain household and crosses the road to avoid it, without a word of explanation. || <a> ha dejado de saludar a cierta casa y cruza el camino para evitarla, sin dar explicación alguna. || The household is <b>'s. The quarrel is private and bitter, and both fear that a public break would force the neighbours to take sides. Whoever carries a greeting from one to the other will find out how deep it goes. || La casa es la de <b>. La disputa es privada y amarga, y los dos temen que una ruptura pública obligue a los vecinos a tomar partido. Quien lleve un saludo de uno al otro averiguará hasta dónde llega.
<a> arrives early to every gathering to see who comes, and leaves the moment one particular person appears. || <a> llega pronto a todas las reuniones para ver quién viene, y se va en cuanto aparece cierta persona. || The person is <b>. <a> counts the allies each of them has in the room before deciding whether to stay. A seat saved beside <a>, a word at the right time, could keep {him|her} there and turn the evening. || Esa persona es <b>. <a> cuenta los aliados que tiene cada uno en la sala antes de decidir si se queda. Un asiento guardado junto a <a>, una palabra a tiempo, bastarían para que se quede y para cambiar la noche.
<a> has been seen scratching out a name from a list in a public place and writing another. || Han visto a <a> tachar un nombre de una lista en un lugar público y escribir otro. || The name scratched out is <b>'s, in a small matter that nobody else cares about, and the other is <a>'s own candidate. It is a rehearsal of what <a> will do when the real list comes. Remove the scratch and <a> will do it again, harder. || El nombre tachado es el de <b>, en un asunto menor que a nadie más le importa, y el otro es el candidato de <a>. Es un ensayo de lo que hará cuando llegue la lista de verdad. Si se borra el tachón, <a> volverá a hacerlo, con más fuerza.
<a> keeps a second set of accounts that nobody sees, and has asked that it be burned if anything happens to {him|her}. || <a> lleva unas segundas cuentas que nadie ve, y ha pedido que las quemen si le pasa algo. || The accounts record every deal in which <b> has undercut <a>, with dates. They are not proof of a crime, only of a habit. Used well, they would shame <b>; used badly, they would show that <a> cared too much. || Las cuentas recogen cada trato en el que <b> se ha adelantado a <a>, con fechas. No prueban un delito, solo una costumbre. Bien usadas, avergonzarían a <b>; mal usadas, mostrarían que a <a> le importaba demasiado.
<a> sent back an unopened gift and would not say who had sent it. || <a> devolvió un regalo sin abrir y no quiso decir quién lo había enviado. || The gift came from <b>, who was trying to make peace through a third person, and <a> took it for a bribe. <b> is hurt and will not try again. If somebody explains what it meant, both might yet speak. || El regalo era de <b>, que intentaba hacer las paces por medio de un tercero, y <a> lo tomó por un soborno. <b> se ha ofendido y no volverá a intentarlo. Si alguien explica qué significaba, quizá aún se hablen.
<a> has slept with a stout stick by the bed since midsummer. || <a> duerme con un palo grueso junto a la cama desde mitad del verano. || <a> fears nothing from <b> in person but cannot say the same for the people <b> pays. The stick is a symptom, not a plan. A little protection offered quietly, in return for the truth about the feud, would be repaid in full. || <a> no teme nada de <b> en persona, pero no puede decir lo mismo de la gente a la que <b> paga. El palo es un síntoma, no un plan. Un poco de protección ofrecida con discreción, a cambio de la verdad sobre la disputa, se pagaría con creces.
<a> has begun to hire others to do what {he|she} always did {himself|herself}, so as not to be seen in certain places. || <a> ha empezado a contratar a otros para hacer lo que siempre hacía en persona, y así no dejarse ver en ciertos lugares. || The places are those where <b> goes. <a> pays more for the privilege of staying away than the work is worth. The hirelings are well placed to learn both sides of the feud, and not all of them are loyal. || Los lugares son aquellos a los que va <b>. <a> paga más por mantenerse alejad{o|a} de lo que vale el trabajo. Los contratados están bien situados para enterarse de las dos partes de la disputa, y no todos son leales.
<a> has quietly stopped speaking well of a person whom {he|she} used to praise everywhere. || <a> ha dejado de hablar bien, sin hacer ruido, de una persona a la que antes elogiaba en todas partes. || The person is <b>, and the praise stopped when <a> discovered what <b> had said about {him|her} in private. Neither knows exactly what the other knows. A word carried to <a> in the right form would restore the praise, or end it for good. || Esa persona es <b>, y los elogios acabaron cuando <a> supo lo que <b> había dicho de él o de ella en privado. Ninguno sabe con exactitud lo que sabe el otro. Una palabra llevada a <a> en la forma adecuada restauraría los elogios, o los acabaría para siempre.
""",
)

RELATIONS_4[("love", True)] = block(
    """
<a> and <b> were seen sharing a cloak in the rain, and neither cared who was watching. || Vieron a <a> y a <b> compartir una capa bajo la lluvia, y a ninguno le importó quién miraba. || It is true, and it has changed their habits: <a> and <b> have stopped hiding what the whole street already knows. The trouble is the one person who has not been told, and who is owed an explanation. || Es cierto, y ha cambiado sus costumbres: <a> y <b> han dejado de esconder lo que toda la calle ya sabe. El problema es la única persona a quien nadie ha dicho nada, y que merece una explicación.
<a> sings in the yard every morning now, and <b> has begun to listen from the fence. || <a> canta ahora cada mañana en el patio, y <b> ha empezado a escuchar desde la valla. || Both would admit it, if asked kindly. What stops them is a quarrel between their houses that neither started. A third person who made the houses speak would be thanked for years. || Los dos lo admitirían si se les preguntara con cariño. Lo que se lo impide es una disputa entre sus casas que ninguno empezó. Quien hiciera hablar a las dos casas sería agradecido durante años.
<a> and <b> have been asked to stand together at the next feast, and the whole street awaits the answer. || Han pedido a <a> y a <b> que se coloquen juntos en la próxima fiesta, y toda la calle espera la respuesta. || Both would say yes at once, but each fears that the other would say no, and each has asked a friend to find out first. The friends are talking. If the friends talk to the wrong person, the matter will be settled by gossip. || Los dos dirían que sí enseguida, pero cada cual teme que el otro diga que no, y cada cual ha pedido a un amigo que lo averigüe antes. Los amigos hablan. Si hablan con quien no deben, lo resolverán los chismes.
<b> has taken to visiting <a>'s workplace on pretexts, and never buys anything. || <b> ha tomado la costumbre de visitar el lugar de trabajo de <a> con pretextos, y nunca compra nada. || It is a courtship so slow that it could outlast the pretexts: <a> would welcome a plain word, but cannot say it first. A rival for <b>'s attention is about to arrive, and would not mind that the slow courtship should end. || Es un cortejo tan lento que podría durar más que los pretextos: <a> agradecería una palabra clara, pero no puede dar el primer paso. Está a punto de llegar un rival por la atención de <b>, y no le importaría que el cortejo lento terminara.
A wager is running over which of <a> and <b> will speak first. || Corre una apuesta sobre cuál de los dos, <a> o <b>, hablará primero. || The wager is real, and so are the feelings, which is exactly why the two have stopped meeting: each fears being the pawn of the gamblers. The money is large enough that somebody will try to push one of them. || La apuesta es real, y los sentimientos también, y por eso los dos han dejado de encontrarse: cada cual teme ser el peón de los apostantes. El dinero es lo bastante grande como para que alguien intente empujar a uno de ellos.
<a> and <b> have planted the same row of flowers on both sides of the fence between their yards. || <a> y <b> han plantado la misma hilera de flores a los dos lados de la valla que separa sus patios. || It is a sign more than a garden: the flowers are a promise that each means to keep what has been said. A frost or a trampling would be taken as an omen by both, and a malicious person knows it. || Es una señal más que un jardín: las flores son una promesa de que cada cual piensa cumplir lo dicho. Una helada o un pisotón los tomarían los dos como un mal augurio, y alguien con mala intención lo sabe.
<a> mended <b>'s roof on a rainy Sunday and would take no pay. || <a> arregló el tejado de <b> un domingo de lluvia y no quiso cobrar. || The roof was the first favour in a long line, and <b> is counting. Each of them is afraid of being the one who owes more, so each keeps giving. A third person asking either for a favour would find the other has already paid for it. || El tejado fue el primer favor de una larga serie, y <b> lleva la cuenta. Cada cual teme ser quien deba más, así que los dos siguen dando. Quien pida un favor a uno descubrirá que el otro ya lo ha pagado.
People say <a> and <b> have chosen a day, and are waiting only for a sign. || Dicen que <a> y <b> han elegido un día, y que solo esperan una señal. || They have chosen nothing. The story was started by a friend who wished it so, and has spread far enough that backing out would now cost them both. If they are not given room, they will either do it to save face or part to avoid it. || No han elegido nada. La historia la empezó un amigo que lo deseaba, y se ha extendido tanto que echarse atrás les costaría a los dos. Si no se les da tiempo, lo harán para salvar la cara o se separarán para evitarlo.
""",
)

RELATIONS_4[("love", False)] = block(
    """
<a> keeps the same pressed flower between the pages of a ledger, a flower that does not grow in these parts. || <a> guarda la misma flor prensada entre las páginas de un libro de cuentas, una flor que aquí no crece. || It was brought by <b>, from a journey that <a> never mentions. They cannot be seen together without risk, and the flower is their only keepsake. A pinch of the right scent would lead a clever nose to <b>. || La trajo <b>, de un viaje que <a> nunca menciona. No pueden dejarse ver ((juntos|juntas)) sin riesgo, y la flor es su único recuerdo. Un toque del perfume adecuado conduciría a una nariz lista hasta <b>.
<a> forgets to eat on the days that a certain cart is due. || <a> se olvida de comer los días en que llega cierto carro. || The cart brings letters, and one of them is from <b>, who writes from a house in the same settlement because it cannot be spoken aloud. <a> reads it in the stable. Intercept the cart and you intercept the whole affair. || El carro trae cartas, y una es de <b>, que escribe desde una casa del mismo lugar porque no se puede decir en voz alta. <a> la lee en el establo. Quien intercepte el carro interceptará todo el asunto.
<a> asked a scribe to write a letter and refused to say to whom it was addressed. || <a> pidió a un escribano que escribiera una carta y no quiso decir a quién iba dirigida. || The letter was for <b>, and every line was crossed out and begun again because <a> could not find the words. The scribe has kept the discarded drafts. Whoever buys them holds a very private heart. || La carta era para <b>, y cada línea se tachó y se empezó de nuevo porque <a> no daba con las palabras. El escribano ha guardado los borradores. Quien los compre tendrá un corazón muy privado en sus manos.
<a> has taken to humming a tune that nobody knows, and stops whenever somebody comes in. || <a> ha tomado la costumbre de tararear una melodía que nadie conoce, y calla cuando entra alguien. || It is a song of <b>'s own making, and <a> does not know that it is being learned by half the children on the street. When it becomes known, the song will lead straight to its maker. || Es una canción de la cosecha de <b>, y <a> no sabe que la aprende la mitad de los niños de la calle. Cuando se conozca, la canción llevará directa a quien la compuso.
<a> carries a little carved figure in a pocket and strokes it when nervous. || <a> lleva en el bolsillo una figurita tallada y la acaricia cuando está nervios{o|a}. || It was carved by <b>, who has never said what it means. The two would like to say more, but each is bound by a promise to somebody else. A way to free either promise would change two lives. || La talló <b>, que nunca ha dicho qué significa. Les gustaría decir más, pero cada uno está atado por una promesa a otra persona. Un modo de liberar cualquiera de las dos promesas cambiaría dos vidas.
<a> changes the subject when anybody speaks of marriage, though lately {he|she} blushes first. || <a> cambia de tema cuando alguien habla de matrimonio, aunque últimamente se sonroja antes. || <a> is in love with <b>, who is promised elsewhere or bound by duty. The blush is the only evidence there is, and a matchmaker has noticed it. The matchmaker will make a proposal to somebody else if nothing is done. || <a> está enamorad{o|a} de <b>, que está prometid{o|a} a otra persona o atad{o|a} por un deber. El rubor es la única prueba que hay, y una casamentera se ha fijado. La casamentera hará una propuesta a otra persona si nadie lo impide.
<a> was seen standing for a long while outside a house with a light on, and then walking away. || Vieron a <a> parado un buen rato ante una casa con una luz encendida, y luego marcharse. || The house is <b>'s, and <a> has done this on many nights without finding the courage to knock. A little noise at the right moment would do the knocking. But <b> has noticed the footsteps and is waiting too. || La casa es la de <b>, y <a> lo ha hecho muchas noches sin hallar valor para llamar. Un ruido a tiempo llamaría por él. Pero <b> ha notado los pasos y también espera.
<a> has asked the baker for two loaves each morning, though {he|she} lives alone. || <a> encarga cada mañana dos hogazas al panadero, aunque vive {solo|sola}. || The second loaf goes to <b>, who lives in a house where an unwelcome guest would see what is on the table. They share bread in secret, and the baker has begun to make guesses. A loose-tongued baker would bring the affair into the open. || La segunda hogaza va para <b>, que vive en una casa donde un invitado indeseado vería lo que hay en la mesa. Comparten el pan en secreto, y el panadero ha empezado a hacer conjeturas. Un panadero de lengua suelta llevaría el asunto a la luz.
""",
)

RELATIONS_4[("loyalty", True)] = block(
    """
<a> would not hear a word against <b> at the feast, and left the table when it was said. || <a> no quiso oír una palabra contra <b> en la fiesta, y se levantó de la mesa cuando alguien la dijo. || The loyalty is real and so is the cost: the one who spoke was the host, and <a> has not been asked back. <reason> <b> was not even there, and does not know. If told, [he|she] will feel obliged to repay it. || La lealtad es real y también el precio: quien habló era el anfitrión, y a <a> no lo han vuelto a invitar. <reason> <b> ni siquiera estaba, y no lo sabe. Si se lo cuentan, se sentirá obligad[o|a] a corresponder.
<a> vouched for <b> before the elders, and put {his|her} own name in pledge. || <a> respondió por <b> ante los ancianos, poniendo su propio nombre como garantía. || It was a good pledge, and <b> has since done something that could cost <a> dearly. <reason> <a> does not know yet. If <b> confesses first, the pledge is saved; if somebody else tells, it will be broken. || Fue una garantía sólida, y desde entonces <b> ha hecho algo que podría costarle caro a <a>. <reason> <a> aún no lo sabe. Si <b> lo confiesa primero, la garantía se salva; si lo cuenta otro, se romperá.
When <b> was accused of something, <a> was the first to stand beside [him|her]. || Cuando acusaron a <b> de algo, <a> fue el primero en ponerse a su lado. || The accusation was false, and <a> knew it. What nobody knows is that <a> was the one who first heard the lie and let it spread for a day, out of cowardice. The loyalty since then is penance as much as friendship. || La acusación era falsa, y <a> lo sabía. Lo que nadie sabe es que <a> fue quien oyó la mentira primero y la dejó correr un día, por cobardía. La lealtad desde entonces es tanto penitencia como amistad.
<a> carries <b>'s goods on the cart every fair day, though it is not on {his|her} way. || <a> lleva en su carro las mercancías de <b> cada día de feria, aunque le quede fuera de camino. || It costs <a> an hour each way and a loss that nobody sees. <reason> <b> never asks and never thanks, and has begun to take it as a right. A thank-you from the right mouth would mean more than a purse. || A <a> le cuesta una hora cada trayecto y una pérdida que nadie ve. <reason> <b> nunca pide ni agradece, y ha empezado a tomarlo como un derecho. Un agradecimiento de la boca adecuada valdría más que una bolsa.
<a> has turned down a better post elsewhere so as to stay beside <b>. || <a> ha rechazado un puesto mejor en otro lugar por quedarse junto a <b>. || <b> does not know the size of the offer, and would insist that <a> go. <reason> <a> has begun to resent it a little, and does not say so. Tell <b> and you will lose a friend of the pair; tell <a> that the offer still stands and you will tempt {him|her}. || <b> no sabe lo grande que era la oferta, e insistiría en que <a> se fuera. <reason> <a> ha empezado a sentir cierto resentimiento y no lo dice. Si se lo cuentan a <b> se perderá a un amigo de ((los dos|las dos)); si le recuerdan a <a> que la oferta sigue en pie, lo tentarán.
Whatever <b> says, <a> repeats the next day as if it were {his|her} own, and people laugh. || Todo lo que dice <b>, <a> lo repite al día siguiente como si fuera suyo, y la gente se ríe. || The laughter hides a use: <a> repeats what <b> does not dare say, and takes the blame for it. <reason> If <a> ever stops, <b> will have to speak for [himself|herself] for the first time. || La risa oculta una utilidad: <a> repite lo que <b> no se atreve a decir, y carga con la culpa. <reason> Si <a> alguna vez lo deja, <b> tendrá que hablar por sí mism[o|a] por primera vez.
<a> has not missed one of <b>'s speeches in twenty years, and stands always in the same place. || <a> no se ha perdido un solo discurso de <b> en veinte años, y siempre se pone en el mismo sitio. || <a> is the signal <b> looks for, and has been told so: a nod means go on, a cough means stop. If <a> were ever absent, <b> would lose the thread. A rival who wanted to ruin a speech knows where to start. || <a> es la señal que busca <b>, y se lo ha dicho: un asentimiento significa que siga, una tos que pare. Si <a> faltara alguna vez, <b> perdería el hilo. Un rival que quisiera arruinar un discurso sabe por dónde empezar.
<a> quietly sold a prized possession to pay a fine of <b>'s. || <a> vendió en silencio una posesión muy querida para pagar una multa de <b>. || It is true, and <b> knows the money came from somewhere but not whence. <reason> <a> asked the buyer to keep silence, and the buyer is a rival of <b>. Whoever buys it back for <a> will win a debt of gratitude from both. || Es cierto, y <b> sabe que el dinero salió de algún sitio, pero no de dónde. <reason> <a> pidió al comprador que callara, y el comprador es un rival de <b>. Quien se lo recompre a <a> ganará la gratitud de ((los dos|las dos)).
""",
)

RELATIONS_4[("loyalty", False)] = block(
    """
<a> has been seen standing guard outside a certain door at night, though nobody has asked {him|her} to. || Han visto a <a> montar guardia de noche ante cierta puerta, aunque nadie se lo ha pedido. || The door is <b>'s. <a> began after a threat that <b> never heard, and has kept it up since. <reason> If <b> learns of it, <b> will be touched and furious in equal parts. If an enemy learns it, the door has a weak point. || La puerta es la de <b>. <a> empezó tras una amenaza que <b> nunca oyó, y desde entonces no ha parado. <reason> Si <b> lo descubre, se sentirá conmovid[o|a] y furios[o|a] a la vez. Si lo descubre un enemigo, la puerta tendrá un punto débil.
<a> hears out every rumour about a certain person, answers each with a denial, and hurries home. || <a> escucha todos los rumores sobre cierta persona, los desmiente uno por uno y se va a casa deprisa. || The person is <b>, and the denials are always true, which is odd, since <a> should not know them. It is a loyalty with sources: <a> has been watching over <b> for a long time. Follow the denials and you find the watcher. || Esa persona es <b>, y los desmentidos son siempre ciertos, lo cual es raro, porque <a> no debería saberlo. Es una lealtad con fuentes: <a> lleva mucho tiempo velando por <b>. Quien siga los desmentidos encontrará al vigilante.
<a> sends part of every week's earnings to a house that is not {his|her} own. || <a> envía una parte de lo que gana cada semana a una casa que no es la suya. || The house is <b>'s, who thinks the money comes from a charity. <reason> <a> asks only to be left out of it. The charity is a fiction, and a fund of this kind eventually draws questions. || La casa es la de <b>, que cree que el dinero viene de una obra de caridad. <reason> <a> solo pide que no lo nombren. La obra de caridad es una ficción, y un fondo así acaba atrayendo preguntas.
<a> twice stepped between a rowdy crowd and a person who did not notice. || <a> se interpuso dos veces entre una multitud alborotada y una persona que no se dio cuenta. || The person was <b>, who thinks of <a> as a casual acquaintance. <reason> <a> would be mortified by thanks and delighted by trust. A fine moment to make a friend of both, if it were handled with a little tact. || La persona era <b>, que considera a <a> un simple conocido. <reason> A <a> le avergonzaría que le dieran las gracias y le encantaría que confiaran en él o en ella. Un buen momento para hacerse amigo de ((los dos|las dos)), con un poco de tacto.
<a> keeps a rain cape by the door that fits nobody in the household. || <a> guarda junto a la puerta una capa de lluvia que no le queda bien a nadie de la casa. || The cape is for <b>, who comes by when it rains and is lent it without a word. <reason> Both pretend that it is chance. If somebody mentions the cape in the right company, <a> will deny that it exists. || La capa es para <b>, que pasa por allí cuando llueve y se la prestan sin decir nada. <reason> Los dos fingen que es casualidad. Si alguien menciona la capa en la compañía adecuada, <a> negará que exista.
<a> wept at the funeral of a person nobody thought {he|she} knew, and left before the end. || <a> lloró en el entierro de una persona a quien nadie creía que conociera, y se marchó antes del final. || The dead person was close to <b>, and <a> mourned in <b>'s place because <b> could not bear to. <reason> The two have never spoken of it. A kind word to <a> on that day would be remembered. || La persona muerta era muy cercana a <b>, y <a> la lloró en su lugar porque <b> no podía soportarlo. <reason> Nunca han hablado de ello. Una palabra amable a <a> ese día se recordaría.
<a> was heard saying 'not while I live' to an empty room. || Oyeron a <a> decir 'mientras yo viva, no' a una habitación vacía. || The room is where <b> once received a bad offer, and <a> has made a promise there. <reason> If the offer comes again, <a> will do something rash to stop it. Warn <b> and <a> will be the first to know. || Es la habitación donde <b> recibió una vez una mala oferta, y <a> hizo allí una promesa. <reason> Si la oferta vuelve a presentarse, <a> hará algo imprudente para impedirlo. Si se avisa a <b>, <a> será el primero en saberlo.
<a> once lied to the watch with a perfectly calm face, and nobody knows why. || <a> mintió una vez a la ronda con la cara muy tranquila, y nadie sabe por qué. || The lie covered <b>, who was somewhere {he|she} should not have been. <reason> The watch half-believed it. The captain has not forgotten and is waiting for another slip. || La mentira cubría a <b>, que estaba donde no debía. <reason> La ronda se lo creyó a medias. El capitán no lo ha olvidado y espera otro desliz.
""",
)

RELATIONS_4[("old_grudge", True)] = block(
    """
<a> and <b> sit at opposite ends of every bench, and the middle seat is never taken. || <a> y <b> se sientan en los extremos opuestos de todos los bancos, y el asiento del medio nunca se ocupa. || It is a ritual older than the quarrel's cause. <reason> Each side has a story about the seat, and the story is wrong on both sides. Whoever sits in the middle will be looked at by everybody, and learn a good deal. || Es un ritual más antiguo que la causa de la disputa. <reason> Cada bando tiene una historia sobre el asiento, y la historia es falsa en los dos. Quien se siente en el medio será observado por todos, y aprenderá bastante.
<a> will not drink from the well that <b>'s family dug. || <a> no bebe del pozo que cavó la familia de <b>. || It is a well like any other, and <a> walks a long way to another. <reason> The refusal costs <a> time and comfort, and <b> has begun to enjoy it. Fouling the well would be a way to start a war; blessing it, a way to end one. || Es un pozo como cualquier otro, y <a> camina mucho para ir a otro. <reason> La negativa le cuesta a <a> tiempo y comodidad, y <b> ha empezado a disfrutarlo. Ensuciar el pozo sería un modo de empezar una guerra; bendecirlo, de acabar con una.
The children of <a>'s house are told never to speak to <b>, and are not told why. || A los niños de la casa de <a> les dicen que no hablen nunca con <b>, y no les dicen por qué. || The reason has grown with every telling, until the children believe something far worse than what happened. <reason> If one of them asks <b> directly, the truth will come out and neither house will be ready. || La razón ha crecido con cada relato, hasta que los niños creen algo mucho peor de lo que pasó. <reason> Si uno de ellos se lo pregunta a <b> directamente, saldrá la verdad y ninguna de las dos casas estará preparada.
<a> says 'that one' instead of <b>'s name, and the habit has begun to spread. || <a> dice 'aquel' en lugar del nombre de <b>, y la costumbre se ha empezado a extender. || It began as spite and has become a nickname that <b> now carries without knowing its origin. <reason> Whoever tells <b> where the nickname comes from will either deepen the quarrel or cure it. || Empezó como despecho y se ha convertido en un apodo que <b> lleva ahora sin conocer su origen. <reason> Quien le cuente a <b> de dónde viene el apodo hará más profunda la disputa o la curará.
Every year on the same day <b> sends flowers to <a>, and <a> sends them back unopened. || Cada año, el mismo día, <b> manda flores a <a>, y <a> las devuelve sin abrir. || The day is the anniversary of what divided them. <reason> The flowers are an apology that <b> cannot put in words. <a> returns them because accepting would admit that the quarrel was partly <a>'s own doing. || El día es el aniversario de lo que los separó. <reason> Las flores son una disculpa que <b> no sabe decir con palabras. <a> las devuelve porque aceptarlas sería admitir que la disputa fue en parte obra suya.
The elders keep inviting <a> and <b> to the same table, hoping for a miracle, and are always disappointed. || Los ancianos siguen invitando a <a> y a <b> a la misma mesa, esperando un milagro, y siempre se llevan un chasco. || The elders do it to avoid a worse choice: if one house were left out, the other would take it as a victory. <reason> A different seating plan, a different dish, would change the tone of the evening. || Los ancianos lo hacen para evitar algo peor: si dejaran fuera a una casa, la otra lo tomaría por una victoria. <reason> Un reparto distinto de asientos, un plato distinto, cambiarían el tono de la velada.
When the wall between the lands of <a> and <b> fell down, each rebuilt a half and left a gap. || Cuando se cayó el muro entre las tierras de <a> y de <b>, cada cual reconstruyó una mitad y dejó un hueco. || Each is waiting for the other to close the gap first. <reason> The gap is now a path, and the path is used by people who should not be using it. Close it for them and both houses will say you have chosen a side. || Cada uno espera que el otro cierre antes el hueco. <reason> El hueco ya es un sendero, y lo usa gente que no debería. Quien lo cierre por ellos oirá de las dos casas que ha elegido bando.
<a> bought the house next to <b>'s, and spends the evenings at a window that faces it. || <a> compró la casa de al lado de la de <b>, y pasa las tardes en una ventana que da a ella. || <a> moved in to be nearer a feud, not to end it. <reason> <b> pretends not to see and has put up a shutter. The shutter is a way of saying that the war goes on. A neighbour who is invited to both suppers might hear a great deal. || <a> se mudó para estar más cerca de una disputa, no para acabarla. <reason> <b> finge no verlo y ha puesto un postigo. El postigo es una forma de decir que la guerra continúa. Un vecino invitado a las dos cenas oiría muchas cosas.
""",
)

RELATIONS_4[("old_grudge", False)] = block(
    """
<a> flinches every time a certain song is played. || <a> da un respingo cada vez que suena cierta canción. || The song was played the day that <b> did something that <a> has never forgiven, in front of nobody. <reason> A musician who plays it at the wrong moment would learn how deep the feeling runs. || La canción sonaba el día en que <b> hizo algo que <a> nunca ha perdonado, sin que nadie lo viera. <reason> Un músico que la toque en mal momento sabrá lo hondo que llega el sentimiento.
<a> burned a bundle of old letters last week and kept one. || <a> quemó la semana pasada un fajo de cartas viejas y se quedó con una. || The one kept is from <b>, and it proves that the quarrel began with a misunderstanding on <a>'s own side. <reason> <a> cannot decide whether to burn it or return it. A word at the right time would decide it. || La que conservó es de <b>, y prueba que la disputa empezó con un malentendido por parte de <a>. <reason> <a> no sabe si quemarla o devolverla. Una palabra a tiempo lo decidiría.
<a> has not set foot in a certain street since a winter long ago. || <a> no ha pisado cierta calle desde un invierno lejano. || <b> lives there. <reason> <a> goes the long way round at the cost of an hour every day. <b> knows, and has never decided whether to be flattered or insulted. A message that has to cross that street would need a messenger. || Allí vive <b>. <reason> <a> da la vuelta larga a costa de una hora cada día. <b> lo sabe, y nunca ha decidido si sentirse halagad[o|a] u ofendid[o|a]. Un mensaje que deba cruzar esa calle necesitará mensajero.
<a> has an old scar and a story about it that changes every time. || <a> tiene una cicatriz antigua y una historia sobre ella que cambia cada vez. || The scar is from a fight with <b>, long ago, over something that neither remembers well. <reason> The stories are all different because the truth is humiliating. A witness of the real fight would be a danger to both. || La cicatriz viene de una pelea con <b>, hace mucho, por algo que ninguno recuerda bien. <reason> Las historias son todas distintas porque la verdad es humillante. Un testigo de la pelea de verdad sería un peligro para los dos.
Every spring <a> pays a mason to repaint a name on a stone that nobody visits. || Cada primavera <a> paga a un cantero para que repinte un nombre en una piedra que nadie visita. || The name is that of somebody who died through a fault of <b>'s, as <a> sees it. <reason> <b> does not know that the stone exists. If <b> sees it, there will be a confrontation that has waited for years. || El nombre es el de alguien que murió por una culpa de <b>, según <a>. <reason> <b> no sabe que existe la piedra. Si la ve, habrá un enfrentamiento que lleva años esperando.
<a> left a funeral early and would not say why. || <a> se marchó de un entierro antes de que acabara y no quiso decir por qué. || The funeral was of a person who had been the link between <a> and <b>, and the link is now broken. <reason> There is nobody left to ask the two to make peace. If somebody took the dead person's place, the feud might end. || El entierro era de una persona que había sido el vínculo entre <a> y <b>, y el vínculo se ha roto. <reason> Ya no queda nadie que pida a ((los dos|las dos)) que hagan las paces. Si alguien ocupara el lugar de esa persona, la disputa podría acabar.
<a> keeps an old knife wrapped in cloth at the bottom of a chest, and never uses it for anything. || <a> guarda un cuchillo viejo envuelto en un paño en el fondo de un arcón, y nunca lo usa para nada. || The knife was <b>'s, and <a> has kept it since a day that neither of them mentions. <reason> It is not a weapon but a proof, though of what is unclear. Whoever returns it to <b> would learn more from the face than from any story. || El cuchillo era de <b>, y <a> lo guarda desde un día que ninguno menciona. <reason> No es un arma sino una prueba, aunque no se sabe de qué. Quien se lo devuelva a <b> sabrá más por su cara que por cualquier relato.
<a> asked the bell ringer to skip a certain bell on a certain day each year. || <a> pidió al campanero que se saltara cierta campanada un día concreto de cada año. || It is the hour at which <b> did the thing that <a> has not forgiven. <reason> The ringer does as asked and does not know why, but has begun to suspect. A ringer who talks would make the two quarrel publicly. || Es la hora a la que <b> hizo lo que <a> no ha perdonado. <reason> El campanero hace lo que le piden y no sabe por qué, pero ha empezado a sospechar. Un campanero que hable haría que los dos se enfrentaran en público.
""",
)

# a is the one who is blackmailed and b the one who holds the secret
RELATIONS_4[("blackmail", False)] = block(
    """
<a> has begun to say yes to things that {he|she} would once have refused, and to say it first. || <a> ha empezado a decir que sí a cosas que antes habría rechazado, y a decirlo el primero. || <b> holds something over <a>, and <a> has learned that speed spares the humiliation of being asked twice. <reason> One more demand will push <a> over the edge, in either direction. A protector who found the hiding place of the secret would make <a> a devoted friend. || <b> tiene algo contra <a>, y <a> ha aprendido que la rapidez ahorra la humillación de que se lo pidan dos veces. <reason> Una exigencia más empujará a <a> al límite, en uno u otro sentido. Un protector que encontrara dónde se guarda el secreto haría de <a> un amigo entregado.
<a> has stopped using the shortcut past a certain house. || <a> ha dejado de usar el atajo que pasa junto a cierta casa. || The house is <b>'s, and every time <a> passed it there was a summons: a curtain moved, a hand was raised. <reason> <a> has taken the long way to spare {himself|herself} the summons. <b> has noticed and will find another way to call. || La casa es la de <b>, y cada vez que <a> pasaba había una llamada: una cortina que se movía, una mano que se alzaba. <reason> <a> da ahora un rodeo para ahorrarse las llamadas. <b> se ha dado cuenta y encontrará otra manera de llamar.
<a> keeps checking the pockets of {his|her} coats and finding nothing. || <a> registra una y otra vez los bolsillos de sus abrigos y no encuentra nada. || <a> is looking for a note that <b> promised would be left there, and which has not come. The delay is a punishment: <b> wants <a> to be afraid. <reason> A note planted by somebody else would be taken as <b>'s and obeyed. || <a> busca una nota que <b> prometió dejar allí y que no ha llegado. El retraso es un castigo: <b> quiere que <a> tenga miedo. <reason> Una nota puesta por otra persona se tomaría por la de <b> y se obedecería.
<a> was seen paying the debt of a stranger and looking sick while {he|she} did it. || Vieron a <a> pagar la deuda de un desconocido y ponerse malo mientras lo hacía. || The stranger is a pretext: <b> arranged it so that the payment looks like charity. <reason> The money is going where <b> wants without a trace. A pair of eyes that followed the receipt would find <b>'s purse at the end. || El desconocido es un pretexto: <b> lo dispuso para que el pago parezca caridad. <reason> El dinero va adonde <b> quiere sin dejar rastro. Unos ojos que siguieran el recibo encontrarían al final la bolsa de <b>.
<a> has asked three different people how long a lie can last. || <a> ha preguntado a tres personas distintas cuánto puede durar una mentira. || The lie is <b>'s hold on <a>, and <a> hopes it will wear out of its own accord. It will not. <reason> Whoever answers honestly might give <a> the courage to confess before <b> forces it. || La mentira es la que da a <b> poder sobre <a>, y <a> espera que se gaste sola. No lo hará. <reason> Quien responda con sinceridad podría dar a <a> el valor de confesar antes de que <b> lo obligue.
<a> sleeps with the shutters closed, even in summer. || <a> duerme con los postigos cerrados, incluso en verano. || <b> has people who watch <a>'s windows to learn when <a> is at home and alone. <reason> The shutters are a small refusal. Ask the watchers who pays them and you will find the thread that leads to <b>. || <b> tiene gente que vigila las ventanas de <a> para saber cuándo está en casa y a solas. <reason> Los postigos son una pequeña negativa. Quien pregunte a los vigilantes quién les paga hallará el hilo que lleva a <b>.
<a> has begun to give small things away, as if putting affairs in order. || <a> ha empezado a regalar cosas pequeñas, como quien pone en orden sus asuntos. || <a> is afraid of what will happen when the secret comes out, and wants to have repaid the debts of conscience first. <reason> <b> has noticed the giving and thinks it a sign of weakness, which is dangerous. || <a> teme lo que pasará cuando salga el secreto, y quiere haber saldado antes sus deudas de conciencia. <reason> <b> se ha dado cuenta de que regala y lo toma por señal de debilidad, lo cual es peligroso.
<a> was seen reading the same letter many times and then tearing out one sentence. || Vieron a <a> leer la misma carta muchas veces y arrancar luego una frase. || The letter is from <b>, and the sentence is the price. <a> hopes that without the sentence the demand will not be binding. It is. <reason> A sealed copy exists in another hand, and <b> has said so. || La carta es de <b>, y la frase es el precio. <a> espera que sin la frase la exigencia no obligue. Obliga. <reason> Existe una copia sellada en otra mano, y <b> lo ha dicho.
<a> turned down a loan three times for reasons that made no sense, and accepted it the fourth. || <a> rechazó tres veces un préstamo por razones sin sentido, y lo aceptó a la cuarta. || The lender was <b>'s man, and every refusal was a refusal to be bought. <reason> The fourth time <a> had no choice, and the money is now a chain. Repay it from another purse and the chain is cut. || El prestamista era hombre de <b>, y cada rechazo fue un rechazo a dejarse comprar. <reason> La cuarta vez <a> no tuvo elección, y el dinero es ahora una cadena. Si se paga con otra bolsa, la cadena se rompe.
<a> had an expensive new lock fitted and hired a cheap new servant, and neither seems to help. || <a> mandó poner una cerradura cara y contrató a un criado barato, y ninguna de las dos cosas parece ayudar. || The servant is <b>'s spy, taken on because <a> could not refuse the recommendation. <reason> The lock keeps out thieves, not the servant. A new servant of a different kind would be welcome. || El criado es un espía de <b>, contratado porque <a> no pudo rechazar la recomendación. <reason> La cerradura detiene a los ladrones, no al criado. Un criado nuevo de otra clase sería bienvenido.
""",
)

RELATIONS_4[("shared_secret", False)] = block(
    """
<a> laughs a little too loudly whenever a certain festival day is mentioned. || <a> ríe un poco demasiado fuerte cada vez que alguien menciona cierta fiesta. || On that festival night, <a> and <b> saw something they should not have. <reason> The laugh is a reflex: it stops anybody asking. If somebody mentions the festival at a supper where both are guests, the laugh will not be enough. || Aquella noche de fiesta, <a> y <b> vieron algo que no debían. <reason> La risa es un reflejo: evita que nadie pregunte. Si alguien menciona la fiesta en una cena donde estén los dos, la risa no bastará.
<a> knows the way to a cellar that nobody else does, and has twice denied that there is one. || <a> conoce el camino a un sótano que nadie más conoce, y ha negado dos veces que exista. || The cellar holds what <a> and <b> hid together. <reason> They go on separate nights so as not to be seen together. A night watch at the right spot would see them both, a fortnight apart. || En el sótano está lo que <a> y <b> escondieron juntos. <reason> Van en noches distintas para que no los vean ((juntos|juntas)). Una vigilia nocturna en el sitio justo los vería a los dos con quince días de diferencia.
<a> has taken to counting steps from the door to a particular tree. || <a> ha tomado la costumbre de contar los pasos desde la puerta hasta cierto árbol. || The count leads to the spot where <a> and <b> buried something. <reason> <a> is afraid of forgetting, and cannot write it down. Whoever hears the number can dig; whoever hears it wrong will dig in vain. || La cuenta lleva al lugar donde <a> y <b> enterraron algo. <reason> <a> teme olvidarlo, y no puede ponerlo por escrito. Quien oiga el número podrá cavar; quien lo oiga mal cavará en vano.
<a> keeps a coin of an unusual kind in a shoe and will not spend it. || <a> guarda en un zapato una moneda de una clase rara y no quiere gastarla. || The coin is half a token: <b> has the other half. <reason> When the halves meet, the two will know that it is time. A forger of the other half would have a say in the matter. || La moneda es media contraseña: la otra mitad la tiene <b>. <reason> Cuando se unan las mitades, los dos sabrán que ha llegado la hora. Quien falsificara la otra mitad tendría voz en el asunto.
<a> gives the same answer to everybody who asks about that autumn, and the answer is always that everybody was asleep. || <a> da la misma respuesta a todo el que pregunta por aquel otoño, y la respuesta es siempre que estaban todos dormidos. || It was agreed with <b> and it has the one weakness of a perfect answer: it is too perfect. <reason> A person who had been awake that night would break it. || Lo acordó con <b>, y tiene el único defecto de una respuesta perfecta: es demasiado perfecta. <reason> Quien hubiera estado despierto esa noche la rompería.
<a> hangs a sprig of the same herb over the door every winter, and will not say why. || <a> cuelga cada invierno una ramita de la misma hierba sobre la puerta, y no dice por qué. || The herb is a token that <a> and <b> shared on the night in question. <reason> <b> hangs one too. The two sprigs are the only evidence, and fire would remove it. || La hierba es un recuerdo que <a> y <b> compartieron aquella noche. <reason> <b> cuelga otra. Las dos ramitas son la única prueba, y el fuego la haría desaparecer.
<a> has fitted a new lock to a chest and given nobody a key. || <a> ha puesto una cerradura nueva a un arcón y no ha dado la llave a nadie. || The chest holds what <a> and <b> have agreed to keep. <reason> <b> has the second key and has promised not to use it. A promise is the weakest part of the lock. || El arcón guarda lo que <a> y <b> han acordado conservar. <reason> <b> tiene la segunda llave y ha prometido no usarla. Una promesa es la parte más débil de la cerradura.
<a> was seen sharing a bench with a person of whom {he|she} claims to have no opinion. || Vieron a <a> compartir un banco con alguien de quien dice no tener opinión. || The person is <b>, and the claim is a lie. They meet to compare what each remembers, and the stories have begun to differ. <reason> If they ever disagree openly, the secret will leak through the gap. || Esa persona es <b>, y la afirmación es una mentira. Se ven para comparar lo que cada uno recuerda, y las versiones han empezado a diferir. <reason> Si algún día discrepan en público, el secreto se escapará por la grieta.
<a> took another name for a day last year and nobody can say why. || <a> usó otro nombre durante un día el año pasado y nadie sabe por qué. || The other name was needed for a deed that <a> and <b> did together. <reason> The name is in a record somewhere, and <b> has the only other copy. Whoever finds it can shame them or help them. || Hizo falta el otro nombre para algo que <a> y <b> hicieron ((juntos|juntas)). <reason> El nombre consta en un registro, y <b> tiene la única otra copia. Quien lo encuentre podrá avergonzar o ayudar a ((los dos|las dos)).
<a> never contradicts a story told by a certain person, even when it is plainly wrong. || <a> no contradice nunca una historia contada por cierta persona, ni siquiera cuando es claramente falsa. || The person is <b>, and the story is the lie they share. <reason> The habit has begun to look odd to those who know both. One careful contradiction made in public would test how firm the pact is. || Esa persona es <b>, y la historia es la mentira que comparten. <reason> La costumbre ha empezado a parecer rara a quienes conocen a los dos. Una contradicción cuidadosa en público pondría a prueba lo firme que es el pacto.
""",
)


# Rumours about the people of the key roles and the joins (see
# ``hooks.society_blocks``). ``<motive>`` is what the person wants (an infinitive phrase, read after
# "wants to" or "quiere"), ``<p>`` the place of a keeper and ``<f>`` a faction in a join.

ROLES_4: dict[str, list[Text]] = {}

JOINS_4: dict[str, list[Text]] = {}

ROLES_4["ruler"] = block(
    """
A room of <a>'s house has been closed to the household, and the servants were told to forget it was ever there. || Han cerrado a la servidumbre una habitación de la casa de <a>, y les han dicho que olviden que existió. || The room holds what <a> needs to carry out a plan: papers, a map, a few things that would be misread. The door is the least of the precautions. A servant who found another way in would learn the whole of it. || En la habitación está lo que <a> necesita para llevar a cabo un plan: papeles, un mapa, algunas cosas que se malinterpretarían. La puerta es la menor de las precauciones. Un criado que encontrara otro modo de entrar se enteraría de todo.
<a> has been seen at dawn walking the edge of the settlement, counting something under {his|her} breath. || Han visto a <a> al amanecer recorrer el límite del lugar, contando algo en voz baja. || <a> is counting paces for a plan to reach a private aim, which needs land that is not yet {his|hers}. The paces are accurate. A neighbour who learns what the figures mean will have a price to ask. || <a> cuenta pasos para un plan que busca lograr un propósito privado, y que necesita tierra que aún no es suya. Los pasos están bien contados. El vecino que sepa qué significan las cifras podrá pedir un precio.
Petitioners say <a> listens to everyone and decides nothing. || Los solicitantes dicen que <a> escucha a todos y no decide nada. || It is not indecision: <a> is waiting for a letter that will make the decision, and has a private aim in the meantime. The petitioners are an audience. Bring the letter yourself and be thanked, or hold it and be feared. || No es indecisión: <a> espera una carta que tomará la decisión, y mientras tanto tiene un propósito privado. Los solicitantes son un público. Quien traiga la carta será agradecido; quien la retenga será temido.
<a> has sent for a mason, and nobody knows what is to be built. || <a> ha mandado llamar a un cantero, y nadie sabe qué se va a construir. || It is not a building but a tomb for somebody still living: <a> wants to settle the matter of {his|her} own memory and of what comes next. The mason has been sworn to silence and drinks more than he did. || No es un edificio sino una tumba para alguien que aún vive: <a> quiere dejar arreglado el asunto de su propia memoria y de algo que desea y no dice. El cantero ha jurado callar y bebe más que antes.
<a> gave an order and cancelled it before sunset, three times in one week. || <a> dio una orden y la anuló antes del ocaso, tres veces en una semana. || Somebody is giving the orders to <a> first, and then <a> thinks again. The someone wants <a> to look unreliable. <a> still has an agenda of {his|her} own, and a steady friend could bring {him|her} back to it. || Alguien le sugiere las órdenes a <a> primero, y luego <a> lo piensa mejor. Esa persona quiere que <a> parezca poco fiable. <a> sigue teniendo un propósito privado, y un amigo constante podría devolver{lo|la} a ello.
A stranger has been staying at <a>'s house for a month, and <a> calls {him|her} a cousin. || Un forastero lleva un mes alojado en casa de <a>, y <a> lo llama primo. || The stranger is nobody's cousin: {he|she} is an agent who advises <a> on how to get what {he|she} wants. The cousin is a convenient fiction, and the house is learning to keep it. If the fiction cracks, the advice will be seen for what it is. || El forastero no es primo de nadie: es un agente que aconseja a <a> cómo conseguir lo que quiere. El primo es una ficción cómoda, y la casa está aprendiendo a mantenerla. Si la ficción se agrieta, el consejo se verá tal como es.
<a> has begun to eat alone, and the servants say the dishes come back untouched. || <a> ha empezado a comer a solas, y los criados dicen que los platos vuelven intactos. || <a> is not ill: {he|she} is thinking about a decision tied to what {he|she} wants most, which is a private matter. The kitchen is anxious and has begun to talk. A doctor sent without an invitation would be thrown out. || <a> no está enferm{o|a}: está pensando en una decisión ligada a algo que desea y calla. La cocina está inquieta y ha empezado a hablar. Un médico enviado sin invitación sería echado.
<a> was heard laughing for the first time in a year, and servants say it came from a letter. || Oyeron reír a <a> por primera vez en un año, y los criados dicen que fue por una carta. || The letter is good news for those who share that aim, but it is from somebody <a> has not forgiven. {He|She} laughed because it was too late to matter. A reply would reopen a door that <a> thought shut. || La carta es buena noticia para quien comparta ese propósito, pero viene de alguien a quien <a> no ha perdonado. Se rió porque ya era tarde para que importara. Una respuesta reabriría una puerta que <a> creía cerrada.
Everybody says <a> has chosen a successor, though nobody knows whom. || Todos dicen que <a> ha elegido sucesor, aunque nadie sabe a quién. || There is no successor yet, only a list of three names that <a> keeps rearranging. The list is hidden in a place that those in the know might guess. Whoever sees it will understand what <a> wants something and keeps quiet about it. || Todavía no hay sucesor, solo una lista de tres nombres que <a> reordena una y otra vez. La lista está escondida en un lugar que quienes saben podrían adivinar. Quien la vea entenderá lo que <a> más desea: su propósito privado.
<a> has been giving away old coats from the wardrobe, with the maker's marks unpicked. || <a> está regalando abrigos viejos del armario, con las marcas del sastre descosidas. || The marks would identify <a> to people who ought not to know that {he|she} has been in a certain place. <a> is pursuing a goal of {his|her} own and does not want it traced. The coats are going to the poor, and some are already being worn in the wrong quarter. || Las marcas identificarían a <a> ante quienes no deben saber que ha estado en cierto lugar. <a> tiene una agenda propia y no desea que se rastree. Los abrigos van a los pobres, y algunos ya se llevan en el barrio equivocado.
""",
)

ROLES_4["councillor"] = block(
    """
<a> has stopped sitting beside an old ally at the council table. || <a> ha dejado de sentarse junto a un viejo aliado en la mesa del consejo. || The ally has not changed, but the votes ahead have: <a> has plans that nobody knows of, and the ally stands in the way. The change of seat is a signal to a third party. Whoever picks up the signal can choose a side. || El aliado no ha cambiado, pero sí las votaciones que vienen: <a> persigue un fin propio, y el aliado se interpone. El cambio de asiento es una señal para un tercero. Quien capte la señal podrá elegir bando.
<a> proposed a trivial rule at the last meeting, and the others voted it down with unusual anger. || <a> propuso una norma menor en la última reunión, y los demás la rechazaron con una ira inusual. || The rule was a test: <a> is working to an end of {his|her} own and needed to know who would vote against anything proposed by {him|her}. The anger was the answer. The list of the angry is now in <a>'s pocket. || La norma era una prueba: <a> tiene planes que nadie conoce y necesitaba saber quién votaría en contra de cualquier propuesta suya. La ira fue la respuesta. La lista de los furiosos está ya en el bolsillo de <a>.
People say <a>'s vote is for sale, and <a> has begun to take offence at the price. || Se dice que el voto de <a> está en venta, y <a> ha empezado a ofenderse por el precio. || It is half true: <a> would sell it, but only for something to reach a private aim, and nobody has offered that. The offers have been too low in money and too high in pretension. A good offer would be accepted at once. || Es verdad a medias: <a> lo vendería, pero solo por algo con que lograr un propósito privado, y nadie lo ha ofrecido. Las ofertas han sido demasiado bajas en dinero y demasiado altas en pretensión. Una buena oferta se aceptaría de inmediato.
<a> was seen leaving the house of an unlikely person after dark. || Vieron a <a> salir de la casa de una persona inesperada al anochecer. || The person is a prickly old foe with something <a> needs. They talked for hours and agreed on nothing, which is the start of an understanding. If the visit is made public, both will deny it, and the foe will lose face. || La persona es un viejo adversario espinoso que tiene algo que <a> necesita. Hablaron durante horas y no acordaron nada, que es el principio de un entendimiento. Si la visita se hace pública, los dos la negarán, y el adversario perderá prestigio.
<a> missed three meetings and then arrived with a speech that everybody thinks was written by somebody else. || <a> faltó a tres reuniones y luego llegó con un discurso que todos creen escrito por otro. || It was, and the writer is a clever outsider who has taken an interest in <a>'s private aim. The speech was good, and the outsider is not working for free. A little digging would find the outsider's real master. || Así fue, y el autor es un forastero inteligente al que le interesa que <a> logre su propósito privado. El discurso fue bueno, y el forastero no trabaja gratis. Un poco de averiguación encontraría a su verdadero amo.
A wagon of provisions was left at <a>'s door by somebody who would not say whose it was. || Un carro de provisiones fue dejado a la puerta de <a> por alguien que no quiso decir de quién era. || The wagon was a gift from a patron who expects a vote in return, since <a> has a private aim and the patron has noticed. <a> has not decided whether to accept. A refusal will anger the patron; an acceptance will anger others. || El carro era un regalo de un mecenas que espera un voto a cambio, pues <a> trabaja con un fin propio y el mecenas lo ha notado. <a> no ha decidido si aceptar. Un rechazo irritará al mecenas; una aceptación irritará a otros.
<a> abstained for the first time in ten years, and the whole table looked up. || <a> se abstuvo por primera vez en diez años, y toda la mesa levantó la vista. || <a> abstained because both sides had asked for the vote and neither offered anything that would help to reach a private aim. The abstention was a price tag. Both sides will return with a better offer. || <a> se abstuvo porque las dos partes habían pedido el voto y ninguna ofrecía nada que ayudara a lograr un propósito privado. La abstención fue una etiqueta de precio. Las dos partes volverán con una oferta mejor.
<a> is spreading word that the council is too large, an idea that nobody remembers proposing. || <a> va diciendo que el consejo es demasiado grande, una idea que nadie recuerda haber propuesto. || The idea was planted by <a>, who has an agenda of {his|her} own and would gain from a smaller table. A smaller table would shut out the three who oppose it. Those three have not yet understood what is happening. || La idea la sembró <a>, que tiene un propósito privado y ganaría con una mesa más pequeña. Una mesa más pequeña dejaría fuera a los tres que se oponen. Esos tres aún no han comprendido lo que ocurre.
<a> has begun to take notes at every meeting, in a book that is kept locked. || <a> ha empezado a tomar notas en todas las reuniones, en un libro que guarda bajo llave. || The book records who promised what and when, so that <a> can claim a debt when the time comes. It is also a danger: if it were opened it would embarrass half the table. A thief would be popular. || El libro registra quién prometió qué y cuándo, para que <a> pueda reclamar una deuda cuando llegue el momento de actuar. También es un peligro: si se abriera, avergonzaría a media mesa. Un ladrón sería muy popular.
<a> has offered to pay for the repair of the hall from {his|her} own purse, and the others suspect a trick. || <a> se ha ofrecido a pagar de su bolsillo la reparación de la sala, y los demás sospechan un truco. || It is a trick of a sort: the repair will bear <a>'s mark, and a name on the roof helps those who share that aim. But the generosity is real, and the roof does need it. Refuse and the roof falls; accept and <a> gains a vote. || Es un truco, en cierto modo: la reparación llevará la marca de <a>, y un nombre en el tejado ayuda a quien comparte ese propósito. Pero la generosidad es real, y el tejado lo necesita. Si se rechaza, el tejado se cae; si se acepta, <a> gana un voto.
""",
)

ROLES_4["informal_leader"] = block(
    """
When a dispute starts, children run to fetch <a> before anybody with a title. || Cuando empieza una disputa, los niños corren a buscar a <a> antes que a nadie con un título. || The children are right: <a> settles things better than the officials do, and has a quiet way of making each side think it won. <a> is pursuing a goal of {his|her} own, and the goodwill of the street is the means. An official who envies this would try to take it. || Los niños tienen razón: <a> resuelve las cosas mejor que los cargos oficiales, y tiene un modo discreto de hacer que cada parte crea haber ganado. <a> tiene una agenda propia, y la buena voluntad de la calle es el medio. Un cargo oficial que lo envidie intentará quitárselo.
<a> is always the first to arrive at a funeral and the last to leave, and the families expect it. || <a> es siempre el primero en llegar a un entierro y el último en irse, y las familias lo esperan. || It is a habit of respect that has become a kind of power: every family owes <a> a quiet thank-you. <a> has plans that nobody knows of and is gathering the thanks as other people gather coins. The day it is called in will be a surprise. || Es una costumbre de respeto que se ha convertido en una forma de poder: cada familia debe a <a> un agradecimiento callado. <a> persigue un fin propio y recoge esos agradecimientos como otros recogen monedas. El día que los reclame será una sorpresa.
<a> has been asked to speak at the next gathering, and has asked what will be said. || Han pedido a <a> que hable en la próxima reunión, y <a> ha preguntado qué se dirá. || <a> will not speak without knowing who wrote the invitation: the speech could be a trap, and <a> is working to an end of {his|her} own. The organiser is hiding a motive of {his|her} own. A friend who found the real author would earn a debt. || <a> no hablará sin saber quién escribió la invitación: el discurso podría ser una trampa, y <a> tiene planes que nadie conoce. El organizador oculta un motivo propio. Un amigo que descubriera al autor verdadero ganaría una deuda.
Three households are said to follow <a>'s advice on when to plant, to marry or to sell. || Dicen que tres familias siguen los consejos de <a> sobre cuándo sembrar, casarse o vender. || It is two households, and one that pretends. The pretender hopes to use the connection for its own wish. <a> knows, and uses the pretender to a private aim. The balance is delicate, and a single wrong piece of advice would upset it. || Son dos familias, y una que finge. La que finge espera usar el vínculo para sus propios deseos. <a> lo sabe, y se sirve de ella para lograr un propósito privado. El equilibrio es delicado, y un solo consejo equivocado lo rompería.
<a> mends quarrels in the yard behind the oldest house, and never in public. || <a> arregla las disputas en el patio de detrás de la casa más antigua, y nunca en público. || The yard has a bench and a rule: nothing said there is repeated. <a> has heard secrets that would make several people choose their words carefully. {He|She} has never used them. The yard is a treasure to a spy. || El patio tiene un banco y una norma: nada de lo que se diga allí se repite. <a> ha oído secretos que harían que varias personas midieran sus palabras. Nunca los ha usado. El patio es un tesoro para un espía.
Somebody has begun to copy <a>'s way of speaking, down to the pauses. || Alguien ha empezado a copiar el modo de hablar de <a>, hasta las pausas. || The copyist is a young person who hopes to reach a private aim as <a> did, without the years of work. People already take the imitation for the original. <a> is flattered and a little frightened. A word of guidance would shape the young one. || Quien copia es una persona joven que espera lograr un propósito privado como lo hizo <a>, sin los años de trabajo. La gente ya toma la imitación por el original. <a> está halagad{o|a} y un poco asustad{o|a}. Una palabra de guía moldearía a esa persona joven.
<a> has twice refused a seat at the council, and the seat is still kept empty. || <a> ha rechazado dos veces un puesto en el consejo, y el puesto sigue vacío. || The council keeps the seat because it fears what <a> would do outside it. <a> prefers to stay out, since a title would cost the street's trust and make it harder to reach a private aim. A rival will take the seat in time. || El consejo mantiene el puesto vacío porque teme lo que <a> haría fuera. <a> prefiere quedarse al margen, porque un título le costaría la confianza de la calle y le dificultaría lograr un propósito privado. Un rival ocupará el puesto con el tiempo.
<a> has started to carry a notebook, and the street is unsure whether to be flattered or afraid. || <a> ha empezado a llevar una libreta, y la calle no sabe si sentirse halagada o asustada. || The notebook holds the small debts of everybody on the street, in order that <a> can arrange who owes whom. It is more kindness than threat. If the notebook is read, however, it will look like a threat. || La libreta recoge las pequeñas deudas de todos en la calle, para que <a> pueda organizar quién debe a quién. Es más amabilidad que amenaza. Pero si la leen, parecerá una amenaza.
People bring <a> their quarrels in a basket of fruit, and the bigger the quarrel, the better the fruit. || La gente lleva sus disputas a <a> en una cesta de fruta, y cuanto mayor es la disputa, mejor es la fruta. || It began as a joke and has become a fee: <a> is paid in kind and has a private aim, and the fruit is not enough. A word from <a> to the right buyer could turn the basket into something more. || Empezó como una broma y se ha vuelto una tarifa: a <a> le pagan en especie y trabaja con un fin propio, y la fruta no basta. Una palabra de <a> al comprador adecuado convertiría la cesta en algo más.
<a> has begun to refuse invitations to certain tables, and the tables have noticed. || <a> ha empezado a rechazar invitaciones a ciertas mesas, y las mesas lo han notado. || The tables are those of a faction that wants <a>'s name, and <a> is keeping clear in order to reach a private aim without owing anybody. The refusals are polite; the next ones will not be. A neutral table could offer <a> a safe place. || Las mesas son las de una facción que quiere el nombre de <a>, y <a> se mantiene al margen para lograr un propósito privado sin deberle nada a nadie. Los rechazos son corteses; los próximos no lo serán. Una mesa neutral podría ofrecer a <a> un lugar seguro.
""",
)

ROLES_4["law"] = block(
    """
The watch has begun to knock before it enters a house, and nobody knows who gave the order. || La ronda ha empezado a llamar antes de entrar en una casa, y nadie sabe quién dio la orden. || <a> gave it, quietly, because {he|she} has an agenda of {his|her} own and a feared watch cannot. Some like the change; others think it a sign of weakness. A criminal who has noticed will use the extra moment. || Lo ordenó <a> en voz baja, porque tiene un propósito privado y una ronda temida no puede. A unos les gusta el cambio; otros lo ven como una debilidad. Un delincuente que lo haya notado aprovechará ese instante.
<a> was seen putting a stranger on the road at night with a bag of provisions. || Vieron a <a> poner a un forastero en el camino de noche con una bolsa de provisiones. || The stranger was wanted elsewhere for something that <a> thinks unjust, and <a> is pursuing a goal of {his|her} own, so the law bends. If the stranger is caught, <a> will have to explain. A pursuer asking at the road will learn the truth. || Reclamaban al forastero en otra parte por algo que <a> juzga injusto, y <a> tiene una agenda propia, de modo que la ley se dobla. Si lo atrapan, <a> tendrá que dar explicaciones. Un perseguidor que pregunte en el camino sabrá la verdad.
The cells have been empty for a month, and <a> calls it the best month in years. || Las celdas llevan un mes vacías, y <a> lo llama el mejor mes en años. || There is less crime, but only because <a> has been settling cases without a record, and has plans that nobody knows of. The method works and is illegal. An auditor would find a settlement full of unwritten debts. || Hay menos delitos, pero solo porque <a> ha estado resolviendo casos sin dejar registro, y persigue un fin propio. El método funciona y es ilegal. Un inspector encontraría un lugar lleno de deudas sin escribir.
<a> has asked the watch to learn the names of every dog in the quarter. || <a> ha pedido a la ronda que aprenda los nombres de todos los perros del barrio. || It sounds foolish but has a purpose: a dog that knows the watch does not bark, and <a> wants quiet rounds in order to reach a private aim. The idea works so well that thieves have begun to bribe the dogs. || Suena a tontería, pero tiene un fin: un perro que conoce a la ronda no ladra, y <a> quiere rondas silenciosas para lograr un propósito privado. La idea funciona tan bien que los ladrones han empezado a sobornar a los perros.
A seal of the watch has gone missing, and <a> has said nothing about it. || Ha desaparecido un sello de la ronda, y <a> no ha dicho nada. || <a> knows who has it and is working to an end of {his|her} own, so is waiting for the seal to be used. The wait is dangerous: whoever signs a false order will have a week of power. Warn the right person, or steal it back. || <a> sabe quién lo tiene y tiene planes que nadie conoce, así que espera a que se use el sello. La espera es peligrosa: quien firme una orden falsa tendrá una semana de poder. Hay que avisar a quien corresponda, o robarlo de vuelta.
<a> has begun to wear plain clothes on the rounds, to the annoyance of the uniformed. || <a> ha empezado a vestir de paisano en las rondas, para fastidio de los uniformados. || <a> has a plan, and the uniform is an obstacle: people stop talking when it appears. In plain clothes <a> hears what nobody tells the watch. The uniformed fear that <a> is spying on them. || <a> tiene un plan, y el uniforme es un obstáculo: la gente deja de hablar cuando aparece. De paisano, <a> oye lo que nadie cuenta a la ronda. Los uniformados temen que <a> los espíe.
<a> let a known thief walk free, and the thief now guides the watch through the back lanes. || <a> dejó libre a un ladrón conocido, y ahora el ladrón guía a la ronda por los callejones. || The thief is paying a debt, and <a> has a private aim, which the thief's knowledge helps. The arrangement is unlawful and effective. If the thief is hurt, <a> will be blamed, and the watch will split. || El ladrón paga una deuda, y <a> trabaja con un fin propio, algo en lo que ayuda lo que sabe el ladrón. El arreglo es ilegal y eficaz. Si hieren al ladrón, culparán a <a> y la ronda se dividirá.
<a> asks every suspect the same three questions, and always the same one last. || <a> hace a todo sospechoso las mismas tres preguntas, y siempre la misma la última. || The last question is about a stolen thing that <a> has never been able to find, and hopes to profit by finding it. Nobody has answered it, but the way they fail to answer is informative. A suspect who answers it right is guilty of something else. || La última pregunta es sobre un objeto robado que <a> nunca ha podido encontrar, y espera sacar provecho encontrándolo. Nadie la ha contestado, pero el modo de no contestar es revelador. Un sospechoso que la responda bien es culpable de otra cosa.
The watch's logbook has a page torn out, and the clerk is nervous. || Al libro de la ronda le falta una página arrancada, y el escribiente está nervioso. || The page was torn out by <a>, who has an agenda of {his|her} own and had to hide a name written there. The clerk copied it before it vanished, and has a copy in a drawer. The copy is worth more than the clerk knows. || La página la arrancó <a>, que tiene un propósito privado y tuvo que ocultar un nombre escrito allí. El escribiente la copió antes de que desapareciera, y guarda la copia en un cajón. La copia vale más de lo que él sabe.
<a> was seen paying a fine out of {his|her} own pocket. || Vieron a <a> pagar una multa de su propio bolsillo. || The fine was for somebody whom <a> arrested and who could not pay; <a> is pursuing a goal of {his|her} own and thinks a clean record in the quarter helps. It is a kind act and also a lever: the person fined now owes the watch. || La multa era de alguien a quien <a> detuvo y que no podía pagar; <a> tiene una agenda propia y cree que un registro limpio en el barrio ayuda. Es un acto amable y también una palanca: la persona multada debe ahora un favor a la ronda.
""",
)

ROLES_4["officer"] = block(
    """
<a> has asked for leave three times and been refused three times, and goes out at night anyway. || <a> ha pedido permiso tres veces y se lo han negado tres veces, y aun así sale de noche. || <a> goes to meet a person who could help {him|her} to reach a private aim, and cannot be seen doing it. The missed nights are noticed. A sergeant who covers for <a> would make a friend; one who reports it, an enemy. || <a> va a ver a alguien que podría ayudar{lo|la} a lograr un propósito privado, y no pueden verlo. Se notan las noches que falta. Un sargento que lo encubra se ganará un amigo; uno que lo denuncie, un enemigo.
The sergeant says <a> never sleeps, and the soldiers have begun to fear it. || El sargento dice que <a> nunca duerme, y los soldados han empezado a temerlo. || <a> sleeps little because {he|she} has plans that nobody knows of and is working at it every night. The soldiers' fear is a useful by-product. A soldier who found out what the work is would be in <a>'s confidence. || <a> duerme poco porque persigue un fin propio y trabaja en ello cada noche. El miedo de los soldados es un subproducto útil. Un soldado que averiguara en qué consiste el trabajo entraría en la confianza de <a>.
<a> has begun to teach the recruits a song instead of drills. || <a> ha empezado a enseñar una canción a los reclutas en lugar de los ejercicios. || The song carries the signals of a march, hidden in the stanzas, and <a> wants a company that can move without orders. The commander thinks it is a morale exercise. A tune sung in the wrong place would give the game away. || La canción lleva escondidas en los versos las señales de una marcha, y <a> quiere una compañía que se mueva sin órdenes. El comandante cree que es un ejercicio de moral. Una melodía cantada en mal sitio descubriría el juego.
A box of arrows has gone missing, and <a> has not reported it. || Ha desaparecido una caja de flechas, y <a> no lo ha denunciado. || <a> took them to equip a few trusted people, since {he|she} is working to an end of {his|her} own and the armoury will not issue them. The count will come out short at the next inspection. Whoever returns the box in time becomes a trusted friend. || <a> las tomó para equipar a unos pocos de confianza, porque tiene planes que nadie conoce y el arsenal no las entrega. La cuenta saldrá corta en la próxima inspección. Quien devuelva la caja a tiempo se ganará a un amigo de confianza.
<a> was seen sharing a flask with an old enemy from another post. || Vieron a <a> compartir una petaca con un viejo enemigo de otro puesto. || The enemy is an informant, and <a> has a private aim, which needs news from the other post. The flask is part of the price. If the other post learns of it, the informant will lose {his|her} place and <a> an ally. || El enemigo es un informante, y <a> trabaja con un fin propio, para lo cual necesita noticias del otro puesto. La petaca es parte del precio. Si el otro puesto se entera, el informante perderá su sitio y <a> a un aliado.
<a> requested a transfer to the farthest post and withdrew it the next day. || <a> pidió un traslado al puesto más lejano y lo retiró al día siguiente. || A letter had made the request look foolish: <a> has an agenda of {his|her} own and cannot do it from far away. Somebody might have written the letter on purpose to get <a> out of the way. Find the writer and you find the rival. || Una carta hizo que la petición pareciera absurda: <a> tiene un propósito privado y no puede hacerlo desde lejos. Alguien pudo escribir la carta a propósito para apartar a <a>. Quien encuentre al autor encontrará al rival.
<a> returned from the last patrol with a limp and a story that does not add up. || <a> volvió de la última patrulla cojeando y con una historia que no cuadra. || The patrol met something that <a> did not report, because the report would stop {him|her} from trying to reach a private aim. The limp is real; the story is not. A soldier who was with <a> remembers better and is frightened. || La patrulla se encontró con algo que <a> no informó, porque el informe le impediría seguir adelante. La cojera es real; la historia no. Un soldado que iba con <a> lo recuerda mejor y tiene miedo.
<a> has doubled the guards at the lowest post and halved them at the highest. || <a> ha doblado la guardia del puesto más bajo y la ha reducido a la mitad en el más alto. || The order looks mistaken and is deliberate: <a> is pursuing a goal of {his|her} own and needs the high post empty for a few nights. Whoever uses the gap will be doing <a> a favour without knowing. The commander is certain to notice soon. || La orden parece un error y es deliberada: <a> tiene una agenda propia y necesita el puesto alto vacío unas noches. Quien aproveche el hueco hará un favor a <a> sin saberlo. El comandante lo notará muy pronto.
<a> was heard promising the recruits that nobody would be sent to a certain place. || Oyeron a <a> prometer a los reclutas que nadie sería enviado a cierto lugar. || The promise is a gamble: <a> has plans that nobody knows of and has heard that the orders may change. If the orders come, <a> will have to break the promise or disobey. The recruits have already begun to trust the promise. || La promesa es una apuesta: <a> persigue un fin propio y ha oído que las órdenes pueden cambiar. Si llegan, <a> tendrá que romper la promesa o desobedecer. Los reclutas ya han empezado a fiarse de ella.
<a> was seen reading a letter at the watchtower and burning it afterwards. || Vieron a <a> leer una carta en la atalaya y quemarla después. || The letter offered <a> a way to reach a private aim in exchange for a small betrayal. <a> burned the letter but not the thought. The sender will write again, and the second letter will be more specific. || La carta ofrecía a <a> un modo de avanzar a cambio de una pequeña traición. <a> quemó la carta pero no la idea. El remitente escribirá de nuevo, y la segunda carta será más concreta.
""",
)

ROLES_4["worship"] = block(
    """
The offerings are heavier this season, and <a> spends them before they can be counted. || Las ofrendas son más cuantiosas esta temporada, y <a> las gasta antes de que puedan contarse. || <a> is working to an end of {his|her} own and has found that faith is easier to fund than to explain. The accounts are clean for now, because nothing is written. An auditor from outside the faith would find a lot of beneficial things and no receipts. || <a> tiene planes que nadie conoce y ha descubierto que la fe es más fácil de financiar que de explicar. Las cuentas están limpias por ahora, porque no se escribe nada. Un inspector ajeno a la fe encontraría muchas cosas buenas y ningún recibo.
<a> has begun to preach in the open air, where the old walls cannot echo it. || <a> ha empezado a predicar al aire libre, donde los viejos muros no pueden hacer eco. || The echo carried a murmur of dissent, and <a> has a private aim. In the open the dissent is quieter but the crowd is larger. The dissenters have begun to gather at the edge. || El eco llevaba un murmullo de discrepancia, y <a> trabaja con un fin propio. Al aire libre la discrepancia suena más baja, pero la multitud es mayor. Los discrepantes han empezado a reunirse en el borde.
A candle burns all night in <a>'s window, and it is not a holy day. || Una vela arde toda la noche en la ventana de <a>, y no es día santo. || It is a signal to somebody who has an agenda of {his|her} own as <a> does. The candle says that it is safe to come. If it goes out, the visitor will think the faith has been betrayed. || Es una señal para alguien que tiene un propósito privado como <a>. La vela dice que es seguro acercarse. Si se apaga, el visitante creerá que la fe ha sido traicionada.
<a> asked the faithful to bring no gifts to the next feast, and they are suspicious. || <a> ha pedido a los fieles que no lleven regalos a la próxima fiesta, y ellos desconfían. || The request is sincere: <a> is pursuing a goal of {his|her} own and thinks that gifts have turned worship into trade. The faithful suspect a trap, since the temple is poor. A patron could settle the matter with one quiet gift. || La petición es sincera: <a> tiene una agenda propia y cree que los regalos han convertido el culto en un comercio. Los fieles sospechan una trampa, pues el templo es pobre. Un bienhechor podría zanjar el asunto con un donativo discreto.
<a> refused to bless a certain marriage and will give no reason. || <a> se negó a bendecir cierto matrimonio y no quiere dar razones. || The reason is a secret of the confessional: one of the pair has promised something to the faith that the marriage would break. <a>'s own plans would suffer. The couple will go to a rival temple. || El motivo es un secreto de confesión: uno de los dos prometió algo a la fe que el matrimonio rompería. los planes de <a> saldrían perdiendo. La pareja acudirá a un templo rival.
<a> was seen digging in the grounds at night, and the gravekeeper says nothing. || Vieron a <a> cavando de noche en los terrenos, y el sepulturero no dice nada. || <a> is burying, not digging up: a box that holds what stands in the way of {his|her} private aim. The gravekeeper knows and keeps quiet for a price. Dig the box up and you will hold the faith's quiet shame. || <a> está enterrando, no desenterrando: una caja con lo que se interpone en su propósito privado. El sepulturero lo sabe y calla por un precio. Quien desentierre la caja tendrá la vergüenza callada de la fe.
The old prayers are being sung in a new order, and the oldest worshippers weep. || Las viejas oraciones se cantan ahora en otro orden, y los fieles más ancianos lloran. || <a> found the old order in a damaged book and means to restore it, for a purpose of {his|her} own. The old worshippers weep from joy, not grief, but the young think it is mockery. A priest of another house would call it heresy. || <a> halló el orden antiguo en un libro dañado y piensa restaurarlo, con un propósito propio. Los ancianos lloran de alegría, no de pena, pero los jóvenes creen que es burla. Un sacerdote de otra casa lo llamaría herejía.
<a> has begun to leave the door open all night. || <a> ha empezado a dejar la puerta abierta toda la noche. || <a> has plans that nobody knows of and believes that a shelter will draw the lost to the faith. It has also drawn thieves, a runaway and a person of rank in hiding. Each of them has asked for something different. || <a> persigue un fin propio y cree que un refugio atraerá a los perdidos a la fe. También ha atraído a ladrones, a un fugitivo y a una persona de rango escondida. Cada uno ha pedido algo distinto.
<a> sent three novices away without a word of explanation. || <a> despidió a tres novicios sin una palabra de explicación. || The novices were not at fault: they had begun to see that <a> pursues an aim of {his|her} own in ways the faith does not approve. <a> sent them away to protect them, and will not say so. Find them and they may speak. || Los novicios no tenían culpa: habían empezado a ver que <a> persigue un fin propio de formas que la fe no aprueba. <a> los despidió para protegerlos, y no lo dirá. Quien los encuentre podría hacerlos hablar.
Visitors say <a> hears confessions more willingly from strangers than from neighbours. || Los visitantes dicen que <a> escucha confesiones con más gusto a forasteros que a vecinos. || A stranger is a safe person to ask about what <a> is really after: a secret that has no ties. <a> has learned a lot that way and has told nobody, but it shows in sermons. A listener who attends many would piece it together. || Un forastero es alguien seguro a quien preguntar por lo que <a> persigue en realidad: un secreto sin ataduras. <a> ha aprendido mucho así y no ha dicho nada, pero se nota en los sermones. Quien escuche muchos podría reconstruirlo.
""",
)

ROLES_4["keeper"] = block(
    """
<a> has put up a new sign over <p>, and nobody knows who painted it. || <a> ha colgado un rótulo nuevo sobre <p>, y nadie sabe quién lo pintó. || The painter was a person of the quarter who owes <a> a favour, and the sign carries a secret mark that a few customers understand. <a> is working to an end of {his|her} own and the mark brings those customers. A rival has noticed and is looking for the key. || Lo pintó alguien del barrio que debe un favor a <a>, y el rótulo lleva una marca secreta que algunos clientes entienden. <a> tiene planes que nadie conoce y la marca atrae a esos clientes. Un rival lo ha notado y busca la clave.
The prices at <p> have not changed in years, and <a> will not say how that is possible. || Los precios de <p> no han cambiado en años, y <a> no quiere decir cómo es posible. || A silent supplier sells to <a> below cost, in return for a place to hide something. <a> has a private aim and cannot afford to question. A day when the supplier stops would be a bad one for <p>. || Un proveedor callado vende a <a> por debajo del coste, a cambio de un sitio donde esconder algo. <a> trabaja con un fin propio y no puede permitirse preguntar. El día que el proveedor deje de venir será malo para <p>.
Customers of <p> say <a> now gives them more than they pay for, and nobody trusts it. || Los clientes de <p> dicen que <a> les da ahora más de lo que pagan, y nadie se fía. || <a> is trying to buy goodwill, since {he|she} has an agenda of {his|her} own and needs friends in the quarter. The generosity is real but the books are not. A month of this will empty the till. || <a> intenta comprar simpatías, porque tiene un propósito privado y necesita amigos en el barrio. La generosidad es real, pero las cuentas no. Un mes así vaciará la caja.
<a> locks up <p> an hour early every day and is gone before anyone can ask why. || <a> cierra <p> una hora antes cada día y desaparece antes de que nadie pregunte por qué. || The hour is for a lesson, a visit or a task that helps <a> to reach a private aim, and the place does not suffer much. Regulars have begun to arrive early to catch <a>. A friend who learned where {he|she} goes could be of use. || Esa hora es para una lección, una visita o una tarea que ayuda a <a> a lograr un propósito privado, y el negocio no sufre mucho. Los habituales han empezado a llegar pronto para pillar a <a>. Un amigo que supiera adónde va podría ser útil.
A mark has appeared on the door of <p> and <a> scrubs it off every morning. || Ha aparecido una marca en la puerta de <p> y <a> la borra cada mañana. || The mark is put there by somebody who wants <a> to know that {he|she} is watched, since <a> is pursuing a goal of {his|her} own and somebody disapproves. It will be drawn again, and bigger. Catch the artist and you catch the critic. || La marca la pone alguien que quiere que <a> sepa que lo vigilan, pues <a> tiene una agenda propia y a alguien no le parece bien. Volverá a dibujarse, más grande. Quien atrape al autor atrapará al crítico.
<a> has started to sell something at <p> that was never sold there before. || <a> ha empezado a vender en <p> algo que nunca se había vendido allí. || The new goods fund <a>'s private aim, and come from a source that does not want to be named. Regulars are intrigued and rivals suspicious. A rival who asked the right question at the right time could learn the source. || La nueva mercancía financia el propósito privado de <a>, y viene de una fuente que no quiere ser nombrada. Los habituales sienten curiosidad y los rivales sospechan. Un rival que hiciera la pregunta oportuna podría averiguar la fuente.
Strangers leave parcels at <p>, and <a> hands them on to others without a word. || Unos desconocidos dejan paquetes en <p>, y <a> los entrega a otros sin una palabra. || <a> is a link in a chain that carries messages and small goods, and does it to reach a private aim. The parcels are harmless, so far. The day one is not, the place will have to answer for it. || <a> es un eslabón de una cadena que lleva mensajes y géneros pequeños, y lo hace para lograr un propósito privado. Los paquetes son inofensivos, por ahora. El día que uno no lo sea, el lugar tendrá que responder.
<a> sleeps in <p> now, and has sold the house. || <a> duerme ahora en <p>, y ha vendido la casa. || The house was sold to raise the money to reach a private aim, and nobody has been told. The shop has a bed in the back that smells of damp. A buyer who knew would offer less for the shop too. || La casa se vendió para reunir el dinero con que lograr un propósito privado, y nadie lo sabe. El local tiene una cama en la trastienda que huele a humedad. Un comprador que lo supiera ofrecería menos también por el local.
The oldest customer of <p> has not come in for a month, and <a> does not speak of it. || El cliente más antiguo de <p> no ha venido en un mes, y <a> no habla de ello. || The customer has died or left, and the loss is bigger than it seems: the customer used to pay for <a>'s private aim. <a> grieves in private, and the till shows it. A kind word would be remembered. || El cliente ha muerto o se ha ido, y la pérdida es mayor de lo que parece: él costeaba el propósito privado de <a>. <a> lo llora en privado, y la caja lo muestra. Una palabra amable se recordaría.
<a> has stopped serving a certain regular of <p>, and the regular has stopped coming. || <a> ha dejado de atender a cierto cliente habitual de <p>, y el cliente ha dejado de venir. || The regular asked <a> for something that goes against {his|her} private aim, and <a> refused. The regular is angry and well connected. A word from a mutual friend would mend it, and a word from an enemy would make it a feud. || El cliente pidió a <a> algo que choca con su propósito privado, y <a> se negó. El cliente está enfadado y tiene buenos contactos. Una palabra de un amigo común lo arreglaría, y una de un enemigo lo convertiría en enemistad.
""",
)

# a leads <f>, b is the ruler; no bond between them is stored
JOINS_4["leader_and_ruler"] = block(
    """
Messengers of <f> stop at <b>'s door at the hour when nobody is there to receive them. || Los mensajeros <f_de> llaman a la puerta de <b> a la hora en que nadie está para recibirlos. || The hour is chosen on purpose: <a>, who leads <f>, wants a message delivered but not an answer, because the aim is to <goal>. <b> reads every one and acts on none. A messenger who is stopped at the door would reveal what is being sent. || La hora está elegida a propósito: <a>, que dirige <f>, quiere que el mensaje llegue pero no una respuesta, porque el fin es <goal>. <b> lee todos y no obra con ninguno. Un mensajero detenido en la puerta revelaría lo que se envía.
<b> was seen at the meeting place of <f>, and the street says it was a mistake. || Vieron a <b> en el lugar donde se reúne <f>, y la calle dice que fue un error. || It was no mistake: <b> was invited by <a> to hear the aim of <f>, which is to <goal>, and went to find out whether to fear it. The rumour of an error was started by <b>'s household. A second visit would be a decision. || No fue un error: <a> invitó a <b> a oír el fin de <f>, que es <goal>, y <b> fue a ver si debía temerlo. El rumor del error lo difundió la casa de <b>. Una segunda visita sería una decisión.
Every Sunday <a>, who leads <f>, sends <b> a basket of fruit, and the basket comes back empty. || Cada domingo <a>, que dirige <f>, envía a <b> una cesta de fruta, y la cesta vuelve vacía. || The fruit is eaten, but the answers that should come back with the basket do not. <a> wants <b>'s help to <goal> and is sending the same offer in a different form each week. <b> is amused and has not yet refused. || La fruta se come, pero las respuestas que deberían volver con la cesta no vuelven. <a> quiere la ayuda de <b> para <goal> y envía la misma oferta con una forma distinta cada semana. A <b> le divierte y aún no ha dicho que no.
Whenever <b> issues an order, <f> holds a small celebration the next night. || Siempre que <b> da una orden, <f> celebra una pequeña fiesta a la noche siguiente. || The celebrations mark orders that suit <f>'s aim, which is to <goal>, and <b> sometimes does so without knowing. <a> keeps count. A rival of <f> who learned the calendar could make <b> give an order for the wrong reason. || Las fiestas celebran órdenes que convienen al fin de <f>, que es <goal>, y <b> a veces las da sin saberlo. <a> lleva la cuenta. Un rival de <f> que conociera el calendario podría lograr que <b> diera una orden por un motivo equivocado.
<b> and <a> were seen arguing in the open and then shaking hands. || Vieron discutir a <b> y a <a> a la vista de todos, y luego darse la mano. || The argument was real; the handshake was a bargain. <a> will help <b> with something that <b> needs, in return for a promise on what <f> wants: to <goal>. The promise has no witness. Be the witness and you have both. || La discusión fue real; el apretón de manos, un trato. <a> ayudará a <b> en algo que necesita, a cambio de una promesa sobre lo que quiere <f>: <goal>. La promesa no tiene testigo. Quien sea el testigo los tendrá a los dos.
People say <f> has bought the loyalty of <b>'s steward. || Dicen que <f> ha comprado la lealtad del administrador de <b>. || It has not bought it, only rented it: the steward tells <a> when <b> is in a good mood, and <f> uses the moment to ask for what it wants, which is to <goal>. The steward is aware that it is dangerous. Pay better and the arrangement ends. || No la ha comprado, solo alquilado: el administrador avisa a <a> cuando <b> está de buen humor, y <f> aprovecha el momento para pedir lo que quiere, que es <goal>. El administrador sabe que es peligroso. Quien pague mejor acabará con el trato.
Wagers are being taken in the inns on whether <b> will invite <a> to the next feast. || En las posadas se aceptan apuestas sobre si <b> invitará a <a> a la próxima fiesta. || <a> has been waiting for the invitation for a year, since the aim of <f> is to <goal> and a seat at <b>'s table would help. <b> knows it, and enjoys the wait. Whoever whispers a reason to invite would be well thanked. || <a> espera la invitación desde hace un año, pues el fin de <f> es <goal> y un asiento en la mesa de <b> ayudaría. <b> lo sabe y disfruta de la espera. Quien susurre una razón para invitar será bien recompensado.
<f> has stopped paying a certain levy, and <b> has let it pass. || <f> ha dejado de pagar cierta cuota, y <b> lo ha dejado pasar. || <b> has noticed and is saving it. The levy is small; the example is not. <a> is testing how far <f> can go in its aim to <goal> before <b> reacts. When <b> does, it will be firm. || <b> se ha dado cuenta y se lo guarda. La cuota es pequeña; el ejemplo, no. <a> pone a prueba hasta dónde puede llegar <f> en su propósito, que es <goal>, antes de que <b> reaccione. Cuando <b> lo haga, será con firmeza.
<b> has begun to praise <f> in speeches, and <f> has not asked for it. || <b> ha empezado a elogiar a <f> en sus discursos, y <f> no lo ha pedido. || The praise is a trap or a courtship: <b> praises what <f> already does so as to claim a share of the credit when <f> succeeds in its aim to <goal>. <a> is wary and would like the praise to stop. || Los elogios son una trampa o un cortejo: <b> alaba lo que <f> ya hace para reclamar parte del mérito cuando <f> logre su propósito: <goal>. <a> desconfía y preferiría que los elogios cesaran.
A letter from <f> to <b> was read aloud in the wrong house. || Una carta de <f> para <b> se leyó en voz alta en la casa equivocada. || The letter, written by <a>, asked for <b>'s support in <f>'s aim to <goal>, and was not meant to be heard. The wrong house was enemy of both. A copy of the letter has gone round, and <b> must now decide whether to answer in public. || La carta, escrita por <a>, pedía a <b> apoyo para el fin de <f> de <goal>, y no estaba hecha para oírse. La casa equivocada era enemiga de los dos. Una copia de la carta ha circulado, y <b> debe decidir ahora si responde en público.
""",
)

# a runs the notable place <p> and belongs to <f> (or leads it); b leads <f>
JOINS_4["member_place"] = block(
    """
The back room of <p> has been taken for the first night of every month, and nobody knows by whom. || La trastienda de <p> está reservada la primera noche de cada mes, y nadie sabe por quién. || By <f>: <a> lends the room to its meetings, which serve its aim to <goal>. The monthly night is the only one in which <p> is closed before dusk. A watcher with patience would see the faces. || Por <f>: <a> presta la sala a sus reuniones, que sirven a su propósito: <goal>. La noche mensual es la única en que <p> cierra antes del anochecer. Un vigilante con paciencia vería las caras.
<p> has begun to serve a dish that nobody ordered, and members of <f> always eat it. || <p> ha empezado a servir un plato que nadie ha pedido, y los miembros <f_de> siempre lo comen. || The dish is a password: <a> serves it only to members, and it tells <a> who is attending. <f> does it to <goal> without asking for names. Anyone who orders the dish will be watched. || El plato es una contraseña: <a> lo sirve solo a los miembros, y así sabe quién asiste. <f> lo hace para <goal> sin pedir nombres. Quien pida el plato será vigilado.
A member of <f> was seen measuring the cellar of <p>. || Vieron a un miembro <f_de> midiendo el sótano de <p>. || <f> wants to <goal> and <a>, who runs <p>, has promised the cellar for a hiding place. The measuring was for shelves. If the cellar is inspected, <a> will deny that anything is stored there. || <f> quiere <goal> y <a>, que lleva <p>, ha prometido el sótano como escondite. Se medía para unas estanterías. Si inspeccionan el sótano, <a> negará que haya algo guardado.
Every message left at <p> reaches <f> before it reaches the person it is for. || Todo mensaje que se deja en <p> llega a <f> antes que a la persona a quien va dirigido. || <a> reads what customers leave, since <f> wants to <goal> and knowledge is part of the means. The messages are delivered afterwards, with nothing missing. A message in a cipher would puzzle <a> and be kept. || <a> lee lo que dejan los clientes, pues <f> quiere <goal> y el saber es parte de los medios. Los mensajes se entregan después, sin que falte nada. Un mensaje cifrado desconcertaría a <a> y se quedaría guardado.
Customers say the walls of <p> have ears since <f> began to meet there. || Los clientes dicen que las paredes de <p> tienen oídos desde que <f> empezó a reunirse allí. || It is true, and the ears are <a>'s own: {he|she} listens to every table and tells <f> what it needs to <goal>. The custom is falling because of the fear of listening, and <a> knows. Clear the fear and the place recovers. || Es cierto, y los oídos son los de <a>: escucha todas las mesas y cuenta a <f> lo que necesita para <goal>. La clientela cae por miedo a que la oigan, y <a> lo sabe. Quien disipe el miedo hará que el local se recupere.
<p> now closes for a private party every week, and members of <f> are on the list. || <p> cierra ahora una vez por semana por una fiesta privada, y los miembros <f_de> están en la lista. || The party, hosted by <a>, is a meeting in disguise: <f> uses it to plan what it needs to <goal>. The cook has been sworn to silence. A guest who gets onto the list uninvited would hear everything. || La fiesta, que organiza <a>, es una reunión disfrazada: <f> la usa para planear lo que necesita para <goal>. A quien cocina le han hecho jurar silencio. Un invitado que se colara en la lista oiría todo.
A strongbox was delivered to <p> at night, with the seal of <f> filed off. || Entregaron de noche en <p> un cofre fuerte, con el sello <f_de> limado. || The box belongs to <f>, which wants to <goal> and needs a safe place. <a> holds the key. If the box is stolen, <f> will not be able to report the theft without admitting what was in it. || El cofre es <f_de>, que quiere <goal> y necesita un lugar seguro. <a> guarda la llave. Si lo roban, <f> no podrá denunciarlo sin admitir lo que contenía.
The windows of <p> are shuttered at the hour when <f> meets, and neighbours smell candles. || Las ventanas de <p> se cierran a la hora en que se reúne <f>, y los vecinos huelen a velas. || The candles are for a ritual of <f>, which is serious about its aim to <goal>. <a> is not a believer but a host, and does not see the harm. A neighbour who complains will be offered a place at the table. || Las velas son para un rito <f_de>, que se toma en serio su propósito: <goal>. <a> no es creyente sino anfitrión, y no ve el mal. A un vecino que se queje le ofrecerán un sitio en la mesa.
<f> paid the debts of <p> last spring, and <p> now serves nobody who is against it. || <f> pagó las deudas de <p> la primavera pasada, y <p> ya no sirve a nadie que esté en su contra. || It is true and <a> is uneasy: the debt was paid in exchange for loyalty, and <f> wants to <goal>. The custom of <p> is falling and <a> can no longer afford to refuse. A new patron would free the place, for a price. || Es cierto y <a> está inquiet{o|a}: la deuda se pagó a cambio de lealtad, y <f> quiere <goal>. La clientela de <p> baja y <a> ya no puede permitirse negarse. Un nuevo mecenas liberaría el local, a cambio de un precio.
A stranger asked at <p> for <a> by name and was told to wait for <f>. || Un forastero preguntó por <a> en <p> y le dijeron que esperara a <f>. || The stranger carries an offer for <f>, which wants to <goal>, and trusts <a> as a go-between. The wait will be long, because <f> wants to see who comes with him. Be there to meet the stranger first, and you will learn the offer. || El forastero trae una oferta para <f>, que quiere <goal>, y confía en <a> como intermediari{o|a}. La espera será larga, porque <f> quiere ver quién viene con él. Quien lo reciba primero sabrá cuál es la oferta.
""",
)

# a and b belong to two different families and have a known relation that is not hostile
JOINS_4["two_families"] = block(
    """
The <fam_a> and <fam_b> households have begun to buy their bread together, from the same oven. || Las casas de los <fam_a> y los <fam_b> han empezado a comprar el pan juntas, en el mismo horno. || It is a small thing that says something big: the tie between <a> and <b> has spread to the households, and the baker has seen it. If the baker is paid to say who eats what, the families lose their privacy. || Es algo pequeño que dice algo grande: el vínculo entre <a> y <b> se ha extendido a las casas, y el panadero lo ha visto. Si se le paga para que diga quién come qué, las familias perderán su intimidad.
A <fam_a> and a <fam_b> were seen dancing at a wedding of neither family, as if it had been rehearsed. || Vieron bailar a un <fam_a> y a un <fam_b> en una boda de ninguna de las dos familias, como si lo hubieran ensayado. || The dancers were <a> and <b>, and it had been rehearsed: they use a feast to be seen together without a word being said. <reason> A song of the right sort would make them say what they usually keep quiet. || Quienes bailaban eran <a> y <b>, y sí lo habían ensayado: aprovechan una fiesta para dejarse ver ((juntos|juntas)) sin decir una palabra. <reason> Una canción adecuada haría que dijeran lo que suelen callar.
The servants of the <fam_a> and <fam_b> families have stopped gossiping about each other, which has never happened before. || Los criados de las familias <fam_a> y <fam_b> han dejado de murmurar unos de otros, algo que nunca había ocurrido. || The silence was ordered by <a> and <b>, who have begun to fear what the servants might say about their dealings. The servants resent the order and the gossip is going elsewhere. Somebody will hear it. || El silencio lo han ordenado <a> y <b>, que han empezado a temer lo que los criados puedan decir de sus tratos. Los criados resienten la orden y los chismes van a otra parte. Alguien los oirá.
Somebody chalked both family names, <fam_a> and <fam_b>, on a door, and the two families scrubbed it off with the same brush. || Alguien escribió con tiza los apellidos <fam_a> y <fam_b> en una puerta, y las dos familias lo borraron con el mismo cepillo. || The chalk was a joke at the expense of the tie between <a> and <b>, and the joke was a good guess. <reason> The families scrubbed it together because neither wished to explain the tie to a stranger. || La tiza era una broma a costa del vínculo entre <a> y <b>, y la broma acertaba. <reason> Las familias lo borraron ((juntos|juntas)) porque ninguna quería explicar el vínculo a un extraño.
The <fam_a> and <fam_b> families have bought a field together, and neither will say what it grows. || Las familias <fam_a> y <fam_b> han comprado un campo entre las dos, y ninguna dice qué se cultiva. || The field grows nothing: it is a pretext for <a> and <b> to meet at the edge of the settlement and talk about what the families would not allow. <reason> A surveyor would find the field is unploughed. || En el campo no crece nada: es un pretexto para que <a> y <b> se vean en las afueras y hablen de lo que las familias no permitirían. <reason> Un agrimensor vería que el campo está sin arar.
A <fam_b> apprentice was taken into the <fam_a> workshop, over the grumbling of both houses. || Un aprendiz de los <fam_b> ha entrado en el taller de los <fam_a>, entre las quejas de las dos casas. || It was <a>'s and <b>'s doing: the apprentice is a hostage to the friendship and a messenger as well. <reason> The apprentice hears things in both houses and has begun to enjoy it. A friendly word would make the apprentice talk. || Fue cosa de <a> y <b>: el aprendiz es un rehén de la amistad y también un mensajero. <reason> El aprendiz oye cosas en las dos casas y ha empezado a disfrutarlo. Una palabra amable le haría hablar.
The <fam_a> and <fam_b> families now sit in the same row at every public event, and the rows have been rearranged for them. || Las familias <fam_a> y <fam_b> se sientan ahora en la misma fila en todos los actos públicos, y han reordenado las filas para ellas. || The rearranging was <a>'s and <b>'s work, and it has annoyed others who lost their seats. <reason> The annoyed would be glad of a reason to make the seating public. || El reordenamiento fue obra de <a> y <b>, y ha molestado a otras familias que perdieron sus asientos. <reason> A los molestos les alegraría tener un motivo para hacer público el reparto.
A letter addressed jointly to the <fam_a> and <fam_b> families was delivered to the wrong house. || Una carta dirigida a la vez a las familias <fam_a> y <fam_b> fue entregada en la casa equivocada. || The letter is about what <a> and <b> share, and it holds a proposal that neither family has heard. <reason> The wrong house has read it and has begun to make plans. A quick visit could still save the proposal. || La carta trata de lo que comparten <a> y <b>, y contiene una propuesta que ninguna familia ha oído. <reason> La casa equivocada la ha leído y ha empezado a hacer planes. Una visita rápida aún podría salvar la propuesta.
The <fam_a> family has begun to wear ribbons of the <fam_b> colour. || La familia <fam_a> ha empezado a llevar cintas del color de los <fam_b>. || It is a gesture from <a> to <b>, a public thank-you for something that has not been told. <reason> The <fam_b> have not yet noticed, or pretend not to. A tailor who knows the story could cut it short. || Es un gesto de <a> hacia <b>, un agradecimiento público por algo que no se ha contado. <reason> Los <fam_b> aún no lo han notado, o fingen no notarlo. Un sastre que conozca la historia podría zanjarlo.
When someone of the <fam_a> household is ill, the <fam_b> kitchen sends soup, and the other way round. || Cuando alguien de la casa <fam_a> está enfermo, la cocina de los <fam_b> manda caldo, y al revés. || The soup is a ritual of the tie between <a> and <b>, begun in a hard winter. <reason> It binds the households more than the principals realise. A feud between the kitchens would break it faster than any quarrel at the top. || El caldo es un ritual del vínculo entre <a> y <b>, nacido en un invierno duro. <reason> Une a las casas más de lo que advierten sus protagonistas. Una disputa entre las cocinas lo rompería antes que cualquier discusión de arriba.
""",
)
