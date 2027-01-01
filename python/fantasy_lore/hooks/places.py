"""Hooks drawn from landmarks, government buildings, regions, districts and fortifications.

The district hooks cite district names through slots (``{poor}``, ``{rich}``, ``{empty}``,
``{twin}``). A slot never opens a sentence and is never preceded by "de", "a", "y" or "o" in
Spanish, so the article of a rolled name ("el puerto") needs no contraction or agreement.
"""

from random import Random

from ..i18n import Language, district_name, lower_first
from ..models import CapitalDetails, District, Settlement
from ..models import SettlementType as T
from ..places import ROLLED
from .growth import Growth
from .templates import HookTemplate, Slots, hook, kinds, say, when


def _mid_name(district: District, language: Language) -> str:
    """The name inside a sentence: "the Harbor" / "el puerto"; a map name stays as written."""
    name = district_name(district, language)
    if district.id is not None or district.name not in ROLLED:
        return name
    if language is Language.EN:
        return f"the {name}"
    return f"{ROLLED[district.name][1].lower()} {lower_first(name)}"


def _both(district: District) -> dict[Language, str]:
    return {lang: _mid_name(district, lang) for lang in Language}


def _poor_and_rich(settlement: Settlement) -> tuple[list[District], list[District]]:
    poor = [d for d in settlement.districts if d.character == "Poor"]
    rich = [d for d in settlement.districts if d.character == "Rich"]
    return poor, rich


def _has_poor_and_rich(settlement: Settlement) -> bool:
    poor, rich = _poor_and_rich(settlement)
    return bool(poor and rich)


def _poor_rich_slots(settlement: Settlement, rng: Random) -> Slots:
    poor, rich = _poor_and_rich(settlement)
    a, b = _both(rng.choice(poor)), _both(rng.choice(rich))
    return {lang: {"poor": a[lang], "rich": b[lang]} for lang in Language}


def _empty(settlement: Settlement) -> list[District]:
    return [d for d in settlement.districts if d.inhabitants == 0]


def _empty_slots(settlement: Settlement, rng: Random) -> Slots:
    names = _both(rng.choice(_empty(settlement)))
    return {lang: {"empty": names[lang]} for lang in Language}


def _twins(settlement: Settlement) -> list[District]:
    names = [d.name for d in settlement.districts]
    return [d for d in settlement.districts if names.count(d.name) > 1]


def _twin_slots(settlement: Settlement, rng: Random) -> Slots:
    district = rng.choice(_twins(settlement))
    return {lang: {"twin": district_name(district, lang)} for lang in Language}


def _regions(settlement: Settlement) -> int:
    details = settlement.details
    return details.regions_influenced if isinstance(details, CapitalDetails) else 0


PLACES: tuple[HookTemplate, ...] = (
    # -- landmarks -----------------------------------------------------------------------------
    hook(
        "land_theater",
        kinds(T.CITY, T.CAPITAL),
        say(
            "The actors say last night's play had a scene nobody wrote, and the audience wept.",
            "Los actores dicen que la función de anoche tuvo una escena que nadie escribió, y "
            "el público lloró.",
            "A playwright smuggles a dangerous truth into performances as an unscripted scene: "
            "an accusation against a powerful local. The powerful want it stopped and have "
            "sent men to find the author. Hide the playwright, or help to silence the play.",
            "Un dramaturgo cuela una verdad peligrosa en las funciones como escena "
            "improvisada: una acusación contra un poderoso del lugar. Los poderosos quieren "
            "que pare y han enviado a hombres a buscar al autor. Se puede esconder al "
            "dramaturgo, o ayudar a acallar la obra.",
        ),
        when=(when("landmarks", labels=("Theater",)),),
    ),
    hook(
        "land_library",
        kinds(T.CITY, T.CAPITAL),
        say(
            "A shelf of the library is rearranged every night, and the librarians swear they "
            "have not touched it.",
            "Una estantería de la biblioteca amanece reordenada cada noche, y los bibliotecarios "
            "juran que no la han tocado.",
            "A scholar who was banned from the library slips in at night and leaves coded "
            "messages for allies in the order of the books; the order points to a stolen "
            "manuscript. Catch the scholar, or join the chase for the manuscript.",
            "Un erudito al que vetaron la entrada se cuela de noche y deja mensajes cifrados "
            "a sus aliados en el orden de los libros; ese orden señala un manuscrito robado. "
            "Se puede atrapar al erudito, o unirse a la búsqueda del manuscrito.",
        ),
        when=(when("landmarks", labels=("Library", "Great Library")),),
    ),
    hook(
        "land_bridges",
        kinds(T.CITY),
        say(
            "People say the third arch of the oldest bridge sings when a liar crosses it.",
            "La gente dice que el tercer arco del puente más viejo canta cuando lo cruza un "
            "mentiroso.",
            "The song is wind through a crack that widens every season. The engineer who "
            "measured it has been ignored for a year. The bridge will fail soon, with a crowd on "
            "it, unless someone acts; the repairs need stone that a guild withholds for a price.",
            "El canto es el viento en una grieta que se ensancha cada temporada. Al ingeniero "
            "que la midió lo ignoran desde hace un año. El puente cederá pronto, con gente "
            "encima, si nadie hace nada; la reparación necesita piedra que un gremio retiene "
            "para cobrarla cara.",
        ),
        when=(when("landmarks", labels=("Bridges",)),),
    ),
    hook(
        "land_temple",
        kinds(T.CITY, T.CAPITAL),
        say(
            "The priests have stopped the evening song at the great temple without a word of "
            "explanation.",
            "Los sacerdotes han suspendido el canto vespertino del gran templo sin dar "
            "explicación alguna.",
            "One priest found that the offerings are being siphoned and the rest agreed to "
            "fall silent until the thief confesses. The thief is among them and is growing "
            "desperate. Find out who, before the silence becomes a scandal or a crime.",
            "Un sacerdote descubrió que se desvían las ofrendas y los demás acordaron "
            "callar hasta que el ladrón confiese. El ladrón está entre ellos y se desespera. "
            "Hay que averiguar quién es antes de que el silencio acabe en escándalo o en delito.",
        ),
        when=(when("landmarks", labels=("Grand Temple", "Central Temple")),),
    ),
    hook(
        "land_harbor",
        kinds(T.CAPITAL),
        say(
            "Dockers say a ship berthed last week with every crate empty, and the captain "
            "was paid for the full cargo.",
            "Los estibadores dicen que la semana pasada atracó un barco con todos los cajones "
            "vacíos, y que al capitán le pagaron la carga entera.",
            "The cargo vanished at sea, taken by the captain's partners. The owner arrives at "
            "the end of the week and the captain needs a scapegoat. Find the cargo, or the "
            "partners, or let the blame fall on whoever is handy.",
            "La carga desapareció en el mar, robada por los socios del capitán. El dueño llega "
            "a finales de semana y el capitán necesita un cabeza de turco. Se puede buscar la "
            "carga, o a los socios, o dejar que la culpa recaiga en quien esté a mano.",
        ),
        when=(when("landmarks", labels=("Harbor Complex",)),),
    ),
    # -- government buildings ------------------------------------------------------------------
    hook(
        "gov_treasury",
        kinds(T.CAPITAL),
        say(
            "Clerks say the treasury's count is right to the last coin, and that is exactly "
            "what worries them.",
            "Los escribientes dicen que las cuentas de la tesorería cuadran hasta la última "
            "moneda, y eso es justo lo que les inquieta.",
            "A forger balances the books every night with coin borrowed from a banking house "
            "that now owns the debt. Any audit would reveal it. The forger wants out and "
            "will name the bankers if protected.",
            "Un falsificador cuadra los libros cada noche con dinero prestado por una casa de "
            "banca, que ahora lo tiene en sus manos. Cualquier auditoría lo revelaría. El "
            "falsificador quiere salirse y nombrará a los banqueros si lo protegen.",
        ),
        when=(when("government_buildings", labels=("Treasury",)),),
    ),
    hook(
        "gov_courts",
        kinds(T.CAPITAL),
        say(
            "Three verdicts this month were written before the hearing, and the clerks have "
            "noticed the same ink.",
            "Tres sentencias de este mes se escribieron antes de la vista, y los escribanos "
            "han notado que la tinta es la misma.",
            "A bribed clerk drafts verdicts in advance. One of them condemns an innocent person "
            "who is to be heard tomorrow. The clerk wants to confess but is watched. Get "
            "the clerk out and the verdict stands unproven; leave and an innocent pays.",
            "Un escribano sobornado redacta las sentencias por adelantado. Una de ellas condena "
            "a un inocente al que mañana tienen que oír. El escribano quiere confesar, pero lo "
            "vigilan. Si se le saca de allí, la sentencia queda sin probar; si se le deja, "
            "pagará un inocente.",
        ),
        when=(when("government_buildings", labels=("Courts of Law",)),),
    ),
    # -- regions -------------------------------------------------------------------------------
    hook(
        "regions_many",
        kinds(T.CAPITAL),
        say(
            "Couriers from the outer regions arrive every day, and each asks the same "
            "question: who is really giving the orders now?",
            "Cada día llegan mensajeros de las regiones lejanas, y todos hacen la misma "
            "pregunta: ¿quién da realmente las órdenes ahora?",
            "A senior clerk has been issuing orders under the seal for months because the "
            "court's decisions stall. Some regions suspect, and one governor is raising an "
            "auditing force. Bring the clerk into the open, or help hide the gap.",
            "Un escribiente mayor lleva meses dando órdenes bajo el sello porque las "
            "decisiones de la corte se atascan. Algunas regiones sospechan, y un gobernador "
            "reúne una fuerza auditora. Se puede sacar al escribiente a la luz, o ayudar a "
            "tapar el vacío.",
        ),
        sources=("regions_influenced",),
        check=lambda s: _regions(s) >= 5,
    ),
    hook(
        "regions_few",
        kinds(T.CAPITAL),
        say(
            "The few regions that obey this capital have all sent the same polite letter, and "
            "nobody will say what it says.",
            "Las pocas regiones que obedecen a esta capital han enviado la misma carta "
            "cortés, y nadie dice qué contiene.",
            "The letters announce a league that will break away at the end of the year. Officials "
            "scramble to offer concessions, but one would rather provoke the break to justify "
            "force. Support the concessions, or the hawk, or warn the league's leaders.",
            "Las cartas anuncian una liga que se separará a final de año. Los funcionarios "
            "corren a ofrecer concesiones, pero uno preferiría provocar la ruptura para "
            "justificar la fuerza. Cabe apoyar las concesiones o al halcón, o avisar a los "
            "líderes de la liga.",
        ),
        sources=("regions_influenced",),
        check=lambda s: _regions(s) <= 3,
    ),
    # -- districts -----------------------------------------------------------------------------
    hook(
        "dist_poor_rich",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "They say that in {poor} the lamps go out an hour earlier than in {rich}, and that "
            "it is no accident.",
            "Dicen que en {poor} las lámparas se apagan una hora antes que en {rich}, y que "
            "no es casualidad.",
            "A clerk in the pay of the rich households diverts the money meant to light "
            "{poor} toward {rich}. The dark has begun to cover robberies. Expose the clerk "
            "and the rich turn their influence on you; or pay for light yourselves.",
            "Un escribiente a sueldo de las casas ricas desvía el dinero que debía iluminar "
            "{poor} hacia {rich}. La oscuridad ha empezado a tapar robos. Si se denuncia al "
            "escribiente, los ricos volverán su influencia contra los denunciantes; o se "
            "puede pagar la luz por cuenta propia.",
        ),
        say(
            "People from {poor} swear that every night a covered cart carries something from "
            "there to {rich}, and comes back empty.",
            "Los vecinos que viven en {poor} juran que cada noche un carro cubierto lleva algo "
            "desde allí hasta {rich}, y vuelve vacío.",
            "The cart carries pawned heirlooms: a lender in {rich} has been buying up what "
            "families in {poor} pawned and will sell the lot to a collector from abroad. The "
            "families could still redeem the key pieces, but not at that price. Recover them, "
            "or let them go.",
            "El carro lleva objetos empeñados: un prestamista que vive en {rich} compra lo que "
            "empeñaron las familias que viven en {poor} y venderá todo a un coleccionista "
            "extranjero. Las "
            "familias aún podrían rescatar las piezas clave, pero no a ese precio. Se pueden "
            "recuperar, o dejar que se vayan.",
        ),
        sources=("districts",),
        check=_has_poor_and_rich,
        slots=_poor_rich_slots,
    ),
    hook(
        "dist_empty",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "Nobody lives in {empty}, yet people swear they see a light in a window every evening.",
            "En {empty} no vive nadie, y aun así la gente jura que cada tarde se ve luz en "
            "una ventana.",
            "A group of exiles hides there, kept off the records by clerks who write down zero "
            "inhabitants for a bribe. The next count will find them. Help them leave, "
            "shelter them, or turn them in.",
            "Un grupo de desterrados se esconde allí, borrado de los registros por unos "
            "escribientes que anotan cero habitantes a cambio de un soborno. El próximo "
            "recuento los hallará. Cabe ayudar a los desterrados a marcharse, darles cobijo o "
            "entregarlos.",
        ),
        sources=("districts",),
        check=lambda s: bool(_empty(s)),
        slots=_empty_slots,
    ),
    hook(
        "dist_twin",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            'Two districts are both called "{twin}", and letters keep going to the wrong one.',
            "Dos distritos se llaman igual, «{twin}», y las cartas siguen llegando al equivocado.",
            "A lawyer's clerk exploits the confusion: summonses delivered to the wrong "
            "district let him claim lapsed rights over houses. One family has already lost its "
            "home. Prove the mix-up and the sale is undone, but the clerk's masters will not "
            "forgive it.",
            "Un pasante de abogado se aprovecha del lío: las citaciones entregadas en el "
            "distrito equivocado le permiten reclamar derechos caducados sobre casas. Una "
            "familia ya ha perdido la suya. Si se prueba la confusión, la venta se anula, pero "
            "los patronos del pasante no lo perdonarán.",
        ),
        sources=("districts",),
        check=lambda s: bool(_twins(s)),
        slots=_twin_slots,
    ),
    # -- fortifications ------------------------------------------------------------------------
    hook(
        "fort_morale_low",
        kinds(T.FORTIFICATION),
        say(
            "Night sentries are swapping shifts for a price, and some pay with their boots.",
            "Los centinelas de noche se venden los turnos, y algunos pagan con sus botas.",
            "The garrison has not been paid and a sergeant runs a black market of shifts. "
            "Three soldiers plan to desert with the weapons. Pay them, punish them, or take "
            "over the guard duty yourselves and learn who else is in on it.",
            "La guarnición no cobra y un sargento lleva un mercado negro de turnos. Tres "
            "soldados planean desertar con las armas. Cabe pagar a los tres, castigarlos o "
            "hacerse cargo de la guardia y descubrir quién más está metido.",
        ),
        say(
            "Soldiers swear they hear their dead comrades calling their names out in the dark "
            "at dusk.",
            "Los soldados juran que al atardecer oyen a sus camaradas muertos llamarlos por su "
            "nombre desde la oscuridad.",
            "A deserter hides close to the fort and calls softly to ask for food. The garrison "
            "thinks it the dead, and morale sinks. A captain would hang him. Feed him and keep "
            "him quiet, or end the haunting by showing the garrison the truth.",
            "Un desertor se esconde cerca del fuerte y llama en voz baja para pedir comida. La "
            "guarnición cree que son los muertos, y la moral se hunde. Un capitán lo "
            "ahorcaría. Cabe dar de comer al desertor y mantenerlo callado, o romper el hechizo "
            "enseñando la verdad a la guarnición.",
        ),
        when=(when("morale", labels=("Low",)),),
    ),
    hook(
        "fort_morale_high",
        kinds(T.FORTIFICATION),
        say(
            "The garrison sings at every drill, and it is said nobody has asked for leave in a "
            "year.",
            "La guarnición canta en cada instrucción, y se dice que hace un año que nadie pide "
            "permiso.",
            "They are loyal to a charismatic officer who is being recalled, and they will "
            "mutiny rather than lose him. The recall is a trap, or the officer is guilty of "
            "something the soldiers do not know. Learn which before the order arrives.",
            "Son leales a un oficial carismático al que van a llamar de vuelta, y se amotinarán "
            "antes de perderlo. La llamada es una trampa, o el oficial es culpable de algo que "
            "los soldados ignoran. Hay que averiguar cuál de las dos antes de que llegue la "
            "orden.",
        ),
        when=(when("morale", labels=("Excellent",)),),
    ),
    hook(
        "fort_condition_poor",
        kinds(T.FORTIFICATION),
        say(
            "Soldiers joke that the fort will fall before the enemy arrives, and someone "
            "scratches dates into the cracked stones.",
            "Los soldados bromean con que el fuerte caerá antes de que llegue el enemigo, y "
            "alguien rasca fechas en las piedras agrietadas.",
            "The dates count the weeks to a collapse that the engineer predicted. Funds for "
            "repairs went to the commander's own comforts, and an inspection is due. The "
            "engineer wants the repairs; the commander wants silence. Back either, or "
            "evacuate quietly.",
            "Las fechas cuentan las semanas que faltan para un derrumbe que predijo el "
            "ingeniero. El dinero de las reparaciones fue a las comodidades de quien manda, y "
            "se espera una inspección. El ingeniero quiere reparar; quien manda, silencio. "
            "Se puede apoyar a uno u otro, o evacuar en silencio.",
        ),
        when=(when("condition", labels=("Poor",)),),
    ),
    hook(
        "fort_prison",
        kinds(T.FORTIFICATION),
        say(
            "The jailers say the prisoner in the deepest cell is fed twice a day and still "
            "grows thinner.",
            "Los carceleros dicen que al preso de la celda más honda le dan de comer dos "
            "veces al día y aun así adelgaza.",
            "A guard feeds a second prisoner, an innocent that a magistrate wants hidden, "
            "smuggled into the same cell. The second prisoner knows too much, and the "
            "magistrate's rivals are searching. Free both, keep the secret, or deliver the "
            "second.",
            "Un guardia da de comer a un segundo preso, un inocente al que un magistrado "
            "quiere ocultar, metido a escondidas en la misma celda. El segundo preso sabe "
            "demasiado, y los rivales del magistrado lo buscan. Se puede liberar a ambos, "
            "guardar el secreto o entregar al segundo.",
        ),
        when=(when("purpose", labels=("Prisoner Holding",)),),
    ),
    hook(
        "fort_border",
        kinds(T.FORTIFICATION),
        say(
            "The sentries say the far horizon has been quiet for months, and the quiet is "
            "worse than the noise.",
            "Los centinelas dicen que el horizonte lleva meses en calma, y que la calma es "
            "peor que el ruido.",
            "The enemy they watch has been negotiating with the commander's superiors, who "
            "mean to sell the fort's role. Orders to withdraw are coming, and the commander "
            "hides them. Warn the garrison, or help the commander slip away first.",
            "El enemigo al que vigilan negocia con los superiores de quien manda, que piensan "
            "vender el papel del fuerte. Llegarán órdenes de retirada, y quien manda las "
            "oculta. Se puede avisar a la guarnición, o ayudar a quien manda a escabullirse "
            "antes.",
        ),
        when=(when("purpose", labels=("Border Defense", "Strategic Position", "Outpost")),),
    ),
    hook(
        "fort_resources",
        kinds(T.FORTIFICATION),
        say(
            "The soldiers guard something nobody will name, and the last wagon left under a "
            "tarpaulin.",
            "Los soldados custodian algo que nadie nombra, y el último carro salió bajo una lona.",
            "What they guard is already gone: thieves emptied the store months ago, and the "
            "garrison watches an empty building to hide the loss until the next audit. Find "
            "the thieves quietly, or the audit will find the soldiers.",
            "Lo que custodian ya no está: unos ladrones vaciaron el almacén hace meses, y la "
            "guarnición vigila un edificio vacío para ocultar la pérdida hasta la próxima "
            "auditoría. Hay que dar con los ladrones en silencio, o la auditoría dará con los "
            "soldados.",
        ),
        when=(when("purpose", labels=("Resource Protection",)),),
    ),
)


# The rumours about landmarks, government, districts and forts.
#
# Every line of ``TEXT`` is one variant, rumour and truth in English and in Spanish (see
# ``hooks.growth``). The district hooks cite a district through a slot (``{poor}``, ``{rich}``,
# ``{empty}``, ``{twin}``) that never opens a sentence and is never preceded by "de", "a", "y"
# or "o" in Spanish, as in ``hooks.places``.

TEXT = """
== land_theater
The stagehands say the trapdoor beneath the stage has been oiled by someone, and the company swears it was not them. || Los tramoyistas dicen que alguien ha engrasado la trampilla bajo el escenario, y la compañía jura que no fue ella. || A young understudy has been using the trapdoor to slip out unnoticed to meet a patron who will not be seen at the theatre. The patron promises a leading role in return for information about the company's finances. The understudy is torn and would welcome advice. || Un joven suplente ha estado usando la trampilla para escabullirse sin ser visto y reunirse con un mecenas que no quiere dejarse ver en el teatro. El mecenas promete un papel principal a cambio de datos sobre las finanzas de la compañía. El suplente está dividido y agradecería un consejo.
They say a play is about to be staged that names a real family in the audience, and the family has sent a messenger to the theatre door. || Dicen que se va a representar una obra que nombra a una familia real del público, y la familia ha enviado a un mensajero a la puerta del teatro. || The play is a harmless comedy, but the playwright has put in a joke that touches a real scandal, and he is waiting to see who flinches. His aim is to find the culprit of a theft in the company. The family is innocent, but its pride is hurt. || La obra es una comedia inofensiva, pero el autor ha metido una broma que roza un escándalo real, y espera a ver quién se sobresalta. Su objetivo es hallar al culpable de un robo en la compañía. La familia es inocente, pero su orgullo está herido.
It is said that a costume in the wardrobe fits whoever wears it, and that the last three players who wore it have all fallen in love. || Se dice que un traje del vestuario le sienta bien a quien se lo pone, y que los tres últimos actores que lo llevaron se han enamorado. || The costume is only a clever design with a wide seam, and the love affairs are coincidence and a particular director's habit of casting them opposite each other. But a jealous spouse has begun to blame the costume and plans to destroy it. || El traje es solo un diseño ingenioso con una costura ancha, y los romances son coincidencia y la costumbre de cierto director de emparejarlos en escena. Pero un cónyuge celoso ha empezado a culpar al traje y planea destruirlo.
Audience members say that a single seat in the front row is always empty, and that nobody is willing to sit in it. || Los espectadores dicen que un solo asiento de la primera fila está siempre vacío, y que nadie quiere sentarse en él. || The seat was reserved for a critic whose bad review ruined a company, and the manager keeps it empty as a warning to critics. A newcomer who sits there will be seen as a critic and treated either with great courtesy or great hostility. || El asiento se reservó para un crítico cuya mala reseña arruinó a una compañía, y el director lo mantiene vacío como advertencia a los críticos. Un recién llegado que se siente allí será tomado por crítico y tratado con gran cortesía o con gran hostilidad.
The company says a famous actor has asked to join them under another name, and the manager has said yes without asking why. || La compañía dice que un famoso actor ha pedido unirse a ella con otro nombre, y el director ha dicho que sí sin preguntar por qué. || The actor is fleeing a debt and a scandal and believes the company is a safe place to hide. The manager has guessed and says nothing, because the company needs a draw. The actor's creditors are on the road. When they arrive, the company will have to choose. || El actor huye de una deuda y de un escándalo y cree que la compañía es un lugar seguro donde esconderse. El director lo ha adivinado y calla, porque la compañía necesita un reclamo. Los acreedores del actor vienen de camino. Cuando lleguen, la compañía tendrá que elegir.

== land_library
The librarians say a reader has been requesting a book that is not in the catalogue, and that the request comes in a different hand each time. || Los bibliotecarios dicen que un lector pide un libro que no figura en el catálogo, y que cada vez la petición viene con distinta letra. || A secret society of scholars uses the request as a signal, to arrange meetings in the stacks. The book itself is a code word. The librarians are not part of it, and one of them has begun to eavesdrop. The society wants only to be left alone. || Una sociedad secreta de eruditos usa la petición como señal, para concertar reuniones entre las estanterías. El libro es una palabra clave. Los bibliotecarios no forman parte de ella, y uno ha empezado a escuchar a escondidas. La sociedad solo quiere que la dejen en paz.
They say a page was cut from the oldest register in the library, and that the cut is clean and was made with a surgeon's blade. || Dicen que cortaron una página del registro más antiguo de la biblioteca, y que el corte es limpio y se hizo con una hoja de cirujano. || The page recorded the ownership of a piece of land, and the thief is a lawyer paid by the present holder, who has no real title. The page was copied by a clerk years ago, and the copy survives in a private collection. A search could restore the proof. || La página registraba la propiedad de unas tierras, y el ladrón es un abogado pagado por el actual poseedor, que no tiene título real. Un escribiente copió la página hace años, y la copia sobrevive en una colección privada. Una búsqueda podría devolver la prueba.
It is said that the library's cat has been seen carrying a small key in its mouth, and that the head librarian has begun to follow it. || Se dice que el gato de la biblioteca ha sido visto con una llavecita en la boca, y que la bibliotecaria jefe ha empezado a seguirlo. || The cat took the key from a drawer and hid it in a niche, because it likes the shiny thing. The key opens a cabinet with the library's most valuable manuscripts, and a thief had planned to steal it that very night. The cat has foiled him by accident. || El gato sacó la llave de un cajón y la escondió en un nicho, porque le gusta lo brillante. La llave abre un armario con los manuscritos más valiosos de la biblioteca, y un ladrón pensaba robarla esa misma noche. El gato lo ha frustrado sin querer.
Students say that a section of the library has been closed for repairs, but no workers have been seen, and the sound of someone reading aloud comes through the door. || Los estudiantes dicen que se ha cerrado una sección de la biblioteca por reparaciones, pero no se ha visto a ningún obrero, y a través de la puerta llega el sonido de alguien que lee en voz alta. || A blind scholar was given permission to use the closed room to dictate his memoirs to a scribe, and the closure is a courtesy to give them quiet. The memoirs contain a number of uncomfortable truths about important people, and a few already know. || A un erudito ciego se le permitió usar la sala cerrada para dictar sus memorias a un escriba, y el cierre es una cortesía para darles tranquilidad. Las memorias contienen varias verdades incómodas sobre gente importante, y unos pocos ya lo saben.
They say a map of the region has been checked out for two years and the borrower will not return it, and that the library has stopped asking. || Dicen que un mapa de la región lleva dos años prestado y el prestatario no lo devuelve, y que la biblioteca ha dejado de reclamarlo. || The borrower is a mapmaker who is making corrections and has become obsessed, and the library is secretly funding his work. If the map is completed, it will be the best in the region. A rival has offered him more and is courting him. || El prestatario es un cartógrafo que hace correcciones y se ha obsesionado, y la biblioteca financia en secreto su trabajo. Si el mapa se termina, será el mejor de la región. Un rival le ha ofrecido más y lo corteja.

== land_bridges
Folk say a stone is missing from the parapet of the oldest bridge, and that whoever sits in the gap is blessed by a year of luck. || La gente dice que falta una piedra en el parapeto del puente más viejo, y que quien se sienta en el hueco tiene un año de suerte. || The stone was stolen by a mason who wanted a sample of the ancient work, and a few lovers have started to use the gap as a seat, believing the story. The gap is a hazard: the parapet is weak and could fail. The bridge-keeper has noticed and is worried. || La piedra la robó un cantero que quería una muestra de la obra antigua, y unos cuantos enamorados han empezado a usar el hueco como asiento, creyendo la historia. El hueco es un peligro: el parapeto es débil y podría ceder. El guardián del puente lo ha notado y está preocupado.
They say a toll-keeper on the great bridge has been letting some people pass free, and that they are always the same sort. || Dicen que un recaudador del gran puente deja pasar gratis a ciertas personas, y que siempre son del mismo tipo. || The free passers are the poor, and he pays their tolls out of his own pocket. He is silently ruining himself. A kind patron who learned of it could take over the burden, and the toll-keeper would be mortified to be thanked. || Los que pasan gratis son los pobres, y él paga sus peajes de su propio bolsillo. Se arruina en silencio. Un mecenas amable que lo supiera podría hacerse cargo de la carga, y al recaudador le daría vergüenza que le dieran las gracias.
It is said that a boy fishing under the second arch pulled up a lead box, and that the box is humming. || Se dice que un chico que pescaba bajo el segundo arco sacó una caja de plomo, y que la caja zumba. || The box is full of bees, and the humming is the hive. A beekeeper hid it under the bridge to keep it from a thief. The honey is valuable. The beekeeper is now looking for the boy, to give him a reward and get the hive back. || La caja está llena de abejas, y el zumbido es la colmena. Un colmenero la escondió bajo el puente para librarla de un ladrón. La miel es valiosa. El colmenero busca ahora al chico, para darle una recompensa y recuperar la colmena.
They say lights appear under the bridge at midnight, and that those who look down see a ring of figures gathered round a fire. || Dicen que bajo el puente aparecen luces a medianoche, y que quien mira hacia abajo ve un círculo de figuras reunidas alrededor de una hoguera. || The figures are homeless people sheltering from the cold, and the fire is hidden to avoid being moved on. Among them is a former officer of rank who has lost everything and keeps order. A few coins and a blanket would be gratefully received. || Las figuras son personas sin hogar que se resguardan del frío, y la hoguera está oculta para evitar que las echen. Entre ellas hay un antiguo militar de rango que lo ha perdido todo y mantiene el orden. Unas monedas y una manta serían recibidas con gratitud.
It is said that the new bridge was built with a stone from the old one, and that the old one has been missing a foundation ever since. || Se dice que el puente nuevo se construyó con una piedra del viejo, y que el viejo ha carecido de cimiento desde entonces. || The old bridge is sound but a mason has been quietly removing stones for profit. The stones form part of an old ledge that holds the foundation, and removing more would bring the arch down. The mason is not malicious, only short-sighted and in debt. || El puente viejo está sano pero un cantero ha estado retirando piedras en silencio para sacar provecho. Las piedras forman parte de un viejo reborde que sostiene el cimiento, y quitar más haría caer el arco. El cantero no es malicioso, solo corto de vista y endeudado.

== land_temple
They say the great doors of the temple were found open at dawn, and nothing was taken, but a single candle had been moved to the centre. || Dicen que las grandes puertas del templo aparecieron abiertas al alba, y que no se llevaron nada, pero una vela había sido colocada en el centro. || A priest who has lost his faith opens the doors at night to sit in the silence, and moved the candle as a private gesture. He is troubled and would speak to someone discreet. The head of the temple suspects but has said nothing. || Un sacerdote que ha perdido la fe abre las puertas de noche para sentarse en el silencio, y movió la vela como un gesto privado. Está angustiado y hablaría con alguien discreto. El superior del templo lo sospecha pero no ha dicho nada.
It is said that the temple's relics have been counted three times this year, and each count finds one more than the last. || Se dice que las reliquias del templo se han contado tres veces este año, y cada recuento halla una más que el anterior. || A priest is adding forgeries to boost the temple's reputation and attract pilgrims. He thinks it harmless. Pilgrims bring money, but the forgeries will be found out eventually, and the scandal would be great. An honest sacristan may be the first to notice. || Un sacerdote añade falsificaciones para aumentar la fama del templo y atraer peregrinos. Lo cree inofensivo. Los peregrinos traen dinero, pero las falsificaciones acabarán descubriéndose, y el escándalo sería grande. Un sacristán honrado podría ser el primero en notarlo.
They say a beggar has taken up a place at the temple door and that every worshipper who gives him a coin has a good week. || Dicen que un mendigo se ha instalado en la puerta del templo y que todo fiel que le da una moneda tiene una buena semana. || The beggar is a former steward of a great house who watches the worshippers and passes useful tips to those who are kind. His luck is no magic but he is a shrewd observer. He is being watched by a rival, who wants his information. || El mendigo es un antiguo mayordomo de una gran casa que observa a los fieles y pasa consejos útiles a quienes son amables. Su suerte no es magia pero es un observador astuto. Un rival lo vigila, y quiere su información.
It is said that the temple choir has been practising a hymn nobody knows, in the cellar, with the doors closed. || Se dice que el coro del templo ensaya un himno que nadie conoce, en el sótano, con las puertas cerradas. || The hymn is a surprise composed by the choirmaster for a great feast, and he fears it will be stolen by a rival temple. He is jealous of his work. The choir is excited, and a spy among them could ruin the surprise. || El himno es una sorpresa compuesta por el maestro del coro para una gran fiesta, y teme que se lo robe un templo rival. Cela su obra. El coro está emocionado, y un espía entre ellos podría arruinar la sorpresa.
They say a donation of gold arrived last week from an unknown benefactor, and the temple council is quarrelling over what to do with it. || Dicen que la semana pasada llegó una donación de oro de un benefactor desconocido, y el consejo del templo discute qué hacer con ella. || The benefactor is a reformed criminal who hopes to buy forgiveness. The council fears that accepting would be seen as endorsing a past crime, and that refusing would be a cruelty. A wise elder could suggest using the gift for something that serves the poor. || El benefactor es un criminal arrepentido que espera comprar el perdón. El consejo teme que aceptar se interprete como aprobar un crimen pasado, y que rechazar sea una crueldad. Un anciano sabio podría sugerir usar el donativo para algo que sirva a los pobres.

== land_harbor
Dockers say a crate has sat unclaimed on the quay for a month, and that the harbour master has forbidden anyone to open it. || Los estibadores dicen que una caja lleva un mes sin que nadie la reclame en el muelle, y que el capitán del puerto ha prohibido abrirla. || The crate holds the possessions of a drowned sailor, and the harbour master is waiting for the next of kin out of respect. A relative has arrived but cannot prove the link, and a dishonest official has offered to help for a fee. A fair witness would settle it. || La caja contiene las pertenencias de un marinero ahogado, y el capitán del puerto espera a los parientes por respeto. Ha llegado un pariente pero no puede probar el parentesco, y un funcionario deshonesto le ha ofrecido ayuda a cambio de dinero. Un testigo justo lo resolvería.
They say that a ship has docked every night this week and left again before dawn, and that no crew ever comes ashore. || Dicen que cada noche de esta semana ha atracado un barco y se ha ido antes del alba, y que ninguna tripulación baja a tierra. || The ship is a smuggler's courier delivering sealed bags to a contact on the quay, and the crew stays aboard to avoid questions. The contact is a harbour clerk. The goods are untaxed spice. A customs officer is closing in and the clerk is nervous. || El barco es un correo de contrabandistas que entrega bolsas lacradas a un contacto del muelle, y la tripulación se queda a bordo para evitar preguntas. El contacto es un escribiente del puerto. Las mercancías son especias sin gravar. Un oficial de aduanas se acerca y el escribiente está nervioso.
It is said that the pilots who guide ships in have started to demand more, and that some captains have refused and run aground. || Se dice que los prácticos que guían a los barcos han empezado a exigir más, y que algunos capitanes se han negado y han encallado. || The pilots have formed a pact to raise their fees, and a few of them have been rigging the buoys to punish those who refuse. It is dangerous. A shipowner who was wrecked is gathering evidence. The harbour authorities are divided. || Los prácticos han formado un pacto para subir sus tarifas, y unos cuantos han manipulado las boyas para castigar a quienes se niegan. Es peligroso. Un armador que sufrió un naufragio reúne pruebas. Las autoridades del puerto están divididas.
They say a boy who swims in the harbour every morning has found a sunken chest, and has told no one but his dog. || Dicen que un chico que nada en el puerto cada mañana ha encontrado un cofre hundido, y no se lo ha dicho a nadie salvo a su perro. || The chest holds old charts and a few coins from a lost ship, and the boy is afraid that if he tells, it will be taken from him. A kind adult could help him retrieve it and ensure he is rewarded. The charts show a hazard the harbour does not know of. || El cofre guarda viejas cartas náuticas y unas monedas de un barco perdido, y el chico teme que si lo cuenta se lo quiten. Un adulto amable podría ayudarlo a recuperarlo y asegurar que lo recompensen. Las cartas muestran un peligro que el puerto ignora.
A stranger on the quay has been counting the ships that come in and go out, and writing the numbers in a book. || Un forastero en el muelle cuenta los barcos que entran y salen, y anota las cifras en un libro. || He is a spy for a foreign trade house trying to find out how much cargo passes through the harbour, and he has already sent several reports. He is cautious but not subtle. A harbour official who noticed him might trap him or turn him to serve the harbour's interest. || Es un espía de una casa comercial extranjera que intenta averiguar cuánta carga pasa por el puerto, y ya ha enviado varios informes. Es cauteloso pero no sutil. Un funcionario del puerto que lo notara podría atraparlo o convertirlo en un instrumento del interés del puerto.

== gov_treasury
Clerks say that the treasury has begun to receive coins that are warm to the touch, and nobody can say where they have come from. || Los escribientes dicen que la tesorería ha empezado a recibir monedas tibias al tacto, y nadie sabe de dónde vienen. || The coins are fresh from an illegal mint run by a forger who bribes the courier, and the warmth is from the striking. The forger is protected by an official in the treasury. Spotting the fresh edge on the coins would give it away. || Las monedas acaban de salir de una ceca ilegal que dirige un falsificador que soborna al correo, y el calor es del acuñado. El falsificador está protegido por un funcionario de la tesorería. Notar el canto fresco de las monedas lo delataría.
They say the treasurer's keys have been changed three times this season, and he now wears them on a chain round his neck. || Dicen que las llaves del tesorero se han cambiado tres veces esta temporada, y que ahora las lleva al cuello en una cadena. || The treasurer fears a theft from within and has changed the locks, but each time the new keys have been copied by a locksmith who is in league with a clerk. The clerk is skimming small amounts. A trap using marked coins would catch him. || El tesorero teme un robo desde dentro y ha cambiado las cerraduras, pero cada vez las llaves nuevas las ha copiado un cerrajero aliado con un escribiente. El escribiente se queda con pequeñas sumas. Una trampa con monedas marcadas lo atraparía.
It is said that a very old woman visits the treasury every year to collect a small payment, and nobody knows what it is for. || Se dice que una anciana visita cada año la tesorería para cobrar un pequeño pago, y nadie sabe por qué. || It is a pension granted to a servant of the founder's family centuries ago, passed down through the women of her line. The payment is small and the tradition is dear to the family. A new treasurer wants to end it as a waste, and the old woman has no defender. || Es una pensión concedida a una criada de la familia fundadora hace siglos, transmitida por las mujeres de su linaje. El pago es pequeño y la tradición es querida por la familia. Un nuevo tesorero quiere acabar con ella por inútil, y la anciana no tiene quien la defienda.
They say the treasury accounts do not match the sum of the taxes, and that a clerk who pointed this out has been given a long leave. || Dicen que las cuentas de la tesorería no coinciden con la suma de los impuestos, y que a un escribiente que lo señaló le han dado una larga licencia. || The difference is due to an old and honest accounting error that has compounded, and the clerk who found it is being sent away because the treasurer fears the embarrassment. The clerk is correct and has copied the figures. They could be shown to a trusted auditor. || La diferencia se debe a un viejo y honrado error contable que se ha ido acumulando, y al escribiente que lo halló lo apartan porque el tesorero teme la vergüenza. El escribiente tiene razón y ha copiado las cifras. Podrían mostrarse a un auditor de confianza.
A shipment of silver was guarded to the treasury with great show, and the clerks who weighed it say it was the wrong weight. || Un envío de plata fue escoltado hasta la tesorería con gran despliegue, y los escribientes que lo pesaron dicen que el peso no era el correcto. || The silver was diluted by the carriers, who sold some on the way and replaced it with lead. They are brothers and are afraid. The silver's original owner is a person of importance who will be angry. The carriers will confess to a mediator who promises leniency. || La plata la habían rebajado los transportistas, que vendieron una parte por el camino y la sustituyeron con plomo. Son hermanos y tienen miedo. El dueño original de la plata es una persona importante que se enfadará. Los transportistas confesarán a un mediador que les prometa clemencia.

== gov_courts
Litigants say the judge has begun to dismiss cases at the first hearing, and that every dismissed case concerns the same landowner. || Los litigantes dicen que el juez ha empezado a desestimar casos en la primera vista, y que todos los casos desestimados conciernen al mismo terrateniente. || The judge is being blackmailed over an old youthful indiscretion. He is a decent man in a hard position, and he hates what he is doing. If the blackmailer is identified and stopped, the judge will make amends. || Al juez lo chantajean por una vieja indiscreción de juventud. Es un hombre decente en una posición difícil, y detesta lo que hace. Si se identifica y se detiene al chantajista, el juez enmendará lo hecho.
They say a witness refused to swear on the book at the last trial, and the judge let the matter pass in silence. || Dicen que un testigo se negó a jurar sobre el libro en el último juicio, y el juez dejó pasar el asunto en silencio. || The witness belongs to a small group whose belief forbids oaths, and the judge, who is sympathetic, found a way to accept a plain statement. But a rival lawyer has noticed and plans to use it to have the verdict set aside. A skilled advocate could pre-empt this. || El testigo pertenece a un pequeño grupo cuya creencia prohíbe los juramentos, y el juez, que es comprensivo, halló modo de aceptar una declaración sencilla. Pero un abogado rival se ha dado cuenta y planea usarlo para anular el veredicto. Un defensor hábil podría adelantarse.
It is said that the scales carved above the court door have been turned the wrong way in the night. || Se dice que las balanzas talladas sobre la puerta del tribunal han sido giradas al revés durante la noche. || A mason repairing the carving by mistake reversed the scales, and the court is too embarrassed to say. Meanwhile the common people, who read it as an omen, have stopped bringing cases. A correction would restore confidence, but nobody wants to admit the error. || Un cantero que reparaba la talla invirtió las balanzas por error, y el tribunal está demasiado avergonzado para decirlo. Mientras tanto la gente común, que lo lee como presagio, ha dejado de presentar casos. Una corrección restauraría la confianza, pero nadie quiere admitir el error.
They say a court clerk has been seen copying a verdict by hand every evening, and that he keeps the copies in a hollow loaf. || Dicen que a un escribiente del tribunal lo ven copiar a mano un veredicto cada tarde, y que guarda las copias en una hogaza hueca. || He is preserving records of verdicts that have been quietly altered after the fact, to prove the changes. The alterations favour a powerful faction. He is scared and alone and would hand the copies to someone he can trust. || Conserva registros de veredictos que han sido alterados en silencio a posteriori, para probar los cambios. Las alteraciones favorecen a una facción poderosa. Está asustado y solo, y entregaría las copias a alguien de confianza.
A prisoner who was acquitted has refused to leave the cells, and says that he would rather stay. || Un preso que fue absuelto se ha negado a salir de las celdas, y dice que prefiere quedarse. || Outside, a powerful enemy is waiting to kill him, and he knows it. The court cannot hold him longer without cause. He would leave safely if someone arranged an escort or a disguise, and he would repay the help with what he knows. || Fuera lo espera un enemigo poderoso que quiere matarlo, y él lo sabe. El tribunal no puede retenerlo más sin motivo. Saldría a salvo si alguien le arreglara una escolta o un disfraz, y pagaría la ayuda con lo que sabe.

== regions_many
Messengers say the regions have begun to send their own envoys directly to one another, without passing through the capital. || Los mensajeros dicen que las regiones han empezado a enviar sus propios emisarios de una a otra, sin pasar por la capital. || The regions are organising a league to bargain together over taxes, and the envoys are preparing a joint petition. The capital's officials have not noticed. If they do, they will crack down. A prudent adviser could help the capital respond with concessions before it is too late. || Las regiones organizan una liga para negociar juntas los impuestos, y los emisarios preparan una petición conjunta. Los funcionarios de la capital no lo han notado. Si lo hacen, reprimirán. Un consejero prudente podría ayudar a la capital a responder con concesiones antes de que sea tarde.
They say a governor from the far east has been seen in the capital in disguise, and that he has been meeting with the ruler's rivals. || Dicen que a un gobernador del lejano este lo han visto en la capital disfrazado, y que se ha reunido con los rivales del gobernante. || The governor is not plotting but seeking protection: his region is threatened by a neighbour, and he is afraid to ask openly. He is willing to swear loyalty in return for aid. A discreet intermediary could arrange an audience, and the ruler would gain an ally. || El gobernador no conspira sino que busca protección: su región está amenazada por un vecino, y teme pedir abiertamente. Está dispuesto a jurar lealtad a cambio de ayuda. Un intermediario discreto podría arreglar una audiencia, y el gobernante ganaría un aliado.
It is said that the tax-rolls of three regions are identical, down to the last name, and that the clerks who compiled them are missing. || Se dice que los padrones de impuestos de tres regiones son idénticos, hasta el último nombre, y que los escribientes que los compilaron han desaparecido. || The clerks were bribed to copy one roll three times, to hide the real wealth of the regions from the capital. They fled when an audit was announced. The cheated treasury would pay to find them, and the regions would pay to keep them hidden. || A los escribientes los sobornaron para copiar tres veces un mismo padrón, y ocultar a la capital la riqueza real de las regiones. Huyeron al anunciarse una auditoría. La tesorería burlada pagaría por encontrarlos, y las regiones pagarían por mantenerlos ocultos.
They say that one region has stopped sending tribute and that the capital pretends not to notice. || Dicen que una región ha dejado de enviar tributo y que la capital finge no darse cuenta. || The capital is waiting for a good moment to react, and it is secretly gathering a force. The rebel region is led by an inexperienced governor who does not realise the scale of the threat. A message of warning, or an offer of mediation, could avert a war. || La capital espera un buen momento para reaccionar, y reúne una fuerza en secreto. La región rebelde está dirigida por un gobernador inexperto que no se da cuenta de la magnitud de la amenaza. Un mensaje de aviso, o una oferta de mediación, podría evitar una guerra.
It is said that a map of the regions has been redrawn and that two borders have moved without any decree. || Se dice que se ha vuelto a dibujar un mapa de las regiones y que dos fronteras se han movido sin decreto alguno. || A mapmaker was paid to move the lines by a landowner who stood to gain, and the new map has been circulated as official. The change is small but shifts the ownership of a river. The mapmaker is willing to confess if protected. || A un cartógrafo le pagó un terrateniente que salía ganando para mover las líneas, y el mapa nuevo ha circulado como oficial. El cambio es pequeño pero desplaza la propiedad de un río. El cartógrafo está dispuesto a confesar si se le protege.

== regions_few
The few regions that answer to this capital have begun to compete in sending gifts, and each gift is grander than the last. || Las pocas regiones que responden a esta capital han empezado a competir enviando regalos, y cada regalo es más grandioso que el anterior. || The regions are afraid of being the one abandoned, and the competition is ruinous. The capital's ruler enjoys it, but an adviser has noticed that the regions are running into debt. If one fails, the others will follow, and the capital will have nobody left. || Las regiones temen ser la abandonada, y la competición es ruinosa. Al gobernante de la capital le gusta, pero un consejero ha notado que las regiones se endeudan. Si una cae, las demás la seguirán, y la capital se quedará sin nadie.
They say a young prince has been sent to each region in turn to learn how to rule, and that none of them wants to host him. || Dicen que a un joven príncipe lo envían a cada región por turnos para aprender a gobernar, y que ninguna quiere hospedarlo. || The prince is charming but expensive and clumsy, and he has already offended a governor. The ruler's real purpose is to test the loyalty of the regions through the prince's reports. The prince is honest and has begun to see through it. He would like a friend. || El príncipe es encantador pero caro y torpe, y ya ha ofendido a un gobernador. El verdadero propósito del gobernante es poner a prueba la lealtad de las regiones mediante los informes del príncipe. El príncipe es honrado y ha empezado a verlo. Quisiera tener un amigo.
It is said that the capital has begun to recruit officials from outside the regions, and that the governors are alarmed. || Se dice que la capital ha empezado a reclutar funcionarios de fuera de las regiones, y que los gobernadores están alarmados. || The new officials are meant to loosen the governors' hold, and they are mostly capable. The governors have formed a quiet resistance. A neutral person who could mediate between the new officials and the governors would be valued by both. || Los nuevos funcionarios deben aflojar el control de los gobernadores, y en su mayoría son capaces. Los gobernadores han formado una resistencia discreta. Una persona neutral que mediara entre los nuevos funcionarios y los gobernadores sería apreciada por ambos.
They say that each of the few regions has quietly appointed a spy to watch the capital, and that the spies have started to meet. || Dicen que cada una de las pocas regiones ha nombrado en silencio a un espía para vigilar la capital, y que los espías han empezado a reunirse. || The spies are friends who share what they learn, and together they know more than the ruler. They are not plotting but are bored, and they are a dangerous tool in the wrong hands. A skilled recruiter could win them over, or an enemy could turn them against the capital. || Los espías son amigos que comparten lo que averiguan, y juntos saben más que el gobernante. No conspiran sino que se aburren, y son una herramienta peligrosa en malas manos. Un reclutador hábil podría ganárselos, o un enemigo volverlos contra la capital.
It is said that the capital's oldest law, never repealed, forbids any region from leaving, and that a clerk has found a loophole. || Se dice que la ley más antigua de la capital, nunca derogada, prohíbe que cualquier región se marche, y que un escribiente ha hallado un resquicio. || The loophole is real but the clerk is selling it, not using it, and is offering it to the highest bidder among the regions. The capital's lawyers have begun to suspect. It would be wise to secure the clerk before he sells to the wrong party. || El resquicio es real pero el escribiente lo vende, no lo usa, y lo ofrece al mejor postor entre las regiones. Los abogados de la capital han empezado a sospechar. Convendría asegurar al escribiente antes de que venda a la parte equivocada.

== dist_poor_rich
They say that in {poor} the bread is baked an hour earlier than in {rich}, and that those who go to buy it have noticed it is cheaper in the hour before dawn. || Dicen que en {poor} el pan se hornea una hora antes que en {rich}, y que quienes van a comprarlo han notado que es más barato en la hora previa al alba. || A baker who was driven out of {rich} by a guild bakes in secret in {poor} and sells to those who cannot afford the guild's prices. He is well-known and quietly protected by the poor. The guild has begun to ask where the cheap loaves come from. || Un panadero al que un gremio expulsó cuando trabajaba en {rich} hornea en secreto en {poor} y vende a quienes no pueden pagar los precios del gremio. Es muy conocido y los pobres lo protegen en silencio. El gremio ha empezado a preguntar de dónde salen los panes baratos.
People say that children from {poor} are being paid a copper to carry a message to {rich}, and that none of them can say who gives the coin. || La gente dice que a los niños que viven en {poor} les pagan una moneda de cobre por llevar un mensaje hasta {rich}, y que ninguno sabe decir quién da la moneda. || A scheming merchant in {rich} is using the children as couriers to pass bids and offers without being traced, and they know nothing of what they carry. The messages concern a plan to buy the lease of a whole street in {poor}. The children are in no danger, but the street's tenants are. || Un mercader intrigante que vive en {rich} usa a los niños como mensajeros para pasar ofertas y pujas sin que lo rastreen, y ellos nada saben de lo que llevan. Los mensajes se refieren a un plan para comprar el arrendamiento de toda una calle en {poor}. Los niños no corren peligro, pero sí los inquilinos de la calle.
Everyone says the best-kept secret in {rich} is a back door that opens onto {poor}, and that those who use it are never seen to leave. || Todos dicen que el secreto mejor guardado en {rich} es una puerta trasera que se abre hacia {poor}, y que quienes la usan nunca se ven salir. || The door is used by a household in {rich} that gives alms in secret, so as not to be praised, and by a few people from {poor} who come for work. It is a decent arrangement that a gossip is about to spoil. A word of discretion would protect it. || La puerta la usa una familia que vive en {rich} y da limosna en secreto, para no ser alabada, y unos pocos que vienen desde {poor} en busca de trabajo. Es un arreglo decente que un chismoso está a punto de estropear. Una palabra de discreción lo protegería.

== dist_empty
They say that in {empty} the doors have been taken from their hinges, and that the people who walk past hear singing from within. || Dicen que en {empty} han quitado las puertas de sus goznes, y que quienes pasan oyen cantar desde dentro. || A band of travelling players has made its winter quarters in {empty}, and the doors were removed to burn for warmth. The players are poor and honest, and rehearse at night. If they are given leave to stay, they will perform for the neighbourhood in return. || Una compañía de cómicos ambulantes ha instalado su cuartel de invierno en {empty}, y las puertas se quitaron para quemarlas y dar calor. Los cómicos son pobres y honrados, y ensayan de noche. Si se les permite quedarse, actuarán para el vecindario a cambio.
It is said that someone has been planting a garden in {empty}, in secret, and that vegetables have been appearing in the households nearby. || Se dice que alguien planta un huerto en {empty}, en secreto, y que aparecen verduras en los hogares cercanos. || An old woman who lost her home to a fire tends the garden, and she gives its produce to anyone who looks hungry. The owner of the land does not know. If it is found out, the garden will be dug up, and a quiet word to the owner might save it. || Una anciana que perdió su casa en un incendio cuida el huerto, y reparte lo que da a quien parece hambriento. El dueño del terreno no lo sabe. Si se descubre, arrancarán el huerto, y una palabra discreta al dueño podría salvarlo.
They say that a rich man has been seen buying every empty plot in {empty}, one by one, at a high price. || Dicen que a un hombre rico lo han visto comprar todos los solares vacíos que hay en {empty}, uno por uno, a precio alto. || He knows that a new road is to be built through {empty}, and expects to be paid handsomely by the authorities. The information came from a clerk who is now being paid to keep quiet. If the plan is made public, the owners will ask for more, and the rich man's gamble will fail. || Sabe que se va a abrir una nueva calzada por {empty}, y espera que las autoridades le paguen espléndidamente. La información vino de un escribiente al que ahora pagan para que calle. Si el plan se hace público, los propietarios pedirán más, y la apuesta del rico fracasará.

== dist_twin
They say the two districts called "{twin}" hold a joint festival each year, and nobody remembers which one is the original. || Dicen que los dos distritos llamados «{twin}» celebran juntos una fiesta cada año, y nadie recuerda cuál es el original. || The festival is a recent invention by a showman who wants to bring crowds, and the "ancient custom" is a hoax. The two districts have grown fond of it and quarrel over who should lead. A neutral organiser could earn the thanks of both. || La fiesta es un invento reciente de un feriante que quiere atraer multitudes, y la «antigua costumbre» es una invención. Los dos distritos le han tomado cariño y discuten por quién debe dirigirla. Un organizador neutral ganaría el agradecimiento de ambos.
It is said that a baker in one of the districts called "{twin}" has been delivering the bread of the other, and that the customers of both are confused. || Se dice que un panadero de uno de los distritos llamados «{twin}» ha estado repartiendo el pan del otro, y que los clientes de ambos están confundidos. || The baker is in love with a woman in the other district and uses the mistake as an excuse to see her. The two have begun to exchange letters. The families would object, but the confusion has given them cover. A kind intermediary could help. || El panadero está enamorado de una mujer del otro distrito y usa el error como excusa para verla. Los dos han empezado a intercambiar cartas. Las familias se opondrían, pero la confusión les ha dado cobertura. Un intermediario amable podría ayudar.
They say that a debtor owes a fortune to a man in one district called "{twin}", and that the debtor lives in the other and the collector keeps going to the wrong door. || Dicen que un deudor debe una fortuna a un hombre de un distrito llamado «{twin}», y que el deudor vive en el otro y el cobrador sigue yendo a la puerta equivocada. || The debtor knows and has been very quiet, hoping the collector never learns of the error. The collector is slow but stubborn. A neighbour who notices could blackmail the debtor, or warn him. || El deudor lo sabe y se ha mantenido muy callado, esperando que el cobrador nunca descubra el error. El cobrador es lento pero obstinado. Un vecino que lo note podría chantajear al deudor, o avisarle.

== fort_morale_low
The cooks say that the stew has been thinned for a month, and that the soldiers have begun to stare at the officers' table. || Los cocineros dicen que el guiso lleva un mes aguado, y que los soldados han empezado a mirar fijamente la mesa de los oficiales. || The quartermaster is selling part of the food on the side to pay a gambling debt. The soldiers' resentment is real and will soon turn to action. If the matter is exposed to the commander before a mutiny, the men will calm. || El intendente vende parte de la comida por su cuenta para pagar una deuda de juego. El resentimiento de los soldados es real y pronto se convertirá en acción. Si se informa al comandante antes de un motín, los hombres se calmarán.
They say that nobody has sung at the fort for a season, and that the old drummer sits alone each evening. || Dicen que nadie ha cantado en el fuerte durante una estación, y que el viejo tamborilero se sienta solo cada tarde. || The drummer is grieving the death of a young recruit who was his protégé, killed in a needless accident when an officer insisted on a dangerous drill. The men feel the same. A fair inquiry, or a memorial, would help. || El tamborilero llora la muerte de un joven recluta que era su protegido, muerto en un accidente innecesario cuando un oficial insistió en un ejercicio peligroso. Los hombres sienten lo mismo. Una investigación justa, o un monumento, ayudaría.
It is said that a soldier was found asleep on duty and was given the lightest punishment, and the other soldiers took it as a sign. || Se dice que a un soldado lo hallaron dormido de guardia y le dieron el castigo más leve, y los otros soldados lo tomaron como una señal. || The commander is losing his grip and does not dare to punish, for fear that the men will leave. Discipline is slipping. A stern but fair deputy could restore order, and the commander would be grateful. || El comandante pierde el control y no se atreve a castigar, por temor a que los hombres se vayan. La disciplina se relaja. Un segundo severo pero justo podría restaurar el orden, y el comandante se lo agradecería.

== fort_morale_high
The soldiers say they have not been so well fed in years, and a few suspect that someone is paying for it who does not want it known. || Los soldados dicen que no han comido tan bien en años, y unos cuantos sospechan que alguien lo paga sin querer que se sepa. || A rich widow in the nearby lands is sending supplies in memory of her son, who died at the fort, and has asked for no thanks. The commander has guessed and has kept it quiet to respect her wishes. The soldiers would like to honour her. || Una rica viuda de las tierras cercanas envía provisiones en memoria de su hijo, que murió en el fuerte, y no ha pedido agradecimiento. El comandante lo ha adivinado y lo ha callado para respetar sus deseos. A los soldados les gustaría honrarla.
They say a new officer has arrived who knows every man by name, and that the sergeants are sharpening their pencils to see how long it lasts. || Dicen que ha llegado un oficial nuevo que conoce a cada hombre por su nombre, y que los sargentos afilan sus lápices para ver cuánto dura. || The officer is a gifted leader who keeps a book of notes on each man, and he is truly interested. The sergeants are jealous but cannot find fault. A rival officer wants him moved for his own advancement. || El oficial es un líder de talento que lleva un libro de notas de cada hombre, y está de verdad interesado. Los sargentos sienten envidia pero no encuentran defectos. Un oficial rival quiere que lo trasladen para su propio ascenso.
It is said that the fort's soldiers have started a game that all play every evening, and that betting on it has grown fierce. || Se dice que los soldados del fuerte han comenzado un juego en el que participan todos cada tarde, y que las apuestas han crecido con fiereza. || The game is harmless but the betting has been taken up by a gambler from outside who pays in goods. He plans to hold the soldiers in debt. The commander enjoys the high spirits and has not noticed the danger. || El juego es inofensivo pero las apuestas las ha tomado un jugador de fuera que paga en mercancías. Planea endeudar a los soldados. Al comandante le gusta el buen ánimo y no ha notado el peligro.

== fort_condition_poor
The soldiers say the roof of the barracks leaks in the same three places each time it rains, and that they have started to place bets on which will be worst. || Los soldados dicen que el techo de los barracones gotea en los mismos tres sitios cada vez que llueve, y que han empezado a apostar por cuál será el peor. || The roof was repaired last year by a contractor who used poor timber and has since vanished with the payment. The commander knows and has asked for funds, with no answer. A courier who delivered the request in person might get a reply. || El techo lo reparó el año pasado un contratista que usó madera mala y desde entonces desapareció con el pago. El comandante lo sabe y ha pedido fondos, sin respuesta. Un correo que entregara la petición en persona podría obtener contestación.
They say a stretch of the outer works has collapsed in the night, and that the sentries claim not to have heard it. || Dicen que un tramo de las obras exteriores se ha derrumbado de noche, y que los centinelas aseguran no haberlo oído. || The collapse was heard but the sentries were afraid to report, because it would show their lax watch. The damage opens a gap that an enemy could use. A quick repair and a fair hearing for the sentries would put things right. || El derrumbe se oyó pero los centinelas temieron informar, porque habría revelado su vigilancia floja. El daño abre una brecha que un enemigo podría aprovechar. Una reparación rápida y un trato justo a los centinelas arreglaría las cosas.
It is said the commander has begun to sleep in the stables because the roof of his quarters is unsafe, and the officers are gossiping. || Se dice que el comandante ha empezado a dormir en las cuadras porque el techo de sus aposentos no es seguro, y los oficiales murmuran. || The commander is proud and will not ask for repairs for himself. The soldiers like him all the more for it. A gift of timber and some skilled hands could be the start of a lasting friendship, and he would find it hard to refuse a gift for the men. || El comandante es orgulloso y no pedirá reparaciones para sí mismo. Los soldados lo estiman más por ello. Un regalo de madera y unas manos hábiles podría ser el comienzo de una amistad duradera, y le costaría rechazar un regalo para los hombres.

== fort_prison
A prisoner who has been in the cells for years has begun to receive letters, and the jailers cannot find who delivers them. || Un preso que lleva años en las celdas ha empezado a recibir cartas, y los carceleros no logran averiguar quién las entrega. || The letters are slipped in by a former cellmate who was released and is working for the prisoner's release, and who uses a child as a go-between. The prisoner is a political detainee whose cause has gained supporters. The commander has been told to keep him quiet. || Las cartas las introduce un antiguo compañero de celda que fue liberado y trabaja por la liberación del preso, y que se vale de un niño como enlace. El preso es un detenido político cuya causa ha ganado partidarios. Al comandante le han dicho que lo mantenga callado.
They say a cell has been emptied overnight, and that the register still lists a prisoner in it. || Dicen que una celda se ha vaciado durante la noche, y que el registro aún anota un preso en ella. || A jailer let the prisoner go out of pity, because he was dying, and has not yet decided how to report it. The prisoner was a minor offender. The jailer will tell a sympathetic officer, but not the commander, who is strict. || Un carcelero dejó ir al preso por piedad, porque se moría, y aún no ha decidido cómo informarlo. El preso era un infractor menor. El carcelero se lo dirá a un oficial comprensivo, pero no al comandante, que es estricto.
It is said that the prisoners have begun to sing in the evenings, and that the jailers have stopped trying to quiet them. || Se dice que los presos han empezado a cantar por las tardes, y que los carceleros han dejado de intentar callarlos. || The prisoners are signalling to each other in a code, and the songs conceal a plan to break out through a loose bar. The jailers have noticed but are bribed. The commander is unaware. A diligent officer could uncover the plan, or a clever prisoner might redirect it. || Los presos se hacen señales mediante un código, y las canciones ocultan un plan para fugarse por un barrote suelto. Los carceleros lo han notado pero están sobornados. El comandante lo ignora. Un oficial diligente podría descubrir el plan, o un preso listo podría reorientarlo.

== fort_border
The sentries say that every dawn a lone figure stands on the far ridge for an hour and then leaves, and that he has never come closer. || Los centinelas dicen que cada alba una figura solitaria se queda una hora en la cresta lejana y luego se va, y que nunca se ha acercado. || He is a deserter from the other side who wants to defect but is afraid to approach, and he is watching to see whether the fort treats prisoners kindly. A gesture of goodwill might bring him in, with useful information. A rash patrol would frighten him off. || Es un desertor del otro bando que quiere pasarse pero teme acercarse, y observa si el fuerte trata bien a los prisioneros. Un gesto de buena voluntad podría hacerle venir, con información útil. Una patrulla impulsiva lo espantaría.
They say the border markers have been moving, a hand's breadth at a time, and that the new lines favour the other side. || Dicen que los mojones de la frontera se han ido moviendo, un palmo cada vez, y que las nuevas líneas favorecen al otro lado. || A herder on the other side moves them to enlarge his pasture, and the fort's patrols have not noticed because they are lax. The matter is minor but a diplomatic incident could result if it is not settled. A friendly visit to the herder would probably end it. || Un pastor del otro lado los mueve para ensanchar sus pastos, y las patrullas del fuerte no lo han notado porque son descuidadas. El asunto es menor pero podría haber un incidente diplomático si no se resuelve. Una visita amistosa al pastor probablemente lo acabaría.
It is said that traders from beyond the border pay a toll to a stranger rather than to the fort, and that the fort has not been told. || Se dice que los comerciantes de más allá de la frontera pagan un peaje a un desconocido y no al fuerte, y que al fuerte no se le ha informado. || The stranger is a bandit chief who has declared himself a toll-keeper, and the traders prefer the fort's rates to the risk of his anger. He is dangerous but is less strong than he pretends. A well-led force could end his racket. || El desconocido es un jefe bandido que se ha declarado recaudador de peajes, y los comerciantes prefieren pagarle antes que arriesgarse a su ira. Es peligroso pero menos fuerte de lo que aparenta. Una fuerza bien dirigida podría acabar con su negocio.

== fort_resources
The soldiers who stand guard at the storehouse say the door has been opened three times in the night, and each time the lock was intact. || Los soldados que montan guardia en el almacén dicen que la puerta se ha abierto tres veces de noche, y cada vez la cerradura estaba intacta. || A copy of the key was made by a quartermaster's clerk who is in debt, and he takes small amounts to sell. The amounts are tiny, but they add up. A hidden watch, or a marked sack, would catch him. || Un escribiente del intendente, endeudado, hizo una copia de la llave y se lleva pequeñas cantidades para venderlas. Las cantidades son diminutas, pero suman. Una vigilancia oculta, o un saco marcado, lo atraparía.
They say the supply wagons have been taking a longer road and that nobody knows who ordered it. || Dicen que los carros de suministros han tomado un camino más largo y que nadie sabe quién lo ordenó. || The longer road passes a friend of the carter, who sells him a share of the cargo at a low price. The delay costs the fort days of supplies. The carter is pleasant and well-liked, and a quiet change of route would end the arrangement. || El camino más largo pasa por casa de un amigo del carretero, que le vende una parte de la carga a bajo precio. El retraso cuesta al fuerte días de suministros. El carretero es agradable y apreciado, y un cambio de ruta discreto acabaría con el arreglo.
It is said that the fort's well has begun to run low, and that the commander has forbidden any talk of it. || Se dice que el pozo del fuerte empieza a bajar, y que el comandante ha prohibido hablar de ello. || The commander is secretly digging a second well at night, in order not to alarm the men, and the work is slow. The old well will recover if the rains come. If a rival learns of the shortage, he could exploit it. A friendly engineer could speed up the work. || El comandante cava en secreto un segundo pozo de noche, para no alarmar a los hombres, y la obra va despacio. El pozo viejo se recuperará si llegan las lluvias. Si un rival se entera de la escasez, podría aprovecharla. Un ingeniero amigo podría acelerar la obra.

== land_academy
Students of the academy say the examination questions for the year were found copied on the side of a washhouse, in a hand nobody knows. || Los alumnos de la academia dicen que las preguntas del examen del año aparecieron copiadas en la pared de un lavadero, con una letra que nadie reconoce. || An examiner who has been refused promotion leaked them out of spite, and plans to claim afterwards that the school is corrupt. The examinations are being rewritten in secret. A trustworthy student could help prove who made the copies, and earn a place. || Un examinador al que denegaron un ascenso las filtró por rencor, y planea alegar después que la escuela está corrompida. Los exámenes se reescriben en secreto. Un estudiante de confianza podría ayudar a probar quién hizo las copias, y ganarse una plaza.
They say that a very old scholar has taken to sitting at the back of the lectures and correcting the teachers under his breath, and that they have begun to listen. || Dicen que un anciano erudito ha tomado la costumbre de sentarse al fondo de las clases y corregir por lo bajo a los profesores, y que ellos han empezado a escucharlo. || The old man is the true author of half the academy's textbooks, written under a vanished master's name. He is neither bitter nor proud but wishes the errors fixed before he dies. The academy would be embarrassed to learn the truth, and a quiet recognition would be fitting. || El anciano es el verdadero autor de la mitad de los libros de texto de la academia, escritos bajo el nombre de un maestro desaparecido. No está amargado ni orgulloso, pero desea que se corrijan los errores antes de morir. A la academia le avergonzaría saber la verdad, y un reconocimiento discreto sería oportuno.
It is said that two professors have been seen to quarrel in the corridor and then embrace, and the students have placed bets. || Se dice que dos profesores han sido vistos discutir en el pasillo y luego abrazarse, y los estudiantes han hecho apuestas. || They are old friends who argue for the joy of it, and the quarrel is a game they have played for thirty years. A newcomer who took the shouting seriously has reported them. The report will cause trouble unless someone explains. || Son viejos amigos que discuten por el gusto de hacerlo, y la disputa es un juego al que juegan desde hace treinta años. Un recién llegado que se tomó en serio los gritos los ha denunciado. La denuncia causará problemas a menos que alguien lo explique.
They say the academy's endowment has been invested in something nobody will name, and that the treasurer smiles too much. || Dicen que la dotación de la academia se ha invertido en algo que nadie quiere nombrar, y que el tesorero sonríe demasiado. || The treasurer has lent the money to a risky trading venture, believing he can recover it before the audit. The venture is failing. If he is confronted, he may panic and flee with what is left. A calm intervention could rescue part of the funds. || El tesorero ha prestado el dinero a una arriesgada empresa comercial, creyendo que podrá recuperarlo antes de la auditoría. La empresa fracasa. Si se le confronta, podría entrar en pánico y huir con lo que queda. Una intervención serena podría rescatar parte de los fondos.
A first-year student has been seen working every night in an unused classroom, and the lamp-oil bills have started to arrive at the porter's desk. || Un estudiante de primer curso ha sido visto trabajando cada noche en un aula sin uso, y las facturas del aceite de lámpara han empezado a llegar a la mesa del portero. || The student is building a model of the stars from scrap and paper, and his work is remarkable. He is poor and cannot pay for the oil. A sympathetic patron could fund him, and the academy would gain a mind. A jealous classmate has already reported him for theft. || El estudiante construye con retales y papel un modelo de los astros, y su obra es notable. Es pobre y no puede pagar el aceite. Un mecenas comprensivo podría financiarlo, y la academia ganaría una mente. Un compañero celoso ya lo ha denunciado por robo.

== land_monuments
They say that the statue in the main square has been given a new inscription overnight, and that the old one is still legible beneath it. || Dicen que a la estatua de la plaza mayor le han puesto una inscripción nueva durante la noche, y que la vieja aún se lee debajo. || A faction wants to rewrite the hero's story to suit a present quarrel, and a mason in its pay did the work. The hero's descendants are furious. A person who could show the old inscription to be correct would earn their thanks, and would anger the faction. || Una facción quiere reescribir la historia del héroe para adecuarla a una disputa actual, y un cantero a su servicio hizo el trabajo. Los descendientes del héroe están furiosos. Quien pudiera demostrar que la vieja inscripción era correcta ganaría su agradecimiento, y se ganaría la ira de la facción.
It is said that a monument to a battle names a general who never fought in it, and that the real hero's family has begun to ask for the name to be changed. || Se dice que un monumento a una batalla nombra a un general que nunca combatió en ella, y que la familia del verdadero héroe ha empezado a pedir que se cambie el nombre. || The general's family paid for the monument and for the lie, and the real hero died unrecorded. The truth is documented in a letter held by a retired officer. If it is published, the general's family will be disgraced and the real hero honoured, but a feud will start. || La familia del general pagó el monumento y la mentira, y el verdadero héroe murió sin constancia. La verdad está documentada en una carta que guarda un oficial retirado. Si se publica, la familia del general quedará deshonrada y el verdadero héroe será honrado, pero se desatará una enemistad.
They say a stonecutter was found weeping before a monument, and that he will not say what is wrong. || Dicen que un cantero fue hallado llorando ante un monumento, y que no quiere decir qué le ocurre. || He carved the monument as a young man and has just discovered that a flaw in the stone, which he hid, is spreading. If it is not repaired the monument will crack. He is ashamed and fears he will be blamed. A friendly expert who could repair it quietly would earn his gratitude. || Talló el monumento de joven y acaba de descubrir que un defecto de la piedra, que él ocultó, se extiende. Si no se repara, el monumento se agrietará. Está avergonzado y teme que le echen la culpa. Un experto amigo que lo reparara en silencio ganaría su gratitud.
It is said that on the anniversary of a famous victory a stranger lays a wreath and weeps, and that nobody has ever seen him arrive or depart. || Se dice que en el aniversario de una famosa victoria un forastero deposita una corona y llora, y que nadie lo ha visto nunca llegar ni marcharse. || He is a veteran of the losing side who comes in disguise to honour his fallen friends, and he has taken a risk every year. An officer who knew would turn a blind eye. A newcomer who learned of it could betray him for a reward. || Es un veterano del bando vencido que viene disfrazado a honrar a sus amigos caídos, y cada año corre un riesgo. Un oficial que lo supiera haría la vista gorda. Un recién llegado que se enterase podría delatarlo por una recompensa.
They say that a plan to raise a new monument has split the leading families, and that the sculptor has received threats. || Dicen que un plan para erigir un monumento nuevo ha dividido a las familias principales, y que el escultor ha recibido amenazas. || The dispute is over whom the monument should honour, and the sculptor wants only to be left to work. The threats come from a hothead and are empty. The sculptor would welcome an escort and a neutral committee to decide. The funds are ample. || La disputa es sobre a quién debe honrar el monumento, y el escultor solo quiere que lo dejen trabajar. Las amenazas vienen de un exaltado y están vacías. El escultor agradecería una escolta y un comité neutral que decida. Los fondos son amplios.

== land_museum
Attendants say that a vase in the east gallery is turned a quarter each night, and that nobody has been seen touching it. || Los vigilantes dicen que un jarrón de la galería este se gira un cuarto cada noche, y que nadie ha sido visto tocándolo. || A night cleaner gives it a quarter-turn out of a superstition inherited from his mother, who once cleaned there. He is harmless but has been spotted by a thief who studies the museum's routines. The thief now knows when the gallery is empty. || Un limpiador nocturno le da un cuarto de vuelta por una superstición heredada de su madre, que limpiaba allí. Es inofensivo pero lo ha visto un ladrón que estudia las rutinas del museo. El ladrón sabe ya cuándo está vacía la galería.
They say a donor has given a priceless collection on condition that nobody ever opens one particular cabinet. || Dicen que un donante ha regalado una colección inestimable con la condición de que nadie abra nunca un armario concreto. || The cabinet holds nothing of value but a collection of letters that reveal a scandal in the donor's family. The donor is dead and his heirs are ignorant. A curator who opened it would find material of great interest to a rival family, which would pay well. || El armario no guarda nada de valor sino una colección de cartas que revelan un escándalo en la familia del donante. El donante ha muerto y sus herederos lo ignoran. Un conservador que lo abriera encontraría material de gran interés para una familia rival, que pagaría bien.
It is said that a painting in the museum was found to be a copy, and that the director has been silent for a week. || Se dice que un cuadro del museo resultó ser una copia, y que el director lleva una semana en silencio. || The copy was swapped before the director arrived, by a previous curator who sold the original to pay his debts. The director is honest and troubled. If he reports it, the museum's reputation will suffer; if he does not, the thief goes free. A discreet expert could help trace the original. || La copia se cambió antes de que llegase el director, por un conservador anterior que vendió el original para pagar sus deudas. El director es honrado y está turbado. Si lo denuncia, la reputación del museo sufrirá; si no, el ladrón queda libre. Un experto discreto podría ayudar a rastrear el original.
They say the museum's famous mummy has been moved to a cellar, and that visitors have been told it is for cleaning. || Dicen que la célebre momia del museo se ha trasladado a un sótano, y que a los visitantes se les ha dicho que es para limpiarla. || The mummy was claimed by a delegation from its homeland, which wants to bury it, and the director is reluctant to give it up. The delegates are patient and polite. Their case is strong, and the quiet cellar is a stalling tactic. A fair arbiter could settle it. || La momia la reclamó una delegación de su tierra natal, que quiere enterrarla, y el director es reacio a devolverla. Los delegados son pacientes y corteses. Su caso es sólido, y el sótano silencioso es una táctica dilatoria. Un árbitro justo podría zanjarlo.
It is said that a child lost in the museum for an afternoon came out with a tale of a gallery nobody can find. || Se dice que una niña perdida en el museo una tarde salió con el relato de una galería que nadie logra encontrar. || The gallery is a storeroom with a false front, long forgotten, filled with items deemed unfit for display, including a few of real value. The child's description is accurate. The curators are quarrelling over who should open it and take the credit. || La galería es un almacén con una fachada falsa, olvidado hace tiempo, lleno de objetos considerados no aptos para exhibirse, entre ellos unos pocos de valor real. La descripción de la niña es exacta. Los conservadores discuten sobre quién debe abrirlo y llevarse el mérito.

== gov_archives
Clerks say that a drawer in the archives was found unlocked, and that three files were out of order, as if somebody had read them in the dark. || Los escribientes dicen que un cajón del archivo apareció sin cerrar, y que tres expedientes estaban desordenados, como si alguien los hubiera leído a oscuras. || A young clerk has been reading the files of old trials in secret, looking for proof that his father was wrongly convicted. He is honest and intent. He found one of the proofs. He needs a sponsor with the standing to bring the matter to the court. || Un joven escribiente ha estado leyendo en secreto los expedientes de viejos juicios, buscando pruebas de que su padre fue condenado injustamente. Es honrado y tenaz. Ha hallado una de las pruebas. Necesita un valedor con peso suficiente para llevar el asunto al tribunal.
They say the archivist has been burning small bundles in the stove, and that the smoke smells of old paper and wax. || Dicen que el archivero quema pequeños fajos en la estufa, y que el humo huele a papel viejo y cera. || The bundles are damaged records beyond repair, which he burns as a matter of tidiness. A zealous inspector has misread the pattern and thinks the archivist is destroying evidence. The archivist is meticulous and has a list. If the list is shown, the matter ends. || Los fajos son registros dañados sin arreglo, que quema por pulcritud. Un inspector celoso ha interpretado mal el patrón y cree que el archivero destruye pruebas. El archivero es meticuloso y tiene una lista. Si se muestra la lista, el asunto termina.
It is said that someone has been leaving fresh flowers on a shelf in the archives, in front of one particular file. || Se dice que alguien deja flores frescas en un estante del archivo, delante de un expediente concreto. || The file concerns a pardon granted long ago to a woman, and the flowers are from her granddaughter, who works in the building and wishes to remember. The file contains something the granddaughter does not know: a name that would change her life. || El expediente se refiere a un indulto concedido hace mucho a una mujer, y las flores son de su nieta, que trabaja en el edificio y desea recordarla. El expediente contiene algo que la nieta ignora: un nombre que cambiaría su vida.
They say that a set of land records has been copied and recopied so many times that no two agree, and that two families have begun to quarrel over a boundary. || Dicen que un juego de registros de tierras se ha copiado y vuelto a copiar tantas veces que no hay dos que coincidan, y que dos familias han empezado a disputar un lindero. || The original survives in a sealed tube in a forgotten vault, and a patient clerk who traced the copies has narrowed the likely place. The families have a legitimate case each, and a fair division could be reached with the original. || El original sobrevive en un tubo lacrado en una cámara olvidada, y un escribiente paciente que rastreó las copias ha acotado el lugar probable. Cada familia tiene un caso legítimo, y con el original se podría llegar a una división justa.
A visitor asked to see the oldest document in the archives and was refused, and has been seen loitering in the lane outside since. || Un visitante pidió ver el documento más antiguo del archivo y se lo negaron, y desde entonces lo han visto merodear en la callejuela de fuera. || The visitor is a descendant of the document's author, who wants to see the signature, and the archivist refused for fear of damaging it. He is gentle and persistent. The document is a charter that grants a family privilege he does not know he holds. || El visitante es descendiente del autor del documento y quiere ver la firma, y el archivero se negó por miedo a dañarlo. Es amable y persistente. El documento es una carta que concede a su familia un privilegio que él no sabe que posee.

== gov_parliament
It is said that a member of the assembly has voted against his own party three times, and that his party has not rebuked him. || Se dice que un miembro de la asamblea ha votado tres veces contra su propio partido, y que su partido no lo ha reprendido. || His party is afraid of him: he holds a letter that would embarrass its leader, and he has hinted at it. He is not a blackmailer but a man of principle who dislikes a policy. He would drop the matter if a fair debate were granted. || Su partido le tiene miedo: guarda una carta que avergonzaría a su líder, y lo ha insinuado. No es un chantajista sino un hombre de principios que desaprueba una política. Dejaría el asunto si se le concediera un debate justo.
They say a clock in the assembly hall has been stopped for the length of a debate, and that members have started to say the debate is not over. || Dicen que se ha parado un reloj del salón de la asamblea durante un debate, y que los miembros han empezado a decir que el debate no ha terminado. || A clerk stopped the clock to give a speaker, a frail old member, extra time to make a speech that may be his last. The assembly is divided between kindness and rule. The old man's speech is a plea for a cause that might otherwise go unheard. || Un escribiente paró el reloj para dar más tiempo a un orador, un viejo miembro frágil, para que pronuncie un discurso que quizá sea el último. La asamblea está dividida entre la bondad y la regla. El discurso del anciano defiende una causa que de otro modo podría no oírse.
It is said that a law has been passed in the assembly by a single vote, and that the vote was cast by a member who was believed to be ill. || Se dice que en la asamblea se aprobó una ley por un solo voto, y que el voto lo emitió un miembro al que se creía enfermo. || The member was fetched from his bed by his friends, against his doctor's advice, and has since taken a turn for the worse. His rivals claim the vote is invalid. The matter turns on a technicality about his presence. A skilled advocate could save the law. || El miembro fue sacado de la cama por sus amigos, contra el consejo de su médico, y ha empeorado desde entonces. Sus rivales alegan que el voto no es válido. El asunto depende de un tecnicismo sobre su presencia. Un defensor hábil podría salvar la ley.
They say a visitor in the gallery has attended every session this year and has never once been seen to speak. || Dicen que un visitante de la galería ha asistido a todas las sesiones este año y que nunca lo han visto hablar. || The visitor is an agent of a foreign power who reports each debate in code. The assembly has begun to notice. A friendly warning would let him leave quietly; an exposure would cause a diplomatic affair. His reports are not very accurate. || El visitante es agente de una potencia extranjera que informa de cada debate en clave. La asamblea ha empezado a notarlo. Un aviso amistoso le permitiría marcharse discretamente; una denuncia causaría un asunto diplomático. Sus informes no son muy exactos.
It is said that two members have exchanged seats in the hall every week for a month, and that the clerks have been told to record nothing. || Se dice que dos miembros han intercambiado asientos en el salón cada semana durante un mes, y que a los escribientes se les ha dicho que no anoten nada. || It is an arrangement between two rivals who sit on opposite sides: each sits near the other's allies to listen, and each pretends not to. They are quietly forming a pact on a law that would help both factions. A go-between could make it official. || Es un arreglo entre dos rivales que se sientan en lados opuestos: cada uno se sienta junto a los aliados del otro para escuchar, y ambos fingen no hacerlo. Forman en silencio un pacto sobre una ley que ayudaría a las dos facciones. Un mediador podría oficializarlo.
"""


def extend(templates: tuple[HookTemplate, ...]) -> tuple[HookTemplate, ...]:
    growth = Growth(TEXT)
    grown = growth.grow(templates)

    def new(key: str, types: frozenset[T], field: str, *labels: str) -> HookTemplate:
        return growth.new(key, types, when=(when(field, labels=labels),))

    made = (
        new("land_academy", kinds(T.CITY, T.CAPITAL), "landmarks", "Academy"),
        new(
            "land_monuments",
            kinds(T.CITY, T.CAPITAL),
            "landmarks",
            "Monuments",
            "Monument District",
        ),
        new("land_museum", kinds(T.CAPITAL), "landmarks", "Museum"),
        new("gov_archives", kinds(T.CAPITAL), "government_buildings", "Archives"),
        new("gov_parliament", kinds(T.CAPITAL), "government_buildings", "Parliament"),
    )
    growth.finish()
    return grown + made


# More variants of these templates, and new templates (appended, never edited)
PLACES = extend(PLACES)
