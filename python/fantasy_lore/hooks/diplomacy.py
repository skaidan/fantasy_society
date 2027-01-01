"""Rumours about the neighbouring states of a burg, from the diplomacy of its Azgaar state.

Friendship (an ally or a friendly state), tension (a rival or a state it suspects), conflict (an
enemy at war) and tribute (the state is a vassal of the neighbour, or its suzerain). A neutral or
unknown state gives none. Each hook is available only when the profile has such a neighbour, so a
settlement without a world never gets one, and it names that neighbour in the rumour and the
truth. The text claims nothing about the buildings of the settlement.
"""

from random import Random

from ..i18n import Language
from ..models import Settlement, SettlementType
from ..world import neighbours_of
from .growth import Growth
from .templates import HookTemplate, Slots, hook, kinds, say

ALL_TYPES = kinds(*SettlementType)


def _slots(relation_hook: str):
    def slots(settlement: Settlement, rng: Random) -> Slots:
        names = neighbours_of(settlement.world, relation_hook)
        name = rng.choice(names)
        return {Language.EN: {"neighbour": name}, Language.ES: {"neighbour": name}}

    return slots


def _check(relation_hook: str):
    return lambda settlement: bool(neighbours_of(settlement.world, relation_hook))


def _world_hook(key: str, relation_hook: str, *variants) -> HookTemplate:
    return hook(
        key,
        ALL_TYPES,
        *variants,
        sources=("world",),
        check=_check(relation_hook),
        slots=_slots(relation_hook),
    )


DIPLOMACY: tuple[HookTemplate, ...] = (
    _world_hook(
        "world_friendship",
        "friendship",
        say(
            "Riders from {neighbour} came by in the night, and they were welcomed like kin.",
            "Unos jinetes de {neighbour} pasaron de noche y se les recibió como a parientes.",
            "They carry an offer of marriage to seal the friendship between the two states, but "
            "the person they ask for is secretly promised to someone else. Either the match goes "
            "ahead against that person's will, or the secret comes out and the friendship cools.",
            "Traen una oferta de boda para sellar la amistad entre los dos estados, pero la "
            "persona que piden está prometida en secreto a otra. O la boda sigue adelante contra "
            "su voluntad, o el secreto sale a la luz y la amistad se enfría.",
        ),
        say(
            "They say the road to {neighbour} is safe now, and that those who take it come back "
            "richer.",
            "Dicen que el camino a {neighbour} es seguro ahora y que quienes lo recorren vuelven "
            "más ricos.",
            "The friendship is real, but the road is kept safe by paid bandits who tax every "
            "traveller for the benefit of an official here. Expose the official and the road "
            "turns dangerous again; keep silent and share the profit.",
            "La amistad es real, pero el camino lo mantienen seguro unos bandidos a sueldo que "
            "cobran a cada viajero en beneficio de un cargo del lugar. Si se denuncia al cargo, "
            "el camino vuelve a ser peligroso; si se calla, se comparte la ganancia.",
        ),
    ),
    _world_hook(
        "world_tension",
        "tension",
        say(
            "Strangers from {neighbour} have been asking too many questions about who keeps the "
            "roads.",
            "Unos forasteros de {neighbour} han hecho demasiadas preguntas sobre quién vigila "
            "los caminos.",
            "They are scouts of {neighbour}, counting the defenders for a quarrel that the rulers of "
            "both sides would rather keep quiet. They can be bought off, followed to their camp, "
            "or fed false numbers.",
            "Son exploradores de {neighbour} que cuentan a los defensores para una disputa que los "
            "gobernantes de ambos lados preferirían callar. Se les puede comprar, seguirlos hasta "
            "su campamento o darles cifras falsas.",
        ),
        say(
            "Goods sent to and from {neighbour} keep spoiling on the way, and each side blames "
            "the other.",
            "Las mercancías que van y vienen de {neighbour} se estropean por el camino, y cada "
            "bando culpa al otro.",
            "A band that profits from the quarrel is sabotaging the trade between the two "
            "states. Catching them would cool the feud; leaving them to work lets it grow.",
            "Una banda que se beneficia de la disputa sabotea el comercio entre los dos "
            "estados. Atraparla enfriaría la rivalidad; dejarla actuar la hace crecer.",
        ),
    ),
    _world_hook(
        "world_conflict",
        "conflict",
        say(
            "Wounded fighters say the war with {neighbour} is going worse than the proclamations "
            "admit.",
            "Los combatientes heridos dicen que la guerra con {neighbour} va peor de lo que admiten "
            "los pregones.",
            "The rulers are hiding a lost battle to keep the levies coming. A veteran who knows "
            "the truth wants to leave for good, and the officers silence deserters. Hide the "
            "veteran, hand them over, or take their news to the right ears.",
            "Los gobernantes ocultan una batalla perdida para que sigan llegando las levas. Un "
            "veterano que sabe la verdad quiere marcharse para siempre, y los oficiales callan a "
            "los desertores. Se le puede esconder, entregar, o llevar sus noticias a quien deba "
            "oírlas.",
        ),
        say(
            "A cart came in at dusk from the border with {neighbour}, and the sentries would not "
            "say what it carried.",
            "Al anochecer llegó un carro de la frontera con {neighbour} y los centinelas no "
            "quisieron decir qué traía.",
            "It carries the bodies of local volunteers who fell in the war, and the letters they "
            "wrote. The families do not know yet. Break the news with care, or find who is "
            "delaying it and why.",
            "Trae los cuerpos de voluntarios del lugar caídos en la guerra y las cartas que "
            "escribieron. Las familias aún no lo saben. Se puede dar la noticia con cuidado, o "
            "averiguar quién la retrasa y por qué.",
        ),
    ),
    _world_hook(
        "world_tribute_owed",
        "tribute_owed",
        say(
            "The collectors of {neighbour} are due again, and nobody here wants to be the one to "
            "open the door.",
            "Los recaudadores de {neighbour} vuelven a estar al llegar, y nadie quiere ser quien "
            "abra la puerta.",
            "The tribute owed this year is more than the place can pay. The ruler plans to sell "
            "something that is not theirs to sell to cover the gap. Help find the coin, or the "
            "thing.",
            "El tributo de este año supera lo que el lugar puede pagar. El gobernante piensa vender algo "
            "que no es suyo para cubrir la diferencia. Se puede ayudar a encontrar el dinero, o "
            "la cosa.",
        ),
        say(
            "Somebody keeps chalking the old name of the place on the doors at night, a name from "
            "before the oath to {neighbour}.",
            "Alguien pinta con tiza por la noche el viejo nombre del lugar en las puertas, uno "
            "anterior al juramento a {neighbour}.",
            "A circle of locals wants to refuse the tribute and is gathering arms in secret. A "
            "spy of {neighbour} has noticed. Warn them, join them, or sell them out.",
            "Un círculo de vecinos quiere negarse a pagar el tributo y reúne armas en secreto. Un "
            "espía de {neighbour} se ha dado cuenta. Se les puede avisar, unirse a ellos o "
            "venderlos.",
        ),
    ),
    _world_hook(
        "world_tribute_due",
        "tribute_due",
        say(
            "The tribute from {neighbour} has not come this season, and the ruler pretends not "
            "to mind.",
            "El tributo de {neighbour} no ha llegado esta temporada y el gobernante finge no "
            "darle importancia.",
            "The vassal is quietly gathering strength and means to refuse payment. The ruler "
            "needs someone to learn how strong it is before sending troops.",
            "El vasallo reúne fuerzas en silencio y pretende negarse a pagar. El gobernante "
            "necesita a alguien que averigüe lo fuerte que es antes de enviar tropas.",
        ),
        say(
            "A messenger from {neighbour} was seen leaving by the back way, with empty hands.",
            "Se vio a un mensajero de {neighbour} salir por la puerta de atrás con las manos "
            "vacías.",
            "The messenger came to beg for a delay: a bad year has left the vassal unable to "
            "pay. The ruler may show mercy or squeeze harder, and either way word of it will "
            "spread.",
            "El mensajero venía a pedir un aplazamiento: un mal año ha dejado al vasallo "
            "sin poder pagar. El gobernante puede mostrarse clemente o apretar más, y en ambos "
            "casos se sabrá.",
        ),
    ),
)


# The rumours about the neighbours: more variants and new templates.
#
# Every line of ``TEXT`` is one variant, rumour and truth in English and in Spanish (see
# ``hooks.growth``). Each template names a neighbour through the slot ``{neighbour}`` and is offered
# only when the settlement has a neighbour of that kind of relation, as in ``hooks.diplomacy``.

TEXT = """
== world_friendship
A gift of fine cloth arrived from {neighbour}, and the elders spent a whole evening arguing over who should be seen wearing it. || Ha llegado un regalo de paño fino de {neighbour}, y los ancianos pasaron una tarde entera discutiendo quién debía lucirlo. || The cloth is a test: the givers want to see who in the settlement is vain, because they plan to deal with the vain more easily. Whoever wears it first is marked. Wear it with care, or give it away. || El paño es una prueba: los donantes quieren ver quién del lugar es vanidoso, porque piensan tratar más fácilmente con los vanidosos. Quien lo luzca primero queda marcado. Cabe lucirlo con cuidado, o regalarlo.
A pair of envoys from {neighbour} asked to see the oldest house in the place, and were shown it, and wept. || Dos enviados de {neighbour} pidieron ver la casa más antigua del lugar, se la enseñaron, y lloraron. || Their ancestors lived there before they were driven out, and they have come to ask quietly to buy it back. The owner does not know its worth. A clever buyer could profit by buying first and selling to them. || Sus antepasados vivieron allí antes de ser expulsados, y han venido a pedir en silencio que se la vendan. El dueño no sabe lo que vale. Un comprador listo podría ganar comprando antes y vendiéndosela a ellos.
Children say a peddler from {neighbour} gives out sweets with a picture of a crown on them, and the parents have begun to buy them too. || Los niños dicen que un buhonero de {neighbour} reparte dulces con un dibujo de una corona, y los padres también han empezado a comprarlos. || The sweets are a way to make the neighbour's ruler loved: the crown is his. It is harmless and quite effective, and a local rival of the ruler is angry. A trifle could become a feud. || Los dulces son un modo de hacer querer al gobernante vecino: la corona es suya. Es inofensivo y bastante eficaz, y un rival local del gobernante está furioso. Una nadería podría convertirse en enemistad.
The herbalists and the cooks of the place have all been invited to a feast in {neighbour}, and they will not say why. || A los herbolarios y a los cocineros del lugar los han invitado a un banquete en {neighbour}, y no quieren decir por qué. || The neighbouring court wants to learn the local recipes and cures, and is paying well for them. The invited are taking more than they should. Go with them to learn what is given away, or warn the elders. || La corte vecina quiere aprender las recetas y remedios de aquí, y los paga bien. Los invitados se llevan más de lo que deberían. Cabe ir con ellos para ver qué se entrega, o avisar a los ancianos.

== world_tension
A trader from {neighbour} raised the price of everything he sold by a copper, and when asked, said only that it would soon be worth it. || Un tratante de {neighbour} subió en un cobre el precio de todo lo que vendía, y al preguntarle solo dijo que pronto valdría la pena. || His masters expect a closing of the border, and he is stocking nothing: he sells everything now at a premium and will not return. Those who buy cheaply now will be glad. The border is closing in a fortnight. || Sus amos esperan el cierre de la frontera, y no repone nada: lo vende todo ahora con sobreprecio y no volverá. Quienes compren barato ahora se alegrarán. La frontera se cierra en quince días.
A notice in the tongue of {neighbour} was nailed to the post at the crossroads and torn down by morning, and nobody will say what it said. || Un aviso en la lengua de {neighbour} fue clavado en el poste del cruce y arrancado al amanecer, y nadie quiere decir qué ponía. || It was a demand for a tax on travellers, signed by a rival lord. The elders tore it down to avoid a quarrel they cannot win, and have told nobody. If it is posted again they will have to act. || Era la exigencia de un impuesto a los viajeros, firmada por un señor rival. Los ancianos lo arrancaron para evitar una pelea que no pueden ganar, y no se lo han dicho a nadie. Si se vuelve a colocar tendrán que actuar.
They say a man was beaten in the road for speaking well of {neighbour}, and that he did not name his attackers. || Dicen que a un hombre le pegaron en el camino por hablar bien de {neighbour}, y que no nombró a sus agresores. || The attackers were his own cousins, and he is protecting them out of family loyalty. The cousins have been paid by a faction that wants hatred to grow. The faction's paymaster is a respected neighbour. || Los agresores eran sus primos, y los protege por lealtad familiar. A los primos los ha pagado una facción que quiere que crezca el odio. El pagador de la facción es un vecino respetado.
A couple who moved from {neighbour} last year have been asked by neighbours to take their washing elsewhere, and have not been spoken to since. || A una pareja que se mudó desde {neighbour} el año pasado, sus vecinos les han pedido que laven su ropa en otro sitio, y nadie les ha hablado desde entonces. || They are innocent, and the quarrel was started by a man who owes them money and wants them gone. Their cause would find friends if someone spoke up. The debtor is the one who gains. || Son inocentes, y el pleito lo empezó un hombre que les debe dinero y quiere que se vayan. Su causa hallaría amigos si alguien hablase. El deudor es el que sale ganando.

== world_conflict
A cart of straw passed through at midnight, lamps shaded, and the driver spoke in the accent of {neighbour}. || Una carreta de paja pasó a medianoche con las lámparas tapadas, y el conductor hablaba con el acento de {neighbour}. || Under the straw were people: refugees fleeing the fighting, hidden by a local family who is paid to shelter them. The family is frightened of being found out. Aid them with food, or inform the authorities. || Bajo la paja iba gente: refugiados que huían de los combates, escondidos por una familia local a la que pagan por darles cobijo. La familia teme que la descubran. Cabe ayudarlos con comida, o avisar a las autoridades.
A rumour says the wells have been tasted by a stranger and spat out, and he was wearing the colours of {neighbour}. || Corre el rumor de que un forastero probó los pozos y escupió, y que vestía los colores de {neighbour}. || He was a scout checking which waters are fit to drink, to know if an army could camp near the place. The answer was no, and the scout is relieved. A well that is made worse by a local would make sure. || Era un explorador que comprobaba qué aguas se pueden beber, para saber si un ejército podría acampar cerca del lugar. La respuesta fue que no, y el explorador respiró aliviado. Un pozo estropeado a propósito por un local lo aseguraría.
The old people have begun to bury their savings and to say prayers they have not said since the last war with {neighbour}. || Los viejos han empezado a enterrar sus ahorros y a decir plegarias que no decían desde la última guerra con {neighbour}. || They remember what happens to a place at the start of a war: the first to come are the tax-takers, not the armies. The buried coin is real, and a few scoundrels have noticed the diggers. A watcher is needed. || Recuerdan lo que le pasa a un lugar al empezar una guerra: los primeros en llegar son los recaudadores, no los ejércitos. Las monedas enterradas son reales, y unos cuantos pillos han notado a los que cavan. Hace falta un vigía.
Someone has been writing the names of the leading families on a list, and a man from {neighbour} paid twice for a copy. || Alguien ha estado escribiendo los nombres de las familias principales en una lista, y un hombre de {neighbour} pagó dos veces por una copia. || It is a list of those who could pay a ransom, kept by a clerk who sells it to both sides. He is clever and frightened of both. Buy him out, or expose him to the families. || Es una lista de quienes podrían pagar un rescate, que lleva un escribiente que la vende a ambos bandos. Es listo y teme a los dos. Cabe comprarle la lista, o delatarlo ante las familias.

== world_tribute_owed
The tribute for {neighbour} has been counted twice this week, and each count came out a little different. || El tributo para {neighbour} se ha contado dos veces esta semana, y cada recuento salió un poco distinto. || A collector is skimming a small amount each time, and the difference grows. The elders suspect and cannot prove it. An honest outsider could do the counting and be rewarded. || Un recaudador se queda con una pequeña cantidad cada vez, y la diferencia crece. Los ancianos sospechan y no pueden probarlo. Un forastero honrado podría hacer el recuento y recibir una recompensa.
A little girl has been taught a song in the language of {neighbour}, to sing at a ceremony when the tribute is delivered. || A una niña le han enseñado una canción en la lengua de {neighbour}, para cantarla en una ceremonia cuando se entregue el tributo. || The elders hope that the song will soften the envoy, and the child is terrified. She is the daughter of a woman who was once the ruler's favourite. The envoy may remember her. This could help or harm. || Los ancianos esperan que la canción ablande al enviado, y la niña está aterrada. Es hija de una mujer que fue una vez favorita del gobernante. El enviado quizá la recuerde. Esto podría ayudar o perjudicar.
They say a pot of gold was added to the tribute for {neighbour} in secret, and nobody knows who gave it. || Dicen que se añadió en secreto una olla de oro al tributo para {neighbour}, y nadie sabe quién la dio. || A rich old woman gave it to buy the freedom of her grandson, held as a hostage. Her gift may free him, or may be taken and ignored. She has asked nobody to speak of it. Help her to be sure it reaches the right hand. || Una anciana rica lo dio para comprar la libertad de su nieto, retenido como rehén. Su regalo quizá lo libere, o quizá lo tomen y lo ignoren. No ha pedido a nadie que hable de ello. Cabe ayudarla a que llegue a la mano adecuada.
A tax-clerk who came back from {neighbour} says that the ruler there is a very young man, and that the people are not afraid of him. || Un escribiente de impuestos que volvió de {neighbour} dice que el gobernante de allí es un hombre muy joven, y que la gente no le tiene miedo. || The young ruler is weak and his ministers hold the power. The tribute could be bargained down by pleading with the ministers, who like gifts. One of them is known to be kind to a fair offer. || El joven gobernante es débil y sus ministros tienen el poder. El tributo podría rebajarse suplicando a los ministros, a quienes les gustan los regalos. Se sabe que uno de ellos atiende bien una oferta justa.

== world_tribute_due
A messenger from {neighbour} arrived with the tribute early, and the elders asked him to leave it outside and come back tomorrow. || Un mensajero de {neighbour} llegó con el tributo antes de tiempo, y los ancianos le pidieron que lo dejara fuera y volviera mañana. || The tribute was brought early because the ruler there fears being asked for more, and the elders want time to prepare a grander welcome to show their strength. They are bluffing: the stores are low. A donation would help. || El tributo llegó antes de tiempo porque el gobernante de allí teme que le pidan más, y los ancianos quieren tiempo para preparar una acogida más grande y mostrar su fuerza. Están fanfarroneando: las reservas son escasas. Una donación ayudaría.
It is said that the gold from {neighbour} is a little lighter than it used to be, and that the clerk has stopped weighing it. || Se dice que el oro de {neighbour} pesa algo menos que antes, y que el escribiente ha dejado de pesarlo. || The coin is debased, and the clerk has been bribed to look away. The embezzler is a magistrate who exchanges good coin for bad. A fair weighing in public would shame him. || La moneda está rebajada, y al escribiente le han pagado para que mire a otro lado. El defraudador es un magistrado que cambia moneda buena por mala. Un pesaje público y justo lo avergonzaría.
A boy from {neighbour} came to live at the settlement and is treated like a prince, though nobody will say why. || Un muchacho de {neighbour} ha venido a vivir al lugar y lo tratan como a un príncipe, aunque nadie quiere decir por qué. || He is a hostage, the child of the neighbour's ruler, held as a guarantee of the tribute. He knows it and plays along. He hates the confinement and would listen to a friend. A friend could make an ally of him. || Es un rehén, el hijo del gobernante vecino, retenido como garantía del tributo. Lo sabe y sigue el juego. Odia el encierro y escucharía a un amigo. Un amigo podría hacer de él un aliado.
Every season the elders choose the most handsome horse for the tribute to {neighbour}, and every season the horse is returned. || Cada temporada los ancianos eligen el caballo más hermoso para el tributo a {neighbour}, y cada temporada lo devuelven. || The ruler there sends the horse back as a quiet insult, saying the gift is too fine for a lesser state. The elders pretend to be flattered. A hurt pride will turn to resentment, and a clever offer could use that. || El gobernante de allí devuelve el caballo como un insulto discreto, diciendo que el regalo es demasiado fino para un estado menor. Los ancianos fingen sentirse halagados. El orgullo herido se volverá rencor, y una oferta hábil podría aprovecharlo.

== world_friendship_pact
Two musicians from {neighbour} have been playing a duet every evening in the square, and the old people dance for the first time in years. || Dos músicos de {neighbour} tocan un dúo cada tarde en la plaza, y los viejos bailan por primera vez en años. || They have been sent by their ruler to charm the place, so that a request will be granted more easily next season. They are good and sincere, and one has fallen in love with a local. The request is for a right of passage. || Los ha enviado su gobernante para hechizar el lugar, de modo que una petición se conceda más fácilmente la temporada próxima. Son buenos y sinceros, y uno se ha enamorado de una persona del lugar. La petición es un derecho de paso.
Someone has been carving the badge of {neighbour} next to the one of the place on the lintel of every new house. || Alguien talla el emblema de {neighbour} junto al del lugar en el dintel de cada casa nueva. || A carpenter does it to win commissions from the neighbouring people, who pay more for what looks friendly. It is a trick and quite harmless. Others have started copying him, and the badge is spreading to places it should not. || Un carpintero lo hace para ganar encargos de la gente vecina, que paga más por lo que parece amistoso. Es un truco bastante inofensivo. Otros han empezado a copiarlo, y el emblema se extiende a sitios donde no debería.
A caravan from {neighbour} was given free lodging and a banquet, and left in the morning without paying for anything, as is the custom. || A una caravana de {neighbour} le dieron alojamiento y banquete gratis, y se fue por la mañana sin pagar nada, como es costumbre. || The custom is old and a loss to the host, who has quietly begun to run out of money. The elders do not wish to break the friendship. A fair and discreet gift from the neighbour would cure the difficulty. || La costumbre es vieja y supone una pérdida para el anfitrión, que ha empezado a quedarse sin dinero en silencio. Los ancianos no quieren romper la amistad. Un regalo justo y discreto del vecino remediaría el apuro.
They say the two peoples are planning a joint feast to celebrate {neighbour}, and that the hosts have argued for a month about whose dish is to be served first. || Dicen que los dos pueblos planean una fiesta conjunta para celebrar a {neighbour}, y que los anfitriones llevan un mes discutiendo qué plato se sirve primero. || The quarrel is a symptom of a deeper rivalry between two cooks who were once partners. A word of reconciliation would save both the feast and the partnership. The dispute started over a small debt. || La riña es síntoma de una rivalidad más profunda entre dos cocineros que fueron socios. Una palabra de reconciliación salvaría la fiesta y la sociedad. La disputa empezó por una deuda pequeña.
An old man says he has the right to cross the border into {neighbour} without being asked a question, and shows a ribbon as proof. || Un anciano dice que tiene derecho a cruzar la frontera hacia {neighbour} sin que le hagan una pregunta, y enseña una cinta como prueba. || The ribbon was given by a ruler long dead to his grandfather, and nobody has dared to refuse it since. It is worth much to a smuggler. The old man is honest and unaware. A cheat could borrow it. || La cinta se la dio un gobernante muerto hace mucho a su abuelo, y nadie se ha atrevido a rechazarla desde entonces. Vale mucho para un contrabandista. El anciano es honrado y no lo sabe. Un tramposo podría tomarla prestada.

== world_tension_signs
The shutters facing {neighbour} are all kept closed these days, and when asked, people say it is the wind. || Los postigos que dan a {neighbour} se mantienen cerrados estos días, y cuando se les pregunta, la gente dice que es el viento. || A rumour of an attack has gone round, started by a nervous old man. People believe it but do not want to say so. No attack is planned, but a panic could be useful to a trader who sells bolts and bars. || Ha corrido un rumor de ataque, que empezó un viejo nervioso. La gente lo cree pero no quiere decirlo. No hay ningún ataque previsto, pero un pánico podría ser útil a un tratante que vende cerrojos y trancas.
A couple of lads came back from {neighbour} with black eyes and a good story, and now the lads of the place have begun to make plans. || Un par de mozos volvieron de {neighbour} con los ojos morados y una buena historia, y ahora los mozos del lugar han empezado a hacer planes. || It was a fight over a girl and nothing more, but it is turning into a feud. The two mothers could end it with one conversation. A cooler head must separate them before someone is hurt. || Fue una pelea por una chica y nada más, pero se convierte en enemistad. Las dos madres podrían acabarla con una conversación. Una cabeza fría debe separarlos antes de que alguien salga herido.
There is talk that the border stones towards {neighbour} have been moved in the night, and that some of the plots are now on the wrong side. || Se habla de que los mojones de la frontera con {neighbour} se han movido de noche, y que algunas parcelas están ahora del lado equivocado. || A surveyor was bribed to move them a few paces, for a landowner who wishes to seize a good spring. The surveyor feels guilty. The old marks are still found in a record. Restore them, or sell the spring. || Un agrimensor fue sobornado para moverlos unos pasos, para un terrateniente que desea quedarse con un buen manantial. El agrimensor se siente culpable. Las marcas antiguas siguen en un registro. Cabe restaurarlas, o vender el manantial.
Merchants say that the letters from {neighbour} have been getting shorter and colder, and one has stopped writing altogether. || Los mercaderes dicen que las cartas de {neighbour} son cada vez más cortas y frías, y uno ha dejado de escribir del todo. || The writer's ruler has forbidden correspondence, and the merchant is secretly writing under a different name. He is loyal and afraid. A courier who would carry the notes by a hidden route could help him. || El gobernante del autor ha prohibido la correspondencia, y el mercader escribe en secreto con otro nombre. Es leal y tiene miedo. Un correo que llevase las notas por una ruta oculta podría ayudarlo.
A fortune-teller said she saw a cold wind blowing from {neighbour}, and by morning people were bringing her gifts to say more. || Una adivina dijo que veía soplar un viento frío desde {neighbour}, y por la mañana la gente le traía regalos para que dijera más. || She is an observant woman who has noticed the tension and guessed at the rest. She is only guessing, and what she says may be taken as a fact. A word to her about being careful would help. She can be asked to take it back. || Es una mujer observadora que ha notado la tensión y adivinado el resto. Solo adivina, y lo que dice podría tomarse por un hecho. Una palabra sobre ser cuidadosa le vendría bien. Se le puede pedir que se desdiga.

== world_conflict_signs
The nights have been loud with horns from the direction of {neighbour}, and the dogs refuse to go outside. || Las noches resuenan con cuernos desde la dirección de {neighbour}, y los perros se niegan a salir. || A hunting party of the neighbour's nobility is chasing a rare beast across the border, and has no idea that it is disturbing the peace. The party is armed and reckless. Warn its leader, or exploit the confusion. || Una partida de caza de la nobleza vecina persigue una bestia rara al otro lado de la frontera, y no tiene idea de que perturba la paz. La partida va armada y es temeraria. Cabe avisar a su jefe, o aprovechar la confusión.
Smoke has been seen on the horizon towards {neighbour} three days running, and the elders keep telling people not to worry. || Se ha visto humo en el horizonte hacia {neighbour} tres días seguidos, y los ancianos siguen diciendo a la gente que no se preocupe. || It is a burning of dry brush by herders clearing pasture, and nothing more. The elders are nervous because they do not know and are pretending to. A rider sent to look would calm everyone. || Es una quema de matorral seco de unos pastores que despejan pasto, y nada más. Los ancianos están nerviosos porque no lo saben y fingen saberlo. Un jinete enviado a mirar tranquilizaría a todos.
They say the road to {neighbour} has been closed by a fallen tree, and that the tree was not felled by weather. || Dicen que el camino hacia {neighbour} está cortado por un árbol caído, y que no lo derribó el tiempo. || A group of locals has felled it to delay raiders, believing an attack is coming. They are scared and have a plan to build more barriers. Nobody has told the elders, and a quarrel is brewing. || Un grupo de locales lo ha derribado para retrasar a los asaltantes, creyendo que se acerca un ataque. Tienen miedo y planean levantar más barreras. Nadie se lo ha dicho a los ancianos, y se prepara una disputa.
A woman arrived from {neighbour} with a baby and no luggage, and the neighbours have begun to bring her what they can spare. || Una mujer llegó de {neighbour} con un bebé y sin equipaje, y los vecinos han empezado a traerle lo que pueden darle. || She is hiding from her husband, a hard man in the fighting, and has no news of him. She is brave. A fair person who would help her find work and a roof could do much for her. Her husband might follow. || Se esconde de su marido, un hombre duro en los combates, y no tiene noticias de él. Es valiente. Una persona justa que la ayude a hallar trabajo y techo haría mucho por ella. Su marido podría seguirla.
It is whispered that a bell has been hidden in the well so that it will not be taken for the metal, because the bells of {neighbour} were taken last month. || Se susurra que una campana se ha escondido en el pozo para que no se la lleven por el metal, porque las campanas de {neighbour} se las llevaron el mes pasado. || The bell is real and so is the fear. A local smith has offered to melt it down for a cut. The hiding place is known to too many. Move it, or sell the smith a better plan. || La campana es real y también el miedo. Un herrero del lugar se ha ofrecido a fundirla a cambio de una parte. El escondite lo conocen demasiados. Cabe trasladarla, o venderle al herrero un plan mejor.
"""


def extend(templates: tuple[HookTemplate, ...]) -> tuple[HookTemplate, ...]:
    growth = Growth(TEXT)
    grown = growth.grow(templates)
    every_type = kinds(*SettlementType)

    def new(key: str, relation_hook: str) -> HookTemplate:
        return growth.new(
            key,
            every_type,
            sources=("world",),
            check=_check(relation_hook),
            slots=_slots(relation_hook),
        )

    made = (
        new("world_friendship_pact", "friendship"),
        new("world_tension_signs", "tension"),
        new("world_conflict_signs", "conflict"),
    )
    growth.finish()
    return grown + made


# More variants of these templates, and new templates (appended, never edited)
DIPLOMACY = extend(DIPLOMACY)
