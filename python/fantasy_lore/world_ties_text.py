"""The words of the ties between neighbouring settlements (whole-world runs).

A wording tells one tie from both sides. ``en`` and ``es`` each hold two texts: the first is said
by the town of the first role of the tie, the second by the town of the second role (a symmetric
tie says the same twice). The marks are:

``<me>``, ``<you>``      the person or faction of this town and of the other one
``<me_de>``, ``<you_de>``, ``<you_a>``  the same after "of" / "to" ("de El Libro Gris", "a La Moneda")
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

from .content import added


@dataclass(frozen=True)
class Wording:
    """One way of telling a tie: the text of each side in each language."""

    en: tuple[str, str]
    es: tuple[str, str]
    # The text names the states of the two towns, so it needs both of them
    states: bool = False
    since: int = 1  # the content version that added it (see ``content``)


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

# Content version 13: twelve more wordings of every kind, more secrets and more colours. They are
# appended (never inserted) and carry ``since=13``, so a tie of an older version draws from the
# same lists, of the same length, as before. Imported here, after the helpers they use.
from .world_ties_text_13 import COLOURS_13, SECRETS_13, WORDINGS_13  # noqa: E402

for _table, _more in ((WORDINGS, WORDINGS_13), (SECRETS, SECRETS_13), (COLOURS, COLOURS_13)):
    for _key, _options in _more.items():
        _table[_key] = (*_table.get(_key, ()), *(added(13, w) for w in _options))

HEADING = {"en": "TIES WITH OTHER TOWNS", "es": "LAZOS CON OTRAS POBLACIONES"}
SECRET_LABEL = {"en": "For the game master", "es": "Para el máster"}
