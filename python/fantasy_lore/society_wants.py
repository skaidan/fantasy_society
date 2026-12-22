"""What somebody wants now and what somebody hides, in English and Spanish.

A motivation is an infinitive phrase read after "wants to" ("wants to pay off an old debt
before the winter"); a secret is a verb phrase in the third person, for the game master only.
Neither says anything about the place or the settlement, nor about the family, so any motivation
and any secret go with any trait. ``{a|b}`` marks a word that depends on the gender of the
person (masculine first).

The options after the lists of version 1 were added in content version 2 (``society_wants_2``,
``society_secrets_2``) and content version 3 (``society_wants_3``, ``society_secrets_3``).
"""

from . import society_secrets_2, society_secrets_3
from . import society_wants_2 as more
from . import society_wants_3 as more3
from .content import added_pairs

MOTIVATIONS: list[tuple[str, str]] = [
    ("pay off an old debt before the winter", "saldar una vieja deuda antes del invierno"),
    ("see an apprentice become a master", "ver cómo un aprendiz llega a maestro"),
    ("leave behind the memory of one good deed", "dejar el recuerdo de una buena obra"),
    (
        "find somebody who left without saying why",
        "dar con alguien que se marchó sin decir por qué",
    ),
    (
        "travel somewhere nobody knows {his|her} name",
        "viajar a un lugar donde nadie conozca su nombre",
    ),
    ("finish a task begun years ago", "terminar una tarea que empezó hace años"),
    (
        "win back the trust of somebody {he|she} let down",
        "recuperar la confianza de alguien a quien falló",
    ),
    ("save enough to buy a plot of land", "ahorrar lo bastante para comprar un pedazo de tierra"),
    (
        "learn to read a language that is not {his|her} own",
        "aprender a leer en una lengua que no es la suya",
    ),
    ("put right a mistake nobody else remembers", "enmendar un error que nadie más recuerda"),
    ("prove an old rival wrong", "demostrar que un viejo rival estaba equivocado"),
    (
        "make peace with a neighbour before it is too late",
        "hacer las paces con un vecino antes de que sea tarde",
    ),
    ("build something that will outlast {him|her}", "levantar algo que le sobreviva"),
    (
        "go a whole year without owing a favour to anyone",
        "pasar un año entero sin deber un favor a nadie",
    ),
    (
        "hear one honest opinion about {his|her} work",
        "oír, por una vez, una opinión sincera sobre su trabajo",
    ),
    ("recover something that was taken years ago", "recuperar algo que le quitaron hace años"),
    (
        "keep a promise made to somebody who is gone",
        "cumplir una promesa hecha a alguien que ya no está",
    ),
    (
        "spend one whole day without anyone bothering {him|her}",
        "pasar un día entero sin que nadie {lo|la} moleste",
    ),
    ("find out what a sealed letter says", "averiguar qué dice una carta que sigue sellada"),
    (
        "teach what {he|she} knows to somebody willing to listen",
        "enseñar lo que sabe a alguien que quiera escuchar",
    ),
    ("own a really good horse", "tener un caballo de los buenos"),
    ("see two old friends reconciled", "ver reconciliarse a dos viejos amigos"),
    (
        "plant something that takes twenty years to bear fruit",
        "plantar algo que tarde veinte años en dar fruto",
    ),
    ("write down everything {he|she} has seen", "poner por escrito todo lo que ha visto"),
    ("find a worthy successor", "encontrar a quien merezca tomar el relevo"),
    ("stop being afraid of one particular road", "dejar de temer a un camino concreto"),
    ("repay a favour once done by a stranger", "devolver un favor que le hizo un desconocido"),
    (
        "keep what {he|she} has built from falling into the wrong hands",
        "evitar que lo que ha levantado caiga en malas manos",
    ),
    ("take one long rest somewhere warm", "descansar una larga temporada en un lugar cálido"),
    (
        "see {his|her} name carved on something that will last",
        "ver su nombre grabado en algo que dure",
    ),
    ("have the last word with an old friend", "tener la última palabra con un viejo amigo"),
    ("return something borrowed long ago", "devolver algo que pidió prestado hace mucho"),
    (
        "learn what became of somebody {he|she} once travelled with",
        "saber qué fue de alguien con quien compartió camino",
    ),
    (
        "make one truly excellent thing before the end",
        "hacer una sola cosa verdaderamente excelente antes del final",
    ),
    (
        "be forgiven for something without having to say what it was",
        "obtener perdón por algo sin tener que decir qué fue",
    ),
    ("settle a question of honour quietly", "zanjar en silencio una cuestión de honor"),
    ("keep a garden alive through one bad year", "mantener vivo un jardín durante un año malo"),
    ("be believed the first time", "lograr que le crean a la primera"),
    (
        "meet somebody who has read every book {he|she} owns",
        "conocer a alguien que haya leído todos los libros que tiene",
    ),
    ("give one really good feast", "ofrecer, una sola vez, un banquete como Dios manda"),
]

ROLE_MOTIVATIONS: dict[str, list[tuple[str, str]]] = {
    "ruler": [
        ("leave one decision to somebody else", "dejar una decisión en manos de otra persona"),
        ("keep the peace for one more year", "mantener la paz un año más"),
        (
            "put an unfair rule right without admitting it was unfair",
            "corregir una norma injusta sin admitir que lo era",
        ),
        (
            "learn whom to trust among those who flatter",
            "saber de quién fiarse entre quienes lo adulan",
        ),
        (
            "see the accounts balance, just once, for everybody",
            "ver cuadrar las cuentas, aunque solo sea una vez, para todos",
        ),
    ],
    "guard": [
        ("catch the one who always slips away", "atrapar a quien siempre se escurre"),
        (
            "get through a whole season without drawing a blade",
            "pasar una temporada entera sin desenvainar",
        ),
        (
            "see a younger recruit do the job better",
            "ver a un recluta más joven hacer el trabajo mejor",
        ),
        ("prove that an old suspicion was right", "demostrar que una vieja sospecha era cierta"),
        (
            "be thanked, once, by somebody who was in the wrong",
            "recibir las gracias, aunque sea una vez, de alguien que se equivocó",
        ),
    ],
    "priest": [
        (
            "answer a doubt that has outlasted every prayer",
            "responder a una duda que ha sobrevivido a todas las oraciones",
        ),
        (
            "bring back one of the faithful who stopped coming",
            "recuperar a un fiel que dejó de venir",
        ),
        (
            "finish a work of devotion that others abandoned",
            "terminar una obra de devoción que otros abandonaron",
        ),
        (
            "make peace with something said at a deathbed",
            "hacer las paces con algo que se dijo junto a un lecho de muerte",
        ),
        ("be heard by somebody who does not believe", "ser escuchado por alguien que no cree"),
    ],
    "trader": [
        (
            "close one deal that nobody else could match",
            "cerrar un trato que nadie más pudiera igualar",
        ),
        ("clear the last of a very old credit", "saldar el último resto de un crédito muy antiguo"),
        (
            "see the business grow beyond a single house",
            "ver crecer el negocio más allá de una sola casa",
        ),
        (
            "win the trust of the hardest client around",
            "ganarse la confianza del cliente más duro de la región",
        ),
        (
            "settle the one account that has stayed open for years",
            "cerrar la única cuenta que lleva años abierta",
        ),
    ],
    "healer": [
        (
            "find the remedy that has always eluded {him|her}",
            "dar con el remedio que siempre se le ha escapado",
        ),
        (
            "pass on the craft to a gifted apprentice",
            "transmitir el oficio a un aprendiz con talento",
        ),
        (
            "save one patient everybody had given up on",
            "salvar a un enfermo al que todos daban por perdido",
        ),
        (
            "get hold of a rare herb that grows far away",
            "conseguir una hierba rara que crece muy lejos",
        ),
        (
            "sleep one night without being sent for",
            "dormir una noche entera sin que {lo|la} llamen",
        ),
    ],
    "soldier": [
        ("see every one of {his|her} people home alive", "ver volver con vida a todos los suyos"),
        ("earn a posting somewhere quiet", "conseguir un destino tranquilo"),
        (
            "settle an old score from a past campaign",
            "saldar una vieja cuenta de una campaña pasada",
        ),
        (
            "train a unit that never needs to be told twice",
            "adiestrar a una unidad que no necesite que le repitan las órdenes",
        ),
        (
            "retire with a pension and a roof of {his|her} own",
            "retirarse con una paga y un techo propio",
        ),
    ],
}

SECRETS: list[tuple[str, str]] = [
    (
        "has never learned to read well and hides it behind a good memory",
        "nunca aprendió a leer bien y lo disimula con buena memoria",
    ),
    (
        "keeps a second set of accounts that matches nothing",
        "lleva una segunda contabilidad que no coincide con nada",
    ),
    (
        "owes a favour to somebody who will one day come to collect",
        "debe un favor a alguien que algún día vendrá a cobrarlo",
    ),
    (
        "once forged a signature and was never found out",
        "falsificó una firma una vez y nunca lo han descubierto",
    ),
    (
        "writes letters to somebody who has died and never sends them",
        "escribe cartas a alguien que ya murió y nunca las envía",
    ),
    (
        "is not from here and has changed {his|her} accent to hide it",
        "no es de aquí y ha cambiado de acento para disimularlo",
    ),
    (
        "gave a false name on arriving and has used it ever since",
        "dio un nombre falso al llegar y lo ha usado desde entonces",
    ),
    (
        "quietly pays for the studies of a gifted stranger",
        "paga en silencio los estudios de un desconocido con talento",
    ),
    ("is terrified of deep water", "siente verdadero pánico al agua profunda"),
    (
        "carries a letter that nobody has been able to deliver",
        "lleva encima una carta que nadie ha podido entregar",
    ),
    (
        "found a sum of money years ago and kept it",
        "encontró una suma de dinero hace años y se la quedó",
    ),
    ("sells small favours to anyone who asks", "vende pequeños favores a quien se los pide"),
    (
        "once ran away from something and lets others call it courage",
        "huyó una vez de algo y deja que los demás lo llamen valor",
    ),
    (
        "takes a long walk each month to a place {he|she} tells nobody about",
        "una vez al mes hace una larga caminata a un lugar que no cuenta a nadie",
    ),
    (
        "does not believe in the cause {he|she} is known for",
        "no cree en la causa por la que todos {lo|la} conocen",
    ),
    (
        "keeps a lock of hair in a locket and says it is a charm",
        "guarda un mechón de pelo en un medallón y dice que es un amuleto",
    ),
    (
        "gambles more than {he|she} admits and loses more than {he|she} gambles",
        "juega más de lo que confiesa y pierde más de lo que juega",
    ),
    (
        "is slowly going deaf and reads lips to hide it",
        "va perdiendo el oído y lee los labios para disimularlo",
    ),
    (
        "was somebody else in another place and left that life behind",
        "fue otra persona en otro lugar y dejó esa vida atrás",
    ),
    (
        "meets by night somebody nobody has ever seen by day",
        "se reúne de noche con alguien al que nadie ha visto de día",
    ),
    (
        "keeps the key to a house that is not {his|her} own",
        "guarda la llave de una casa que no es suya",
    ),
    (
        "saved a life once and never told anyone because of what it cost",
        "salvó una vida una vez y nunca lo ha contado por lo que costó",
    ),
    (
        "has read other people's letters and says nothing about it",
        "ha leído cartas ajenas y no dice nada al respecto",
    ),
    (
        "is carrying an illness and tells nobody",
        "arrastra una enfermedad y no se lo cuenta a nadie",
    ),
    (
        "promised something to a dying stranger and has not kept the promise",
        "prometió algo a un desconocido moribundo y no lo ha cumplido",
    ),
    (
        "takes something small from every house {he|she} visits",
        "se lleva algo pequeño de cada casa que visita",
    ),
    ("talks to a dead friend when alone", "habla a solas con un amigo muerto"),
    (
        "has hidden a person from somebody who was looking for them",
        "ha escondido a una persona de alguien que la buscaba",
    ),
    (
        "is learning another trade in secret in order to leave this one",
        "aprende otro oficio en secreto para dejar el actual",
    ),
    (
        "has quietly bought up the debts of several neighbours",
        "ha comprado en secreto las deudas de varios vecinos",
    ),
    (
        "cannot remember how {he|she} got the scar everyone asks about",
        "no recuerda cómo se hizo la cicatriz por la que todos preguntan",
    ),
    (
        "broke a vow once and still keeps the pieces",
        "rompió un juramento una vez y aún conserva los pedazos",
    ),
    (
        "knows who really started an old quarrel, and it was not the one who is blamed",
        "sabe quién empezó de verdad una vieja disputa, y no fue a quien se culpa",
    ),
    (
        "owes a debt of honour to people who no longer remember it",
        "tiene una deuda de honor con gente que ya ni la recuerda",
    ),
    (
        "sends money to somebody far away under another name",
        "envía dinero a alguien lejano con otro nombre",
    ),
    (
        "is writing a book about everybody here and trusts nobody to read it",
        "escribe un libro sobre todos los de aquí y no se fía de nadie para enseñarlo",
    ),
    (
        "keeps a lucky charm so old that it is crumbling, and believes in it",
        "guarda un amuleto tan viejo que se deshace, y cree en él",
    ),
    (
        "has memorised a map of a place nobody has found",
        "se sabe de memoria el mapa de un lugar que nadie ha encontrado",
    ),
    (
        "once took the blame for a friend and regrets it",
        "cargó una vez con la culpa de un amigo y se arrepiente",
    ),
]

ROLE_SECRETS: dict[str, list[tuple[str, str]]] = {
    "ruler": [
        ("has never read the old laws in full", "nunca ha leído las leyes antiguas enteras"),
        (
            "quietly changed a ruling after it was announced",
            "cambió en silencio una decisión después de anunciarla",
        ),
        (
            "fears being found unfit and checks every decision with a trusted stranger",
            "teme que lo descubran incapaz y consulta cada decisión con un desconocido de confianza",
        ),
        (
            "keeps a list of those who would gladly see {him|her} gone",
            "guarda una lista de quienes verían con gusto su caída",
        ),
        (
            "hid a mistake of {his|her} own behind the cover of tradition",
            "ocultó un error propio bajo la excusa de la tradición",
        ),
    ],
    "guard": [
        (
            "once let go somebody who should have been brought in",
            "dejó marchar una vez a alguien al que debía detener",
        ),
        (
            "has a spare set of keys that is on no record",
            "tiene un juego de llaves de repuesto que no consta en ningún registro",
        ),
        ("falsified a report to protect a friend", "falseó un informe para proteger a un amigo"),
        (
            "takes small gifts for looking the other way and calls them thanks",
            "acepta pequeños regalos por mirar hacia otro lado y los llama agradecimientos",
        ),
        (
            "knows who was behind an old case and has told nobody",
            "sabe quién estaba detrás de un caso antiguo y no se lo ha dicho a nadie",
        ),
    ],
    "priest": [
        ("has doubts that grow with every service", "tiene dudas que crecen con cada oficio"),
        ("gave a blessing {he|she} did not mean", "dio una bendición que no sentía"),
        (
            "keeps a private vow that contradicts a public one",
            "guarda un voto privado que contradice uno público",
        ),
        (
            "once lied to the faithful for their own good",
            "mintió una vez a los fieles por su propio bien",
        ),
        (
            "keeps a forbidden book hidden in a bread box",
            "guarda un libro prohibido escondido en una panera",
        ),
    ],
    "trader": [
        (
            "quietly overcharges whoever never checks",
            "cobra de más, sin hacer ruido, a quien nunca comprueba",
        ),
        ("has a partner whom nobody knows about", "tiene un socio del que nadie sabe nada"),
        (
            "holds a debt that could ruin somebody respected",
            "posee una deuda capaz de arruinar a alguien respetado",
        ),
        (
            "once cheated a client and has been repaying it in secret",
            "estafó una vez a un cliente y se lo devuelve en secreto",
        ),
        (
            "has money from a source {he|she} will not name",
            "tiene dinero de una fuente que no nombra",
        ),
    ],
    "healer": [
        (
            "lost a patient through a mistake nobody noticed",
            "perdió a un paciente por un error que nadie notó",
        ),
        ("sells a remedy {he|she} no longer believes in", "vende un remedio en el que ya no cree"),
        (
            "treats somebody in secret by night",
            "atiende en secreto, de noche, a alguien que no puede dar la cara",
        ),
        ("cannot cure what ails {himself|herself}", "no sabe curar su propio mal"),
        (
            "uses a remedy that is untested and has told nobody",
            "usa un remedio sin probar y no se lo ha dicho a nadie",
        ),
    ],
    "soldier": [
        (
            "ran from a battle once and nobody has questioned the official story",
            "huyó una vez de una batalla y nadie ha cuestionado la versión oficial",
        ),
        (
            "wrote home that all was well when it was not",
            "escribió a casa que todo iba bien cuando no era cierto",
        ),
        ("disobeyed an order once and was right", "desobedeció una orden una vez y tenía razón"),
        (
            "is far less experienced than the rank suggests and hides it",
            "tiene mucha menos experiencia de la que sugiere el rango y lo disimula",
        ),
        (
            "keeps the name of a fallen comrade for whom {he|she} is saving",
            "guarda el nombre de un compañero caído para quien va ahorrando",
        ),
    ],
}

# Content version 2 (append only: nothing above this line may change)
MOTIVATIONS += added_pairs(2, more.WANTS)
for _tag, _block in (
    ("ruler", more.RULER),
    ("guard", more.GUARD),
    ("priest", more.PRIEST),
    ("trader", more.TRADER),
    ("healer", more.HEALER),
    ("soldier", more.SOLDIER),
):
    ROLE_MOTIVATIONS[_tag] += added_pairs(2, _block)
SECRETS += added_pairs(2, society_secrets_2.GENERAL)
for _tag, _block in (
    ("ruler", society_secrets_2.RULER),
    ("guard", society_secrets_2.GUARD),
    ("priest", society_secrets_2.PRIEST),
    ("trader", society_secrets_2.TRADER),
    ("healer", society_secrets_2.HEALER),
    ("soldier", society_secrets_2.SOLDIER),
):
    ROLE_SECRETS[_tag] += added_pairs(2, _block)

# Content version 3 (append only: nothing above this line may change)
MOTIVATIONS += added_pairs(3, more3.WANTS)
for _tag, _block in (
    ("ruler", more3.RULER),
    ("guard", more3.GUARD),
    ("priest", more3.PRIEST),
    ("trader", more3.TRADER),
    ("healer", more3.HEALER),
    ("soldier", more3.SOLDIER),
):
    ROLE_MOTIVATIONS[_tag] += added_pairs(3, _block)
SECRETS += added_pairs(3, society_secrets_3.GENERAL)
for _tag, _block in (
    ("ruler", society_secrets_3.RULER),
    ("guard", society_secrets_3.GUARD),
    ("priest", society_secrets_3.PRIEST),
    ("trader", society_secrets_3.TRADER),
    ("healer", society_secrets_3.HEALER),
    ("soldier", society_secrets_3.SOLDIER),
):
    ROLE_SECRETS[_tag] += added_pairs(3, _block)
