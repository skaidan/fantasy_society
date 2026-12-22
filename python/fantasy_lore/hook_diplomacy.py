"""Rumours about the neighbouring states of a burg, from the diplomacy of its Azgaar state.

Friendship (an ally or a friendly state), tension (a rival or a state it suspects), conflict (an
enemy at war) and tribute (the state is a vassal of the neighbour, or its suzerain). A neutral or
unknown state gives none. Each hook is available only when the profile has such a neighbour, so a
settlement without a world never gets one, and it names that neighbour in the rumour and the
truth. The text claims nothing about the buildings of the settlement.
"""

from random import Random

from .hook_more_diplomacy import extend
from .hook_types import HookTemplate, Slots, hook, kinds, say
from .i18n import Language
from .models import Settlement, SettlementType
from .world_lore import neighbours_of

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

# Content version 4: more variants of these templates, and new templates (appended, never edited)
DIPLOMACY = extend(DIPLOMACY)
