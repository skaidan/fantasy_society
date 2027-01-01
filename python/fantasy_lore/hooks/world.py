"""Hooks drawn from the place itself: location, age, specialty, adversities, establishments.

Whatever a text names (a mine, an inn, the sea, a place of worship) is guaranteed by the
condition of its hook, so it cannot contradict a city profile that removed it.
"""

from ..models import SettlementType as T
from ..profile_rules import INN_LIKE, RIVER_LOCATIONS, WATER_LOCATIONS
from .growth import Growth
from .templates import ALL, CIVIL, HookTemplate, hook, kinds, say, when

SMALL = kinds(T.VILLAGE, T.TRADING_POST, T.VILLA)

WILD = kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.FORTIFICATION)

# Establishments that several tables list under different names
HEALERS = ("Healer", "Healers", "Master Healers")

WORLD: tuple[HookTemplate, ...] = (
    # -- location ------------------------------------------------------------------------------
    hook(
        "loc_mountain",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "A hunter swears a lamp burns every night in a crack of the high rock, where "
            "nobody can climb.",
            "Un cazador jura que cada noche arde una lámpara en una grieta de la roca alta, "
            "donde nadie puede trepar.",
            "A scholar lives up there, mapping the caves under the rock. She found a vein that "
            "others would kill for and is afraid of her own discovery. She will trade the map "
            "for supplies and silence, and a band of prospectors is already climbing.",
            "Allí arriba vive una erudita que cartografía las cuevas bajo la roca. Ha dado con "
            "un filón por el que otros matarían y teme su propio hallazgo. Cambiará el mapa por "
            "provisiones y silencio, y una partida de buscadores ya está subiendo.",
        ),
        say(
            "The rocks above have started to grumble at night, and the oldest say it is not "
            "the stone.",
            "Las rocas de arriba han empezado a rezongar de noche, y los más viejos dicen que "
            "no es la piedra.",
            "Prospectors from beyond are cutting a secret tunnel, and the slope above is "
            "weakening; a collapse will fall on whoever lives below. They will stop for a share "
            "of the find, or be driven out, but someone must climb up and see first.",
            "Unos buscadores de fuera excavan un túnel en secreto, y la ladera se debilita: un "
            "derrumbe caerá sobre quien viva debajo. Pararán a cambio de una parte del "
            "hallazgo, o se les expulsará, pero antes alguien tiene que subir a verlo.",
        ),
        when=(when("location", labels=("Mountains", "Mountain Pass")),),
    ),
    hook(
        "loc_forest",
        WILD,
        say(
            "Those who walk among the trees say they keep finding the same knotted stump, "
            "however they turn.",
            "Quienes caminan entre los árboles dicen que siempre acaban en el mismo tocón "
            "anudado, por más vueltas que den.",
            "A band of outlaws marks stumps to guide its own people, and whoever finds one is "
            "being watched. They want no trouble, only a message carried to a family in "
            "the settlement; refuse and they will start taking what they need.",
            "Una banda de proscritos marca tocones para guiar a los suyos, y a quien encuentra "
            "uno lo vigilan. No quieren problemas, solo que alguien lleve un mensaje a una "
            "familia del lugar; si se niegan, empezarán a coger lo que necesiten.",
        ),
        say(
            "A white-antlered deer has been seen at dawn near the edge of the trees, and the "
            "hunters who followed it came back silent.",
            "Al amanecer se ha visto un ciervo de cuernas blancas cerca del linde del bosque, y "
            "los cazadores que lo siguieron volvieron callados.",
            "The deer leads to a spring whose water heals, kept by a hermit who gives one cup "
            "to each who asks. Someone has begun to sell it in bottles, and the spring is "
            "running low. Protect the keeper, or take the seller's profit.",
            "El ciervo lleva a un manantial de agua curativa que cuida un ermitaño, y él da una "
            "copa a quien se la pide. Alguien ha empezado a venderla embotellada, y el "
            "manantial mengua. Se puede proteger al ermitaño, o quedarse con el negocio del "
            "vendedor.",
        ),
        when=(when("location", labels=("Forest", "Forest Outpost")),),
    ),
    hook(
        "loc_coast",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "Sailors swear a ship with no crew anchors off the shore on moonless nights and is "
            "gone by morning.",
            "Los marineros juran que en las noches sin luna fondea un barco sin tripulación "
            "frente a la costa, y que al amanecer ya no está.",
            "The ship is real and crewed by smugglers who hang a false lantern to be mistaken "
            "for a ghost. They unload to a local who owes them, and an inspection is due. Warn the "
            "debtor, take his place at the shore, or tip off the inspectors.",
            "El barco es real y lo tripulan contrabandistas que cuelgan un farol falso para "
            "pasar por fantasmas. Descargan para un vecino que les debe un favor, y se espera una "
            "inspección. Cabe avisar al deudor, ocupar su sitio en la orilla o delatarlos ante los "
            "inspectores.",
        ),
        say(
            "The tide keeps bringing in cargo from a wreck, and each time a different person "
            "claims it.",
            "La marea sigue trayendo carga de un naufragio, y cada vez la reclama alguien "
            "distinto.",
            "A wreck lies in shallow water and every storm loosens more of its cargo. Locals "
            "are quietly salvaging it, but it belongs to a distant owner whose agents have just "
            "arrived. The salvagers will fight to keep the rest: mediate a share, or lead the "
            "agents to the wreck.",
            "Un naufragio yace en aguas someras y cada temporal suelta más carga. Los vecinos "
            "la rescatan en silencio, pero pertenece a un dueño lejano cuyos agentes acaban de "
            "llegar. Los rescatadores pelearán por lo que queda: cabe mediar para repartir la "
            "carga, "
            "o llevar a los agentes hasta el casco.",
        ),
        when=(when("location", labels=tuple(sorted(WATER_LOCATIONS))),),
    ),
    hook(
        "loc_river",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "Somebody floats little paper boats on the water each night, and every one has "
            "a name written on it.",
            "Alguien echa cada noche barquitos de papel al agua, y cada uno lleva un nombre "
            "escrito.",
            "A grieving parent floats one boat for each person who drowned in a flood that an "
            "official could have prevented. The names are the official's accomplices. The parent "
            "wants the truth heard, not blood, but a hothead is copying the names for a "
            "different purpose.",
            "Un padre en duelo echa un barquito por cada persona que murió ahogada en una "
            "riada que un funcionario pudo evitar. Los nombres son los de sus cómplices. El "
            "padre quiere que se sepa la verdad, no sangre, pero un exaltado copia los nombres "
            "con otras intenciones.",
        ),
        when=(when("location", labels=tuple(sorted(RIVER_LOCATIONS))),),
    ),
    hook(
        "loc_desert",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.FORTIFICATION),
        say(
            "Water is rationed, and people say that somebody has found a spring and is hiding it.",
            "El agua está racionada, y se dice que alguien ha encontrado un manantial y lo "
            "esconde.",
            "A water-seller found a hidden spring and sneaks out buckets to sell dear while "
            "everyone else goes thirsty. He fears being robbed. Expose him and the spring will "
            "be shared and trampled; keep the secret and he keeps his profit.",
            "Un aguador dio con un manantial oculto y saca cubos a escondidas para venderlos "
            "caros mientras los demás pasan sed. Teme que lo roben. Si se le delata, el "
            "manantial se compartirá y se pisoteará; si se calla, él conserva su negocio.",
        ),
        when=(when("location", labels=("Desert", "Desert Stronghold")),),
    ),
    hook(
        "loc_underground",
        SMALL,
        say(
            "The lamps along the lower galleries go out one by one, and each time something "
            "is missing in the morning.",
            "Las lámparas de las galerías bajas se apagan una a una, y cada vez falta algo "
            "por la mañana.",
            "A child lost years ago survives in the dark below and steals oil and bread. The "
            "lamp-tender has been feeding him in secret. His kin would be overjoyed or "
            "ashamed, and a house that wronged them has reason to keep him hidden.",
            "Un niño perdido hace años sobrevive en la oscuridad de abajo y roba aceite y pan. "
            "El encargado de las lámparas lo alimenta en secreto. Su familia se alegraría o se "
            "avergonzaría, y una casa que les hizo daño tiene motivos para que siga oculto.",
        ),
        when=(when("location", labels=("Underground",)),),
    ),
    # -- age -----------------------------------------------------------------------------------
    hook(
        "age_ancient",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "The old folk say the first foundations were laid on top of something older, and "
            "that it sometimes knocks.",
            "Los viejos dicen que los primeros cimientos se echaron sobre algo más antiguo, y "
            "que a veces llama.",
            "Beneath lies a sealed cellar that earlier builders dug and then hid; the knocking "
            "is wind through a crack. A treasure hunter has begun to dig under a house whose "
            "owners know nothing of it. Seal the crack, or loot the cellar before the house "
            "falls in.",
            "Debajo hay una cámara sellada que constructores anteriores cavaron y luego "
            "ocultaron; los golpes son el viento por una grieta. Un buscador de tesoros ha "
            "empezado a cavar bajo una casa cuyos dueños no saben nada. Se puede sellar la "
            "grieta, o saquear la cámara antes de que la casa se hunda.",
        ),
        say(
            "They say the oldest charter has a line that was scratched out, and whoever finds "
            "it can claim something.",
            "Dicen que la carta más antigua tiene una línea raspada, y que quien la encuentre "
            "podrá reclamar algo.",
            "The line grants the founder's descendants a share of the income, and the "
            "descendant is a beggar who knows nothing. A clerk who knows is blackmailing the "
            "present beneficiaries. Restore the line, or take the clerk's price to forget it.",
            "La línea concede a los descendientes del fundador una parte de las rentas, y el "
            "descendiente es un mendigo que no sabe nada. Un escribiente que lo sabe chantajea "
            "a los beneficiarios actuales. Se puede restaurar la línea, o aceptar el precio del "
            "escribiente por olvidarla.",
        ),
        when=(when("age", labels=("Ancient", "Unknown")),),
    ),
    hook(
        "age_new",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "The founders keep a locked box that they say holds the founding vow, and they "
            "let nobody read it.",
            "Los fundadores guardan una caja cerrada con llave que dicen que contiene el "
            "juramento de fundación, y no dejan que nadie lo lea.",
            "The vow was broken in the first year: the founders took the land from a family "
            "that already worked it, and the box holds that family's deed. The heirs are "
            "looking for it. Return it, burn it, or sell it to the highest bidder.",
            "El juramento se rompió el primer año: los fundadores quitaron la tierra a una "
            "familia que ya la trabajaba, y en la caja está la escritura de esa familia. Los "
            "herederos la buscan. Se puede devolver, quemar o vender al mejor postor.",
        ),
        say(
            "Some of the first settlers are leaving by night, and they take their doors with them.",
            "Algunos de los primeros pobladores se marchan de noche, y se llevan las puertas.",
            "Their patron has doubled the rent without warning, and the leavers fear a trap. "
            "The patron's agent arrives soon to collect. Negotiate a fair rent, help the "
            "families flee, or find out what the patron really wants the land for.",
            "Su patrono ha duplicado la renta sin avisar, y los que se van temen una trampa. "
            "El agente del patrono llega pronto a cobrar. Se puede negociar una renta justa, "
            "ayudar a las familias a huir o averiguar para qué quiere realmente la tierra.",
        ),
        when=(when("age", labels=("Recent", "Young", "Founded")),),
    ),
    # -- specialty -----------------------------------------------------------------------------
    hook(
        "spec_agriculture",
        kinds(T.VILLAGE),
        say(
            "The farmers say the crops came up in neat rows nobody sowed, straight as a ruled "
            "line.",
            "Los labradores dicen que los cultivos han salido en hileras perfectas que nadie "
            "sembró, rectas como una raya.",
            "A stranger has been sowing by night a fast seed that tires the soil; he wants to "
            "prove it before selling it to a landlord. The first harvest is rich, the second "
            "will ruin the fields. Stop him, or share the seed and bear the cost.",
            "Un forastero siembra de noche una semilla veloz que cansa la tierra; quiere "
            "probarla antes de venderla a un terrateniente. La primera cosecha es buena, la "
            "segunda arruinará los campos. Cabe detener al forastero, o compartir la semilla y "
            "asumir el precio.",
        ),
        when=(when("specialty", labels=("Agriculture",)),),
    ),
    hook(
        "spec_livestock",
        kinds(T.VILLAGE),
        say(
            "The herders say the animals refuse to walk past a certain boundary stone and "
            "bleat all night.",
            "Los pastores dicen que los animales se niegan a pasar junto a cierto mojón y "
            "balan toda la noche.",
            "Someone has laid bitter weed along the boundary stone, hoping the flock strays "
            "and can be seized as trespass under an old law. The culprit is a neighbouring "
            "family with a legal claim. Clear the weed and prove who sowed it, or take their "
            "offer.",
            "Alguien ha sembrado hierba amarga junto al mojón, con la esperanza de que el "
            "rebaño se extravíe y pueda embargarse por invasión según una vieja ley. El "
            "culpable es una familia vecina con un derecho legal. Se puede limpiar la hierba "
            "y demostrar quién la sembró, o aceptar su oferta.",
        ),
        when=(when("specialty", labels=("Livestock",)),),
    ),
    hook(
        "spec_mining",
        kinds(T.VILLAGE),
        say(
            "The miners say they hear tapping from the rock of the oldest tunnel, answering "
            "their own picks.",
            "Los mineros dicen que oyen golpecitos en las paredes del túnel más viejo, que "
            "responden a sus picos.",
            "It is no ghost: a crew from a neighbouring claim is digging toward the same vein, "
            "and the tapping is their signal. A clash underground is coming, with a risk of "
            "collapse. Unite the crews, or set them against each other and take the vein.",
            "No es ningún fantasma: una cuadrilla de una mina vecina cava hacia el mismo "
            "filón, y los golpes son su señal. Se acerca un choque bajo tierra, con riesgo de "
            "derrumbe. Se puede unir a las cuadrillas, o enfrentarlas y quedarse con el filón.",
        ),
        when=(when("specialty", labels=("Mining",)),),
    ),
    hook(
        "spec_forestry",
        kinds(T.VILLAGE),
        say(
            "The loggers marked the biggest tree to fell, and in the morning every mark was on "
            "a different tree.",
            "Los leñadores marcaron el árbol más grande para talarlo, y por la mañana todas "
            "las marcas estaban en otros árboles.",
            "The hollow of the biggest tree holds the savings of three families who trust "
            "nobody, and they move the marks to protect it. Felling it would destroy their "
            "money. Tell them others know, or help them find a better hiding place.",
            "El hueco del árbol más grande guarda los ahorros de tres familias que no se fían "
            "de nadie, y cambian las marcas para protegerlo. Talarlo destruiría su dinero. Se "
            "les puede decir que otros lo saben, o ayudarlas a hallar un escondite mejor.",
        ),
        when=(when("specialty", labels=("Forestry",)),),
    ),
    hook(
        "spec_fishing",
        kinds(T.VILLAGE),
        say(
            "The fishers say the catch has been unusually big, but every fish has something "
            "sewn inside.",
            "Los pescadores dicen que la pesca es extraordinaria, pero que cada pez lleva algo "
            "cosido dentro.",
            "A smuggling ring uses the catch to carry messages and small gems, paying the "
            "fishers to keep quiet. The ring is losing a courier and needs new ones. Join them, "
            "or follow the fish to whoever opens them.",
            "Una red de contrabando usa la pesca para pasar mensajes y gemas pequeñas, y paga "
            "a los pescadores por callar. La red pierde un correo y necesita otros. Cabe unirse a "
            "ellos, o seguir los peces hasta quien los abre.",
        ),
        when=(when("specialty", labels=("Fishing",)),),
    ),
    hook(
        "spec_crafting",
        kinds(T.VILLAGE),
        say(
            "The crafters say everything made here this season carries the same hidden mark in "
            "its seams, and nobody admits to putting it there.",
            "Los artesanos dicen que todo lo que se hace aquí esta temporada lleva la misma "
            "marca escondida en las costuras, y nadie reconoce haberla puesto.",
            "A secretive apprentice signs every piece with the symbol of a banned guild, hoping "
            "to bring it back from the shadows. The guild's enemies are watching the market. "
            "Warn the apprentice, or use the mark to find the guild and make a deal.",
            "Un aprendiz reservado firma cada pieza con el símbolo de un gremio prohibido, con "
            "la esperanza de sacarlo de la sombra. Los enemigos del gremio vigilan el mercado. "
            "Se puede avisar al aprendiz, o usar la marca para dar con el gremio y negociar.",
        ),
        when=(when("specialty", labels=("Crafting",)),),
    ),
    hook(
        "spec_trade",
        kinds(T.CITY, T.CAPITAL),
        say(
            "A shipment of plain salt was sold three times this week at three prices, and each "
            "buyer swears it was the same barrel.",
            "Un cargamento de sal corriente se vendió tres veces esta semana a tres precios, y "
            "cada comprador jura que era el mismo barril.",
            "A double-dealing broker sells one cargo to several buyers while it is still held "
            "up on the way. When it arrives he can deliver to only one. He is looking for a "
            "courier to hurry the cargo, or for someone to take the blame. Join him or catch "
            "him.",
            "Un corredor tramposo vende una misma carga a varios compradores mientras sigue "
            "retenida por el camino. Cuando llegue, solo podrá entregársela a uno. Busca un "
            "mensajero que le acelere la carga, o a alguien que cargue con la culpa. Cabe unirse a "
            "él o atraparlo.",
        ),
        when=(when("specialty", labels=("Trade Hub", "Commercial Hub")),),
    ),
    hook(
        "spec_military",
        kinds(T.CITY, T.CAPITAL),
        say(
            "Recruits say the drill master has begun marching them at night, in silence, to the "
            "edge of the settlement and back.",
            "Los reclutas dicen que el instructor ha empezado a hacerlos marchar de noche, en "
            "silencio, hasta las afueras y de vuelta.",
            "He is rehearsing a night raid he has been ordered to carry out against a rival "
            "faction, and he doubts the order. The recruits do not know. He needs proof that the "
            "order is forged, or the nerve to obey it.",
            "Ensaya un asalto nocturno que le han ordenado dar contra una facción rival, y "
            "duda de la orden. Los reclutas no lo saben. Necesita pruebas de que la orden es "
            "falsa, o el valor para obedecerla.",
        ),
        when=(when("specialty", labels=("Military Center", "Military Capital")),),
    ),
    hook(
        "spec_religious",
        kinds(T.CITY, T.CAPITAL),
        say(
            "Pilgrims whisper that a relic has been replaced with a copy, and the clergy will "
            "not let anyone near it.",
            "Los peregrinos susurran que una reliquia ha sido sustituida por una copia, y que "
            "el clero no deja que nadie se acerque.",
            "The relic was pawned to pay for repairs, and the copy is good. The clergy hope to "
            "buy it back before the feast, but the pawnbroker's price has doubled. Return it "
            "discreetly, or let the faithful learn the truth on the feast day.",
            "La reliquia se empeñó para pagar unas reparaciones, y la copia es buena. El clero "
            "espera recuperarla antes de la fiesta, pero el prestamista ha doblado el precio. "
            "Se puede devolver con discreción, o dejar que los fieles sepan la verdad el día "
            "de la fiesta.",
        ),
        when=(when("specialty", labels=("Religious Capital", "Religious Center")),),
    ),
    # -- village adversities -------------------------------------------------------------------
    hook(
        "adv_conflict",
        kinds(T.VILLAGE),
        say(
            "The quarrel that split the village is back: someone has scratched the old insult "
            "on a door.",
            "La riña que dividió al pueblo ha vuelto: alguien ha grabado el viejo insulto en "
            "una puerta.",
            "An outsider who buys land cheaply profits whenever families fall out, and has "
            "paid a hothead to stir them. Both families have a point and neither knows. Expose "
            "the buyer and they may reconcile, or take his side and share the spoils.",
            "Un forastero que compra tierras baratas gana cada vez que las familias se pelean, "
            "y ha pagado a un exaltado para avivarlo. Ambas familias tienen su razón y "
            "ninguna lo sabe. Si se delata al comprador, quizá se reconcilien; o cabe ponerse de "
            "su lado y repartirse el botín.",
        ),
        when=(when("adversities", labels=("Conflict",)),),
    ),
    hook(
        "adv_famine",
        kinds(T.VILLAGE),
        say(
            "They say the pantry of the oldest house is full while the others go hungry.",
            "Dicen que la despensa de la casa más antigua está llena mientras los demás "
            "pasan hambre.",
            "The oldest family hoards food because its elder dreams of a worse year coming. "
            "They would share if convinced, but the hungry are about to storm the house. Calm "
            "both sides and arrange a fair sharing, or let the crowd take what it likes while "
            "the family flees.",
            "La familia más antigua acapara comida porque su anciana sueña con un año peor. "
            "Compartirían si se les convenciera, pero los hambrientos están a punto de asaltar "
            "la casa. Se puede calmar a ambos bandos y organizar un reparto justo, o dejar que "
            "la multitud coja lo que quiera mientras la familia huye.",
        ),
        when=(when("adversities", labels=("Famine",)),),
    ),
    hook(
        "adv_incursion",
        kinds(T.VILLAGE),
        say(
            "Armed strangers were seen watching the village from a distance, and in the "
            "morning a sheep was gone.",
            "Se vio a unos forasteros armados observando el pueblo desde lejos, y por la "
            "mañana faltaba una oveja.",
            "They are deserters who want to buy supplies, not to fight, but a hot-headed "
            "villager shot at one and now they mean revenge. Broker a truce and supplies, or "
            "let the villagers face them alone.",
            "Son desertores que quieren comprar provisiones, no pelear, pero un vecino "
            "exaltado disparó contra uno y ahora buscan venganza. Se puede negociar una tregua "
            "y provisiones, o dejar que los vecinos les hagan frente solos.",
        ),
        when=(when("adversities", labels=("Incursion",)),),
    ),
    hook(
        "adv_plague",
        kinds(T.VILLAGE),
        say(
            "Folk say the sickness is not over, only sleeping, and one family has kept its "
            "door barred for weeks.",
            "Se dice que la enfermedad no ha terminado, solo duerme, y que una familia lleva "
            "semanas con la puerta atrancada.",
            "The family hides a survivor who carries the sickness without suffering it; the "
            "village would drive them out. A travelling physician who saw the survivor believes "
            "the blood "
            "could be a cure. The family will fight to protect them. Cure or quarantine.",
            "La familia esconde a un superviviente que porta la enfermedad sin sufrirla; el "
            "pueblo lo expulsaría. Una médica ambulante que lo vio cree que su sangre podría ser "
            "un "
            "remedio. La familia luchará por protegerlo. Hay que elegir entre curar y aislar.",
        ),
        when=(when("adversities", labels=("Plague",)),),
    ),
    hook(
        "adv_disaster",
        kinds(T.VILLAGE),
        say(
            "The ruin left by the disaster has uncovered something that was never meant to see "
            "daylight, and the elders have set people to stand over it.",
            "Los destrozos de la catástrofe han dejado a la vista algo que nunca debió ver la "
            "luz, y los ancianos han puesto gente a vigilarlo.",
            "It is the cache of a vanished neighbour, full of goods and records. The elders "
            "plan to sell it to pay for repairs; the previous owners' heirs are on their "
            "way. The village is split. Side with the sale, the heirs, or the ones who want it "
            "buried again.",
            "Es el escondite de un vecino desaparecido, lleno de bienes y papeles. Los "
            "ancianos planean venderlo para pagar las reparaciones; los herederos de los "
            "antiguos dueños vienen de camino. El pueblo está dividido. Se puede apoyar la "
            "venta, a los herederos, o a quienes quieren volver a enterrarlo.",
        ),
        when=(when("adversities", labels=("Natural Disaster",)),),
    ),
    hook(
        "adv_betrayal",
        kinds(T.VILLAGE),
        say(
            "Somebody sold the village out, say the people, and now nobody dares speak a name.",
            "Alguien vendió al pueblo, dice la gente, y ahora nadie se atreve a decir un nombre.",
            "The traitor is a well-liked villager coerced by a lender who threatened her "
            "child. She is repentant and ready to confess, but the villagers would punish "
            "her harshly, and the lender will soon make another demand. Protect her to catch "
            "him, or give her up.",
            "La traidora es una vecina querida a la que presionó un prestamista amenazando a "
            "su hijo. Está arrepentida y dispuesta a confesar, pero los vecinos la castigarían "
            "con dureza, y el prestamista pronto hará otra exigencia. Cabe proteger a la traidora "
            "para atraparlo a él, o entregarla.",
        ),
        when=(when("adversities", labels=("Betrayal",)),),
    ),
    hook(
        "adv_resources",
        kinds(T.VILLAGE),
        say(
            "What the land used to give comes up thin now, and the old folk say it has been "
            "asked once too often.",
            "Lo que antes daba la tierra sale escaso, y los viejos dicen que se le ha pedido "
            "una vez de más.",
            "A neighbouring outfit has been working the same source from the other side, and "
            "the village's share thins accordingly. They do not know their neighbours exist. "
            "A negotiation could share it; a fight could ruin both.",
            "Una empresa vecina trabaja la misma fuente por el otro lado, y la parte del "
            "pueblo mengua en consecuencia. No saben que tienen vecinos. Una negociación "
            "podría repartirla; una pelea podría arruinar a ambos.",
        ),
        when=(when("adversities", labels=("Loss of Resources",)),),
    ),
    # -- establishments ------------------------------------------------------------------------
    hook(
        "place_inn",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL),
        say(
            "The innkeeper says the guest in the end room paid a year in advance and has not "
            "left it once.",
            "Quien lleva la posada dice que el huésped de la última habitación pagó un año por adelantado "
            "y no ha salido ni una vez.",
            "The guest is a fugitive hidden by a protector who has missed the last payment. The "
            "innkeeper is deciding whether to keep quiet, ask for more, or sell the secret to "
            "the pursuers, who are a week away. Help the fugitive out, or collect the price.",
            "El huésped es un fugitivo al que esconde un protector que ha faltado al último "
            "pago. Quien la lleva decide si calla, pide más o vende el secreto a los perseguidores, "
            "que están a una semana. Se puede ayudar al fugitivo a salir, o cobrar el precio.",
        ),
        when=(when("services", "shops", labels=tuple(sorted(INN_LIKE))),),
        families=("inn",),
    ),
    hook(
        "place_tavern",
        kinds(T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "The regulars at the tavern say the stranger who plays dice there never loses, "
            "and never wins more than a drink.",
            "Los parroquianos de la taberna dicen que el forastero que juega a los dados nunca "
            "pierde, y que nunca gana más que una copa.",
            "He is a courier for a ransom: the dice are code, and the drinks he wins are "
            "receipts for the keep of a kidnapped child held nearby. Some of the regulars he "
            "plays with are the captors. Find the child before the courier is missed.",
            "Es el mensajero de un rescate: los dados son un código, y las copas que gana son "
            "recibos de la manutención de un niño secuestrado que está cerca. Algunos de los "
            "parroquianos con quienes juega son los captores. Hay que hallar al niño antes de "
            "que echen en falta al mensajero.",
        ),
        when=(when("shops", "services", labels=("Tavern",)),),
        families=("tavern",),
    ),
    hook(
        "place_healer",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "The healer has been seen burying jars at night, far from any garden.",
            "Han visto enterrar tarros de noche, lejos de cualquier huerto, a quien se ocupa de curar.",
            "The jars hold seeds of a rare herb that the healer tries to grow in secret, with "
            "money from a dying patron. The herb is running out nearby, and a rival wants the "
            "patch. Guard the buried stock, or reveal where the herb grows.",
            "Los tarros contienen semillas de una hierba rara que esa persona intenta cultivar "
            "en secreto, con el dinero de un paciente moribundo. La hierba escasea por la zona, "
            "y un rival quiere el sitio. Se puede vigilar lo enterrado, o revelar dónde crece "
            "la hierba.",
        ),
        when=(when("services", "shops", labels=HEALERS),),
        families=("healer",),
    ),
    hook(
        "place_worship",
        kinds(T.VILLAGE, T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL, T.FORTIFICATION),
        say(
            "The faithful say the offering box at the place of worship is always empty on the "
            "morning after a full house.",
            "Los fieles dicen que el cepillo del lugar de culto está siempre vacío a la mañana "
            "siguiente de una gran asistencia.",
            "The keeper takes the offerings to feed a hidden group of refugees in a cellar. "
            "The faithful would help if they knew, but the keeper fears whoever is hunting "
            "them. Back the keeper, or report the refugees and take the reward.",
            "Quien cuida el lugar se lleva las ofrendas para alimentar a un grupo de refugiados "
            "escondido en un sótano. Los fieles ayudarían si lo supieran, pero esa persona "
            "teme a quienes los persiguen. Cabe apoyar a quien cuida el lugar, o denunciar a los refugiados y "
            "cobrar la recompensa.",
        ),
        when=(when("worship_places"),),
        families=("temple", "shrine", "grove"),
    ),
)


# The rumours about the place and the world: more variants and new templates.
#
# Every line of ``TEXT`` is one variant, rumour and truth in English and in Spanish (see
# ``hooks.growth``). Whatever a text names (a mine, an inn, the sea, a place of worship) is
# guaranteed by the condition of its template, as in ``hooks.world``.

TEXT = """
== loc_mountain
A pedlar who crossed the high pass says every cairn along it has been rebuilt in the shape of an arrow, all pointing the same way. || Un buhonero que cruzó el paso alto dice que todos los hitos del camino han sido reconstruidos en forma de flecha, y todas apuntan al mismo lado. || The arrows were laid by a band of refugees fleeing over the range, to guide the stragglers to a cave where they sheltered. The cave is a real refuge and the band is still there, starving. They will pay what they can for food and word of the lowland. || Las flechas las dejó una banda de refugiados que huían por la sierra, para guiar a los rezagados a una cueva donde se refugiaron. La cueva es un refugio de verdad y la banda sigue allí, pasando hambre. Pagarán lo que puedan por comida y noticias de las tierras bajas.
They say a shepherd found a great horn lying in the snow, too big for any beast, and that when blown it answers from the rock. || Dicen que un pastor encontró en la nieve un gran cuerno, demasiado grande para cualquier animal, y que al soplarlo le responde la roca. || The horn is an old signal-horn of a vanished watch, and the echo is the work of a particular cliff that returns the note. It is valuable to a collector. But it was blown near a fragile slope, and the shepherd's flock has already caused a small slide. The next blow could be worse. || El cuerno es una vieja corneta de señales de un puesto desaparecido, y el eco es obra de un risco concreto que devuelve la nota. Es valioso para un coleccionista. Pero lo sopló junto a una ladera frágil, y el rebaño del pastor ya ha provocado un pequeño desprendimiento. El próximo soplido podría ser peor.
Folk who live under the peaks say a stranger has been carving names into the rock face above the road, one a night, and the names are of the living. || La gente que vive bajo los picos dice que un forastero talla nombres en la roca sobre el camino, uno por noche, y son nombres de vivos. || The carver is a mason hired to make a memorial for a lord who wishes to be remembered, and who has asked him to start with those he wants to honour. The names are of friends and debtors alike. A name left off the list is an insult, and some are already angry. || El tallista es un cantero contratado para hacer un monumento a un señor que desea ser recordado, y que le ha pedido que empiece por quienes quiere honrar. Los nombres son tanto de amigos como de deudores. Un nombre que no figure es un insulto, y algunos ya están enfadados.
It is said that a cold wind comes down from the heights each evening and that people who stand in it hear their own voice answering a question they have not yet been asked. || Se dice que cada tarde baja de las alturas un viento frío y que quienes se ponen en él oyen su propia voz respondiendo a una pregunta que aún no les han hecho. || The wind funnels through a crack that turns it into a whisper, and people hear only their own half-formed thoughts. It is no magic, but it unsettles people and a local con-artist has started charging to "interpret" the words. Many have paid. || El viento se cuela por una grieta que lo convierte en un susurro, y la gente solo oye sus propios pensamientos a medio formar. No es magia, pero inquieta a la gente y un embaucador local ha empezado a cobrar por «interpretar» las palabras. Muchos han pagado.
Hunters say a ram with golden horns has been seen on the high ledges, and that anyone who kills it will be cursed, but that a purse of gold waits for anyone who brings it down. || Los cazadores dicen que se ha visto un carnero de cuernos dorados en las repisas altas, y que quien lo mate quedará maldito, pero que una bolsa de oro espera a quien lo abata. || The ram is real, only gilded by a trick of the sunset, and the purse is the offer of a wealthy collector who wants the horns. The collector is not honest and has no plan to pay. A hunter who accepts will find the contract is a trap that makes him liable for any damage. || El carnero es real, solo dorado por un juego del atardecer, y la bolsa es la oferta de un coleccionista rico que quiere los cuernos. El coleccionista no es honrado y no piensa pagar. El cazador que acepte descubrirá que el contrato es una trampa que lo hace responsable de cualquier daño.

== loc_forest
Woodsmen say a path appeared overnight between two ancient oaks, and the path is lined with small bells that never ring. || Los leñadores dicen que un sendero apareció de la noche a la mañana entre dos robles antiguos, y que está bordeado de campanillas que nunca suenan. || A hermit hung the bells to mark a safe route for a family of refugees who are hiding deeper in the forest, and the silence of the bells is a matter of felt wrapped around the clappers. The hermit will guide anyone who can be trusted, and the family has food to trade. || Un ermitaño colgó las campanillas para marcar una ruta segura a una familia de refugiados que se esconde más adentro del bosque, y el silencio de las campanillas se debe al fieltro que envuelve los badajos. El ermitaño guiará a quien merezca confianza, y la familia tiene comida para intercambiar.
They say the forest has begun to shift: a stream that ran east now runs west, and a clearing has closed up. || Dicen que el bosque ha empezado a cambiar: un arroyo que corría al este corre ahora al oeste, y un claro se ha cerrado. || Beavers, not magic, have dammed the stream and a landslide has covered the clearing. But under the landslide lies an old charcoal-burners' camp, and a body has been found there, dead for years, with a knife still at its belt. An old murder wants telling. || Los responsables son castores, no magia, que han represado el arroyo, y un desprendimiento ha cubierto el claro. Pero bajo el desprendimiento yace un viejo campamento de carboneros, y se ha hallado allí un cuerpo, muerto hace años, con un cuchillo aún al cinto. Un viejo crimen pide ser contado.
The charcoal-burners say a stranger leaves them a coin on a stump every full moon, and takes away one of their cold ashes in a jar. || Los carboneros dicen que un forastero les deja una moneda en un tocón cada luna llena, y se lleva una de sus cenizas frías en un tarro. || The stranger is an alchemist who needs a specific kind of ash for a dye and pays handsomely. He is shy and prefers not to be seen. But he is also being followed by a rival who wants the secret, and the burners may be asked to take sides. || El forastero es un alquimista que necesita un tipo concreto de ceniza para un tinte y paga con generosidad. Es tímido y prefiere que no lo vean. Pero también lo sigue un rival que quiere el secreto, y quizá pidan a los carboneros que tomen partido.
Travellers through the woods report meeting a woman who sells nothing and asks only for news of the road, and who is always standing exactly where the path forks. || Los viajeros que cruzan el bosque cuentan que se encuentran con una mujer que no vende nada y solo pide noticias del camino, y que siempre está justo donde el sendero se bifurca. || She is a former courier who has lost her post and now sells information to those who pay, collecting road news in return for tips on the best route. She is shrewd and kindly and has begun to be noticed by a band of outlaws who think she is a spy. || Es una antigua mensajera que perdió su empleo y ahora vende información a quien paga, recogiendo noticias del camino a cambio de consejos sobre la mejor ruta. Es astuta y amable y ha empezado a llamar la atención de una banda de forajidos que cree que es espía.
It is said the forest-folk hold a gathering at the old oak every seventh night, and that those who approach are asked a riddle at the edge of the clearing. || Se dice que la gente del bosque celebra una reunión en el viejo roble cada séptima noche, y que a quienes se acercan les plantean un acertijo al borde del claro. || The gathering is a meeting of poachers who share their catch and agree on territories, and the riddle is a password. They are not dangerous unless crossed. If a newcomer solves the riddle, they will be welcomed. The answer is something a woodsman would know. || La reunión es un encuentro de furtivos que se reparten la caza y acuerdan sus territorios, y el acertijo es una contraseña. No son peligrosos a menos que se los contraríe. Si un recién llegado resuelve el acertijo, lo recibirán. La respuesta es algo que un leñador sabría.

== loc_coast
Dockers say a lighthouse that has been dark for years glowed two nights ago, and that something answered from the water. || Los estibadores dicen que un faro apagado desde hace años brilló hace dos noches, y que algo respondió desde el agua. || A smuggler has restored the light to guide his cargo through a dangerous passage, and he answers with a lantern from his boat. He pays the harbour keeper to look away. A navy cutter is due, and the smuggler will want warning in time. || Un contrabandista ha restaurado la luz para guiar su cargamento por un paso peligroso, y responde con un farol desde su barco. Paga al encargado del puerto para que mire a otra parte. Se espera un cúter de la armada, y el contrabandista querrá que le avisen a tiempo.
They say the fishermen have found a dead whale on the beach, and that the people who go to cut it up come back changed. || Dicen que los pescadores han hallado una ballena muerta en la playa, y que quienes van a descuartizarla vuelven cambiados. || The whale carries ambergris, a rare perfume-stuff, and the finders have kept it quiet and are quarrelling over the shares. The change in them is only a loss of friendship. A fair arbiter could settle the shares and take a cut. || La ballena lleva ámbar gris, una rara materia para perfumes, y los hallazgos se han callado y se disputa el reparto. El cambio en ellos es solo una pérdida de amistad. Un árbitro justo podría fijar las partes y quedarse con una comisión.
Sailors have begun to leave a bowl of milk on the shore at night, and it is empty each morning. || Los marineros han empezado a dejar un cuenco de leche en la orilla por la noche, y cada mañana está vacío. || A stray cat colony, grown large, takes the milk, and the sailors are only keeping an old custom. But someone is also leaving notes in the bowl, and a courier of a foreign trade house collects them. The house would pay for a look at the notes. || Una colonia de gatos callejeros, ya numerosa, se lleva la leche, y los marineros solo mantienen una vieja costumbre. Pero alguien deja también notas en el cuenco, y un correo de una casa comercial extranjera las recoge. La casa pagaría por echar un vistazo a las notas.
It is said that the tide has been going out farther each month, and that an old causeway has begun to show beneath the mud. || Se dice que la marea baja cada mes más lejos, y que una vieja calzada empieza a asomar bajo el fango. || The causeway is real and leads to a rock where the founders kept a store of grain and tools for emergencies. The store is probably spoiled, but a small chest of old coins may remain. A rival group has already begun to take measurements at low water. || La calzada es real y lleva a un peñasco donde los fundadores guardaban una reserva de grano y herramientas para emergencias. La reserva está probablemente echada a perder, pero tal vez quede un pequeño cofre de monedas antiguas. Un grupo rival ya ha empezado a tomar medidas con la marea baja.
Boatmen swear that at dusk a rowing boat with no oars crosses the bay, always the same distance from shore, always empty. || Los barqueros juran que al anochecer cruza la bahía un bote sin remos, siempre a la misma distancia de la orilla, siempre vacío. || The boat is on a fixed line that a smuggler uses to send small goods across a channel, pulled by a hidden cable. It works only at dusk when the light is poor. The smuggler is an inventive man who would trade his method for a quiet life. || El bote va sujeto a un cabo oculto con que un contrabandista pasa pequeñas mercancías a través de un canal. Solo funciona al anochecer, con mala luz. El contrabandista es un hombre ingenioso que cambiaría su método por una vida tranquila.

== loc_river
Washerwomen say the river ran red for an hour yesterday, and then cleared as if nothing had happened. || Las lavanderas dicen que ayer el río corrió rojo durante una hora, y luego se aclaró como si nada. || A dye-works upstream let a vat drain by mistake, and the owner has quietly sent men to pay off the people downstream. The mistake was not the first, and the owner is also hiding a failing business. A report to a superior would force him to change his methods. || Una tintorería río arriba vació un tonel por error, y el dueño ha enviado en silencio a unos hombres a compensar a la gente de aguas abajo. No era el primer error, y el dueño esconde además un negocio en quiebra. Un informe a un superior le obligaría a cambiar sus métodos.
They say a ferryman has been charging nothing for the crossing this month, and nobody knows why. || Dicen que un barquero no cobra nada por el cruce este mes, y nadie sabe por qué. || The ferryman's licence is about to be sold, and he is building goodwill so that the people will protest at the sale. He is a decent man and his fear of losing the ferry is real. The buyer is a stranger who plans to raise the fares fivefold. || La licencia del barquero está a punto de venderse, y él se gana voluntades para que la gente proteste por la venta. Es un hombre decente y su miedo a perder la barca es real. El comprador es un forastero que planea multiplicar por cinco las tarifas.
Fishermen have hauled up a net full of coins and iron keys, all rusted into one clump, and a local lord has claimed it. || Unos pescadores han sacado una red llena de monedas y llaves de hierro, oxidadas en un solo bloque, y un señor local lo ha reclamado. || The clump is from a flooded old customs-house, and the lord has no real claim: the river has always been common. The fishermen are afraid of him. A lawyer who knows the old charters could defend them and would be rewarded. || El bloque procede de una vieja aduana inundada, y el señor no tiene derecho real: el río siempre ha sido común. Los pescadores le temen. Un abogado que conozca las viejas cartas podría defenderlos y sería recompensado.
Reed-cutters say a person who looks exactly like a drowned man has been seen on the bank, and that they always ask for the date. || Los segadores de cañas dicen que han visto en la orilla a una persona que se parece exactamente a un ahogado, y que siempre pregunta la fecha. || The man is not dead: he was swept downstream and lost his memory, and he is trying to work out how long he has been away. He has a family who think him drowned. A kind answer, and a gentle account of what happened, would be welcome. || El hombre no está muerto: lo arrastró la corriente y perdió la memoria, y trata de calcular cuánto tiempo ha pasado. Tiene una familia que lo cree ahogado. Una respuesta amable y un relato suave de lo ocurrido serían bienvenidos.
A mill-wheel that has been still for a generation turned by itself last night, and the miller's old mother wept. || Una rueda de molino parada desde hace una generación giró sola anoche, y la vieja madre del molinero lloró. || The river rose after a distant dam burst, and the wheel turned for a few hours. The old woman is not sad but grateful, because she was told as a girl that the wheel would turn again when her husband's name was cleared. His name, in fact, is soon to be cleared by a letter. || El río subió tras reventar un dique lejano, y la rueda giró unas horas. La anciana no está triste sino agradecida, porque de niña le dijeron que la rueda volvería a girar cuando se limpiara el nombre de su marido. Su nombre, en efecto, pronto quedará limpio por una carta.

== loc_desert
They say the sand has uncovered a straight line of pale stones running toward the horizon, and the old nomads refuse to follow it. || Dicen que la arena ha dejado al descubierto una línea recta de piedras pálidas que corre hacia el horizonte, y los viejos nómadas se niegan a seguirla. || The stones mark an ancient road to a buried well, and the nomads avoid it because their grandfathers lost a caravan there. The well is real and may be life-saving, but the route crosses a stretch where the dunes shift and bury travellers. || Las piedras marcan un camino antiguo hacia un pozo enterrado, y los nómadas lo evitan porque sus abuelos perdieron una caravana allí. El pozo es real y podría salvar vidas, pero la ruta cruza un tramo donde las dunas se mueven y entierran a los viajeros.
Caravan drivers say they have started to see a rider on a white camel keeping pace with them along the ridge, and he never speaks. || Los caravaneros dicen que han empezado a ver a un jinete en un camello blanco que sigue su paso por la cresta, y que nunca habla. || The rider is a lost heir who has taken up the habit of escorting caravans for the company and the water. He is proud and will not admit he is lonely. He knows where a hidden spring is and would show it for a promise to carry a message. || El jinete es un heredero perdido que ha cogido la costumbre de escoltar caravanas por la compañía y el agua. Es orgulloso y no admite que se siente solo. Sabe dónde hay un manantial oculto y lo mostraría a cambio de la promesa de llevar un mensaje.
It is said that a merchant buried his entire fortune under a dune and died before he could mark the place, and the dune has since moved a mile. || Se dice que un mercader enterró toda su fortuna bajo una duna y murió antes de marcar el lugar, y la duna se ha movido desde entonces una milla. || The fortune is not under any dune but in the merchant's house, in a false partition, and his heirs have not looked because they believe the story. A clever visitor who inspected the house might find it. The heirs would share it with whoever helped. || La fortuna no está bajo ninguna duna sino en la casa del mercader, tras un tabique falso, y sus herederos no han mirado porque creen la historia. Un visitante listo que inspeccionara la casa podría hallarla. Los herederos la compartirían con quien ayudara.
Water-carriers whisper that a well they have used for years has begun to taste faintly of honey. || Los aguadores susurran que un pozo que llevan años usando ha empezado a saber ligeramente a miel. || A honey store was spilled into the well by a thief fleeing a pursuer, and the sweet taste will pass in days. The thief is hiding in the pump house and is half-starved. If helped, he will confess to a larger theft: a stolen reserve of fresh water. || Un ladrón que huía de un perseguidor derramó una reserva de miel en el pozo, y el sabor dulce se pasará en unos días. El ladrón se esconde en la caseta de la bomba y está medio muerto de hambre. Si lo ayudan, confesará un robo mayor: el de una reserva de agua dulce.
They say a trader brought a cart of ice across the sands and sold every block in an hour, and nobody has seen how he kept it from melting. || Dicen que un comerciante trajo un carro de hielo a través de las arenas y vendió cada bloque en una hora, y nadie ha visto cómo lo mantuvo sin derretirse. || He wrapped the ice in layers of wet straw and felt, a trick from a distant country, and made a fortune. His method is no secret to the right buyer. He now has a monopoly and means to keep it. A rival could learn from the straw. || Envolvió el hielo en capas de paja húmeda y fieltro, un truco de un país lejano, y hizo fortuna. Su método no es un secreto para el comprador adecuado. Ahora tiene un monopolio y piensa conservarlo. Un rival podría aprender de la paja.

== loc_underground
People say the deep tunnels have begun to smell of rain, though no rain has fallen in a year. || La gente dice que los túneles hondos han empezado a oler a lluvia, aunque hace un año que no llueve. || A new passage has opened to the surface, and fresh air is flowing down. It leads to a hidden valley where a lost community lives, and the first scouts are on their way. A joint welcome could open a profitable exchange, or start a dangerous misunderstanding. || Se ha abierto un nuevo pasaje a la superficie, y baja aire fresco. Lleva a un valle oculto donde vive una comunidad perdida, y los primeros exploradores van de camino. Una bienvenida conjunta podría abrir un provechoso intercambio, o iniciar un peligroso malentendido.
They say a lamp in the lower levels has burned for a hundred years without oil, and that someone tends it. || Dicen que una lámpara de los niveles bajos arde desde hace cien años sin aceite, y que alguien la cuida. || The lamp burns a gas from a vent, and the keeper is an old hermit who tends the vent so that it does not choke the passage. He is the last of a family who did it as a duty. He is old and has no heir, and if he dies the vent will foul the air. || La lámpara arde con un gas de una chimenea, y el guardián es un viejo ermitaño que cuida la chimenea para que no ahogue el pasaje. Es el último de una familia que lo hacía como deber. Es viejo y no tiene heredero, y si muere el gas viciará el aire.
Diggers say a slab of rock in the east gallery has begun to sweat, and that a faint knocking can be heard from the other side. || Los excavadores dicen que una pared de la galería este ha empezado a sudar, y que se oye un golpeteo débil al otro lado. || A cavern full of water lies behind it, and the knocking is the sound of pressure on the stone. If the rock gives way, the lower levels will flood. A skilled engineer could drain it slowly, but the work needs the cooperation of two quarrelling families. || Detrás hay una caverna llena de agua, y el golpeteo es el sonido de la presión sobre la piedra. Si la pared cede, los niveles bajos se inundarán. Un ingeniero hábil podría drenarla despacio, pero el trabajo requiere la cooperación de dos familias enemistadas.
People say a stranger came up from below, walking slowly, blinking at the lamps, and asked what year it was. || La gente dice que un forastero subió de abajo, caminando despacio, parpadeando ante las lámparas, y preguntó en qué año estaban. || He is a prospector who was trapped for two years in a cut-off tunnel, and survived on water and fungus. He is thin but in good spirits and has a map of the lower tunnels that nobody else has. His claim is rich and he will trade it. || Es un buscador que quedó atrapado dos años en un túnel cortado, y sobrevivió con agua y hongos. Está flaco pero de buen ánimo y tiene un mapa de los túneles bajos que nadie más posee. Su veta es rica y la cambiará.
It is whispered that the oldest family here has a secret door in their cellar that leads deeper, and that they have a key to it. || Se susurra que la familia más antigua de aquí tiene una puerta secreta en su sótano que lleva más abajo, y que tienen la llave. || The door is real and leads to the founders' storeroom, long since empty, but the family keeps it as a point of pride. A rival family has heard and is planning to break in. The keepers will accept help to guard the door. || La puerta existe y lleva al almacén de los fundadores, vacío desde hace mucho, pero la familia lo conserva por orgullo. Una familia rival se ha enterado y planea entrar a la fuerza. Los guardianes aceptarán ayuda para vigilar la puerta.

== age_ancient
The oldest house has a room with no door, and the family says it is for the first child to be born in each generation. || La casa más vieja tiene una habitación sin puerta, y la familia dice que es para el primer niño que nazca en cada generación. || The room is a sealed vault in which the founders put something to be passed on, and it is opened once a generation by the heir. The present heir does not want to open it because he fears what it holds. A stranger's counsel could change his mind. || La habitación es una cámara sellada donde los fundadores guardaron algo para transmitir, y la abre una vez por generación el heredero. El heredero actual no quiere abrirla porque teme lo que contiene. El consejo de un forastero podría hacerle cambiar de idea.
They say the oldest tree here was planted by the founders on a grave, and a person buried beneath it keeps the place safe. || Dicen que el árbol más viejo de aquí lo plantaron los fundadores sobre una tumba, y que una persona enterrada debajo mantiene el lugar a salvo. || The tree stands on a mass grave of a long-ago sickness, and the story of the guardian is a way for the founders to make later generations respect the ground. The tree is dying and a developer wants to cut it. The old story could be the best argument for saving it. || El árbol se alza sobre una fosa común de una peste de hace siglos, y la historia del guardián es un modo en que los fundadores lograron que las generaciones posteriores respetaran el terreno. El árbol se muere y un constructor quiere talarlo. La vieja historia podría ser el mejor argumento para salvarlo.
It is said that the oldest street still has the original paving, and that one stone is loose and hides something. || Se dice que la calle más vieja conserva el empedrado original, y que una piedra está suelta y esconde algo. || The stone hides a lead tube with a map of the water pipes laid by the founders, which no one now knows. Without the map, a leak will cost the place dearly. Whoever finds the tube can charge for the service, or give it freely and be honoured. || La piedra esconde un tubo de plomo con un plano de las cañerías de agua que tendieron los fundadores, hoy desconocido. Sin el plano, una fuga costará cara al lugar. Quien halle el tubo puede cobrar el servicio, o darlo gratis y ser honrado.
Old folk say the first settlers spoke a language that has never been written down, and that a few words survive in children's games. || Los viejos dicen que los primeros pobladores hablaban una lengua que nunca se puso por escrito, y que unas pocas palabras sobreviven en los juegos de los niños. || A scholar has been collecting the words and thinks they form a prayer or a charter. He is nearly right: they are the terms of a land agreement with a neighbour, in the old tongue. Whoever deciphers it might revive a dormant claim or end one. || Un erudito ha ido recogiendo las palabras y cree que forman una oración o una carta. Casi acierta: son las condiciones de un acuerdo de tierras con un vecino, en la lengua antigua. Quien lo descifre podría resucitar una reclamación dormida o cerrar una.
They say the great clock has not been right for a hundred years, and the oldest family winds it every night on purpose. || Dicen que el reloj público no marca bien la hora desde hace cien años, y que la familia más vieja le da cuerda cada noche a propósito. || The clock is wrong in a deliberate way: it is set to the hour of an old pledge, and the family has sworn to keep it so until a debt is paid. The debt is trivial now, but the family has forgotten how to be released. A document could free them. || El reloj marca mal a propósito: está ajustado a la hora de una antigua promesa, y la familia ha jurado mantenerlo así hasta que se pague una deuda. La deuda ya es trivial, pero la familia ha olvidado cómo liberarse. Un documento podría librarla.

== age_new
Newcomers keep arguing over where to put the first graveyard, and an old rumour says that whoever is buried first will watch over the rest. || Los recién llegados discuten sin cesar dónde poner el primer camposanto, y un viejo rumor dice que quien sea enterrado primero velará por los demás. || Nobody wants to be first, and the matter is stuck. An old man who is dying has offered himself, secretly, in return for a promise that his debts will be paid by the community. The offer is honest. His family is quite unaware. || Nadie quiere ser el primero, y el asunto está atascado. Un anciano moribundo se ha ofrecido en secreto, a cambio de la promesa de que la comunidad pagará sus deudas. La oferta es sincera. Su familia lo ignora por completo.
They say the founders have never told the others where the money came from, and that three of them are quietly planning to leave. || Dicen que los fundadores nunca han dicho a los demás de dónde salió el dinero, y que tres de ellos planean marcharse en silencio. || The money came from a loan against the yield of a distant estate, and the debt is now due. The founders are hiding the loss and hoping for a miracle. A clever steward or banker might help restructure the debt, and would be given a share. || El dinero salió de un préstamo contra la producción de una hacienda lejana, y la deuda vence ya. Los fundadores ocultan la pérdida y esperan un milagro. Un administrador o un banquero hábil podría ayudar a reestructurar la deuda, y se le daría una parte.
Folk say that the name chosen for the place was borrowed from a famous place far away, and the real place has begun to send letters of complaint. || La gente dice que el nombre elegido para el lugar se tomó prestado de un famoso lugar lejano, y el lugar auténtico ha empezado a enviar cartas de queja. || The complaints are a joke from a merchant who finds the idea charming, but his letters have been taken seriously by a clerk who thinks he has found a crime. The clerk is eager to be noticed. A friendly reply from the merchant would end the matter. || Las quejas son una broma de un mercader que encuentra la idea encantadora, pero un escribiente que cree haber descubierto un delito ha tomado en serio sus cartas. El escribiente quiere hacerse notar. Una respuesta amistosa del mercader pondría fin al asunto.
They say a mason who came with the first settlers carved his name inside every chimney, and that it brings luck if it is found. || Dicen que un cantero que llegó con los primeros pobladores talló su nombre dentro de cada chimenea, y que da suerte hallarlo. || The mason is a man who was wronged and wanted a record that he existed. He is alive, old and bitter, and lives in a poor corner. The inscriptions have become a tourist attraction, and nobody has thought to thank him. A gesture would mean much. || El cantero es un hombre al que hicieron un agravio y que quería dejar constancia de su existencia. Vive, es viejo y está amargado, y mora en un rincón pobre. Las inscripciones se han convertido en atractivo para curiosos, y a nadie se le ha ocurrido darle las gracias. Un gesto significaría mucho.
Some of the first inhabitants swear that a stranger was there before them, sleeping in the lee of a boulder, and that he left before dawn without a word. || Algunos de los primeros habitantes juran que un forastero estaba allí antes que ellos, durmiendo al abrigo de un peñasco, y que se fue antes del alba sin una palabra. || The stranger was a surveyor who selected the site for a distant lord and wanted it kept secret to buy the land cheaply. He is the true founder and has claims. He will return in a few years to demand rent. The settlers can prepare a case. || El forastero era un agrimensor que eligió el emplazamiento para un señor lejano y quería mantenerlo en secreto para comprar la tierra barata. Es el verdadero fundador y tiene derechos. Volverá dentro de unos años a exigir renta. Los pobladores pueden preparar su defensa.

== spec_agriculture
Farmers say the scarecrow in the east field has been turned to face the road, and that nobody remembers doing it. || Los labradores dicen que el espantapájaros del campo este ha sido vuelto hacia el camino, y que nadie recuerda haberlo hecho. || A runaway boy hid in the straw and was tidied into a pose by a kind widow who feeds him. The scarecrow now shelters a boy, not a crop. The boy's pursuers are on the road, and the widow does not know it. || Un chico fugado se escondió en la paja y una viuda bondadosa lo colocó en una postura, y le da de comer. El espantapájaros guarda ahora a un chico y no a una cosecha. Los perseguidores del chico están en el camino, y la viuda no lo sabe.
They say a single farmer has had three harvests this year, and the others have started to watch him from the hedges. || Dicen que un solo labrador ha tenido tres cosechas este año, y los demás han empezado a observarlo desde los setos. || He grows a fast variety of grain brought by a travelling seed-seller, and he is hiding it for fear that it will be taken from him. The seed has a flaw: it exhausts the soil in three seasons. He will not hear it, and the neighbours will want the seed anyway. || Cultiva una variedad de grano de crecimiento rápido que le trajo un vendedor ambulante de semillas, y la oculta por miedo a que se la quiten. La semilla tiene un defecto: agota el suelo en tres estaciones. No quiere escucharlo, y los vecinos querrán la semilla de todos modos.
Field-workers say a stone in the middle of the best plot cannot be moved, and that the plough has broken on it twice. || Los jornaleros dicen que una piedra en medio de la mejor parcela no se puede mover, y que el arado se ha roto en ella dos veces. || It is the top of a buried statue of the founders' time, and the owner of the plot has been quietly digging round it at night to sell. The statue is worth a lot, and a collector has been notified. A word to the elders could protect a treasure of the place. || Es la cima de una estatua enterrada de los tiempos de los fundadores, y el dueño de la parcela ha estado cavando a su alrededor de noche para venderla. La estatua vale mucho, y se ha avisado a un coleccionista. Una palabra a los ancianos podría proteger un tesoro del lugar.
The old women say that this year's wheat is whispering, and that the sound is the grain saying how many will not eat. || Las viejas dicen que el trigo de este año susurra, y que ese sonido es el grano diciendo cuántos no comerán. || It is only the wind among a new variety of beardless ears. But the old women are right in a different way: a blight has appeared in a distant county and will reach here by autumn, and a carter has brought the first word of it. Early action could save part of the crop. || Es solo el viento entre una variedad nueva de espigas sin aristas. Pero las viejas tienen razón de otro modo: ha aparecido una plaga en un condado lejano y llegará aquí en otoño, y un carretero ha traído la primera noticia. Actuar pronto podría salvar parte de la cosecha.
A farmer's bull has broken out of its pen four times and each time returned by itself, and the farmer is worried about what it is being fed. || El toro de un labrador se ha escapado del corral cuatro veces y cada vez ha vuelto solo, y el labrador está preocupado por lo que le dan de comer. || A neighbour's daughter feeds it sweet apples, because she is in love with the farmer's son and hopes to see him. The courtship is innocent, and the families are old enemies. The bull is the unwitting messenger. || La hija de un vecino le da manzanas dulces, porque está enamorada del hijo del labrador y espera verlo. El noviazgo es inocente, y las familias son viejas enemigas. El toro es el mensajero involuntario.

== spec_livestock
The herders say a ewe gave birth to a lamb with a silver fleece, and that the next lamb of that line will fetch a fortune. || Los pastores dicen que una oveja parió un cordero de vellón plateado, y que el próximo cordero de esa línea valdrá una fortuna. || The silver is a trick of the light on an unusual coat, but the line is fine, and a breeder from afar has offered a large sum. The owner is a quiet woman who is torn between selling and keeping her flock distinct. Her brother wants the money. || El plateado es un juego de luz sobre un pelaje inusual, pero la línea es buena, y un criador de lejos ha ofrecido una suma grande. La dueña es una mujer callada, dividida entre vender y mantener distinto su rebaño. Su hermano quiere el dinero.
They say a dog has been keeping a wolf company on the high pasture, and that the two sit together at dusk. || Dicen que un perro hace compañía a un lobo en el pasto alto, y que los dos se sientan juntos al anochecer. || The dog is a lost sheepdog who has found an injured wolf and tends it, and the herders have not shot either out of curiosity. The wolf will recover and return to the pack. If the herders are wise, they can use the bond to keep the pack away from their flocks. || El perro es un pastor extraviado que ha hallado un lobo herido y lo cuida, y los pastores no han disparado a ninguno por curiosidad. El lobo se recuperará y volverá a la manada. Si los pastores son sensatos, podrán usar el vínculo para mantener a la manada lejos de sus rebaños.
A cattle-market is said to have been cancelled because every animal brought to it stopped eating, and the drovers cannot say why. || Se dice que se ha cancelado una feria de ganado porque todos los animales llevados dejaron de comer, y los vaqueros no saben por qué. || A poisonous weed has crept into the road verges, and the animals eat it in small amounts that accumulate. A herb-wife knows the plant. Burning it in autumn would end the problem. She is old and not much listened to. || Una mala hierba venenosa se ha extendido por los bordes del camino, y los animales la comen en pequeñas cantidades que se acumulan. Una herbolaria conoce la planta. Quemarla en otoño acabaría con el problema. Es vieja y casi nadie la escucha.
A shepherd claims his flock walks in a circle each night around the same spot and that he found a coin there. || Un pastor afirma que su rebaño camina en círculo cada noche alrededor del mismo punto y que halló una moneda allí. || The coin is the first of a hoard buried by a deserter, and the sheep are drawn by the salt in the buried leather. The shepherd has said nothing to anyone and has been digging in secret. His employer is growing suspicious and has begun to watch him. || La moneda es la primera de un tesoro enterrado por un desertor, y las ovejas se sienten atraídas por la sal del cuero enterrado. El pastor no ha dicho nada a nadie y ha estado cavando en secreto. Su patrón empieza a sospechar y ha comenzado a vigilarlo.
They say the herd-leader, an old cow, led the cattle away from a ravine an hour before a landslide, and the herders have started to follow her. || Dicen que la vaca guía, una vieja res, sacó al ganado de una barranca una hora antes de un desprendimiento, y los pastores han empezado a seguirla. || It was luck, but the herders are now treating the cow as an oracle, and a conman has noticed and is selling "her blessing" to the credulous. The cow is old and will die soon, and the herders will be lost. A level-headed person could restore sense. || Fue suerte, pero los pastores tratan ahora a la vaca como un oráculo, y un embaucador se ha dado cuenta y vende «su bendición» a los crédulos. La vaca es vieja y morirá pronto, y los pastores quedarán perdidos. Una persona sensata podría restaurar el sentido común.

== spec_mining
The miners say a seam of bright ore that was thought exhausted has begun to show again, and the overseer has forbidden anyone to speak of it. || Los mineros dicen que una veta de mineral brillante que se creía agotada ha vuelto a mostrarse, y el capataz ha prohibido hablar de ello. || The seam is rich and the overseer plans to claim it for himself through a loophole in the lease. The miners suspect and are quietly organising. A person who knows mining law could back them, and the overseer's plan would fail. || La veta es rica y el capataz planea reclamarla para sí por un resquicio del arrendamiento. Los mineros sospechan y se organizan en silencio. Alguien que conozca la ley minera podría respaldarlos, y el plan del capataz fracasaría.
They say a child lost in the galleries came out three days later, calm and well fed, and claims a woman gave her bread. || Dicen que una niña perdida en las galerías salió tres días después, serena y bien alimentada, y asegura que una mujer le dio pan. || A hermit prospector lives in a disused level and has done so for years, afraid of the overseer. She fed the girl and guided her out. She is a trained surveyor whose claim was jumped, and she has the plans of the lower galleries. She would help if protected. || Una buscadora ermitaña vive en un nivel abandonado desde hace años, por miedo al capataz. Alimentó a la niña y la guió hasta la salida. Es una agrimensora cuya concesión le arrebataron, y tiene los planos de las galerías bajas. Ayudaría si se la protege.
Miners report hearing singing from the old working that was sealed after the collapse. || Los mineros cuentan que oyen cantos desde la vieja galería que se selló tras el derrumbe. || The singers are survivors who dug themselves into a pocket and have kept alive on a seep of water. They are weak and few. The collapse was blamed on an act of nature, but the cause was a shortcut taken by a contractor who now holds a high position. Their rescue will expose him. || Quienes cantan son supervivientes que se abrieron paso hasta una bolsa y se han mantenido vivos con un hilo de agua. Son pocos y están débiles. Se culpó del derrumbe a un accidente natural, pero la causa fue un atajo de un contratista que ahora ocupa un cargo alto. Su rescate lo delatará.
It is said the cart that carries ore away each week returns heavier than it left. || Se dice que el carro que se lleva el mineral cada semana vuelve más pesado de lo que salió. || The cart brings back sealed crates of tools and powder that are not on any manifest, and the carter is smuggling them for a group planning a strike. The group is peaceful and wants only better pay, but the crates make them look dangerous. A word of reassurance to the overseer might avoid a clash. || El carro trae de vuelta cajas lacradas de herramientas y pólvora que no figuran en ningún registro, y el carretero las pasa de contrabando para un grupo que prepara una huelga. El grupo es pacífico y solo quiere mejor paga, pero las cajas lo hacen parecer peligroso. Una palabra tranquilizadora al capataz podría evitar un choque.
They say the deepest shaft has begun to give back echoes that arrive before the sound that caused them. || Dicen que el pozo más hondo ha empezado a devolver ecos que llegan antes del sonido que los causó. || A new gallery has broken through into a vast chamber, and the echoes are the chamber answering. It is a natural cave of great beauty, possibly with crystals worth a fortune. The overseer wants it sealed, fearing the mine will be closed for safety. || Una nueva galería ha dado con una cámara enorme, y los ecos son la cámara que responde. Es una caverna natural de gran belleza, quizá con cristales que valen una fortuna. El capataz quiere sellarla por temor a que cierren la mina por seguridad.

== spec_forestry
The loggers say a tree they felled last week was found standing again this morning, with the stump fresh and the axe marks still on it. || Los leñadores dicen que un árbol que talaron la semana pasada apareció en pie esta mañana, con el tocón fresco y las marcas del hacha aún en él. || A rival crew has rolled the trunk upright on fresh logs to make the loggers look foolish and to discourage the season's work. It is a prank with a purpose: the rival has been underbid by the loggers' guild. The prank is only the start of a campaign. || Una cuadrilla rival ha puesto el tronco de pie sobre troncos nuevos para dejar en ridículo a los leñadores y desanimar el trabajo de la temporada. Es una broma con propósito: el gremio de leñadores ha ofrecido un precio inferior al del rival. La broma es solo el principio de una campaña.
They say an owl has taken to sitting on the foreman's shoulder, and that it answers him when he asks it a question. || Dicen que un búho se ha acostumbrado a posarse en el hombro del capataz, y que le responde cuando le hace una pregunta. || The owl is tame, and the foreman trained it as a lonely man will, and he reads meaning into its hoots. But he is also using the owl as a cover story to make the crew believe he has insight, and he has begun to give orders that make no sense. His judgement is failing. || El búho está domesticado, y el capataz lo adiestró como lo haría un hombre solitario, y lee significados en sus ululatos. Pero también lo usa como excusa para que la cuadrilla crea que tiene intuición, y ha empezado a dar órdenes sin sentido. Su juicio flaquea.
Sawyers say the best planks come from one particular grove, and that whoever cuts there never works again. || Los aserradores dicen que los mejores tablones salen de cierto soto, y que quien corta allí no vuelve a trabajar. || The grove is private land of a family that dislikes loggers, and it blacklists anyone who trespasses. The tale of the curse protects the grove. The timber is genuinely superb, and a buyer would pay well. A negotiated licence could satisfy both. || El soto es terreno privado de una familia que no quiere leñadores, y pone en la lista negra a quien entre sin permiso. El cuento de la maldición protege el soto. La madera es realmente excelente, y un comprador pagaría bien. Una licencia negociada podría satisfacer a ambas partes.
A bundle of marked sticks was found on the forest road, and foresters say it is a message nobody has been able to read. || Se halló un haz de palos marcados en el camino del bosque, y los guardabosques dicen que es un mensaje que nadie ha sabido leer. || It is a tally-stick contract: a record of an agreement between two parties, split so each has half. One half was lost by a charcoal-burner who is now unable to prove he is owed a debt. The other half is in the hands of a man who has not come forward. || Es un contrato de varas muescadas: un registro de un acuerdo entre dos partes, partido para que cada una tenga una mitad. Una mitad la perdió un carbonero que ahora no puede probar que se le debe una deuda. La otra mitad está en manos de un hombre que no se ha presentado.
They say the forest has been quieter than usual this season, and the old hands say the deer have gone elsewhere. || Dicen que el bosque está más silencioso de lo normal esta temporada, y los veteranos dicen que los ciervos se han ido a otra parte. || A large predator has moved in, a bear or a great cat, and the deer fled it. It has taken two goats already. A hunter's party is forming, but the loggers would rather scare it off than kill it, and an older hand knows how. || Se ha instalado un gran depredador, un oso o un gran felino, y los ciervos han huido de él. Ya se ha llevado dos cabras. Se forma una partida de caza, pero los leñadores preferirían ahuyentarlo que matarlo, y un veterano sabe cómo.

== spec_fishing
Fishers say they have been catching fish with strange marks on their scales, a pattern of three dots, and the fishmonger has begun to buy them at double price. || Los pescadores dicen que pescan peces con marcas extrañas en las escamas, un dibujo de tres puntos, y el pescadero ha empezado a comprarlos al doble. || The fish escaped from a stocked pond belonging to a lord who marked them, and the fishmonger plans to sell them back to him at a profit. The lord is angry. The fishers have a right to what they catch, but the pond's owner has the better lawyers. || Los peces se escaparon de un estanque cultivado de un señor que los marcó, y el pescadero planea revendérselos con beneficio. El señor está furioso. Los pescadores tienen derecho a lo que capturan, pero el dueño del estanque tiene mejores abogados.
They say the best fishing is at a certain hour of the night, and that a net lowered at that hour comes up with something that is not a fish. || Dicen que la mejor pesca es a cierta hora de la noche, y que una red echada a esa hora sube con algo que no es un pez. || A smuggler lowers sealed barrels to the bottom to be picked up by his partner, and the fishers' nets sometimes catch them. The barrels hold a harmless but taxed spirit. The fishers have kept some and are sharing it in secret. || Un contrabandista baja barriles lacrados al fondo para que los recoja su socio, y las redes de los pescadores a veces los atrapan. Los barriles contienen un licor inofensivo pero gravado. Los pescadores se han quedado con algunos y lo comparten en secreto.
The fishers say a very old fish, longer than a man, has been seen circling their nets every dawn, and no one has dared to harm it. || Los pescadores dicen que un pez muy viejo, más largo que un hombre, ronda sus redes cada alba, y nadie se ha atrevido a hacerle daño. || The creature is a giant sturgeon that has lived for a century, and an old fisher has been feeding it. The fish is worth a fortune to a certain collector, and the fisher is tempted. If the fish is taken, the old man's heart will break. || La criatura es un esturión gigante que ha vivido un siglo, y un viejo pescador lo ha estado alimentando. El pez vale una fortuna para cierto coleccionista, y el pescador está tentado. Si se llevan al pez, al viejo se le romperá el corazón.
They say a woman who sells smoked fish has begun to put a tiny slip of paper in each parcel, and that every slip carries a different name. || Dicen que una mujer que vende pescado ahumado ha empezado a meter un papelito en cada paquete, y que cada papel lleva un nombre distinto. || The names are of people who owe her a debt of kindness, and she is quietly calling in favours without asking. She is shrewd and warm, and she means to collect help to expand her business. Some recipients are puzzled and others delighted. || Los nombres son de personas que le deben un favor, y ella cobra deudas de gratitud sin pedir nada. Es astuta y cálida, y pretende reunir ayuda para ampliar su negocio. Algunos destinatarios están perplejos y otros encantados.
It is said that someone has been cutting the nets at night, and that the cuts are too neat to be an animal's. || Se dice que alguien corta las redes de noche, y que los cortes son demasiado limpios para ser de un animal. || The cutter is a boy who wants to be paid for mending them, and has been doing it for pocket money. He does not realise the harm. A word to his father, who is a fisher himself, would end it. The boy could be taught to mend honestly. || El que corta es un chico que quiere cobrar por repararlas, y lo ha hecho para ganar algo de dinero. No se da cuenta del daño. Una palabra a su padre, que es pescador, lo detendría. Se podría enseñar al chico a remendar con honradez.

== spec_crafting
The crafters say a particular design has begun to appear in all their work, a spiral with a notch, though none of them have ever drawn it. || Los artesanos dicen que un diseño concreto ha empezado a aparecer en todos sus trabajos, una espiral con una muesca, aunque ninguno la ha dibujado nunca. || A sly apprentice has been marking each piece with a stamp in the dark, to be able to identify forgeries and to lay a claim to the place's reputation. The mark is a joke but also a trap: the apprentice is gathering evidence of a dealer who passes off imitations. || Un aprendiz astuto ha marcado cada pieza con un sello en la oscuridad, para poder identificar falsificaciones y reclamar la reputación del lugar. La marca es una broma y también una trampa: el aprendiz reúne pruebas contra un tratante que hace pasar imitaciones por originales.
They say a visiting master has offered to teach a secret technique to anyone who can pass a test, and that three have failed already. || Dicen que un maestro visitante ha ofrecido enseñar una técnica secreta a quien supere una prueba, y que tres han fracasado ya. || The test is a trick: the master wants to see who will cheat, and the secret is that there is no secret. He is a moralist and a mischief-maker, and he will give a fine lesson to anyone who sees through him. The three who failed are angry. || La prueba es una trampa: el maestro quiere ver quién hace trampas, y el secreto es que no hay ningún secreto. Es un moralista y un travieso, y dará una buena lección a quien lo descubra. Los tres que fracasaron están enfadados.
It is said that the best potter in the place has not fired a pot in a month, and that he sits in front of his kiln each evening and talks to it. || Se dice que el mejor alfarero del lugar no ha cocido una pieza en un mes, y que cada tarde se sienta ante su horno y le habla. || The potter has lost his sense of taste and smell after an illness, and cannot judge his glazes. He is ashamed and is afraid to admit it. A trusted assistant who can judge for him would restore his confidence. He will pay for such help. || El alfarero ha perdido el gusto y el olfato tras una enfermedad, y no puede juzgar sus esmaltes. Está avergonzado y teme admitirlo. Un ayudante de confianza que pueda juzgar por él le devolvería la seguridad. Pagará por esa ayuda.
Folk say a travelling buyer has been offering triple price for one particular piece in each workshop and refusing to say why. || La gente dice que un comprador ambulante ofrece el triple por una pieza concreta de cada taller y se niega a decir por qué. || The pieces share a secret: each hides a tiny compartment, a convention of an old guild whose members used them to carry messages. The buyer is rebuilding the network. His plan is harmless but unwise, and a rival has noticed. || Las piezas comparten un secreto: cada una oculta un diminuto compartimento, una costumbre de un viejo gremio cuyos miembros las usaban para llevar mensajes. El comprador reconstruye la red. Su plan es inofensivo pero imprudente, y un rival se ha fijado.
They say the guild's seal has been used on a contract the guild never made, and that the guild-master has taken to his bed. || Dicen que el sello del gremio se ha usado en un contrato que el gremio nunca hizo, y que el maestro del gremio ha caído en cama. || The seal was used by his own son, who borrowed it to make an order for a friend and forgot to say. The contract is harmless but irregular, and a rival guild-member is making it a scandal. The guild-master is in poor health and would be spared the shame by a quiet correction. || Usó el sello su propio hijo, que lo tomó prestado para hacer un pedido a un amigo y olvidó decirlo. El contrato es inofensivo pero irregular, y un miembro rival del gremio lo convierte en escándalo. El maestro del gremio está mal de salud y se le ahorraría la vergüenza con una corrección discreta.

== spec_trade
They say a trader has been seen buying a single barrel of every kind of goods that comes through, and storing them in a locked warehouse. || Dicen que un comerciante compra un solo barril de cada tipo de mercancía que pasa y lo guarda en un almacén cerrado. || He is assembling a sample set to prove to a distant court that the place deals fairly in all goods, in support of a charter request. The collection is thorough and expensive. A rival has noticed and fears the charter would harm his own business. || Reúne una colección de muestras para probar ante una corte lejana que el lugar comercia con justicia en todo tipo de bienes, en apoyo de una solicitud de privilegios. La colección es completa y cara. Un rival se ha dado cuenta y teme que el privilegio perjudique su propio negocio.
It is said that a famous trader has gone bankrupt overnight and that the news has not yet been told. || Se dice que un famoso comerciante se ha arruinado de la noche a la mañana y que la noticia aún no se ha dado. || His collapse is real and has been kept quiet by a creditor who wants to collect before others learn. The trader is hiding in his own warehouse, afraid of the crowd. Anyone who acts first on the news could profit, or could be accused of causing the panic. || Su hundimiento es real y lo ha mantenido en silencio un acreedor que quiere cobrar antes de que otros se enteren. El comerciante se esconde en su propio almacén, temeroso de la multitud. Quien actúe primero sobre la noticia podría sacar provecho, o ser acusado de provocar el pánico.
A caravan arrived with a sealed wagon that nobody will open, and the drovers refuse to say what it carries. || Llegó una caravana con un carro lacrado que nadie quiere abrir, y los carreteros se niegan a decir qué lleva. || The wagon holds live bees in hives, ordered by a lord for his gardens, and the drovers fear that the lid will be lifted and the bees escape. They are tired and cross. A helpful stranger who knows bees could save the cargo and earn a tip. || El carro lleva abejas vivas en colmenas, encargadas por un señor para sus jardines, y los carreteros temen que alguien levante la tapa y las abejas escapen. Están cansados y malhumorados. Un forastero servicial que entienda de abejas podría salvar la carga y ganar una propina.
They say a local merchant has been selling goods at a loss for a month, and that his rivals are delighted. || Dicen que un mercader local vende a pérdida desde hace un mes, y que sus rivales están encantados. || He is clearing his stock before a dock-side warehouse collapses under its own weight, and he does not want to be blamed. He knows the beams are rotten. He has not told anyone because the building belongs to a powerful man. A warning to the right person would save lives. || Liquida sus existencias antes de que se derrumbe por su propio peso un almacén del muelle, y no quiere que le echen la culpa. Sabe que las vigas están podridas. No se lo ha dicho a nadie porque el edificio pertenece a un hombre poderoso. Un aviso a la persona adecuada salvaría vidas.
A trader's scales were found to be right, and the place wonders what he was hiding. || Se descubrió que las balanzas de un comerciante eran exactas, y el lugar se pregunta qué ocultaba. || He was hiding nothing; he is simply honest, and it has made him many enemies among the less honest. A newcomer who recognised his reputation has offered him a partnership. The honest trader is suspicious of anyone who praises him. || No ocultaba nada; es simplemente honrado, y eso le ha ganado muchos enemigos entre los menos honrados. Un recién llegado que conocía su reputación le ha ofrecido una sociedad. El comerciante honrado desconfía de quien lo elogia.

== spec_military
Recruits say a drill-master has taken to talking to his sword at night, and the sword is not answering. || Los reclutas dicen que un instructor ha tomado la costumbre de hablar con su espada de noche, y la espada no responde. || The drill-master is grieving a dead brother whose sword he carries, and he speaks to it as a way of coping. The grief is real and his work has suffered. A friend who sits with him and shares a drink could bring him out of it. || El instructor llora a un hermano muerto cuya espada lleva, y le habla como modo de sobrellevarlo. El dolor es real y su trabajo se resiente. Un amigo que se siente con él y comparta una copa podría sacarlo de ello.
They say the recruits are being sent to a lonely hill each dawn, and those who come back will not say what they were asked to do. || Dicen que los reclutas son enviados cada alba a una colina solitaria, y los que vuelven no quieren decir lo que les mandaron hacer. || The recruits are asked to dig a trench and fill it in again, a hazing ritual with a point: to teach obedience without questions. It is cruel but not dangerous. A new officer wants it stopped, and the old drill-masters are resisting. || A los reclutas les mandan cavar una zanja y rellenarla de nuevo, un ritual de novatada con un fin: enseñar obediencia sin preguntas. Es cruel pero no peligroso. Un oficial nuevo quiere que cese, y los viejos instructores se resisten.
A veteran says the drill-ground has been laid out wrongly, and that it will cost lives in a real battle. || Un veterano dice que el patio de instrucción está mal trazado, y que costará vidas en una batalla de verdad. || The veteran is right about the layout, which hides a slope the troops cannot see. But he is also bitter, because he was passed over for promotion, and his criticism has been dismissed as spite. A neutral officer who tested the ground could settle the matter. || El veterano tiene razón sobre el trazado, que oculta una pendiente que la tropa no ve. Pero también está amargado, porque lo pasaron por alto en un ascenso, y su crítica se ha descartado como rencor. Un oficial imparcial que probara el terreno podría zanjar el asunto.
It is said that a famous general is visiting in secret, and that the troops have been told to look their best without being told why. || Se dice que un famoso general visita el lugar en secreto, y que a la tropa se le ha mandado que luzca lo mejor posible sin decirle por qué. || The general is not coming; the order is a trick by a captain to see who bothers to look smart without being watched. The test is mean-spirited, and the men who failed have been quietly marked. It would be fairer to tell them. || El general no viene; la orden es una trampa de un capitán para ver quién se esmera sin que lo vigilen. La prueba es mezquina, y a los hombres que fallaron los han marcado en silencio. Sería más justo decírselo.
They say the armoury has been counted three times this month, and each time the number is different. || Dicen que se ha contado el arsenal tres veces este mes, y cada vez el número es distinto. || The count is correct each time; the difference is that a quartermaster is lending weapons to a private band and getting them back after some days. The band does a service the officers will not acknowledge. The quartermaster is making a small fortune. || El recuento es correcto cada vez; la diferencia es que un intendente presta armas a una banda privada y las recupera pasados unos días. La banda presta un servicio que los oficiales no reconocerán. El intendente está haciendo una pequeña fortuna.

== spec_religious
Pilgrims say a bowl of water in the great hall has begun to show faces in its surface, and that all the faces are of the living. || Los peregrinos dicen que un cuenco de agua en el gran salón ha empezado a mostrar rostros en su superficie, y que todos son de vivos. || The bowl is polished metal and shows only a distortion of those who look in it, but a young custodian has begun to interpret the shapes for coin. He is not malicious but impressionable. A senior figure should stop the practice before it becomes a scandal. || El cuenco es de metal pulido y solo muestra una deformación de quienes se asoman, pero un joven custodio ha empezado a interpretar las formas por dinero. No es malicioso sino impresionable. Una figura superior debería detener la práctica antes de que se haga escándalo.
They say the oldest prayer-book has gained a page, and that nobody remembers writing it. || Dicen que el libro de oraciones más antiguo ha ganado una página, y que nadie recuerda haberla escrito. || A scribe added the page as a forgery to legitimise a changed ritual, and has been careful. The deception is minor but would cause a schism if revealed. The scribe is conscience-stricken and would confess to a trustworthy person. || Un escriba añadió la página como falsificación para legitimar un ritual cambiado, y ha sido cuidadoso. El engaño es menor pero provocaría un cisma si se descubriera. El escriba tiene remordimientos y lo confesaría a una persona de confianza.
It is said that the head of the order has refused to bless the autumn festival, and that nobody has dared ask why. || Se dice que la cabeza de la orden se ha negado a bendecir la fiesta de otoño, y que nadie se ha atrevido a preguntar por qué. || The head has discovered that the festival's patron, a wealthy merchant, made his fortune by cheating the poor. Blessing the event would honour him. The refusal is a matter of conscience, and the head hopes someone will bring a case against the merchant. || La cabeza ha descubierto que el patrón de la fiesta, un rico mercader, hizo fortuna engañando a los pobres. Bendecir el acto sería honrarlo. La negativa es de conciencia, y la cabeza espera que alguien presente un caso contra el mercader.
Visitors say there is a room where the candles never need replacing, and a monk sits there night and day. || Los visitantes dicen que hay una sala donde las velas no necesitan reponerse, y que un monje se sienta allí día y noche. || The monk replaces the candles in secret as a form of penance, and nobody has noticed because he works by night. He is guilty of a long-ago wrong and wants to atone. He would welcome a conversation but fears judgement. || El monje repone las velas en secreto como penitencia, y nadie lo ha notado porque trabaja de noche. Es culpable de un agravio de hace mucho y quiere expiarlo. Agradecería una conversación pero teme el juicio.
They say the order has begun to take in orphans, and that the numbers have doubled since the last cold winter. || Dicen que la orden ha empezado a acoger huérfanos, y que su número se ha duplicado desde el último invierno frío. || Most are genuine orphans, but a few are children placed by relatives who cannot afford them, and the order has begun to train them for service. A relative has come to take back a boy who has improved, and the order is reluctant. A fair hearing is needed. || La mayoría son huérfanos de verdad, pero unos pocos son niños entregados por parientes que no pueden mantenerlos, y la orden ha empezado a formarlos para el servicio. Un pariente ha venido a recuperar a un chico que ha mejorado, y la orden se resiste. Hace falta una audiencia justa.

== adv_conflict
Two sets of neighbours have each begun to stack firewood against the shared fence, and each says it is only for winter. || Dos grupos de vecinos han empezado a apilar leña contra la cerca común, y cada uno dice que es solo para el invierno. || The wood is meant as a barricade, and each side believes the other will attack at the next market day. A rumour from a third party, a gossip who enjoys the excitement, has fanned the fear. A single honest talk between the two eldest could end it. || La leña está pensada como barricada, y cada bando cree que el otro atacará en el próximo día de mercado. Un rumor de un tercero, un chismoso que disfruta con la emoción, ha avivado el miedo. Una sola charla franca entre los dos más viejos podría acabar con ello.
They say the quarrel began over a dog and has now outlasted the dog, its owner and its owner's brother. || Dicen que la disputa empezó por un perro y ya ha sobrevivido al perro, a su dueño y al hermano de su dueño. || The dog was only the pretext: the real cause is an old land dispute that both sides have forgotten. The documents are in a cellar and show a compromise that neither side would dislike. Whoever finds them can end the feud. || El perro fue solo un pretexto: la verdadera causa es una vieja disputa de tierras que ambos bandos han olvidado. Los documentos están en un sótano y muestran un compromiso que a ninguno de los dos disgustaría. Quien los halle puede acabar con la enemistad.
A fight at the well last week ended with a broken jug and a promise of revenge, and the children of both sides have been seen playing together on the quiet. || Una pelea junto al pozo la semana pasada acabó con una jarra rota y una promesa de venganza, y a los niños de ambos bandos los han visto jugar juntos a escondidas. || The children are the best hope: a pair of them are inseparable and are planning to run away together to escape the feud. If they are caught, the parents will punish them. If they are encouraged, the feud may break from within. || Los niños son la mejor esperanza: un par de ellos son inseparables y planean huir juntos para escapar de la enemistad. Si los cogen, los padres los castigarán. Si se les anima, la disputa podría quebrarse desde dentro.

== adv_famine
The village granary has been closed for a month, and the keeper insists it is empty, though people have seen him carrying sacks. || El granero del pueblo lleva un mes cerrado, y el encargado insiste en que está vacío, aunque lo han visto cargar sacos. || The sacks are of grain he is selling in secret to a dealer in the next valley, at a high price. He believes the famine is nearly over and wants to profit. A group of women has begun to follow him at night. He is cunning and will not be easily caught. || Los sacos son de grano que vende en secreto a un tratante del valle vecino, a buen precio. Cree que la hambruna casi ha acabado y quiere sacar provecho. Un grupo de mujeres ha empezado a seguirlo de noche. Es astuto y no será fácil atraparlo.
They say a wagon of grain was seen on the road a week ago, going the other way. || Dicen que hace una semana vieron en el camino un carro de grano que iba en dirección contraria. || A kinswoman of the village sent the grain as a gift, but the wagon was stopped by a noble who claimed it for a levy. She does not know it never arrived. A letter explaining what happened would be a welcome piece of news and might lead to compensation. || Una pariente del pueblo mandó el grano como regalo, pero un noble detuvo el carro y lo reclamó como gravamen. Ella no sabe que nunca llegó. Una carta que explicara lo ocurrido sería una buena noticia y podría llevar a una compensación.
People say the oldest woman has stopped eating, saying that she has had her share, and that the young ones are quarrelling over what to do. || La gente dice que la mujer más anciana ha dejado de comer, alegando que ya tuvo su parte, y que los jóvenes discuten sobre qué hacer. || The old woman is hiding food under her bed and giving it to a sick grandson in secret, because she believes the family would not allow it. She is strong-willed and exhausted. If somebody finds the food and distributes it fairly, the family may be relieved. || La anciana esconde comida bajo la cama y se la da en secreto a un nieto enfermo, porque cree que la familia no lo permitiría. Es de carácter fuerte y está agotada. Si alguien encuentra la comida y la reparte con justicia, la familia podría sentirse aliviada.

== adv_incursion
Villagers say the raiders left a mark on a doorpost, a small black hand, and now other doors bear the same mark. || Los aldeanos dicen que los saqueadores dejaron una marca en un marco, una pequeña mano negra, y ahora otras puertas llevan la misma señal. || The marks are copies made by neighbours who hope to be spared by the raiders, in the belief that the sign grants protection. The raiders did mark one door, as a signal for the next raid, and that family is in danger. They do not know. || Las marcas son copias hechas por vecinos que esperan que los saqueadores los respeten, creyendo que la señal da protección. Los saqueadores sí marcaron una puerta, como señal para el próximo ataque, y esa familia corre peligro. Ellos no lo saben.
They say a raider was left behind, wounded, and that a family has hidden him in the loft. || Dicen que un saqueador quedó atrás, herido, y que una familia lo ha escondido en el desván. || The wounded man is a boy of sixteen who was forced to join a raiding band, and he is terrified. The family is sheltering him out of compassion, though the neighbours would not forgive it. His band will return for him. He may know where they camp. || El herido es un muchacho de dieciséis años al que obligaron a unirse a una banda de saqueadores, y está aterrado. La familia lo acoge por compasión, aunque los vecinos no lo perdonarían. Su banda volverá a por él. Quizá sepa dónde acampan.
The villagers claim the raiders only come on moonless nights, and have taken to lighting bonfires on the hills to ward them off. || Los aldeanos aseguran que los saqueadores solo vienen en noches sin luna, y han empezado a encender hogueras en las colinas para ahuyentarlos. || The raiders do not care about the moon, but the bonfires have a use: they show the raiders where the village has strength and where it does not. A clever watcher on the hills could turn the fires into a trap. || A los saqueadores no les importa la luna, pero las hogueras tienen un uso: les muestran dónde tiene fuerza el pueblo y dónde no. Un vigía astuto en las colinas podría convertir las hogueras en una trampa.

== adv_plague
The physicians who came have left, and the village says nobody has seen what they did with the bundles they carried. || Los médicos que vinieron se han ido, y el pueblo dice que nadie ha visto qué hicieron con los fardos que llevaban. || The bundles were burned in a pit outside the village, in the belief that fire would purge the sickness, and the pit is still smoking. The physicians left because the pit was dangerous. The smoke is harmful and should not be breathed. A word to the village would help. || Los fardos se quemaron en un hoyo fuera del pueblo, en la creencia de que el fuego depuraría la enfermedad, y el hoyo sigue humeando. Los médicos se fueron porque el hoyo era peligroso. El humo es dañino y no debe respirarse. Una palabra al pueblo ayudaría.
They say the sick have been moved to an empty barn, and that the family of the miller has not been seen since. || Dicen que a los enfermos los han llevado a un granero vacío, y que de la familia del molinero no se sabe nada desde entonces. || The miller's family is healthy and has barricaded itself in the mill, fearful of the sick. The miller's daughter is smuggling food to a friend in the barn. The cure is a matter of rest and clean water, and she knows it. A sensible adult could help her. || La familia del molinero está sana y se ha atrincherado en el molino, temerosa de los enfermos. La hija del molinero pasa comida a una amiga en el granero. La cura es cuestión de reposo y agua limpia, y ella lo sabe. Un adulto sensato podría ayudarla.
It is said that the sickness began after a wedding, and that the bride is being blamed in whispers. || Se dice que la enfermedad empezó tras una boda, y que a la novia se le echa la culpa en susurros. || The wedding was not the cause: a contaminated well was. The bride is innocent and has been treated cruelly, and her husband is torn. A trusted person who tests the well could clear her name and save others from drinking. || La boda no fue la causa: lo fue un pozo contaminado. La novia es inocente y la han tratado con crueldad, y su marido está dividido. Una persona de confianza que analice el pozo podría limpiar su nombre y evitar que otros beban.

== adv_disaster
The flood has left a skiff in a tree, and the people say that whoever climbs it will find something inside. || La inundación dejó una barca en un árbol, y la gente dice que quien suba hallará algo dentro. || A man hid his savings in the skiff to protect them from thieves, and then the flood came. He is ashamed to say, and the skiff has gone out of reach. He would give a share of the money to anyone who recovered it. || Un hombre escondió sus ahorros en la barca para protegerlos de los ladrones, y entonces vino la inundación. Le avergüenza decirlo, y la barca ha quedado fuera de alcance. Daría una parte del dinero a quien la recupere.
They say the earth swallowed a house whole last month, and that on quiet nights the family can be heard talking below. || Dicen que el mes pasado la tierra se tragó una casa entera, y que en las noches tranquilas se oye hablar a la familia allá abajo. || The house sank into a hidden cavity, and the family survived in a pocket of air, rescued within a day. The sounds are echoes from the cavity, which still carries voices from the neighbouring cellars. The cavity is a danger to the whole street and needs filling. || La casa se hundió en una cavidad oculta, y la familia sobrevivió en una bolsa de aire, rescatada en un día. Los sonidos son ecos de la cavidad, que aún transmite voces de los sótanos vecinos. La cavidad es un peligro para toda la calle y hay que rellenarla.
The people say the storm that took the roofs did not touch the oldest house, and they have begun to ask why. || La gente dice que la tormenta que se llevó los tejados no tocó la casa más vieja, y han empezado a preguntarse por qué. || The oldest house has a roof of a particular sloping design that the wind passes over, and the old builders knew it. The knowledge has been lost, but one old carpenter remembers. If he is asked, he can teach the rest how to rebuild safely. || La casa más vieja tiene un tejado de un diseño inclinado particular por el que pasa el viento, y los viejos constructores lo sabían. El saber se ha perdido, pero un viejo carpintero lo recuerda. Si se le pregunta, puede enseñar a los demás cómo reconstruir con seguridad.

== adv_betrayal
They say the one who sold the village out was seen last week at a fair in the next valley, spending silver and laughing. || Dicen que a quien vendió el pueblo lo vieron la semana pasada en una feria del valle vecino, gastando plata y riendo. || The man was a lookalike used as a decoy by the true betrayer, who is still here and well hidden. The decoy is a hired actor who does not know the nature of the job. The real betrayer is someone who has been among the loudest in the search. || El hombre era un doble usado como señuelo por el verdadero traidor, que sigue aquí y bien escondido. El señuelo es un actor contratado que no conoce la naturaleza del trabajo. El verdadero traidor es alguien que ha estado entre los que más gritan en la búsqueda.
A child told a stranger the way to the hidden path, and since then the child has not spoken. || Un niño dijo a un forastero el camino al sendero oculto, y desde entonces el niño no ha hablado. || The stranger was kind and the child did not understand. The child is not to blame, but is tormented. The village has begun to talk of punishing the family, though the real traitor was an adult who paid the stranger. A gentle person who listens to the child would learn the paymaster's name. || El forastero era amable y el niño no comprendió. El niño no tiene la culpa, pero está atormentado. El pueblo ha empezado a hablar de castigar a la familia, aunque el verdadero traidor fue un adulto que pagó al forastero. Una persona suave que escuche al niño sabrá el nombre del pagador.
Folk say the village council has voted to keep the traitor's name secret, and that a few members voted against. || La gente dice que el consejo del pueblo ha votado mantener secreto el nombre del traidor, y que unos pocos miembros votaron en contra. || The secret is kept because the traitor is the son of a councillor. The dissenters are the ones who know. A written record of the vote has been hidden and could be produced if someone persuaded one of the dissenters to talk. || El secreto se guarda porque el traidor es hijo de un consejero. Los disidentes son quienes lo saben. Se ha escondido un acta escrita de la votación y podría presentarse si alguien convenciera a uno de los disidentes de hablar.

== adv_resources
Folk say the spring that fed the village has begun to run thin, and that the water-keeper has been seen drawing water at night. || La gente dice que el manantial que abastecía al pueblo ha empezado a menguar, y que han visto al encargado del agua sacarla de noche. || The keeper is filling a private tank for a wealthy neighbour who has paid him. The water-keeper is poor and thought no one would notice. The spring is not dying but being drained, and a stop to the diversion would restore it. || El encargado llena un depósito privado para un vecino rico que le ha pagado. El encargado del agua es pobre y pensó que nadie lo notaría. El manantial no se muere sino que lo vacían, y detener el desvío lo restauraría.
They say the forest edge is bare of berries and the children are wandering farther in each day. || Dicen que el borde del bosque está sin bayas y los niños se adentran más cada día. || A trader who buys berries for a distant dyer has hired every child with a basket and picked the edge clean. The wage is small and the work is hard, but the children are glad of the coins. The risk is the deeper woods, where wolves have been seen. || Un tratante que compra bayas para un tintorero lejano ha contratado a todos los niños que tienen cesta y ha dejado limpio el borde. La paga es pequeña y el trabajo duro, pero los niños agradecen las monedas. El riesgo son los bosques más hondos, donde se han visto lobos.
It is said that the old clay pit has run out, and that the potter is quietly buying clay from a stranger at a high price. || Se dice que la vieja arcillera se ha agotado, y que el alfarero compra arcilla en silencio a un forastero a precio alto. || The stranger is selling the village's own clay, dug from a spot the potter has forgotten was theirs. The deal is a comic mistake that could be put right. The stranger is not a thief but a trader who found the clay by chance and did not know. || El forastero vende la arcilla del propio pueblo, extraída de un lugar que el alfarero había olvidado que era suyo. El trato es un error cómico que podría arreglarse. El forastero no es un ladrón sino un comerciante que halló la arcilla por casualidad y no lo sabía.

== place_inn
The innkeeper has been seen carrying a locked box up to a room that has not been let in a month. || Han visto al posadero llevar una caja cerrada a una habitación que lleva un mes sin alquilarse. || The box holds the dowry of the innkeeper's daughter, whom he has promised to a rich suitor, and the room is where he hides it from the suitor's agent. The daughter has other plans. She would flee with a handsome stable-hand if encouraged. || La caja contiene la dote de la hija del posadero, a quien ha prometido a un rico pretendiente, y la habitación es donde la esconde del agente del pretendiente. La hija tiene otros planes. Huiría con un apuesto mozo de cuadra si la animaran.
They say a guest has been sleeping in the stables rather than in a bed, and paying for the best room all the same. || Dicen que un huésped duerme en las cuadras en vez de en una cama, y paga igualmente la mejor habitación. || The guest is a nobleman travelling under a false name, avoiding enemies who would look for him in the best room. He pays to keep appearances. He is afraid but proud. A trustworthy guide could help him reach safety, and he would reward it richly. || El huésped es un noble que viaja con nombre falso, evitando a enemigos que lo buscarían en la mejor habitación. Paga para guardar las apariencias. Tiene miedo pero es orgulloso. Un guía de confianza podría ayudarlo a llegar a salvo, y lo recompensaría con largueza.
Travellers say the inn serves a stew that tastes different each night, and that the cook will not say what goes in it. || Los viajeros dicen que la posada sirve un guiso que sabe distinto cada noche, y que el cocinero no quiere decir qué lleva. || The cook is making do with whatever the creditors have not yet repossessed, and his invention is the only thing keeping the inn open. The innkeeper is nearly bankrupt. A generous patron could save it, or a trader might buy the debts cheaply. || El cocinero se las arregla con lo que los acreedores aún no han embargado, y su ingenio es lo único que mantiene abierta la posada. El posadero está casi en quiebra. Un mecenas generoso podría salvarla, o un comerciante podría comprar las deudas a bajo precio.

== place_tavern
The regulars say a one-eyed man has bought every round for three nights running and won't say what he is celebrating. || Los parroquianos dicen que un tuerto ha pagado todas las rondas tres noches seguidas y no quiere decir qué celebra. || He has been paid for a task that is not yet done, and he is spending the advance in the confidence that it will be. The task is dangerous and he is nervous. The client is a person in the room. Someone could learn who by watching who watches him. || Le han pagado por una tarea que aún no está hecha, y gasta el anticipo confiando en que se hará. La tarea es peligrosa y está nervioso. El cliente es una persona de la sala. Alguien podría averiguar quién es observando a quién lo vigila.
They say the barrel behind the counter is never changed, and that the tavern's best ale comes from it. || Dicen que el barril detrás del mostrador nunca se cambia, y que la mejor cerveza de la taberna sale de él. || The barrel has a false bottom, with a compartment for messages between conspirators, and the ale is a cover. The tavern-keeper is a loyal member of a secret group that wants to change the government peacefully. He would welcome a sympathiser. || El barril tiene un doble fondo, con un compartimento para mensajes entre conspiradores, y la cerveza es una tapadera. El tabernero es miembro leal de un grupo secreto que quiere cambiar el gobierno por la paz. Acogería con gusto a un simpatizante.
A fiddler plays the same tune at the tavern each night and says it is a message, but nobody has yet worked out for whom. || Un violinista toca la misma melodía en la taberna cada noche y dice que es un mensaje, pero nadie ha averiguado aún para quién. || The tune is a lament for his lost love, who is somewhere in the audience each night, disguised, and who listens without a word. She cannot go to him for reasons of her own. A friendly go-between could reunite them. || La melodía es un lamento por su amor perdido, que cada noche está en algún lugar entre el público, disfrazada, y escucha sin una palabra. Ella no puede acudir a él por motivos suyos. Un mediador amable podría reunirlos.

== place_healer
People say the healer's best remedy is made from a plant that grows nowhere nearby, and that she has not left the house in a year. || La gente dice que el mejor remedio del curandero se hace con una planta que no crece cerca, y que ella lleva un año sin salir de casa. || A supplier brings the plant secretly from a distant garden owned by a family who forbade its sale. The healer knows and feels guilty, but the remedy saves lives. If the family learned, they could demand payment or stop the trade. || Un proveedor trae la planta en secreto de un jardín lejano que pertenece a una familia que prohibió su venta. La curandera lo sabe y se siente culpable, pero el remedio salva vidas. Si la familia se enterase, podría exigir pago o cortar el comercio.
They say the healer has begun to refuse certain patients, and that all of them are from one family. || Dicen que el curandero ha empezado a rechazar a ciertos pacientes, y que todos son de una misma familia. || The family wronged the healer's late teacher long ago, and the healer, honourable in all else, cannot bring herself to treat them. A child of the family is gravely ill. The healer is torn and would be glad of a reason to relent. || La familia agravió al difunto maestro del curandero hace mucho, y la curandera, honorable en todo lo demás, no se decide a tratarlos. Un niño de la familia está gravemente enfermo. La curandera está dividida y agradecería una razón para ceder.
A traveller says the healer cured her by singing, and that she cannot remember the tune. || Una viajera dice que el curandero la curó cantando, y que no recuerda la melodía. || The healer used a mild sleeping draught and a lullaby to calm the traveller, whose fever broke in the night. The song is nothing special, but the traveller believes in it, and a story is spreading that may bring many sick people with false hopes. || El curandero usó un somnífero suave y una nana para calmar a la viajera, cuya fiebre cedió por la noche. La canción no tiene nada de especial, pero la viajera cree en ella, y se extiende una historia que puede traer a muchos enfermos con falsas esperanzas.

== place_worship
The faithful say the lamp before the altar has gone out three times this month, and each time someone has lit it again before dawn. || Los fieles dicen que la lámpara ante el altar se ha apagado tres veces este mes, y cada vez alguien la ha vuelto a encender antes del alba. || A night sacristan sleeps in the vestibule and tends the lamp, and is too shy to be noticed. He is a poor man with a sick wife, and the offering box has been paying him in coppers by agreement. The arrangement is quiet and unofficial. A raise would be fair. || Un sacristán nocturno duerme en el vestíbulo y cuida la lámpara, y es demasiado tímido para dejarse ver. Es un hombre pobre con una esposa enferma, y la caja de ofrendas le paga en monedas de cobre por acuerdo. El arreglo es discreto y extraoficial. Un aumento sería justo.
They say there is a bell in the tower that has never been rung, and that on the last night of the year it is heard anyway. || Dicen que hay en la torre una campana que nunca se ha tañido, y que en la última noche del año se oye de todos modos. || The bell is cracked, and when the north wind blows through the louvres it hums a low note, only once a year because of the angle of the wind. The old people attach a meaning to it, and a young person has started to charge for explanations. || La campana está rajada, y cuando el viento del norte atraviesa las celosías zumba una nota grave, solo una vez al año por el ángulo del viento. Los ancianos le atribuyen un significado, y un joven ha empezado a cobrar por las explicaciones.
Those who go to pray say that a stranger sits at the back each week and leaves before the end, always with a different name on a different coin. || Los fieles dicen que un forastero se sienta al fondo cada semana y se va antes del final, siempre con un nombre distinto en una moneda distinta. || The coins are payments from a debtor to a creditor through the offering-plate, a way of paying without meeting. The two men are estranged brothers who cannot speak. The offering box is their post. A kind hand could bring them together. || Las monedas son pagos de un deudor a un acreedor a través del cepillo, una manera de pagar sin encontrarse. Los dos hombres son hermanos enemistados que no pueden hablarse. La caja de ofrendas es su correo. Una mano amable podría reunirlos.

== loc_plains
Herders say the grass on the wide flat has begun to grow in a great ring, brighter than the rest, and that the ring grows wider each night. || Los pastores dicen que la hierba de la gran llanura ha empezado a crecer en un gran anillo, más verde que el resto, y que el anillo se ensancha cada noche. || A buried pit of old ashes feeds the grass, and the ring marks where an ancient pyre once burned, a site that was sacred to the first herders. A scholar who reads the signs would find a forgotten burial ground, and the finds are valuable. || Un hoyo enterrado de cenizas viejas alimenta la hierba, y el anillo marca el lugar donde ardió una antigua pira, un sitio sagrado para los primeros pastores. Un erudito que sepa leer las señales encontraría un cementerio olvidado, y los hallazgos son valiosos.
They say the wind on the plain has started to carry the sound of a drum from very far away, always at the same hour. || Dicen que el viento de la llanura ha empezado a traer el sonido de un tambor desde muy lejos, siempre a la misma hora. || A large host is marching toward the horizon, still days away, and the sound carries on the flat. They are not an army but a migrating people who seek land. Their leaders are looking for a parley, and a quick answer could prevent a misunderstanding. || Una gran hueste marcha hacia el horizonte, a varios días aún, y el sonido se propaga por la llanura. No son un ejército sino un pueblo migrante en busca de tierra. Sus jefes buscan una parlamento, y una respuesta rápida podría evitar un malentendido.
Travellers say there is a single tree out on the plain that nobody planted, and that those who rest under it dream of water. || Los viajeros dicen que hay en la llanura un solo árbol que nadie plantó, y que quienes descansan bajo él sueñan con agua. || The tree grows over an underground stream, and its roots tap the water. The dreams are the work of thirst and shade. A clever person who dug beside it would find a spring that could serve the whole region, and a few already have the same idea. || El árbol crece sobre un arroyo subterráneo, y sus raíces beben del agua. Los sueños son obra de la sed y la sombra. Una persona lista que cavara a su lado hallaría un manantial capaz de servir a toda la región, y unos cuantos ya tienen la misma idea.
They say the horizon has started to look nearer in the evenings, and that a faint line of smoke can be seen where there was none. || Dicen que el horizonte parece más cercano al atardecer, y que se ve una tenue línea de humo donde antes no había ninguna. || A new camp has been set up by a band of horse-traders who want to bypass the usual route and its tolls. They are honest and travel light. A local who strikes a deal with them could profit, but would anger the toll-keepers. || Un nuevo campamento ha sido levantado por una banda de tratantes de caballos que quieren evitar la ruta habitual y sus peajes. Son honrados y viajan ligeros. Un vecino que cierre un trato con ellos podría salir ganando, pero enfurecería a los recaudadores del peaje.
A rider came in at dawn on a lathered horse, shouted a name, and collapsed, and nobody knows whom he meant. || Un jinete llegó al alba en un caballo sudoroso, gritó un nombre y se desplomó, y nadie sabe a quién se refería. || The name is that of a person who lives here under another name, a former messenger who knows something dangerous. The rider carries a warning that a hunter is near. He will live, and when he wakes he will ask for that person. Whoever is called must decide whether to answer. || El nombre es el de una persona que vive aquí con otro nombre, un antiguo mensajero que sabe algo peligroso. El jinete trae el aviso de que un cazador anda cerca. Vivirá, y cuando despierte preguntará por esa persona. Quien sea llamado debe decidir si responde.

== loc_swamp
Reed-gatherers say that they have found a path of flat stones through the mire that was not there last season. || Los recolectores de cañas dicen que han hallado un sendero de losas planas a través del cenagal que no estaba la temporada pasada. || The stones were laid by a hermit who is slowly building a safe causeway, one stone a day, so that the sick and elderly can reach higher ground. He is half starved and needs help. If completed, the causeway will change how the place trades. || Las losas las ha puesto un ermitaño que va construyendo despacio una calzada segura, una piedra por día, para que enfermos y ancianos lleguen a terreno firme. Está medio muerto de hambre y necesita ayuda. Si se termina, la calzada cambiará el modo de comerciar del lugar.
They say lights dance over the marsh on warm nights, and that a woman who followed them returned with her hands full of pearls. || Dicen que sobre la ciénaga bailan luces en las noches templadas, y que una mujer que las siguió volvió con las manos llenas de perlas. || The pearls came from a sunken chest in a pool deep in the marsh, and the lights are marsh-gas. The woman knows the way and will not share it. A rival has noticed her wet clothes and is following her at a distance. || Las perlas salieron de un cofre hundido en una poza honda de la ciénaga, y las luces son gas de pantano. La mujer conoce el camino y no lo compartirá. Un rival ha reparado en su ropa mojada y la sigue a distancia.
Fowlers say the frogs have fallen silent in the north reach, and that is never a good sign. || Los cazadores de aves dicen que las ranas han callado en el tramo norte, y que eso nunca es buena señal. || Someone has poisoned the water there, a tanner who dumps waste in the night. The marsh will recover if the dumping stops. The tanner is a respectable man with debts who thinks nobody will notice. A strong word from the elders would stop him. || Alguien ha envenenado el agua allí, un curtidor que vierte sus desechos de noche. La ciénaga se recuperará si cesa el vertido. El curtidor es un hombre respetable con deudas que piensa que nadie se dará cuenta. Una palabra firme de los ancianos lo detendría.
It is said that a big pike lives in the black pool and takes a goose every month, and a hunter has sworn to kill it. || Se dice que un gran lucio vive en la poza negra y se lleva un ganso cada mes, y un cazador ha jurado matarlo. || The goose-thief is a pair of otters, and the hunter has been misled by a boy who claims to have seen the pike, for a reward. The otters are harmless but clever. A clever solution would give the hunters a lesson and the boy a scolding. || Los que roban los gansos son un par de nutrias, y al cazador lo ha engañado un muchacho que asegura haber visto el lucio, a cambio de una recompensa. Las nutrias son inofensivas pero listas. Una solución ingeniosa daría una lección a los cazadores y una reprimenda al muchacho.
People whisper that the mist is thicker this season than it has ever been, and that people have started to hear footsteps within it. || La gente susurra que la niebla es este año más espesa que nunca, y que han empezado a oírse pasos dentro de ella. || Smugglers take advantage of the thick mist to move goods along hidden channels, and their footsteps are the sound. They keep out of sight and mean no harm to locals. But a rival band has found the channels, and a fight in the fog is likely. || Los contrabandistas aprovechan la niebla espesa para mover mercancías por canales ocultos, y sus pasos son el sonido. Se mantienen ocultos y no pretenden hacer daño a los vecinos. Pero una banda rival ha descubierto los canales, y es probable una pelea en la niebla.

== loc_tundra
Hunters say a herd of white animals crossed the ice at dawn without leaving a single track. || Los cazadores dicen que una manada de animales blancos cruzó el hielo al amanecer sin dejar una sola huella. || The herd is of ordinary reindeer, and the snow was wind-packed so hard that no tracks showed. But the herd was being driven by strangers who are poaching and who will sell the meat to a trader. The locals feel their hunting grounds are being stolen. || La manada es de renos normales, y la nieve estaba tan compactada por el viento que no se vieron huellas. Pero la manada la conducían unos forasteros que cazan furtivamente y venderán la carne a un tratante. Los vecinos sienten que les roban sus cazaderos.
They say a stranger has been seen digging through the permafrost with a sharp bone, and that he laughs when it rings. || Dicen que a un forastero lo han visto cavando en el suelo helado con un hueso afilado, y que ríe cuando suena. || He is a treasure-seeker who found a tin box that rang, and is certain it holds the answer to an old puzzle. He is half frozen and desperate. The box contains ordinary coin, but also a letter. He would pay anyone for shelter and for help getting it open. || Es un buscador de tesoros que halló una caja de latón que sonó, y está seguro de que guarda la respuesta a un viejo enigma. Está medio congelado y desesperado. La caja contiene moneda corriente, pero también una carta. Pagaría a cualquiera por abrigo y ayuda para abrirla.
It is said that a bell has begun to ring under the ice, once each day at the same minute, and that nobody dares to cut and look. || Se dice que una campana ha empezado a sonar bajo el hielo, una vez al día en el mismo minuto, y que nadie se atreve a cortar para mirar. || A bell-shaped boulder, wedged in a crack, rings when the daily thaw drips onto it. It is a trick of nature. But under the ice lies a drowned cabin with a frozen trapper who died with his traps full of fine furs. The furs are intact. || Una roca en forma de campana, colgada en una grieta, suena cuando la goteo del deshielo diario cae sobre ella. Es un capricho de la naturaleza. Pero bajo el hielo yace una cabaña anegada con un cazador helado que murió con sus trampas llenas de pieles finas. Las pieles están intactas.
They say the long night has begun with one lamp too many, and that the oldest woman counts them every evening. || Dicen que la larga noche ha empezado con una lámpara de más, y que la mujer más vieja las cuenta cada tarde. || A traveller who was taken in by a family has stayed hidden in a store-room, ashamed of an offence he committed in the south. The family feeds him in secret. The woman knows and has said nothing. He will leave in spring if nobody betrays him. || Un viajero al que acogió una familia se ha quedado escondido en un trastero, avergonzado de una ofensa que cometió en el sur. La familia lo alimenta en secreto. La mujer lo sabe y no ha dicho nada. Se marchará en primavera si nadie lo delata.
Hunters say the northern lights have grown so bright that dogs howl at them, and the oldest people refuse to go out. || Los cazadores dicen que las luces del norte han crecido tanto que los perros les aúllan, y los más viejos se niegan a salir. || The lights are brighter because of a rare solar event, and an old ritual says that a hunter must be sacrificed to keep them calm. Nobody believes it any more but one old man, who has been seen sharpening his knife. He is gentle but fixed in his ideas. || Las luces son más brillantes por un fenómeno solar poco frecuente, y un viejo ritual dice que hay que sacrificar a un cazador para calmarlas. Ya nadie lo cree salvo un anciano, al que han visto afilar su cuchillo. Es amable pero tiene ideas fijas.

== age_old
The old people say the founding stone of the place has a name carved on it that nobody has read in a hundred years. || Los viejos dicen que la piedra fundacional del lugar tiene un nombre tallado que nadie ha leído en cien años. || The name is that of the founder's rival, who was written out of the records after a quarrel, and whose descendants are still looking for proof. A lichen has hidden the carving. If it is cleaned, an old claim will be revived and an old feud with it. || El nombre es el del rival del fundador, a quien borraron de los registros tras una disputa, y cuyos descendientes aún buscan pruebas. Un liquen ha ocultado la talla. Si se limpia, revivirá una vieja reclamación y con ella una vieja enemistad.
They say the oldest family keeps a chest that has not been opened since the time of the founders, and that the key is lost. || Dicen que la familia más antigua guarda un arcón que no se ha abierto desde los tiempos de los fundadores, y que la llave se ha perdido. || The key is not lost: it is hung round the neck of a statue in the family courtyard, and the family has forgotten. The chest holds only old tax records, but the records contain proof of a boundary that would change a present lawsuit. || La llave no está perdida: cuelga del cuello de una estatua del patio de la familia, y la familia lo ha olvidado. El arcón solo contiene viejos registros de impuestos, pero los registros prueban un lindero que cambiaría un pleito actual.
It is said that the old stone cross has a hollow in its base, and that a pledge was sealed inside it long ago. || Se dice que la vieja cruz de piedra tiene un hueco en la base, y que dentro se selló una promesa hace mucho. || The pledge is a paper in which neighbouring settlements agreed to share the water of a river. The terms were forgotten, and now the upstream neighbour is taking more than its share. If the paper is found and read aloud, the matter can be settled. || La promesa es un papel en el que asentamientos vecinos acordaron compartir el agua de un río. Se olvidaron los términos, y ahora el vecino de río arriba toma más de lo que le toca. Si se halla el papel y se lee en voz alta, el asunto puede zanjarse.
Folk say the oldest oak on the green is hollow, and that every generation puts something in it for the next to find. || La gente dice que el roble más viejo de la plaza está hueco, y que cada generación mete algo para que lo encuentre la siguiente. || It is a custom that has half died, kept up by a few families who place small tokens and notes. A recent note, written in anger, is an accusation against a neighbour. It will be read at the next opening, and the neighbour would pay to keep it from being read. || Es una costumbre medio muerta, mantenida por unas pocas familias que depositan pequeñas prendas y notas. Una nota reciente, escrita con rabia, es una acusación contra un vecino. Se leerá en la próxima apertura, y el vecino pagaría por evitar que se lea.
Elders say the place has been rebuilt three times on the same ground, and that each time a family who knew the secret was lost. || Los ancianos dicen que el lugar se ha reconstruido tres veces sobre el mismo terreno, y que cada vez se perdió una familia que conocía el secreto. || The secret is the location of a good spring, which has been lost and rediscovered, and fought over each time. It is known now to a single old woman, who is dying. If she is not asked soon, the knowledge will be lost again. || El secreto es la ubicación de un buen manantial, perdido y redescubierto, y disputado cada vez. Lo conoce ahora una sola anciana, que se está muriendo. Si no se le pregunta pronto, el saber se perderá de nuevo.

== spec_academic
Students say the best-loved teacher has begun to give the same lecture each week, word for word, and that nobody dares to say so. || Los estudiantes dicen que el profesor más querido ha empezado a dar la misma lección cada semana, palabra por palabra, y que nadie se atreve a decirlo. || The teacher is losing his memory and does not know. His colleagues are covering for him, and a clever student has noticed. If he is retired with honour, he will be spared humiliation. If not, a rival will use the matter to push him out. || El profesor está perdiendo la memoria y no lo sabe. Sus colegas lo encubren, y un estudiante listo se ha dado cuenta. Si se le jubila con honores, se le ahorrará la humillación. Si no, un rival aprovechará el asunto para apartarlo.
They say a student has submitted a thesis that proves a famous scholar wrong, and the scholar has quietly arranged for the student to fail. || Dicen que un estudiante ha presentado una tesis que prueba que un famoso erudito se equivoca, y el erudito ha dispuesto en silencio que el estudiante suspenda. || The student is right and the scholar knows it, but the scholar's position is bound up with the old theory. A neutral reader who examined the thesis could break the deadlock. The student is honest and stubborn, and may leave. || El estudiante tiene razón y el erudito lo sabe, pero la posición del erudito está ligada a la teoría vieja. Un lector imparcial que examinara la tesis podría romper el bloqueo. El estudiante es honrado y terco, y quizá se marche.
It is said that the academy's famous clock is being repaired, and that the clockmaker has been seen carrying out parts that do not belong to it. || Se dice que se repara el famoso reloj de la academia, y que al relojero lo han visto sacar piezas que no le pertenecen. || The parts are replaced with copies, and the originals are being sold to a collector. The clockmaker is a gifted man with a gambling debt, and is miserable. The academy's treasurer has begun to suspect. A friendly offer to clear the debt would let him put it right. || Las piezas se sustituyen por copias, y los originales se venden a un coleccionista. El relojero es un hombre de talento con una deuda de juego, y está desdichado. El tesorero de la academia ha empezado a sospechar. Una oferta amistosa para saldar la deuda le permitiría enmendarlo.
They say a lecture on a forbidden subject is being held in secret each week, and that the audience grows. || Dicen que cada semana se celebra en secreto una conferencia sobre un tema prohibido, y que el público crece. || The subject is only a theory of the stars that contradicts an accepted authority, and the lecturer is a modest woman who has been warned off. The authority is not powerful, only proud. A public debate could end the matter, and she would welcome a champion. || El tema es solo una teoría de los astros que contradice a una autoridad aceptada, y la conferenciante es una mujer modesta a la que han mandado callar. La autoridad no es poderosa, solo orgullosa. Un debate público podría zanjar la cuestión, y ella agradecería un valedor.
A famous manuscript has been lent to the academy for a year, and a few people have been seen looking at its lock. || Un famoso manuscrito ha sido prestado a la academia por un año, y a algunas personas las han visto mirar su cerradura. || A pair of students plan to copy it in secret to sell the copies. They are not thieves but desperate, since their fees are unpaid. The owner of the manuscript is vengeful about any harm. If the students are offered paid copying work, the matter ends well. || Un par de estudiantes planean copiarlo en secreto para vender las copias. No son ladrones sino desesperados, pues no han pagado sus cuotas. El dueño del manuscrito es vengativo con cualquier daño. Si se les ofrece trabajo de copista pagado, el asunto termina bien.

== spec_artisan
Craftsmen say a guild-master has begun to set tests that nobody can pass, and the number of masters in the place is shrinking. || Los artesanos dicen que un maestro del gremio ha empezado a poner pruebas que nadie puede superar, y el número de maestros del lugar disminuye. || He wants to keep the number of masters small, to keep prices high, and the tests are rigged. A talented journeyman who has failed three times has begun to suspect. If he and his friends appeal to the guild's charter, the rules would require a fair test. || Quiere mantener bajo el número de maestros para sostener los precios, y las pruebas están amañadas. Un oficial de talento que ha suspendido tres veces ha empezado a sospechar. Si él y sus amigos apelan a la carta del gremio, las reglas exigirían una prueba justa.
They say a glassblower has made a mirror that shows the viewer's face a year older, and that nobody will look into it twice. || Dicen que un vidriero ha hecho un espejo que muestra el rostro del que se mira un año más viejo, y que nadie lo mira dos veces. || The mirror is a flawed pane that lengthens faces, and the glassblower sells it as an oddity. A superstitious buyer has taken it to mean something and has returned it in terror. The glassblower is amused, but a reputation for curses could hurt his trade. || El espejo es un cristal defectuoso que alarga los rostros, y el vidriero lo vende como curiosidad. Un comprador supersticioso le dio un significado y lo devolvió aterrado. Al vidriero le divierte, pero una fama de maldiciones podría dañar su negocio.
It is said that two master weavers have each sworn to produce the finest cloth for a great wedding, and that both are working in secret. || Se dice que dos maestros tejedores han jurado cada uno producir la mejor tela para una gran boda, y que ambos trabajan en secreto. || Neither knows the other is also making a cloth for the same wedding, and the bride's family has ordered both in order to choose. A third weaver, a woman of skill who was never asked, would produce a better piece. Whoever persuades the family to see it will earn thanks. || Ninguno sabe que el otro también hace una tela para la misma boda, y la familia de la novia ha encargado ambas para escoger. Una tercera tejedora, una mujer de talento a la que nadie pidió nada, haría una pieza mejor. Quien persuada a la familia de verla ganará agradecimiento.
They say the old blacksmith's hammer rings in the night though the forge is cold, and that his apprentices will not sleep nearby. || Dicen que el martillo del viejo herrero suena de noche aunque la fragua esté fría, y que sus aprendices no duermen cerca. || A wind chime made of old horseshoes hangs on the cold forge, and the old man hung it as a memorial to his late wife. The apprentices are young and nervous. He is deaf to their fears and would be moved by an explanation. || Un carillón de herraduras viejas cuelga de la fragua fría, y el viejo lo colgó en memoria de su difunta esposa. Los aprendices son jóvenes y nerviosos. Él es sordo a sus miedos y se emocionaría con una explicación.
A rumour says the finest craftsman in the place makes his best work by night in a locked shed, and no one has ever seen the shed open. || Un rumor dice que el mejor artesano del lugar hace su mejor obra de noche en un cobertizo cerrado, y que nadie lo ha visto nunca abierto. || The craftsman uses an assistant who is the true maker: his daughter, forbidden by the guild to practise. He signs her work as his own. She is far better than he, and she is tired of hiding. A friendly patron could give her a chance. || El artesano usa a una ayudante que es la verdadera artífice: su hija, a quien el gremio prohíbe ejercer. Firma la obra de ella como suya. Ella es mucho mejor que él y está cansada de esconderse. Un mecenas amable podría darle una oportunidad.

== spec_cultural
Players say a famous playwright has not been seen in the city for a month, though new pages from him arrive each week. || Los cómicos dicen que un famoso dramaturgo no ha sido visto en la ciudad desde hace un mes, aunque cada semana llegan páginas nuevas suyas. || The playwright is ill and his niece is writing in his name, and the pages are better than his own. She is shy and has told no one. If the truth comes out, she will lose her chance and the theatre its best author. A discreet patron could back her openly. || El dramaturgo está enfermo y su sobrina escribe en su nombre, y las páginas son mejores que las de él. Ella es tímida y no se lo ha dicho a nadie. Si se descubre la verdad, ella perderá su oportunidad y el teatro a su mejor autor. Un mecenas discreto podría respaldarla abiertamente.
They say a museum guard has seen a painting change overnight, a little figure added in a corner. || Dicen que un vigilante de un museo ha visto un cuadro cambiar durante la noche, con una figurita añadida en un rincón. || A restorer is secretly adding the figure in a joke as a protest against being underpaid, and plans to reveal it on a famous day. Scholars would be furious but the public would be charmed. The restorer is a gentle prankster and would welcome an ally. || Un restaurador añade en secreto la figura como broma de protesta por estar mal pagado, y planea revelarlo en un día famoso. Los eruditos se enfurecerían pero el público quedaría encantado. El restaurador es un bromista amable y agradecería un aliado.
It is said that a singer has taken a vow of silence the week before her greatest performance, and that her patron is frantic. || Se dice que una cantante ha hecho voto de silencio la semana antes de su mayor actuación, y que su mecenas está frenético. || She has lost her voice from a throat illness and is hiding it, hoping it will come back. If it does not, she plans to disappear. Her patron has invested everything. A discreet physician and a good understudy could rescue the evening. || Ha perdido la voz por una enfermedad de garganta y lo esconde, con la esperanza de que vuelva. Si no vuelve, planea desaparecer. Su mecenas lo ha invertido todo. Un médico discreto y una buena suplente podrían salvar la velada.
They say the great statue in the square was moved a hand's breadth in the night, and the guild of sculptors is blaming a rival. || Dicen que la gran estatua de la plaza se movió un palmo durante la noche, y el gremio de escultores culpa a un rival. || The ground is subsiding because of a leaking pipe, and the statue is sinking unevenly. The cause is the city's own works. If the leak is mended, the statue can be set right. The sculptors are looking in the wrong direction, and one of their members stands to profit from a new commission. || El suelo se hunde por una tubería con fugas, y la estatua se asienta de forma desigual. La causa son las propias obras de la ciudad. Si se repara la fuga, la estatua puede ponerse recta. Los escultores miran en la dirección equivocada, y uno de sus miembros saldría ganando con un nuevo encargo.
A festival of masks is planned, and a number of citizens have asked that a particular mask be forbidden, but will not say why. || Se prepara una fiesta de máscaras, y varios ciudadanos han pedido que se prohíba una máscara en particular, pero no quieren decir por qué. || The mask is a caricature of an official who was involved in a scandal, and many remember it. Those who ask are friends of the official, not the victims. The official has quietly encouraged the request. A public outcry could expose the scandal anew. || La máscara es una caricatura de un funcionario implicado en un escándalo, y muchos lo recuerdan. Quienes piden la prohibición son amigos del funcionario, no las víctimas. El funcionario ha alentado discretamente la petición. Un clamor público podría sacar de nuevo a la luz el escándalo.

== spec_political
Clerks say an envoy from a distant land has been waiting in an antechamber for three weeks and has not once been called. || Los escribientes dicen que un enviado de una tierra lejana lleva tres semanas esperando en una antesala sin que lo llamen ni una vez. || He is being kept waiting on purpose by a faction that wants his treaty to fail, because it profits from the present dispute. He is patient but his supplies are running out. A friendly host could keep him, and he would remember it. || Lo hacen esperar a propósito una facción que quiere que su tratado fracase, porque saca provecho de la disputa actual. Es paciente pero se le acaban las provisiones. Un anfitrión amable podría alojarlo, y él lo recordaría.
They say a minister was seen burning papers in a courtyard before dawn, and that the smoke was green. || Dicen que a un ministro lo vieron quemar papeles en un patio antes del alba, y que el humo era verde. || The papers were not state secrets but his private letters, which he did not want his heirs to read, and the green was from a dye in the paper. He is ill and settling his affairs. One letter escaped the fire and was found by a servant, who has not yet decided what to do. || Los papeles no eran secretos de Estado sino cartas privadas, que no quería que leyeran sus herederos, y el verde procedía de un tinte del papel. Está enfermo y arregla sus asuntos. Una carta escapó del fuego y la halló un criado, que aún no ha decidido qué hacer.
It is said that two ambassadors have been seen laughing together at a dinner, and that their governments are alarmed. || Se dice que se ha visto a dos embajadores reírse juntos en una cena, y que sus gobiernos están alarmados. || The two are old friends who hold their posts reluctantly and have agreed to ease tension by quiet kindness. Their governments want the quarrel to continue. A clever clerk who notices can warn them, or use the information to blackmail both. || Los dos son viejos amigos que ocupan sus puestos a regañadientes y han acordado aliviar la tensión con amabilidad discreta. Sus gobiernos quieren que la disputa continúe. Un escribiente listo que lo note puede avisarlos, o usar la información para chantajear a ambos.
They say a law was passed last week that nobody has read, and the people it will hit are only now beginning to ask about it. || Dicen que la semana pasada se aprobó una ley que nadie ha leído, y los afectados solo ahora empiezan a preguntar por ella. || The law lets the crown seize any property whose title is more than a century old, a rule meant to settle an old dispute but which affects hundreds of families. The clerk who wrote it is uneasy. Public protest at the right moment could amend it. || La ley permite a la corona incautar cualquier propiedad cuyo título tenga más de un siglo, una norma pensada para zanjar una vieja disputa pero que afecta a cientos de familias. El escribiente que la redactó está inquieto. Una protesta pública en el momento oportuno podría enmendarla.
A courier arrived with a sealed pouch, and two different ministries have claimed it. || Un correo llegó con una valija lacrada, y dos ministerios distintos la han reclamado. || The pouch is addressed to neither: it holds a petition from a humble village that has been trying to reach the ear of the crown. The courier is a friend of the village and refuses to hand it over. A sympathetic official could carry it to the right desk. || La valija no va dirigida a ninguno: contiene una petición de una aldea humilde que trata de llegar a oídos de la corona. El correo es amigo de la aldea y se niega a entregarla. Un funcionario comprensivo podría llevarla al despacho adecuado.

== spec_villa_commerce
The estate steward says the household has been buying goods from three different suppliers and selling them back to each other, and the books always balance. || El administrador de la finca dice que la casa compra mercancías a tres proveedores distintos y se las revende entre sí, y las cuentas siempre cuadran. || It is a loop to conceal the true profits from the lord's creditors, and the steward invented it. He is loyal and the lord does not know. If the loop breaks, the creditors will see everything. A clever auditor could regularise it. || Es un circuito para ocultar los verdaderos beneficios a los acreedores del señor, y lo inventó el administrador. Es leal y el señor no lo sabe. Si el circuito se rompe, los acreedores lo verán todo. Un auditor listo podría regularizarlo.
They say the lord's best customer has not paid a bill in a year, and that the lord is delighted. || Dicen que el mejor cliente del señor no ha pagado una cuenta en un año, y que el señor está encantado. || The customer is a noble who owes a large favour that the lord intends to call in, a place at court for his son. The debt is a lever. The noble is aware and does not mind. The lord is cautious and hopes nothing will spoil the arrangement. || El cliente es un noble que debe un gran favor que el señor piensa cobrar, un puesto en la corte para su hijo. La deuda es una palanca. El noble lo sabe y no le importa. El señor es cauteloso y espera que nada estropee el arreglo.
It is said a caravan has been refused entry for carrying goods of a kind the lord's own merchants sell, and the caravan-master has threatened to take his custom elsewhere. || Se dice que se ha negado la entrada a una caravana por llevar mercancías de las que venden los propios mercaderes del señor, y el jefe de la caravana ha amenazado con llevarse su negocio a otra parte. || The refusal was a clerk's mistake, not the lord's order. The caravan-master is a powerful trader whose loss would hurt. A quick apology and a gift from the right person would repair it. The clerk is frightened and is hiding. || La negativa fue un error de un escribiente, no una orden del señor. El jefe de la caravana es un comerciante poderoso cuya pérdida dolería. Una disculpa rápida y un regalo de la persona adecuada lo repararían. El escribiente está asustado y se esconde.
Merchants say a small unmarked ledger sits in the lord's study, and that everyone who owes him is written in it with a single word. || Los mercaderes dicen que en el estudio del señor hay un libro pequeño sin marca, y que todos los que le deben figuran con una sola palabra. || The word is a judgement of character: "honest", "lazy", "dangerous". The lord uses the ledger to decide whom to trust. It is sometimes wrong. One merchant labelled "dangerous" is actually the most honest, and he has been quietly shunned for years. || La palabra es un juicio de carácter: «honrado», «perezoso», «peligroso». El señor usa el libro para decidir de quién fiarse. A veces se equivoca. Un mercader calificado de «peligroso» es en realidad el más honrado, y lo evitan en silencio desde hace años.
They say a rival estate has begun to undercut the lord's prices by a tenth, and that someone inside the household must be telling them the figures. || Dicen que una finca rival ha empezado a rebajar los precios del señor una décima parte, y que alguien de la casa debe de estar pasándoles las cifras. || The leak is the lord's own cook, who is married to a clerk of the rival and talks in her sleep. She means no harm. Her husband is the real culprit, and the rival's advantage is only temporary. Exposing her would ruin a good woman for something she did not know she did. || La filtración es la cocinera del propio señor, casada con un escribiente del rival y que habla en sueños. No pretende hacer daño. Su marido es el verdadero culpable, y la ventaja del rival es solo temporal. Denunciarla arruinaría a una buena mujer por algo que no sabía que hacía.

== spec_tp_hospitality
They say the cook is trying every night a new dish that nobody has tasted, and that whoever tries it first gets a free supper for a year. || Dicen que el cocinero prueba cada noche un plato nuevo que nadie ha probado, y que quien lo pruebe primero cenará gratis durante un año. || The dishes are made from the stock of a failing supplier whose goods must be cleared, and the cook is desperate to avoid waste. The first taster is usually a bribed friend. Honest critics are needed, and the cook would listen to them. || Los platos se hacen con las existencias de un proveedor en quiebra cuyos géneros hay que liquidar, y el cocinero está desesperado por evitar el desperdicio. El primer catador suele ser un amigo sobornado. Hacen falta críticos honrados, y el cocinero los escucharía.
It is said that the best bed in the house is kept for a guest who never comes, and that the host sets a place at the table every night. || Se dice que la mejor cama de la casa está reservada para un huésped que nunca llega, y que el anfitrión pone un cubierto en la mesa cada noche. || The host is waiting for a son who left angry years ago, and the habit has become a ritual. The son is alive and has been sending money without a return address. A kind traveller who carried a letter could reunite them. || El anfitrión espera a un hijo que se fue enfadado hace años, y la costumbre se ha vuelto ritual. El hijo vive y ha enviado dinero sin dar remite. Un viajero amable que llevase una carta podría reunirlos.
They say the kitchens here send out food to the poor each dawn, and that a certain rich guest has been paying for it without a word. || Dicen que las cocinas de aquí envían comida a los pobres cada alba, y que cierto huésped rico la paga sin decir una palabra. || The rich guest is doing penance for a wrong he did to the place long ago, and is too proud to say. The host knows and is silently amused. If the guest is thanked in public, he will be mortified and leave. A quiet word would be kinder. || El huésped rico hace penitencia por un agravio que causó al lugar hace mucho, y es demasiado orgulloso para decirlo. El anfitrión lo sabe y se divierte en silencio. Si se le da las gracias en público, se mortificará y se irá. Una palabra discreta sería más amable.
Travellers say the beds are always warm when they arrive, as if somebody had just left them. || Los viajeros dicen que las camas siempre están calientes cuando llegan, como si alguien acabara de dejarlas. || The host warms them with heated stones because the cold of the place is fierce, and an old tradition says a warm bed is the best welcome. It is a fine kindness, and it takes a lot of effort. The host's helpers are exhausted and would be glad of a hand. || El anfitrión las calienta con piedras templadas porque el frío del lugar es feroz, y una vieja tradición dice que una cama tibia es la mejor bienvenida. Es una bondad exquisita, y cuesta mucho esfuerzo. Los ayudantes del anfitrión están agotados y agradecerían una mano.
They say a guest ate a meal and left without paying, and that the host chased him halfway to the border and returned smiling. || Dicen que un huésped comió y se fue sin pagar, y que el anfitrión lo persiguió hasta medio camino de la frontera y volvió sonriendo. || The guest was a hungry boy and the host gave him a bag of food and a coin for the road. The host is soft-hearted and pretends to be fierce. His staff know and indulge him. A thief who hears of it may try a similar trick. || El huésped era un muchacho hambriento y el anfitrión le dio un saco de comida y una moneda para el camino. El anfitrión es de buen corazón y finge ser fiero. Su personal lo sabe y se lo consiente. Un ladrón que se entere podría intentar un truco parecido.

== spec_tp_info
A pedlar says the best news in the place is for sale in a back room, and that the price depends on who is asking. || Un buhonero dice que las mejores noticias del lugar se venden en una trastienda, y que el precio depende de quién pregunte. || The seller is a clerk who sells true news to the generous and false news to the greedy, as a private justice. His rate is fair. A rival seller who bought a false story has begun to threaten him. He needs a protector. || El vendedor es un escribiente que vende noticias verdaderas a los generosos y falsas a los codiciosos, como justicia privada. Su tarifa es justa. Un vendedor rival que compró una historia falsa ha empezado a amenazarlo. Necesita un protector.
They say a message was left at the post last week addressed only to "the one who knows", and four people have claimed it. || Dicen que la semana pasada se dejó en el puesto un mensaje dirigido solo a «quien sabe», y cuatro personas lo han reclamado. || The message is a test by a patron looking for an informant, and the four claimants are each trying to bluff. The patron is watching from a distance. The one who is honest enough to say that he does not know is the person the patron wants. || El mensaje es una prueba de un patrón que busca un informante, y los cuatro reclamantes tratan de fanfarronear cada uno. El patrón observa desde lejos. Quien sea lo bastante honrado para decir que no sabe es la persona que el patrón busca.
It is said that three of the best-informed people here have never been seen together, and that a fourth is rumoured to hold them all together. || Se dice que tres de las personas mejor informadas de aquí nunca se han visto juntas, y que se rumorea que una cuarta las mantiene a todas unidas. || The fourth is a baker who hears everything and says nothing, and she passes messages in loaves. She is the centre of a network and does not think of herself as a spy. If her shop were closed, the network would break and a few important people would lose their eyes. || La cuarta es una panadera que lo oye todo y no dice nada, y pasa mensajes en las hogazas. Es el centro de una red y no se considera una espía. Si cerraran su tienda, la red se rompería y unas cuantas personas importantes perderían los ojos.
They say a stranger asks every visitor the same three questions and writes down the answers, and that he pays well for lies. || Dicen que un forastero hace a cada visitante las mismas tres preguntas y anota las respuestas, y que paga bien las mentiras. || He is compiling a study of how rumour spreads, for a scholar who wants to test a theory. His lies are bait for the gullible. He is harmless. But his notes include some genuine private details that he has not thought about, and a thief could use them. || Compila un estudio de cómo se propaga el rumor, para un erudito que quiere comprobar una teoría. Sus mentiras son cebo para ingenuos. Es inofensivo. Pero sus notas incluyen algunos datos privados auténticos en los que no ha pensado, y un ladrón podría aprovecharlos.
A rumour says a famous spy retired here under another name, and that three different people think they know which one. || Un rumor dice que un famoso espía se retiró aquí con otro nombre, y que tres personas distintas creen saber cuál. || The spy is real and has grown fond of being a plain neighbour. Each of the three guesses wrong. The true spy is a quiet grandmother who bakes. She is willing to help for a good cause, but will not be forced. A hunter of old enemies is on her trail. || El espía es real y le ha tomado cariño a ser un vecino corriente. Los tres se equivocan. La verdadera espía es una abuela tranquila que hornea. Está dispuesta a ayudar por una buena causa, pero no la obligarán. Un cazador de viejos enemigos sigue su pista.

== place_smith
The smith has been seen quenching a blade in a bucket that glows faintly, and he says it is only the fire. || Han visto al herrero templar una hoja en un cubo que brilla débilmente, y dice que es solo el fuego. || The smith is using a rare mineral that a stranger gave him in exchange for a promise to keep a secret. The mineral makes strong steel but is slightly poisonous in the smoke. The smith is being quietly harmed and does not know. || El herrero usa un mineral raro que le dio un forastero a cambio de la promesa de guardar un secreto. El mineral da un acero fuerte pero su humo es algo venenoso. El herrero sufre un daño silencioso y no lo sabe.
They say the smith has taken an apprentice who is far too skilled for her age, and that she will not say who taught her. || Dicen que el herrero ha tomado una aprendiza demasiado hábil para su edad, y que ella no quiere decir quién la enseñó. || She was trained by an armourer of a noble house, who was dismissed, and she fled with her master's tools. The house wants her back. The smith has guessed and has said nothing. If the house sends an agent, the smith must choose. || La adiestró el armero de una casa noble, que fue despedido, y ella huyó con las herramientas de su maestro. La casa la quiere de vuelta. El herrero lo ha adivinado y no ha dicho nada. Si la casa envía un agente, el herrero tendrá que elegir.
It is said that every horseshoe the smith makes bears a tiny mark, and that a rider found one at the scene of a robbery. || Se dice que cada herradura del herrero lleva una marca diminuta, y que un jinete encontró una en el lugar de un robo. || The shoe was on a horse sold to a thief, not made for him. The smith is innocent but is now suspected, and his reputation is at stake. He knows who bought the horse and is reluctant to name him, because the buyer is a powerful customer. || La herradura estaba en un caballo vendido a un ladrón, no hecha para él. El herrero es inocente pero ahora lo sospechan, y su reputación está en juego. Sabe quién compró el caballo y duda en nombrarlo, porque el comprador es un cliente poderoso.
They say the forge has not gone cold in a year, and that the smith sleeps on the floor beside it. || Dicen que la fragua no se ha enfriado en un año, y que el herrero duerme en el suelo a su lado. || The smith is working off a large debt by fulfilling a contract that grows each time he completes a piece, and he cannot afford to stop. His creditor is deliberately adding clauses. A lawyer who read the contract would find the trap and help him out. || El herrero salda una gran deuda cumpliendo un contrato que crece cada vez que termina una pieza, y no puede permitirse parar. Su acreedor añade cláusulas a propósito. Un abogado que leyera el contrato descubriría la trampa y lo ayudaría a salir.
A traveller says the smith's anvil is cracked and that he refuses to replace it, and that he pats it each morning. || Un viajero dice que el yunque del herrero está rajado y que se niega a cambiarlo, y que lo acaricia cada mañana. || The anvil was his father's and the crack is a memory of a fight. The smith is sentimental and stubborn. But the crack is widening, and it will split under a heavy blow, perhaps injuring him. A gift of a new anvil, tactfully offered, would prevent an accident. || El yunque era de su padre y la grieta es recuerdo de una pelea. El herrero es sentimental y terco. Pero la grieta se ensancha, y se partirá con un golpe fuerte, quizá hiriéndolo. Un regalo, ofrecido con tacto, de un yunque nuevo evitaría un accidente.

== place_bank
The counting-house has been burning a lamp all night for a week, and a clerk has been seen carrying out a heavy sack at dawn. || La casa de cuentas ha tenido una lámpara encendida toda la noche durante una semana, y a un escribiente lo han visto sacar un saco pesado al alba. || The sack contains the ledgers, which are being copied and hidden in case of an audit or a raid. The banker is prudent, not guilty, and has learned of a rival who plans to accuse him falsely. He would welcome a witness of good name. || El saco contiene los libros de cuentas, que se copian y se esconden por si hay una auditoría o un registro. El banquero es prudente, no culpable, y se ha enterado de un rival que planea acusarlo en falso. Agradecería un testigo de buen nombre.
They say the banker has begun to lend to the poor at no interest, and that his rivals are furious. || Dicen que el banquero ha empezado a prestar a los pobres sin interés, y que sus rivales están furiosos. || The banker is dying and wishes to leave a good name, but his heirs are disgusted and have begun to prepare a challenge to his sanity. His claim to be sound is real. A respected friend who vouched for him could prevent the challenge. || El banquero se muere y desea dejar buen nombre, pero sus herederos están indignados y han empezado a preparar una impugnación de su cordura. Su pretensión de estar cuerdo es cierta. Un amigo respetado que respondiera por él podría evitar la impugnación.
It is said that a stranger deposited a sealed box last month, and that every day somebody comes to ask whether it is still there. || Se dice que un forastero depositó una caja lacrada el mes pasado, y que cada día alguien viene a preguntar si sigue allí. || The box holds a dowry for a girl who is not yet born, left by a father who is dying. The many askers are interested parties, each hoping to gain. The banker is firm. A guardian for the unborn child needs to be named. || La caja contiene la dote de una niña que aún no ha nacido, dejada por un padre que se muere. Los muchos que preguntan son interesados, cada uno con esperanza de ganar algo. El banquero se mantiene firme. Hay que nombrar un tutor para la criatura no nacida.
They say the vault is empty and that the banker keeps up appearances by filling the chests with stones. || Dicen que la cámara está vacía y que el banquero mantiene las apariencias llenando los cofres de piedras. || The vault is not empty but nearly so, after a series of bad loans, and the stones are a precaution against thieves who might think the coins were gone. The banker hopes to recover the loans. If rumour spreads, depositors will panic, and that would ruin him. || La cámara no está vacía sino casi, tras una serie de malos préstamos, y las piedras son una precaución contra ladrones que podrían creer que las monedas ya no están. El banquero espera recuperar los préstamos. Si el rumor se extiende, los depositantes entrarán en pánico, y eso lo arruinaría.
A moneylender is said to have forgiven a debt without being asked, and the debtor does not know what to make of it. || Se dice que un prestamista perdonó una deuda sin que se lo pidieran, y el deudor no sabe qué pensar. || The moneylender is atoning for a sharp practice that he has recently regretted, and the forgiven debtor is the first of several. He will not say so, because it would show weakness. The debtors would like to thank him, and a gesture of friendship would be well received. || El prestamista expía una práctica abusiva de la que se ha arrepentido hace poco, y el deudor perdonado es el primero de varios. No lo dirá, porque mostraría debilidad. A los deudores les gustaría darle las gracias, y un gesto de amistad sería bien recibido.

== place_mage
Passers-by say a window of the tower is lit each night in a colour that is not any flame's. || Los transeúntes dicen que cada noche se enciende una ventana de la torre con un color que no es el de ninguna llama. || The colour comes from a lamp the mage is testing, using a rare salt. He is not doing anything arcane, only improving a lamp for sale. His investor is eager for results and pressing him to hurry, which is dangerous. A word of caution might prevent a fire. || El color viene de una lámpara que el mago prueba con una sal rara. No hace nada arcano, solo mejora una lámpara para vender. Su inversor está ansioso por ver resultados y lo presiona para que se dé prisa, lo que es peligroso. Una palabra de cautela podría evitar un incendio.
They say the mage's apprentice has been seen weeping on the stairs, and that a letter bearing a black seal arrived last week. || Dicen que el aprendiz del mago ha sido visto llorando en la escalera, y que la semana pasada llegó una carta con sello negro. || The letter announces the death of the apprentice's mentor in a distant school, and the apprentice is bereft. The mage is gruff and does not know how to comfort him. A kind word from a stranger could mean a lot. The apprentice has a remarkable talent. || La carta anuncia la muerte del mentor del aprendiz en una escuela lejana, y el aprendiz está desolado. El mago es hosco y no sabe cómo consolarlo. Una palabra amable de un forastero podría significar mucho. El aprendiz tiene un talento notable.
It is said that the mage has stopped selling charms, and that people have begun to suspect something has gone wrong. || Se dice que el mago ha dejado de vender amuletos, y que la gente ha empezado a sospechar que algo ha salido mal. || He is conducting an experiment that needs his full attention and does not want interruptions. It is not dangerous, only absorbing. But a creditor is losing patience and is thinking of seizing his tools. A quiet loan would allow him to finish. || Realiza un experimento que requiere toda su atención y no quiere interrupciones. No es peligroso, solo absorbente. Pero un acreedor pierde la paciencia y piensa en embargarle las herramientas. Un préstamo discreto le permitiría terminar.
They say a customer demanded a refund for a charm that did not work, and the mage gave it and was visibly relieved. || Dicen que un cliente exigió que le devolvieran el dinero de un amuleto que no funcionó, y el mago se lo dio y pareció visiblemente aliviado. || The charm was a fake made by an assistant while the mage was away, and the mage did not wish to be associated with it. The assistant is selling fakes secretly under the mage's name, and has dozens of customers. The mage needs a witness to confront him. || El amuleto era una falsificación hecha por un ayudante mientras el mago estaba fuera, y el mago no quería verse asociado a él. El ayudante vende falsificaciones en secreto con el nombre del mago, y tiene decenas de clientes. El mago necesita un testigo para enfrentarse a él.
A woman says she asked the mage to find a lost ring and that he named the name of the thief, though he never touched anything. || Una mujer dice que pidió al mago que hallara un anillo perdido y que él dijo el nombre del ladrón, aunque no tocó nada. || The mage has a good memory and a good eye, and remembered who had been near the woman. His guess happened to be correct. He is modest about it. But a rumour has grown that he can see thieves, and thieves are afraid of him, which pleases and troubles him. || El mago tiene buena memoria y buen ojo, y recordó quién había estado cerca de la mujer. Su suposición resultó acertada. Es modesto al respecto. Pero ha crecido el rumor de que ve a los ladrones, y los ladrones le tienen miedo, lo cual lo complace y lo inquieta.

== place_guides
Travellers say that the guide who led them over the pass left them at the foot with a smile and a bill for twice the agreed fee. || Los viajeros dicen que el guía que los llevó por el paso los dejó al pie con una sonrisa y una factura del doble de lo acordado. || The guide was doing it to pay for a ransom: his sister is held by a creditor and he is desperate. He has been overcharging in a pattern, and a few travellers have complained to the authorities. If he is helped with the ransom, he will repay all. || El guía lo hacía para pagar un rescate: su hermana está retenida por un acreedor y él está desesperado. Ha cobrado de más según un patrón, y unos cuantos viajeros se han quejado a las autoridades. Si se le ayuda con el rescate, devolverá todo.
They say the best guide in the region has refused to take anyone out for a month, and that a purse of gold has been offered to change his mind. || Dicen que el mejor guía de la región se ha negado a sacar a nadie desde hace un mes, y que se ha ofrecido una bolsa de oro para hacerle cambiar de idea. || He saw something on the last journey, a small party of armed men camping where no road runs, and he does not want to lead anyone near them again. The men are exiles hiding from a lord. They mean no harm, but would harm a witness. || Vio algo en el último viaje, un pequeño grupo de hombres armados acampados donde no pasa ningún camino, y no quiere llevar a nadie cerca de ellos otra vez. Los hombres son desterrados que se esconden de un señor. No pretenden hacer daño, pero lo harían a un testigo.
It is said that a caravan master has been buying every map of the southern route, and burning them. || Se dice que un jefe de caravana ha estado comprando todos los mapas de la ruta del sur, y quemándolos. || He wants to keep the route secret, because it is a way round a toll that he has been profiting from. His rivals have found out and are looking for a copy. The only surviving map is in the possession of a boy who does not know its worth. || Quiere mantener secreta la ruta, porque es un modo de esquivar un peaje del que él se beneficia. Sus rivales lo han descubierto y buscan una copia. El único mapa que queda está en poder de un muchacho que no sabe lo que vale.
They say an old guide leads travellers in circles and brings them back to the start, and that they thank him for it. || Dicen que un viejo guía lleva a los viajeros en círculos y los devuelve al punto de partida, y que ellos se lo agradecen. || The guide takes people who are not fit for the journey on a gentle trek and then persuades them to give up, without shame. It is a kindness that has saved lives. The authorities have begun to complain that he is hurting trade. He would stop if the pass were made safer. || El guía lleva a quienes no están en condiciones de emprender el viaje a una caminata suave y luego los convence de renunciar, sin vergüenza. Es una amabilidad que ha salvado vidas. Las autoridades han empezado a quejarse de que perjudica el comercio. Lo dejaría si el paso se hiciera más seguro.
A young guide boasts that he knows a way through that no one else does, and a number of travellers have hired him. || Un joven guía presume de conocer un camino que nadie más conoce, y varios viajeros lo han contratado. || The way exists, but it crosses private land, and the owner has begun to set traps. The young man has been lucky so far. The owner is a recluse who will not listen to appeals, but he can be persuaded by a good offer for a right of way. || El camino existe, pero cruza terreno privado, y el dueño ha empezado a poner trampas. El joven ha tenido suerte hasta ahora. El dueño es un solitario que no atiende a súplicas, pero puede dejarse convencer con una buena oferta por un derecho de paso.
"""


def extend(templates: tuple[HookTemplate, ...]) -> tuple[HookTemplate, ...]:
    growth = Growth(TEXT)
    grown = growth.grow(templates)

    def new(key: str, types: frozenset[T], field: str, *labels: str) -> HookTemplate:
        return growth.new(key, types, when=(when(field, labels=labels),))

    made = (
        new("loc_plains", ALL, "location", "Plains", "Great Plains", "Plains Fort"),
        new("loc_swamp", SMALL, "location", "Swamp"),
        new("loc_tundra", SMALL, "location", "Tundra"),
        new(
            "age_old",
            ALL,
            "age",
            "Old",
            "Established",
            "Long-lived",
            "Mature",
            "Historic",
            "Settled",
        ),
        new("spec_academic", kinds(T.CITY), "specialty", "Academic Center"),
        new("spec_artisan", kinds(T.CITY), "specialty", "Artisan Hub"),
        new("spec_cultural", kinds(T.CAPITAL), "specialty", "Cultural Center"),
        new("spec_political", kinds(T.CAPITAL), "specialty", "Political Center"),
        new("spec_villa_commerce", kinds(T.VILLA), "specialty", "Commerce"),
        new(
            "spec_tp_hospitality",
            kinds(T.TRADING_POST),
            "specialty",
            "Hospitality",
            "Food and beverage",
        ),
        new(
            "spec_tp_info",
            kinds(T.TRADING_POST),
            "specialty",
            "Information hub",
            "Connections",
        ),
        growth.new(
            "place_smith",
            ALL,
            when=(
                when(
                    "services",
                    "shops",
                    labels=("Blacksmith", "Blacksmiths", "Armor Smith", "Armorer", "Weaponsmith"),
                ),
            ),
        ),
        growth.new(
            "place_bank",
            kinds(T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL),
            when=(
                when(
                    "services", "shops", labels=("Bank", "Banking", "Banking Houses", "Moneylender")
                ),
            ),
        ),
        growth.new(
            "place_mage",
            CIVIL,
            when=(
                when(
                    "services",
                    "shops",
                    labels=("Mages Guild", "Mage's Tower", "Mage Shop", "Artificer", "Alchemist"),
                ),
            ),
        ),
        growth.new(
            "place_guides",
            kinds(T.TRADING_POST, T.VILLA, T.CITY, T.CAPITAL),
            when=(when("services", "shops", labels=("Guides", "Caravan Master")),),
        ),
    )
    growth.finish()
    return grown + made


# More variants of these templates, and new templates (appended, never edited)
WORLD = extend(WORLD)
