"""Hooks drawn from the place itself: location, age, specialty, adversities, establishments.

Whatever a text names (a mine, an inn, the sea, a place of worship) is guaranteed by the
condition of its hook, so it cannot contradict a city profile that removed it.
"""

from .hook_more_world import extend
from .hook_types import HookTemplate, hook, kinds, say, when
from .models import SettlementType as T
from .profile_rules import INN_LIKE, RIVER_LOCATIONS, WATER_LOCATIONS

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

# Content version 4: more variants of these templates, and new templates (appended, never edited)
WORLD = extend(WORLD)
