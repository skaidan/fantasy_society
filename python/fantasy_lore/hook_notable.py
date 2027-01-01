"""Hooks that name a notable place of the settlement, by the family of the place.

A hook here needs a place of its family among ``Settlement.notable_places`` and cites it by
its proper name. They are written to hold for any place of the family: they speak of the
customers, the objects, the rooms, the debts and the rivals of the place, never of who runs it
(it may be any of several people) and never of its age, size or custom beyond what every trait
and story of the family already says.

Slots (see ``place_slots``): English has ``{place}``; Spanish has ``{place}``, ``{of_place}``,
``{in_place}`` and ``{to_place}``. A name that opens with its kind ("Altar of the Soft Gate")
takes the article: "the Altar of the Soft Gate", "el Altar de la Puerta Suave", "del Altar...",
"de la Catedral...". The other names are titles and keep their words, but "de" and "a" contract with their article: "The Blue Cauldron",
"del Caldero Azul", "en La Jarra Afortunada". No slot opens a sentence, and the name is never
the subject of a verb or an adjective, so the number and gender of a title never matter.
"""

from random import Random

from .hook_more_notable import extend
from .hook_types import ALL, HookTemplate, Slots, hook, say
from .i18n import Language, with_article_es
from .models import NotablePlace, Settlement
from .places import PREFIXES, family_of
from .places.build import _articles_es


def place_of(settlement: Settlement, family: str) -> NotablePlace:
    """The notable place of a family (a settlement has one place per family at most)."""
    return next(p for p in settlement.notable_places if family_of(p.kind) == family)


def place_slots(place: NotablePlace) -> Slots:
    """The forms of the name of a place inside a sentence, in both languages."""
    en = place.name.en
    es = place.name.es
    if place.kind in PREFIXES:
        article = _articles_es(es)
        return {
            Language.EN: {"place": f"the {en}"},
            Language.ES: {
                "place": f"{article['el']} {es}",
                "of_place": f"{article['del']} {es}",
                "in_place": f"en {article['el']} {es}",
                "to_place": f"a{'l' if article['el'] == 'el' else ' ' + article['el']} {es}",
            },
        }
    return {
        Language.EN: {"place": en},
        Language.ES: {
            "place": es,
            "of_place": with_article_es("de", es),
            "in_place": f"en {es}",
            "to_place": with_article_es("a", es),
        },
    }


def _slots_for(family: str):
    def slots(settlement: Settlement, rng: Random) -> Slots:
        return place_slots(place_of(settlement, family))

    return slots


def _place_hook(key: str, family: str, types: frozenset, text: tuple[str, str, str, str]):
    return hook(
        key,
        types,
        say(*text),
        sources=("notable_places",),
        slots=_slots_for(family),
        place_family=family,
    )


NOTABLE: tuple[HookTemplate, ...] = (
    _place_hook(
        "np_tavern_coins",
        "tavern",
        ALL,
        (
            "The coins that are spent at {place} these days were struck by no mint of the "
            "region, and they keep turning up in other hands.",
            "Las monedas que se gastan estos días {in_place} no las acuñó ninguna ceca de la "
            "región, y no dejan de aparecer en otras manos.",
            "A band of smugglers brings foreign coin over the border and spends it in small "
            "amounts, in the tavern and elsewhere, before it can be traced. A merchant who was "
            "paid with it wants the band found. Follow the coins to their source, or sell "
            "the band the name of the merchant.",
            "Una banda de contrabandistas trae moneda extranjera por la frontera y la gasta en "
            "pequeñas cantidades, en la taberna y en otros sitios, antes de que la rastreen. Un "
            "mercader a quien pagaron con ella quiere encontrar a la banda. Cabe seguir las "
            "monedas hasta su origen, o vender a la banda el nombre del mercader.",
        ),
    ),
    _place_hook(
        "np_tavern_song",
        "tavern",
        ALL,
        (
            "A song nobody knew a month ago is sung every night at {place}, and its second verse "
            "names a ford, a day and an hour.",
            "Hace un mes nadie conocía una canción que ahora se canta cada noche {in_place}, y su "
            "segundo verso nombra un vado, un día y una hora.",
            "A deserter wrote it to warn the family left behind: a force of hired blades will "
            "cross that ford on that day to seize their land. The deserter dares not return, and "
            "the family does not know the song is about them. Carry the warning, or learn who "
            "pays the blades.",
            "Un desertor la compuso para avisar a la familia que dejó atrás: una tropa de "
            "mercenarios cruzará ese vado ese día para quedarse con sus tierras. El desertor no "
            "se atreve a volver, y la familia no sabe que la canción habla de ella. Cabe llevar "
            "el aviso, o averiguar quién paga a los mercenarios.",
        ),
    ),
    _place_hook(
        "np_inn_letter",
        "inn",
        ALL,
        (
            "A guest of {place} left a letter addressed to whoever sleeps in the room next, and "
            "the last three guests have answered it.",
            "Un huésped dejó {in_place} una carta dirigida a quien duerma después en la "
            "habitación, y los tres últimos huéspedes le han hecho caso.",
            "The letter is from a steward kept prisoner by a noble, asking the reader to carry a "
            "message to an ally. Two earlier readers handed it to the wrong person, a rival "
            "who intercepts it and has not yet learned who wrote it. Deliver the message "
            "to the ally before the rival does, or free the steward.",
            "La carta es de un mayordomo que un noble tiene preso, y pide a quien la lea que "
            "lleve un mensaje a un aliado. Dos lectores anteriores se la dieron a la persona "
            "equivocada, un rival que la intercepta y aún no sabe quién la escribió. Hay que "
            "entregar el mensaje al aliado antes que el rival, o liberar al mayordomo.",
        ),
    ),
    _place_hook(
        "np_smith_orders",
        "smith",
        ALL,
        (
            "Someone has ordered the same piece of work three times at {place} under three "
            "different names, and has refused every delivery.",
            "Alguien ha encargado tres veces la misma pieza {in_place} con tres nombres "
            "distintos, y ha rechazado todas las entregas.",
            "The buyer is an agent of a lord who wants a copy of a famous piece of arms and "
            "tests every smith of the region to find one who can match it. The rejected "
            "pieces pile up in a cellar, and the agent has begun to wonder who else should be "
            "kept quiet. Warn the smiths, or sell the lord what each one knows.",
            "El comprador es un agente de un señor que quiere una copia de una pieza de armería "
            "famosa y prueba a cada herrero de la región para dar con uno que la iguale. Las "
            "piezas rechazadas se amontonan en un sótano, y el agente ha empezado a plantearse a "
            "quién más conviene hacer callar. Cabe avisar a los herreros, o vender al señor lo "
            "que sabe cada uno.",
        ),
    ),
    _place_hook(
        "np_smith_nails",
        "smith",
        ALL,
        (
            "A bent nail from {place} is driven into the door of three houses here, and nobody will say who put it there.",
            "Un clavo torcido {of_place} está clavado en la puerta de tres casas de aquí, y nadie dice quién lo puso.",
            "The nails are marks left by a gang of burglars on houses with a good lock worth "
            "opening. Their leader chose that nail because everybody who knows the place can "
            "get one, and so the mark proves nothing. Warn the houses marked, or watch one "
            "and take the thieves in the act.",
            "Los clavos son marcas que deja una cuadrilla de ladrones en casas con una buena "
            "cerradura que merece la pena abrir. Su jefe eligió ese clavo porque cualquiera que "
            "conozca el sitio puede conseguir uno, y así la marca no prueba nada. Cabe avisar a "
            "las casas marcadas, o vigilar una y atrapar a los ladrones con las manos en la "
            "masa.",
        ),
    ),
    _place_hook(
        "np_healer_jars",
        "healer",
        ALL,
        (
            "Three nights running the night bell of {place} was rung and nobody was at the "
            "door; each morning a sealed jar waited on the step.",
            "Tres noches seguidas sonó la campana nocturna {of_place} y no había nadie en la "
            "puerta; cada mañana esperaba en el umbral un tarro sellado.",
            "The jars hold a salve made from a recipe stolen from a noble house, where it "
            "is kept for the family alone. A former servant of the house sends it to where "
            "it is certain to be used, and hides from those who hunt for the thief. "
            "Protect the sender, or sell the sender to the house.",
            "Los tarros contienen un ungüento hecho con una receta robada a una casa noble, que "
            "la guarda solo para la familia. Un antiguo criado de esa casa lo manda adonde seguro "
            "se va a usar, y se esconde de quienes buscan al ladrón. Cabe proteger al remitente, "
            "o venderlo a la casa.",
        ),
    ),
    _place_hook(
        "np_temple_candle",
        "temple",
        ALL,
        (
            "Every week a candle is lit at {place} for a person nobody in the congregation has "
            "ever heard of, and never by the same hand.",
            "Cada semana se enciende una vela {in_place} por una persona que nadie de la "
            "congregación ha oído nombrar jamás, y nunca la enciende la misma mano.",
            "The name is that of a child declared dead by a family to keep an inheritance. The "
            "servants of the house light the candle out of guilt, one at a time, and the child "
            "lives in a distant orphanage under another name. Find the child before the "
            "family hears of the candles, or expose the family.",
            "El nombre es el de un niño que una familia declaró muerto para quedarse con una "
            "herencia. Los criados de la casa encienden la vela por remordimiento, uno cada "
            "vez, y el niño vive en un orfanato lejano con otro nombre. Hay que encontrar al "
            "niño antes de que la familia sepa de las velas, o denunciar a la familia.",
        ),
    ),
    _place_hook(
        "np_shrine_notes",
        "shrine",
        ALL,
        (
            "Among the offerings left at {place}, a folded note is found each dawn, and the "
            "offering beside it is gone.",
            "Entre las ofrendas que se dejan {in_place} aparece cada amanecer una nota doblada, "
            "y la ofrenda que está junto a ella ha desaparecido.",
            "The shrine is a dead drop. A witness of a crime, in hiding, trades notes with a "
            "magistrate's honest clerk, and the offerings pay for the witness's bread. A "
            "third party has begun to read the notes. Guard the exchange, or find "
            "the witness first.",
            "El santuario es un buzón secreto. Un testigo de un crimen, escondido, intercambia "
            "notas con un escribiente honrado de un magistrado, y las ofrendas pagan el pan "
            "del testigo. Un tercero ha empezado a leer las notas. Cabe proteger el "
            "intercambio, o encontrar antes al testigo.",
        ),
    ),
    _place_hook(
        "np_bank_debt",
        "bank",
        ALL,
        (
            "Someone paid at {place} a debt written down generations ago, in the name of a "
            "family that no longer exists.",
            "Alguien saldó {in_place} una deuda anotada hace generaciones, a nombre de una "
            "familia que ya no existe.",
            "The payer is the last survivor of the family, under a false name. The receipt "
            "cancels a lien on ruined land that a noble now holds, and the noble's agents will "
            "pay well for it or for the payer's silence. Escort the survivor to court, or "
            "sell the receipt.",
            "Quien pagó es la última superviviente de la familia, con un nombre falso. El "
            "recibo cancela un gravamen sobre unas tierras arruinadas que ahora tiene un noble, "
            "y los agentes del noble pagarán bien por él o por el silencio de la superviviente. Cabe "
            "acompañarla ante el tribunal, o vender el recibo.",
        ),
    ),
    _place_hook(
        "np_mage_rings",
        "mage",
        ALL,
        (
            "The rings left in the dish at {place} have begun to vanish one by one, and "
            "everyone who left one dreams of the same door.",
            "Los anillos que se dejan en el cuenco {of_place} han empezado a desaparecer uno a "
            "uno, y todos los que dejaron uno sueñan con la misma puerta.",
            "Seven rings are the keys of a sealed tomb far away, bound to each other so "
            "that whoever holds one dreams of the door. A collector with an accomplice among the "
            "customers is gathering all seven, and has six. Find the seventh before the "
            "collector does, or learn what sleeps behind the door.",
            "Siete anillos son las llaves de una tumba sellada lejos de aquí, ligados entre "
            "sí de modo que quien lleva uno sueña con la puerta. Un coleccionista, con un "
            "cómplice entre los clientes, reúne los siete, y tiene seis. Cabe hallar el séptimo "
            "antes que el coleccionista, o averiguar qué duerme tras la puerta.",
        ),
    ),
    _place_hook(
        "np_library_book",
        "library",
        ALL,
        (
            "The same book is signed out at {place} every week, at the same hour, and each "
            "time in a different hand.",
            "El mismo libro se anota como prestado {in_place} cada semana, a la misma hora, y "
            "cada vez con una letra distinta.",
            "The book is the key to a code used by a conspiracy: each reader adds a note "
            "in the margin for the next. The notes tell of a plot against a local figure, and "
            "the plotters do not know their book is read by outsiders. Copy the notes, or "
            "replace the book with a false one.",
            "El libro es la clave de un código que usa una conspiración: cada lector añade una "
            "nota al margen para el siguiente. Las notas hablan de un complot contra un "
            "personaje local, y los conspiradores no saben que su libro lo leen extraños. Cabe "
            "copiar las notas, o cambiar el libro por uno falso.",
        ),
    ),
    _place_hook(
        "np_scribe_letter",
        "scribe",
        ALL,
        (
            "Four people in a week have asked for the same letter at {place}, each addressed to "
            "a different person.",
            "Cuatro personas han encargado en una semana la misma carta {in_place}, cada una "
            "dirigida a alguien distinto.",
            "The letter claims an inheritance from a lord who never existed, and a swindler "
            "sells it for a fee to the hopeful. The first victims have already sold their "
            "possessions to pay the fee. Stop the swindler, or take a share of what "
            "was paid.",
            "La carta reclama una herencia de un señor que nunca existió, y un estafador la "
            "vende a cambio de una tasa a los ilusos. Las primeras víctimas ya han vendido sus "
            "bienes para pagar la tasa. Cabe detener al estafador, o quedarse con una parte de "
            "lo pagado.",
        ),
    ),
    _place_hook(
        "np_stables_horse",
        "stables",
        ALL,
        (
            "A horse stabled at {place} comes back every dawn lathered and muddy to the girth, "
            "with the earth of a place a day's ride away.",
            "Un caballo guardado {in_place} vuelve cada amanecer sudado y embarrado hasta la "
            "cincha, con la tierra de un lugar a un día de camino.",
            "A smuggler's courier pays the stall in advance and rides the horse out at night to "
            "a hidden cache, back before the day's work begins. The cache holds goods stolen "
            "from a caravan, and the merchant who lost it is already asking which stables lodge "
            "the horses of strangers. Follow the horse to the cache, or wait for the courier "
            "at dawn.",
            "Un correo de contrabandistas paga el establo por adelantado y saca el caballo de noche "
            "hasta un escondite, de vuelta antes de que empiece la jornada. El escondite guarda "
            "bienes robados a una caravana, y el mercader que la perdió ya pregunta qué cuadras "
            "alojan caballos de desconocidos. Cabe seguir al caballo hasta el escondite, o esperar "
            "al correo al alba.",
        ),
    ),
    _place_hook(
        "np_food_payer",
        "food",
        ALL,
        (
            "Each dawn someone pays at {place} the meals of a month for strangers, in coins from "
            "three different lands.",
            "Cada amanecer alguien paga {in_place} las comidas de un mes para desconocidos, con "
            "monedas de tres tierras distintas.",
            "The payer is a foreign spy who feeds the poor to learn which of them are desperate "
            "enough to be bought, and keeps a list. Several on the list are already working for "
            "the spy's masters. Warn the people on the list, or turn the spy's own lists "
            "against them.",
            "Quien paga es un espía extranjero que da de comer a los pobres para saber cuáles "
            "están lo bastante desesperados para dejarse comprar, y lleva una lista. Varios de "
            "la lista ya trabajan para los amos del espía. Cabe avisar a los de la lista, o "
            "volver contra el espía sus propias listas.",
        ),
    ),
    _place_hook(
        "np_craft_commission",
        "craft",
        ALL,
        (
            "A commission refused at {place} for being rushed has been taken up by three other "
            "workshops here, and none can deliver it.",
            "Un encargo rechazado {in_place} por las prisas lo han aceptado otros tres talleres de aquí, y ninguno logra entregarlo.",
            "The pieces are the parts of a forged royal seal, ordered one by one from different "
            "hands so that none sees the whole. The buyer is a fence for a forger, and the "
            "deadline is real: the seal is to be used at a signing. Gather the parts, or "
            "sell them to the buyer.",
            "Las piezas son las partes de un sello real falso, encargadas una a una a manos "
            "distintas para que ninguna vea el conjunto. El comprador es el intermediario de un "
            "falsificador, y el plazo es real: el sello se usará en una firma. Cabe reunir las "
            "piezas, o vendérselas al comprador.",
        ),
    ),
    _place_hook(
        "np_guards_contracts",
        "guards",
        ALL,
        (
            "Every contract struck at {place} this season has been for the same road, and nobody "
            "says why.",
            "Todos los contratos cerrados {in_place} esta temporada han sido para el mismo "
            "camino, y nadie dice por qué.",
            "A consortium of merchants moves something precious along that road and hires "
            "many small escorts so that none sees the whole cargo. Bandits have guessed, and "
            "have begun to buy the escorts' routes. Hire on, or guard the cargo directly.",
            "Un consorcio de mercaderes lleva algo valioso por ese camino y contrata muchas "
            "escoltas pequeñas para que ninguna vea toda la carga. Unos bandidos lo han "
            "adivinado y han empezado a comprar las rutas de las escoltas. Cabe contratarse, "
            "o custodiar la carga directamente.",
        ),
    ),
    _place_hook(
        "np_intrigue_book",
        "intrigue",
        ALL,
        (
            "Twice this season a dead person has been found with a grey book from {place} in a "
            "pocket, and the pages were blank both times.",
            "Dos veces esta temporada han hallado a una persona muerta con un libro gris "
            "{of_place} en el bolsillo, y las páginas estaban en blanco las dos veces.",
            "The books are written in an ink that shows only over a flame, and a network "
            "of couriers carries its messages in them. A rival buyer of secrets has killed "
            "two couriers to take the books, and has not learned how to read them. Find the "
            "way to read them, or warn the next courier.",
            "Los libros están escritos con una tinta que solo se ve sobre una llama, y una red "
            "de correos lleva en ellos sus mensajes. Un comprador rival de secretos ha matado a "
            "dos correos para quedarse con los libros, y no ha aprendido a leerlos. Cabe "
            "descubrir cómo se leen, o avisar al próximo correo.",
        ),
    ),
)

# More variants of these templates, and new templates (appended, never edited)
NOTABLE = extend(NOTABLE)
