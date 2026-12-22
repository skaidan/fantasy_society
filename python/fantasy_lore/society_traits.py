"""What you notice when you meet somebody, in English and Spanish.

Each trait is a verb phrase in the third person, read after the name ("Mara counts the coins
twice and writes nothing down"). They describe habits, never virtues, and say nothing about
age, family, wealth, the place or the settlement, so any trait goes with any person, motivation
and secret. ``{a|b}`` marks a word that depends on the gender of the person (masculine first):
the English pronouns and the few Spanish words that need to agree.

The options after the lists of version 1 (``society_traits_2``) were added in content version 2.
"""

from . import society_traits_2 as more
from . import society_traits_3 as more3
from .content import added_pairs

TRAITS: list[tuple[str, str]] = [
    (
        "counts the coins twice and writes nothing down",
        "cuenta las monedas dos veces y no apunta nada",
    ),
    (
        "answers every question with a story that ends up being about something else",
        "responde a todo con una historia que acaba hablando de otra cosa",
    ),
    ("never sits with {his|her} back to a door", "nunca se sienta de espaldas a una puerta"),
    (
        "hums the same four notes whenever {he|she} is thinking",
        "tararea siempre las mismas cuatro notas cuando piensa",
    ),
    ("chews a sprig of mint and points with it", "mastica una ramita de menta y señala con ella"),
    (
        "wears one glove and will not say where the other went",
        "lleva un solo guante y no dice dónde está el otro",
    ),
    (
        "remembers every name after hearing it once and says it back far too often",
        "recuerda cada nombre tras oírlo una vez y lo repite demasiado",
    ),
    (
        "laughs a moment late, as if the joke had to travel first",
        "se ríe un instante tarde, como si el chiste tuviera que viajar primero",
    ),
    (
        "stands very close when talking and apologises for it afterwards",
        "se coloca muy cerca al hablar y luego se disculpa por ello",
    ),
    (
        "tears bread into equal pieces before eating a single one",
        "parte el pan en trozos iguales antes de comerse ninguno",
    ),
    (
        "taps the table twice before saying anything important",
        "da dos golpecitos en la mesa antes de decir algo importante",
    ),
    (
        "squints at everyone as if they were small print",
        "entrecierra los ojos ante todo el mundo, como si fuera letra pequeña",
    ),
    (
        "carries a little notebook and shows it to nobody",
        "lleva una libretita encima y no se la enseña a nadie",
    ),
    (
        "goes about with a dog at {his|her} heel that nobody has ever heard bark",
        "va con un perro pegado a los talones al que nadie ha oído ladrar",
    ),
    (
        "sharpens a small knife while listening and never uses it",
        "afila una navajita mientras escucha y jamás la usa",
    ),
    (
        "offers every visitor something to drink before asking a name",
        "ofrece algo de beber a cada visitante antes de preguntarle el nombre",
    ),
    ("whistles through a gap in {his|her} teeth", "silba por un hueco entre los dientes"),
    (
        "cracks {his|her} knuckles one by one, always in the same order",
        "hace crujir los nudillos uno a uno, siempre en el mismo orden",
    ),
    (
        "never finishes a sentence that is about the future",
        "nunca termina una frase que hable del futuro",
    ),
    (
        "writes with the left hand and eats with the right, and is proud of it",
        "escribe con la izquierda y come con la derecha, y presume de ello",
    ),
    (
        "wears a coat far too warm for the season",
        "viste un abrigo demasiado grueso para la estación",
    ),
    (
        "greets each person by a nickname {he|she} gave them years ago",
        "saluda a cada cual con un mote que le puso hace años",
    ),
    (
        "walks with a slight limp that seems to depend on who is watching",
        "anda con un ligero cojeo que parece depender de quién mira",
    ),
    (
        "keeps a tiny bell tied to a boot so that nobody is ever startled",
        "lleva atado a una bota un cascabel diminuto para que nadie se sobresalte",
    ),
    (
        "sniffs every cup before drinking and then drains it",
        "huele cada taza antes de beber y luego se la toma entera",
    ),
    (
        "finishes other people's sentences, and gets them wrong",
        "termina las frases ajenas, y se equivoca",
    ),
    (
        "rubs the same brass button whenever the talk turns awkward",
        "frota siempre el mismo botón de latón cuando la conversación se pone incómoda",
    ),
    (
        "writes every promise on the back of {his|her} hand",
        "se apunta cada promesa en el dorso de la mano",
    ),
    (
        "smells of woodsmoke and wet wool whatever the weather",
        "huele a leña quemada y a lana mojada haga el tiempo que haga",
    ),
    (
        "pinches {his|her} left earlobe when thinking",
        "se pellizca el lóbulo de la oreja izquierda cuando piensa",
    ),
    (
        "clicks the beads of a small abacus even in the middle of a conversation",
        "hace chasquear las cuentas de un ábaco pequeño incluso en plena conversación",
    ),
    (
        "looks at the sky before every answer, as if asking permission",
        "mira al cielo antes de cada respuesta, como pidiendo permiso",
    ),
    (
        "always gets the day of the month wrong, and nobody has dared to correct it",
        "se equivoca siempre con el día del mes, y nadie se ha atrevido a corregirlo",
    ),
    (
        "gestures with an unlit pipe that nobody has ever seen smoked",
        "gesticula con una pipa apagada que nadie ha visto fumar",
    ),
    ("opens the door before anyone has knocked", "abre la puerta antes de que nadie llame"),
    (
        "feeds every stray animal and gives it a very long name",
        "da de comer a todo animal callejero y le pone un nombre larguísimo",
    ),
    (
        "laughs at serious things and goes quiet at jokes",
        "se ríe de lo serio y se queda en silencio ante los chistes",
    ),
    (
        "stacks coins, cups or pebbles into neat towers while talking",
        "apila monedas, tazas o guijarros en torres ordenadas mientras habla",
    ),
    (
        "has a laugh that can be heard from very far away",
        "tiene una carcajada que se oye desde muy lejos",
    ),
    (
        "wears the same grey every day and is proud of the mending",
        "viste siempre del mismo gris y presume de los remiendos",
    ),
    (
        "leaves one chair empty at every table and will not say for whom",
        "deja siempre una silla vacía en la mesa y no dice para quién",
    ),
    ("bows slightly to every low doorway", "hace una pequeña reverencia ante cada puerta baja"),
    (
        "refuses the first cup that is offered and always accepts the second",
        "rechaza la primera taza que le ofrecen y acepta siempre la segunda",
    ),
    (
        "speaks of {himself|herself} in the third person when annoyed",
        "habla de sí en tercera persona cuando se enfada",
    ),
    (
        "ties and unties a bit of string while others talk",
        "anuda y desanuda un trozo de cordel mientras los demás hablan",
    ),
    (
        "has a scar across one palm and tells a different story about it each time",
        "tiene una cicatriz en la palma y cada vez cuenta una historia distinta",
    ),
    ("will lend anything except {his|her} pen", "presta cualquier cosa menos la pluma"),
    (
        "arrives last, leaves first and still seems to have heard everything",
        "llega {el último|la última}, se va {el primero|la primera} y aun así parece haberse enterado de todo",
    ),
    (
        "eats an onion like an apple in front of everyone",
        "se come una cebolla como si fuera una manzana, delante de todos",
    ),
    (
        "wears a ring on a cord round the neck instead of on a finger",
        "lleva un anillo colgado de un cordón al cuello, no en el dedo",
    ),
    (
        "cannot pass a mirror without straightening {his|her} collar",
        "no puede pasar ante un espejo sin atusarse el cuello",
    ),
    (
        "comes out with proverbs nobody has heard before and swears they are old",
        "suelta refranes que nadie ha oído antes y jura que son antiguos",
    ),
    (
        "pats horses and tables alike with the same two fingers",
        "da palmaditas a caballos y mesas con los mismos dos dedos",
    ),
    (
        "squares every paper on the table before beginning to speak",
        "alinea los papeles de la mesa antes de empezar a hablar",
    ),
    (
        "drinks only water, and always from a cup of {his|her} own",
        "solo bebe agua, y siempre en su propia taza",
    ),
    (
        "leaves a coin on every windowsill {he|she} passes",
        "deja una moneda en cada alféizar por el que pasa",
    ),
    (
        "turns up with mud on {his|her} boots in every season",
        "aparece con barro en las botas en cualquier estación",
    ),
    (
        "hums while others speak and stops the instant they finish",
        "tararea mientras otros hablan y se calla en cuanto terminan",
    ),
    (
        "carries a folding stool and offers it to whoever looks tired",
        "lleva un taburete plegable y se lo ofrece a quien parece cansado",
    ),
    (
        "can recite the weather of every day of the past year if asked",
        "sabe recitar el tiempo que hizo cada día del último año si se lo piden",
    ),
    ("is never seen without ink on a finger", "nunca se le ve sin tinta en algún dedo"),
]

# Habits that belong to one kind of work: the tags of ``society_roles`` name the pools
ROLE_TRAITS: dict[str, list[tuple[str, str]]] = {
    "ruler": [
        (
            "receives petitioners standing, so that nobody lingers",
            "recibe de pie a quien viene a pedir, para que nadie se eternice",
        ),
        (
            "keeps a list of every public promise and reads it aloud on dull evenings",
            "guarda una lista de cada promesa hecha en público y la lee en voz alta las tardes aburridas",
        ),
        (
            "signs with a flourish that takes longer than the decision itself",
            "firma con un garabato que lleva más tiempo que la propia decisión",
        ),
        (
            "never decides anything before the second cup has gone cold",
            "nunca decide nada antes de que se enfríe la segunda taza",
        ),
        (
            "goes out alone at dawn and pretends it is a secret",
            "sale a pasear al amanecer sin compañía y finge que es un secreto",
        ),
        (
            "asks every petitioner to repeat the request in fewer words",
            "pide a todo el que llega que repita su ruego con menos palabras",
        ),
    ],
    "guard": [
        (
            "checks every door handle twice on the way home",
            "comprueba dos veces el pomo de cada puerta de camino a casa",
        ),
        (
            "looks at a stranger's boots before looking at the face",
            "se fija en las botas de cada forastero antes que en su cara",
        ),
        ("salutes only when nobody is looking", "saluda solo cuando nadie mira"),
        ("sleeps lightly and boasts of it", "duerme con el sueño ligero y presume de ello"),
        (
            "wears a whistle on a cord and has been heard to blow it only once",
            "lleva un silbato colgado de un cordón y solo se le ha oído usarlo una vez",
        ),
        (
            "talks with one hand always resting near the belt",
            "habla con una mano siempre cerca del cinto",
        ),
    ],
    "priest": [
        (
            "speaks softly and expects to be heard at the back",
            "habla bajo y espera que se le oiga desde el fondo",
        ),
        (
            "blesses things nobody asked to have blessed, such as boots and bread",
            "bendice cosas que nadie ha pedido, como las botas o el pan",
        ),
        (
            "pauses at the end of each prayer as if listening for an answer",
            "se detiene al final de cada oración como si esperara una respuesta",
        ),
        (
            "never accepts a gift without giving something small in return",
            "nunca acepta un regalo sin dar algo pequeño a cambio",
        ),
        (
            "smells of incense and candle wax even far from any altar",
            "huele a incienso y a cera incluso lejos de cualquier altar",
        ),
        (
            "kneels easily, to the young and to the old as readily as in prayer",
            "se arrodilla con facilidad, ante jóvenes y ancianos igual que en la oración",
        ),
    ],
    "trader": [
        (
            "names a price and then looks away, as if it were embarrassing",
            "dice un precio y mira hacia otro lado, como si le diera apuro",
        ),
        (
            "weighs every coin in the palm before putting it away",
            "sopesa cada moneda en la palma antes de guardarla",
        ),
        (
            "knows the price of everything and the use of very little",
            "conoce el precio de todo y la utilidad de muy poco",
        ),
        ('never says no, only "not at that price"', "nunca dice que no, solo «a ese precio, no»"),
        (
            "keeps the accounts in a book full of little drawn animals instead of figures",
            "lleva las cuentas en un libro lleno de animalitos dibujados en vez de cifras",
        ),
        (
            "gives a pinch of salt with every deal, for luck",
            "regala una pizca de sal con cada trato, para dar suerte",
        ),
    ],
    "healer": [
        (
            "washes {his|her} hands between the sentences of bad news",
            "se lava las manos entre frase y frase cuando da malas noticias",
        ),
        ("tastes every remedy before giving it", "prueba cada remedio antes de darlo"),
        ("prescribes a walk before any medicine", "receta un paseo antes que cualquier medicina"),
        (
            "carries a satchel that clinks softly at every step",
            "lleva un zurrón que tintinea suavemente a cada paso",
        ),
        (
            "asks about the sleep before asking about the pain",
            "pregunta por el sueño antes que por el dolor",
        ),
        (
            "keeps a bowl of dried apricots for the frightened",
            "guarda un cuenco de orejones para los asustados",
        ),
    ],
    "soldier": [
        (
            "stands straight as a spear even at ease",
            "se mantiene recto como una lanza incluso en descanso",
        ),
        ("polishes the boots before the weapons", "lustra primero las botas y después las armas"),
        ("calls every room a position", "llama «posición» a cualquier habitación"),
        (
            "counts the steps aloud when crossing an open yard",
            "cuenta los pasos en voz alta al cruzar un patio abierto",
        ),
        (
            "starts every story with the weather of that day",
            "empieza cada historia por el tiempo que hacía ese día",
        ),
        ("eats last and eats fast", "come {el último|la última} y come deprisa"),
    ],
}

# Content version 2 (append only: nothing above this line may change)
TRAITS += added_pairs(2, more.GENERAL)
for _tag, _block in (
    ("ruler", more.RULER),
    ("guard", more.GUARD),
    ("priest", more.PRIEST),
    ("trader", more.TRADER),
    ("healer", more.HEALER),
    ("soldier", more.SOLDIER),
):
    ROLE_TRAITS[_tag] += added_pairs(2, _block)

# Content version 3 (append only: nothing above this line may change)
TRAITS += added_pairs(3, more3.GENERAL)
for _tag, _block in (
    ("ruler", more3.RULER),
    ("guard", more3.GUARD),
    ("priest", more3.PRIEST),
    ("trader", more3.TRADER),
    ("healer", more3.HEALER),
    ("soldier", more3.SOLDIER),
):
    ROLE_TRAITS[_tag] += added_pairs(3, _block)
