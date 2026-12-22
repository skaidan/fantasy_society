"""Texts of the rumours about factions (see ``hook_society``).

Each variant is (rumour EN, rumour ES, stake EN, stake ES); the truth of the hook is the frame of
``FRAMES`` (the leader, the goal and the method that are stored) followed by the stake. ``<f>``
is the faction and ``<a>`` its leader. A rumour about a hidden faction (``HIDDEN``) names neither.
"""

from .content import added

Texts = tuple[tuple[str, str, str, str], ...]

# The first sentences of every truth about a faction, from the stored data
FRAMES = (
    (
        "<f>, led by <a>, wants to <goal>, and it goes about it by <method>.",
        "<f>, que dirige <a>, quiere <goal>. Actúa <method>.",
    ),
    (
        "<a> leads <f> with a single aim: to <goal>. It works by <method>.",
        "<a> dirige <f> con un solo objetivo: <goal>. Actúa <method>.",
    ),
    # content version 4: more ways to open the truth, for the texts of version 4 only
    added(
        4,
        (
            "<a> runs <f>, whose aim is to <goal>. Its way of going about it is <method>.",
            "<a> dirige <f>, cuyo objetivo es <goal>. Lo intenta <method>.",
        ),
    ),
    added(
        4,
        (
            "Under <a>, <f> exists for one thing: to <goal>. It works by <method>.",
            "Bajo <a>, <f> persigue un fin: <goal>. Para ello actúa <method>.",
        ),
    ),
    added(
        4,
        (
            "<a> speaks for <f>, which wants to <goal>. It tries to do so by <method>.",
            "<a> habla en nombre de <f>, que quiere <goal>. Lo intenta <method>.",
        ),
    ),
)

FACTIONS: dict[str, Texts] = {
    "guild": (
        (
            "Apprentices of <f> have been seen carrying tools from shop to shop after dark.",
            "Se ha visto a aprendices <f_de> llevando herramientas de taller en taller al caer "
            "la noche.",
            "Whatever <f> wants decides who may open a workshop here. If nobody steps in, the "
            "small shops will be bought or closed within the season.",
            "Lo que quiera <f> decide quién puede abrir taller aquí. Si nadie interviene, los "
            "talleres pequeños se comprarán o cerrarán esta misma temporada.",
        ),
        (
            "The members of <f> no longer drink in the same inns as the rest of the craftsfolk.",
            "Los miembros <f_de> ya no beben en las mismas tabernas que el resto de los artesanos.",
            "The guild is closing ranks before a decision that will cost somebody a "
            "livelihood. Whoever wins the goodwill of its members will tip the balance.",
            "El gremio cierra filas ante una decisión que le costará el sustento a alguien. "
            "Quien se gane la buena voluntad de sus miembros inclinará la balanza.",
        ),
        (
            "Prices in the workshops all went up on the same day, and nobody says why.",
            "Los precios de los talleres han subido todos el mismo día, y nadie dice por qué.",
            "<f> agreed it behind closed doors. Break the agreement or profit from it; buyers "
            "who cannot pay will turn to whoever sells under the table.",
            "<f> lo pactó a puerta cerrada. Se puede romper el pacto o sacarle partido; los "
            "compradores que no puedan pagar acudirán a quien venda bajo cuerda.",
        ),
        (
            "A stranger asked in the market who decides what a day's work is worth, and was "
            "sent <f_a>.",
            "Un forastero preguntó en el mercado quién fija lo que vale un día de trabajo, y "
            "lo mandaron <f_a>.",
            "The stranger is an agent of a guild from another town, looking for a partner or a "
            "victim. <f> must decide before the next fair, and the wrong answer opens its "
            "doors.",
            "El forastero es un agente de un gremio de otra población, en busca de un socio o "
            "de una víctima. <f> debe decidir antes de la próxima feria, y una mala respuesta "
            "le abriría las puertas.",
        ),
    ),
    "merchants": (
        (
            "Carters say the stores of <f> are fuller than the harvest explains.",
            "Los carreteros dicen que los almacenes <f_de> están más llenos de lo que explica "
            "la cosecha.",
            "It is stocking up for a squeeze: when the price rises, it will sell. Cut its "
            "supply or buy first, or half the settlement pays more this winter.",
            "Está acumulando género para estrangular el mercado: cuando suba el precio, "
            "venderá. Si se corta su suministro o se compra antes, se evita que medio lugar "
            "pague más este invierno.",
        ),
        (
            "A debt collector from out of town has been asking in the inns about <f>.",
            "Un cobrador de fuera ha estado preguntando en las posadas por <f>.",
            "Somebody wants to know how much <f> really owns before offering to buy it or sink "
            "it. Warn it and win a grateful ally; sell what you know and win a patron.",
            "Alguien quiere saber cuánto tiene realmente <f> antes de ofrecerse a comprarla o "
            "hundirla. Quien la avise se ganará un aliado agradecido; quien venda lo que sabe "
            "se ganará un mecenas.",
        ),
        (
            "The weights in the market were changed overnight, and the inspector saw nothing.",
            "Las pesas del mercado cambiaron de la noche a la mañana, y el inspector no vio nada.",
            "The inspector is paid by <f>, whose profit depends on it. If the fraud is proved, "
            "<f> will sacrifice the inspector; if it is not, the next change will be bigger.",
            "El inspector cobra de <f>, cuyos beneficios dependen de ello. Si se prueba el "
            "fraude, <f> sacrificará al inspector; si no, el próximo cambio será mayor.",
        ),
        (
            "Strangers in fine cloaks have been seen counting the shops along the main street.",
            "Unos forasteros con buenas capas han estado contando las tiendas de la calle "
            "principal.",
            "A buyer from a larger house is mapping which shops can be bought. <f> hopes to "
            "sell at a high price or to lead the sale itself; whoever reaches the buyer first "
            "fixes the terms.",
            "Un comprador de una casa mayor va señalando qué tiendas pueden comprarse. <f> "
            "espera vender caro o encabezar la venta; quien llegue antes al comprador fijará "
            "las condiciones.",
        ),
    ),
    "noble": (
        (
            "<f> has aired the old rooms and hung the banners, and nobody knows for whom.",
            "<f> ha aireado las salas viejas y colgado los estandartes, y nadie sabe para quién.",
            "A guest of rank is expected, and <f> wants to impress that person because of what "
            "it wants. If the visit goes badly, the house loses more than face.",
            "Se espera a un invitado de rango, y <f> quiere impresionarlo por lo que desea. Si "
            "la visita sale mal, la casa perderá algo más que el prestigio.",
        ),
        (
            "People say <f> has quietly sold two paintings and a field.",
            "Dicen que <f> ha vendido sin ruido dos cuadros y un campo.",
            "The sale pays an old debt to a lender who will not wait. Offer a loan with "
            "strings attached, or expose the shortage, and the house is yours to bend.",
            "La venta paga una deuda antigua a un prestamista que no esperará. Quien ofrezca "
            "un préstamo con condiciones, o airee la penuria, tendrá a la casa a su merced.",
        ),
        (
            "The old servants of <f> say that its lawyers have not left the study in three days.",
            "Los criados viejos <f_de> dicen que sus abogados llevan tres días sin salir del "
            "despacho.",
            "The lawyers are preparing a claim that would shake the settlement. If it is "
            "filed, rivals will answer in kind; if the papers disappear, the house is ruined.",
            "Los abogados preparan una reclamación que sacudiría el lugar. Si se presenta, los "
            "rivales responderán igual; si los papeles desaparecen, la casa se arruina.",
        ),
        (
            "A rider in the colours of <f> was turned away at the gate of a neighbouring house.",
            "A un jinete con los colores <f_de> no lo dejaron pasar de la puerta en una casa "
            "vecina.",
            "He carried an offer of marriage or alliance, and the refusal was no accident. <f> "
            "will not forget the insult, and somebody could profit by mending it or by feeding "
            "it.",
            "Llevaba una oferta de matrimonio o de alianza, y el rechazo no fue casual. <f> no "
            "olvidará la ofensa, y alguien podría sacar partido reparándola o alimentándola.",
        ),
    ),
    "temple": (
        (
            "The bell of <f> was rung at the wrong hour, and when asked they said it was a "
            "mistake.",
            "La campana <f_de> sonó a deshora, y cuando preguntaron dijeron que fue un error.",
            "It was a signal to those who understand it. <f> is calling its people together "
            "without the knowledge of the rest, and what it asks of them will not be small.",
            "Fue una señal para quien la entiende. <f> reúne a los suyos sin que el resto lo "
            "sepa, y lo que les pedirá no será poco.",
        ),
        (
            "More people than usual leave the rites of <f> in tears, and nobody says what was "
            "preached.",
            "Más gente de la habitual sale llorando de los oficios <f_de>, y nadie dice qué se "
            "predicó.",
            "A new sermon is moving the congregation toward what <f> wants. It is sincere and "
            "dangerous; whoever answers it with scorn will lose the people, and whoever with "
            "reason may win them.",
            "Un sermón nuevo lleva a los fieles hacia lo que quiere <f>. Es sincero y "
            "peligroso; quien lo conteste con desprecio perderá a la gente, y quien lo haga "
            "con razones quizá la gane.",
        ),
        (
            "Pilgrims have been seen asking the way to <f>, and they do not look like pilgrims.",
            "Se ha visto a peregrinos preguntando el camino <f_a>, y no parecen peregrinos.",
            "They are envoys of a larger body who want to see how <f> is run. If <f> pleases "
            "them it gains rank; if not, it will be taken over.",
            "Son enviados de un cuerpo mayor que quieren ver cómo se gobierna <f>. Si la "
            "complacen, ganará rango; si no, la intervendrán.",
        ),
        (
            "The alms box of <f> is emptier every week, though the faithful say they give as "
            "always.",
            "La caja de limosnas <f_de> está cada semana más vacía, aunque los fieles dicen "
            "que dan como siempre.",
            "Someone inside is taking the difference, or <f> is spending it in a way that it "
            "cannot confess. Find out first and hold the congregation's trust in your hands.",
            "Alguien de dentro se queda con la diferencia, o <f> la gasta de un modo que no "
            "puede confesar. Quien lo averigüe primero tendrá en sus manos la confianza de los "
            "fieles.",
        ),
    ),
    "criminal": (
        (
            "Honest people say <f> collects its dues on the first day of every season, and "
            "nobody dares call it a tax.",
            "La gente honrada dice que <f> pasa a cobrar el primer día de cada estación, y "
            "nadie se atreve a llamarlo impuesto.",
            "The dues are real, and so is the protection they buy. If anybody tries to put a "
            "stop to it, <f> will make the settlement pay for the inconvenience; if it is left "
            "alone, it will push further.",
            "Las cuotas son reales, y también la protección que compran. Si alguien intenta "
            "ponerle freno, <f> hará pagar la molestia a todo el lugar; si se la deja en paz, "
            "irá más allá.",
        ),
        (
            "A man who crossed <f> woke to find his door nailed shut from outside.",
            "Un hombre que se enfrentó a <f> amaneció con la puerta clavada por fuera.",
            "The warning was meant for the rest. <f> is testing how far fear will go before "
            "someone resists; the first to resist will have to be supported or sacrificed.",
            "El aviso iba dirigido a los demás. <f> prueba hasta dónde llega el miedo antes de "
            "que alguien se resista; al primero que lo haga habrá que apoyarlo o sacrificarlo.",
        ),
        (
            "There are fewer drinkers every week in the taverns that do not pay <f>.",
            "Cada semana hay menos bebedores en las tabernas que no pagan a <f>.",
            "<f> is starving them of custom until they pay. One tavern keeper has thought of a "
            "way out that would hurt <f>; help or betray that keeper and the quarter will take "
            "sides.",
            "<f> los ahoga quitándoles clientela hasta que paguen. Alguien que lleva una "
            "taberna ha pensado una salida que perjudicaría a <f>; ayudar o traicionar a esa "
            "persona hará que el barrio tome partido.",
        ),
        (
            "Somebody is paying for the funerals of the poor, and the poor say it was <f>.",
            "Alguien paga los entierros de los pobres, y los pobres dicen que fue <f>.",
            "It was, and it buys <f> more loyalty than money could. If the generosity is "
            "exposed as bait, it may lose that; if it is praised, it grows.",
            "Así es, y le compra a <f> más lealtad de la que podría comprar el dinero. Si se "
            "descubre que la generosidad es un cebo, puede perderla; si se alaba, crecerá.",
        ),
    ),
    "guard": (
        (
            "The sentries of <f> changed their route last week, and the thieves have not "
            "noticed yet.",
            "Los centinelas <f_de> cambiaron de ronda la semana pasada, y los ladrones aún no "
            "se han dado cuenta.",
            "It is a trap, and the bait is a store that looks unguarded. If the plan works, "
            "<f> will earn credit; if it fails, a bystander will pay for it.",
            "Es una trampa, y el cebo es un almacén que parece sin vigilancia. Si el plan "
            "funciona, <f> ganará crédito; si falla, pagará un inocente.",
        ),
        (
            "People say the guards of <f> look away on certain nights.",
            "Dicen que los guardias <f_de> miran hacia otro lado ciertas noches.",
            "Only one or two do, and for private reasons; <f> as a whole is honest and angry "
            "about it. If the culprits are found by outsiders, <f> will lose face and punish "
            "them hard.",
            "Solo lo hacen uno o dos, por razones privadas; el resto es gente honrada y está "
            "furiosa. Si a los culpables los encuentra alguien de fuera, <f> perderá prestigio "
            "y los castigará con dureza.",
        ),
        (
            "A new lock was put on the armoury of <f>, and the key was not given to the captain.",
            "Han puesto una cerradura nueva en la armería <f_de>, y la llave no se dio al capitán.",
            "<f> distrusts someone inside and wants to keep weapons from them. Whoever learns "
            "who it is holds something over both sides.",
            "<f> desconfía de alguien de dentro y quiere mantener las armas lejos de esa "
            "persona. Quien averigüe quién es tendrá algo contra ambas partes.",
        ),
        (
            "Off-duty members of <f> were seen drilling in a field on the outskirts.",
            "Se ha visto a miembros <f_de> fuera de servicio entrenando en un campo de las "
            "afueras.",
            "<f> is preparing for a danger that it will not name, and it expects the "
            "authorities to ignore the warning. If the danger comes, those who drilled will be "
            "the only ones ready; if not, the drilling will look like conspiracy.",
            "<f> se prepara para un peligro que no quiere nombrar, y espera que las "
            "autoridades ignoren el aviso. Si el peligro llega, los que entrenaron serán los "
            "únicos preparados; si no, el entrenamiento parecerá conspiración.",
        ),
    ),
    "scholars": (
        (
            "The windows of <f> are lit all night, and the neighbours complain of the smell.",
            "En las ventanas <f_de> hay luz toda la noche, y los vecinos se quejan del olor.",
            "An experiment has gone further than <f> planned and cannot be stopped without "
            "loss. Help and share the result; hinder and bear the consequences.",
            "Un experimento ha ido más lejos de lo previsto por <f> y no puede detenerse sin "
            "pérdidas. Si se ayuda, se comparte el resultado; si se estorba, se cargará con "
            "las consecuencias.",
        ),
        (
            "A page of the records of <f> has been cut out, and the librarians swear nobody "
            "touched it.",
            "A los registros <f_de> les han cortado una página, y los bibliotecarios juran que "
            "nadie la tocó.",
            "<f> cut it out itself to hide that it had been wrong, and now fears a rival will "
            "find the gap. Recover the page and <f> owes you; reveal the gap and it loses its "
            "reputation.",
            "<f> la cortó para ocultar que se había equivocado, y ahora teme que un rival "
            "encuentre el hueco. Quien recupere la página tendrá a <f> en deuda; quien revele "
            "el hueco le quitará su reputación.",
        ),
        (
            "Pupils of <f> were seen copying inscriptions on the walls at night.",
            "Se ha visto a alumnos <f_de> copiando inscripciones de los muros de noche.",
            "The inscriptions bear on what <f> seeks, and a rival wants the copies. If they "
            "reach the rival, <f> loses its lead; if they are safe, a paper may follow.",
            "Las inscripciones atañen a lo que busca <f>, y un rival quiere las copias. Si "
            "llegan al rival, <f> perderá la ventaja; si se ponen a salvo, darán para un "
            "tratado.",
        ),
        (
            "A coach from a distant university has been waiting three days outside <f>.",
            "Un coche de una universidad lejana lleva tres días esperando ante <f>.",
            "The visitor wants to take away a member of <f> or to buy its library. <f> is "
            "divided; whoever tips it decides what stays in the settlement.",
            "El visitante quiere llevarse a un miembro <f_de> o comprar su biblioteca. Hay "
            "división de opiniones en <f>; quien incline la balanza decidirá qué se queda en "
            "el lugar.",
        ),
    ),
    "popular": (
        (
            "Chalk marks have appeared on the doors of the rich, the same mark every night.",
            "Han aparecido marcas de tiza en las puertas de los ricos, la misma cada noche.",
            "The marks are by <f>, and they are only a warning. If they go unanswered the next "
            "step will be a protest; if they are answered with force, a riot.",
            "Las marcas son de <f>, y no son más que un aviso. Si no se contestan, el "
            "siguiente paso será una protesta; si se contestan con fuerza, un motín.",
        ),
        (
            "People say <f> meets in a different cellar each week.",
            "Dicen que <f> se reúne cada semana en un sótano distinto.",
            "It moves not from fear but from habit, and the cellars belong to those it trusts. "
            "A listener at one door would hear plans that are bolder than the people think.",
            "Cambia de sitio no por miedo sino por costumbre, y los sótanos son de gente de "
            "confianza. Quien escuche tras una puerta oirá planes más audaces de lo que cree "
            "la gente.",
        ),
        (
            "Bread was handed out free in the poorest street, and the baker will not say who paid.",
            "En la calle más pobre repartieron pan gratis, y el panadero no dice quién pagó.",
            "<f> paid, and the baker was told to say nothing so that the gift would look like "
            "charity. If the source is revealed, rivals will call it bribery; if it is kept, "
            "the debt grows.",
            "Pagó <f>, y al panadero le dijeron que callara para que el regalo pareciera "
            "caridad. Si se revela de dónde vino, los rivales lo llamarán soborno; si se "
            "oculta, la deuda crecerá.",
        ),
        (
            "Somebody has painted a slogan on the town hall, and nobody can find out who.",
            "Alguien ha pintado un lema en el ayuntamiento, y no hay manera de saber quién ha "
            "sido.",
            "<f> did it, and half the street knows it. The question now is whether the slogan "
            "will be punished or adopted; whoever decides will tip the whole street.",
            "Lo hizo <f>, y media calle lo sabe. Ahora se trata de si el lema será castigado o "
            "adoptado; quien lo decida inclinará toda la calle.",
        ),
    ),
    "farmers": (
        (
            "Farmers no longer sell to the buyer who comes each autumn, and nobody says why.",
            "Los campesinos ya no venden al comprador que viene cada otoño, y nadie dice por qué.",
            "<f> has agreed it among its members, and a second buyer is on the way. If the "
            "first buyer retaliates, the village is caught between them; if both come, it wins.",
            "<f> lo ha acordado entre sus miembros, y viene un segundo comprador. Si el "
            "primero toma represalias, el pueblo quedará atrapado entre ambos; si vienen los "
            "dos, saldrá ganando.",
        ),
        (
            "The stones that mark the boundary of a field were moved in the night.",
            "Han movido de noche las piedras que marcan el lindero de un campo.",
            "It moved the stones itself, to see whether anybody defends the old line. Nobody "
            "has made the connection yet, and the first to do so will have to choose between "
            "neighbours.",
            "Las piedras las movió su gente, para ver si alguien defiende la vieja linde. Aún "
            "nadie ha atado cabos, y el primero que lo haga tendrá que elegir entre vecinos.",
        ),
        (
            "A cart of seed went missing from the common barn, and <f> has called a meeting.",
            "Ha desaparecido un carro de semilla del granero común, y <f> ha convocado una "
            "reunión.",
            "The seed was lent in secret to a family in need, and <f> will decide whether to "
            "forgive or to punish. Either way the family must be found before the meeting.",
            "La semilla se prestó en secreto a una familia necesitada, y <f> decidirá si "
            "perdona o castiga. En cualquier caso, hay que encontrar a la familia antes de la "
            "reunión.",
        ),
        (
            "A well went dry on one side of the village and not on the other.",
            "Un pozo se ha secado en un lado del pueblo y en el otro no.",
            "<f> is quietly diverting the water to its own fields. Prove it and the village "
            "divides; hide it and <f> grows bolder.",
            "<f> está desviando el agua hacia sus campos sin hacer ruido. Si se prueba, el "
            "pueblo se divide; si se oculta, <f> se crecerá.",
        ),
    ),
    "caravaneers": (
        (
            "The drivers of <f> have begun to travel in a single column, which they never did "
            "before.",
            "Los arrieros <f_de> han empezado a viajar en una sola columna, algo que nunca hacían.",
            "<f> fears an ambush on the road and has not told the rest. Warn the others and "
            "<f> is ashamed; stay silent and a trader pays.",
            "<f> teme una emboscada en el camino y no se lo ha dicho a los demás. Quien avise "
            "a los otros avergonzará a <f>; quien calle verá cómo paga un comerciante.",
        ),
        (
            "Fodder for the animals has doubled in price, and the carters blame one another.",
            "El forraje ha doblado su precio, y los carreteros se culpan entre sí.",
            "<f> has bought the supply in advance to push out the small drivers. Break the "
            "hoard and they survive; leave it and they will sell their carts.",
            "<f> ha comprado el suministro por adelantado para echar a los transportistas "
            "pequeños. Si alguien rompe el acaparamiento, sobrevivirán; si no, tendrán que "
            "vender los carros.",
        ),
        (
            "A map has been seen changing hands in the camp, and the mark on it is not a known "
            "road.",
            "Se ha visto cambiar de manos un mapa en el campamento, y la señal que lleva no es "
            "de ningún camino conocido.",
            "<f> is looking for a new route that avoids the tolls, and a guide has promised to "
            "show it. The route is real and dangerous; whoever follows will find a prize or a "
            "grave.",
            "<f> busca una ruta nueva que evite los peajes, y un guía ha prometido mostrarla. "
            "La ruta existe y es peligrosa; quien la siga encontrará un premio o una tumba.",
        ),
        (
            "A driver of <f> arrived on foot, without cart or animals, and will not speak of it.",
            "Un arriero <f_de> llegó a pie, sin carro ni animales, y no quiere hablar de ello.",
            "The load was taken by those whom <f> pays for safe passage, and the driver was "
            "told to say nothing. If the loss is known, others will stop paying them; if not, "
            "<f> is robbed twice.",
            "La carga se la llevaron aquellos a quienes <f> paga por pasar sin riesgo, y se le "
            "dijo al arriero que callara. Si se sabe la pérdida, otros dejarán de pagarles; si "
            "no, <f> sufre un doble robo.",
        ),
    ),
    "veterans": (
        (
            "The old soldiers of <f> polish their arms every night, though no order was given.",
            "Los viejos soldados <f_de> bruñen sus armas cada noche, sin que nadie lo haya "
            "ordenado.",
            "<f> expects to be called, or fears to be forgotten. If the call does not come, "
            "the veterans may decide to act without one.",
            "<f> espera que la llamen, o teme que la olviden. Si la llamada no llega, los "
            "veteranos pueden decidir actuar sin ella.",
        ),
        (
            "A veteran of <f> was found drunk in the street, shouting the names of the dead.",
            "Encontraron a un veterano <f_de> borracho en plena calle, gritando nombres de "
            "muertos.",
            "The names are real, and so is what he wanted to say: somebody sold the garrison. "
            "<f> wants to silence him before it spreads, or avenge the dead. Either way he "
            "needs a protector.",
            "Los nombres son reales, y también lo que quería decir: alguien vendió a la "
            "guarnición. <f> quiere callarlo antes de que se extienda, o vengar a los muertos. "
            "De un modo u otro, necesita un protector.",
        ),
        (
            "The widows of the fallen have begun to meet in the house of <f> every week.",
            "Las viudas de los caídos han empezado a reunirse cada semana en la sede <f_de>.",
            "They are drafting a petition, and <f> backs it. Delivered, it embarrasses the "
            "authorities; ignored, it will be read aloud in the square.",
            "Redactan una petición, y <f> la respalda. Si se entrega, avergonzará a las "
            "autoridades; si se ignora, se leerá en voz alta en la plaza.",
        ),
        (
            "Somebody has taken the old flag of <f> out of its chest and hung it on the wall "
            "of the barracks.",
            "Alguien ha sacado del arcón la vieja bandera <f_de> y la ha colgado en la pared "
            "del cuartel.",
            "It is a statement: <f> still counts. If taken down by force, the soldiers will "
            "rally to it; if left, it will draw recruits.",
            "Es una declaración: <f> todavía cuenta. Si se descuelga a la fuerza, los soldados "
            "se unirán en torno a ella; si se deja, atraerá reclutas.",
        ),
    ),
    "household": (
        (
            "The servants of <f> whisper that the old silver has been counted twice.",
            "Los criados <f_de> susurran que han contado dos veces la plata vieja.",
            "Someone is selling pieces one by one, and <f> will blame whoever is nearest. Find "
            "the real seller and spare a scapegoat.",
            "Alguien vende piezas una a una, y <f> culpará a quien esté más cerca. Si se halla "
            "al verdadero vendedor, se librará a un chivo expiatorio.",
        ),
        (
            "A new cook has appeared at <f>, and nobody remembers hiring one.",
            "Ha aparecido un cocinero nuevo en <f>, y nadie recuerda haberlo contratado.",
            "The cook is an informer for a rival house, and <f> has noticed but wants to use "
            "the channel. Feed a lie through it or turn the cook, and the rival is blinded.",
            "El cocinero es un informante de una casa rival, y <f> se ha dado cuenta pero "
            "quiere usar el canal. Si se le pasa una mentira o se le convence, el rival queda "
            "a ciegas.",
        ),
        (
            "The head of the house has dismissed three servants this month, and the rest do "
            "not know why.",
            "Quien manda en la casa ha despedido a tres criados este mes, y los demás no saben "
            "por qué.",
            "They knew something. It has shaken <f>, which is cleaning house, but those it "
            "dismissed would talk for a price.",
            "Sabían algo. El asunto ha sacudido a <f>, que hace limpieza entre los suyos, pero "
            "los despedidos hablarían por un buen precio.",
        ),
        (
            "The lamp of the household of <f> is lit in the attic every night.",
            "Cada noche se enciende la lámpara del desván de la casa <f_de>.",
            "A relative whom <f> does not acknowledge lives there, and the lamp is a sign. If "
            "the relative is brought out, the succession is in doubt.",
            "Allí vive un pariente al que <f> no reconoce, y la lámpara es una señal. Si se "
            "saca al pariente a la luz, la sucesión queda en duda.",
        ),
    ),
    "burghers": (
        (
            "Respectable people of <f> have been seen at the door of the town hall at odd hours.",
            "Se ha visto a gente respetable <f_de> ante la puerta del ayuntamiento a horas "
            "extrañas.",
            "<f> is lobbying clerks for a favour before a vote. Whoever buys the clerks first "
            "decides; whoever exposes the lobbying loses an ally and gains a reputation.",
            "<f> presiona a los escribientes para obtener un favor antes de una votación. "
            "Quien compre antes a los escribientes decidirá; quien denuncie las presiones "
            "perderá un aliado y ganará fama.",
        ),
        (
            "The new paving in the main street stops at the house of a member of <f>.",
            "El nuevo empedrado de la calle mayor se detiene ante la casa de un miembro <f_de>.",
            "The money ran out, or was diverted. <f> blames the town, and the town blames <f>; "
            "a reckoning of the accounts would please everybody except those who kept them.",
            "Se acabó el dinero, o se desvió. <f> culpa al concejo, y el concejo culpa a <f>; "
            "una revisión de las cuentas agradaría a todos menos a quienes las llevaron.",
        ),
        (
            "A petition with a hundred signatures from <f> has been lost on the way to the "
            "council.",
            "Una petición con cien firmas <f_de> se ha perdido de camino al consejo.",
            "It was not lost: somebody in the council kept it back. <f> will gather the "
            "signatures again, angrier. Find the culprit and hold both sides.",
            "No se perdió: alguien del consejo la retuvo. <f> volverá a reunir las firmas, más "
            "furiosa. Quien dé con el culpable tendrá a ambas partes.",
        ),
        (
            "The wealthy members of <f> have started sending their children to study elsewhere.",
            "Los miembros ricos <f_de> han empezado a mandar a sus hijos a estudiar fuera.",
            "<f> doubts the settlement's future, or plans a break. Those who stay will have to "
            "fill the gap, and somebody will make a profit from it.",
            "<f> duda del porvenir del lugar, o prepara una ruptura. Quienes se queden tendrán "
            "que llenar el hueco, y alguien sacará provecho.",
        ),
    ),
    "court": (
        (
            "People say <f> has a new favourite and an old enemy, and the two are the same person.",
            "Dicen que <f> tiene un nuevo favorito y un viejo enemigo, y que son la misma persona.",
            "<f> is courting its enemy to draw them in, and the favourite knows it and plays "
            "along. When one side breaks, someone will be left holding the proof.",
            "<f> corteja a su enemigo para atraerlo, y el favorito lo sabe y le sigue el "
            "juego. Cuando un bando ceda, alguien se quedará con la prueba.",
        ),
        (
            "A messenger of <f> rode through the night and arrived with a different letter "
            "than the one he left with.",
            "Un mensajero <f_de> cabalgó toda la noche y llegó con una carta distinta a la que "
            "llevaba al salir.",
            "The letter was swapped by a rival of <f>. The new text is harmless but "
            "humiliating. If <f> learns it was changed, it will start a quarrel; if not, it "
            "will answer a text it never wrote.",
            "La carta la cambió un rival <f_de>. El nuevo texto es inofensivo pero humillante. "
            "Si <f> sabe que fue cambiada, provocará una disputa; si no, contestará a un texto "
            "que nunca escribió.",
        ),
        (
            "The banquets of <f> have grown longer, and the guests leave quieter.",
            "Los banquetes <f_de> se alargan, y los invitados salen más callados.",
            "The banquets are where <f> counts its votes and its debts. Whoever is seated near "
            "the host hears the real prices; whoever is not is the price.",
            "En los banquetes <f> cuenta sus votos y sus deudas. Quien se sienta cerca del "
            "anfitrión oye los precios reales; quien no, es el precio.",
        ),
        (
            "An official of the court asked for the registers of <f> and was told they were "
            "being copied.",
            "Un funcionario de la corte pidió los registros <f_de> y le dijeron que los "
            "estaban copiando.",
            "They are being altered. <f> hopes to pass an inspection with clean books; a clerk "
            "who has the originals could ruin it, or name a price for them.",
            "Los están alterando. <f> espera superar una inspección con las cuentas limpias; "
            "un escribiente que conserve los originales podría causar su ruina, o ponerles "
            "precio.",
        ),
    ),
}

# A hidden faction (a criminal one) is told by what it leaves behind: no name, no leader
HIDDEN: dict[str, Texts] = {
    "criminal": (
        (
            "Strange lights move among the old storehouses after midnight, and the dogs do not "
            "bark.",
            "Entre los viejos almacenes se ven luces extrañas después de medianoche, y los "
            "perros no ladran.",
            "The storehouses are where it keeps and moves its goods. If anybody comes too "
            "close the goods vanish; if the neighbours talk, they pay.",
            "En los almacenes guarda y mueve su mercancía. Si alguien se acerca demasiado, la "
            "mercancía desaparece; si los vecinos hablan, lo pagan.",
        ),
        (
            "A carter swears he delivered the same crates to the same door twice in a week.",
            "Un carretero jura que entregó las mismas cajas en la misma puerta dos veces en "
            "una semana.",
            "It hides its stock in plain sight and moves it back and forth. A cart that is "
            "followed would lead to the real storehouse, and somebody pays to stop it.",
            "Esconde su género a la vista y lo mueve de un lado a otro. Un carro al que se "
            "siga llevaría al almacén verdadero, y hay quien paga para impedirlo.",
        ),
        (
            "Three people this month were told by letter to stay away from a certain street, "
            "and none will say which.",
            "Tres personas han recibido este mes una carta que les pide no acercarse a cierta "
            "calle, y ninguna dice cuál.",
            "The street is where it meets, and it cannot afford a witness; the letters are "
            "polite for now.",
            "En esa calle se reúne, y no puede permitirse un testigo; las cartas son corteses "
            "por ahora.",
        ),
        (
            "A coin of a kind nobody knows keeps turning up in the market.",
            "En el mercado no dejan de aparecer monedas de un tipo que nadie conoce.",
            "It pays its people in foreign coin so that nothing can be traced. Those who "
            "accept the coin become part of its network without knowing it.",
            "Paga a los suyos con moneda extranjera para que nada pueda rastrearse. Quienes "
            "aceptan la moneda pasan a formar parte de su red sin saberlo.",
        ),
    ),
}
