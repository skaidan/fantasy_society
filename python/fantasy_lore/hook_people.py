"""Hooks drawn from the people of the settlement: crime, law, wealth, attitude, visitors, rulers.

A hook that mentions the watch, a guard or a commander is tied to a ``law_enforcement`` or
``leadership`` label that guarantees one; the others speak only of what people do.
"""

from .hook_more_people import extend
from .hook_types import CIVIL, HookTemplate, hook, kinds, say, when
from .models import SettlementType as T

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

# Content version 4: more variants of these templates, and new templates (appended, never edited)
PEOPLE = extend(PEOPLE)
