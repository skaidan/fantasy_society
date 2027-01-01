"""Hooks drawn from the people of the settlement: crime, law, wealth, attitude, visitors, rulers.

A hook that mentions the watch, a guard or a commander is tied to a ``law_enforcement`` or
``leadership`` label that guarantees one; the others speak only of what people do.
"""

from ..models import SettlementType as T
from .growth import Growth
from .templates import CIVIL, HookTemplate, hook, kinds, say, when

PEOPLE: tuple[HookTemplate, ...] = (
    # -- crime ---------------------------------------------------------------------------------
    hook(
        "crime_high",
        CIVIL,
        say(
            'Everyone pays a "door fee" to a man whose face nobody has seen, and those who '
            "refuse find their locks stuffed with wax.",
            "Todos pagan una «cuota de puerta» a un hombre al que nadie ha visto la cara, y "
            "a quien se niega le aparecen las cerraduras rellenas de cera.",
            'The "man" is a ruined clerk who owes a far worse creditor and has three weeks to '
            "pay. His hired lads are nervous and sloppy. Break the ring and the real creditor "
            "sends hard men to collect; spare the clerk and he will hand over his ledger, which "
            "names everyone else who owes.",
            "El «hombre» es un escribiente arruinado que debe dinero a un acreedor mucho peor "
            "y tiene tres semanas para pagar. Sus chicos, contratados a toda prisa, están "
            "nerviosos y son descuidados. Si se rompe la banda, el verdadero acreedor enviará "
            "a gente dura a cobrar; si se perdona al escribiente, entregará su libro, que "
            "nombra a todos los demás deudores.",
        ),
        say(
            "Things stolen here keep turning up in the homes of honest people, and the honest "
            "people keep getting the blame.",
            "Lo que se roba aquí aparece una y otra vez en casa de gente honrada, y la gente "
            "honrada carga con la culpa.",
            "A fence hides stolen goods in the homes of those who cannot afford a defence, then "
            '"helps" them for a fee. One of the accused, a decent craftsman, is days from '
            "punishment. Prove how the goods got there and the fence turns on the witnesses; "
            "say nothing and an innocent pays.",
            "Un perista esconde lo robado en casa de quienes no pueden costearse una defensa, y "
            "luego les «ayuda» a cambio de dinero. Uno de los acusados, un artesano decente, "
            "está a pocos días de su castigo. Si se demuestra cómo llegó allí lo robado, el "
            "perista irá a por los testigos; si se calla, pagará un inocente.",
        ),
        say(
            "A pickpocket with a missing finger has lightened half the visitors this month, and "
            "nobody can say where she goes afterwards.",
            "Una ladrona de bolsillos con un dedo menos ha aligerado a media docena de "
            "visitantes este mes, y nadie sabe adónde va después.",
            "She is a runaway apprentice who steals only to buy back her younger brother's "
            "indenture from a cruel master. She will return everything if that debt is "
            "cancelled. The master has heard of her and is paying someone to catch her, and "
            "he will not ask first.",
            "Es una aprendiza fugada que roba solo para rescatar el contrato de su hermano "
            "pequeño, en manos de un maestro cruel. Lo devolvería todo a cambio de que se "
            "cancele esa deuda. El maestro ha oído hablar de ella y paga a alguien para "
            "atraparla, sin hacer preguntas.",
        ),
        when=(
            when("crime_rate", labels=("High", "Very High", "Constant crime", "Habitual crime")),
        ),
    ),
    hook(
        "crime_low",
        CIVIL,
        say(
            "Nobody here has bolted a door in years, and the few thieves who tried returned "
            "what they took the next morning, pale as milk.",
            "Aquí hace años que nadie echa el cerrojo, y los pocos ladrones que lo intentaron "
            "devolvieron lo robado a la mañana siguiente, blancos como la leche.",
            "The peace is bought: households quietly feed a band of retired fighters who "
            "punish thieves out of sight and without a trial. This season the band wants more "
            "than food, a say in who may settle here. Refuse and the peace may end; accept and "
            "the next newcomers find every door shut.",
            "La paz se compra: las familias mantienen en silencio a una banda de antiguos "
            "combatientes que castigan a los ladrones a escondidas y sin juicio. Esta temporada "
            "quieren algo más que comida: voz en quién puede instalarse. Si se niegan, la paz "
            "puede acabar; si aceptan, los próximos recién llegados encontrarán todas las "
            "puertas cerradas.",
        ),
        say(
            "People boast that nothing has been stolen here in living memory, and a stranger "
            "has bet a purse that he can change that.",
            "La gente presume de que aquí no se roba nada desde tiempos de los abuelos, y un "
            "forastero ha apostado una bolsa a que puede cambiarlo.",
            "The stranger is a professional thief hired by someone who wants one local document, "
            "the deed that decides who owns a large share of the land; the bet is his cover. He "
            "is charming and patient. Catching him will not name his patron, and letting him win "
            "hands the deed to a stranger.",
            "El forastero es un ladrón profesional contratado por quien quiere un documento "
            "local, la escritura que decide a quién pertenece buena parte de las tierras; la "
            "apuesta es su tapadera. Es encantador y paciente. Atraparlo no revelará quién lo "
            "paga, y dejar que gane pondrá la escritura en manos extrañas.",
        ),
        when=(when("crime_rate", labels=("Very Low", "Low", "Scarce crime", "Infrequent crime")),),
    ),
    hook(
        "fort_crime",
        kinds(T.FORTIFICATION),
        say(
            "The soldiers say the pay chest arrives lighter every month, and nobody has ever "
            "been punished for it.",
            "Los soldados dicen que el cofre de la paga llega más ligero cada mes, y que nunca "
            "han castigado a nadie por ello.",
            "A clerk and a sergeant skim the pay and sell the difference outside; the officers "
            "who should notice are paid to look away. A new recruit has counted the coins and "
            "is in danger. Report it to the commander, who may be in on it, or dig quietly "
            "before the sergeant silences the recruit.",
            "Un escribiente y un sargento se quedan con parte de la paga y venden la diferencia "
            "fuera; los oficiales que deberían notarlo cobran por mirar a otro lado. Un recluta "
            "nuevo ha contado las monedas y corre peligro. Se puede avisar a quien manda, que "
            "quizá esté metido en esto, o investigar en silencio antes de que el sargento haga "
            "callar al recluta.",
        ),
        when=(when("crime_rate", labels=("High",)),),
    ),
    # -- law -----------------------------------------------------------------------------------
    hook(
        "law_weak",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY),
        say(
            "Hardly anyone here is paid to keep the peace, so quarrels are settled by whoever "
            "has the biggest friends.",
            "Aquí casi nadie cobra por mantener la paz, así que las disputas las gana quien "
            "tiene los amigos más grandes.",
            "A retired brawler has set himself up as judge and enforcer, charging for verdicts "
            "that always favour the payer. His latest verdict stripped a stranger of her goods, "
            "and her kin arrive within the week. Overturn it by fair means, or let the kin "
            "settle it their own way.",
            "Un viejo pendenciero se ha erigido en juez y brazo ejecutor, y cobra veredictos "
            "que siempre favorecen a quien paga. El último dejó a una forastera sin sus bienes, "
            "y su familia llega en una semana. Se puede anular por las buenas, o dejar que los "
            "suyos lo arreglen a su manera.",
        ),
        say(
            "They say the few who should keep order are afraid of one family, and that the "
            "family quietly runs everything.",
            "Dicen que los pocos que deberían mantener el orden temen a una sola familia, y que "
            "esa familia lo gobierna todo sin hacer ruido.",
            "The family holds the peace because the one person who ever stood up to it is "
            "alive and locked in a back room. Free her and the family loses its hold, and "
            "its anger will fall on her rescuers; leave her and the abuses go on.",
            "La familia manda porque la única persona que se le enfrentó vive, encerrada en una "
            "habitación del fondo. Si se la libera, la familia pierde su dominio y su ira "
            "recaerá sobre los libertadores; si se la deja, los abusos continúan.",
        ),
        when=(when("law_enforcement", labels=("None", "Militia", "Sheriff", "Weak")),),
    ),
    hook(
        "law_overwhelming",
        kinds(T.TRADING_POST, T.CITY, T.CAPITAL),
        say(
            "There are so many armed patrols that they have started to arrest one another by "
            "mistake.",
            "Hay tantas patrullas armadas que han empezado a detenerse unas a otras por error.",
            "Two commands answer to different masters, and each suspects the other of "
            "sheltering a smuggler. Both want the same informant. If the quarrel goes on, a "
            "brawl will bring a harsher crackdown on everyone; someone must mediate or pick a "
            "side.",
            "Dos mandos responden ante amos distintos y cada uno sospecha que el otro protege "
            "a un contrabandista. Los dos quieren al mismo soplón. Si la disputa sigue, una "
            "reyerta traerá mano más dura para todos; alguien tiene que mediar o tomar partido.",
        ),
        say(
            "The patrols grow every month, yet nobody will say what they are looking for.",
            "Las patrullas crecen cada mes y, aun así, nadie dice qué buscan.",
            "They are hunting a runaway who can name a traitor in high places, and the runaway "
            "is sheltered by ordinary households. When the patrols search house to house, "
            "those households will be punished. Smuggle the runaway out, or hand them over and "
            "take the reward.",
            "Buscan a un fugitivo que puede nombrar a un traidor en las alturas, y lo protegen "
            "familias corrientes. Cuando las patrullas registren casa por casa, esas familias "
            "pagarán por ello. Se puede sacar al fugitivo a escondidas, o entregarlo y cobrar "
            "la recompensa.",
        ),
        when=(
            when(
                "law_enforcement",
                labels=("Overwhelming presence", "Overwhelming", "Overwhelming military presence"),
            ),
        ),
    ),
    # -- wealth --------------------------------------------------------------------------------
    hook(
        "wealth_poor",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY),
        say(
            "A widow from the poorest house paid an old debt in gold, and now she will not "
            "answer her door.",
            "Una viuda de la casa más pobre saldó una vieja deuda con oro, y ahora no abre "
            "la puerta a nadie.",
            "She was paid to keep quiet about a meeting she witnessed between a leading local "
            "and a stranger who is buying up the community's debts. The coin is spent and she "
            "is terrified. Win her trust and she can name them both; if the buyer learns that "
            "she is talking, she will not be safe.",
            "Le pagaron para que callara lo que vio en una reunión entre una figura destacada del "
            "lugar "
            "y un forastero que está comprando las deudas de la comunidad. El dinero está "
            "gastado y ella, aterrada. Si se gana su confianza, puede nombrar a los dos; si el "
            "comprador sabe que habla, no estará a salvo.",
        ),
        say(
            "Folk say the elders have drawn lots to decide who must leave, to ease the hunger.",
            "Se dice que los ancianos han echado suertes para decidir quién tiene que marcharse "
            "y aliviar el hambre.",
            "There was no lot: a loud faction rigged it to be rid of those who criticise it. "
            "Every name drawn belongs to one family that wanted to speak at the next gathering. "
            "Expose the fraud and the faction turns on whoever exposed it; look away and the "
            "place loses the last voices that speak plainly.",
            "No hubo sorteo: una facción ruidosa lo amañó para librarse de quienes la critican. "
            "Todos los nombres sacados son de una familia que quería hablar en la próxima "
            "asamblea. Si se denuncia el fraude, la facción irá contra el denunciante; si se "
            "mira a otro lado, el lugar pierde las últimas voces que hablan claro.",
        ),
        when=(when("wealth", labels=("Impoverished", "Poor", "No resources")),),
    ),
    hook(
        "wealth_rich",
        CIVIL,
        say(
            "They say there is more gold here than the place can safely hold, and thieves from "
            "far away have started asking about it.",
            "Dicen que aquí hay más oro del que el lugar puede guardar con seguridad, y unos "
            "ladrones de lejos han empezado a preguntar por él.",
            "A trusted local, the one who keeps the community's money, is selling the "
            "information to a band to pay his own debts, believing it will be a harmless theft. "
            "The band means to burn the evidence afterwards, with the keeper inside. Warn "
            "the community and lose the bait, or let the band come and catch it.",
            "Un hombre de confianza, el que guarda el dinero de la comunidad, vende la "
            "información a una banda para pagar sus deudas, convencido de que será un robo "
            "inofensivo. La banda piensa quemar las pruebas después, con el tesorero dentro. "
            "Si se avisa a la comunidad, se pierde el cebo; si se deja venir a la banda, se "
            "puede atrapar.",
        ),
        say(
            "Wealthy families here have begun dressing their servants in rags, and nobody "
            "will say why.",
            "Las familias ricas de aquí han empezado a vestir a sus criados con harapos, y "
            "nadie explica por qué.",
            "The wealth is a loan, and every family is hiding its treasures to dodge a levy "
            "from a distant authority. The assessor, an honest accountant who cannot be "
            "bribed, is on his way and hates sloppy lies. Help the families agree on a "
            "plausible story, or let the levy fall.",
            "La riqueza es prestada, y cada familia esconde sus tesoros para esquivar un "
            "impuesto de una autoridad lejana. El tasador, un contable honrado e incorruptible, "
            "va de camino y detesta las mentiras torpes. Se puede ayudar a las familias a "
            "ponerse de acuerdo en una historia creíble, o dejar que caiga el impuesto.",
        ),
        when=(
            when(
                "wealth",
                labels=("Wealthy", "Rich", "Very Wealthy", "Extremely Wealthy", "Fabulously Rich"),
            ),
        ),
    ),
    # -- attitude ------------------------------------------------------------------------------
    hook(
        "attitude_hostile",
        CIVIL,
        say(
            "Strangers are told to be gone by nightfall, and a carter who stayed a day longer "
            "found his wagon without wheels.",
            "A los forasteros se les dice que se vayan antes del anochecer, y un carretero que "
            "se quedó un día más encontró su carro sin ruedas.",
            "It is not spite: a charming swindler cheated several families last year, and "
            "they swore never again. His partner is on the way back, and the locals will "
            "punish anyone who resembles him. A visitor with the wrong face is in danger; "
            "catching the partner first would end the fear.",
            "No es maldad: un estafador encantador engañó a varias familias el año pasado, y "
            "juraron que no volvería a pasar. Su socio está de camino, y los vecinos "
            "castigarán a cualquiera que se le parezca. Un visitante con la cara equivocada "
            "corre peligro; atrapar antes al socio acabaría con el miedo.",
        ),
        say(
            "They say the last stranger who asked too many questions was thanked politely, and "
            "nobody has seen him since.",
            "Dicen que al último forastero que hizo demasiadas preguntas le dieron las gracias "
            "con mucha cortesía, y que desde entonces nadie lo ha vuelto a ver.",
            "He is alive, locked in a cellar by a family that took him for the informer of a "
            "tax collector. He is only a surveyor. Free him quietly and he will forget it; "
            "leave him and his masters will come looking with armed men.",
            "Está vivo, encerrado en un sótano por una familia que lo tomó por el soplón de un "
            "recaudador. Solo es un agrimensor. Si se lo libera en silencio, lo olvidará; si "
            "se lo deja, sus superiores vendrán a buscarlo con hombres armados.",
        ),
        when=(when("attitude", labels=("Hostile", "Unfriendly", "Cold")),),
    ),
    hook(
        "attitude_welcoming",
        CIVIL,
        say(
            "Every newcomer is fed for free the first night, and the hosts always end with the "
            "same strange question.",
            "A todo recién llegado le dan de cenar gratis la primera noche, y los anfitriones "
            "acaban siempre con la misma pregunta rara.",
            "The question is where the guest was born: a local family lost a child years ago "
            "and tests every newcomer. A fraudster has just learned of it and is rehearsing "
            "the answers. The real child may be among the visitors, or the fraud may win the "
            "family's whole fortune.",
            "La pregunta es dónde nació el huésped: una familia del lugar perdió a un niño hace "
            "años y pone a prueba a cada recién llegado. Un embaucador acaba de enterarse y "
            "ensaya las respuestas. El niño de verdad puede estar entre los visitantes, o el "
            "fraude puede quedarse con toda la fortuna de la familia.",
        ),
        say(
            "The welcome has grown so warm that people say it is a show put on for someone "
            "important.",
            "La bienvenida se ha vuelto tan calurosa que la gente dice que es una función "
            "montada para alguien importante.",
            "An inspector in disguise is passing through, and his report decides whether the "
            "place keeps its charter. One household that has cheated the charter is feeding "
            "him lies. He is stubborn and honest; help him see through them, or help the "
            "household hide the truth.",
            "Un inspector de incógnito está de paso, y su informe decide si el lugar conserva "
            "su fuero. Una casa que ha burlado el fuero le sirve mentiras. Es terco y honrado: "
            "se le puede ayudar a ver más allá, o ayudar a la casa a esconder la verdad.",
        ),
        when=(when("attitude", labels=("Very Friendly", "Open", "Welcoming", "Celebrating")),),
    ),
    hook(
        "fort_neighbours",
        kinds(T.FORTIFICATION),
        say(
            "The nearest settlements have stopped selling to the fort, and sell instead to a "
            "stranger who pays double.",
            "Los pueblos vecinos han dejado de vender al fuerte y venden a un forastero que "
            "paga el doble.",
            "The stranger is stockpiling for a force that means to besiege the fort, and has "
            "warned the neighbours to stop trading with it. Some are afraid, some are paid. "
            "Win them back, or break the stranger's stores before the siege is ready.",
            "El forastero acumula provisiones para una fuerza que piensa asediar el fuerte, y "
            "ha advertido a los vecinos de que dejen de comerciar con él. Unos tienen miedo, "
            "otros cobran. Se les puede volver a ganar, o destruir los almacenes del forastero "
            "antes de que el asedio esté listo.",
        ),
        when=(when("attitude", labels=("Hostile", "Tense")),),
    ),
    # -- visitors ------------------------------------------------------------------------------
    hook(
        "visitors_none",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA),
        say(
            "Nobody has come here in a year, and then three strangers arrived in the same week "
            "asking for the same man.",
            "Hacía un año que no venía nadie, y de pronto llegaron tres forasteros en la misma "
            "semana, todos preguntando por el mismo hombre.",
            "He is a former clerk of a feared lender who now lives quietly under another trade. "
            "The three are a debt collector, a kinswoman and a lawyer with an inheritance; one "
            "means him kindness and two mean harm, and he does not know that he is owed "
            "anything. He must be found first, and warned.",
            "Es un antiguo escribiente de un prestamista temido que ahora vive discretamente "
            "con otro oficio. Los tres son un cobrador, una pariente y un abogado con una "
            "herencia; uno le desea el bien, dos el mal, y él no sabe que le deben nada. "
            "Hay que dar con él primero, y avisarle.",
        ),
        say(
            "Some say nobody comes here because it was agreed long ago that nobody should.",
            "Algunos dicen que nadie viene porque hace mucho se acordó que nadie debía hacerlo.",
            "The first settlers swore an oath with their neighbours to hide something nearby, "
            "and the hiding is failing. A starving visitor who strayed in by accident has seen "
            "it and means to tell. The elders want him kept; he wants to leave. Decide whether "
            "the secret is worth a man's freedom.",
            "Los primeros pobladores juraron con sus vecinos ocultar algo cercano, y el secreto "
            "se resquebraja. Un visitante famélico que llegó por casualidad lo ha visto y "
            "quiere contarlo. Los ancianos quieren retenerlo; él quiere irse. Hay que decidir "
            "si el secreto vale la libertad de un hombre.",
        ),
        when=(when("visitor_flow", labels=("Very Low", "Desert")),),
    ),
    hook(
        "visitors_extreme",
        kinds(T.TRADING_POST, T.CITY, T.CAPITAL),
        say(
            "With so many strangers coming through, they say one of them sleeps in three places "
            "at once under three names.",
            "Con tanto forastero de paso, dicen que uno de ellos duerme en tres sitios a la vez "
            "bajo tres nombres.",
            "A spy sells the same information to rival buyers and hides from each under a "
            "different name. His luggage holds a coded ledger of everyone who has arrived. "
            "Take the ledger and you hold names worth a fortune; hand him in and his buyers "
            "will each want to be the first to silence him.",
            "Un espía vende la misma información a compradores rivales y se esconde de cada uno "
            "bajo un nombre distinto. En su equipaje lleva un libro cifrado con todos los que "
            "han llegado. Quien se quede con el libro tendrá nombres que valen una fortuna; si "
            "se entrega al espía, cada comprador querrá ser el primero en hacerlo callar.",
        ),
        say(
            "So many people pass through that someone is now selling good places in the crowd, "
            "and they say he is getting rich.",
            "Pasa tanta gente que alguien vende ya los mejores sitios entre el gentío, y dicen "
            "que se está forrando.",
            "What he really sells is silence: he knows which travellers carry a sickness and "
            "hides them to avoid a quarantine that would ruin trade. One sick traveller is "
            "already in the crowd. Find the carrier before it spreads, or the quarantine "
            "will come too late.",
            "Lo que vende en realidad es silencio: sabe qué viajeros traen una enfermedad y los "
            "esconde para evitar una cuarentena que arruinaría el comercio. Ya hay un viajero "
            "enfermo entre la multitud. Hay que encontrar al portador antes de que contagie, o "
            "la cuarentena llegará tarde.",
        ),
        when=(when("visitor_flow", labels=("Masses", "Very High", "Extreme")),),
    ),
    hook(
        "fort_closed",
        kinds(T.FORTIFICATION),
        say(
            "No visitor has been let in for a year, yet a sealed wagon went in last week that "
            "nobody saw leave.",
            "Hace un año que no dejan entrar a ningún visitante, y sin embargo la semana "
            "pasada entró un carro precintado que nadie vio salir.",
            "The wagon brought a prisoner of rank, held under another name until a trial. A "
            "faction means to free him before then, and the garrison has not been told who "
            "he is. Guard him, help the rescuers, or find out whose orders put him there.",
            "El carro trajo a un preso de alto rango, retenido con otro nombre hasta el juicio. "
            "Una facción pretende liberarlo antes, y a la guarnición no le han dicho quién es. "
            "Cabe custodiar al preso, ayudar a los rescatadores o averiguar quién ordenó traerlo.",
        ),
        when=(when("visitor_flow", labels=("Very Low",)),),
    ),
    # -- leadership ----------------------------------------------------------------------------
    hook(
        "leader_none",
        kinds(T.VILLAGE, T.TRADING_POST),
        say(
            "Nobody is in charge here, yet whenever a decision is needed the same quiet person "
            "happens to be in the room.",
            "Aquí no manda nadie, pero cada vez que hay que decidir algo siempre está en la "
            "sala la misma persona discreta.",
            "The quiet one is a retired official of a distant court who steers the community "
            "without a title, as penance for an unjust decree signed long ago. Enemies are on "
            "the trail. Protect the secret, or let the community learn it and lose its trust "
            "in the quiet one.",
            "Esa persona es un antiguo cargo de una corte lejana que guía a la comunidad sin "
            "título, como penitencia por un decreto injusto firmado hace mucho. Sus enemigos le "
            "siguen la pista. Se puede proteger el secreto, o dejar que la comunidad lo "
            "descubra y pierda la confianza en esa persona.",
        ),
        when=(
            when(
                "leadership",
                labels=("No formal leader", "No leader", "Anarcho-syndicalist commune"),
            ),
        ),
    ),
    hook(
        "leader_family",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY),
        say(
            "The ruling family's youngest has refused to inherit, and was seen packing at dawn.",
            "Quien debía heredar en la familia que gobierna se niega a hacerlo, y se le vio "
            "hacer el equipaje al amanecer.",
            "The heir found that the family's claim rests on a forged charter and wants to flee "
            "before it is exposed. The elders know and will do anything to keep the heir; a "
            "rival house holds the genuine charter. Help the heir leave, persuade them to "
            "reveal it, or sell the genuine charter.",
            "Quien debía heredar descubrió que el derecho de su familia se apoya en una carta "
            "falsa y quiere huir antes de que salga a la luz. Los mayores lo saben y harán "
            "cualquier cosa por retener a esa persona; una casa rival guarda la carta "
            "auténtica. Cabe ayudar al heredero a marcharse, convencerle de que lo cuente todo "
            "o vender la carta auténtica.",
        ),
        when=(
            when(
                "leadership",
                labels=("Hereditary elder", "Hereditary ruler", "Local lord/lady", "Monarchy"),
            ),
        ),
    ),
    hook(
        "leader_elected",
        CIVIL,
        say(
            "The vote is a month away, and two rivals have already been seen sharing a table "
            "after dark.",
            "Falta un mes para la votación, y a los dos rivales ya los han visto compartir "
            "mesa de noche.",
            "The candidates have agreed to split the term between them without telling anyone, "
            "which is against the rules. A third candidate has found out and is blackmailing "
            "both. Back the third and the vote becomes honest, but one of the two has hidden "
            "real wrongs, and so has the third.",
            "Los candidatos han pactado repartirse el mandato sin decírselo a nadie, algo "
            "contrario a las normas. Un tercero lo ha descubierto y chantajea a ambos. Si se "
            "apoya al tercero, la votación será limpia, pero uno de los dos ha ocultado "
            "agravios reales, y el tercero también.",
        ),
        when=(
            when(
                "leadership",
                labels=("Elected leader", "Republic", "Democracy", "Representative Democracy"),
            ),
        ),
    ),
    hook(
        "leader_council",
        CIVIL,
        say(
            "The ruling council has not met in full since one seat fell vacant, and the others "
            "say it is only an illness.",
            "El consejo que gobierna no se reúne al completo desde que quedó vacío un asiento, "
            "y los demás dicen que es solo una enfermedad.",
            "The member is dead, killed in an accident the others hide because her vote held "
            "the balance on a dispute; they vote in her name. If it comes out, every decision "
            "of the past month can be challenged. One clerk knows and has doubts. Bury the "
            "truth, confess it, or use it.",
            "La consejera ha muerto en un accidente que los demás ocultan porque su voto "
            "inclinaba la balanza en una disputa; votan en su nombre. Si se sabe, se podrá "
            "impugnar cada decisión del último mes. Un escribiente lo sabe y duda. Se puede "
            "enterrar la verdad, confesarla o aprovecharla.",
        ),
        when=(
            when(
                "leadership",
                labels=(
                    "Council of elders",
                    "Local council",
                    "Council",
                    "Oligarchy",
                    "Council of Houses",
                ),
            ),
        ),
    ),
    hook(
        "leader_underworld",
        kinds(T.TRADING_POST),
        say(
            "The people who collect the tolls carry no badge, and the people who pay them do "
            "not seem to mind.",
            "Quienes cobran los peajes no llevan ninguna insignia, y a quienes pagan no parece "
            "importarles.",
            "The outfit is nearly bankrupt after a lost cargo, and the backer who put up the "
            "money, a distant and powerful merchant, has sent investigators. They need a patsy and will pay a "
            "stranger well to take the blame. Accept their coin, or give them to the "
            "investigators for a reward.",
            "La banda está casi en la ruina tras perder un cargamento, y quien puso el dinero, un "
            "mercader lejano y poderoso, ha enviado investigadores. Buscan un chivo expiatorio "
            "y pagarán bien a un forastero que cargue con la culpa. Se puede aceptar su dinero, "
            "o denunciarlos ante los investigadores por una recompensa.",
        ),
        when=(when("leadership", labels=("Criminal/Underworld",)),),
    ),
    hook(
        "leader_crown",
        kinds(T.CAPITAL),
        say(
            "Nobody has seen the ruler in public for a season, and this year's coins all "
            "carry a different profile.",
            "Hace una estación que nadie ve en público a quien gobierna, y las monedas de este "
            "año llevan todas otro perfil.",
            "The ruler is gravely ill and the court hides it while two factions argue over a "
            "regency; the new profile is a trial run. The chamberlain is losing control. "
            "Whoever announces the illness first claims the right to name the regent: choose a "
            "side, press for the truth, or leave before the storm.",
            "Quien gobierna está gravemente enfermo y la corte lo oculta mientras dos facciones "
            "discuten una regencia; el nuevo perfil es una prueba. El chambelán pierde el "
            "control. Quien anuncie primero la enfermedad reclamará el derecho de nombrar a la "
            "regencia: se puede tomar partido, exigir la verdad o marcharse antes de la tormenta.",
        ),
        when=(
            when("leadership", labels=("Absolute Monarchy", "Constitutional Monarchy", "Empire")),
        ),
    ),
    hook(
        "fort_command",
        kinds(T.FORTIFICATION),
        say(
            "The soldiers say the commander writes a report every night and burns it every "
            "morning.",
            "Los soldados dicen que quien manda escribe un informe cada noche y lo quema cada "
            "mañana.",
            "The commander found that the supply road is used by smugglers with senior backing; "
            "every draft names names, and every draft is too dangerous to send. A messenger "
            "carrying the final report would be hunted. Carry it out safely, or persuade the "
            "commander to burn it for good and let the smuggling go on.",
            "Quien manda descubrió que unos contrabandistas con respaldo de altos cargos usan "
            "el camino de suministros; cada borrador da nombres, y cada borrador es demasiado "
            "peligroso para enviarlo. A quien lleve el informe definitivo lo perseguirán. Cabe "
            "sacarlo a salvo, o convencer a quien manda de quemarlo para siempre y dejar "
            "que el contrabando siga.",
        ),
        when=(when("leadership", labels=("Military Commander", "Royal Officer")),),
    ),
    hook(
        "fort_mercenary",
        kinds(T.FORTIFICATION),
        say(
            "The company has not been paid for months, and a stranger has been talking to the "
            "sergeants after the watch changes.",
            "A la compañía le deben varios meses de paga, y un forastero habla con los sargentos "
            "cuando cambia la guardia.",
            "The stranger is the agent of a rival employer and offers triple pay for the fort "
            "and its keys. The captain knows and is deciding. The loyal sergeants will fight "
            "for the captain if the company is paid, and not otherwise. Find the money, or choose who gets the "
            "fort.",
            "El forastero es agente de un empleador rival y ofrece triple paga por el fuerte y "
            "sus llaves. Quien manda la compañía lo sabe y está decidiendo. Los sargentos leales "
            "lucharán por esa persona si la compañía cobra, y no de otro modo. Hay que encontrar el dinero, o elegir quién "
            "se queda con el fuerte.",
        ),
        when=(when("leadership", labels=("Mercenary Captain",)),),
    ),
    hook(
        "fort_remote",
        kinds(T.FORTIFICATION),
        say(
            "The fort answers to nobody close by, and the soldiers have begun to wonder who "
            "will pay them next year.",
            "El fuerte no responde ante nadie cercano, y los soldados empiezan a preguntarse "
            "quién les pagará el año que viene.",
            "Whoever commands has stopped sending the report that justifies the fort's funding, "
            "and has been forging its numbers to claim a larger garrison. An inspector is "
            "expected. Fill the ranks with hired men to deceive him, or reveal the swindle to "
            "him.",
            "Quien manda ha dejado de enviar el informe que justifica la financiación del "
            "fuerte y falsea las cifras para aparentar una guarnición mayor. Se espera a un "
            "inspector. Cabe llenar las filas con hombres contratados para engañarlo, o "
            "revelarle la estafa.",
        ),
        when=(when("leadership", labels=("Local Noble", "Elder/Leader", "Council", "Autonomous")),),
    ),
)


# The rumours about the people: more variants and new templates.
#
# Every line of ``TEXT`` is one variant, rumour and truth in English and in Spanish (see
# ``hooks.growth``). A rumour that names the watch, a guard or a soldier belongs to a template
# whose condition guarantees one (a ``law_enforcement`` label, or a fortification), as in
# ``hooks.people``.

TEXT = """
== crime_high
The locks of the better houses are changed every week, and the locksmith has not had to pay for his own supper in a month. || Las cerraduras de las mejores casas se cambian cada semana, y el cerrajero lleva un mes sin pagar su propia cena. || The locksmith is the thief: he keeps a copy of every key he fits and sells the knowledge to burglars, then profits again from the new locks. He is careful and well liked. A single customer who changes locks at random has begun to notice patterns. || El cerrajero es el ladrón: guarda copia de cada llave que fabrica y vende ese saber a los ladrones, y luego saca provecho de las cerraduras nuevas. Es cuidadoso y cae bien. Un cliente que cambia de cerrojo al azar ha empezado a notar un patrón.
They say a child gang has been working the lanes for a season, and the clever ones have their own seal. || Dicen que una pandilla de críos opera en las callejas desde hace una temporada, y los más listos tienen su propio sello. || The children are taught and fed by a former burglar who is too old to climb and shares the proceeds fairly. They steal only from the unkind. The ringleader is a girl of twelve with remarkable judgement. Someone could offer her better work before a cruel recruiter finds her. || A los niños los enseña y alimenta un antiguo ladrón demasiado viejo para trepar, que reparte el botín con justicia. Solo roban a los desabridos. La cabecilla es una niña de doce años con un criterio notable. Alguien podría ofrecerle mejor trabajo antes de que la encuentre un reclutador cruel.
Honest traders are leaving after their stock was spoiled in the night, and the only ones prospering are those who pay a "friend" for protection. || Los comerciantes honrados se van tras estropearles la mercancía de noche, y solo prosperan los que pagan a un «amigo» por protección. || The "friend" is the same person who spoils the stock, a smooth operator who rents rooms by day and breaks windows by night. He is clever but greedy, and has been skimming from his own employers. They would be happy to see him fall. || El «amigo» es quien estropea la mercancía, un hombre de modales suaves que alquila habitaciones de día y rompe ventanas de noche. Es listo pero codicioso, y ha estado robando a sus propios patronos. Les encantaría verlo caer.

== crime_low
They say you could leave a purse of silver on the corner for a week and it would still be there, because everyone is watching it. || Dicen que podrías dejar una bolsa de plata en la esquina durante una semana y seguiría allí, porque todos la vigilan. || The purse has been there four days and is watched by a clever pair who want to catch the one local who cannot resist. The bait is working: the weakness of the local is gambling, and he is not a thief by nature. A kind word may prevent a bad end. || La bolsa lleva cuatro días allí y la vigila una pareja lista que quiere atrapar al único vecino que no puede resistirse. El cebo funciona: la debilidad del vecino es el juego, y no es ladrón por naturaleza. Una palabra amable puede evitar un mal final.
Petty theft is so rare that the people say a missing hen is a matter for the whole assembly. || El robo menor es tan raro que la gente dice que una gallina perdida es asunto de toda la asamblea. || The hen was stolen by a neighbour's child who wanted to see the eggs, and the assembly's solemnity will frighten her. A wise mediator could turn the matter into a lesson. The real concern is a letter from a stranger that the assembly has not discussed. || La gallina se la llevó la hija de un vecino que quería ver los huevos, y la solemnidad de la asamblea la asustará. Un mediador sensato podría convertir el asunto en una lección. La verdadera preocupación es una carta de un forastero que la asamblea no ha tratado.
Nobody ever locks a door here, and last week someone found a gift on a bed that was not there before. || Aquí nadie cierra nunca una puerta, y la semana pasada alguien encontró en su cama un regalo que antes no estaba. || The gift is a signal: a travelling band of thieves marks the houses it will not rob because the owners are kind to strangers, and leaves a token. The band's leader is grateful and plans to return a favour. The honest folk could use a friend with such skills. || El regalo es una señal: una banda errante de ladrones marca las casas que no robará porque sus dueños son amables con los forasteros, y deja una prenda. El jefe de la banda está agradecido y planea devolver el favor. La gente honrada podría aprovechar un amigo con tales habilidades.

== fort_crime
Soldiers say the dice are loaded at the barrack table, and the men who complain are posted to the worst duties. || Los soldados dicen que los dados están cargados en la mesa de la sala común, y a quienes se quejan los destinan a las peores guardias. || A quartermaster's clerk runs the game and shares the winnings with an officer who sees to it that complainers are moved. The losses are growing and several soldiers are in debt to the clerk. One of the debtors is desperate enough to steal. || Un escribiente del intendente lleva el juego y reparte las ganancias con un oficial que se ocupa de trasladar a los quejosos. Las pérdidas crecen y varios soldados deben dinero al escribiente. Uno de los deudores está tan desesperado que podría robar.
Several of the fort's stores have gone missing, and the sergeants hold a different man responsible every week. || Han desaparecido varias existencias del fuerte, y los sargentos hacen responsable a un hombre distinto cada semana. || The thief is the sergeant who calls the roll, using the confusion to sell the stores to a trader outside. He has begun to fear that the new recruit who keeps the ledger will notice. He will blame someone vulnerable if cornered. || El ladrón es el sargento que pasa lista, y aprovecha la confusión para vender los suministros a un comerciante de fuera. Ha empezado a temer que el recluta nuevo que lleva el registro se dé cuenta. Culpará a alguien vulnerable si lo arrinconan.
It is said that the post's pay is stolen on the road, and that the bandits know the day it arrives to the hour. || Se dice que roban la paga del puesto en el camino, y que los bandidos conocen el día de llegada hasta la hora. || A messenger carrying the dates is selling them to the bandits, because his family is in debt. He is wretched about it. If caught he will name the bandit leader, who is a former soldier of the post and knows its habits well. || Un mensajero que lleva las fechas se las vende a los bandidos, porque su familia está endeudada. Se siente miserable. Si lo atrapan, dará el nombre del jefe de los bandidos, un antiguo soldado del puesto que conoce bien sus costumbres.

== law_weak
Disputes are settled by whoever speaks loudest, and three families have already moved to be safe from the loudest. || Las disputas las zanja quien grita más fuerte, y tres familias ya se han mudado para estar a salvo del que más grita. || The loudest is a bully with a few friends, not a tyrant, and he is afraid of being laughed at. A single steady voice at a public hearing could break him. He is hiding a failing business and a debt. || El que más grita es un matón con pocos amigos, no un tirano, y teme que se rían de él. Una sola voz firme en una audiencia pública podría quebrarlo. Esconde un negocio en quiebra y una deuda.
They say a thief was caught last month and nobody could decide who should punish him, so he is still living with the family he robbed. || Dicen que el mes pasado atraparon a un ladrón y nadie supo decidir quién debía castigarlo, así que sigue viviendo con la familia a la que robó. || The thief is a boy of fifteen who was left no other choice, and the family has quietly adopted him, to the dismay of those who want a harsher justice. A relative demands a ruling. If the boy is cast out he will fall into worse company. || El ladrón es un chico de quince años al que no dejaron otra salida, y la familia lo ha adoptado en silencio, para disgusto de quienes quieren una justicia más dura. Un pariente exige una resolución. Si echan al chico, caerá en peores compañías.
A trader was cheated of a full wagon, and the man who did it is still strolling about, because nobody is sure that anyone has the right to stop him. || A un mercader lo estafaron con un carro entero, y quien lo hizo sigue paseando por ahí, porque nadie está seguro de tener derecho a detenerlo. || The cheat is a travelling lawyer, and his contract is legal on its face, drawn up in the trader's own hand while drunk. Any ruling would need a strong precedent. A reputable local lawyer could find a flaw, and would earn a good fee. || El estafador es un abogado ambulante, y su contrato es legal a primera vista, redactado de puño y letra del mercader estando ebrio. Cualquier resolución necesitaría un precedente sólido. Un abogado local de buena fama podría hallar un defecto, y cobraría buenos honorarios.

== law_overwhelming
A curfew bell rings every night, and the citizens say it is not for them but for someone out in the dark who has never stopped. || Cada noche suena una campana de queda, y los vecinos dicen que no es para ellos sino para alguien que anda en la oscuridad y nunca para. || The bell is a signal to patrols to check a certain street, where a woman hides a fugitive in her cellar. She is a widow who owes the fugitive a life debt. The patrols are close. She will accept help moving him if it is quick and quiet. || La campana avisa a las patrullas para que revisen cierta calle, donde una mujer esconde a un fugitivo en su sótano. Es una viuda que le debe la vida al fugitivo. Las patrullas están cerca. Aceptará ayuda para trasladarlo si es rápida y discreta.
They say anyone out after dark is stopped three times before they reach home, and the tired ones have started to sleep in the street out of spite. || Dicen que a quien anda de noche lo paran tres veces antes de llegar a casa, y los más cansados han empezado a dormir en la calle por despecho. || The stops are meant to find a courier who carries forged passes, and he has avoided them by dressing as a drunk. He has a partner among the stoppers, who warns him. Whoever finds the partner can end the hunt. || Los controles buscan a un correo que lleva salvoconductos falsos, y él los ha esquivado vistiéndose de borracho. Tiene un cómplice entre quienes paran a la gente, que lo avisa. Quien descubra al cómplice puede poner fin a la caza.
Someone is slipping coded notes under the doors of the officers, and the officers are growing suspicious of each other. || Alguien desliza notas cifradas bajo las puertas de los oficiales, y los oficiales desconfían unos de otros. || The notes are written by a clerk who dislikes the arrangements and wants the guard divided. They contain only small truths, but combined they paint a picture of an officer who takes bribes. That officer is real, and clever enough to turn the matter on the clerk. || Las notas las escribe un escribiente que desaprueba la organización y quiere dividir a la guardia. Contienen solo pequeñas verdades, pero juntas retratan a un oficial que acepta sobornos. Ese oficial existe, y es lo bastante listo para volver el asunto contra el escribiente.

== wealth_poor
The poorest families have begun to receive bread from a door that is never opened, and the baker says he did not bake it. || Las familias más pobres han empezado a recibir pan por una puerta que nunca se abre, y el panadero dice que él no lo hizo. || A neighbour with a bad conscience bakes at night and leaves it, and he hides it because his wealth came from a dishonest deal that ruined several of the people he feeds. He is working off his guilt in secret. Exposure would end the gifts. || Un vecino con mala conciencia hornea de noche y lo deja, y lo oculta porque su riqueza viene de un trato deshonesto que arruinó a varias de las personas a las que da de comer. Salda su culpa en secreto. Si lo descubren, acabarán los regalos.
People say a rich stranger has been buying rags and scraps for good coin, and the poor are glad of the custom. || La gente dice que un forastero rico compra trapos y retales a buen precio, y los pobres agradecen el negocio. || The scraps are the raw stuff for a paper mill that the stranger is setting up secretly, and the first thing he will do when it prospers is claim the stream, ruining the families who wash cloth there. A word to the families in time would let them bargain. || Los retales son la materia prima de un molino de papel que el forastero monta en secreto, y lo primero que hará cuando prospere será reclamar el arroyo, arruinando a las familias que lavan allí la ropa. Una palabra a tiempo permitiría a las familias negociar.
They say a long-lost uncle has returned with a fortune and means to give it to the poorest house, and half the place is claiming kinship. || Dicen que un tío perdido hace tiempo ha vuelto con una fortuna y quiere dársela a la casa más pobre, y medio lugar proclama parentesco. || The uncle is real but his fortune is small, and he came to test the kindness of his family before revealing it. He has already seen the worst of it. The truly poor house is the one that did not claim anything, and he has not found it yet. || El tío existe pero su fortuna es pequeña, y vino a poner a prueba la bondad de su familia antes de revelarla. Ya ha visto lo peor. La casa verdaderamente pobre es la que no reclamó nada, y todavía no la ha encontrado.

== wealth_rich
They say one of the great houses is selling its silver spoon by spoon, and it has not told its guests. || Dicen que una de las grandes casas vende su plata cuchara a cuchara, y no se lo ha dicho a sus invitados. || The family is deeper in debt than anyone suspects, and is posing as rich to land a profitable marriage for their daughter. The suitor's family has begun to ask questions. The daughter knows and is willing to ruin the scheme if somebody helps her. || La familia está más endeudada de lo que nadie sospecha, y aparenta riqueza para casar con provecho a su hija. La familia del pretendiente ha empezado a hacer preguntas. La hija lo sabe y está dispuesta a echar a perder el plan si alguien la ayuda.
A banquet was held for two hundred and the leftovers were thrown to the dogs, and a hungry girl who took a loaf was chased through the streets. || Se dio un banquete para doscientos y las sobras se echaron a los perros, y a una niña hambrienta que cogió una hogaza la persiguieron por las calles. || The girl is a runaway from a distant household of the same family, and she has been hiding in the kitchens. The family she belongs to treats servants harshly. The host of the banquet recognised her and is considering whether to give her up. || La niña es una fugada de una casa lejana de la misma familia, y se ha escondido en las cocinas. La familia a la que pertenece trata duramente a los criados. El anfitrión del banquete la reconoció y duda si entregarla.
Everyone says the richest family has stopped going out, and the servants say they sit in the dark and count. || Todos dicen que la familia más rica ha dejado de salir, y los criados cuentan que se sientan a oscuras a contar. || They count not money but their own number: a sickness has taken three members and they fear that the rest are marked. The disease is real but not contagious, only hereditary. The family fears being shunned. A sympathetic physician could help them. || No cuentan dinero sino a los suyos: una enfermedad se ha llevado a tres miembros y temen que los demás estén señalados. La enfermedad es real pero no contagiosa, solo hereditaria. La familia teme ser evitada. Un médico comprensivo podría ayudarlos.

== attitude_hostile
They say strangers who give a false name are welcomed back after three days, and those who give a true one never are. || Dicen que a los forasteros que dan un nombre falso se les recibe de nuevo a los tres días, y a quienes dan el verdadero nunca. || The locals once hosted a man who used his real name and cheated them blind, and they have decided that honest names are a trap. It is a poor logic but a deep one. A newcomer who gives a false name is likely to be taken in by the wrong people. || Los vecinos acogieron una vez a un hombre que usaba su nombre real y los estafó sin piedad, y han decidido que los nombres honrados son una trampa. Es una lógica pobre pero profunda. Un recién llegado que da un nombre falso probablemente acabe acogido por la gente equivocada.
The people turn their backs to anyone who wears a certain colour, and a pedlar who did not know has been refused water. || La gente da la espalda a quien viste cierto color, y a un buhonero que no lo sabía le han negado agua. || The colour is that of a hated tax collector's household, and a few remember the harm he did. The pedlar is innocent but his cloth was bought from the very household in a clearance. If he changes it, the hostility eases. Few will say why. || El color es el de la casa de un odiado recaudador, y unos pocos recuerdan el daño que hizo. El buhonero es inocente, pero su tela la compró a esa misma casa en una liquidación. Si se cambia de ropa, la hostilidad cede. Pocos dirán por qué.
Newcomers say the locals have been polite but cold for a month, and that a family that arrived last spring has been shunned outright. || Los recién llegados dicen que los vecinos son corteses pero fríos desde hace un mes, y que a una familia llegada la primavera pasada la evitan sin disimulo. || The family is accused of causing a death, wrongly, since the dead man's heart gave out. His kin spread the claim to get compensation, and the locals half believe it. A fair inquiry would lift the suspicion, if anyone dares to ask. || A la familia la acusan de haber causado una muerte, injustamente, pues al muerto le falló el corazón. Sus parientes difundieron la acusación para obtener una compensación, y los vecinos la creen a medias. Una investigación justa disiparía la sospecha, si alguien se atreve a pedirla.

== attitude_welcoming
Every visitor is asked to sign a book, and the keeper reads each name aloud and nods as if checking it against a list. || A todo visitante se le pide que firme un libro, y el encargado lee cada nombre en voz alta y asiente como si lo cotejara con una lista. || The keeper is looking for one particular name, that of an heir who disappeared long ago, and has told no one why. The name has not appeared. If a stranger signs it, whether truly or as a trick, the keeper will act at once and generously. || El encargado busca un nombre concreto, el de un heredero desaparecido hace tiempo, y no ha dicho a nadie por qué. El nombre aún no ha aparecido. Si un forastero lo firma, de verdad o por engaño, el encargado actuará de inmediato y con generosidad.
A feast was held for strangers last month, and each guest was sent home with a sealed gift they have been told not to open. || El mes pasado se celebró un banquete para forasteros, y cada invitado volvió a casa con un regalo lacrado que le dijeron que no abriera. || The gifts are tokens for a pledge: whoever opens the gift, and keeps it, is bound to answer a call to help the place one day. The idea is generous but a bit sly, and some guests dislike being bound. The hosts mean no harm. || Los regalos son prendas de un compromiso: quien abre el regalo y lo conserva queda obligado a acudir un día a la llamada del lugar. La idea es generosa pero algo astuta, y a algunos invitados no les gusta quedar atados. Los anfitriones no tienen mala intención.
They say strangers who stay a full year are given a plot and a house, and the number of new houses has grown suspiciously fast. || Dicen que a los forasteros que se quedan un año entero se les da un solar y una casa, y el número de casas nuevas ha crecido con una rapidez sospechosa. || The practice is real, but the houses are being built by a contractor who overcharges the place and favours his friends. The newcomers are happy and do not know, and the old hands who do know are afraid to say. An honest builder could change it. || La costumbre es real, pero las casas las levanta un contratista que cobra de más al lugar y favorece a sus amigos. Los recién llegados están contentos y no saben nada, y los veteranos que sí saben temen decirlo. Un constructor honrado podría cambiarlo.

== fort_neighbours
Folk of the nearest holdings have started to come to the gate at dusk to say they have heard the garrison is about to leave. || La gente de las granjas más cercanas ha empezado a acercarse a la puerta al anochecer para decir que han oído que la guarnición va a marcharse. || The rumour is false, started by a rival to the fort's commander who wants the neighbours to demand protection from another quarter. The neighbours are frightened and may withdraw support. A visible show of strength would still the talk. || El rumor es falso, lo ha lanzado un rival del comandante del fuerte que quiere que los vecinos pidan protección a otra parte. Los vecinos están asustados y podrían retirar su apoyo. Una muestra visible de fuerza acallaría las voces.
The neighbours say a soldier of the fort struck one of their own, and that the commander has refused to answer for it. || Los vecinos dicen que un soldado del fuerte golpeó a uno de los suyos, y que el comandante se niega a responder por ello. || The soldier is accused unjustly: the blow was dealt by a neighbour's drunken brother, and the soldier was the first to help him up. The commander has not heard the complaint, which was lost on the way. A fair hearing would clear the matter, and the tension with it. || Al soldado lo acusan injustamente: el golpe lo dio el hermano borracho de un vecino, y el soldado fue el primero en ayudarle a levantarse. El comandante no ha oído la queja, que se extravió por el camino. Una audiencia justa aclararía el asunto, y con ello la tensión.
It is said that the neighbouring holdings have sworn an oath to refuse the fort water, and that a first test is coming at the next dry spell. || Se dice que las granjas vecinas han jurado negar el agua al fuerte, y que la primera prueba llegará con el próximo período de sequía. || The oath is real but it was sworn by three families, not all, and for a private grievance about a trampled meadow. The others are uneasy. A peace offering to the three, with a fair price for the damage, would break the pact. || El juramento es real pero lo hicieron tres familias, no todas, y por un agravio privado a causa de un prado pisoteado. Los demás están inquietos. Una oferta de paz a las tres, con un precio justo por el daño, rompería el pacto.

== visitors_none
Nobody comes here, and the few who do say that a door stood open for them that was not there before. || Aquí no viene nadie, y los pocos que llegan dicen que se les abrió una puerta que antes no estaba. || The "door" is a lean-to built by a hermit who gives shelter to the lost and asks nothing. He has done so for years, and is the only reason travellers survive here. He is old, and nobody will take his place. A young person might. || La «puerta» es un cobertizo que construyó un ermitaño que da cobijo a los perdidos sin pedir nada. Lo hace desde hace años y es la única razón de que los viajeros sobrevivan aquí. Es viejo, y nadie ocupará su lugar. Quizá un joven lo haga.
They say an old road runs right through here that nobody uses, because the last traveller to take it was never seen again. || Dicen que un viejo camino pasa por aquí y nadie lo usa, porque el último viajero que lo tomó no volvió a verse. || The traveller was found, alive, in another region, and had simply taken up a new life under a new name. The story grew on its own. The road is perfectly good and leads to a fine place that would welcome trade. Someone who tries it would be the first in years. || El viajero apareció, vivo, en otra región, y sencillamente había empezado una vida nueva con un nombre nuevo. La historia fue creciendo sola. El camino es perfectamente bueno y lleva a un lugar excelente que recibiría gustoso el comercio. Quien lo pruebe será el primero en años.
The people here say that strangers bring bad weather, and the last one who stayed overnight was blamed for a flood. || Aquí dicen que los forasteros traen mal tiempo, y al último que pasó la noche le echaron la culpa de una inundación. || The flood was caused by a failed dam upstream, built by the people themselves, who cannot bear to admit it. The stranger is a mender of dams, willing to repair it for a fair fee. If he is welcomed, the danger passes. If he is not, the next rain will be worse. || La inundación la causó un dique roto río arriba, construido por la propia gente, que no soporta admitirlo. El forastero es reparador de diques, dispuesto a arreglarlo por un pago justo. Si lo acogen, pasa el peligro. Si no, la próxima lluvia será peor.

== visitors_extreme
Lodgings are so scarce that people rent out their beds by the hour, and a story is told of a guest who slept in the same bed as three others and was robbed by all. || El alojamiento escasea tanto que la gente alquila sus camas por horas, y se cuenta de un huésped que durmió en la misma cama que otros tres y los tres le robaron. || The guest was not robbed but ruined by a bad bargain: someone sold him a title to a lodging that was already let. The seller is a fast-talking clerk with a sheaf of such papers. Several victims have recognised him but are too poor to sue. || Al huésped no le robaron sino que lo arruinó un mal trato: alguien le vendió el título de un alojamiento ya alquilado. El vendedor es un oficinista de labia rápida con un fajo de papeles así. Varias víctimas lo han reconocido, pero son demasiado pobres para demandarlo.
They say a man who has never left the main road has made a fortune selling directions to people who are already on the right way. || Dicen que un hombre que nunca se ha apartado del camino principal ha hecho fortuna vendiendo indicaciones a gente que ya va por el buen camino. || It is a harmless business at first sight, but he also gives wrong directions on purpose to those who will not pay, and a few have been sent hours the wrong way. He is not malicious, only cheap. A complaint to those in charge might do. || A primera vista es un negocio inofensivo, pero también da indicaciones equivocadas a propósito a quienes no pagan, y a unos cuantos los ha mandado horas por el camino erróneo. No es malicioso, solo mezquino. Quizá baste una queja a quienes mandan.
With so many strangers, locals are noticing that certain faces appear again and again, always in a different coat. || Con tantos forasteros, los vecinos notan que ciertas caras aparecen una y otra vez, siempre con otro abrigo. || A small ring of pickpockets rotates its members and its disguises. Their chief is a theatrical former actor who plans each day like a performance. He has begun to miss the stage, and may be tempted by an offer of an honest role. || Una pequeña banda de carteristas rota a sus miembros y sus disfraces. Su jefe es un antiguo actor teatral que prepara cada día como una función. Ha empezado a echar de menos el escenario, y quizá lo tiente la oferta de un papel honrado.

== fort_closed
The gate opens only at dawn and dusk, and the soldiers say the dusk opening is for somebody who is never seen to enter. || La puerta solo se abre al alba y al ocaso, y los soldados dicen que la apertura del ocaso es para alguien a quien nunca se ve entrar. || A cook slips out to feed a stray family who live nearby, and the dusk opening gives her cover. It is a small kindness and a breach of rules. A new officer with a taste for orders is about to notice, and the family would suffer. || Una cocinera sale a dar de comer a una familia errante que vive cerca, y la apertura del ocaso le sirve de cobertura. Es un pequeño acto de bondad y una infracción de las normas. Un oficial nuevo con afición a las órdenes está a punto de notarlo, y la familia sufriría.
They say nobody has been allowed to visit the post for a year, not even the families of the soldiers. || Dicen que a nadie se le ha permitido visitar el puesto en un año, ni siquiera a las familias de los soldados. || The commander is hiding that the post has lost a third of its strength to desertion and sickness, and he fears an inspection. The soldiers' families are anxious and a delegation is forming. A report sent in secret to a higher officer might save the post. || El comandante oculta que el puesto ha perdido un tercio de sus hombres por deserción y enfermedad, y teme una inspección. Las familias de los soldados están angustiadas y se forma una delegación. Un informe enviado en secreto a un oficial superior podría salvar el puesto.
A cart from outside waits every month at the gate for the post to hand something over, and the driver never leaves his seat. || Un carro de fuera espera cada mes a la puerta a que el puesto entregue algo, y el cochero nunca baja de su asiento. || The post is passing a prisoner's letters to a family that has bribed an officer, and the driver is the family's man. The prisoner is innocent, or so the letters say. The scheme is dangerous for the officer and may be exposed by a single letter that goes astray. || El puesto pasa las cartas de un preso a una familia que ha sobornado a un oficial, y el cochero es hombre de esa familia. El preso es inocente, o eso dicen las cartas. El plan es peligroso para el oficial y puede quedar al descubierto por una sola carta que se extravíe.

== leader_none
Every dispute here is settled by the same old woman, who says she has no authority, and nobody has ever refused her. || Aquí todas las disputas las zanja la misma anciana, que dice no tener autoridad, y nadie jamás le ha dicho que no. || She is quietly paid by a distant house to keep the place from organising, so that it never grows strong enough to resist the house. She believes she is doing good. If told the truth she would be heartbroken and furious. || Una casa lejana le paga en silencio para que el lugar no se organice y nunca se haga lo bastante fuerte para resistirla. Ella cree que obra el bien. Si se le dice la verdad, quedará desolada y furiosa.
They say decisions are made by lot, and that the lot has favoured the same three families for ten years. || Dicen que las decisiones se toman por sorteo, y que la suerte ha favorecido a las mismas tres familias durante diez años. || The lots are drawn by a blind man who can feel which are marked, and he has been paid to choose accordingly. The families are not conspirators; they trust him. If he is replaced, the lot would return to chance, and two of the three would lose their advantage. || Las suertes las saca un ciego que nota con los dedos cuáles están marcadas, y le han pagado para que elija según eso. Las familias no son conspiradoras: confían en él. Si lo sustituyen, el sorteo volvería al azar, y dos de las tres perderían su ventaja.
With nobody in charge, a quarrel over a boundary stone has dragged on for a season, and now two young hotheads have begun to stand watch over it. || Sin nadie al mando, una disputa por un mojón se ha arrastrado toda una temporada, y ahora dos jóvenes exaltados han empezado a rondarlo. || The stone was moved in the dark by a third party who gains from the discord, a trader who wants both parties to sell. If someone measures the true line, the quarrel ends and the trader's plan fails. The hotheads are eager and could be led. || El mojón lo movió de noche un tercero que gana con la discordia, un tratante que quiere que ambas partes vendan. Si alguien mide el lindero verdadero, la disputa acaba y el plan del tratante fracasa. Los exaltados son impetuosos y se les podría guiar.

== leader_family
The old lord's will has not been read, and his sons are smiling at each other in a way that makes the servants nervous. || El testamento del viejo señor no se ha leído, y sus hijos se sonríen de un modo que pone nerviosos a los criados. || The will leaves the lordship to a daughter nobody expected, and the sons know. They are planning to challenge it on a technicality. The daughter is shrewd and wary, and has a friend among the clerks who can prove the will's validity. || El testamento deja el señorío a una hija que nadie esperaba, y los hijos lo saben. Piensan impugnarlo por un defecto de forma. La hija es astuta y cauta, y tiene una amiga entre los escribientes que puede probar la validez del testamento.
They say the heir has been seen with a person of low birth, and that the ruling family has begun to hire watchers. || Dicen que al heredero lo han visto con una persona de baja cuna, y que la familia gobernante ha empezado a contratar vigilantes. || The person is a gifted mapmaker the heir hopes to bring into the household to chart the family lands, not a lover. The family's fear is mostly class pride. The mapmaker has found a discrepancy in the boundaries that could benefit the family greatly or ruin a neighbour. || La persona es una cartógrafa de talento a quien el heredero espera traer a la casa para trazar las tierras de la familia, no una amante. El miedo de la familia es sobre todo orgullo de clase. La cartógrafa ha hallado una discrepancia en los límites que podría beneficiar mucho a la familia o arruinar a un vecino.
It is said that the ruling family has been asked for a loan by every other family, and has agreed to none of them. || Se dice que todas las demás familias han pedido un préstamo a la familia gobernante, y que no ha accedido a ninguno. || The ruling family has no money: its fortune is tied up in land and an unfinished building project. The refusals are an excuse. A shrewd outsider could offer a loan against the land, taking a share of a good business. The family would take the offer in secret. || La familia gobernante no tiene dinero: su fortuna está atada a tierras y a una obra sin terminar. Las negativas son una excusa. Un forastero astuto podría ofrecer un préstamo con garantía en las tierras, y quedarse con una parte de un buen negocio. La familia aceptaría en secreto.

== leader_elected
The leader has started spending evenings with the people who voted against, and the supporters are anxious. || El dirigente ha empezado a pasar las veladas con quienes votaron en contra, y sus partidarios están inquietos. || The leader is looking for the author of an anonymous letter that exposed a minor fraud in office, and thinks the letter came from the opposition. It came from a friend. If the leader acts on false belief, a good ally is lost. || El dirigente busca al autor de una carta anónima que denunció un fraude menor en el cargo, y piensa que la carta vino de la oposición. Vino de un amigo. Si el dirigente actúa sobre una creencia falsa, perderá a un buen aliado.
People say the ballots of the last vote were counted by one person, in a locked room, and the counter has since bought a new house. || La gente dice que las papeletas de la última votación las contó una sola persona, en una sala cerrada, y el contador se ha comprado una casa nueva. || The counter inherited the house, and is honest. But the room was locked because a second person was supposed to be present and failed to turn up, and the result has not been checked. The margin was thin enough for a recount to change the outcome. || El contador heredó la casa, y es honrado. Pero la sala estaba cerrada porque debía estar presente una segunda persona que no acudió, y el resultado no se ha comprobado. El margen fue tan estrecho que un recuento podría cambiar el resultado.
The new leader has promised a public reckoning of the accounts, and the previous leader has been seen visiting every old friend in turn. || El nuevo dirigente ha prometido una rendición pública de cuentas, y al anterior lo han visto visitar uno por uno a todos sus viejos amigos. || The previous leader's accounts are clean, but his friends' are not, and he is trying to warn them to put right what he can before the reckoning. He is acting out of loyalty, not guilt. If the new leader learns, the warning will look like conspiracy. || Las cuentas del anterior dirigente están limpias, pero las de sus amigos no, y trata de avisarles para que arreglen lo que puedan antes de la rendición. Obra por lealtad, no por culpa. Si el nuevo dirigente se entera, el aviso parecerá conspiración.

== leader_council
They say one of the council's seats is for sale, and that three people have already made an offer. || Dicen que uno de los escaños del consejo está en venta, y que tres personas ya han hecho una oferta. || The seat is not for sale, but the councillor who holds it wants a favour and is letting the rumour grow to see who is willing to pay. He is old and wants a quiet retirement, with someone trustworthy as his successor. A frank candidate would win him. || El escaño no está en venta, pero el consejero que lo ocupa desea un favor y deja crecer el rumor para ver quién está dispuesto a pagar. Es viejo y quiere un retiro tranquilo, con un sucesor de confianza. Un candidato franco lo conquistaría.
The council meets in a room with a window, and lately it has begun to meet with the shutters closed. || El consejo se reúne en una sala con ventana, y últimamente ha empezado a reunirse con las contraventanas cerradas. || A councillor has noticed that someone listens from the garden, and the council now fears a leak. The listener is a gardener who is deaf, and who reads lips. His reports go to an enemy of the council, who pays well. The gardener is greedy but not wicked. || Un consejero ha notado que alguien escucha desde el jardín, y el consejo teme ahora una filtración. El que escucha es un jardinero sordo que lee los labios. Sus informes van a un enemigo del consejo, que paga bien. El jardinero es codicioso, pero no malvado.
Two councillors who always vote together have begun to vote apart, and the others are sizing up which way to lean. || Dos consejeros que siempre votan juntos han empezado a votar por separado, y los demás calculan hacia qué lado inclinarse. || The two quarrelled over a personal matter, an unpaid debt between their families, and have not realised how much power the quarrel has opened. A third councillor is exploiting it. A friendly intervention could patch up the debt and restore the old balance. || Los dos se enemistaron por un asunto personal, una deuda impagada entre sus familias, y no se han dado cuenta de cuánto poder ha abierto la disputa. Un tercer consejero lo explota. Una intervención amistosa podría saldar la deuda y restaurar el equilibrio anterior.

== leader_underworld
They say the true ruler is a woman who sells fish, and that everyone who pays her tithe is protected from everyone else who does. || Dicen que el verdadero gobernante es una mujer que vende pescado, y que todo el que le paga su diezmo está protegido de todos los demás que también pagan. || She is only a front: the real ruler is her silent husband, a former mercenary who keeps books in his head. He is tired and wants out. If the right person offered him a fair exit, the entire organisation could change hands peacefully. || Ella es solo una fachada: el verdadero gobernante es su marido callado, un antiguo mercenario que lleva las cuentas de memoria. Está cansado y quiere salirse. Si la persona adecuada le ofreciera una salida justa, toda la organización podría cambiar de manos sin violencia.
The collectors have started giving receipts, and nobody is sure if that is a good sign. || Los cobradores han empezado a dar recibos, y nadie sabe si es buena señal. || The receipts are a trap: the underworld is preparing to make its taxes legal in name, so that they can be claimed in court from anyone who refuses. A clever lawyer on the other side could use the receipts as evidence of extortion, and the leaders would not dare risk it. || Los recibos son una trampa: el hampa se prepara para dar a sus impuestos una apariencia legal, de modo que puedan reclamarse ante un tribunal a quien se niegue. Un abogado listo del otro bando podría usar los recibos como prueba de extorsión, y los jefes no se atreverían a arriesgarlo.
It is said that a newcomer has refused to pay, and that his shop has not been touched, which is more alarming than if it had. || Se dice que un recién llegado se ha negado a pagar, y que su tienda no ha sido tocada, lo cual es más alarmante que si lo hubieran hecho. || The newcomer is protected by a more powerful figure, an agent of a distant power with an interest in the place, and the underworld dares not move. The agent is using the shop as an observation post. If the agent is exposed, the shop will fall at once. || El recién llegado está protegido por un personaje más poderoso, un agente de una potencia lejana con intereses en el lugar, y el hampa no se atreve a moverse. El agente usa la tienda como puesto de observación. Si descubren al agente, la tienda caerá de inmediato.

== leader_crown
The royal seal on the latest decree is a little off-centre, and the clerks whisper that the real one is in the wrong hands. || El sello real del último decreto está algo descentrado, y los escribientes susurran que el auténtico está en malas manos. || The seal is genuine; the off-centre mark is a trick of a tired apprentice. But the rumour has reached a rival noble, who intends to claim that the decree is forged, and use that to void a law he dislikes. The apprentice could testify. || El sello es auténtico; la marca descentrada es fruto del cansancio de un aprendiz. Pero el rumor ha llegado a un noble rival, que pretende alegar que el decreto es falso y así anular una ley que le desagrada. El aprendiz podría declarar.
They say the ruler has asked for a new portrait that makes him look ten years younger, and the painter has not slept. || Dicen que el gobernante ha pedido un retrato nuevo que lo haga parecer diez años más joven, y el pintor no ha dormido. || The ruler is ill and wishes the portrait to circulate before the illness becomes known, to calm a restless court. The painter has been told a secret that he cannot bear, and he is considering leaving. An ally of the throne could buy his silence. || El gobernante está enfermo y quiere que el retrato circule antes de que se conozca la enfermedad, para calmar a una corte inquieta. Al pintor le han contado un secreto que no puede soportar, y piensa marcharse. Un aliado del trono podría comprar su silencio.
It is said the court has begun to sell titles, cheap, and that several of the new nobles have never left the place they were born. || Se dice que la corte ha empezado a vender títulos, baratos, y que varios de los nuevos nobles nunca han salido del lugar donde nacieron. || The sale is a desperate means of paying a war debt, and the buyers are mostly honest merchants. The old nobility are furious and plan a protest. A skilled mediator could persuade the old families to accept the new ones in exchange for a share of the revenue. || La venta es un medio desesperado de pagar una deuda de guerra, y los compradores son casi todos comerciantes honrados. La vieja nobleza está furiosa y planea una protesta. Un mediador hábil podría convencer a las viejas familias de aceptar a las nuevas a cambio de una parte de los ingresos.

== fort_command
The commander has begun to inspect the stores at night himself, and the quartermaster is sleeping at his post. || El comandante ha empezado a inspeccionar él mismo las provisiones de noche, y el intendente duerme en su puesto. || The commander has been warned that stores are being sold, and wants to catch the thief red-handed. The thief is his own deputy, who has been very careful, and who has begun to suspect. A trap must be laid with care, or the deputy will strike first. || Al comandante le han avisado de que se venden provisiones, y quiere pillar al ladrón con las manos en la masa. El ladrón es su propio segundo, que ha sido muy cuidadoso y que ha empezado a sospechar. Hay que tender la trampa con cuidado, o el segundo golpeará primero.
They say the commander received a sealed order three weeks ago and has not opened it. || Dicen que el comandante recibió una orden lacrada hace tres semanas y no la ha abierto. || The order is genuine and it calls for the post to be handed to another officer, a man the commander despises. He is delaying, hoping that circumstances change. If the order is leaked, the soldiers may mutiny to keep him. If it is ignored too long, he will be dismissed in disgrace. || La orden es auténtica y dispone que el puesto pase a otro oficial, un hombre al que el comandante desprecia. Está dilatando el asunto con la esperanza de que cambien las circunstancias. Si se filtra la orden, los soldados podrían amotinarse para conservarlo. Si se ignora demasiado tiempo, lo destituirán con deshonra.
The commander has taken to playing chess with a prisoner, and the soldiers say the prisoner wins. || El comandante ha tomado la costumbre de jugar al ajedrez con un preso, y los soldados dicen que gana el preso. || The prisoner is a captured officer who plays for favours, and has won small privileges. He is also using the games to learn the post's routine, and plans an escape. The commander is lonely and is dazzled by the company. A sharp aide could see the danger. || El preso es un oficial capturado que juega por favores y ha ganado pequeños privilegios. También usa las partidas para aprender la rutina del puesto, y planea una fuga. El comandante está solo y la compañía lo deslumbra. Un ayudante perspicaz podría ver el peligro.

== fort_mercenary
The captain's men have started to bargain for a new contract with a different employer, and have not told the captain. || Los hombres del capitán han empezado a negociar un contrato nuevo con otro patrón, y no se lo han dicho al capitán. || The sergeants fear that the captain will accept a poor price from the present employer, and mean to negotiate behind his back. The captain knows, and is waiting to see who will betray him first. He is more patient than they think. || Los sargentos temen que el capitán acepte un precio pobre del patrón actual, y piensan negociar a sus espaldas. El capitán lo sabe, y espera a ver quién lo traiciona primero. Es más paciente de lo que creen.
The captain has been seen counting coins by candlelight for a week, and each time the pile is smaller. || Han visto al capitán contar monedas a la luz de una vela durante una semana, y cada vez el montón es menor. || The captain is paying the men from his own purse, to keep them while the employer's payment is delayed, and the purse is nearly empty. He has told nobody. If the men knew, their loyalty would deepen; if not, they will desert when the money ends. || El capitán paga a los hombres de su propia bolsa, para retenerlos mientras se retrasa el pago del patrón, y la bolsa está casi vacía. No se lo ha dicho a nadie. Si los hombres lo supieran, su lealtad se haría más firme; si no, desertarán cuando se acabe el dinero.
It is said that the company's banner changes every year, and that nobody remembers whose it was at first. || Se dice que el estandarte de la compañía cambia cada año, y que nadie recuerda de quién fue al principio. || The first banner belonged to a noble house wiped out by a betrayal in which the company's first captain took part. The old men of the company know and are ashamed. A living member of the house has appeared and is asking questions politely. || El primer estandarte perteneció a una casa noble destruida por una traición en la que participó el primer capitán de la compañía. Los viejos de la compañía lo saben y se avergüenzan. Un miembro vivo de la casa ha aparecido y pregunta con cortesía.

== fort_remote
Messengers to the capital have not come back for two seasons, and the soldiers have started to wonder whether anyone is reading what they send. || Los mensajeros enviados a la capital no han vuelto en dos estaciones, y los soldados empiezan a preguntarse si alguien lee lo que mandan. || The messengers were intercepted by a bandit chief who found it more profitable to hold their letters for ransom. He has sold some to a rival lord. The fort's complaints have never reached their destination. A messenger who gets through by another road would change everything. || A los mensajeros los interceptó un jefe bandido que halló más rentable retener sus cartas para pedir rescate. Ha vendido algunas a un señor rival. Las quejas del fuerte nunca han llegado a su destino. Un mensajero que pasara por otro camino lo cambiaría todo.
The garrison have begun to grow their own food and brew their own beer, and the commander says it is the way things must be from now on. || La guarnición ha empezado a cultivar su propia comida y a elaborar su propia cerveza, y el comandante dice que así habrá de ser en adelante. || Supplies from the distant authority have been shrinking, and the commander has decided to make the post independent in secret. If the authority learns, it might send an inspector or abandon the fort. The commander is capable but is risking everything on a guess. || Las provisiones de la autoridad lejana han ido menguando, y el comandante ha decidido hacer el puesto independiente en secreto. Si la autoridad se entera, podría enviar un inspector o abandonar el fuerte. El comandante es capaz, pero lo arriesga todo a una conjetura.
It is said that a stranger in fine clothes came to the fort claiming to be the new master, and was sent away, and that now the soldiers are afraid of what he will say about them. || Se dice que un forastero con ropa fina llegó al fuerte diciendo ser el nuevo amo, y lo echaron, y que ahora los soldados temen lo que dirá de ellos. || The stranger was truly sent by the authority, with a new appointment in his bag, and was turned away by a suspicious sergeant. His report may be harsh. A reconciliation, an apology and an escort could still save the sergeant and the commander. || El forastero lo había enviado de verdad la autoridad, con un nuevo nombramiento en la bolsa, y un sargento receloso lo despachó. Su informe puede ser duro. Una reconciliación, una disculpa y una escolta aún podrían salvar al sargento y al comandante.

== crime_moderate
A purse snatched in the morning was returned by noon, with a note that said the thief had been in a hurry and was sorry. || Una bolsa robada por la mañana fue devuelta al mediodía, con una nota que decía que el ladrón tenía prisa y lo sentía. || The thief is a young woman who needed the coin for a single night, to bribe a gatekeeper into letting her sick father through. She repaid it with interest the next day and is mortified. A magistrate has heard and means to make an example. || La ladrona es una joven que necesitaba la moneda para una sola noche, a fin de sobornar a un portero y que dejara pasar a su padre enfermo. La devolvió con intereses al día siguiente y está avergonzada. Un magistrado se ha enterado y quiere dar ejemplo.
Shopkeepers say that small things go missing at a steady rate, and that the thief always takes the same sort of thing: a single left glove. || Los tenderos dicen que las cosas pequeñas desaparecen a un ritmo constante, y que el ladrón siempre se lleva lo mismo: un guante izquierdo. || It is a one-handed beggar who has lost his left and needs a glove for the cold, and he steals one at a time rather than a pair to avoid being noticed. He is gentle and half starved. A kind shopkeeper could simply give him a pair. || Es un mendigo manco de la izquierda que necesita un guante para el frío, y roba uno cada vez en lugar de un par para no llamar la atención. Es amable y pasa hambre. Un tendero compasivo podría simplemente darle un par.
They say a gang of three works the busy hours with a neat routine, and that one of them is a respected member of the community. || Dicen que una banda de tres trabaja las horas de más gente con una rutina pulcra, y que uno de ellos es un miembro respetado de la comunidad. || The respected one is the organiser, a gentle clerk with a gambling habit who steals to cover his losses. His two partners are rough and have begun to demand more. A quiet word offering him help with his habit might turn him against them. || El respetado es el organizador, un escribiente de modales suaves aficionado al juego que roba para cubrir sus pérdidas. Sus dos socios son rudos y han empezado a exigirle más. Una palabra discreta que le ofrezca ayuda con su vicio podría volverlo contra ellos.
A cart of goods was stolen in broad daylight, and the driver says the thief waved to him pleasantly as he drove off. || Robaron un carro de mercancías a plena luz del día, y el cochero dice que el ladrón le saludó con amabilidad al marcharse. || The thief was a former employee, sacked unfairly, who took what he was owed and no more. The cart's owner had refused to pay him. It is a robbery but also a debt, and a fair settlement would make it right. The driver does not mind. || El ladrón era un antiguo empleado, despedido injustamente, que se llevó lo que se le debía y nada más. El dueño del carro se había negado a pagarle. Es un robo pero también una deuda, y un arreglo justo lo zanjaría. Al cochero no le importa.
People complain of a lamp-snuffer who puts out the streetlamps at night, and has been caught three times and let go. || La gente se queja de un apagador de faroles que apaga las lámparas de la calle de noche, y lo han atrapado tres veces y lo han soltado. || He is a vandal only by day; by night he is a lookout for a band that uses the dark. He is paid in food. The band is more dangerous than he knows. If he is warned and offered work, he will tell all. || Es un vándalo solo de día; de noche vigila para una banda que se vale de la oscuridad. Le pagan en comida. La banda es más peligrosa de lo que él sabe. Si se le avisa y se le ofrece trabajo, lo contará todo.

== wealth_average
They say nobody here is rich or poor, and that a man who tried to be either was quietly encouraged to move on. || Dicen que aquí nadie es rico ni pobre, y que a un hombre que intentó ser una cosa u otra se le animó discretamente a marcharse. || The pressure is real but it comes from a shared pact: the founders agreed to keep the community level to avoid envy, and the habit has become a law of its own. A clever newcomer who stays within the rules could do very well. Their rules are also easily bent. || La presión es real pero viene de un pacto común: los fundadores acordaron mantener a la comunidad nivelada para evitar la envidia, y la costumbre se ha convertido en ley propia. Un recién llegado listo que respete las reglas podría hacerlo muy bien. Sus reglas también se doblan con facilidad.
A man here has been quietly saving every spare coin for years, and people say he must have a fortune, though he lives like a pauper. || Un hombre de aquí ahorra en silencio cada moneda sobrante desde hace años, y la gente dice que debe de tener una fortuna, aunque viva como un pobre. || The savings are for a ransom: his brother was taken by a band and he has been working toward the sum for nine years. The band's price rises each year, and he is close. If someone told the band that the price is known, it might be halved. || Los ahorros son para un rescate: a su hermano lo secuestró una banda y él trabaja para reunir la suma desde hace nueve años. El precio de la banda sube cada año, y él está cerca. Si alguien dijera a la banda que se conoce el precio, quizá lo reducirían a la mitad.
Folk say the place is exactly as well off as it was ten years ago, to the coin, and that it is deliberate. || La gente dice que el lugar está exactamente igual de acomodado que hace diez años, hasta la última moneda, y que es deliberado. || A group of elders cooks the accounts to hide growth from a tax collector. The real wealth is higher than anyone says. A newcomer who discovers the books would be a threat or an ally, depending on what he does with the knowledge. || Un grupo de ancianos maquilla las cuentas para ocultar el crecimiento a un recaudador. La riqueza real es mayor de lo que nadie dice. Un recién llegado que descubra los libros sería una amenaza o un aliado, según lo que haga con ese saber.
They say the average family here spends exactly what it earns, and that a new arrival is trying to tempt them into borrowing. || Dicen que la familia corriente de aquí gasta exactamente lo que gana, y que un recién llegado intenta tentarla para que pida préstamos. || The newcomer is a lender with an easy manner and a long reach, who plans to put families in debt and then buy the community's future cheaply. He is subtle and patient. A shared savings pact, set up in time, would block him. || El recién llegado es un prestamista de trato fácil y largo alcance, que planea endeudar a las familias para luego comprar barato el futuro de la comunidad. Es sutil y paciente. Un pacto de ahorro común, establecido a tiempo, lo bloquearía.
A modest house here has begun to receive deliveries of fine goods, and the household says it is only a gift from a cousin. || Una casa modesta ha empezado a recibir envíos de bienes finos, y el hogar dice que es solo un regalo de un primo. || The cousin is a smuggler who uses the house as a drop, and pays the family in kind. They know it is illegal but see no harm. The risks are greater than they understand, and a rival smuggler could use them as a weak point. || El primo es un contrabandista que usa la casa como punto de entrega y paga a la familia en especie. Saben que es ilegal pero no ven daño. Los riesgos son mayores de lo que comprenden, y un contrabandista rival podría usarlos como punto débil.

== wealth_prosperous
They say the place is doing so well that someone has begun to forge its coin, and the forgeries are better than the real thing. || Dicen que al lugar le va tan bien que alguien ha empezado a falsificar su moneda, y las falsificaciones son mejores que la auténtica. || The forger is an honest artisan who was hired to make samples for a legitimate mint, and was never paid. He has kept his dies and is now selling the surplus. He would hand them over for a fair settlement and a pardon. || El falsificador es un artesano honrado al que contrataron para hacer muestras para una ceca legítima, y nunca le pagaron. Ha conservado sus cuños y ahora vende el excedente. Los entregaría a cambio de un arreglo justo y un perdón.
A widely admired household has begun to hold a public feast each month, and people say the host is buying friends. || Una casa muy admirada ha empezado a celebrar un banquete público cada mes, y la gente dice que el anfitrión compra amigos. || He is, but for a good purpose: he means to stand for office and has learned that honest men without a following lose to rogues with one. He is decent, slightly foolish, and does not know that a rival is poisoning the well of his reputation. || Lo hace, pero con buen propósito: piensa presentarse a un cargo y ha aprendido que los hombres honrados sin séquito pierden ante los pícaros que lo tienen. Es decente, algo ingenuo, y no sabe que un rival envenena el pozo de su reputación.
The place is so prosperous that everyone expects a visit from a royal tax-gatherer, and the households are hiding their best furniture. || El lugar es tan próspero que todos esperan la visita de un recaudador real, y los hogares esconden sus mejores muebles. || The visit is a rumour started by a furniture dealer who buys hidden furniture at half its value from frightened people. He is shrewd and has made a small fortune. If his scheme is exposed, many will want their goods back, and he has already resold some. || La visita es un rumor lanzado por un tratante de muebles que compra a mitad de precio los muebles escondidos a gente asustada. Es astuto y ha hecho una pequeña fortuna. Si se descubre su maniobra, muchos querrán recuperar sus bienes, y ya ha revendido algunos.
A young clerk has been seen with an expensive watch-chain, and the people say prosperity is making the young reckless. || Un joven escribiente ha sido visto con una cadena de reloj cara, y la gente dice que la prosperidad vuelve imprudentes a los jóvenes. || The chain was a gift from a patron he has been quietly serving as an informant, and the information concerns his own employer. The clerk is uneasy, because the patron has started to ask for more. A trusted friend could persuade him to come clean. || La cadena fue regalo de un patrón al que sirve en secreto como informante, y la información concierne a su propio empleador. El escribiente está inquieto, porque el patrón ha empezado a pedir más. Un amigo de confianza podría convencerlo de que lo confiese.
They say a stranger arrived with a barrel of gold dust and tried to deposit it with six different households, and each declined. || Dicen que un forastero llegó con un barril de polvo de oro e intentó depositarlo en seis casas distintas, y cada una lo rechazó. || The dust is genuine but stolen, and the stranger is the thief's servant sent ahead to find a safe place. The six households declined for the same reason: they recognised the barrel's mark. The thief is behind him and will not be pleased. || El polvo es auténtico pero robado, y el forastero es criado del ladrón y lo envían por delante para hallar un lugar seguro. Las seis casas lo rechazaron por la misma razón: reconocieron la marca del barril. El ladrón viene detrás y no se alegrará.

== attitude_neutral
The people here neither welcome nor reject strangers, and a visitor who tried to start a conversation was answered with the weather. || Aquí la gente no recibe ni rechaza a los forasteros, y a un visitante que intentó conversar le respondieron con el tiempo. || The people are unsure how to act after a scandal: a stranger who was welcomed here once betrayed them. The wound is half healed. A visitor who behaves with patience and quiet goodwill will slowly find acceptance, and then be asked for a favour. || La gente no sabe cómo obrar tras un escándalo: un forastero al que acogieron una vez los traicionó. La herida está a medio curar. Un visitante que se comporte con paciencia y buena voluntad discreta hallará poco a poco aceptación, y luego le pedirán un favor.
They say a visitor can stay as long as he likes, provided he never asks for anything, and the last guest has been here for six years. || Dicen que un visitante puede quedarse cuanto quiera, siempre que no pida nunca nada, y el último huésped lleva aquí seis años. || The guest is an exile waiting for a pardon that has already been granted, and the letter has been stuck in a clerk's drawer. He does not know. A word to the right person would free him, but he has become so used to the place that he may not wish to leave. || El huésped es un desterrado que espera un perdón que ya se ha concedido, y la carta ha quedado atascada en el cajón de un escribiente. No lo sabe. Una palabra a la persona adecuada lo liberaría, pero se ha acostumbrado tanto al lugar que quizá no quiera irse.
People answer every question with a question, and strangers who find it rude have taken to staying outside. || La gente responde a cada pregunta con otra pregunta, y los forasteros que lo encuentran grosero se han acostumbrado a quedarse fuera. || It is an old custom of caution, begun when the place was cheated by a persuasive visitor, and has become habit. Behind it the people are generous. A visitor who answers in kind, with questions, will be understood at once and will gain trust. || Es una vieja costumbre de cautela, iniciada cuando un visitante persuasivo estafó al lugar, y se ha convertido en hábito. Detrás de ella la gente es generosa. El visitante que responda del mismo modo, con preguntas, será comprendido de inmediato y ganará confianza.
They say the place is carefully fair to everybody, which is why nobody likes it. || Dicen que el lugar es cuidadosamente justo con todos, y que por eso no le gusta a nadie. || The fairness is enforced by a stern arbiter who has forbidden favouritism, and the people resent it. He is stubborn and incorruptible and has made enemies. A faction wants him removed and would pay handsomely to be rid of him. || La justicia la impone un árbitro severo que ha prohibido el favoritismo, y la gente lo lleva mal. Es obstinado e incorruptible y se ha ganado enemigos. Una facción quiere apartarlo y pagaría bien por librarse de él.
Visitors say that everything is correct and that nothing is warm, and that a letter handed to the wrong person was forwarded without a word. || Los visitantes dicen que todo es correcto y nada cálido, y que una carta entregada a la persona equivocada fue reenviada sin una palabra. || The letter was important and the forwarding was a quiet kindness, but the people are too reserved to say so. The letter carries a summons to a trial. The recipient is grateful and does not know whom to thank. || La carta era importante y el reenvío fue una amabilidad discreta, pero la gente es demasiado reservada para decirlo. La carta lleva una citación a un juicio. El destinatario está agradecido y no sabe a quién dar las gracias.

== law_strong
The guard captain has been summoned to an audience three times in a month, and each time returned looking as though he had been told nothing. || Han convocado tres veces en un mes al capitán de la guardia a una audiencia, y cada vez ha vuelto como si no le hubieran dicho nada. || The captain is being pressed to reduce the watch by a faction who want more freedom to act, and is refusing. The audiences are bribes in disguise. He is incorruptible but tired, and a friend at court would give him heart. || Presionan al capitán para que reduzca la guardia, una facción que quiere más libertad de acción, y él se niega. Las audiencias son sobornos disfrazados. Es incorruptible pero está cansado, y un amigo en la corte le daría ánimos.
They say the law is applied so evenly that a noble was fined the same coin as a beggar, and the beggar's family is the only one that has been grateful. || Dicen que la ley se aplica con tal igualdad que a un noble le multaron la misma moneda que a un mendigo, y solo la familia del mendigo ha mostrado gratitud. || The noble paid, and has been quietly planning revenge. He is patient and well-connected, and has chosen the beggar's family as a lesson. The law can protect them only if it knows. A friend of the family might warn the right official. || El noble pagó y ha planeado una venganza discreta. Es paciente y bien relacionado, y ha elegido a la familia del mendigo como escarmiento. La ley solo puede protegerlos si lo sabe. Un amigo de la familia podría avisar al funcionario adecuado.
An officer was dismissed last week for being too lenient, and the dismissed officer says he was lenient on purpose. || La semana pasada destituyeron a un oficial por ser demasiado indulgente, y el oficial destituido dice que lo fue a propósito. || He was lenient toward a boy who stole bread to feed a starving family, and the boy's family has since gone missing. The dismissed officer suspects the new officer of making them vanish. If he is right, the matter is serious. If not, he is bitter and is spreading spite. || Fue indulgente con un chico que robó pan para alimentar a una familia hambrienta, y la familia del chico ha desaparecido desde entonces. El oficial destituido sospecha del nuevo oficial. Si tiene razón, el asunto es grave. Si no, está amargado y esparce rencor.
The patrols have begun to knock on doors at dawn and ask each household one question, always the same, and nobody will say what it is. || Las patrullas han empezado a llamar a las puertas al alba y a hacer a cada hogar una pregunta, siempre la misma, y nadie quiere decir cuál. || The question is whether anyone has seen a particular child, who ran from an unkind guardian. The patrols are looking out of kindness, not duty, led by an officer who lost a child of his own. The runaway is hiding in a cellar nearby and is not as afraid as everyone thinks. || La pregunta es si alguien ha visto a cierto niño, que huyó de un tutor cruel. Las patrullas buscan por bondad y no por deber, guiadas por un oficial que perdió a un hijo propio. El fugitivo se esconde en un sótano cercano y no tiene tanto miedo como todos creen.
Everyone knows the law here is strong, and a stranger has been seen testing it with small offences to see what happens. || Todos saben que la ley aquí es fuerte, y a un forastero lo han visto probarla con pequeñas infracciones para ver qué ocurre. || The stranger is an inspector in disguise sent to assess the watch, and his marks are mixed: the officers are honest but slow. He will write a report that decides whether the watch is reinforced or reformed. Honest dealing with him will count. || El forastero es un inspector disfrazado enviado a evaluar la guardia, y sus notas son desiguales: los oficiales son honrados pero lentos. Escribirá un informe que decidirá si la guardia se refuerza o se reforma. El trato franco con él contará.

== leader_charismatic
The leader has never lost an argument, and people say it is because they have never had the nerve to finish one. || El dirigente no ha perdido nunca una discusión, y la gente dice que es porque nadie ha tenido nunca valor para terminar ninguna. || The leader is a gifted talker who fears being found out: he has no real plan, only confidence. His followers are loyal and trusting. A single question he cannot answer would shake him, but it would also hurt a great many people who believe in him. || El dirigente es un hablador de talento que teme ser descubierto: no tiene ningún plan real, solo confianza. Sus seguidores son leales y confiados. Una sola pregunta que no pueda responder lo sacudiría, pero también dañaría a muchas personas que creen en él.
They say the leader has a habit of disappearing for three days each month and returning with a new idea. || Dicen que el dirigente tiene la costumbre de desaparecer tres días cada mes y volver con una idea nueva. || He walks to a hermit who is the true author of the ideas, an old scholar who wants no credit. The hermit is ill. If he dies, the ideas stop, and the leader knows it. The leader is anxious and has told no one. || Camina hasta un ermitaño que es el verdadero autor de las ideas, un viejo erudito que no quiere reconocimiento. El ermitaño está enfermo. Si muere, las ideas se acaban, y el dirigente lo sabe. Está angustiado y no se lo ha dicho a nadie.
Some say the leader's followers are too devoted, and a family that criticised him has been politely asked to leave. || Algunos dicen que los seguidores del dirigente son demasiado devotos, y a una familia que lo criticó le han pedido educadamente que se marche. || The leader did not ask; the followers did, on their own, and he is appalled. He cannot undo it without seeming weak. The family is proud and will not return unless the leader goes to them in person, which he may do if a friend suggests it. || El dirigente no lo pidió; lo hicieron los seguidores por su cuenta, y él está espantado. No puede deshacerlo sin parecer débil. La familia es orgullosa y no volverá a menos que el dirigente vaya a verlos en persona, cosa que quizá haga si un amigo se lo sugiere.
It is whispered that the leader is secretly tired of leading and wants to name a successor, but cannot find anyone willing. || Se susurra que el dirigente está secretamente cansado de dirigir y quiere nombrar un sucesor, pero no encuentra a nadie dispuesto. || The rumour is true. The leader has tested three candidates, in secret, and each has failed in a way that revealed hidden weakness. A fourth candidate, a humble person who has never been considered, may be the right one. The leader would listen to a stranger's advice. || El rumor es cierto. El dirigente ha puesto a prueba a tres candidatos, en secreto, y cada uno falló de un modo que reveló una debilidad oculta. Un cuarto candidato, una persona humilde en quien nadie ha pensado, podría ser el adecuado. El dirigente escucharía el consejo de un forastero.
They say the leader's speeches always end the same way, with a promise to return to a place nobody can name. || Dicen que los discursos del dirigente acaban siempre igual, con la promesa de volver a un lugar que nadie sabe nombrar. || The place is the leader's birthplace, a settlement that was destroyed, and the promise is a private vow. He has been quietly gathering means to rebuild it, and followers who will go with him. If he leaves, the place will lose its leader. || El lugar es donde nació el dirigente, un asentamiento que fue destruido, y la promesa es un voto privado. Ha ido reuniendo en silencio los medios para reconstruirlo, y seguidores que irán con él. Si se marcha, el lugar perderá a su dirigente.

== leader_merchant
They say the merchant prince has begun to buy back every debt owed to the place, and that the price keeps going down. || Dicen que el príncipe mercader ha empezado a comprar todas las deudas que se deben al lugar, y que el precio no deja de bajar. || He is quietly acquiring control over those who owe, and by next season he will hold the whole community in his hand. The deals are legal but sly. Someone who can organise a rival fund would break the scheme, and would be rewarded by the debtors. || Adquiere en silencio el control sobre los deudores, y a la próxima estación tendrá a toda la comunidad en la mano. Los tratos son legales pero taimados. Quien pueda organizar un fondo rival rompería el plan, y los deudores lo recompensarían.
The merchant prince's rivals say his scales are false, and he has begun to weigh everything twice in public. || Los rivales del príncipe mercader dicen que sus balanzas están trucadas, y él ha empezado a pesarlo todo dos veces en público. || His scales are honest, but his clerk's are not: the clerk cheats and the merchant does not know. The clerk is a nephew he trusts. Discovering it will break the merchant's heart, and the nephew will fight to keep his place. || Sus balanzas son honradas, pero las de su escribiente no: el escribiente hace trampa y el mercader no lo sabe. El escribiente es un sobrino de su confianza. Descubrirlo le romperá el corazón al mercader, y el sobrino luchará por conservar su puesto.
It is said that the merchant prince has a locked room full of letters from every trader who ever passed through, and that he reads them all. || Se dice que el príncipe mercader tiene una sala cerrada llena de cartas de todos los comerciantes que han pasado por aquí, y que las lee todas. || It is a collection of intelligence, and it is how he knows prices before anyone else. It is also a store of blackmail material that he has never used. A new arrival who knows what to look for might discover a letter that concerns him. || Es una colección de información, y así conoce los precios antes que nadie. También es un depósito de material de chantaje que nunca ha usado. Un recién llegado que sepa qué buscar podría encontrar una carta que lo concierne.
They say the prince's heir is a poet who cannot add, and the old man is quietly looking for a partner to run the business. || Dicen que el heredero del príncipe es un poeta que no sabe sumar, y que el viejo busca en silencio a un socio que lleve el negocio. || The heir is not a fool: he is a clever man who hates trade and has been pretending incompetence to be left alone. The old man has not seen through it. A partner who treats the poet as an equal would gain both of them. || El heredero no es tonto: es un hombre listo que detesta el comercio y finge ineptitud para que lo dejen en paz. El viejo no lo ha calado. Un socio que trate al poeta como a un igual ganaría la confianza de ambos.
Everyone says the merchant prince lends at fair rates, which is surprising, and several are wondering what he wants in return. || Todos dicen que el príncipe mercader presta a intereses justos, lo cual sorprende, y varios se preguntan qué quiere a cambio. || He wants nothing but loyalty: he has seen what harsh lending does and prefers friends to debtors. But he has a rival who lends harshly and is angry at being undercut. The rival has begun to spread stories, and a fair-minded defender is needed. || No quiere nada salvo lealtad: ha visto lo que hace el préstamo duro y prefiere amigos a deudores. Pero tiene un rival que presta con dureza y está furioso porque le hacen la competencia. El rival ha empezado a esparcir historias, y hace falta un defensor ecuánime.

== fort_trade_control
The post takes a tenth of every cargo that passes, and the carters say the tenth has grown to a seventh without any announcement. || El puesto se queda con una décima parte de cada carga que pasa, y los carreteros dicen que la décima ha pasado a séptima sin ningún anuncio. || A clerk is adding a fraction to the tally on his own account, and the officers have not noticed because they never check. The carters have kept silent for fear of losing the route. A formal complaint would bring the matter to light. || Un escribiente añade una fracción a la cuenta en su propio provecho, y los oficiales no lo han notado porque nunca comprueban. Los carreteros callan por miedo a perder la ruta. Una queja formal sacaría el asunto a la luz.
They say a wagon that was waved through the post last week was not searched, and the officer on duty has since taken to wearing a new belt. || Dicen que a un carro que pasó el puesto la semana pasada no lo registraron, y el oficial de servicio lleva desde entonces un cinturón nuevo. || The belt is a gift from a smuggler who has bought his silence for a single load. The officer is not a regular taker, and the guilt weighs on him. If the smuggler's wagons are checked next time, the officer will help gladly, to redeem himself. || El cinturón es regalo de un contrabandista que le compró el silencio para una sola carga. El oficial no es un aceptador habitual y la culpa le pesa. Si la próxima vez se registran los carros del contrabandista, el oficial ayudará con gusto, para redimirse.
The post's scales are the best in the region, and merchants travel out of their way to have their goods weighed there. || Las balanzas del puesto son las mejores de la región, y los mercaderes se desvían del camino para pesar allí sus mercancías. || The scales are honest, and the post is making a small fortune from the weighing fees, which the commander has quietly turned into a private trade. The commander is not corrupt, but the accounts blur the line. An auditor could cause trouble or praise his enterprise. || Las balanzas son honradas, y el puesto saca una pequeña fortuna de las tasas de pesaje, que el comandante ha convertido discretamente en un negocio privado. El comandante no es corrupto, pero las cuentas difuminan la línea. Un auditor podría causar problemas o elogiar su iniciativa.
Carters complain that the road past the post has been closed three times this season for "inspection", each time at a different hour. || Los carreteros se quejan de que el camino ante el puesto ha sido cerrado tres veces esta temporada para «inspección», siempre a una hora distinta. || The closures coincide with the movements of a particular rival trader, and the commander has been paid to hinder him. The rival is losing money and is looking for evidence. The commander's patron wants the matter hushed. || Los cierres coinciden con los movimientos de cierto comerciante rival, y al comandante le han pagado para estorbarlo. El rival pierde dinero y busca pruebas. El patrón del comandante quiere que el asunto se acalle.
They say a child on a mule walked through the post unchallenged with a string of fine horses, and the soldiers cheered. || Dicen que un niño en una mula cruzó el puesto sin que lo detuvieran, con una recua de buenos caballos, y los soldados lo vitorearon. || The child is the son of a famous breeder and the horses are a gift for the commander, a bribe disguised as a game. The commander accepted, half in jest. The gift has a hidden hook: a favour will be asked within the month. || El niño es hijo de un criador famoso y los caballos son un regalo para el comandante, un soborno disfrazado de juego. El comandante aceptó, medio en broma. El regalo tiene un anzuelo escondido: se pedirá un favor antes de un mes.

== fort_visitors
Merchants and wanderers alike have begun to ask for lodging at the post, and the quartermaster says there is not enough bread. || Mercaderes y caminantes por igual han empezado a pedir alojamiento en el puesto, y el intendente dice que no hay pan suficiente. || The visitors come because a rival crossing has closed, and the post is the only safe passage. The commander could charge a fee and profit, but fears the crowds. A dispatch to the nearest town for supplies would be well rewarded. || Los visitantes vienen porque otro paso se ha cerrado, y el puesto es el único cruce seguro. El comandante podría cobrar una tasa y sacar provecho, pero teme a las multitudes. Un aviso a la población más cercana para pedir provisiones sería bien recompensado.
They say a stranger at the post asks every soldier the same question: what is the worst thing you have seen? || Dicen que un forastero del puesto hace a cada soldado la misma pregunta: ¿qué es lo peor que viste? || He is a chronicler collecting accounts of the last war, and he writes them down carefully. The soldiers are glad to speak. But one story he heard names an officer who is now very senior, and the chronicler has begun to be watched. || Es un cronista que recoge relatos de la última guerra y los anota con cuidado. Los soldados hablan con gusto. Pero uno de los relatos que oyó nombra a un oficial que ahora ocupa un puesto muy alto, y han empezado a vigilar al cronista.
Travellers say the post has a visitor who comes every week, always on the same day, and always leaves at nightfall in a closed carriage. || Los viajeros dicen que el puesto recibe a un visitante cada semana, siempre el mismo día, y que siempre se va al anochecer en un coche cerrado. || The visitor is a noble lady who visits her imprisoned son, who is held at the post for a political offence. She has been told to keep the visits secret. The commander is sympathetic and bends the rules, which could cost him his post. || La visitante es una dama noble que visita a su hijo preso, retenido en el puesto por un delito político. Le han dicho que mantenga las visitas en secreto. El comandante simpatiza y flexibiliza las normas, lo que podría costarle el cargo.
They say the post has more visitors than soldiers, and that one of the visitors is giving orders. || Dicen que el puesto tiene más visitantes que soldados, y que uno de ellos da órdenes. || A senior officer in disguise is observing the garrison on behalf of the crown, and has come to see how the post would cope in an emergency. He will give his verdict within days, and the commander does not know. A good showing could save the post. || Un oficial superior disfrazado observa a la guarnición en nombre de la corona, y ha venido a ver cómo se las arreglaría el puesto en una emergencia. Dará su veredicto en unos días, y el comandante no lo sabe. Una buena actuación podría salvar el puesto.
A group of travellers camped outside the post last week and left a pile of strange bones that the soldiers will not touch. || Un grupo de viajeros acampó fuera del puesto la semana pasada y dejó un montón de huesos extraños que los soldados no quieren tocar. || The bones are from a large beast, and the travellers were hunters who left the remains as a courtesy to the post's cook. The soldiers' superstition has made a mountain of a meal. The beast was a bear that had been terrorising a nearby holding, and the hunters deserve thanks. || Los huesos son de una bestia grande, y los viajeros eran cazadores que dejaron los restos como cortesía para el cocinero del puesto. La superstición de los soldados ha convertido una comida en una montaña. La bestia era un oso que aterrorizaba una granja cercana, y los cazadores merecen agradecimiento.
"""


def extend(templates: tuple[HookTemplate, ...]) -> tuple[HookTemplate, ...]:
    growth = Growth(TEXT)
    grown = growth.grow(templates)
    made = (
        growth.new(
            "crime_moderate",
            CIVIL,
            when=(when("crime_rate", labels=("Moderate", "Average crime")),),
        ),
        growth.new(
            "wealth_average",
            kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY),
            when=(when("wealth", labels=("Average",)),),
        ),
        growth.new("wealth_prosperous", CIVIL, when=(when("wealth", labels=("Prosperous",)),)),
        growth.new(
            "attitude_neutral", CIVIL, when=(when("attitude", labels=("Neutral", "Professional")),)
        ),
        growth.new(
            "law_strong",
            CIVIL,
            when=(
                when(
                    "law_enforcement",
                    labels=(
                        "Strong",
                        "Organized guard",
                        "Professional guard",
                        "Well-equipped guard",
                        "Elite guard",
                        "Extensive guard",
                        "Army garrison",
                        "Professional city watch",
                    ),
                ),
            ),
        ),
        growth.new(
            "leader_charismatic",
            kinds(T.VILLAGE),
            when=(when("leadership", labels=("Charismatic leader",)),),
        ),
        growth.new(
            "leader_merchant",
            kinds(T.TRADING_POST),
            when=(when("leadership", labels=("Merchant prince",)),),
        ),
        growth.new(
            "fort_trade_control",
            kinds(T.FORTIFICATION),
            when=(when("purpose", labels=("Trade Control",)),),
        ),
        growth.new(
            "fort_visitors",
            kinds(T.FORTIFICATION),
            when=(when("visitor_flow", labels=("High", "Moderate")),),
        ),
    )
    growth.finish()
    return grown + made


# More variants of these templates, and new templates (appended, never edited)
PEOPLE = extend(PEOPLE)
