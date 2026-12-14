"""Texts of the rumours about relations, roles and joins (see ``hook_society``).

Each variant is (rumour EN, rumour ES, truth EN, truth ES). ``<a>`` is the person the rumour
speaks of and ``<b>`` the other end; ``{he|she}`` agrees with ``a`` and ``[he|she]`` with ``b``.
A secret relation is told by a symptom about ``a`` alone, and never names ``b``.
"""

Texts = tuple[tuple[str, str, str, str], ...]

# (kind, known) -> variants; for a secret relation the rumour never names <b>
RELATIONS: dict[tuple[str, bool], Texts] = {
    ("alliance", True): (
        (
            "<a> and <b> are always the first to arrive at each other's door and the last to "
            "leave.",
            "<a> y <b> son siempre los primeros en llegar a casa del otro y los últimos en irse.",
            "Whatever the old reason, today they hold each other up because each needs the other "
            "to keep what each has. Break one and the other falls; ask a favour of either and "
            "the debt is shared.",
            "Sea cual sea el motivo antiguo, hoy se sostienen porque cada cual necesita al otro "
            "para conservar lo que tiene. Quien rompa a uno hundirá al otro; quien pida un favor "
            "a cualquiera de los dos contraerá una deuda con ambos.",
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
            "<a> and <b> have a pact that neither admits, because each would lose by being seen "
            "with the other. Follow <a> and you find <b>; threaten one and the other will "
            "appear to defend {him|her}.",
            "<a> y <b> tienen un pacto que ninguno admite, porque cada cual saldría perdiendo si "
            "los vieran juntos. Quien siga a <a> encontrará a <b>; quien amenace a uno verá "
            "aparecer al otro en su defensa.",
        ),
        (
            "<a> has begun to turn down invitations on the same nights, and nobody knows what "
            "keeps {him|her} busy.",
            "<a> rechaza invitaciones siempre las mismas noches, y nadie sabe qué {lo|la} ocupa.",
            "On those nights <a> sits with <b>, and between them they plan what neither could do "
            "alone. Follow {him|her} and you will see them; tell the wrong ear and both will "
            "deny everything.",
            "Esas noches <a> se reúne con <b>, y entre los dos preparan lo que ninguno podría "
            "hacer solo. Quien le siga los pasos los verá juntos; quien lo cuente al oído "
            "equivocado oirá cómo ambos lo niegan todo.",
        ),
    ),
    ("debt", True): (
        (
            "Everybody knows <a> owes <b> money, and <b> never brings it up.",
            "Todo el mundo sabe que <a> debe dinero a <b>, y <b> nunca saca el tema.",
            "The debt is no longer about money: <b> keeps it open because while it lasts <a> "
            "listens. If somebody pays it off for <a>, <b> will lose that hold and look for "
            "another way to tie {him|her} down.",
            "La deuda ya no va de dinero: <b> la mantiene abierta porque, mientras dure, <a> "
            "escucha. Si alguien la salda en nombre de <a>, <b> perderá esa ventaja y buscará "
            "otro modo de {atarlo|atarla}.",
        ),
        (
            "Before dawn <a> was seen counting coins on <b>'s doorstep, and gone before anyone "
            "woke.",
            "Vieron a <a> contando monedas ante la puerta de <b> antes del alba, y se fue antes "
            "de que despertara nadie.",
            "<a> pays in instalments so small that <b> pretends not to notice, and neither wants "
            "the sum named. Somebody <b> owes has asked after this very debt; if it is called in "
            "at once, <a> cannot meet it.",
            "<a> paga a plazos tan pequeños que <b> finge no darse cuenta, y ninguno quiere que "
            "se nombre la cantidad. Alguien a quien <b> debe dinero ha preguntado por esta "
            "deuda; si se reclama de golpe, <a> no podrá afrontarla.",
        ),
    ),
    ("debt", False): (
        (
            "A messenger comes to <a>'s door every week and leaves with a small package that "
            "<a> will not name.",
            "Cada semana un mensajero llama a la puerta de <a> y se va con un paquete pequeño "
            "que <a> no quiere nombrar.",
            "The package is a payment on what <a> owes <b>: small, regular and off the books, in "
            "the hope of finishing before anyone asks. Stop the messenger and the debt grows; "
            "follow the messenger and <b> will notice.",
            "El paquete es un pago de lo que <a> debe a <b>: pequeño, regular y sin dejar "
            "rastro, con la esperanza de acabar antes de que alguien pregunte. Si se detiene al "
            "mensajero, la deuda crece; si se le sigue, <b> se dará cuenta.",
        ),
        (
            "<a> has settled something large without selling anything or earning more, and "
            "nobody knows where the money came from.",
            "<a> ha saldado algo grande sin vender nada ni ganar más, y nadie sabe de dónde ha "
            "salido el dinero.",
            "<a> did not find money: <a> owes it to <b>, who paid on {his|her} behalf and now "
            "collects in favours instead of coin. If the pattern is noticed both lose face; if "
            "<a> refuses, <b> may call the debt in public.",
            "<a> no ha encontrado dinero alguno: se lo debe a <b>, que pagó en su nombre y cobra "
            "ahora en favores y no en monedas. Si alguien se fija, ambos quedarán mal; si <a> se "
            "niega, <b> puede reclamar la deuda en público.",
        ),
    ),
    ("rivalry", True): (
        (
            "<a> and <b> have not spoken since the last market day, and each tells it differently.",
            "<a> y <b> no se hablan desde el último día de mercado, y cada cual lo cuenta a su "
            "manera.",
            "The quarrel is real but smaller than it looks, and somebody who profits from it "
            "keeps it alive with stories carried to both sides. Reconcile them and lose a useful "
            "informant; fan it and one of them will do something rash.",
            "La disputa es real, pero menor de lo que parece, y alguien a quien le conviene la "
            "mantiene viva llevando cuentos a ambos lados. Reconciliarlos supone perder a un "
            "informante útil; avivarla hará que uno de los dos cometa una imprudencia.",
        ),
        (
            "Whenever <a> proposes something, <b> proposes the opposite, and people have started "
            "betting on it.",
            "Cuando <a> propone algo, <b> propone lo contrario, y ya hay quien apuesta por ello.",
            "Beneath the habit there is a real grievance: <reason> Whoever settles that will have "
            "both as friends; whoever uses it will have both as enemies.",
            "Bajo la costumbre hay un agravio real: <reason> Quien lo resuelva tendrá a los dos "
            "de amigos; quien lo aproveche los tendrá de enemigos.",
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
            "ninguno quiere que se sepa porque ambos dependen de la misma gente; un choque "
            "público obligaría a todos a tomar partido.",
        ),
        (
            "Two of <a>'s oldest friends were left off the guest list this season, with no "
            "reason given.",
            "A dos de los amigos más antiguos de <a> los han dejado fuera de la lista de "
            "invitados esta temporada, sin dar motivo.",
            "They sided with <b> in a quarrel that few know about, and <a> cut them off. <b> is "
            "quietly gathering those <a> has dropped. Win them over and you will hear both "
            "versions.",
            "Se pusieron del lado de <b> en una disputa que pocos conocen, y <a> rompió con "
            "ellos. <b> va reuniendo en silencio a los que <a> ha dejado atrás. Quien se los "
            "gane oirá las dos versiones.",
        ),
    ),
    ("love", True): (
        (
            "<a> and <b> are seen together so often that the neighbours have stopped counting.",
            "A <a> y a <b> se les ve juntos tantas veces que los vecinos han dejado de contarlas.",
            "It is true, and it complicates both lives: each has duties, a family and a position "
            "that the other touches. A rival may use it against them; a friend may shield it.",
            "Es cierto, y complica ambas vidas: cada cual tiene obligaciones, familia y posición "
            "que el otro afecta. Un rival puede usarlo en su contra; un amigo puede protegerlo.",
        ),
        (
            "There is talk that <a> and <b> will announce something before the next feast.",
            "Se dice que <a> y <b> darán una noticia antes de la próxima fiesta.",
            "Both mean it, but something stands in the way: a duty, a family or a promise made "
            "earlier. Nothing will be announced unless somebody removes the obstacle, and "
            "somebody would rather it were not removed.",
            "Los dos lo quieren de verdad, pero algo se interpone: un deber, una familia o una "
            "promesa anterior. No se anunciará nada si nadie aparta el obstáculo, y hay quien "
            "prefiere que no se aparte.",
        ),
    ),
    ("love", False): (
        (
            "<a> has taken to going home the long way, and comes back with a smile that "
            "{he|she} does not explain.",
            "A <a> se le ve volver a casa por el camino largo, con una sonrisa que no explica.",
            "<a> is seeing <b>, and both want it private for reasons of their own. A leak would "
            "cost one of them more than gossip: whoever learns it holds something precious to "
            "both.",
            "<a> se ve con <b>, y los dos quieren que siga siendo privado por razones propias. "
            "Que se supiera costaría a uno de ellos más que habladurías: quien lo descubra "
            "tendrá algo muy valioso para ambos.",
        ),
        (
            "A letter for <a> arrives every week in the same careful hand, and <a> burns it "
            "after reading.",
            "Cada semana llega una carta para <a>, siempre con la misma letra cuidada, y <a> la "
            "quema después de leerla.",
            "The letters are from <b>, who signs nothing. If one falls into other hands, whoever "
            "holds it has a lever on both; if the hand is recognised, the whole settlement will "
            "know.",
            "Las cartas son de <b>, que no firma nada. Si una cayera en otras manos, quien la "
            "tuviera dispondría de una palanca sobre ambos; si se reconociera la letra, lo sabría "
            "todo el lugar.",
        ),
    ),
    ("loyalty", True): (
        (
            "<a> has defended <b> in every argument for years, even when it cost {him|her}.",
            "<a> lleva años defendiendo a <b> en todas las discusiones, incluso cuando le ha "
            "costado caro.",
            "The loyalty is real and old: <reason> <b> knows how much <a> would give and has "
            "begun to ask for more than is fair. If <a> sees it, the loyalty will break hard; if "
            "<b> asks for something truly wrong, <a> will do it.",
            "La lealtad es real y antigua: <reason> <b> sabe cuánto daría <a> y ha empezado a "
            "pedir más de lo justo. Si <a> se da cuenta, la lealtad se romperá con violencia; si "
            "<b> pide algo muy injusto, <a> lo hará.",
        ),
        (
            "Offers have come to <a> from elsewhere, and <a> keeps refusing them for <b>'s sake.",
            "<a> ha recibido ofertas de fuera y las rechaza una tras otra por no dejar a <b>.",
            "Three offers so far, the last from someone who knows exactly whom to approach. <a> "
            "has not told <b>. If <b> learns it, [he|she] will be moved; if the other side "
            "learns that the price is not money, they will find it.",
            "Van tres ofertas, la última de alguien que sabe muy bien a quién dirigirse. <a> no "
            "se lo ha contado a <b>. Si <b> se entera, se emocionará; si la otra parte descubre "
            "que el precio no es el dinero, lo encontrará.",
        ),
    ),
    ("loyalty", False): (
        (
            "<a> stood up for somebody whom nobody expected {him|her} to defend, and would not "
            "say why when asked.",
            "<a> salió en defensa de alguien a quien nadie esperaba que defendiera, y no quiso "
            "explicar por qué.",
            "<a> owes <b> an old loyalty that neither has made public: <b> once gave <a> a chance "
            "when none came. <a> would do anything for [him|her] short of admitting it. Press <a> "
            "and the secret falls; press <b> and <a> will come running.",
            "<a> le debe a <b> una lealtad antigua que ninguno ha hecho pública: <b> le dio una "
            "oportunidad cuando nadie se la daba. <a> haría cualquier cosa por [él|ella] salvo "
            "admitirlo. Si se aprieta a <a>, el secreto cae; si se aprieta a <b>, <a> acudirá "
            "corriendo.",
        ),
        (
            "<a> has turned down three offers elsewhere, always saying that it is a private "
            "matter.",
            "<a> ha rechazado tres ofertas de fuera, siempre diciendo que es un asunto privado.",
            "The private matter is <b>: <a> will not leave while <b> needs {him|her}, and says "
            "nothing so as not to become a lever. Offer <b> a better life far from here and <a> "
            "will go along; threaten <b> and <a> will break cover.",
            "El asunto privado es <b>: <a> no se irá mientras <b> {lo|la} necesite, y calla para "
            "no convertirse en palanca. Quien ofrezca a <b> una vida mejor lejos de aquí hará "
            "que <a> se vaya con él; quien lo amenace verá a <a> salir de su escondite.",
        ),
    ),
    ("old_grudge", True): (
        (
            "<a> and <b> still cross the street to avoid each other, though hardly anybody "
            "remembers why it began.",
            "<a> y <b> aún cruzan la calle para no encontrarse, aunque casi nadie recuerda por "
            "qué empezó.",
            "Both remember perfectly: <reason> Neither will make the first move. Whoever brings "
            "them to one table earns a favour from both; whoever picks a side inherits the "
            "quarrel.",
            "Los dos lo recuerdan perfectamente: <reason> Ninguno dará el primer paso. Quien los "
            "siente a la misma mesa se ganará un favor de ambos; quien tome partido heredará la "
            "disputa.",
        ),
        (
            "Every year at the same feast <a> and <b> sit at opposite ends and leave before the "
            "toast.",
            "Cada año, en la misma fiesta, <a> y <b> se sientan en extremos opuestos y se van "
            "antes del brindis.",
            "The old injury has never healed, and this year somebody has decided to use it: "
            "that person wants them both at the same table for reasons of their own. Go along "
            "and you serve that plan; refuse and the feud stays frozen.",
            "La vieja herida nunca se ha cerrado, y este año alguien ha decidido aprovecharla: "
            "quiere a los dos en la misma mesa por motivos propios. Si se le sigue el juego, se "
            "sirve a su plan; si se rehúsa, la enemistad sigue congelada.",
        ),
    ),
    ("old_grudge", False): (
        (
            "<a> goes pale whenever a certain name is mentioned, and changes the subject.",
            "<a> se queda {pálido|pálida} cuando alguien menciona cierto nombre, y cambia de tema.",
            "The name is <b>. Long ago something happened that <a> has never forgiven nor "
            "mentioned, and <b> may not even know. Whoever gets <a> to speak will learn why, "
            "and will hold something over both.",
            "El nombre es <b>. Hace mucho ocurrió algo que <a> nunca ha perdonado ni contado, y "
            "puede que <b> ni lo sepa. Quien consiga que <a> hable sabrá por qué, y tendrá algo "
            "contra ambos.",
        ),
        (
            "<a> has been buying back, piece by piece, something that once belonged to {his|her} "
            "family, and will not say from whom.",
            "<a> lleva tiempo recomprando, pieza a pieza, algo que fue de su familia, y no dice a "
            "quién.",
            "From <b>, who took it long ago and sells slowly to enjoy it. The last piece is the "
            "one that matters, and <b> knows it. Help <a> and make an enemy; warn <b> and the "
            "last piece vanishes.",
            "A <b>, que se lo quedó hace mucho y vende despacio para disfrutarlo. La última pieza "
            "es la que importa, y <b> lo sabe. Ayudar a <a> supone ganarse un enemigo; avisar a "
            "<b> hará desaparecer la última pieza.",
        ),
    ),
    ("blackmail", False): (
        (
            "<a> has begun to decide in ways that favour somebody else, against everything "
            "{he|she} used to say, and sleeps badly.",
            "<a> ha empezado a decidir de un modo que favorece a otro, contra todo lo que "
            "decía antes, y duerme mal.",
            "<b> holds something over <a>, and <a> yields because the alternative is worse. One "
            "more demand and <a> will break or retaliate. Expose <b> and <a> is free and "
            "grateful; clumsy help will make <b> publish it.",
            "<b> tiene algo contra <a>, y <a> cede porque la alternativa es peor. Una exigencia "
            "más y <a> se romperá o se vengará. Si se descubre a <b>, <a> quedará "
            "{libre y agradecido|libre y agradecida}; una ayuda torpe hará que <b> lo publique.",
        ),
        (
            "<a> was seen leaving a purse in a place nobody would think of, and returning "
            "empty-handed.",
            "Vieron a <a> dejar una bolsa en un lugar en el que nadie pensaría, y volver con las "
            "manos vacías.",
            "It is a payment to <b>, who asks for money while the threat lasts and for favours "
            "when money runs out. Watch the place and you will see who collects; the day <a> "
            "stops paying, <b> will talk.",
            "Es un pago a <b>, que pide dinero mientras dure la amenaza y favores cuando se acabe "
            "el dinero. Quien vigile el lugar verá quién recoge; el día que <a> deje de pagar, "
            "<b> hablará.",
        ),
    ),
    ("shared_secret", False): (
        (
            "<a> falls silent whenever a certain night of last year is mentioned.",
            "<a> se queda en silencio cada vez que alguien menciona cierta noche del año pasado.",
            "<a> and <b> share what happened that night: <reason> Each depends on the other's "
            "silence, and if one speaks both fall. Whoever gets one of them drunk or desperate "
            "may learn it.",
            "<a> y <b> comparten lo que pasó aquella noche: <reason> Cada cual depende del "
            "silencio del otro, y si uno habla, caen ambos. Quien consiga que uno de los dos "
            "beba de más o se desespere podrá enterarse.",
        ),
        (
            "<a> keeps a key to a locked place that nobody has ever seen opened.",
            "<a> guarda la llave de un lugar cerrado que nadie ha visto abrir.",
            "<a> and <b> use it to meet, and what is inside binds them: <reason> If somebody "
            "forces the lock, both will say it was always empty.",
            "<a> y <b> lo usan para verse, y lo que hay dentro los une: <reason> Si alguien "
            "fuerza la cerradura, los dos dirán que siempre estuvo vacío.",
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
            "<b> asked for it as part of a price: <reason> <a> obeys to keep the rest quiet. "
            "Whoever offers <a> a way out without exposing the secret will gain a loyal ally.",
            "<b> lo pidió como parte de un precio: <reason> <a> obedece para que lo demás siga "
            "callado. Quien ofrezca a <a> una salida sin exponer el secreto ganará un aliado "
            "leal.",
        ),
        (
            "Somebody has slipped a note under <a>'s door twice this month, and <a> has had the "
            "locks changed.",
            "Alguien ha dejado una nota bajo la puerta de <a> dos veces este mes, y <a> ha "
            "cambiado las cerraduras.",
            "The notes are from <b>, and changing the locks will not stop them. <a> is close to "
            "doing something desperate. Help in time and <a> talks; arrive late and the "
            "settlement will be asked to choose a side.",
            "Las notas son de <b>, y cambiar las cerraduras no las detendrá. <a> está a punto de "
            "hacer algo desesperado. Si se le ayuda a tiempo, hablará; si se llega tarde, el "
            "lugar tendrá que tomar partido.",
        ),
    ),
    "shared_secret": (
        (
            "<a> answers every question about last winter with another question.",
            "<a> responde con otra pregunta a cualquier pregunta sobre el invierno pasado.",
            "<a> and <b> agreed on what to say, and both keep to it: <reason> The story has one "
            "weak point, and each fears the other will crack there first.",
            "<a> y <b> acordaron qué decir, y ambos se atienen a ello: <reason> La historia tiene "
            "un punto débil, y cada cual teme que el otro ceda primero ahí.",
        ),
        (
            "<a> burned something in the yard last week, and the smoke smelled of old paper.",
            "<a> quemó algo en el patio la semana pasada, y el humo olía a papel viejo.",
            "It was proof of what <a> and <b> share: <reason> There was a second copy, and <b> "
            "has it. Find it first and you hold them both; tell either and the other will hear "
            "before nightfall.",
            "Era la prueba de lo que comparten <a> y <b>: <reason> Había una segunda copia, y la "
            "tiene <b>. Quien la encuentre primero los tendrá a los dos; quien se lo cuente a "
            "uno, lo sabrá el otro antes del anochecer.",
        ),
    ),
}

ROLES: dict[str, Texts] = {
    "ruler": (
        (
            "The lights in <a>'s window burn until dawn, and the household says nothing.",
            "Las luces de la ventana de <a> arden hasta el alba, y en la casa nadie dice nada.",
            "<a> sleeps little because {he|she} wants to <motive>, and every decision is weighed "
            "against it. A petitioner who touches that wish will be heard; one who ignores it "
            "will wait forever.",
            "<a> duerme poco porque quiere <motive>, y cada decisión se sopesa con ese deseo. "
            "Quien toque ese punto será escuchado; quien lo ignore esperará en vano.",
        ),
        (
            "People say <a> no longer receives petitioners on market day and sends a steward "
            "instead.",
            "Dicen que <a> ya no recibe a los solicitantes el día de mercado y manda en su lugar "
            "a un administrador.",
            "<a> is not hiding: {he|she} is busy with what {he|she} most wants, which is to "
            "<motive>. The steward is a stopgap, and petitions that pile up will go to somebody "
            "else, since there is always someone willing.",
            "<a> no se esconde: está {ocupado|ocupada} en lo que más desea, que es <motive>. El "
            "administrador es un parche, y las peticiones que se acumulen irán a parar a otra "
            "persona, pues siempre hay alguien dispuesto.",
        ),
    ),
    "councillor": (
        (
            "At the last council meeting <a> spoke for the first time in a year, and the others "
            "fell silent.",
            "En la última reunión del consejo <a> habló por primera vez en un año, y los demás "
            "callaron.",
            "<a> will no longer stay quiet: {he|she} wants to <motive> and has begun to count "
            "votes. The rest do not yet know whether to fear or to follow. Whoever is courted "
            "first will name a price.",
            "<a> ya no se quedará {callado|callada}: quiere <motive> y ha empezado a contar "
            "votos. Los demás aún no saben si temer o seguir. Quien sea cortejado primero pondrá "
            "precio.",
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
            "<a> lo sopesa frente a su deseo de <motive>. Si habla en su nombre, ganará peso pero "
            "cargará con su disputa; si se niega, las tres familias buscarán a alguien peor.",
        ),
    ),
    "law": (
        (
            "Whoever was last arrested here was let go the same night, and the watch will not "
            "say why.",
            "A quien detuvieron la última vez lo soltaron esa misma noche, y la guardia no "
            "quiere decir por qué.",
            "<a> let the prisoner go: the charge would have exposed the wrong person, or a "
            "matter that <a> would rather leave closed. <a> wants to <motive> and bends the "
            "rules toward it. If the matter is reopened, the watch splits.",
            "<a> soltó al detenido: la acusación habría dejado al descubierto a la persona "
            "equivocada, o un asunto que a <a> le conviene dejar cerrado. <a> quiere <motive> y "
            "tuerce las normas en esa dirección. Si se reabre el caso, la guardia se dividirá.",
        ),
        (
            "<a> has begun to walk the rounds alone, at hours when nobody expects {him|her}.",
            "<a> ha empezado a hacer las rondas {solo|sola}, a horas en que nadie {lo|la} espera.",
            "<a> is looking for something and suspects somebody in the watch, so {he|she} wants "
            "no witnesses; at the same time {he|she} wants to <motive>. A solitary patrol is an "
            "invitation to trouble, and somebody has noticed.",
            "<a> busca algo y sospecha de alguien de la guardia, así que no quiere testigos; al "
            "mismo tiempo quiere <motive>. Una ronda en solitario invita a los problemas, y "
            "alguien se ha dado cuenta.",
        ),
    ),
    "officer": (
        (
            "The garrison says <a> has been drilling a handful of soldiers apart from the rest.",
            "En la guarnición dicen que <a> entrena aparte a un puñado de soldados.",
            "<a> is shaping a loyal core because {he|she} wants to <motive>, and does not trust "
            "the orders from above to allow it. If the commander learns it, it counts as "
            "insubordination; if the core grows, as something worse.",
            "<a> forma un núcleo leal porque quiere <motive>, y no se fía de que las órdenes de "
            "arriba lo permitan. Si el mando se entera, será insubordinación; si el núcleo "
            "crece, algo peor.",
        ),
        (
            "<a> was heard arguing behind a closed door, and was on duty the next morning as if "
            "nothing had happened.",
            "Oyeron a <a> discutir tras una puerta cerrada, y a la mañana siguiente estaba de "
            "servicio como si nada.",
            "<a> argued over what {he|she} wants most, to <motive>, and lost. The loss was "
            "bitter, and bitter officers sell their silence. Offer <a> a way to win and you gain "
            "a loyal soldier.",
            "<a> discutió por lo que más quiere, <motive>, y perdió. Fue una derrota amarga, y "
            "los oficiales amargados venden su silencio. Quien ofrezca a <a> un modo de ganar se "
            "hará con un soldado leal.",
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
            "<a> quiere <motive>, y el nuevo orden sirve a ese fin. Algunos mayores ven herejía y "
            "otros alivio. Si el cambio se mantiene, un rival de la fe lo aprovechará; si se "
            "deshace, <a> perderá la confianza de los fieles.",
        ),
        (
            "<a> gave away more this winter than the offerings could cover, and the alms box "
            "has not been counted.",
            "<a> ha repartido este invierno más de lo que cubrían las ofrendas, y nadie ha "
            "contado la caja de limosnas.",
            "<a> pays the difference from {his|her} own purse, because {he|she} wants to "
            "<motive> and sees no other way. The purse is nearly empty. Help quietly and <a> "
            "remembers; leave it and <a> will accept help from worse hands.",
            "<a> paga la diferencia de su bolsillo, porque quiere <motive> y no ve otra manera. "
            "El bolsillo está casi vacío. Quien ayude en silencio será recordado; quien lo "
            "deje, verá cómo <a> acepta ayuda de peores manos.",
        ),
    ),
    "keeper": (
        (
            "Those who go to <p> say <a> has started closing early, and gives no reason.",
            "Quienes frecuentan <p> dicen que <a> ha empezado a cerrar temprano, sin dar motivo.",
            "<a> closes early to spend the evenings on what {he|she} most wants, which is to "
            "<motive>. The place loses custom and a rival has noticed. Buy the evenings or "
            "bring the custom back, and <a> will remember it.",
            "<a> cierra temprano para dedicar las tardes a lo que más desea, que es <motive>. El "
            "negocio pierde clientela y un rival se ha dado cuenta. Quien compre esas tardes o "
            "devuelva la clientela será recordado por <a>.",
        ),
        (
            "Somebody has been leaving things at <p> at night, and <a>, who runs it, pretends "
            "not to see.",
            "Alguien deja cosas en <p> por la noche, y <a>, que lo lleva, finge no verlo.",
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
            "It is not true that <f> wants to topple anyone: it wants to <goal>, and for that it "
            "needs a decision from <b>, who has not yet made up {his|her} mind. Whoever reaches "
            "<b> first will shape that decision, and <a> knows it.",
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
            "<a> belongs to <f> and runs <p>, and the evening meetings serve its aim: to <goal>. "
            "The place is a convenient front. If it closes or changes hands, <f> must find "
            "another, and its rivals would be glad.",
            "<a> pertenece a <f> y lleva <p>, y las reuniones de la tarde sirven a su fin: "
            "<goal>. El local es una tapadera cómoda. Si cierra o cambia de manos, <f> tendrá que "
            "buscar otro, y sus rivales se alegrarían.",
        ),
        (
            "A new lock was fitted to a back room of <p> and nobody will say who has the key.",
            "Han puesto una cerradura nueva a una trastienda de <p> y nadie dice quién tiene la "
            "llave.",
            "The key is held by <a>, who runs <p> and belongs to <f>; the room keeps what <f> "
            "uses to <goal>. A burglar would find something valuable and something dangerous; a "
            "friend would be asked to keep watch.",
            "La llave la tiene <a>, que lleva <p> y pertenece a <f>; la sala guarda lo que <f> "
            "usa para <goal>. Un ladrón encontraría algo valioso y algo peligroso; a un amigo le "
            "pedirían que vigile.",
        ),
    ),
    "two_families": (
        (
            "People watch the <fam_a> and <fam_b> households: when one has a guest, the other "
            "knows within the hour.",
            "La gente vigila a las familias <fam_a> y <fam_b>: cuando una tiene un invitado, la "
            "otra lo sabe en menos de una hora.",
            "Each family keeps a servant who reports to the other, and each believes it is the "
            "only one that listens. The tie between <a> and <b> is the reason: <reason> Use the "
            "servants to carry a message, or turn them to carry a lie.",
            "Cada familia tiene un criado que informa a la otra, y cada una cree ser la única "
            "que escucha. El vínculo entre <a> y <b> es la razón: <reason> Se puede usar a los "
            "criados para llevar un mensaje, o volverlos para llevar una mentira.",
        ),
        (
            "Both the <fam_a> and the <fam_b> families sent a gift to the same feast, and "
            "everybody has an opinion about which was better.",
            "Las familias <fam_a> y <fam_b> mandaron un regalo a la misma fiesta, y todo el "
            "mundo tiene una opinión sobre cuál fue mejor.",
            "The gifts were a message between <a> and <b>, and only they understood it: "
            "<reason> If a third party reads it right, it holds the key to both families; if it "
            "reads it wrong, it may cause a quarrel between them.",
            "Los regalos eran un mensaje entre <a> y <b>, y solo ellos lo entendieron: "
            "<reason> Si un tercero lo interpreta bien, tendrá la llave de ambas familias; si lo "
            "interpreta mal, puede provocar un enfrentamiento entre ellas.",
        ),
    ),
}
