"""Hooks drawn from landmarks, government buildings, regions, districts and fortifications.

The district hooks cite district names through slots (``{poor}``, ``{rich}``, ``{empty}``,
``{twin}``). A slot never opens a sentence and is never preceded by "de", "a", "y" or "o" in
Spanish, so the article of a rolled name ("el puerto") needs no contraction or agreement.
"""

from random import Random

from .district_lore import ROLLED
from .hook_more_places import extend
from .hook_types import HookTemplate, Slots, hook, kinds, say, when
from .i18n import Language, district_name, lower_first
from .models import CapitalDetails, District, Settlement
from .models import SettlementType as T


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

# Content version 4: more variants of these templates, and new templates (appended, never edited)
PLACES = extend(PLACES)
