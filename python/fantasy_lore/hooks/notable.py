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

from ..i18n import Language, with_article_es
from ..models import NotablePlace, Settlement
from ..places import PREFIXES, family_of
from ..places.build import _articles_es
from .growth import Growth
from .templates import ALL, HookTemplate, Slots, hook, say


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


# The rumours about the notable places: more variants and new templates.
#
# Every line of ``TEXT`` is one variant, rumour and truth in English and in Spanish (see
# ``hooks.growth``). A place of a family is named through the slots ``{place}``, ``{of_place}``,
# ``{in_place}`` and ``{to_place}``; no slot opens a sentence or is the subject of one in Spanish.

TEXT = """
== np_tavern_coins
A gambler at {place} pays off losses in tiny silver pieces filed down at the edges, and the same filings keep turning up in the dust of the floor. || Un jugador paga sus pérdidas {in_place} con diminutas piezas de plata limadas por los bordes, y las mismas limaduras aparecen una y otra vez en el polvo del suelo. || The gambler is clipping coins with a file at night and passing them on, and the filings are sold to a silversmith in the next room. A clipped coin is worthless to a merchant who weighs it, and several have been refused. Catch the gambler with the file, or join the silversmith. || Está recortando monedas con una lima de noche y pasándolas, y las limaduras se las vende a un platero de la habitación de al lado. Una moneda recortada no vale nada para un mercader que la pese, y varias ya han sido rechazadas. Cabe pillarlo con la lima, o unirse al platero.
Every night a stranger leaves a coin on the table at {place} and walks out without touching the drink, and the coin is always heads. || Cada noche un forastero deja una moneda en la mesa {in_place} y se marcha sin tocar su bebida, y la moneda siempre cae cara. || The coin is weighted, and the stranger is a go-between using it as a signal to a buyer who watches from a corner. Each coin means a delivery next day at a certain place. The deliveries are stolen goods. Follow a delivery, or take the buyer's place. || La moneda está cargada, y el forastero es un intermediario que la usa como señal para un comprador que vigila desde un rincón. Cada moneda significa una entrega al día siguiente en cierto lugar. Las entregas son bienes robados. Cabe seguir una entrega, o ocupar el lugar del comprador.
Somebody has been paying for every round at {place} with coins stamped with a mark nobody recognises, and the regulars are beginning to refuse them. || Alguien paga todas las rondas {in_place} con monedas marcadas con un sello que nadie reconoce, y los parroquianos empiezan a rechazarlas. || The coins are tokens from a distant gaming house, accepted nowhere else, and the payer is a gambler who has fallen on hard times and is passing off tokens as real money. The gambler is not a bad person, only desperate. Help the gambler, or expose the trick. || Las monedas son fichas de una casa de juego lejana, que no se aceptan en ningún otro sitio, y quien paga es un jugador en mala racha que hace pasar fichas por dinero de verdad. No es mala persona, solo está desesperado. Cabe ayudarlo, o delatarlo.
A pedlar showed a handful of coins at {place} and offered to trade them for local money at a loss, and then left in a hurry. || Un buhonero mostró un puñado de monedas {in_place} y se ofreció a cambiarlas por moneda local con pérdida, y luego se fue con prisa. || The coins were dropped on the road by a caravan that was robbed, and the pedlar picked them up and is afraid. They are a very particular kind that the robbed merchant is offering a reward to find. A clever person could return them and claim it. || Las monedas las dejó caer en el camino una caravana que fue asaltada, y el buhonero las recogió y tiene miedo. Son de una clase muy particular que el mercader robado ofrece una recompensa por encontrar. Una persona lista podría devolverlas y reclamarla.

== np_tavern_song
A girl sings in a corner of {place} each evening, and the verses change to mention whoever has just walked in. || Una muchacha canta cada tarde en un rincón {of_place}, y los versos cambian para mencionar a quien acaba de entrar. || The singer is a pickpocket's lookout, and the verses are signals telling the partners who is carrying a full purse. The partners work the crowd while the room is listening. The singer is young and likes the singing more than the thieving. Catch the partners, or help the singer leave. || Es la vigía de un carterista, y los versos son señales que dicen a sus socios quién lleva la bolsa llena. Los socios trabajan entre la gente mientras la sala escucha. Es joven y le gusta más cantar que robar. Cabe atrapar a sus socios, o ayudarla a marcharse.
They say the tune played at {place} on festival nights is a lullaby, and that every old campaigner who hears it must leave the room. || Dicen que la melodía que se toca {in_place} las noches de fiesta es una nana, y que todo viejo veterano que la oye debe salir de la sala. || The tune was a marching song of a company that was lost in a disaster, and those who survived cannot bear it. The musician who plays it does so on purpose, to provoke a man in the room who gave the order that doomed them. Warn the man, or let the matter play out. || La melodía era una marcha de una compañía que se perdió en un desastre, y los supervivientes no la soportan. El músico que la toca lo hace a propósito, para provocar a un hombre de la sala que dio la orden que los condenó. Cabe avisar al hombre, o dejar que el asunto siga su curso.
Someone has pinned a verse to the door of {place}, and the people who read it go quiet and leave without paying. || Alguien ha clavado un verso en la puerta {of_place}, y quienes lo leen se callan y se van sin pagar. || The verse is a riddle whose answer names a debtor whom half the room is owed money by. The debtor is among the customers. Whoever solves the riddle can name the debtor publicly, or collect a share from those who want the name kept quiet. || El verso es un acertijo cuya respuesta nombra a un deudor al que media sala debe dinero. El deudor está entre los clientes. Quien resuelva el acertijo puede nombrarlo en público, o cobrar una parte de quienes lo quieren callado.
Travellers say a tune whistled at {place} is answered from the road outside, and that the answer is always one note higher. || Los viajeros dicen que a una melodía silbada {in_place} le responden desde el camino de fuera, y que la respuesta es siempre una nota más alta. || Two groups of couriers use the tune to recognise each other without speaking, and the answer's higher note means "safe". If the note is lower, it means danger. A stranger who whistles the wrong tune will be taken for an enemy. Learn the code, or avoid the tune. || Dos grupos de correos usan la melodía para reconocerse sin hablar, y la nota más alta de la respuesta significa «seguro». Si la nota es más baja, significa peligro. Un forastero que silbe la melodía equivocada pasará por enemigo. Cabe aprender el código, o evitar la melodía.

== np_inn_letter
Guests of {place} say the bed in the corner room always feels warm, and the last two who slept in it left without a word before dawn. || Los huéspedes {of_place} dicen que la cama de la habitación del rincón siempre está caliente, y los dos últimos que durmieron en ella se fueron sin una palabra antes del alba. || The room is rented by the hour to a fugitive who sleeps there by day, and the guests are woken by the changeover and slip away embarrassed. The fugitive is wanted for a crime that was never committed. A safe route out would be paid for. || La habitación se alquila por horas a una fugitiva que duerme allí de día, y los huéspedes se despiertan con el relevo y se escabullen avergonzados. La fugitiva es una mujer buscada por un delito que no cometió. Pagará por una ruta segura de salida.
A guest of {place} left a purse of coins under the pillow for whoever sleeps there next, and the last person to find it was robbed on the road. || Un huésped dejó una bolsa de monedas bajo la almohada {in_place} para quien durmiera allí después, y la última persona que la encontró fue asaltada en el camino. || The purse is a bait: a band of robbers leaves it, knowing that the finder will carry money and will be followed. The band has a spy among the staff who tells them when it has been taken. Find the spy, or lay a counter-trap. || La bolsa es un cebo: una banda de ladrones la deja, sabiendo que quien la halle llevará dinero y será seguido. La banda tiene un espía entre el personal que les avisa cuando se la han llevado. Cabe hallar al espía, o tender una contratrampa.
They say the oldest room at {place} has no window and that a guest who spent the night in it came out grey and would not say a word for a week. || Dicen que la habitación más antigua {of_place} no tiene ventana y que un huésped que pasó allí la noche salió gris y no dijo palabra en una semana. || The room hides a closet with a trapdoor to a cellar, where a smuggler keeps the stock, and the guest heard voices at night and was terrified. The smuggler does not mean to harm guests but will if they pry. Report the smuggler, or use the cellar. || La habitación esconde un armario con una trampilla a un sótano, donde un contrabandista guarda su mercancía, y el huésped oyó voces de noche y se aterrorizó. El contrabandista no quiere hacer daño a los huéspedes pero lo hará si fisgan. Cabe denunciarlo, o usar su sótano.
A traveller paid for a room at {place} with a ring that is too fine for the clothes, and has not been seen since. || Un viajero pagó una habitación {in_place} con un anillo demasiado fino para su ropa, y no se le ha vuelto a ver. || The ring was taken from a drowned heir and the traveller is an impostor who has fled to avoid being unmasked. The true heir's family is looking for the ring and will pay generously. The impostor's trail leads along the east road. || El anillo se lo quitó a un heredero ahogado y el viajero es un impostor que ha huido para evitar que lo desenmascaren. La familia del heredero verdadero busca el anillo y pagará con largueza. El rastro del impostor lleva por el camino del este.

== np_smith_orders
A rider leaves a package at {place} every month, and the work it asks for is always a lock without a key. || Un jinete deja un paquete {in_place} cada mes, y el trabajo que pide es siempre una cerradura sin llave. || The locks are for the cells of a private prison run by a lord who holds debtors, and the work is paid in advance by an agent. The forge does not know. A debtor's family has begun to ask about the locks. Find the cells, or sell the lord the next lock. || Las cerraduras son para las celdas de una cárcel privada que dirige un señor que retiene a deudores, y el trabajo lo paga por adelantado un agente. La fragua no lo sabe. La familia de un deudor ha empezado a preguntar por las cerraduras. Cabe hallar las celdas, o vender al señor la próxima cerradura.
Strangers have been bringing broken blades to {place} for repair, always at night, and each blade has been broken in exactly the same place. || Unos forasteros llevan hojas rotas {in_place} para repararlas, siempre de noche, y cada hoja está rota exactamente por el mismo sitio. || The blades are testing a trick: a band is trying a way to break swords at their weakest point, and the repair is part of the experiment. They are mercenaries training for a duel against an enemy whose swords are made at {place}. Warn the forge, or sell the band a flawed blade. || Las hojas son parte de una prueba: una banda ensaya un modo de quebrar espadas por su punto más débil, y la reparación forma parte del experimento. Son mercenarios que se entrenan para un duelo contra un enemigo cuyas espadas se hacen {in_place}. Cabe avisar a la fragua, o vender a la banda una hoja defectuosa.
They say a horseshoe at {place} has been hung above the door upside down, and a customer who set it right found it upside down again by morning. || Dicen que una herradura {in_place} está colgada boca abajo sobre la puerta, y un cliente que la puso bien la halló de nuevo del revés por la mañana. || It is a sign for a ring of horse thieves: the upturned shoe means a good horse is available to take. The sign is placed by a stable-hand who is paid for it. Turn the shoe and watch who comes to turn it back. || Es una señal para una banda de ladrones de caballos: la herradura vuelta significa que hay un buen caballo disponible para llevarse. La señal la pone un mozo de cuadra al que pagan por ello. Cabe girar la herradura y ver quién viene a volverla.
A customer returned a tool to {place} saying it was cursed, and since then three more have come back with the same complaint. || Un cliente devolvió una herramienta {in_place} diciendo que estaba maldita, y desde entonces han vuelto tres más con la misma queja. || The tools were made from a batch of poor iron bought from a trader who sold the same iron to others, and they snap in the cold. The trader has gone, and the buyers are angry. Track the trader, or demand that the forge make good. || Las herramientas se hicieron con un lote de hierro malo comprado a un tratante que vendió el mismo hierro a otros, y se parten con el frío. El tratante se ha ido, y los compradores están furiosos. Cabe rastrearlo, o exigir que la fragua lo repare.

== np_smith_nails
Rust-coloured scratches have appeared on the anvil of {place}, forming letters that nobody can read, and each morning there are more. || Han aparecido rayas color óxido en el yunque {of_place}, formando letras que nadie sabe leer, y cada mañana hay más. || An apprentice is practising a script learned from a travelling clerk, and scratches it in the dark. The script is a code used by a smugglers' guild that has recruited the apprentice. The stakes are not understood. Warn the apprentice, or learn the code. || Un aprendiz practica una escritura que aprendió de un escribiente ambulante, y la raya a oscuras. La escritura es un código usado por un gremio de contrabandistas que lo ha reclutado. No conoce lo que hay en juego. Cabe avisarle, o aprender el código.
A bundle of nails delivered to {place} was found to contain one made of gold, and the customer who ordered them refuses to collect. || Un fardo de clavos entregado {in_place} resultó contener uno de oro, y el cliente que los encargó se niega a recogerlos. || The golden nail is a message in a bundle: a noble is sending a signal to an ally that a plot has support. The customer is the ally and fears being linked. The nail may be returned, melted down or used as bait. || El clavo de oro es un mensaje en un fardo: un noble envía una señal a un aliado de que está dispuesto a unirse a una conjura. El cliente es el aliado y teme que lo relacionen. El clavo puede devolverse, fundirse o usarse como cebo.
They say every nail made at {place} this month has a tiny hollow in the head, and the hollows are filled with wax. || Dicen que todos los clavos hechos {in_place} este mes tienen un diminuto hueco en la cabeza, y que los huecos están rellenos de cera. || The wax seals a grain of a medicine that a builder has asked to be put into the beams of a house, to guard against rot. It works. But the builder is also using the nails as a way to carry something else into a house that is meant to be robbed. Find the house, or buy the secret. || La cera sella un grano de una medicina que un constructor ha pedido meter en las vigas de una casa para protegerla de la podredumbre. Funciona. Pero el constructor usa también los clavos para meter algo más en una casa que piensa robar. Cabe hallar la casa, o comprar el secreto.
A line of children follows a cart to {place} each week, and each child is given a nail to keep. || Una fila de niños sigue a un carro hasta la puerta {of_place} cada semana, y a cada niño se le da un clavo para guardar. || The nails are tokens in a game run by a cooper who rewards good deeds, and the children trade them for treats. It is harmless, but a rival has started to give out cheaper nails and is stealing the children's goodwill. A fair arrangement would settle it. || Los clavos son fichas de un juego que dirige un tonelero que premia las buenas acciones, y los niños los cambian por golosinas. Es inofensivo, pero un rival ha empezado a repartir clavos más baratos y roba la simpatía de los niños. Un arreglo justo lo zanjaría.

== np_healer_jars
Rows of sealed jars have appeared along a shelf at {place}, each labelled with a date several years from now. || Han aparecido hileras de tarros lacrados en un estante {of_place}, cada uno rotulado con una fecha de varios años en adelante. || The jars hold medicine for a client who is dying and wishes to ensure a long supply for a child who will grow up without them. The healer is arranging it quietly. The child has a rare illness, and the supply is the only hope. Someone must see it delivered. || Los tarros contienen medicina para un cliente que se muere y quiere asegurar un largo suministro para un niño al que no verá crecer. La curandera lo arregla discretamente. El niño tiene una enfermedad rara, y el suministro es la única esperanza. Alguien debe ver que se entregue.
A seller of herbs to {place} was found weeping in the lane, and the plants are said to have been refused as poison. || Una mujer que vendía hierbas {in_place} fue hallada llorando en el callejón, y dice que rechazaron sus plantas por venenosas. || The plants were a mistaken variety, and a rival herb-seller deliberately switched them to ruin the seller's name. The seller is honest and poor. The rival is known to the healer. A word to the right person could clear the seller's name and expose the rival. || Las plantas eran una variedad equivocada, y una herbolaria rival las cambió a propósito para arruinar su nombre. Ella es honrada y pobre. La rival es bien conocida. Una palabra a la persona adecuada podría limpiar su nombre y delatar a la rival.
They say a patient who left {place} cured of a fever has not been seen since, and that the family does not wish to be asked. || Dicen que un paciente que salió {of_place} curado de unas fiebres no se ha vuelto a ver, y que su familia no desea que le pregunten. || The patient recovered and left for a far-off place at the urging of the family, who are ashamed of how the illness began: it was caught in a place of ill repute. The healer kept the secret. The family may pay to keep it. || El paciente se recuperó y se fue a un lugar lejano por insistencia de su familia, que se avergüenza de cómo enfermó: lo atacó el mal en un lugar de mala fama. La curandera guardó el secreto. La familia quizá pague por mantenerlo.
Someone has been leaving small coins in a bowl at {place}, and the bowl is emptied by morning though no one will admit to taking them. || Alguien deja pequeñas monedas en un cuenco {in_place}, y el cuenco amanece vacío aunque nadie admite haberlas cogido. || A girl who cannot pay for treatment takes the coins to buy medicine for a sick brother, and believes the bowl is an offering left for the poor. It is meant to pay the healer. The healer sees and says nothing. A discreet friend could help the girl. || Una niña que no puede pagar un tratamiento coge las monedas para comprar medicina para su hermano, y cree que el cuenco es una ofrenda dejada para los pobres. Está pensado para pagar a la curandera. La curandera lo ve y no dice nada. Un amigo discreto podría ayudar a la niña.

== np_temple_candle
Pilgrims say the bells at {place} ring a note too low on certain days, and that on those days the offerings are very rich. || Los peregrinos dicen que las campanas {of_place} suenan una nota demasiado grave ciertos días, y que esos días las ofrendas son muy ricas. || A donor pays for the low note: a man whose daughter was lost on such a day and who wishes to be reminded. The donation is huge. The temple's officers have started to compete over who will ring the bells on those days. Remember the donor, or inquire after the daughter. || Un donante paga la nota grave: un hombre cuya hija se perdió un día así y que desea que se la recuerden. La donación es enorme. Los encargados del templo han empezado a competir por quién tocará las campanas esos días. Cabe recordar al donante, o preguntar por la hija.
A beggar sits at the door of {place} and refuses every coin except those with a particular mark, and the regulars have begun to compete to find them. || Un mendigo se sienta a la puerta {of_place} y rechaza todas las monedas salvo las que llevan cierta marca, y los habituales han empezado a competir por hallarlas. || The mark is that of an old guild, and the beggar is its last member, who collects the coins to pay a debt of honour to the guild's widow. The beggar is proud. The widow lives nearby and is destitute. Reunite them. || La marca es de un viejo gremio, y el mendigo es su último miembro, que reúne las monedas para pagar una deuda de honor a la viuda del gremio. Es orgulloso. La viuda vive cerca y está en la miseria. Cabe reunirlos.
They say the floor of {place} was washed three times last week, always at the same spot, and that the stain returns. || Dicen que el suelo {of_place} se lavó tres veces la semana pasada, siempre en el mismo sitio, y que la mancha vuelve. || It is not blood but a leak of rust-red water from a pipe in the roof, and the staff are afraid to say it is only that, because a rumour of a miracle has begun to draw crowds that bring in money. An honest repairman would put an end to it. || No es sangre sino una gotera de agua rojiza por una cañería del tejado, y el personal teme decir que es solo eso, porque un rumor de milagro ha empezado a atraer multitudes que dejan dinero. Un reparador honrado le pondría fin.
Visitors to {place} have begun to leave their shoes at the door, and somebody has begun to take the best pairs. || Los visitantes {in_place} han empezado a dejar los zapatos en la puerta, y alguien ha empezado a llevarse los mejores pares. || The thief is a boy who sells them to buy bread, and the boy's mother is ill. The boy is not hardened. A kind soul who caught the thief could find some work for the boy, but the congregation wants an example made. || El ladrón es un chico que los vende para comprar pan, y su madre está enferma. No está endurecido. Una persona amable que lo cogiese podría hallarle trabajo, pero la congregación quiere dar un escarmiento.

== np_shrine_notes
Pieces of cloth tied to the railing at {place} have all turned the same grey colour overnight, and the visitors say they were red. || Los trozos de tela atados a la barandilla {of_place} han pasado todos al mismo color gris en una noche, y los visitantes dicen que eran rojos. || A dye-works upstream has spilled something into the stream that feeds the place, and the dye ran. Nobody has noticed the cause. The workers are afraid of being blamed. A word to them could prompt a clean-up and prevent illness. || Una tintorería río arriba ha vertido algo en el arroyo que alimenta el lugar, y el tinte se corrió. Nadie ha notado la causa. Los obreros temen que les echen la culpa. Una palabra a ellos podría provocar una limpieza y evitar enfermedades.
They say a coin left at {place} rolls itself to the door at night and out into the lane. || Dicen que una moneda dejada {in_place} rueda sola hasta la puerta de noche y sale a la calle. || The floor slopes by an inch and the coins roll out. A lame beggar waits in the lane and collects them. The beggar has done so for years, and the visitors are too pleased with the story to correct it. A little tilt-board would fix the story and the floor. || El suelo tiene una pendiente de una pulgada y las monedas ruedan hacia fuera. Un mendigo cojo espera en el callejón y las recoge. Lo hace desde hace años, y los visitantes están demasiado contentos con la historia para corregirla. Una pequeña tabla inclinada arreglaría la historia y el suelo.
A visitor to {place} left a single white flower every day for a week and then stopped, and a second visitor has begun to bring red ones. || Un visitante dejó {in_place} una sola flor blanca cada día durante una semana y luego paró, y un segundo visitante ha empezado a traer flores rojas. || The two visitors are rivals in love for the same woman, and are using the place for messages. The woman does not know. The woman would be surprised, and prefers a third person altogether. The rivals could be brought to see sense. || Los dos visitantes son rivales en amores por la misma mujer, y usan el lugar para enviarse mensajes. Ella no lo sabe. Se sorprendería, y prefiere a una tercera persona. Se podría hacer entrar en razón a los rivales.
They say the visitors to {place} leave the night before a feast and come back at dawn with a fresh sprig of green. || Dicen que los visitantes {of_place} se van la noche antes de una fiesta y vuelven al alba con una rama verde fresca. || The sprigs are cut from a particular tree on private land, and the landholder has begun to find a tree stripped. The reason is not known. A simple request to the landholder would allow the custom to continue lawfully. || Las ramas se cortan de cierto árbol en una finca privada, y el terrateniente ha empezado a hallar su árbol pelado. No sabe por qué. Una petición sencilla al terrateniente permitiría que la costumbre continuase de forma legal.

== np_bank_debt
Notes of hand drawn on {place} are being bought up by a stranger at a discount, and the holders say no questions are asked. || Los pagarés librados {in_place} los compra un forastero con descuento, y los tenedores dicen que no hace preguntas. || The stranger is gathering notes to present them all on one day and bankrupt a debtor who owes the house. The stranger has the means. If the debtor learns, money can be raised; if not, a household will be ruined. Warn the debtor, or buy the notes first. || El forastero reúne pagarés para presentarlos todos un mismo día y arruinar a un deudor que debe a la casa. Tiene medios. Si el deudor se entera, puede reunir dinero; si no, una familia se arruinará. Cabe avisar al deudor, o comprar antes los pagarés.
The ledger at {place} was found open on the counter one morning with one page torn out, and a clerk has not come to work since. || El libro de cuentas {of_place} apareció abierto sobre el mostrador una mañana con una página arrancada, y un escribiente no ha vuelto al trabajo desde entonces. || The page recorded a loan to a great family, and the clerk tore it out after being threatened. The clerk is hiding. The family is not wicked but has much to lose. The clerk will return if protection is guaranteed. || La página registraba un préstamo a una gran familia, y el escribiente la arrancó tras recibir amenazas. Se esconde. La familia no es malvada pero tiene mucho que perder. El escribiente volverá si le garantizan protección.
They say a dead man's account at {place} has been drawn on every month for a year, in a hand that matches the dead man's. || Dicen que de la cuenta de un muerto {in_place} se ha retirado dinero cada mes durante un año, con una letra que coincide con la suya. || The widow forges the signature to keep the household alive, and the house has quietly allowed it out of pity. The account is nearly empty. A new clerk who does not know has begun to ask questions. Smooth it over, or make it official. || Su viuda falsifica su firma para mantener la casa, y la casa lo ha permitido en silencio por compasión. La cuenta está casi vacía. Un escribiente nuevo que no lo sabe ha empezado a preguntar. Cabe arreglarlo con discreción, o regularizarlo.
A customer at {place} paid in full a debt that was thought lost, and was thanked by an official in front of everyone, and then fled. || Un cliente {in_place} pagó por completo una deuda que se daba por perdida, y un encargado le dio las gracias ante todos, y luego huyó. || The customer had been paid to do it by a rival of the debtor, who wanted the debtor's creditor humiliated. The payment was a trap: the money was marked and traced to a theft. The house is now quietly being investigated. Find the rival, or tip off the debtor. || Le habían pagado para hacerlo un rival del deudor, que quería humillar al acreedor del deudor. El pago era una trampa: el dinero estaba marcado y se rastreó hasta un robo. La casa es ahora investigada en silencio. Cabe hallar al rival, o avisar al deudor.

== np_mage_rings
The glow of a small lamp can be seen at {place} each night in a window with the shutters drawn, and a smell of burnt sugar drifts out. || Cada noche se ve el resplandor de una lamparita en una ventana {of_place} con los postigos cerrados, y sale olor a azúcar quemado. || A pupil is making a rare dye in secret to sell and pay for lessons, and the fumes are harmful if breathed too long. The pupil is clever and stubborn. A teacher who discovers it could punish the pupil; a friend could offer a safer way. || Una alumna fabrica en secreto un tinte raro para venderlo y pagar sus lecciones, y los humos son dañinos si se respiran mucho tiempo. Es lista y terca. Un maestro que lo descubra podría castigarla; una amiga podría darle un modo más seguro.
Visitors say a stuffed owl at {place} blinks at those who tell lies, and that two merchants have walked out after meeting its eye. || Los visitantes dicen que un búho disecado {in_place} parpadea ante quienes mienten, y que dos mercaderes se han ido tras cruzar su mirada. || The owl has a hidden thread that someone pulls to make it blink, and the puller sits behind a curtain and judges honesty by instinct. The puller is a shrewd observer and takes a fee from those who want an honest partner. The trade is useful but a few people resent it. || El búho tiene un hilo oculto que alguien tira para hacerlo parpadear, y quien tira se sienta tras una cortina y juzga la honradez por instinto. Es un observador astuto y cobra una tarifa a quienes buscan un socio honrado. Su oficio es útil pero a unos cuantos les molesta.
They say that a tiny door at the back of {place} opens by itself in the early morning and that something small goes in and out. || Dicen que una puertecita al fondo {of_place} se abre sola de madrugada y que algo pequeño entra y sale. || A tame ferret trained by an apprentice runs messages to a nearby house, and the apprentice is in love with someone there. The ferret is quick and well behaved. The messages would embarrass several people. A friendly word could save the apprentice from scandal. || Un hurón domesticado, adiestrado por un aprendiz, lleva mensajes a una casa cercana, y el aprendiz está enamorado de alguien de allí. El hurón es rápido y obediente. Los mensajes avergonzarían a varias personas. Una palabra amable podría librar al aprendiz del escándalo.
A customer at {place} bought a charm for fair weather, and it has rained on the customer's house every day since. || Un cliente compró {in_place} un amuleto para el buen tiempo, y desde entonces llueve en su casa todos los días. || The charm is a harmless trinket, and the rain is a leak in the roof that has not been found. But the customer has begun to harass the shop, and the neighbours think the charm cursed. A friendly roofer would end the matter, and a refund would ease the customer's mind. || El amuleto es una baratija inofensiva, y la lluvia es una gotera de su tejado que no ha hallado. Pero ha empezado a acosar la tienda, y sus vecinos creen que el amuleto está maldito. Un tejador amigo acabaría con el asunto, y un reembolso tranquilizaría al cliente.

== np_library_book
Every morning one volume at {place} is found on the floor, open at a different page, and the pages read in order tell a story. || Cada mañana aparece un volumen en el suelo {of_place}, abierto por una página distinta, y las páginas leídas en orden cuentan una historia. || A night reader leaves the books as a message to a scholar who has been shut out, and the passages chosen outline a petition for a hearing. The scholar's detractors keep reshelving the books. Make the message known, or discover the night reader. || Un lector nocturno deja los libros como mensaje a un erudito al que han apartado, y los pasajes que elige esbozan una petición de audiencia. Los detractores del erudito vuelven a colocar los libros en las estanterías. Cabe dar a conocer el mensaje, o descubrir al lector nocturno.
They say a book on the highest shelf of {place} has been requested by a different stranger every month for ten years, and none has ever read it through. || Dicen que un libro del estante más alto {of_place} lo ha pedido un forastero distinto cada mes durante diez años, y ninguno lo ha leído entero. || The book is a pretext: each stranger is an agent sent to check that the book is still there, because it hides a short will behind the binding. The will names an heir whom a great family would pay to keep forgotten. || El libro es un pretexto: cada forastero es un agente enviado a comprobar que el libro sigue allí, porque esconde un testamento breve tras la encuadernación. El testamento nombra a un heredero al que una gran familia pagaría por mantener en el olvido.
A reader of {place} found a pressed flower in a volume and a note: "Meet me where this grew." Three others have found similar notes. || Un lector encontró una flor prensada en un volumen {of_place} y una nota: «Encuéntrame donde creció esto». Otros tres han hallado notas parecidas. || The notes are a scheme by a lonely scholar who hopes to meet a kindred spirit, and the scholar hides in the stacks. The scholar is shy and sincere. The place named in the notes is a meadow where the scholar sits. A reply would find the scholar. || Las notas son un plan de un erudito solitario que espera conocer a un alma gemela, y que se ha escondido entre las estanterías. Es tímido y sincero. Los lugares nombrados en las notas son un prado donde se sienta. Una respuesta lo encontraría.
Readers say the catalogue at {place} lists a book that is not on the shelf, and that the clerk who finds it for them always seems to forget the title. || Los lectores dicen que el catálogo {of_place} lista un libro que no está en la estantería, y que el empleado que va a buscarlo siempre parece olvidar el título. || The book was removed by order of a lord who wished it forgotten, and the clerks have been told to feign ignorance. A copy survives in a private collection, and its contents embarrass the lord. A seeker could find it. || El libro fue retirado por orden de un señor que quería que se olvidase, y a los empleados se les ha dicho que finjan ignorancia. Una copia sobrevive en una colección privada, y su contenido avergüenza al señor. Un buscador podría hallarla.

== np_scribe_letter
A stack of unsent letters in {place} has been growing for a month, and when the writers come to collect them they are told the postage has been paid by someone. || Una pila de cartas sin enviar crece desde hace un mes {in_place}, y cuando los autores vienen a recogerlas les dicen que alguien ha pagado el porte. || A patron is paying to send the letters of the poor and will not give a name, because of shame at a past as a swindler. The letters are mostly pleas for work, and the replies are surprising. A discreet reconciliation would be welcome. || Un mecenas paga para enviar las cartas de los pobres y no quiere dar su nombre, porque se avergüenza de su pasado de estafador. Las cartas son sobre todo súplicas de trabajo, y las respuestas sorprenden. Agradecería una reconciliación discreta.
They say a letter dictated at {place} was written in a hand that is not the scribe's, and the writer cannot read what it says. || Dicen que una carta dictada {in_place} se escribió con una letra que no es la del escribiente, y el autor no sabe leer lo que pone. || A second writer slipped a different letter in place of the first, with a different message, and the recipient will receive a false request. The substitution is deliberate and malicious. Intercept the letter, or follow the substitute to its source. || Un segundo escritor cambió la carta por otra distinta, con un mensaje diferente, y el destinatario recibirá una petición falsa. La sustitución es deliberada y maliciosa. Cabe interceptar la carta, o seguir al sustituto hasta su origen.
It is said that the ink at {place} has begun to fade overnight, and customers who had contracts drawn there are anxious. || Se dice que la tinta {of_place} empieza a desvanecerse de la noche a la mañana, y los clientes que hicieron redactar allí contratos están angustiados. || A supplier sold a poor ink, and the contracts are fading. The supplier has vanished and others have bought the same ink. A trusted copyist could make fair copies for a fee, and the originals could be kept as proof. || Un proveedor vendió una tinta mala, y los contratos se desvanecen. El proveedor ha desaparecido y otros han comprado la misma tinta. Un copista de confianza podría hacer copias exactas por una tarifa, y los originales podrían guardarse como prueba.
A clerk of {place} was seen copying the same page six times and burning five of the copies, and then writing a seventh. || A un escribiente {of_place} lo vieron copiar seis veces la misma página y quemar cinco de las copias, y luego escribir una séptima. || The page is a will, and the clerk is perfecting a forgery for a client who wants to alter a bequest. The clerk is careful and has done it before. The true will is in a nearby chest. Seize the forgery, or help the true heir. || La página es un testamento, y el escribiente perfecciona una falsificación para un cliente que quiere alterar un legado. Es cuidadoso y lo ha hecho antes. El testamento verdadero está en un arcón cercano. Cabe confiscar la falsificación, o ayudar al heredero legítimo.

== np_stables_horse
A mare at {place} has begun to refuse the saddle of everyone but one old woman who walks in only at dawn. || Una yegua {in_place} ha empezado a rechazar la silla de todos menos de una anciana que solo viene al alba. || The old woman is the horse's former mistress, who sold it in poverty, and the horse remembers. The old woman comes secretly to ride at dawn. The new master is a hard man and would bar the way if it were known. A purchase by a kind person could end their separation. || La anciana es la antigua ama de la yegua, que la vendió por pobreza, y la yegua se acuerda. Viene en secreto a montarla al alba. El nuevo amo de la yegua es un hombre duro. Si se enterase, se lo prohibiría. Una compra de una persona amable podría poner fin a su separación.
The straw at {place} has been found rearranged into patterns every morning for a week, and the stable-boys deny it. || La paja {of_place} aparece cada mañana colocada en dibujos desde hace una semana, y los mozos de cuadra lo niegan. || A child sleeps in the loft and arranges the straw into patterns as a game, hiding from a cruel guardian. The child is thin and clever. The stable-boys have noticed but say nothing. A kind adult could protect the child. || Una niña duerme en el pajar y coloca la paja en dibujos como juego, escondiéndose de un tutor cruel. La niña es delgada y lista. Los mozos de cuadra lo han notado pero no dicen nada. Un adulto bondadoso podría protegerla.
They say a horse left at {place} for a day came back with its hooves painted blue, and the traveller who owned it cannot say who did it. || Dicen que un caballo dejado {in_place} por un día volvió con los cascos pintados de azul, y el viajero que lo poseía no sabe quién fue. || A rival rider painted them as a marker, so allies on the road would recognise the horse and stop the traveller. The traveller is carrying something that rival wants. Wash off the paint and change the route, or lay a trap. || Un jinete rival los pintó como marca, para que sus amigos del camino reconocieran el caballo y detuvieran al viajero. El viajero lleva algo que el rival quiere. Cabe quitar la pintura y cambiar la ruta, o tender una trampa.
A saddle left at {place} for mending has been claimed by three people on the same day, each with a different story. || Una silla dejada {in_place} para arreglar ha sido reclamada por tres personas el mismo día, cada una con una historia distinta. || The saddle hides a pocket sewn into the lining, with a letter that all three want. The first claimant is the sender, the second a rival, the third a thief. The rightful claimant is a messenger who fell ill and has not come. Deliver the saddle to the right person. || La silla esconde un bolsillo cosido en el forro, con una carta que los tres quieren. El primero es el remitente, el segundo un rival, el tercero un ladrón. El destinatario verdadero es un mensajero que cayó enfermo y no ha venido. Cabe entregar la silla a la persona correcta.

== np_food_payer
An unseen hand has begun to leave the bills of the poor, paid and stamped, on the counter at {place}, and the staff cannot say who. || Una mano invisible ha empezado a dejar las cuentas de los pobres, pagadas y selladas, en el mostrador {of_place}, y el personal no sabe quién es. || A former guest who prospered after receiving a free meal years ago is repaying the favour. The giver is a trader of means who comes in a veil, lonely and wishing to be known but afraid of being a burden. A friendly meeting would please the giver. || Una antigua clienta que prosperó tras recibir una comida gratis hace años devuelve el favor. Es una comerciante acomodada que viene con velo. Está sola y le gustaría que la conocieran, pero teme ser una carga. Un encuentro amistoso le agradaría.
They say a stew is sold at {place} at the same price each day, though its contents change, and that the buyers never ask what is in it. || Dicen que se vende un guiso {in_place} al mismo precio cada día, aunque su contenido cambia, y que los compradores nunca preguntan qué lleva. || The stew is made from whatever a rival establishment throws out, and the cook has made a trade of it. The rival has begun to notice shortages and would pay for a private arrangement or prosecute for theft. The matter is trifling but may become ugly. || El guiso se hace con lo que un establecimiento rival tira, y el cocinero ha hecho de ello un negocio. El rival ha empezado a notar faltas. Pagaría por un arreglo privado o denunciaría por robo. El asunto es nimio pero puede volverse feo.
The bread at {place} has been marked on the bottom with a single letter all this week, and the letters, read in order, spell a name. || El pan {of_place} lleva toda esta semana una sola letra marcada en la base, y las letras, leídas en orden, forman un nombre. || The name is that of a boy who was lost in a fire, and the baker marks the loaves in the boy's memory, a private ritual. The name belongs to a family nearby, who have not known. They would be moved. The ritual is the baker's grief. || El nombre es el de un niño que se perdió en un incendio, y quien hornea marca las hogazas en su memoria, un ritual privado. El nombre pertenece a una familia cercana, que no lo sabía. Se emocionarían. El ritual es el duelo de quien hornea.
A cask delivered to {place} has been returned three times by the same man, who insists it is the wrong one, and it is always the same cask. || Un barril entregado {in_place} ha sido devuelto tres veces por el mismo hombre, que insiste en que es el equivocado, y siempre es el mismo barril. || The cask hides a false bottom with a small package that the carrier is trying to deliver to someone, but keeps losing nerve. The package is not illegal but is embarrassing. A word with the carrier would allow the delivery. || El barril esconde un doble fondo con un pequeño paquete que el hombre intenta entregar a alguien, pero cada vez pierde el valor. El paquete no es ilegal pero es embarazoso. Una palabra con él permitiría la entrega.

== np_craft_commission
A customer at {place} left a half-finished order and a deposit, and has not returned, and the pieces keep being finished by someone else in the night. || Un cliente dejó {in_place} un encargo a medias y una señal, y no ha vuelto, y las piezas las sigue terminando otra persona de noche. || A journeyman who was dismissed finishes them in secret, because the work was an own design and the wish is to see it complete. No theft is meant and the work would be signed if allowed. The workshop might take the journeyman back if the matter is explained. || Un oficial que fue despedido las termina en secreto, porque el trabajo era diseño suyo y quiere verlo concluido. No pretende robar y firmaría la obra si se lo permitiesen. El taller quizá lo contrate si se le explica el asunto.
They say a pattern displayed in the window of {place} is changed every dawn, and each new one is a copy of something stolen from a neighbour. || Dicen que un dibujo expuesto en el escaparate {of_place} se cambia cada alba, y cada nuevo es copia de algo robado a un vecino. || A rival works with a spy who sketches the neighbours' designs and passes them to the workshop's apprentice, who does not know the source. The apprentice is honest and would be dismayed to learn. A frank talk would stop it without scandal. || Un rival trabaja con un espía que dibuja los diseños de los vecinos y los pasa al aprendiz del taller, que no conoce el origen. El aprendiz es honrado y se horrorizaría al saberlo. Una charla franca lo detendría sin escándalo.
Customers at {place} say that the thread of every garment finished this month has a single red stitch hidden in a seam. || Los clientes {of_place} dicen que el hilo de cada prenda terminada este mes lleva una única puntada roja oculta en una costura. || The red stitch is a sign that the garment was made by a worker under duress, and a sympathetic hand is signalling for help. A debt-bound worker is held in the back room against all will by a cruel creditor. The signal could be answered. || La puntada roja es señal de que la prenda la hizo una obrera bajo coacción, y una mano compasiva pide auxilio. Una trabajadora endeudada está retenida en la trastienda contra su voluntad por un acreedor cruel. La señal puede ser atendida.
A large order for a wedding was cancelled at {place} with a note that said only "The bride has changed". || Un gran encargo para una boda se canceló {in_place} con una nota que decía solo «La novia ha cambiado». || The groom has taken a different bride in a hurry after a scandal, and the first bride's family will not pay for the work already done. The workshop is out of pocket. The first bride, a decent woman, would pay a share herself. Help to settle the debt, or arrange a new wedding order. || El novio ha tomado a otra novia a toda prisa tras un escándalo, y la familia de la primera novia no pagará lo ya hecho. El taller ha perdido dinero. La primera novia, una mujer decente, pagaría una parte ella misma. Cabe ayudar a saldar la deuda, o gestionar un nuevo encargo de boda.

== np_guards_contracts
A band that has just left {place} was paid in advance for a job that has no destination, and the captain says that makes no difference. || Una banda que acaba de salir {of_place} cobró por adelantado un trabajo sin destino, y su capitán dice que no le importa. || The destination is secret because the employer is a person whose name would end the job at once: a hated tax collector. The band will find out on the road and may mutiny. Warn the band, or warn the tax collector. || El destino es secreto porque el patrón es una persona cuyo nombre acabaría con el trabajo al instante: un odiado recaudador de impuestos. La banda lo descubrirá en el camino y podría amotinarse. Cabe avisar a la banda, o avisar al recaudador.
They say there is a list pinned inside {place} that nobody may read, and that three men were seen studying it before they vanished. || Dicen que dentro {of_place} hay una lista clavada que nadie puede leer, y que a tres hombres los vieron estudiarla antes de desaparecer. || The list holds the names of those who owe the company a favour, and the three men left to pay theirs in an expedition. They are alive and well, working far away. Their families have not been told. A letter could reassure them. || La lista recoge los nombres de quienes deben un favor a la compañía, y los tres hombres se fueron a pagar el suyo en una expedición. Están vivos y bien, trabajando lejos. Sus familias no lo saben. Una carta podría tranquilizarlas.
A wounded veteran leaves {place} each dusk with a heavy bag and returns at dawn with it empty, and the men say better not to follow. || Un veterano herido sale cada anochecer {of_place} con una bolsa pesada y vuelve al alba con ella vacía, y los hombres dicen que mejor no seguirlo. || The veteran carries food and coin to the families of those killed on the company's jobs, without telling them where it comes from, and pays from own earnings. The company's captain knows and approves. A friend could take over when the wounds worsen. || Lleva comida y monedas a las familias de los hombres muertos en los trabajos de la compañía, sin decirles de dónde viene. Paga de sus propias ganancias. El capitán de la compañía lo sabe y lo aprueba. Un amigo podría relevarlo cuando sus heridas empeoren.
Customers say the scales used to weigh the pay at {place} have been replaced, and that the men are now being paid less. || Los clientes dicen que han cambiado las balanzas con las que se pesa la paga {in_place}, y que ahora a los hombres les pagan menos. || A new paymaster has been skimming small amounts, and the captain is too busy to notice. The men have not complained for fear of losing their places. A quiet audit would reveal the theft. || Un nuevo pagador se ha quedado con pequeñas cantidades, y el capitán está demasiado ocupado para notarlo. Los hombres no se han quejado por miedo a perder sus puestos. Una auditoría discreta revelaría el robo.

== np_intrigue_book
Visitors to {place} leave a coin and receive a sealed note, and each note, when opened, contains nothing but a date. || Los visitantes dejan una moneda {in_place} y reciben una nota lacrada, y cada nota, al abrirla, contiene solo una fecha. || The dates are those of events that will happen: the broker predicts them by studying the habits of powerful people, and is right more often than chance allows. The broker is cautious about selling a date too near. A date for something terrible would be worth acting on. || Las fechas son de sucesos que ocurrirán: el corredor los predice estudiando las costumbres de la gente poderosa, y acierta más a menudo de lo que permite el azar. Es cauteloso para no vender una fecha demasiado próxima. Una fecha para algo terrible merecería actuar.
They say a black ledger on the counter of {place} lists the names of everyone who has ever bought a secret there, and that some names have been crossed out. || Dicen que un libro negro sobre el mostrador {of_place} lista los nombres de todos los que alguna vez compraron un secreto allí, y que algunos nombres están tachados. || The crossed names are of buyers who died or fled, and the ledger is a kind of insurance for the house. A buyer who wants to be crossed out must pay. Someone has been paying to be crossed out wrongly, and needs help to prove it. || Los nombres tachados son de compradores que murieron o huyeron, y el libro es una especie de seguro para la casa. El comprador que quiere ser tachado debe pagar. Alguien ha pagado para que lo taches por error, y necesita ayuda para probarlo.
A cat sleeps on the counter at {place}, and it is said that nobody who strokes it will ever be betrayed. || Un gato duerme sobre el mostrador {of_place}, y se dice que nadie que lo acaricie será nunca traicionado. || The cat was a gift from a long-gone patron, and the story is a sales trick: customers who feel safe pay higher prices. A rival has started to stroke it first, to gain trust. The cat is old and soon will die. || El gato fue regalo de un patrón desaparecido, y la historia es un truco de venta: los clientes que se sienten a salvo pagan más. Un rival ha empezado a acariciarlo primero, para ganar confianza. El gato es viejo y morirá pronto.
Customers say the door of {place} has been painted a new colour every week for a month, and that each colour means something. || Los clientes dicen que la puerta {of_place} se pinta de un color nuevo cada semana desde hace un mes, y que cada color significa algo. || The colours are a code for the house's clients, signalling what secrets are in stock. A new client has cracked the code and is buying cheaply. The house is losing money and has begun to hunt for the leak. Warn the house, or exploit the code. || Los colores son un código para los clientes de la casa, que señala qué secretos hay en existencias. Un cliente nuevo ha descifrado el código y compra barato. La casa pierde dinero y ha empezado a buscar la filtración. Cabe avisar a la casa, o explotar el código.

== np_travel_caravan
A caravan master at {place} hires no guides but one, who will not give a price, and the other masters say the routes never meet a bandit. || Un jefe de caravanas {in_place} no contrata más guía que una mujer que no dice su precio, y los otros jefes dicen que sus rutas no se topan nunca con un bandido. || The guide is a former bandit who is paid by the old band to lead caravans round the places where they lie in wait, in return for a share. The guide is tired of it. Pay more to get the truth, or take the share. || La guía es una antigua bandida a quien su vieja banda paga para llevar las caravanas lejos de sus emboscadas, a cambio de una parte. Está harta. Cabe pagarle más para que hable, o quedarse uno con la parte.
They say a wagon left at {place} for the winter was found in spring with its load untouched and its horses fed, and no one admits to having done it. || Dicen que una carreta dejada {in_place} para el invierno se halló en primavera con la carga intacta y los caballos alimentados, y nadie admite haberlo hecho. || A lame carter, once cheated by whoever left the wagon, kept it quietly out of pity for the horses and pride in the trade. The carter would like the wagon's master to know and to return with a fair offer. || Un carretero cojo, al que estafó quien dejó la carreta, la cuidó en silencio por lástima de los caballos y orgullo de su oficio. Quisiera que quien la dejó lo supiese y volviera con una oferta justa.
Drivers say the same red-painted wagon has left {place} on the first day of every month for a year, always empty, and never comes back. || Los conductores dicen que la misma carreta pintada de rojo sale {of_place} el primer día de cada mes desde hace un año, siempre vacía, y nunca vuelve. || Each wagon is a different one, repainted. They carry a single passenger hidden under the boards: debtors who are being smuggled out by someone who hates the creditors. Only a little is asked for the passage. Join the scheme, or tell the creditors. || Cada carreta es una distinta, repintada. Llevan un solo pasajero escondido bajo las tablas: deudores a los que saca de contrabando una mujer que odia a los acreedores. Pide solo un poco por el pasaje. Cabe unirse a ella, o decírselo a los acreedores.
A merchant has paid a month in advance at {place} for a place in a caravan that does not exist, and still insists it is leaving. || Un mercader ha pagado un mes por adelantado {in_place} un puesto en una caravana que no existe, y aun así insiste en que sale. || A swindler sold the merchant the place and has vanished with the money, and the merchant is too proud to admit it. The merchant is wealthy and would reward whoever finds the swindler quietly. The swindler has done the same elsewhere. || Un estafador le vendió el puesto y se ha esfumado con el dinero, y el mercader es demasiado orgulloso para admitirlo. Es rico y recompensaría a quien halle al estafador con discreción. El estafador ha hecho lo mismo en otros sitios.

== np_travel_guide
A guide at {place} refuses to take anyone to the northern pass, and says there is nothing wrong with it, which makes everyone ask. || Un guía {in_place} se niega a llevar a nadie al paso del norte, y dice que no pasa nada malo, lo que hace que todos pregunten. || A landslide has closed it, and the guide has been paid by a smuggler to say nothing so that the smuggler's own goods go through by another way. The guide is not happy with the lie. Tell the others, or share the secret. || Un desprendimiento lo ha cerrado, y un contrabandista ha pagado al guía para que calle y así sus mercancías pasen por otro camino. Al guía no le gusta la mentira. Cabe contárselo a los demás, o compartir el secreto.
A map pinned up at {place} has a road drawn on it that nobody has ever walked, and a traveller asked for the price of it. || Un mapa clavado {in_place} tiene dibujado un camino que nadie ha recorrido, y un viajero preguntó el precio. || The road is a shortcut an old guide found and kept secret to sell; it is real, but it passes through the land of a man who shoots at strangers. The guide sells it cheaply to those who are disliked. Ask the guide for the truth, or buy the route and go carefully. || El camino es un atajo que un viejo guía encontró y guardó en secreto para venderlo; es real, pero cruza la tierra de un hombre que dispara a los forasteros. El guía lo vende barato a quienes le caen mal. Cabe pedirle la verdad, o comprarlo e ir con cuidado.
The guides of {place} have begun to ask every traveller the same question: "Which way did you come?" and write down the answer. || Los guías {of_place} han empezado a preguntar a cada viajero lo mismo: «¿Por dónde viniste?» y a anotar la respuesta. || They are mapping which roads are watched, because a rival company is planning to take their trade by ambushing travellers on the busiest ones. A guide who is friendly with the rival is selling the notes. Find that guide, or warn the roads' users. || Están anotando qué caminos están vigilados, porque una compañía rival planea quitarles el negocio emboscando a los viajeros en los más transitados. Un guía amigo del rival vende las notas. Cabe encontrarlo, o avisar a quienes usan los caminos.
A boy from {place} came home in tears saying that the father, a guide, had walked into the hills with a client and not come out. || Un muchacho volvió llorando a casa {of_place} diciendo que su padre, un guía, había entrado en las colinas con un cliente y no había salido. || The father is alive, with a broken leg, sheltered in a cave, and the client left the guide to die and walked on with the fee. A search party would find the father and shame the client. The client's name is known. || El padre está vivo. Se rompió una pierna y se refugió en una cueva, y el cliente lo dejó morir y siguió con la paga. Una partida de búsqueda hallaría al padre y avergonzaría al cliente. Se conoce el nombre del cliente.

== np_stores_ledger
The ledger of {place} shows more sacks of grain going out than ever came in, and the clerk has begun to sleep in the store. || El libro de cuentas {of_place} muestra que salen más sacos de grano de los que entraron nunca, y el escribiente ha empezado a dormir en el almacén. || A thief with a key is taking the surplus to sell and the clerk is hiding the shortage to save a job. The thief is trusted. Help the clerk to catch the thief, or buy the grain cheaply. || Un ladrón con llave se lleva el excedente para venderlo y el escribiente esconde la falta para salvar su puesto. El ladrón es un hombre de confianza. Cabe ayudar al escribiente a atraparlo, o comprar el grano barato.
They say the doors of {place} were found unlocked three mornings in a row, and that every time something had been left inside. || Dicen que las puertas {of_place} aparecieron abiertas tres mañanas seguidas, y que cada vez habían dejado algo dentro. || A kind soul is leaving gifts for a sick spouse of the person in charge, with a key from a former post-holder. The gifts are of a sort that suggests the giver loves the spouse. The person in charge does not know and would not welcome it. || Un alma bondadosa deja regalos para la mujer enferma del encargado, y tiene una llave de un antiguo encargado. Los regalos son de una clase que sugiere que el donante la ama. El encargado no lo sabe y no lo recibiría bien.
A cart of supplies left {place} for the hills and never arrived, and the driver is saying that the road moved. || Una carreta de provisiones salió {of_place} hacia las colinas y nunca llegó, y el conductor dice que el camino cambió de sitio. || The driver was robbed and is ashamed, and invented the story to hide that the robbers were shown the way. The goods are kept in a barn not far away. A confession will come if the driver is treated with kindness. || Al conductor lo asaltaron y le da vergüenza, e inventó la historia para ocultar que dio el camino a los ladrones. Las mercancías están guardadas en un granero no muy lejos. Confesará si se lo trata con amabilidad.
A rat-catcher hired at {place} came out white-faced and asked to be paid and left alone, and would not say what was seen. || Un cazador de ratas contratado {in_place} salió pálido y pidió que le pagasen y lo dejasen en paz, y no quiso decir qué vio. || A hidden room was found under the floor, with a stash of goods belonging to a lord who is evading a tax. Whoever runs the store is in the lord's pay. The rat-catcher fears for their life. A tip to the tax-gatherer would be profitable and dangerous. || Halló una habitación oculta bajo el suelo con un alijo de bienes de un señor que evade un impuesto. El encargado está a sueldo del señor. El cazador teme por su vida. Un soplo al recaudador sería rentable y peligroso.

== np_grove_whispers
Visitors to {place} say the trees lean toward one another at dusk, and that a person standing between them hears their own name. || Los visitantes {of_place} dicen que los árboles se inclinan unos hacia otros al anochecer, y que quien se queda entre ellos oye su propio nombre. || A hermit hidden in the trees whispers the names of those who come, learned from the talk of the people who come. The hermit is lonely and very old, and hopes a visitor will stay and listen. Bring company, or leave the hermit in peace. || Un ermitaño escondido entre los árboles susurra los nombres de quienes vienen, aprendidos de las charlas de la gente que viene. Está solo y es muy viejo. Espera que un visitante se quede a escucharlo. Cabe llevarle compañía, o dejarlo en paz.
They say a wreath hung in {place} at midsummer was found at the door of a house nearby the next morning, and the owners are afraid. || Dicen que una corona colgada {in_place} a mitad del verano apareció a la puerta de una casa cercana a la mañana siguiente, y sus habitantes tienen miedo. || A suitor carried it there to show devotion, being too shy to speak. The family is anxious because the wreath, by an old custom, announces a death. Explain the custom, or find the suitor. || Un pretendiente la llevó allí para mostrar su devoción, siendo demasiado tímido para hablar. La familia está inquieta porque la corona, según una vieja costumbre, anuncia una muerte. Cabe explicar la costumbre, o encontrar al pretendiente.
A woodcutter was seen leaving {place} with an axe that was not brought in, and the axe is carved with letters that nobody around can read. || Vieron a un leñador salir {of_place} con un hacha que no llevaba al entrar, y el hacha tiene grabadas unas letras que nadie de la zona sabe leer. || The axe was left by a stranger who bargained to buy the wood of the grove, and the woodcutter took it as payment without knowing the meaning. The letters are a deed of claim. The stranger will return. Read the letters, or hide the axe. || El hacha la dejó un forastero que trataba de comprar la madera de la arboleda, y el leñador la tomó como pago sin saber su significado. Las letras son un título de reclamación. El forastero volverá. Cabe leer las letras, o esconder el hacha.
Children who played in {place} came home with their pockets full of acorns of a kind that grows nowhere else, and the old women are asking where the tree is. || Los niños que jugaron {in_place} volvieron a casa con los bolsillos llenos de bellotas de una clase que no crece en otro sitio, y las ancianas preguntan dónde está el árbol. || The tree is real and stands in a hollow; its acorns are prized by dyers, who would pay well. A dyer has already heard, and is sending men to cut it. Protect the tree, or sell the secret. || El árbol existe y está en una hondonada; sus bellotas las aprecian los tintoreros, que pagarían bien. Un tintorero ya se ha enterado y envía hombres a talarlo. Cabe proteger el árbol, o vender el secreto.
"""


def extend(templates: tuple[HookTemplate, ...]) -> tuple[HookTemplate, ...]:

    growth = Growth(TEXT)
    grown = growth.grow(templates)

    def new(key: str, family: str) -> HookTemplate:
        return growth.new(
            key,
            ALL,
            sources=("notable_places",),
            slots=_slots_for(family),
            place_family=family,
        )

    made = (
        new("np_travel_caravan", "travel"),
        new("np_travel_guide", "travel"),
        new("np_stores_ledger", "stores"),
        new("np_grove_whispers", "grove"),
    )
    growth.finish()
    return grown + made


# More variants of these templates, and new templates (appended, never edited)
NOTABLE = extend(NOTABLE)
