"""The words of the ties between neighbouring settlements (whole-world runs).

A wording tells one tie from both sides. ``en`` and ``es`` each hold two texts: the first is said
by the town of the first role of the tie, the second by the town of the second role (a symmetric
tie says the same twice). The marks are:

``<me>``, ``<you>``      the person or faction of this town and of the other one
``<me_de>``, ``<you_de>``, ``<you_a>``  the same after "of" / "to" ("del Libro Gris", "a la Moneda")
``<town>``, ``<here>``   the other settlement and this one
``<mystate>``            the state of this town and of the other one (``<yourstate>``)
``<myleader>``           the leader of a faction (``<yourleader>`` for the other one)
``{m|f}``                a word that agrees with the person of this town
``[m|f]``                a word that agrees with the person of the other town
``(m|f)``                a word that agrees with both: feminine only when both are women

Every name in the text comes from the user's own world, so it is put in as given. Nothing here
promises a travel time: the neighbours are told by where they lie, never by how long the way is.
"""

import re
from dataclasses import dataclass

# Twelve more wordings of every kind, more secrets and more colours. Imported here, after the
# helpers they use.


@dataclass(frozen=True)
class Wording:
    """One way of telling a tie: the text of each side in each language."""

    en: tuple[str, str]
    es: tuple[str, str]
    # The text names the states of the two towns, so it needs both of them
    states: bool = False


def same(en: str, es: str, *, states: bool = False) -> Wording:
    """A wording that both sides say the same way."""
    return Wording((en, en), (es, es), states)


def sides(
    en_first: str, en_second: str, es_first: str, es_second: str, *, states: bool = False
) -> Wording:
    """A wording whose two sides tell it differently (an uncle and a niece, a debt)."""
    return Wording((en_first, en_second), (es_first, es_second), states)


_SWAP = {"me": "you", "you": "me", "myleader": "yourleader", "yourleader": "myleader"}


def one_way(en: str, es: str) -> Wording:
    """A sentence about one of the two (only one leader knows, only one family objects). Both
    sides are told the same sentence, so they name the same person."""

    def turned(text: str) -> str:
        return re.sub(r"<(\w+)>", lambda m: f"<{_SWAP[m.group(1)]}>", text)

    return Wording((en, turned(en)), (es, turned(es)))


WORDINGS: dict[str, tuple[Wording, ...]] = {
    "cousins": (
        same(
            "<me> has a cousin in <town>: <you>. The two have not met in years, but they send word "
            "at every festival.",
            "En <town> vive [un primo|una prima] de <me>: <you>. Hace años que no se ven, pero se "
            "mandan recado en cada fiesta.",
        ),
        same(
            "<me> is a cousin of <you> of <town>: their mothers were sisters, and the two houses "
            "still send each other gifts at midwinter.",
            "<me> es {primo|prima} de <you>, de <town>: sus madres eran hermanas, y las dos casas "
            "aún se mandan regalos en pleno invierno.",
        ),
        same(
            "A cousin of <me> lives in <town>: <you>. Whenever one of them needs a favour, the "
            "other is the first to be asked.",
            "[Un primo|Una prima] de <me> vive en <town>: <you>. Cuando (uno de los dos|una de las "
            "dos) necesita un favor, (el otro es el primero|la otra es la primera) en saberlo.",
        ),
    ),
    "kin_elder": (
        sides(
            "<me> has [a nephew|a niece] in <town>, <you>, whom {he|she} helped to raise.",
            "<me> has [an uncle|an aunt] in <town>, <you>, who helped to raise {him|her}.",
            "<me> tiene [un sobrino|una sobrina] en <town>, <you>, a quien ayudó a criar.",
            "<me> tiene [un tío|una tía] en <town>, <you>, que {lo|la} ayudó a criar.",
        ),
        sides(
            "<me>'s [nephew|niece], <you>, lives in <town>. Both of them still talk of paying the "
            "other a visit.",
            "<me>'s [uncle|aunt], <you>, lives in <town>. Both of them still talk of paying the "
            "other a visit.",
            "<you>, [sobrino|sobrina] de <me>, vive en <town>. (Los|Las) dos hablan todavía "
            "de visitarse.",
            "<you>, [tío|tía] de <me>, vive en <town>. (Los|Las) dos hablan todavía de visitarse.",
        ),
        sides(
            "<me> is the {uncle|aunt} of <you>, who now lives in <town>. They keep in touch through "
            "the merchants who travel between the two places.",
            "<me> is the {nephew|niece} of <you>, who lives in <town>. They keep in touch through "
            "the merchants who travel between the two places.",
            "<me> es {tío|tía} de <you>, que ahora vive en <town>. Se mantienen en contacto por "
            "medio de los mercaderes que van de un lugar al otro.",
            "<me> es {sobrino|sobrina} de <you>, que vive en <town>. Se mantienen en contacto por "
            "medio de los mercaderes que van de un lugar al otro.",
        ),
    ),
    "foster": (
        same(
            "<me> was raised under the same roof as <you> of <town>, and the two call each other "
            "brother or sister, though no blood joins them.",
            "<me> se crió bajo el mismo techo que <you>, de <town>, y (los dos se llaman "
            "hermanos|las dos se llaman hermanas), aunque no (los|las) une la sangre.",
        ),
        same(
            "<me> grew up beside <you>, who now lives in <town>, as a foster {brother|sister}.",
            "<me> se crió junto a <you>, que ahora vive en <town>, como {hermano|hermana} de "
            "crianza.",
        ),
        same(
            "<you> of <town> is <me>'s foster [brother|sister]: the same family took in both of "
            "them as children.",
            "<you>, de <town>, es [hermano|hermana] de crianza de <me>: de (niños|niñas), la "
            "misma familia acogió a (los|las) dos.",
        ),
    ),
    "half_siblings": (
        same(
            "<me> shares one parent, and little else, with <you> of <town>; they met as grown "
            "people.",
            "<me> comparte un padre o una madre, y poco más, con <you>, de <town>; se conocieron "
            "ya de mayores.",
        ),
        same(
            "<you>, who lives in <town>, is a half-[brother|sister] of <me>. The family never "
            "spoke of it, but both of them know.",
            "<you>, que vive en <town>, es [medio hermano|media hermana] de <me>. En la "
            "familia nunca se habló de ello, pero (los|las) dos lo saben.",
        ),
        same(
            "<me> learned as an adult that <you> of <town> is a half-[brother|sister], and they "
            "have been in touch ever since.",
            "<me> supo ya de adult{o|a} que <you>, de <town>, es [medio hermano|media hermana], y "
            "desde entonces se escriben.",
        ),
    ),
    "comrades": (
        same(
            "<me> once marched in the same company as <you>, who now lives in <town>, and the two "
            "still drink to the ones who did not come back.",
            "<me> marchó en la misma compañía que <you>, que ahora vive en <town>, y (los|las) dos aún "
            "brindan por los que no volvieron.",
        ),
        same(
            "<me> held the same wall as <you> of <town> in a siege long ago, and the two still "
            "trade a letter every winter.",
            "<me> defendió la misma muralla que <you>, de <town>, en un asedio hace mucho, y "
            "(los|las) dos aún se cruzan una carta cada invierno.",
        ),
        same(
            "Years ago <me> shared a watch fire and a bad winter with <you>, who now lives in "
            "<town>. The bond has outlived the war.",
            "Hace años <me> compartió una hoguera de guardia y un mal invierno con <you>, que "
            "ahora vive en <town>. El lazo ha sobrevivido a la guerra.",
        ),
    ),
    "debt": (
        sides(
            "<me> still owes money to <you> of <town>, borrowed in a lean year and never wholly "
            "paid back.",
            "<you> of <town> still owes <me> money, lent in a lean year and never wholly paid "
            "back.",
            "<me> aún le debe dinero a <you>, de <town>, prestado en un año de escasez y nunca "
            "devuelto del todo.",
            "<you>, de <town>, aún le debe dinero a <me>, prestado en un año de escasez y nunca "
            "devuelto del todo.",
        ),
        sides(
            "<me> took a loan from <you> of <town> to get through a bad winter, and the letters "
            "about it grow shorter every year.",
            "<you> of <town> took a loan from <me> to get through a bad winter, and the letters "
            "about it grow shorter every year.",
            "<me> pidió un préstamo a <you>, de <town>, para pasar un mal invierno, y las cartas "
            "sobre el asunto son cada año más cortas.",
            "<you>, de <town>, pidió un préstamo a <me> para pasar un mal invierno, y las cartas "
            "sobre el asunto son cada año más cortas.",
        ),
        sides(
            "<me> owes <you> of <town> a small sum, and both of them seem content to leave it "
            "unpaid.",
            "<you> of <town> owes <me> a small sum, and both of them seem content to leave it "
            "unpaid.",
            "<me> le debe a <you>, de <town>, una suma pequeña, y (los dos parecen contentos|las "
            "dos parecen contentas) de dejarla sin pagar.",
            "<you>, de <town>, le debe a <me> una suma pequeña, y (los dos parecen contentos|las "
            "dos parecen contentas) de dejarla sin pagar.",
        ),
    ),
    "letters": (
        same(
            "<me> writes to <you> in <town> at the turn of every season, and the answers are never "
            "late.",
            "<me> escribe a <you>, en <town>, al cambiar cada estación, y las respuestas nunca se "
            "retrasan.",
        ),
        same(
            "<me> keeps up a long correspondence with <you> of <town> about nothing in "
            "particular, and neither would give it up.",
            "<me> mantiene una larga correspondencia con <you>, de <town>, sobre nada en "
            "particular, y (ninguno de los dos|ninguna de las dos) querría perderla.",
        ),
        same(
            "Letters come and go between <me> and <you>, who lives in <town>, carried by whoever "
            "happens to be travelling.",
            "Las cartas van y vienen entre <me> y <you>, que vive en <town>, llevadas por quien "
            "tenga que viajar.",
        ),
    ),
    "apprentice": (
        sides(
            "<me> taught <you>, who now works in <town>, everything [he|she] knows of the trade.",
            "<me> learned the trade from <you>, who now lives in <town>, and has not forgotten a "
            "word of it.",
            "<me> enseñó el oficio a <you>, que ahora trabaja en <town>.",
            "<me> aprendió el oficio con <you>, que ahora vive en <town>, y no ha olvidado nada.",
        ),
        sides(
            "<you> of <town> was <me>'s apprentice, and [he|she] still sends word of how the work "
            "goes.",
            "<you> of <town> was <me>'s master, and <me> still sends word of how the work goes.",
            "<you>, de <town>, fue aprendiz de <me>, y aún le manda recado de cómo va el trabajo.",
            "<you>, de <town>, fue [el maestro|la maestra] de <me>, que aún le manda recado de "
            "cómo va el trabajo.",
        ),
        sides(
            "<me> keeps a tool that <you>, now of <town>, left behind on the day the apprenticeship "
            "ended.",
            "<me> carries a tool that <you> of <town> gave {him|her} on the day the apprenticeship "
            "ended.",
            "<me> conserva una herramienta que dejó <you>, ahora en <town>, el día que acabó el "
            "aprendizaje.",
            "<me> conserva una herramienta que <you>, de <town>, le regaló el día que terminó el "
            "aprendizaje.",
        ),
    ),
    "betrothed": (
        same(
            "<me> is promised to <you> of <town>; the wedding waits for a good season and a safe "
            "road.",
            "<me> está prometid{o|a} con <you>, de <town>; la boda espera una buena estación y un "
            "camino seguro.",
        ),
        same(
            "<me> has an understanding with <you> of <town> that neither family has yet blessed.",
            "<me> tiene un compromiso con <you>, de <town>, que ninguna de las dos familias ha "
            "bendecido todavía.",
        ),
        same(
            "<me> has been courting <you> of <town> by letter for a year, and neither has said no.",
            "<me> lleva un año cortejándose por carta con <you>, de <town>, y ninguno ha dicho "
            "que no.",
        ),
    ),
    "childhood": (
        sides(
            "<me> grew up with <you> in <town> before coming here, and the two have stayed close.",
            "<me> grew up with <you>, who left for <town> years ago, and the two have stayed "
            "close.",
            "<me> se crió con <you> en <town> antes de venir aquí, y (los dos han seguido "
            "unidos|las dos han seguido unidas).",
            "<me> se crió con <you>, que se marchó a <town> hace años, y (los dos han seguido "
            "unidos|las dos han seguido unidas).",
        ),
        sides(
            "Before settling here, <me> lived next door to <you> in <town>, and has not found a "
            "better neighbour since.",
            "<you>, who was <me>'s neighbour for years, left for <town>, and the street has not "
            "been the same since.",
            "Antes de asentarse aquí, <me> vivió puerta con puerta con <you>, en <town>, y desde "
            "entonces no ha encontrado mejor vecin[o|a].",
            "<you>, que durante años fue vecin[o|a] de <me>, se marchó a <town>, y la calle no ha "
            "vuelto a ser la misma.",
        ),
        sides(
            "<me> and <you> were children together in <town>; when <me> moved here they promised "
            "to write, and they have.",
            "<me> and <you> were children together here; when <you> moved to <town> they promised "
            "to write, and they have.",
            "<me> y <you> fueron (niños juntos|niñas juntas) en <town>; cuando <me> se vino aquí prometieron "
            "escribirse, y lo han cumplido.",
            "<me> y <you> fueron (niños juntos|niñas juntas) aquí; cuando <you> se fue a <town> prometieron "
            "escribirse, y lo han cumplido.",
        ),
    ),
    "split_family": (
        same(
            "When the border closed, <me> was left on one side of it and <you>, in <town>, on the "
            "other. They are kin, and each pretends not to be.",
            "Cuando se cerró la frontera, <me> quedó a un lado y <you>, en <town>, al otro. Son "
            "parientes, y (cada uno|cada una) finge que no.",
        ),
        same(
            "<me> has family in <town>: <you>, whom the quarrel between <mystate> and <yourstate> "
            "has made a stranger. Letters still pass, but quietly.",
            "<me> tiene familia en <town>: <you>, a quien la disputa entre <mystate> y "
            "<yourstate> ha vuelto [un extraño|una extraña]. Las cartas siguen pasando, pero en "
            "silencio.",
            states=True,
        ),
        same(
            "Kin of <me> live in <town>: <you> is one of them, and in these times a visit would be "
            "reported on both sides of the line.",
            "Hay parientes de <me> en <town>: <you> es [uno de ellos|una de ellas], y en estos tiempos una "
            "visita se contaría a ambos lados de la frontera.",
        ),
    ),
    "councils": (
        same(
            "<me> has sat across the same table as <you> of <town> more than once, and each knows "
            "what the other will not concede.",
            "<me> se ha sentado más de una vez a la misma mesa que <you>, de <town>, y (cada "
            "uno sabe lo que el otro|cada una sabe lo que la otra) no cederá.",
        ),
        same(
            "Every winter <me> sends a cask to <you> in <town>, and another comes back before "
            "spring; the gifts keep the two places on good terms.",
            "Cada invierno <me> envía un barril a <you>, en <town>, y antes de la primavera llega "
            "otro de vuelta; los regalos mantienen la buena relación entre los dos lugares.",
        ),
        same(
            "<me> settles the small disputes between this place and <town> with <you> by letter, "
            "before they reach a council chamber.",
            "<me> resuelve por carta con <you> las pequeñas disputas entre este lugar y <town>, "
            "antes de que lleguen a la sala de un consejo.",
        ),
    ),
    "pilgrims": (
        same(
            "Every year the faithful of this place walk to the shrine of <you> in <town>, and the "
            "faithful of <town> walk to the one that <me> keeps.",
            "Cada año los fieles de este lugar caminan hasta el santuario de <you>, en <town>, y "
            "los de <town> hasta el que cuida <me>.",
        ),
        same(
            "<me> sends the novices to learn from <you> in <town>, and the visit is returned after "
            "the harvest.",
            "<me> envía a los novicios a aprender con <you>, en <town>, y la visita se devuelve "
            "después de la cosecha.",
        ),
        same(
            "<me> disagrees with <you>, who keeps the faith in <town>, about the proper hymns, "
            "and each is quietly sure of being right.",
            "<me> discrepa de <you>, que guarda la fe en <town>, sobre los himnos adecuados, y "
            "(ninguno|ninguna) duda, aunque lo calle, de tener razón.",
        ),
    ),
    "watch": (
        same(
            "<me> and <you> pass word of thieves and deserters between this place and <town>, and "
            "expect the same in return.",
            "<me> y <you> se avisan de ladrones y desertores entre este lugar y <town>, y esperan "
            "lo mismo a cambio.",
        ),
        same(
            "<me> has an understanding with <you> in <town>: a wanted man seen on the road is "
            "reported to the other, whatever their masters say.",
            "<me> tiene un acuerdo con <you>, en <town>: si alguien buscado aparece en el camino, "
            "se avisa al otro, digan lo que digan sus señores.",
        ),
        sides(
            "<me> once lent a week of patrols to <you> of <town> in a bad season, and the favour "
            "has not yet been called in.",
            "<you> of <town> once lent a week of patrols to <me> in a bad season, and the favour "
            "has not yet been called in.",
            "<me> prestó una semana de patrullas a <you>, de <town>, en una mala temporada, y el "
            "favor aún no se ha cobrado.",
            "<you>, de <town>, prestó una semana de patrullas a <me> en una mala temporada, y el "
            "favor aún no se ha cobrado.",
        ),
    ),
    "trade": (
        same(
            "<me> sends wagons to <you> in <town> every season, and the two settle their accounts "
            "at the fair.",
            "<me> manda carretas <you_a>, en <town>, cada temporada, y las dos ajustan cuentas "
            "en la feria.",
        ),
        same(
            "<me> buys from and sells to <you> of <town>; most of what each sells the other cannot "
            "be found nearer.",
            "<me> compra y vende con <you>, de <town>; casi nada de lo que se venden se encuentra "
            "más cerca.",
        ),
        same(
            "Goods of <me> reach <town> through <you>, and goods of <you> reach this place through "
            "<me>; both earn their share on both roads.",
            "Los géneros de <me> llegan a <town> por medio de <you>, y los de <you> llegan aquí "
            "por medio de <me>; ambos ganan su parte en los dos caminos.",
        ),
    ),
    "feud": (
        same(
            "<me> has been at odds with <you> of <town> since a contract went to the wrong hands; "
            "neither will say whose.",
            "<me> mantiene una enemistad con <you>, de <town>, desde que un contrato fue a parar "
            "a otras manos; ninguno dice a cuáles.",
        ),
        same(
            "The people of <me> do not buy from <you> in <town>, and the people of <you> return "
            "the courtesy.",
            "La gente <me_de> no compra a <you>, en <town>, y la gente <you_de> corresponde con la "
            "misma cortesía.",
        ),
        same(
            "A feud divides <me> from <you> of <town>; each side keeps a list of the other's "
            "debts.",
            "Una disputa enfrenta a <me> con <you>, de <town>; cada bando guarda la lista de las "
            "deudas del otro.",
        ),
    ),
    "smuggling": (
        same(
            "Goods cross the border between <me> and <you> in <town> without paying duty, and the "
            "officials of both places look the other way.",
            "Las mercancías pasan entre <me> y <you>, en <town>, sin pagar derechos, y los "
            "funcionarios de ambos lugares miran hacia otro lado.",
        ),
        sides(
            "<me> is said to move more than wool across the line to <you> of <town>; nobody on "
            "either side has proved it.",
            "<you> of <town> is said to move more than wool across the line to <me>; nobody on "
            "either side has proved it.",
            "Se dice que <me> pasa a <you>, de <town>, algo más que lana a través de la frontera; "
            "nadie ha podido probarlo, ni de un lado ni del otro.",
            "Se dice que <you>, de <town>, pasa a <me> algo más que lana a través de la frontera; "
            "nadie ha podido probarlo, ni de un lado ni del otro.",
        ),
        sides(
            "A trade that <mystate> and <yourstate> would both forbid runs from <me> to <you> of "
            "<town>, by night and on the back roads.",
            "A trade that <mystate> and <yourstate> would both forbid runs from <you> of <town> to "
            "<me>, by night and on the back roads.",
            "Un comercio que <mystate> y <yourstate> prohibirían corre de noche, por caminos "
            "apartados, de <me> a <you>, de <town>.",
            "Un comercio que <mystate> y <yourstate> prohibirían corre de noche, por caminos "
            "apartados, de <you>, de <town>, a <me>.",
            states=True,
        ),
    ),
}

# What the game master is told about a tie; the same for both sides (an empty entry: no secrets)
SECRETS: dict[str, tuple[Wording, ...]] = {
    "debt": (
        same(
            "The debt is only a pretext: the two want a reason to stay in touch, and a reason to "
            "owe each other a visit.",
            "La deuda es solo un pretexto: (los|las) dos quieren una razón para seguir en contacto y "
            "otra para deberse una visita.",
        ),
        same(
            "Part of the sum was never lent in coin but in silence about something that <me> or "
            "<you> did.",
            "Parte de la suma no se prestó en monedas sino en silencio sobre algo que hizo <me> o "
            "<you>.",
        ),
    ),
    "letters": (
        same(
            "Some of the letters carry more than news: a few lines are written in a private "
            "cipher.",
            "Algunas de las cartas llevan más que noticias: unas pocas líneas están escritas en "
            "una clave privada.",
        ),
        same(
            "Somebody at the post house reads every letter between <me> and <you> and sells what "
            "is worth selling.",
            "Alguien de la casa de postas lee todas las cartas entre <me> y <you> y vende lo que "
            "vale la pena vender.",
        ),
    ),
    "comrades": (
        same(
            "They swore never to speak of what was done on the last night of the campaign.",
            "Juraron no hablar nunca de lo que se hizo la última noche de la campaña.",
        ),
        same(
            "One of them still keeps something that belonged to a man they both left behind.",
            "(Uno de los dos|Una de las dos) guarda aún algo que perteneció a un hombre al que "
            "(ambos|ambas) dejaron atrás.",
        ),
    ),
    "councils": (
        same(
            "<me> and <you> have agreed in private that neither place will move against the other "
            "without a week's warning.",
            "<me> y <you> han acordado en privado que ningún lugar actuará contra el otro sin "
            "avisar con una semana de antelación.",
        ),
        same(
            "Each keeps a private record of what the other has conceded, for the day it is needed.",
            "(Cada uno|Cada una) guarda un registro privado de lo que (el otro|la otra) ha cedido, "
            "para el día que haga falta.",
        ),
    ),
    "watch": (
        same(
            "Both take coin from the same smuggler to let certain carts through.",
            "(Los|Las) dos cobran del mismo contrabandista por dejar pasar ciertas carretas.",
        ),
    ),
    "trade": (
        same(
            "The prices are fixed in advance by <myleader> and <yourleader>, and the smaller "
            "merchants of both places pay for it.",
            "Los precios los fijan de antemano <myleader> y <yourleader>, y lo pagan los "
            "mercaderes menores de ambos lugares.",
        ),
        one_way(
            "A part of the cargo is never declared, and <yourleader> knows which.",
            "Una parte de la carga nunca se declara, y <yourleader> sabe cuál.",
        ),
    ),
    "feud": (
        same(
            "The feud is kept alive on purpose: <myleader> and <yourleader> both gain more from it "
            "than they would from peace.",
            "El enfrentamiento se mantiene vivo a propósito: <myleader> y <yourleader> ganan más "
            "con él que con la paz.",
        ),
        same(
            "It began as a private quarrel between <myleader> and <yourleader>, and their people "
            "inherited it without knowing why.",
            "Empezó como una disputa privada entre <myleader> y <yourleader>, y su gente la "
            "heredó sin saber por qué.",
        ),
    ),
    "smuggling": (
        same(
            "The real carriers are the people of <myleader> and of <yourleader>, who split the "
            "profit and keep the officials paid.",
            "Quienes de verdad lo mueven son la gente de <myleader> y la de <yourleader>, que se "
            "reparten el beneficio y mantienen untados a los funcionarios.",
        ),
        one_way(
            "What crosses is mostly salt and iron, and <myleader> knows the day of every crossing.",
            "Lo que pasa es sobre todo sal y hierro, y <myleader> conoce el día de cada cruce.",
        ),
        one_way(
            "<yourleader> sends word through the mule drivers; if the word stops, the road is "
            "being watched.",
            "<yourleader> manda aviso con los arrieros; si el aviso se corta, es que vigilan el "
            "camino.",
        ),
    ),
    "betrothed": (
        one_way(
            "<me> has not told the family how far things have gone, and means to keep it so until "
            "the matter cannot be undone.",
            "<me> no ha contado a la familia hasta dónde han llegado las cosas, y piensa "
            "mantenerlo así hasta que ya no tenga remedio.",
        ),
        one_way(
            "The family of <you> has other plans, and a suitor already chosen.",
            "La familia de <you> tiene otros planes, y ya ha elegido a un pretendiente.",
        ),
    ),
    "split_family": (
        same(
            "One of the two has been asked by an officer to spy on the other, and has not yet "
            "said no.",
            "A (uno de los dos|una de las dos) le ha pedido un oficial que espíe (al otro|a la "
            "otra), y aún no ha dicho que no.",
        ),
        same(
            "A letter that would put both of them in danger is still kept in a drawer.",
            "Todavía se guarda en un cajón una carta que pondría a (los|las) dos en peligro.",
        ),
    ),
    "pilgrims": (
        same(
            "Some of the faithful who make the journey carry messages that no priest has read.",
            "Algunos de los fieles que hacen el viaje llevan mensajes que ningún sacerdote ha "
            "leído.",
        ),
    ),
}

# How the states colour a tie, by what they are to each other (a sentence added to the tie)
COLOURS: dict[str, tuple[Wording, ...]] = {
    "hostile": (
        same(
            "Neither <mystate> nor <yourstate> would approve.",
            "Ni <mystate> ni <yourstate> lo aprobarían.",
            states=True,
        ),
        same(
            "With <mystate> and <yourstate> at odds, it is kept quiet.",
            "Con <mystate> y <yourstate> enfrentados, se lleva en silencio.",
            states=True,
        ),
        same(
            "It is not spoken of where the officers of <mystate> or <yourstate> can hear.",
            "No se habla de ello donde puedan oírlo los oficiales de <mystate> o de <yourstate>.",
            states=True,
        ),
    ),
    "allied": (
        same(
            "The good terms between <mystate> and <yourstate> make it easy.",
            "La buena relación entre <mystate> y <yourstate> lo facilita.",
            states=True,
        ),
        same(
            "<mystate> and <yourstate> are friends, so nobody asks questions.",
            "<mystate> y <yourstate> son amigos, así que nadie hace preguntas.",
            states=True,
        ),
        same(
            "Both <mystate> and <yourstate> look on it kindly.",
            "Tanto <mystate> como <yourstate> lo ven con buenos ojos.",
            states=True,
        ),
    ),
    "bound": (
        same(
            "The bond between <mystate> and <yourstate> is never far from it.",
            "El vínculo entre <mystate> y <yourstate> nunca anda lejos de ello.",
            states=True,
        ),
        same(
            "It is one more thread between <mystate> and <yourstate>, which are not equals.",
            "Es un hilo más entre <mystate> y <yourstate>, que no son iguales.",
            states=True,
        ),
        same(
            "It follows the old line of tribute between <mystate> and <yourstate>.",
            "Sigue la vieja línea del tributo entre <mystate> y <yourstate>.",
            states=True,
        ),
    ),
}


# More wordings, secrets and colours for the ties between towns.
#
# Twelve wordings for each of the 17 kinds, secrets for the kinds that can have one and ten colours
# for each mood. They use the helpers and the marks of ``world.ties_text`` (read its docstring) and
# are appended to its tables.

_WORDINGS_13_A: dict[str, tuple[Wording, ...]] = {
    "cousins": (
        same(
            "<me> and <you> of <town> are cousins on the father's side, and each branch of the "
            "family tells tales of the other that have grown with the years.",
            "<me> y <you>, de <town>, son (primos|primas) por parte de padre, y cada rama de la "
            "familia cuenta de la otra historias que han crecido con los años.",
        ),
        same(
            "<me> is a cousin of <you> of <town> on their mothers' side. They last shared a room "
            "at a funeral, and swore the next time would be for a happier cause.",
            "<me> es {primo|prima} de <you>, de <town>, por parte de madre. La última vez que "
            "coincidieron fue en un funeral, y juraron que la próxima sería por algo mejor.",
        ),
        same(
            "<you> of <town> is a cousin of <me>, and the one relative who always answers a "
            "message.",
            "<you>, de <town>, es [primo|prima] de <me>, y el único pariente que siempre "
            "contesta un recado.",
        ),
        same(
            "The grandparents of <me> and of <you> came from the same place. Now the two cousins "
            "live in <here> and <town>, and compare notes on the stubbornness of the family.",
            "Los abuelos de <me> y de <you> salieron del mismo lugar. Hoy (los primos viven|las "
            "primas viven) en <here> y en <town>, y comparan notas sobre la terquedad de la "
            "familia.",
        ),
        same(
            "<me> and <you> of <town> are cousins who look so alike that strangers in both places "
            "have taken one for the other.",
            "<me> y <you>, de <town>, son (primos|primas) y se parecen tanto que en ambos lugares "
            "los desconocidos han confundido a (uno con otro|una con otra).",
        ),
        sides(
            "<me> is godparent to a child of <you>, who lives in <town>, so the two cousins are "
            "tied twice over.",
            "<you> of <town> is godparent to a child of <me>, so the two cousins are tied twice "
            "over.",
            "<me> es {padrino|madrina} de un hijo de <you>, que vive en <town>, y así (los primos "
            "quedan unidos|las primas quedan unidas) dos veces.",
            "<you>, de <town>, es [padrino|madrina] de un hijo de <me>, y así (los primos quedan "
            "unidos|las primas quedan unidas) dos veces.",
        ),
        same(
            "<me> and <you> of <town> inherited a house from the same grandmother and have never "
            "agreed on what to do with it.",
            "<me> y <you>, de <town>, heredaron una casa de la misma abuela y nunca se han puesto "
            "de acuerdo sobre qué hacer con ella.",
        ),
        same(
            "Every year, on the name day of their grandfather, <me> and <you> of <town> send each "
            "other a gift. Nobody remembers who began it.",
            "Cada año, el día del santo de su abuelo, <me> y <you>, de <town>, se mandan un "
            "regalo. Nadie recuerda quién empezó.",
        ),
        same(
            "<you> of <town> is the cousin with whom <me> was always compared as a child, and "
            "neither came out the winner.",
            "<you>, de <town>, es [el primo|la prima] con quien siempre compararon a <me> de "
            "niñ{o|a}, sin que (ninguno|ninguna) saliera ganando.",
        ),
        same(
            "The family says that <me> and <you> of <town> inherited their grandfather's temper, "
            "and each denies it.",
            "En la familia dicen que <me> y <you>, de <town>, heredaron el genio del abuelo, y "
            "(cada uno|cada una) lo niega.",
        ),
        same(
            "<me> spent a whole summer in the house of <you> in <town> once, and the two cousins "
            "have been closer than most kin ever since.",
            "<me> pasó una vez un verano entero en casa de <you>, en <town>, y desde entonces "
            "(están más unidos|están más unidas) que la mayoría de los parientes.",
        ),
        same(
            "<me> and <you> of <town> are cousins, and a third relative carries news between "
            "them, not always as it was said.",
            "<me> y <you>, de <town>, son (primos|primas), y un tercer pariente lleva noticias "
            "de (uno a otro|una a otra), no siempre tal como se dijeron.",
        ),
    ),
    "kin_elder": (
        sides(
            "<me> has not seen <you>, [a nephew|a niece] who lives in <town>, since [he|she] was "
            "a child, and still pictures [him|her] that way.",
            "<you>, an [uncle|aunt] who lives in <town>, has not seen <me> since {he|she} was a "
            "child, and still pictures {him|her} that way.",
            "<me> no ve a <you>, [un sobrino|una sobrina] que vive en <town>, desde que era "
            "[un niño|una niña], y aún [lo|la] imagina así.",
            "<you>, [un tío|una tía] que vive en <town>, no ve a <me> desde que era "
            "{un niño|una niña}, y aún {lo|la} imagina así.",
        ),
        sides(
            "<me> paid for the learning of <you>, [a nephew|a niece] who now lives in <town>, and "
            "has never mentioned it.",
            "<you>, an [uncle|aunt] who now lives in <town>, paid for the learning of <me> and "
            "has never mentioned it.",
            "<me> pagó los estudios de <you>, [un sobrino|una sobrina] que ahora vive en <town>, "
            "y nunca lo ha mencionado.",
            "<you>, [un tío|una tía] que ahora vive en <town>, pagó los estudios de <me> y nunca "
            "lo ha mencionado.",
        ),
        sides(
            "<me> says that <you>, [a nephew|a niece] who lives in <town>, has the family chin "
            "and the family temper; <you> says the same of <me>.",
            "<me> says that <you>, an [uncle|aunt] who lives in <town>, has the family chin and "
            "the family temper; <you> says the same of <me>.",
            "<me> dice que <you>, [un sobrino|una sobrina] que vive en <town>, tiene la barbilla "
            "y el genio de la familia; <you> dice lo mismo de <me>.",
            "<me> dice que <you>, [un tío|una tía] que vive en <town>, tiene la barbilla y el "
            "genio de la familia; <you> dice lo mismo de <me>.",
        ),
        sides(
            "Each year <me> sends <you>, [a nephew|a niece] in <town>, a coat made over from one "
            "of {his|her} own. It always arrives too long.",
            "Each year <you>, an [uncle|aunt] in <town>, sends <me> a coat made over from one of "
            "[his|her] own. It always arrives too long.",
            "Cada año <me> manda a <you>, [un sobrino|una sobrina] que vive en <town>, un abrigo "
            "arreglado a partir de uno propio. Siempre llega largo.",
            "Cada año <you>, [un tío|una tía] que vive en <town>, manda a <me> un abrigo "
            "arreglado a partir de uno propio. Siempre llega largo.",
        ),
        sides(
            "<me> has said before witnesses that <you>, [a nephew|a niece] in <town>, will have "
            "what little {he|she} leaves. The rest of the family has not forgotten it.",
            "<you>, an [uncle|aunt] in <town>, has said before witnesses that <me> will have what "
            "little [he|she] leaves. The rest of the family has not forgotten it.",
            "<me> ha dicho ante testigos que <you>, [un sobrino|una sobrina] que vive en <town>, "
            "recibirá lo poco que deje. Al resto de la familia no se le ha olvidado.",
            "<you>, [un tío|una tía] que vive en <town>, ha dicho ante testigos que <me> recibirá "
            "lo poco que deje. Al resto de la familia no se le ha olvidado.",
        ),
        sides(
            "<me> still tells the tale of the day <you>, [a nephew|a niece] now in <town>, fell "
            "into the well. <you> has long asked to be spared it.",
            "<you>, an [uncle|aunt] now in <town>, still tells the tale of the day <me> fell into "
            "the well. <me> has long asked to be spared it.",
            "<me> aún cuenta el día en que <you>, [un sobrino|una sobrina] que ahora vive en "
            "<town>, se cayó al pozo. <you> hace tiempo que pide que se lo ahorren.",
            "<you>, [un tío|una tía] que ahora vive en <town>, aún cuenta el día en que <me> se "
            "cayó al pozo. <me> hace tiempo que pide que se lo ahorren.",
        ),
        sides(
            "<me> was the only one in the family who took the side of <you>, [a nephew|a niece] "
            "now in <town>, in the quarrel over the trade [he|she] chose.",
            "<you>, an [uncle|aunt] now in <town>, was the only one in the family who took the "
            "side of <me> in the quarrel over the trade {he|she} chose.",
            "<me> fue {el único|la única} de la familia que se puso del lado de <you>, [un "
            "sobrino|una sobrina] que ahora vive en <town>, en la disputa por el oficio que "
            "eligió.",
            "<you>, [un tío|una tía] que ahora vive en <town>, fue [el único|la única] de la "
            "familia que se puso del lado de <me> en la disputa por el oficio que eligió.",
        ),
        sides(
            "<me> sends <you>, [a nephew|a niece] in <town>, advice nobody asked for, and has "
            "been thanked for it just often enough to go on.",
            "<you>, an [uncle|aunt] in <town>, sends <me> advice nobody asked for, and has been "
            "thanked for it just often enough to go on.",
            "<me> manda consejos que nadie ha pedido a <you>, [un sobrino|una sobrina] que vive "
            "en <town>, y se lo han agradecido las veces justas para seguir.",
            "<you>, [un tío|una tía] que vive en <town>, manda consejos que nadie ha pedido a "
            "<me>, y se lo han agradecido las veces justas para seguir.",
        ),
        sides(
            "<me> was there on the day <you>, [a nephew|a niece] now in <town>, was born, and has "
            "never let it be forgotten.",
            "<you>, an [uncle|aunt] now in <town>, was there on the day <me> was born, and has "
            "never let it be forgotten.",
            "<me> estuvo presente el día en que nació <you>, [un sobrino|una sobrina] que ahora "
            "vive en <town>, y nunca ha dejado que se olvide.",
            "<you>, [un tío|una tía] que ahora vive en <town>, estuvo presente el día en que "
            "nació <me>, y nunca ha dejado que se olvide.",
        ),
        sides(
            "<me> sends <you>, [a nephew|a niece] in <town>, whatever the family no longer "
            "needs, and calls it a loan.",
            "<you>, an [uncle|aunt] in <town>, sends <me> whatever the family no longer needs, "
            "and calls it a loan.",
            "<me> manda a <you>, [un sobrino|una sobrina] que vive en <town>, lo que la familia "
            "ya no necesita, y lo llama préstamo.",
            "<you>, [un tío|una tía] que vive en <town>, manda a <me> lo que la familia ya no "
            "necesita, y lo llama préstamo.",
        ),
        sides(
            "<me> visits <you>, [a nephew|a niece] in <town>, once a year and finds fault with "
            "the house. <you> keeps a chair ready all the same.",
            "<you>, an [uncle|aunt] in <town>, visits <me> once a year and finds fault with the "
            "house. <me> keeps a chair ready all the same.",
            "<me> visita una vez al año a <you>, [un sobrino|una sobrina] que vive en <town>, y "
            "critica la casa. <you> tiene preparada una silla de todos modos.",
            "<you>, [un tío|una tía] que vive en <town>, visita una vez al año a <me> y critica "
            "la casa. <me> tiene preparada una silla de todos modos.",
        ),
        sides(
            "<me> taught <you>, [a nephew|a niece] now in <town>, to play dice, and the family "
            "has never forgiven either of them.",
            "<you>, an [uncle|aunt] now in <town>, taught <me> to play dice, and the family has "
            "never forgiven either of them.",
            "<me> enseñó a jugar a los dados a <you>, [un sobrino|una sobrina] que ahora vive en "
            "<town>, y la familia no ha perdonado a (ninguno de los dos|ninguna de las dos).",
            "<you>, [un tío|una tía] que ahora vive en <town>, enseñó a jugar a los dados a "
            "<me>, y la familia no ha perdonado a (ninguno de los dos|ninguna de las dos).",
        ),
    ),
    "foster": (
        same(
            "<me> and <you> of <town> were taken in by the same widow, and each was told that "
            "the other had arrived first.",
            "<me> y <you>, de <town>, fueron (acogidos|acogidas) por la misma viuda, y "
            "(cada uno oyó que el otro|cada una oyó que la otra) había llegado primero.",
        ),
        same(
            "<me> shared a bed and a blanket with <you> of <town> in a house with too many "
            "children, and the two still use the old nicknames.",
            "<me> compartió cama y manta con <you>, de <town>, en una casa con demasiados niños, "
            "y todavía se llaman por los motes de entonces.",
        ),
        same(
            "<me> and <you> of <town> once ran away together from the house that raised them, "
            "and were back by supper. The tale is told differently each time.",
            "<me> y <you>, de <town>, se escaparon una vez (juntos|juntas) de la casa que "
            "(los|las) crió, y estaban de vuelta para la cena. La historia cambia cada vez que "
            "se cuenta.",
        ),
        same(
            "<me> and <you> of <town> were fostered by the same family, who gave them a roof, a "
            "place by the fire and a long list of chores.",
            "<me> y <you>, de <town>, fueron criados por la misma familia, que les dio techo, un "
            "sitio junto al fuego y una larga lista de tareas.",
        ),
        same(
            "The foster parents of <me> and <you> of <town> have died, and the two are all that "
            "is left of that household.",
            "Los padres de crianza de <me> y de <you>, de <town>, han muerto, y "
            "(los dos son|las dos son) todo lo que queda de aquella casa.",
        ),
        same(
            "It was never said whose children <me> and <you> of <town> were. They decided long "
            "ago that it did not matter, and call each other kin.",
            "Nunca se dijo de quién eran hijos <me> y <you>, de <town>. Hace tiempo decidieron "
            "que no importaba, y se llaman parientes.",
        ),
        same(
            "Every year <me> sends word to <you> of <town> on the day the two were taken in. "
            "That date is the nearest thing to a birthday either has.",
            "Cada año <me> manda recado a <you>, de <town>, el día en que (los dos fueron "
            "acogidos|las dos fueron acogidas). Esa fecha es lo más parecido a un cumpleaños que "
            "tienen.",
        ),
        sides(
            "<me> once took the blame for a broken jar that <you> of <town> had dropped, and has "
            "never let <you> forget it.",
            "<you> of <town> once took the blame for a broken jar that <me> had dropped, and has "
            "never let <me> forget it.",
            "<me> cargó una vez con la culpa de una jarra que rompió <you>, de <town>, y nunca ha "
            "dejado que <you> lo olvide.",
            "<you>, de <town>, cargó una vez con la culpa de una jarra que rompió <me>, y nunca "
            "ha dejado que <me> lo olvide.",
        ),
        same(
            "<me> and <you> of <town> were fostered together, and the family that raised them "
            "still argues over which of the two was the worse child.",
            "<me> y <you>, de <town>, se criaron juntos en la misma casa, y la familia que "
            "(los|las) crió aún discute cuál de (los dos fue el peor niño|las dos fue la peor "
            "niña).",
        ),
        same(
            "<me> and <you> of <town> reached the same house in the same winter, and still tell "
            "it as if each had been the one to welcome the other.",
            "<me> y <you>, de <town>, llegaron a la misma casa el mismo invierno, y aún lo "
            "cuentan como si (cada uno hubiera recibido al otro|cada una hubiera recibido a la "
            "otra).",
        ),
        same(
            "<me> and <you> of <town> were raised by the same foster mother, of whom it is said "
            "that she loved neither more than the other. Each knows better.",
            "<me> y <you>, de <town>, se criaron con la misma madre de crianza, de quien se dice "
            "que no quiso más a (ninguno|ninguna). (Cada uno sabe|Cada una sabe) que no es así.",
        ),
        same(
            "<me> and <you> of <town> carry the same scar from the day they fell together out of "
            "the hayloft of the house that raised them.",
            "<me> y <you>, de <town>, llevan la misma cicatriz del día en que (los dos cayeron|"
            "las dos cayeron) juntos del pajar de la casa que (los|las) crió.",
        ),
    ),
    "half_siblings": (
        same(
            "<me> and <you> of <town> had the same father, who kept two households and told each "
            "a different tale.",
            "<me> y <you>, de <town>, tuvieron el mismo padre, que mantuvo dos casas y contó a "
            "cada una una historia distinta.",
        ),
        same(
            "<me> and <you> of <town> share a mother, though each was raised apart from the "
            "other, and they met by chance.",
            "<me> y <you>, de <town>, comparten madre, aunque se criaron por separado, y se "
            "conocieron por casualidad.",
        ),
        same(
            "<me> has the same eyes as <you> of <town>, and the same suspicion about where they "
            "come from. Neither has dared to ask the parent they share.",
            "<me> tiene los mismos ojos que <you>, de <town>, y la misma sospecha sobre su "
            "origen. (Ninguno|Ninguna) se ha atrevido a preguntar al padre o a la madre que "
            "comparten.",
        ),
        same(
            "<you> of <town> is a half-[brother|sister] of <me>, and carried a surname that <me> "
            "had not heard until a year ago.",
            "<you>, de <town>, es [medio hermano|media hermana] de <me>, y llevaba un apellido "
            "que <me> no había oído hasta hace un año.",
        ),
        same(
            "<me> and <you> of <town> are half-siblings who have met three times, always at "
            "funerals.",
            "<me> y <you>, de <town>, son (medios hermanos|medias hermanas) y se han visto tres "
            "veces, siempre en funerales.",
        ),
        same(
            "The will of the parent that <me> and <you> of <town> share named them both, to the "
            "surprise of both families. The matter is not yet settled.",
            "El testamento del padre o de la madre que comparten <me> y <you>, de <town>, (los|las) "
            "nombraba a (los|las) dos, para sorpresa de ambas familias. El asunto sigue sin "
            "resolverse.",
        ),
        sides(
            "<me> was the first to write to <you> of <town> when the secret came out, and waited "
            "a season for the answer.",
            "<you> of <town> was the first to write to <me> when the secret came out, and waited "
            "a season for the answer.",
            "<me> fue {el primero|la primera} en escribir a <you>, de <town>, cuando se supo la "
            "verdad, y esperó una estación la respuesta.",
            "<you>, de <town>, fue [el primero|la primera] en escribir a <me> cuando se supo la "
            "verdad, y esperó una estación la respuesta.",
        ),
        same(
            "<me> and <you> of <town> take so little after the same parent that nobody believes "
            "them kin until they laugh. The laugh is the same.",
            "<me> y <you>, de <town>, se parecen tan poco que nadie cree que sean parientes hasta "
            "que se ríen. La risa es la misma.",
        ),
        sides(
            "The family of <me> pretends that <you> of <town> does not exist, and <me> sends "
            "<you> a gift at midwinter anyway.",
            "The family of <you> pretends that <me> does not exist, and <you> of <town> sends "
            "<me> a gift at midwinter anyway.",
            "La familia de <me> finge que <you>, de <town>, no existe, y <me> manda un regalo a "
            "<you> en pleno invierno de todos modos.",
            "La familia de <you> finge que <me> no existe, y <you>, de <town>, manda un regalo a "
            "<me> en pleno invierno de todos modos.",
        ),
        same(
            "A pedlar who knew both households told <me> and <you> of <town> what neither family "
            "would say: that they share a parent.",
            "Un buhonero que conocía las dos casas contó a <me> y a <you>, de <town>, lo que "
            "ninguna familia quería decir: que comparten padre o madre.",
        ),
        same(
            "<me> and <you> of <town> keep different houses, but have one temper and the same way "
            "of closing a door.",
            "<me> y <you>, de <town>, tienen casas distintas, pero un mismo genio y la misma "
            "manera de cerrar una puerta.",
        ),
        same(
            "Few know it, but <me> and <you> of <town> are half-siblings, and the few take care "
            "not to say so near either family.",
            "Pocos lo saben, pero <me> y <you>, de <town>, son (medios hermanos|medias "
            "hermanas), y esos pocos tienen cuidado de no decirlo cerca de ninguna de las dos "
            "familias.",
        ),
    ),
    "comrades": (
        same(
            "<me> and <you> of <town> were on the same side of a lost battle, and have agreed, "
            "without ever saying so, to call it a draw.",
            "<me> y <you>, de <town>, estuvieron en el mismo bando de una batalla perdida, y han "
            "acordado, sin decirlo nunca, llamarla empate.",
        ),
        same(
            "<me> and <you> of <town> believe that each owes the other a life from the worst day "
            "of the war, and neither will hear otherwise.",
            "<me> y <you>, de <town>, creen que (cada uno le debe la vida al otro|cada una le "
            "debe la vida a la otra) desde el peor día de la guerra, y (ninguno|ninguna) admite "
            "lo contrario.",
        ),
        same(
            "<me> and <you> of <town> each keep half of a broken coin that was the sign of their "
            "company, and have never set the halves side by side.",
            "<me> y <you>, de <town>, guardan cada (uno|una) la mitad de una moneda partida que "
            "era la contraseña de su compañía, y nunca han juntado las mitades.",
        ),
        same(
            "<me> and <you> of <town> served under the same command, and neither will speak ill "
            "of it before the other.",
            "<me> y <you>, de <town>, sirvieron bajo el mismo mando, y (ninguno|ninguna) habla "
            "mal de él delante de (el otro|la otra).",
        ),
        same(
            "<me> and <you> of <town> guarded a gate together for a whole winter, and know each "
            "other's snoring better than their own families do.",
            "<me> y <you>, de <town>, guardaron (juntos|juntas) una puerta todo un invierno, y "
            "conocen el ronquido (uno del otro|una de la otra) mejor que sus propias familias.",
        ),
        same(
            "<me> and <you> of <town> bear a scar from the day their company was cut off, and "
            "each tells the story as the other's courage.",
            "<me> y <you>, de <town>, llevan una cicatriz del día en que su compañía quedó "
            "cercada, y cada (uno|una) cuenta la historia como el valor (del otro|de la otra).",
        ),
        same(
            "<me> and <you> of <town> spent together the winter the pay never came, and still "
            "say that both of them are owed.",
            "<me> y <you>, de <town>, pasaron (juntos|juntas) el invierno en que la paga no "
            "llegó, y todavía dicen que se les debe a (los dos|las dos).",
        ),
        same(
            "When <me> and <you> of <town> meet, the first round is for the cook of the company, "
            "who is remembered more kindly than any officer.",
            "Cuando <me> y <you>, de <town>, se ven, la primera ronda es para el cocinero de la "
            "compañía, a quien recuerdan con más cariño que a cualquier oficial.",
        ),
        same(
            "<me> and <you> of <town> still wake at the same moment of the night from the old habit of the "
            "watch, and joke about it whenever word passes between them.",
            "<me> y <you>, de <town>, aún se despiertan a la misma hora de la noche por la costumbre de la "
            "guardia, y bromean con ello cuando se cruzan recados.",
        ),
        same(
            "<me> and <you> of <town> lost the same friend in the war. Each has wished to speak "
            "of it, and neither has begun.",
            "<me> y <you>, de <town>, perdieron al mismo amigo en la guerra. (Cada uno ha "
            "querido|Cada una ha querido) hablar de ello, y (ninguno|ninguna) ha empezado.",
        ),
        same(
            "When hard times fall on <me> or on <you> of <town>, the old company's custom is "
            "kept: the other sends what can be spared without being asked.",
            "Cuando a <me> o a <you>, de <town>, le van mal las cosas, se cumple la costumbre de "
            "la vieja compañía: (el otro manda|la otra manda) lo que puede sin que se lo "
            "pidan.",
        ),
        same(
            "<me> and <you> of <town> scouted ahead of the same column for two years, and trust "
            "each other's silence more than most people's word.",
            "<me> y <you>, de <town>, exploraron (juntos|juntas) delante de la misma columna "
            "durante dos años, y (cada uno fía más en el silencio del otro|cada una fía más en "
            "el silencio de la otra) que en la palabra de la mayoría.",
        ),
    ),
    "debt": (
        sides(
            "<me> borrowed seed grain from <you> of <town> after a bad harvest, and has paid it "
            "back only in part.",
            "<me> lent seed grain to <you> of <town> after a bad harvest, and has been paid back "
            "only in part.",
            "<me> pidió grano de siembra prestado a <you>, de <town>, tras una mala cosecha, y "
            "solo lo ha devuelto en parte.",
            "<me> prestó grano de siembra a <you>, de <town>, tras una mala cosecha, y solo se "
            "lo han devuelto en parte.",
        ),
        sides(
            "<me> owes <you> of <town> a favour rather than money, and has been asked, so far, "
            "for nothing.",
            "<you> of <town> owes <me> a favour rather than money, and <me> has asked, so far, "
            "for nothing.",
            "<me> le debe un favor, no dinero, a <you>, de <town>, que hasta ahora no ha pedido "
            "nada.",
            "<you>, de <town>, le debe un favor, no dinero, a <me>, y <me> no ha pedido "
            "nada hasta ahora.",
        ),
        sides(
            "<me> put a mark on a note of hand held by <you> of <town>, and has never been quite "
            "sure of the sum written on it.",
            "<me> holds a note of hand marked by <you> of <town>, who has never been quite sure "
            "of the sum written on it.",
            "<me> puso su marca en un pagaré que guarda <you>, de <town>, y nunca ha estado "
            "{del todo seguro|del todo segura} de la suma.",
            "<me> guarda un pagaré marcado por <you>, de <town>, que nunca ha estado [del todo "
            "seguro|del todo segura] de la suma.",
        ),
        sides(
            "<me> pays <you> of <town> back a little every harvest, and each year the sum seems "
            "to grow.",
            "<you> of <town> pays <me> back a little every harvest, and each year the sum seems "
            "to grow.",
            "<me> le devuelve a <you>, de <town>, un poco cada cosecha, y cada año la suma "
            "parece crecer.",
            "<you>, de <town>, le devuelve a <me> un poco cada cosecha, y cada año la suma "
            "parece crecer.",
        ),
        sides(
            "<you> of <town> lent <me> money on the strength of a good name, and <me> fears it "
            "is worth less than <you> believes.",
            "<me> lent money to <you> of <town> on the strength of a good name, and has begun to "
            "fear it is worth less than was thought.",
            "<you>, de <town>, prestó dinero a <me> por confianza en un buen nombre, y <me> teme "
            "que valga menos de lo que <you> cree.",
            "<me> prestó dinero a <you>, de <town>, por confianza en un buen nombre, y empieza a "
            "temer que valga menos de lo que se creía.",
        ),
        sides(
            "<me> owes <you> of <town> a sum that both families have forgotten, though not the "
            "two of them.",
            "<you> of <town> owes <me> a sum that both families have forgotten, though not the "
            "two of them.",
            "<me> le debe a <you>, de <town>, una suma que ambas familias han olvidado, pero no "
            "(ellos|ellas).",
            "<you>, de <town>, le debe a <me> una suma que ambas familias han olvidado, pero no "
            "(ellos|ellas).",
        ),
        sides(
            "<me> borrowed from <you> of <town> to bury a relative decently, and calls it the "
            "best debt ever owed.",
            "<me> lent <you> of <town> the money to bury a relative decently, and has never "
            "mentioned it.",
            "<me> pidió dinero prestado a <you>, de <town>, para enterrar con decoro a un "
            "familiar, y dice que es la mejor deuda que ha tenido.",
            "<me> prestó a <you>, de <town>, el dinero para enterrar con decoro a un familiar, y "
            "nunca lo ha mencionado.",
        ),
        sides(
            "<me> owes <you> of <town> a horse, or the price of one. The horse is long dead, and "
            "the argument over the price is not.",
            "<you> of <town> owes <me> a horse, or the price of one. The horse is long dead, and "
            "the argument over the price is not.",
            "<me> le debe un caballo a <you>, de <town>, o su precio. El caballo murió hace "
            "tiempo, pero la discusión sobre el precio no.",
            "<you>, de <town>, le debe un caballo a <me>, o su precio. El caballo murió hace "
            "tiempo, pero la discusión sobre el precio no.",
        ),
        sides(
            "<me> pays the interest on a loan from <you> of <town> in kind: a basket of whatever "
            "the season brings.",
            "<you> of <town> pays <me> the interest on a loan in kind: a basket of whatever the "
            "season brings.",
            "<me> paga con productos los intereses de un préstamo de <you>, de <town>: una cesta "
            "de lo que dé la estación.",
            "<you>, de <town>, paga con productos a <me> los intereses de un préstamo: una cesta "
            "de lo que dé la estación.",
        ),
        sides(
            "<me> would gladly pay <you> of <town> in full, but <you> keeps finding reasons to "
            "refuse the coins.",
            "<you> of <town> would gladly pay <me> in full, but <me> keeps finding reasons to "
            "refuse the coins.",
            "<me> pagaría {gustoso|gustosa} a <you>, de <town>, lo que le debe, pero <you> "
            "siempre encuentra motivos para rechazar las monedas.",
            "<you>, de <town>, pagaría [gustoso|gustosa] a <me> lo que le debe, pero <me> "
            "siempre encuentra motivos para rechazar las monedas.",
        ),
        sides(
            "<you> of <town> paid a tax on behalf of <me> in a bad year, and neither of them has "
            "forgotten it.",
            "<me> paid a tax on behalf of <you> of <town> in a bad year, and neither of them has "
            "forgotten it.",
            "<you>, de <town>, pagó un impuesto por <me> en un mal año, y (ninguno de los dos|"
            "ninguna de las dos) lo ha olvidado.",
            "<me> pagó un impuesto por <you>, de <town>, en un mal año, y (ninguno de los dos|"
            "ninguna de las dos) lo ha olvidado.",
        ),
        sides(
            "<me> inherited from a parent a debt to <you> of <town>, and nobody can find the "
            "paper that proves it.",
            "<me> inherited from a parent a debt owed by <you> of <town>, and nobody can find "
            "the paper that proves it.",
            "<me> heredó de su familia una deuda con <you>, de <town>, y nadie encuentra el "
            "papel que la prueba.",
            "<me> heredó de su familia una deuda que tiene <you>, de <town>, y nadie encuentra "
            "el papel que la prueba.",
        ),
    ),
    "letters": (
        same(
            "<me> and <you> of <town> have written to each other for twenty years and never once "
            "about anything that mattered, which both take as the sign of a good friendship.",
            "<me> y <you>, de <town>, se escriben desde hace veinte años y nunca han hablado de "
            "nada importante, lo que (ambos|ambas) toman por señal de buena amistad.",
        ),
        same(
            "In the house of <me> the letters of <you> of <town> are read aloud at supper, and "
            "in the house of <you> the letters of <me> are.",
            "En casa de <me> las cartas de <you>, de <town>, se leen en voz alta durante la "
            "cena, y en casa de <you> se leen las de <me>.",
        ),
        same(
            "<me> and <you> of <town> have a bet about who will write first after midwinter. "
            "The loser pays in sealing wax.",
            "<me> y <you>, de <town>, tienen una apuesta sobre quién escribirá primero después "
            "del solsticio de invierno. Quien pierda paga con lacre.",
        ),
        same(
            "<me> keeps the letters of <you> of <town> in a box tied with a ribbon, and does not "
            "admit to owning any box.",
            "<me> guarda las cartas de <you>, de <town>, en una caja atada con una cinta, y no "
            "admite tener ninguna caja.",
        ),
        sides(
            "The handwriting of <you> of <town> is so bad that <me> has had to learn it like a "
            "second tongue.",
            "The handwriting of <me> is so bad that <you> of <town> has had to learn it like a "
            "second tongue.",
            "La letra de <you>, de <town>, es tan mala que <me> ha tenido que aprenderla como "
            "una segunda lengua.",
            "La letra de <me> es tan mala que <you>, de <town>, ha tenido que aprenderla como "
            "una segunda lengua.",
        ),
        same(
            "<me> and <you> of <town> send each other recipes and remedies, and swear they have "
            "never tried any of them.",
            "<me> y <you>, de <town>, se mandan recetas y remedios, y juran que nunca han "
            "probado ninguno.",
        ),
        same(
            "Whenever a merchant goes between <here> and <town>, a letter from <me> or <you> "
            "goes with them, and the merchants have learned to charge for it.",
            "Cada vez que un mercader viaja entre <here> y <town>, lleva una carta de <me> o de "
            "<you>, y los mercaderes han aprendido a cobrar por ello.",
        ),
        same(
            "<me> and <you> of <town> sign their letters with nicknames that only the two of "
            "them understand.",
            "<me> y <you>, de <town>, firman sus cartas con apodos que solo entienden (ellos|"
            "ellas) dos.",
        ),
        same(
            "A letter between <me> and <you> of <town> once reached a stranger of the same name, "
            "who answered so kindly that the three of them now write to one another.",
            "Una carta entre <me> y <you>, de <town>, llegó una vez a un desconocido con el "
            "mismo nombre, que contestó con tanta amabilidad que ahora se escriben los tres.",
        ),
        same(
            "<me> and <you> of <town> debate by letter which of <here> and <town> has the better "
            "bread, and have never settled it.",
            "<me> y <you>, de <town>, debaten por carta cuál de <here> y <town> tiene mejor pan, "
            "y nunca lo han resuelto.",
        ),
        same(
            "The letters between <me> and <you> of <town> are short and rare, and each is read "
            "three times before it is answered.",
            "Las cartas entre <me> y <you>, de <town>, son breves y escasas, y cada una se lee "
            "tres veces antes de contestarla.",
        ),
        same(
            "<me> and <you> of <town> have never met. They began by letter over a misdirected "
            "order, and are firm friends.",
            "<me> y <you>, de <town>, no se conocen en persona. Empezaron escribiéndose por un "
            "encargo mal enviado y son (amigos|amigas) de verdad.",
        ),
    ),
    "apprentice": (
        sides(
            "<me> keeps the first thing <you>, now in <town>, ever made, on a shelf where "
            "visitors cannot miss it.",
            "<you> of <town> keeps the first thing <me> ever made, on a shelf where visitors "
            "cannot miss it.",
            "<me> guarda en un estante, donde las visitas no pueden dejar de verla, la primera "
            "pieza que hizo <you>, ahora en <town>.",
            "<you>, de <town>, guarda en un estante, donde las visitas no pueden dejar de "
            "verla, la primera pieza que hizo <me>.",
        ),
        sides(
            "<me> made <you>, now in <town>, repeat the first lesson twelve times, and [he|she] "
            "still does it that way.",
            "<you> of <town> made <me> repeat the first lesson twelve times, and {he|she} still "
            "does it that way.",
            "<me> hizo repetir doce veces la primera lección a <you>, ahora en <town>, que "
            "todavía la hace así.",
            "<you>, de <town>, hizo repetir doce veces la primera lección a <me>, que todavía "
            "la hace así.",
        ),
        sides(
            "<me> has never told <you> of <town> that the pupil now knows more than the master, "
            "but tells everyone else.",
            "<you> of <town> has never told <me> that the pupil now knows more than the master, "
            "but tells everyone else.",
            "<me> nunca le ha dicho a <you>, de <town>, que ya sabe más que {el maestro|la "
            "maestra}, pero se lo dice a todos los demás.",
            "<you>, de <town>, nunca le ha dicho a <me> que ya sabe más que [el maestro|la "
            "maestra], pero se lo dice a todos los demás.",
        ),
        sides(
            "<me> still sends <you> of <town> the hard jobs, and <you> pretends to complain.",
            "<you> of <town> still sends <me> the hard jobs, and <me> pretends to complain.",
            "<me> aún le manda a <you>, de <town>, los trabajos difíciles, y <you> finge quejarse.",
            "<you>, de <town>, aún le manda a <me> los trabajos difíciles, y <me> finge quejarse.",
        ),
        sides(
            "<me> gave <you> the name of a customer on the day [he|she] left for <town>. It was the "
            "best gift of the whole apprenticeship.",
            "<you> of <town> gave <me> the name of a customer on the day <me> left. It was the "
            "best gift of the whole apprenticeship.",
            "<me> le dio a <you> el nombre de un cliente el día en que se fue a <town>. Fue el "
            "mejor regalo de todo el aprendizaje.",
            "<you>, de <town>, le dio a <me> el nombre de un cliente el día en que <me> se "
            "marchó. Fue el mejor regalo de todo el aprendizaje.",
        ),
        sides(
            "<me> taught <you> of <town> one way to start a piece of work, and <you> has chosen "
            "another. The two still argue over it.",
            "<you> of <town> taught <me> one way to start a piece of work, and <me> has chosen "
            "another. The two still argue over it.",
            "<me> enseñó a <you>, de <town>, una manera de empezar una obra, y <you> ha elegido "
            "otra. Todavía discuten por ello.",
            "<you>, de <town>, enseñó a <me> una manera de empezar una obra, y <me> ha elegido "
            "otra. Todavía discuten por ello.",
        ),
        sides(
            "<me> lent <you> a set of tools to start a workshop in <town>, and has not asked for "
            "them back.",
            "<you> of <town> lent <me> a set of tools to start a workshop, and has not asked for "
            "them back.",
            "<me> prestó sus herramientas a <you> para abrir un taller en <town>, y no las ha "
            "reclamado.",
            "<you>, de <town>, prestó sus herramientas a <me> para abrir un taller, y no las ha "
            "reclamado.",
        ),
        sides(
            "<you> of <town> sends <me> the first piece of each season's work to be judged, and "
            "<me> has never once praised it aloud.",
            "<me> sends <you> of <town> the first piece of each season's work to be judged, and "
            "<you> has never once praised it aloud.",
            "<you>, de <town>, manda a <me> la primera pieza de cada temporada para que la "
            "juzgue, y <me> nunca la ha elogiado en voz alta.",
            "<me> manda a <you>, de <town>, la primera pieza de cada temporada para que la "
            "juzgue, y <you> nunca la ha elogiado en voz alta.",
        ),
        sides(
            "In <town>, <you> is still known as the pupil of <me>, and has learned to take it as "
            "a compliment.",
            "In <here>, <me> is still known as the pupil of <you>, and has learned to take it as "
            "a compliment.",
            "En <town> todavía se conoce a <you> como [discípulo|discípula] de <me>, y ha "
            "aprendido a tomarlo como un halago.",
            "En <here> todavía se conoce a <me> como {discípulo|discípula} de <you>, y ha "
            "aprendido a tomarlo como un halago.",
        ),
        sides(
            "<me> has trained many pupils and can name only a few. <you> of <town> is one of them.",
            "<you> of <town> has trained many pupils and can name only a few. <me> is one of them.",
            "<me> ha formado a muchos aprendices y solo recuerda el nombre de unos pocos. "
            "<you>, de <town>, es [uno de ellos|una de ellas].",
            "<you>, de <town>, ha formado a muchos aprendices y solo recuerda el nombre de unos "
            "pocos. <me> es {uno de ellos|una de ellas}.",
        ),
        sides(
            "<me> taught <you> of <town> a private mark for [his|her] work, and the two can tell "
            "each other's pieces from a stranger's at a glance.",
            "<you> of <town> taught <me> a private mark for {his|her} work, and the two can tell "
            "each other's pieces from a stranger's at a glance.",
            "<me> enseñó a <you>, de <town>, una marca propia para su trabajo, y (ambos|ambas) "
            "reconocen a primera vista las piezas (del otro|de la otra).",
            "<you>, de <town>, enseñó a <me> una marca propia para su trabajo, y (ambos|ambas) "
            "reconocen a primera vista las piezas (del otro|de la otra).",
        ),
        sides(
            "<me> found <you> a place in <town> and has regretted it only when customers compare "
            "prices.",
            "<you> of <town> found <me> a place and has regretted it only when customers compare "
            "prices.",
            "<me> encontró a <you> un puesto en <town> y solo se ha arrepentido cuando los "
            "clientes comparan precios.",
            "<you>, de <town>, encontró un puesto a <me> y solo se ha arrepentido cuando los "
            "clientes comparan precios.",
        ),
    ),
}

_SECRETS_13_A: dict[str, tuple[Wording, ...]] = {
    "comrades": (
        same(
            "One of them deserted before the last battle, and the other has covered for it ever "
            "since.",
            "(Uno de los dos|Una de las dos) desertó antes de la última batalla, y (el otro lo "
            "ha encubierto|la otra lo ha encubierto) desde entonces.",
        ),
        same(
            "The pay chest of the old company was not lost, as the tale goes: <me> and <you> know "
            "where it was buried, and neither has gone back for it.",
            "El cofre de la paga de la vieja compañía no se perdió, como cuenta la historia: "
            "<me> y <you> saben dónde se enterró, y (ninguno|ninguna) ha vuelto a por él.",
        ),
        same(
            "The man they say they left behind was alive when they went, and one of them has "
            "since learned that he lives still, under another name.",
            "El hombre al que dicen haber dejado atrás estaba vivo cuando se marcharon, y "
            "(uno de los dos|una de las dos) ha sabido después que aún vive, con otro nombre.",
        ),
        same(
            "One of them spied for the other side through the whole campaign, and the other knew "
            "and said nothing.",
            "(Uno de los dos|Una de las dos) fue durante toda la campaña espía del otro bando, y "
            "(el otro lo sabía|la otra lo sabía) y calló.",
        ),
        same(
            "A third comrade, now of some standing, owes them both a favour, and they have "
            "agreed never to call it in.",
            "Un tercer compañero, hoy con cierta posición, les debe un favor a (ambos|ambas), y "
            "han acordado no cobrarlo nunca.",
        ),
        same(
            "Each took something from the last camp that the other does not know of, and each "
            "has more than once thought of confessing.",
            "(Cada uno|Cada una) se llevó del último campamento algo que (el otro|la otra) "
            "ignora, y más de una vez ha pensado en confesarlo.",
        ),
    ),
    "debt": (
        same(
            "The money came from a third party, who wants the debt kept alive for reasons of "
            "their own.",
            "El dinero venía de un tercero, que quiere mantener viva la deuda por motivos propios.",
        ),
        same(
            "The sum was paid long ago, but the receipt was lost, and one of them has found it "
            "and said nothing.",
            "La suma se pagó hace tiempo, pero se perdió el recibo, y (uno de los dos|una de las "
            "dos) lo ha encontrado y no ha dicho nada.",
        ),
        same(
            "The loan was spent on something the borrower has kept from everyone, and the lender "
            "has guessed what.",
            "El préstamo se gastó en algo que quien lo pidió ha ocultado a todos, y quien lo "
            "concedió ha adivinado qué.",
        ),
        same(
            "The lender is in worse straits than the borrower, and the debt is all that keeps "
            "the lender's name good.",
            "Quien prestó está peor de fondos que quien debe, y la deuda es lo único que "
            "mantiene bueno su nombre.",
        ),
        same(
            "A rival of one of them has offered to buy the debt, and has not yet been told no.",
            "Un rival de (uno de los dos|una de las dos) ha ofrecido comprar la deuda, y "
            "todavía no le han dicho que no.",
        ),
        same(
            "The debt is paid in news: the borrower tells the lender what is said in the "
            "borrower's town, and the lender asks for little else.",
            "La deuda se paga en noticias: quien debe cuenta a quien prestó lo que se dice en su "
            "lugar, y este apenas pide otra cosa.",
        ),
    ),
    "letters": (
        same(
            "Some of the letters are not written by the one who signs them: somebody else holds "
            "the pen, and the one who receives them has not noticed.",
            "Algunas cartas no las escribe quien las firma: otra persona toma la pluma, y quien "
            "las recibe no lo ha notado.",
        ),
        same(
            "Money travels folded inside the letters, a little at a time, and neither has ever "
            "mentioned it.",
            "Dentro de las cartas viaja dinero doblado, poco a poco, y (ninguno|ninguna) lo ha "
            "mencionado nunca.",
        ),
        same(
            "The letters are the only record of a promise that would shame one of the two "
            "families if it were read out.",
            "Las cartas son el único registro de una promesa que avergonzaría a una de las dos "
            "familias si se leyera en voz alta.",
        ),
        one_way(
            "<me> keeps a copy of every letter, in case the day comes when it is useful to say "
            "what <you> once wrote.",
            "<me> guarda copia de cada carta, por si algún día conviene recordar lo que escribió "
            "<you>.",
        ),
        one_way(
            "<you> can no longer see well enough to write, and a child of the house has been "
            "writing the answers for a year.",
            "<you> ya no ve lo bastante para escribir, y desde hace un año contesta un niño de "
            "la casa.",
        ),
        same(
            "What the letters say about the weather is a code for something else: a harvest, a "
            "rumour, a tax to come.",
            "Lo que las cartas dicen del tiempo es una clave para otra cosa: una cosecha, un "
            "rumor, un impuesto por venir.",
        ),
    ),
}

_WORDINGS_13_B: dict[str, tuple[Wording, ...]] = {
    "betrothed": (
        same(
            "<me> and <you> of <town> were promised to each other by their families, and have met "
            "only twice, both times under the eyes of a chaperone.",
            "<me> y <you>, de <town>, fueron prometid(os|as) por sus familias y solo se han visto "
            "dos veces, siempre con alguien vigilando.",
        ),
        same(
            "<me> wears a ring that <you> of <town> sent, and tells anyone who asks that it is "
            "only a keepsake.",
            "<me> lleva un anillo que le mandó <you>, de <town>, y dice a quien pregunta que es "
            "solo un recuerdo.",
        ),
        same(
            "The wedding of <me> and <you> of <town> has been put off twice: once for a death in "
            "a family, once for a bad harvest.",
            "La boda de <me> y <you>, de <town>, se ha aplazado dos veces: una por un luto en una "
            "familia y otra por una mala cosecha.",
        ),
        same(
            "<me> and <you> of <town> have agreed to marry once the dowry is settled, and the "
            "haggling over it has lasted a year.",
            "<me> y <you>, de <town>, han acordado casarse cuando se cierre la dote, y el regateo "
            "dura ya un año.",
        ),
        same(
            "<me> keeps a lock of hair from <you> of <town> inside a book, and rereads the "
            "letters that came with it.",
            "<me> guarda en un libro un mechón de pelo de <you>, de <town>, y relee las cartas "
            "que lo acompañaban.",
        ),
        same(
            "<me> is to marry <you> of <town> at midsummer, if the two families can agree where "
            "the couple will live.",
            "<me> se casará con <you>, de <town>, a mitad del verano, si las dos familias se "
            "ponen de acuerdo en dónde vivirá la pareja.",
        ),
        same(
            "The match between <me> and <you> of <town> was made by a go-between, and both have "
            "since decided they like it.",
            "Un casamentero concertó el enlace entre <me> y <you>, de <town>, y (los dos|las dos) "
            "han decidido después que les gusta.",
        ),
        same(
            "<me> and <you> of <town> fell in love at a fair, and both families now treat it as "
            "settled without asking either of them.",
            "<me> y <you>, de <town>, se enamoraron en una feria, y las dos familias lo dan ya "
            "por hecho sin preguntar a nadie.",
        ),
        same(
            "<me> has sworn to wait for <you> of <town> for as long as it takes until the two of "
            "them are free to marry.",
            "<me> ha jurado esperar a <you>, de <town>, el tiempo que haga falta hasta que (los "
            "dos|las dos) puedan casarse.",
        ),
        same(
            "Nobody in <here> has met <you> of <town>, the one <me> means to marry, but everyone "
            "has an opinion.",
            "En <here> nadie conoce a <you>, de <town>, [el prometido|la prometida] de <me>, pero "
            "todos tienen su opinión.",
        ),
        same(
            "<me> and <you> of <town> gave each other their word before witnesses, and only a "
            "priest's blessing is missing.",
            "<me> y <you>, de <town>, se dieron palabra de matrimonio ante testigos; solo falta "
            "que un sacerdote lo bendiga.",
        ),
        same(
            "Both families would have preferred another match, but <me> and <you> of <town> made "
            "their own choice and mean to keep it.",
            "Las dos familias habrían preferido otro enlace, pero <me> y <you>, de <town>, han "
            "elegido por su cuenta y piensan mantener la elección.",
        ),
    ),
    "childhood": (
        sides(
            "<me> and <you> were caught stealing from the same orchard in <town> as children, and "
            "still joke about it in their letters.",
            "<me> and <you> were caught stealing from the same orchard here as children, and "
            "still joke about it in their letters.",
            "<me> y <you> fueron sorprendid(os|as) de (niños|niñas) robando en un mismo huerto de "
            "<town>, y aún bromean con ello en sus cartas.",
            "<me> y <you> fueron sorprendid(os|as) de (niños|niñas) robando en un mismo huerto de "
            "aquí, y aún bromean con ello en sus cartas.",
        ),
        sides(
            "<me> carries a scar from a fall out of a tree in <town>, and <you>, who was there, "
            "still takes the blame for it.",
            "<you> carries a scar from a fall out of a tree here, and <me>, who was there, still "
            "takes the blame for it.",
            "<me> lleva la cicatriz de una caída de un árbol de <town>, y <you>, que estaba "
            "presente, aún se siente culpable.",
            "<you> lleva la cicatriz de una caída de un árbol de aquí, y <me>, que estaba "
            "presente, aún se siente culpable.",
        ),
        sides(
            "<me> and <you> swore as children in <town> to open an inn together one day; <me> "
            "left for <here>, and nobody has mentioned it since.",
            "<me> and <you> swore as children here to open an inn together one day; <you> left "
            "for <town>, and nobody has mentioned it since.",
            "<me> y <you> juraron de (niños|niñas), en <town>, abrir juntos una posada algún día; "
            "<me> se vino a <here> y nadie lo ha vuelto a mencionar.",
            "<me> y <you> juraron de (niños|niñas), aquí, abrir juntos una posada algún día; "
            "<you> se fue a <town> y nadie lo ha vuelto a mencionar.",
        ),
        sides(
            "<me> and <you> learned their letters from the same teacher in <town>, and <me> still "
            "writes to <you> on the old teacher's name day.",
            "<me> and <you> learned their letters from the same teacher here, and <you> still "
            "writes to <me> on the old teacher's name day.",
            "<me> y <you> aprendieron las letras con el mismo maestro de <town>, y <me> aún "
            "escribe a <you> el día del santo del viejo maestro.",
            "<me> y <you> aprendieron las letras con el mismo maestro de aquí, y <you> aún "
            "escribe a <me> el día del santo del viejo maestro.",
        ),
        sides(
            "<me> and <you> were neighbours and rivals in <town> as children; <me> left, and "
            "<you> still keeps the old score.",
            "<me> and <you> were neighbours and rivals here as children; <you> left, and <me> "
            "still keeps the old score.",
            "<me> y <you> fueron (vecinos|vecinas) y rivales de (niños|niñas) en <town>; <me> se "
            "marchó y <you> aún lleva la cuenta de las viejas victorias.",
            "<me> y <you> fueron (vecinos|vecinas) y rivales de (niños|niñas) aquí; <you> se "
            "marchó y <me> aún lleva la cuenta de las viejas victorias.",
        ),
        sides(
            "<me> asks <you> in every letter whether the old gate in <town> still hangs crooked.",
            "<you> asks <me> in every letter whether the old gate here still hangs crooked.",
            "<me> pregunta a <you> en cada carta si la vieja puerta de <town> sigue colgando "
            "torcida.",
            "<you> pregunta a <me> en cada carta si la vieja puerta de aquí sigue colgando "
            "torcida.",
        ),
        sides(
            "<me> and <you> were born in the same week in <town>, and each year the two write to "
            "each other on the day.",
            "<me> and <you> were born in the same week here, and each year the two write to each "
            "other on the day.",
            "<me> y <you> nacieron la misma semana en <town>, y cada año se escriben ese día.",
            "<me> y <you> nacieron la misma semana aquí, y cada año se escriben ese día.",
        ),
        sides(
            "<me> and <you> ran errands together as children in <town>; <you> still knows every "
            "shortcut that <me> has forgotten.",
            "<me> and <you> ran errands together as children here; <me> still knows every "
            "shortcut that <you> has forgotten.",
            "<me> y <you> hacían recados (juntos|juntas) de (niños|niñas) en <town>; <you> aún "
            "conoce los atajos que <me> ha olvidado.",
            "<me> y <you> hacían recados (juntos|juntas) de (niños|niñas) aquí; <me> aún conoce "
            "los atajos que <you> ha olvidado.",
        ),
        sides(
            "<you> was <me>'s only friend in <town> as a child, and is still the only one who "
            "uses the old nickname.",
            "<me> was <you>'s only friend here as a child, and is still the only one who uses the "
            "old nickname.",
            "<you> fue [el único amigo|la única amiga] de <me> en <town>, y aún es [el único|la "
            "única] que {lo|la} llama por el viejo apodo.",
            "<me> fue {el único amigo|la única amiga} de <you> aquí, y aún es {el único|la única} "
            "que [lo|la] llama por el viejo apodo.",
        ),
        sides(
            "When <me> left <town> for <here>, <you> kept the other half of a broken coin, and "
            "neither half has ever been spent.",
            "When <you> left for <town>, <me> kept the other half of a broken coin, and neither "
            "half has ever been spent.",
            "Cuando <me> dejó <town> por <here>, <you> se quedó con la otra mitad de una moneda "
            "partida, y ninguna de las dos mitades se ha gastado nunca.",
            "Cuando <you> se fue a <town>, <me> se quedó con la otra mitad de una moneda partida, "
            "y ninguna de las dos mitades se ha gastado nunca.",
        ),
        sides(
            "<me> and <you> sang in the same choir in <town> as children, and the old songs still "
            "turn up in their letters.",
            "<me> and <you> sang in the same choir here as children, and the old songs still turn "
            "up in their letters.",
            "<me> y <you> cantaron de (niños|niñas) en el mismo coro de <town>, y las viejas "
            "canciones siguen saliendo en sus cartas.",
            "<me> y <you> cantaron de (niños|niñas) en el mismo coro de aquí, y las viejas "
            "canciones siguen saliendo en sus cartas.",
        ),
        sides(
            "<me> was sent from <town> to <here> at twelve, and <you> ran beside the cart until "
            "the last house.",
            "<you> was sent from here to <town> at twelve, and <me> ran beside the cart until the "
            "last house.",
            "Enviaron a <me> de <town> a <here>, a los doce años, y <you> corrió junto al carro "
            "hasta la última casa.",
            "Enviaron a <you> de aquí a <town>, a los doce años, y <me> corrió junto al carro "
            "hasta la última casa.",
        ),
    ),
    "split_family": (
        same(
            "<me> and <you> of <town> are kin, but the quarrel between <mystate> and <yourstate> "
            "has taught them to say each other's name only in whispers.",
            "<me> y <you>, de <town>, son parientes, pero la disputa entre <mystate> y "
            "<yourstate> ha enseñado a (los dos|las dos) a nombrarse solo en susurros.",
            states=True,
        ),
        same(
            "<me> has kin in <town>: <you>, whose letters arrive opened and sealed again.",
            "<me> tiene parientes en <town>: <you>, cuyas cartas llegan abiertas y vueltas a "
            "sellar.",
        ),
        same(
            "<me> sends a gift to kin <you> of <town> every midwinter, through a stranger, so "
            "that no officer can say who it comes from.",
            "<me> envía un regalo cada pleno invierno a su pariente <you>, de <town>, por mano de "
            "un desconocido, para que ningún oficial sepa de quién viene.",
        ),
        same(
            "The family of <me> and <you> was split when the line was drawn between <mystate> and "
            "<yourstate>, and they have not sat under the old roof together since.",
            "La familia de <me> y <you> se partió cuando se trazó la frontera entre <mystate> y "
            "<yourstate>, y nunca más se han sentado juntos bajo el viejo techo.",
            states=True,
        ),
        same(
            "Whatever the officers think, <me> and <you> of <town> still share the old family "
            "name, and each answers to it in private.",
            "Digan lo que digan los oficiales, <me> y <you>, de <town>, siguen compartiendo el "
            "viejo nombre de la familia, y (cada uno responde|cada una responde) a él en privado.",
        ),
        same(
            "<me> learned of a death in the family of <town> long after the burial: <you> wrote "
            "at once, but the letter was held at the line.",
            "<me> supo de una muerte en la familia de <town> mucho después del entierro: <you> "
            "escribió enseguida, pero la carta quedó retenida en la frontera.",
        ),
        same(
            "<me> and <you> of <town> agree on one thing: whoever is to blame for the quarrel "
            "between <mystate> and <yourstate>, nobody of theirs is.",
            "<me> y <you>, de <town>, coinciden en una cosa: sea quien sea el culpable de la "
            "disputa entre <mystate> y <yourstate>, no es nadie de su familia.",
            states=True,
        ),
        same(
            "<you> of <town> is kin to <me>, and the family keeps two kinds of toast: one for the "
            "house, and one for the officers.",
            "<you>, de <town>, es pariente de <me>, y en la familia hay dos clases de brindis: "
            "uno para la casa y otro para los oficiales.",
        ),
        same(
            "<me> leaves a chair free for <you> of <town> at every family feast, though it has "
            "stayed empty since the line was closed.",
            "<me> deja una silla libre para <you>, de <town>, en cada banquete de la familia, "
            "aunque desde que se cerró la frontera siempre queda vacía.",
        ),
        same(
            "On feast days <me> and <you> light a candle at the same hour, one in <here> and one "
            "in <town>, and tell nobody.",
            "En los días de fiesta <me> y <you> encienden una vela a la misma hora, una en <here> "
            "y otra en <town>, y no se lo cuentan a nadie.",
        ),
        same(
            "<me> and <you> were close before the line was drawn, and now, if anyone asks, each "
            "speaks of the other only as a distant relative.",
            "<me> y <you> eran muy unid(os|as) antes de la frontera, y ahora, si alguien "
            "pregunta, se nombran (uno a otro|una a otra) solo como un pariente lejano.",
        ),
        same(
            "The quarrel between <mystate> and <yourstate> is neither <me>'s nor <you>'s, yet it "
            "has kept the two apart longer than any quarrel of their own.",
            "La disputa entre <mystate> y <yourstate> no es de <me> ni de <you>, pero (los|las) "
            "ha mantenido separad(os|as) más tiempo que cualquier pelea propia.",
            states=True,
        ),
    ),
    "councils": (
        same(
            "<me> and <you> of <town> hold a joint audience at the autumn fair, where the "
            "complaints of both places are heard side by side.",
            "<me> y <you>, de <town>, celebran una audiencia conjunta en la feria de otoño, donde "
            "se oyen las quejas de los dos lugares.",
        ),
        same(
            "<me> sends <you> of <town> a copy of every new decree, and <you> does the same; "
            "neither admits to copying the other.",
            "<me> envía a <you>, de <town>, copia de cada decreto nuevo, y <you> hace lo mismo; "
            "(ninguno de los dos admite copiar al otro|ninguna de las dos admite copiar a la "
            "otra).",
        ),
        same(
            "<me> and <you> of <town> disagree about grazing and market tolls, and settle it each "
            "spring over one long dinner.",
            "<me> y <you>, de <town>, discrepan sobre los pastos y los portazgos del mercado, y "
            "lo zanjan cada primavera en una larga cena.",
        ),
        same(
            "<you> keeps a seat for <me> at every council of <town>, and <me> has never once "
            "taken it.",
            "<you> guarda un asiento para <me> en cada consejo de <town>, y <me> nunca lo ha "
            "ocupado.",
        ),
        same(
            "The councils of <here> and <town> agreed to share the cost of a new granary, and "
            "<me> and <you> still argue over who owes what.",
            "Los consejos de <here> y de <town> acordaron compartir el coste de un granero nuevo, "
            "y <me> y <you> aún discuten quién debe qué.",
        ),
        same(
            "<me> has the habit of asking <you> of <town> for advice and then doing the opposite, "
            "and <you> has the habit of expecting it.",
            "<me> tiene la costumbre de pedir consejo a <you>, de <town>, y hacer luego lo "
            "contrario, y <you> tiene la de esperarlo.",
        ),
        same(
            "When a boundary stone is disputed, <me> and <you> go to look at it together and "
            "agree to leave it where it was.",
            "Cuando se discute un mojón, <me> y <you> van a verlo (juntos|juntas) y acuerdan "
            "dejarlo donde estaba.",
        ),
        same(
            "<me> and <you> of <town> were rivals for the favour of the same lord, and whoever "
            "lost still sends the other a bottle each year.",
            "<me> y <you>, de <town>, fueron rivales por el favor del mismo señor, y quien perdió "
            "aún manda cada año una botella a quien ganó.",
        ),
        same(
            "<me> asks <you> of <town> to witness every important charter of <here>, and <you> "
            "asks the same in return; neither place trusts its own clerks as much.",
            "<me> pide a <you>, de <town>, que firme como testigo las cartas importantes de "
            "<here>, y <you> pide lo mismo; ninguno de los dos lugares se fía tanto de sus "
            "propios escribanos.",
        ),
        same(
            "On the anniversary of taking office, <me> and <you> send each other a modest gift, "
            "and each hopes the other's will be smaller.",
            "En el aniversario de su toma de cargo, <me> y <you> se mandan un regalo modesto, y "
            "(cada uno espera que el del otro|cada una espera que el de la otra) sea menor.",
        ),
        same(
            "<me> and <you> keep a standing wager on which of the two places will have the better "
            "harvest, paid every year in barrels.",
            "<me> y <you> mantienen una apuesta sobre cuál de los dos lugares tendrá mejor "
            "cosecha, que se paga cada año en barriles.",
        ),
        same(
            "When a lawsuit touches both <here> and <town>, <me> and <you> judge it together, and "
            "neither lets either place win outright.",
            "Cuando un pleito toca a <here> y a <town>, <me> y <you> lo juzgan (juntos|juntas) y "
            "no dejan que ninguno de los dos lugares gane del todo.",
        ),
    ),
    "pilgrims": (
        same(
            "<me> and <you> of <town> hold the same feast on the same night, so that the faithful "
            "of both places can keep vigil together.",
            "<me> y <you>, de <town>, celebran la misma fiesta la misma noche, para que los "
            "fieles de ambos lugares velen juntos.",
        ),
        same(
            "<me> keeps a relic that <you> of <town> says is a copy, and the two argue about it "
            "with great courtesy.",
            "<me> custodia una reliquia que <you>, de <town>, dice que es una copia, y discuten "
            "sobre ella con gran cortesía.",
        ),
        same(
            "Each spring the faithful of <town> bring a candle to <me>, and each autumn those of "
            "<here> bring one to <you>.",
            "Cada primavera los fieles de <town> llevan una vela a <me>, y cada otoño los de "
            "<here> llevan otra a <you>.",
        ),
        same(
            "<me> and <you> of <town> send each other blessings at the turn of each season, and "
            "keep count of whose are better received.",
            "<me> y <you>, de <town>, se mandan bendiciones al cambiar cada estación, y llevan la "
            "cuenta de cuáles se reciben mejor.",
        ),
        same(
            "<me> once healed a pilgrim sent on by <you> of <town>, and the two shrines have "
            "named each other in their prayers since.",
            "<me> curó una vez a un peregrino enviado por <you>, de <town>, y desde entonces los "
            "dos santuarios se nombran en sus oraciones.",
        ),
        same(
            "<me> confesses only to <you> of <town>, and the two make sure to meet once a year "
            "for it.",
            "<me> solo se confiesa con <you>, de <town>, y (los dos|las dos) procuran verse una "
            "vez al año para ello.",
        ),
        same(
            "The hymns of <here> and <town> share a tune, and <me> and <you> each blame the other "
            "for borrowing it.",
            "Los himnos de <here> y de <town> comparten una melodía, y <me> y <you> se acusan "
            "mutuamente de habérsela tomado prestada.",
        ),
        same(
            "<me> and <you> agreed that the sick of either place may seek healing at the other's "
            "shrine without paying the offering twice.",
            "<me> y <you> han acordado que los enfermos de cada lugar puedan buscar alivio en el "
            "santuario del otro sin pagar dos veces la ofrenda.",
        ),
        same(
            "<me> trained under the same master as <you> of <town>, and the two share an unusual "
            "way of blessing bread.",
            "<me> se formó con el mismo maestro que <you>, de <town>, y comparten una forma poco "
            "común de bendecir el pan.",
        ),
        same(
            "<me> and <you> keep a joint fast before the harvest, each in their own place, and "
            "afterwards compare how hungry they were.",
            "<me> y <you> guardan un ayuno conjunto antes de la cosecha, cada cual en su lugar, y "
            "después comparan cuánta hambre pasaron.",
        ),
        same(
            "<me> thinks that <you> of <town> forgives too easily, and <you> thinks that <me> "
            "does not forgive enough.",
            "A <me> le parece que <you>, de <town>, perdona con demasiada facilidad, y a <you> le "
            "parece que <me> perdona muy poco.",
        ),
        same(
            "<me> and <you> swap pulpits once a year, and each congregation goes home pleased "
            "with its own preacher.",
            "<me> y <you> cambian de púlpito una vez al año, y cada congregación vuelve a casa "
            "satisfecha con su propio predicador.",
        ),
    ),
    "watch": (
        same(
            "<me> and <you> of <town> keep a shared list of wanted faces, and each adds names the "
            "other had not heard.",
            "<me> y <you>, de <town>, llevan una lista común de rostros buscados, y (cada uno "
            "añade nombres que el otro|cada una añade nombres que la otra) no conocía.",
        ),
        same(
            "<me> hands over any runaway of <town> who is caught here, and <you> does the same, "
            "without any formal request.",
            "<me> entrega sin trámite a cualquier fugitivo de <town> que cae aquí, y <you> hace "
            "lo mismo.",
        ),
        sides(
            "<you> of <town> once sent back an untouched strongbox stolen in <here>, and <me> has "
            "not forgotten it.",
            "<me> once sent back an untouched strongbox stolen in <town> to <you>, who has not "
            "forgotten it.",
            "<you>, de <town>, devolvió intacto un cofre robado en <here>, y <me> no lo ha "
            "olvidado.",
            "<me> devolvió intacto un cofre robado en <town>, y <you> no lo ha olvidado.",
        ),
        same(
            "<me> and <you> meet twice a year at the boundary stones to swap prisoners, rumours "
            "and a good deal of badly hidden gossip.",
            "<me> y <you> se reúnen dos veces al año en los mojones que separan sus lugares para "
            "intercambiar detenidos, rumores y chismes mal disimulados.",
        ),
        same(
            "<me> sends <you> of <town> a description of every stranger who passes, and <you> "
            "does the same; neither is certain how much of it is true.",
            "<me> manda a <you>, de <town>, la descripción de cada forastero que pasa, y <you> "
            "hace lo mismo; (ninguno de los dos está seguro|ninguna de las dos está segura) de "
            "cuánto es cierto.",
        ),
        same(
            "<me> and <you> share a joke about the man who was arrested in both places on the "
            "same day for the same crime.",
            "<me> y <you> comparten un chiste sobre el hombre al que arrestaron en los dos "
            "lugares el mismo día por el mismo delito.",
        ),
        same(
            "<me> and <you> were recruits together under the same sergeant, and still call each "
            "other by the nicknames he gave them.",
            "<me> y <you> fueron reclutas bajo el mismo sargento, y aún se llaman con los motes "
            "que él les puso.",
        ),
        same(
            "<me> does not trust the patrols of <town>, but trusts <you>, and says so only after "
            "the second cup.",
            "<me> no se fía de las patrullas de <town>, pero sí de <you>, y solo lo dice tras la "
            "segunda copa.",
        ),
        same(
            "When a merchant is robbed between the two places, <me> and <you> each suspect the "
            "other's people first, and are usually wrong.",
            "Cuando roban a un mercader entre los dos lugares, <me> y <you> sospechan primero de "
            "la gente del otro lugar, y casi siempre se equivocan.",
        ),
        same(
            "<me> and <you> have agreed to change the night watch at the same hour in both "
            "places, so that no thief can use the gap.",
            "<me> y <you> han acordado cambiar la guardia de noche a la misma hora en los dos "
            "lugares, para que ningún ladrón aproveche el hueco.",
        ),
        same(
            "<me> once asked <you> of <town> to shelter a witness, and the trial is still waiting "
            "for the witness to return.",
            "<me> pidió una vez a <you>, de <town>, que diera cobijo a un testigo, y el juicio "
            "sigue esperando su regreso.",
        ),
        same(
            "<me> and <you> share the cost of a tracking dog, and each swears it is really theirs.",
            "<me> y <you> se reparten el gasto de un perro rastreador, y (cada uno jura|cada una "
            "jura) que en realidad es suyo.",
        ),
    ),
    "trade": (
        same(
            "<me> and <you> share a warehouse in <town>, and tidy it only when a visit is due.",
            "<me> y <you> comparten un almacén en <town>, y solo lo ordenan cuando toca una "
            "visita.",
        ),
        same(
            "<me> sells its best cloth <you_a> of <town> at a fair price, and <you> sells the "
            "dyes to match.",
            "<me> vende su mejor paño <you_a>, de <town>, a buen precio, y <you> vende los tintes "
            "para igualarlo.",
        ),
        same(
            "The agents of <me> and <you> meet at the fair of <town> each season, and the "
            "haggling is part of the entertainment.",
            "Los agentes de <me> y de <you> se encuentran cada temporada en la feria de <town>, y "
            "el regateo es parte del espectáculo.",
        ),
        same(
            "<me> lends its scales <you_a> at the fair, and <you> lends its weights, so that "
            "nobody can say there is cheating.",
            "<me> presta sus balanzas <you_a> en la feria, y <you> presta sus pesas, para que "
            "nadie pueda hablar de trampas.",
        ),
        same(
            "<me> and <you> have an old rule: whoever is late with a payment stands the other "
            "side a meal at the next fair.",
            "<me> y <you> tienen una regla antigua: quien se retrasa en un pago invita a comer a "
            "la otra parte en la siguiente feria.",
        ),
        same(
            "<me> keeps a ledger of what it owes <you> of <town> in kind: so many sacks, so many "
            "casks, and never a coin.",
            "<me> lleva un libro de lo que debe a <you>, de <town>, en especie: tantos sacos, "
            "tantos toneles, y ni una moneda.",
        ),
        same(
            "The wagons of <me> come back from <town> loaded with whatever <you> could not sell, "
            "and <me> sells it on at a profit.",
            "Las carretas de <me> vuelven de <town> cargadas con lo que <you> no logró vender, y "
            "<me> lo revende con beneficio.",
        ),
        same(
            "<me> and <you> agreed long ago to split the cost of guards for their joint "
            "shipments, and still argue over the size of each share.",
            "<me> y <you> acordaron hace tiempo repartirse el coste de los guardias de sus envíos "
            "comunes, y aún discuten el tamaño de cada parte.",
        ),
        same(
            "<you> of <town> buys the wool of <me> before the shearing, and pays whatever the "
            "season turns out to deserve.",
            "<you>, de <town>, compra la lana de <me> antes de la esquila, y paga lo que la "
            "temporada resulte merecer.",
        ),
        same(
            "A letter of credit from <me> is honoured by <you> in <town>, and the other way "
            "round, and none has been refused in years.",
            "Una letra de crédito de <me> se acepta con <you> en <town>, y al revés, y hace años "
            "que ninguna se rechaza.",
        ),
        same(
            "<me> and <you> each quietly believe that the other cheats a little, and so each "
            "cheats a little less than it would.",
            "<me> y <you> creen en silencio que la otra parte hace un poco de trampa, y por eso "
            "cada parte hace menos trampa de la que haría.",
        ),
        same(
            "<me> and <you> put both marks on some of their wares, and the market of <town> pays "
            "a little more for them.",
            "<me> y <you> ponen las dos marcas en parte de su mercancía, y el mercado de <town> "
            "la paga algo mejor.",
        ),
    ),
    "feud": (
        same(
            "<me> and <you> of <town> have not spoken since a cargo went missing; each blames the "
            "other, and both lost money.",
            "<me> y <you>, de <town>, no se hablan desde que desapareció una carga; se culpan "
            "mutuamente y ambas partes perdieron dinero.",
        ),
        same(
            "The rivalry between <me> and <you> began over a stall at the fair of <town>, and has "
            "outlived those who began it.",
            "La rivalidad entre <me> y <you> empezó por un puesto en la feria de <town>, y ha "
            "sobrevivido a quienes la empezaron.",
        ),
        same(
            "Nobody of <me> will drink in a house that serves <you> of <town>, and the same is "
            "true the other way round.",
            "Nadie de <me> bebe en una casa que sirva a <you>, de <town>, y al revés ocurre lo "
            "mismo.",
        ),
        same(
            "<me> and <you> each tell the market of <town> that the other waters its wine, and "
            "the market has stopped listening.",
            "<me> y <you> van diciendo en el mercado de <town> que la otra parte bautiza el vino, "
            "y el mercado ya no les hace caso.",
        ),
        same(
            "A broken oath lies behind the quarrel of <me> and <you>, and both swear it was the "
            "other who broke it.",
            "Detrás de la disputa entre <me> y <you> hay un juramento roto, y las dos partes "
            "juran que lo rompió la otra.",
        ),
        same(
            "<me> and <you> compete for the same customers in <town>, and have twice undercut "
            "each other into a loss.",
            "<me> y <you> compiten por los mismos clientes en <town>, y se han rebajado los "
            "precios entre sí hasta perder dinero en dos ocasiones.",
        ),
        same(
            "A marriage between a family of <me> and a family of <you> was broken off in public, "
            "and neither door has opened to the other side since.",
            "Se rompió en público un compromiso entre una familia de <me> y otra de <you>, y "
            "desde entonces ninguna de las dos puertas se abre a gente de la otra parte.",
        ),
        same(
            "<me> and <you> each keep an agent in <town> whose only task is to watch the other's "
            "agent.",
            "<me> y <you> tienen un agente en <town> cuya única misión es vigilar al de la otra "
            "parte.",
        ),
        same(
            "The people <me_de> and the people <you_de> pay each other back in small insults, and "
            "visitors to <town> tell the sides apart by the colour of the cloak.",
            "La gente <me_de> y la gente <you_de> se pagan con pequeños insultos, y los "
            "visitantes de <town> distinguen los bandos por el color de la capa.",
        ),
        same(
            "The feud between <me> and <you> is loud but thin: they quietly bought a cargo "
            "together only last year.",
            "La disputa entre <me> y <you> es ruidosa pero poco profunda: el año pasado compraron "
            "en silencio un cargamento a medias.",
        ),
        same(
            "<me> and <you> of <town> settle their quarrels with lawyers rather than knives, and "
            "that is why the feud has lasted so long.",
            "<me> y <you>, de <town>, resuelven sus disputas con abogados y no con cuchillos, y "
            "por eso la disputa dura tanto.",
        ),
        same(
            "On market day in <town> the stalls of <me> and <you> face each other, and the "
            "shouting counts among the attractions.",
            "Los días de mercado en <town>, los puestos de <me> y <you> se miran de frente, y los "
            "gritos cuentan entre las atracciones.",
        ),
    ),
    "smuggling": (
        sides(
            "Barrels with false bottoms go from <me> to <you> in <town>, and the duty collector "
            "is paid a little extra to see poorly.",
            "Barrels with false bottoms come to <me> from <you> in <town>, and the duty collector "
            "is paid a little extra to see poorly.",
            "Barriles con doble fondo van de <me> a <you>, en <town>, y al recaudador le pagan "
            "algo de más para que vea poco.",
            "Barriles con doble fondo llegan a <me> desde <you>, en <town>, y al recaudador le "
            "pagan algo de más para que vea poco.",
        ),
        same(
            "Neither <mystate> nor <yourstate> has ever caught the crossings of <me> and <you>, "
            "and the officers who tried were reassigned.",
            "Ni <mystate> ni <yourstate> han descubierto nunca los cruces de <me> y <you>, y los "
            "oficiales que lo intentaron fueron trasladados.",
            states=True,
        ),
        same(
            "<me> and <you> use a pedlar as go-between, who carries messages in his hat and goods "
            "in his cart, and is thought a fool.",
            "<me> y <you> se sirven de un buhonero como enlace: lleva los mensajes en el sombrero "
            "y las mercancías en el carro, y todos lo creen tonto.",
        ),
        sides(
            "The goods that <me> sends to <you> of <town> are marked as damaged, so that the "
            "officers of <yourstate> pass them without a look.",
            "The goods that <you> of <town> sends to <me> arrive marked as damaged, so that the "
            "officers of <mystate> pass them without a look.",
            "Las mercancías que <me> manda a <you>, de <town>, llegan marcadas como estropeadas, "
            "y los oficiales de <yourstate> las dejan pasar sin mirar.",
            "Las mercancías que <you>, de <town>, manda a <me> llegan marcadas como estropeadas, "
            "y los oficiales de <mystate> las dejan pasar sin mirar.",
            states=True,
        ),
        same(
            "The money of <me> and <you> changes hands inside a church collection box, and the "
            "priest thinks his flock has grown unusually generous.",
            "El dinero de <me> y <you> cambia de manos en el cepillo de una iglesia, y el cura "
            "cree que su rebaño se ha vuelto muy generoso.",
        ),
        same(
            "<me> trades untaxed wine for untaxed cloth with <you> of <town>, and each declares "
            "the other's goods as its own.",
            "<me> cambia vino sin gravar por paño sin gravar con <you>, de <town>, y cada parte "
            "declara las mercancías de la otra como propias.",
        ),
        sides(
            "<me> hides goods meant for <you> of <town> under its own lawful cargo, and counts on "
            "the inspectors being in a hurry.",
            "<me> receives goods hidden under the lawful cargo of <you> of <town>, and counts on "
            "the inspectors being in a hurry.",
            "<me> esconde mercancías para <you>, de <town>, bajo su carga legal, y cuenta con que "
            "los inspectores tengan prisa.",
            "<me> recibe mercancías escondidas bajo la carga legal de <you>, de <town>, y cuenta "
            "con que los inspectores tengan prisa.",
        ),
        same(
            "Every bribe paid to the officials of <mystate> is matched by one paid to those of "
            "<yourstate>, and <me> and <you> keep the books to prove it is fair.",
            "Cada soborno pagado a los oficiales de <mystate> tiene su pareja entre los de "
            "<yourstate>, y <me> y <you> llevan las cuentas para demostrar que es justo.",
            states=True,
        ),
        same(
            "<me> and <you> have a code: three lamps in a window of <town> mean that all is "
            "clear, and nobody speaks of it.",
            "<me> y <you> tienen una clave: tres lámparas en una ventana de <town> significan que "
            "todo está despejado, y de eso no se habla.",
        ),
        same(
            "A traveller who asks too many questions about the dealings of <me> and <you> tends "
            "to find that their purse has been stolen, and their questions with it.",
            "Quien hace demasiadas preguntas sobre los tratos de <me> y <you> suele descubrir que "
            "le han robado la bolsa y las preguntas con ella.",
        ),
        same(
            "It began as a favour between two friends of <me> and <you>, to carry medicine to a "
            "sick relative, and has since become a business.",
            "Todo empezó como un favor entre dos amigos de <me> y <you> para llevar una medicina "
            "a un pariente enfermo, y se ha convertido en negocio.",
        ),
        same(
            "The profits of <me> and <you> from the trade are kept in a common chest in <town>, "
            "which opens only with two keys.",
            "Los beneficios que <me> y <you> sacan del negocio se guardan en un arca común en "
            "<town>, que solo se abre con dos llaves.",
        ),
    ),
}

_SECRETS_13_B: dict[str, tuple[Wording, ...]] = {
    "betrothed": (
        same(
            "One of the two already has another understanding, and the other does not know.",
            "(Uno de los dos|Una de las dos) tiene ya otro compromiso, y (el otro|la otra) no lo "
            "sabe.",
        ),
        one_way(
            "The match is meant to end an old quarrel over land between the two families, and "
            "<you> has not been told.",
            "El enlace sirve para zanjar una vieja disputa de tierras entre las dos familias, y a "
            "<you> nadie se lo ha contado.",
        ),
        same(
            "Somebody sells news of the courtship to whoever will pay, and both families will "
            "hear of it soon.",
            "Alguien vende noticias del noviazgo a quien las pague, y las dos familias se "
            "enterarán pronto.",
        ),
        one_way(
            "<me> loves another, and keeps the engagement only to please a relative who is dying.",
            "<me> quiere a otra persona y mantiene el compromiso solo por complacer a un familiar "
            "que se está muriendo.",
        ),
        one_way(
            "<you> has a child that nobody in the family knows about, and means to tell <me> only "
            "after the wedding.",
            "<you> tiene un hijo o una hija de quien nadie en la familia sabe nada, y piensa "
            "contárselo a <me> solo después de la boda.",
        ),
        same(
            "The dowry exists only on paper: each family is counting on the other to pay it.",
            "La dote solo existe sobre el papel: cada familia cuenta con que la pague la otra.",
        ),
        one_way(
            "<me> accepted the match to get away from home, and would back out tomorrow if "
            "offered something better.",
            "<me> aceptó el compromiso para escapar de su casa y se echaría atrás mañana mismo si "
            "le ofrecieran algo mejor.",
        ),
    ),
    "split_family": (
        same(
            "They are not only kin: they are the last two who know where the family silver was "
            "hidden before the line was drawn.",
            "No solo son parientes: son (los dos últimos|las dos últimas) que saben dónde se "
            "escondió la plata de la familia antes de la frontera.",
        ),
        one_way(
            "An officer has offered <me> a pardon, a post or a pension if <you> can be persuaded "
            "to cross over.",
            "Un oficial ha ofrecido a <me> un perdón, un puesto o una pensión si logra convencer "
            "a <you> de que pase al otro lado.",
        ),
        same(
            "The quarrel that split the family was staged: the two branches agreed to stay on "
            "different sides so that one of them would always be safe.",
            "La disputa que partió a la familia fue una puesta en escena: las dos ramas acordaron "
            "quedarse en lados distintos para que una de ellas estuviera siempre a salvo.",
        ),
        same(
            "An old will leaves an inheritance to both of them, and it can be claimed only by a "
            "meeting that neither side would allow.",
            "Un viejo testamento deja una herencia a (los dos|las dos), y solo puede reclamarse "
            "con un encuentro que ningún lado permitiría.",
        ),
        one_way(
            "<you> has been carrying small things across the line for <me> for years, and thinks "
            "nobody has noticed.",
            "<you> lleva años pasando cosas pequeñas al otro lado de la frontera para <me>, y "
            "cree que nadie se ha dado cuenta.",
        ),
        same(
            "A third relative lives under a false name on the other side, and each of the two "
            "thinks the other knows.",
            "Un tercer pariente vive con nombre falso al otro lado de la frontera, y (cada uno "
            "cree|cada una cree) que (el otro|la otra) lo sabe.",
        ),
        same(
            "Their kinship is the reason an officer let a certain letter through, and he expects "
            "a favour in return.",
            "Su parentesco es la razón por la que un oficial dejó pasar cierta carta, y espera un "
            "favor a cambio.",
        ),
        same(
            "The quarrel began over a marriage that both sides pretend never happened, and its "
            "child is still alive.",
            "La disputa empezó por un matrimonio que ambos lados fingen que nunca ocurrió, y el "
            "hijo de ese matrimonio vive todavía.",
        ),
    ),
    "councils": (
        same(
            "<me> and <you> were once close in more than politics, and the habit of agreement "
            "between their places does not come only from policy.",
            "<me> y <you> fueron en otro tiempo algo más que colegas, y la costumbre de "
            "entendimiento entre sus lugares no nace solo de la política.",
        ),
        one_way(
            "<me> takes bribes from a merchant who profits from the quarrels between the two "
            "places.",
            "<me> acepta sobornos de un mercader que se beneficia de los pleitos entre los dos "
            "lugares.",
        ),
        same(
            "A joint decision of the two places is a forgery: the seal of one of them was used "
            "without its holder knowing.",
            "Una decisión conjunta de los dos lugares es falsa: se usó el sello de uno de ellos "
            "sin que su portador lo supiera.",
        ),
        same(
            "In secret both would like to unite the two places under one council, and each waits "
            "for the other to propose it.",
            "En secreto, a (los dos|las dos) les gustaría unir los dos lugares bajo un mismo "
            "consejo, y (cada uno espera|cada una espera) que lo proponga (el otro|la otra).",
        ),
        one_way(
            "<you> is gravely ill, and <me> is the only one who has been told.",
            "La salud de <you> está gravemente quebrantada, y <me> es la única persona a quien se "
            "lo han dicho.",
        ),
        same(
            "They pass each other the figures of their taxes in advance, and each has adjusted "
            "the numbers to match.",
            "Se pasan por adelantado las cifras de sus impuestos, y (cada uno ha ajustado|cada "
            "una ha ajustado) las suyas para que coincidan.",
        ),
        one_way(
            "<me> holds a letter that proves <you> accepted gifts from a foreign court, and has "
            "not used it.",
            "<me> guarda una carta que prueba que <you> aceptó regalos de una corte extranjera, y "
            "aún no la ha usado.",
        ),
        same(
            "Their friendship is a pact: they agreed to blame each other in public whenever a tax "
            "or a tithe goes up.",
            "Su amistad es un pacto: acordaron culparse en público cada vez que sube un impuesto "
            "o un diezmo.",
        ),
    ),
    "pilgrims": (
        one_way(
            "The relic of <me> is a fake, and <you> knows it and has chosen not to say.",
            "La reliquia de <me> es falsa, y <you> lo sabe y ha decidido callar.",
        ),
        same(
            "Some of the offerings sent to each shrine never arrive: the carrier keeps a fifth "
            "and blames the other place.",
            "Parte de las ofrendas que se envían a cada santuario nunca llega: el porteador se "
            "queda una quinta parte y culpa al otro lugar.",
        ),
        one_way(
            "<me> has lost the faith and keeps the shrine for the sake of those who still have "
            "it; only <you> has been told.",
            "<me> ha perdido la fe y sigue al frente del santuario por quienes aún la tienen; "
            "solo <you> lo sabe.",
        ),
        same(
            "Both shrines claim the same saint, and the bones lie in neither: a former sexton "
            "moved them in secret.",
            "Los dos santuarios reclaman al mismo santo, y los huesos no están en ninguno: un "
            "antiguo sacristán los movió en secreto.",
        ),
        one_way(
            "<you> shares the offerings of the pilgrims among the poor of both places and keeps "
            "no record of it.",
            "<you> reparte entre los pobres de los dos lugares las ofrendas de los peregrinos y "
            "no deja ninguna cuenta.",
        ),
        same(
            "The famous cure that made one of the shrines known was staged: the pilgrim was never "
            "ill.",
            "La famosa curación que dio fama a uno de los santuarios fue un montaje: el peregrino "
            "nunca estuvo enfermo.",
        ),
        same(
            "Each year one pilgrim of each place is sent on to a third shrine that nobody names, "
            "and returns with a sealed letter nobody may read.",
            "Cada año se envía a un peregrino de cada lugar a un tercer santuario que nadie "
            "nombra, y vuelve con una carta sellada que nadie puede leer.",
        ),
        one_way(
            "<me> is quietly writing a new hymn to replace the shared one, and has not told <you>.",
            "<me> está escribiendo en secreto un himno nuevo para sustituir al que comparten, y "
            "no se lo ha dicho a <you>.",
        ),
    ),
    "watch": (
        one_way(
            "<me> looks away from a local smuggling ring because a relative belongs to it, and "
            "<you> is starting to notice.",
            "<me> hace la vista gorda con una banda de contrabandistas porque un pariente forma "
            "parte de ella, y <you> empieza a notarlo.",
        ),
        same(
            "Their agreement was arranged by a thief, who profits from knowing which of them is "
            "on duty.",
            "Su acuerdo lo concertó un ladrón, que se beneficia de saber quién de (los dos|las "
            "dos) está de servicio.",
        ),
        same(
            "A wanted man whom both have sworn to catch is on the payroll of both.",
            "Un hombre buscado, al que (los dos|las dos) han jurado atrapar, cobra en secreto de "
            "(los dos|las dos).",
        ),
        one_way(
            "<you> keeps a hidden list of which of the guards of <me> can be bribed, and has "
            "never used it.",
            "<you> guarda una lista oculta de los guardias de <me> que se pueden sobornar, y "
            "nunca la ha usado.",
        ),
        same(
            "The deserters they swap are always the same few men, sent back and forth each season "
            "for the bounty.",
            "Los desertores que se intercambian son siempre los mismos pocos hombres, enviados de "
            "un lado a otro cada temporada para cobrar la recompensa.",
        ),
        one_way(
            "<me> acts on the orders of a noble to see that <you> is never promoted, and has "
            "begun to regret it.",
            "<me> actúa por orden de un noble para que <you> nunca ascienda, y ha empezado a "
            "arrepentirse.",
        ),
        same(
            "A prisoner listed in the books of both places does not exist: the name was invented "
            "to justify a sum paid from two treasuries.",
            "Un preso que figura en los registros de los dos lugares no existe: el nombre se "
            "inventó para justificar una suma sacada de dos tesorerías.",
        ),
        same(
            "Both watches have orders to leave one particular barn alone, and neither has asked "
            "why.",
            "Las dos guardias tienen orden de no tocar cierto granero, y ninguna ha preguntado "
            "por qué.",
        ),
    ),
    "trade": (
        same(
            "The agreement is signed by <myleader> and <yourleader> in person each year, and the "
            "day one of them is replaced is dreaded by both sides.",
            "Su acuerdo lo firman cada año <myleader> y <yourleader> en persona, y las dos partes "
            "temen el día en que alguno sea sustituido.",
        ),
        one_way(
            "<yourleader> holds a secret share in a rival of <me>, and takes a cut from both.",
            "<yourleader> tiene una participación secreta en un rival de <me>, y cobra de las dos "
            "partes.",
        ),
        same(
            "The goods change hands twice before arriving, and the middleman, who is nobody's "
            "friend, doubles the price.",
            "Las mercancías cambian de manos dos veces antes de llegar, y el intermediario, que "
            "no es amigo de nadie, duplica el precio.",
        ),
        one_way(
            "<me> has been shorting its weights for years, and <yourleader> has just found out "
            "and is deciding what to ask for in return.",
            "<me> lleva años recortando sus pesas, y <yourleader> acaba de descubrirlo y decide "
            "qué pedir a cambio.",
        ),
        same(
            "A third house is quietly buying up the debts that the two owe each other, and could "
            "ruin either on a single day.",
            "Una tercera casa compra en silencio las deudas que se deben entre sí, y podría "
            "arruinar a cualquiera de las dos partes en un solo día.",
        ),
        same(
            "Their best goods are fakes, made in a cellar of <town> and sold as the products of a "
            "distant land.",
            "Sus mejores géneros son falsificaciones, hechas en un sótano de <town> y vendidas "
            "como productos de una tierra lejana.",
        ),
        one_way(
            "<myleader> plans to break the agreement at the next fair, once the warehouse of "
            "<you> is full.",
            "<myleader> piensa romper el acuerdo en la próxima feria, cuando el almacén de <you> "
            "esté lleno.",
        ),
        same(
            "Both sides cheat the same tax collector at the same stall, and each thinks it is the "
            "only one that does.",
            "Las dos partes engañan al mismo recaudador en el mismo puesto, y cada una cree ser "
            "la única que lo hace.",
        ),
    ),
    "feud": (
        same(
            "Both sides take their orders from a single owner in the shadows, who sells each the "
            "secrets of the other.",
            "Las dos partes reciben órdenes de un único dueño en la sombra, que vende a cada una "
            "los secretos de la otra.",
        ),
        one_way(
            "<yourleader> once saved the life of <myleader>, and nobody has ever said so.",
            "<yourleader> salvó una vez la vida de <myleader>, y nadie lo ha dicho nunca.",
        ),
        same(
            "The quarrel is a cover: the two robbed someone together years ago, and the loot is "
            "hidden where only they know.",
            "La disputa es una tapadera: las dos partes robaron juntas hace años, y el botín está "
            "escondido donde solo ellas lo saben.",
        ),
        same(
            "A child of one side was raised by the other, loves both, and is trusted by neither.",
            "Un niño de una de las partes fue criado por la otra, quiere a las dos y no goza de "
            "la confianza de ninguna.",
        ),
        one_way(
            "<me> started the quarrel on purpose, to drive <you> out of a market it wanted for "
            "itself.",
            "<me> provocó la disputa a propósito, para echar a <you> de un mercado que quería "
            "para sí.",
        ),
        same(
            "The truce is already signed and kept in a drawer, waiting for the day when the cost "
            "of the feud passes its profit.",
            "La tregua ya está firmada y guardada en un cajón, a la espera del día en que el "
            "coste de la disputa supere el beneficio.",
        ),
        same(
            "The famous brawl that began the feud never took place: a poet invented it, and both "
            "sides prefer the story.",
            "La famosa pelea que inició el enfrentamiento nunca ocurrió: la inventó un poeta, y "
            "las dos partes prefieren la historia.",
        ),
        one_way(
            "<yourleader> would end the feud, but only if <myleader> is the one to ask.",
            "<yourleader> acabaría con la disputa, pero solo si <myleader> es quien lo pide.",
        ),
    ),
    "smuggling": (
        same(
            "What crosses is not always goods: sometimes it is a person fleeing from one state to "
            "the other, and the price depends on who asks.",
            "No siempre pasan mercancías: a veces es una persona que huye de un estado a otro, y "
            "el precio depende de quién pregunte.",
        ),
        one_way(
            "<yourleader> pays an officer to make sure the crossings go on, and has written down "
            "every payment.",
            "<yourleader> paga a un oficial para que los cruces continúen, y ha anotado cada pago.",
        ),
        same(
            "Each side has a decoy shipment ready to hand the officials whenever the pressure "
            "grows.",
            "Cada parte tiene preparado un cargamento señuelo para entregárselo a los oficiales "
            "cuando aprieten.",
        ),
        same(
            "The goods are real, but half the profit goes to a lord of <mystate> or <yourstate> "
            "who has never been seen at a crossing.",
            "Las mercancías son reales, pero la mitad del beneficio va a un señor de <mystate> o "
            "de <yourstate> a quien nadie ha visto nunca en un cruce.",
            states=True,
        ),
        one_way(
            "<myleader> plans to betray the route to the officials as soon as <yourleader> has "
            "paid for the next shipment.",
            "<myleader> piensa delatar la ruta a los oficiales en cuanto <yourleader> haya pagado "
            "el próximo cargamento.",
        ),
        same(
            "The smugglers have a nickname for the officials in their pay, a children's rhyme "
            "that the officials themselves have never worked out.",
            "Los contrabandistas tienen un apodo para los oficiales que cobran de ellos, una rima "
            "infantil que los propios oficiales nunca han descifrado.",
        ),
        same(
            "Much of the contraband is paid for in favours: messages carried, relatives "
            "sheltered, an eye closed at the right moment.",
            "Gran parte del contrabando se paga con favores: mensajes llevados, parientes "
            "acogidos, un ojo cerrado en el momento justo.",
        ),
        one_way(
            "<me> has been skimming an extra share for years, and <yourleader> pretends not to "
            "see it for fear of ending the arrangement.",
            "<me> se queda desde hace años con una parte de más, y <yourleader> finge no verlo "
            "por miedo a que se acabe el trato.",
        ),
    ),
}

COLOURS_13: dict[str, tuple[Wording, ...]] = {
    "hostile": (
        same(
            "The officers of <mystate> and <yourstate> would call it treason.",
            "Los oficiales de <mystate> y de <yourstate> lo llamarían traición.",
            states=True,
        ),
        same(
            "With <mystate> and <yourstate> at each other's throats, each side has learned to say "
            "less.",
            "Con <mystate> y <yourstate> a la greña, cada lado ha aprendido a decir menos.",
            states=True,
        ),
        same(
            "Since <mystate> and <yourstate> fell out, it is spoken of only behind closed doors.",
            "Desde que <mystate> y <yourstate> se enemistaron, solo se habla de ello a puerta "
            "cerrada.",
            states=True,
        ),
        same(
            "The quarrel between <mystate> and <yourstate> has not broken it, only bent it.",
            "La disputa entre <mystate> y <yourstate> no lo ha roto, solo lo ha torcido.",
            states=True,
        ),
        same(
            "Anyone of <mystate> seen to favour it would be asked why, and so would anyone of "
            "<yourstate>.",
            "Quien en <mystate> se mostrara partidario de ello tendría que dar explicaciones, y "
            "lo mismo en <yourstate>.",
            states=True,
        ),
        same(
            "It survives because <mystate> and <yourstate> are too busy hating each other to "
            "notice.",
            "Sobrevive porque <mystate> y <yourstate> están demasiado ocupados en odiarse para "
            "fijarse.",
            states=True,
        ),
        same(
            "Both <mystate> and <yourstate> have forbidden it in writing, and nobody has paid the "
            "rule any attention.",
            "Tanto <mystate> como <yourstate> lo han prohibido por escrito, y nadie ha hecho caso "
            "de la norma.",
            states=True,
        ),
        same(
            "When news of a clash between <mystate> and <yourstate> arrives, everyone asks first "
            "what it will mean for this.",
            "Cuando llega la noticia de un choque entre <mystate> y <yourstate>, todos se "
            "preguntan primero qué será de esto.",
            states=True,
        ),
        same(
            "Not even the quarrel between <mystate> and <yourstate> has found a way to end it.",
            "Ni siquiera la disputa entre <mystate> y <yourstate> ha encontrado cómo acabar con "
            "ello.",
            states=True,
        ),
        same(
            "Both <mystate> and <yourstate> have spies who know of it, and so far have preferred "
            "to use it as a way of listening.",
            "<mystate> y <yourstate> tienen espías que lo conocen, y hasta ahora han preferido "
            "usarlo para escuchar.",
            states=True,
        ),
    ),
    "allied": (
        same(
            "<mystate> and <yourstate> have signed a treaty of friendship, and this is the part "
            "of it that people really practise.",
            "<mystate> y <yourstate> han firmado un tratado de amistad, y esto es la parte que la "
            "gente practica de verdad.",
            states=True,
        ),
        same(
            "The friendship of <mystate> and <yourstate> keeps it out of trouble.",
            "La amistad entre <mystate> y <yourstate> lo mantiene lejos de los problemas.",
            states=True,
        ),
        same(
            "It is toasted at the feasts that <mystate> and <yourstate> share.",
            "Se brinda por ello en los banquetes que comparten <mystate> y <yourstate>.",
            states=True,
        ),
        same(
            "<mystate> and <yourstate> have long been on friendly terms, and nobody in either "
            "place thinks twice about it.",
            "<mystate> y <yourstate> llevan tiempo en buenos términos, y nadie, en uno u otro "
            "lugar, le da vueltas.",
            states=True,
        ),
        same(
            "With the alliance between <mystate> and <yourstate>, it has the blessing of the "
            "officers on both sides.",
            "Con la alianza entre <mystate> y <yourstate>, cuenta con la bendición de los "
            "oficiales de ambos lados.",
            states=True,
        ),
        same(
            "It is one of the small ways in which <mystate> and <yourstate> show their goodwill.",
            "Es una de las pequeñas maneras con que <mystate> y <yourstate> muestran su buena "
            "voluntad.",
            states=True,
        ),
        same(
            "The alliance between <mystate> and <yourstate> makes it as ordinary as bread.",
            "La alianza entre <mystate> y <yourstate> lo vuelve tan corriente como el pan.",
            states=True,
        ),
        same(
            "Nobody in <mystate> or <yourstate> would think of forbidding it.",
            "Nadie en <mystate> ni en <yourstate> pensaría en prohibirlo.",
            states=True,
        ),
        same(
            "Officials of <mystate> and <yourstate> hold it up as an example of what the alliance "
            "is for.",
            "Los oficiales de <mystate> y de <yourstate> lo citan como ejemplo de para qué sirve "
            "la alianza.",
            states=True,
        ),
        same(
            "It has done more for <mystate> and <yourstate> than any treaty.",
            "Ha hecho más por <mystate> y <yourstate> que cualquier tratado.",
            states=True,
        ),
    ),
    "bound": (
        same(
            "An old oath binds <mystate> to <yourstate>, and this too is part of the debt.",
            "Un viejo juramento ata a <mystate> con <yourstate>, y esto también es parte de la "
            "deuda.",
            states=True,
        ),
        same(
            "It is one of the many small obligations between <mystate> and <yourstate>, where one "
            "side asks and the other must answer.",
            "Es una de las muchas pequeñas obligaciones entre <mystate> y <yourstate>, donde un "
            "lado pide y el otro debe responder.",
            states=True,
        ),
        same(
            "Since an obligation ties <mystate> to <yourstate>, it is never quite free.",
            "Como una obligación ata a <mystate> con <yourstate>, nunca es del todo libre.",
            states=True,
        ),
        same(
            "The fealty between <mystate> and <yourstate> sets the terms, and both sides know who "
            "must give way.",
            "El vasallaje que une a <mystate> y <yourstate> marca las condiciones, y ambos lados "
            "saben quién debe ceder.",
            states=True,
        ),
        same(
            "Tribute flows between <mystate> and <yourstate>, and this follows it like a shadow.",
            "El tributo fluye entre <mystate> y <yourstate>, y esto lo sigue como una sombra.",
            states=True,
        ),
        same(
            "It is tolerated because <mystate> and <yourstate> are not equals, and the stronger "
            "gains by tolerating it.",
            "Se tolera porque <mystate> y <yourstate> no son iguales, y al más fuerte le conviene "
            "tolerarlo.",
            states=True,
        ),
        same(
            "The pact of submission between <mystate> and <yourstate> never mentions it, but "
            "never forbids it either.",
            "El pacto de sumisión entre <mystate> y <yourstate> no lo menciona, pero tampoco lo "
            "prohíbe.",
            states=True,
        ),
        same(
            "When <mystate> and <yourstate> argue about the tribute, this is where the argument "
            "is paid off in small coin.",
            "Cuando <mystate> y <yourstate> discuten por el tributo, aquí se salda la discusión "
            "en moneda pequeña.",
            states=True,
        ),
        same(
            "The weaker of <mystate> and <yourstate> uses it to remind the stronger that it is "
            "needed.",
            "El más débil de <mystate> y <yourstate> lo usa para recordar al más fuerte que se le "
            "necesita.",
            states=True,
        ),
        same(
            "The chain between <mystate> and <yourstate> is long, and this is one of its links.",
            "La cadena que une a <mystate> y <yourstate> es larga, y esto es uno de sus eslabones.",
            states=True,
        ),
    ),
}

WORDINGS_13: dict[str, tuple[Wording, ...]] = {**_WORDINGS_13_A, **_WORDINGS_13_B}

SECRETS_13: dict[str, tuple[Wording, ...]] = {**_SECRETS_13_A, **_SECRETS_13_B}


for _table, _more in ((WORDINGS, WORDINGS_13), (SECRETS, SECRETS_13), (COLOURS, COLOURS_13)):
    for _key, _options in _more.items():
        _table[_key] = (*_table.get(_key, ()), *_options)

HEADING = {"en": "TIES WITH OTHER TOWNS", "es": "LAZOS CON OTRAS POBLACIONES"}

SECRET_LABEL = {"en": "For the game master", "es": "Para el máster"}
