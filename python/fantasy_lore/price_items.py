"""The things that have a price (content version 20): what each costs in copper pieces and why
it can be cheap or dear in a place.

An item is ``key ## group ## base ## class ## flags ## English ## Spanish`` and its reasons. The
base price is for a settlement of average wealth, size and trade, in copper (a silver is ten
coppers, a gold a hundred). ``class`` is how much the wealth of the place moves it: ``s`` a staple
(half), ``c`` a common thing (all of it), ``l`` a luxury (one and a half times). The flags: ``i``
the thing is imported (trade, ports, markets and roads make it cheaper, isolation dearer), ``r``
the thing runs a risk (a crime-ridden place makes it dearer).

``cheap`` and ``dear`` are the reasons, in order of priority: ``(tag, English, Spanish)``. The tag
is true of the place (``prices.price_tags``: what it lives from, its land and climate, its
buildings, the people of the map) and the first reason of each list that holds moves the price
(cheap: a quarter off, dear: a third on) and is the note that goes beside the price. The Spanish
notes are noun phrases and clauses with no adjective that has to agree with the item.
"""

from __future__ import annotations

from dataclasses import dataclass

GROUPS = ("food", "lodging", "travel", "gear", "services", "local")
GROUP_NAMES = {
    "food": ("Food and drink", "Comida y bebida"),
    "lodging": ("Lodging", "Alojamiento"),
    "travel": ("Travel", "Viaje"),
    "gear": ("Arms and gear", "Armas y equipo"),
    "services": ("Services", "Servicios"),
    "local": ("Made here", "Hecho aquí"),
}
# How much the cost of living of the place (its size) moves each group
SENSITIVITY = {
    "food": 0.7,
    "lodging": 1.0,
    "travel": 0.3,
    "gear": 0.3,
    "services": 1.0,
    "local": 0.2,
}
WEALTH_POWER = {"s": 0.5, "c": 1.0, "l": 1.5}

Reason = tuple[str, str, str]


@dataclass(frozen=True)
class Item:
    key: str
    group: str
    base: int
    kind: str  # s, c or l
    en: str
    es: str
    imported: bool = False
    risky: bool = False
    needs: tuple[str, ...] = ()  # the item is only there when one of these tags holds
    cheap: tuple[Reason, ...] = ()
    dear: tuple[Reason, ...] = ()
    local: bool = False  # a thing made here: only listed when its tag holds, and cheap


def _i(
    key: str, group: str, base: int, kind: str, en: str, es: str, flags: str = "",
    needs: tuple[str, ...] = (), cheap: tuple[Reason, ...] = (), dear: tuple[Reason, ...] = (),
) -> Item:  # fmt: skip
    return Item(key, group, base, kind, en, es, "i" in flags, "r" in flags, needs, cheap, dear)


ITEMS: tuple[Item, ...] = (
    # -- food and drink
    _i(
        "bread",
        "food",
        2,
        "s",
        "a loaf of bread",
        "una hogaza de pan",
        cheap=(("farm", "the fields are close", "los campos están cerca"),),
        dear=(
            ("desert", "little grain grows in the desert", "en el desierto crece poco grano"),
            ("tundra", "little grain grows in the cold", "en el frío crece poco grano"),
            ("underground", "no field is near", "no hay campos cerca"),
            ("mountain", "mountain fields are small", "los campos de montaña son pequeños"),
        ),
    ),
    _i(
        "fish",
        "food",
        6,
        "s",
        "a basket of fresh fish",
        "una cesta de pescado fresco",
        cheap=(
            ("fish", "the fishers land it every day", "los pescadores lo traen cada día"),
            ("seafaring", "the people live off the sea", "la gente vive del mar"),
            ("coast", "the sea is at the door", "el mar está a la puerta"),
            ("river", "the river is full of fish", "el río está lleno de peces"),
            ("lakefolk", "the people fish the lakes", "la gente pesca en los lagos"),
            ("island", "the sea is all around", "el mar lo rodea todo"),
        ),
        dear=(
            ("desert", "the water is far away", "el agua está lejos"),
            ("mountain", "the sea is far away", "el mar está lejos"),
            ("underground", "no water for fish is near", "no hay agua con peces cerca"),
            ("plains", "the sea is far away", "el mar está lejos"),
        ),
    ),
    _i(
        "meal",
        "food",
        6,
        "s",
        "a plain meal",
        "una comida sencilla",
        cheap=(
            ("food", "the cooks are many and compete", "los cocineros son muchos y compiten"),
            ("farm", "the farms are close", "las granjas están cerca"),
            ("herd", "the herds are local", "los rebaños son de la zona"),
        ),
        dear=(
            ("desert", "food is hard to come by", "la comida escasea"),
            ("tundra", "food is hard to come by", "la comida escasea"),
        ),
    ),
    _i(
        "good_meal",
        "food",
        30,
        "c",
        "a good meal",
        "una buena comida",
        cheap=(
            ("food", "the cooks are many and compete", "los cocineros son muchos y compiten"),
            ("inn", "the inns compete for guests", "las posadas compiten por los huéspedes"),
        ),
        dear=(
            ("desert", "food is hard to come by", "la comida escasea"),
            ("tundra", "food is hard to come by", "la comida escasea"),
            ("court", "the court sets the taste", "la corte marca el gusto"),
        ),
    ),
    _i(
        "ale",
        "food",
        4,
        "s",
        "a mug of ale",
        "una jarra de cerveza",
        cheap=(
            ("food", "the brewers are many", "los cerveceros son muchos"),
            ("farm", "barley grows close by", "la cebada crece cerca"),
            ("inn", "the inns brew their own", "las posadas hacen la suya"),
        ),
        dear=(
            ("desert", "barley is scarce", "la cebada escasea"),
            ("tundra", "barley is scarce", "la cebada escasea"),
        ),
    ),
    _i(
        "wine",
        "food",
        20,
        "c",
        "a bottle of wine",
        "una botella de vino",
        "i",
        cheap=(("valley", "vines grow in the valley", "hay viñas en el valle"),),
        dear=(
            ("tundra", "wine comes a long way", "el vino viene de lejos"),
            ("desert", "wine comes a long way", "el vino viene de lejos"),
            ("mountain", "wine comes a long way", "el vino viene de lejos"),
            ("swamp", "wine comes a long way", "el vino viene de lejos"),
            ("underground", "wine comes a long way", "el vino viene de lejos"),
        ),
    ),
    _i(
        "fine_wine",
        "food",
        600,
        "l",
        "a bottle of fine wine",
        "una botella de vino fino",
        "i",
        cheap=(
            ("valley", "vines grow in the valley", "hay viñas en el valle"),
            ("court", "the court keeps good cellars", "la corte tiene buenas bodegas"),
        ),
        dear=(
            ("tundra", "wine comes a long way", "el vino viene de lejos"),
            ("desert", "wine comes a long way", "el vino viene de lejos"),
            ("mountain", "wine comes a long way", "el vino viene de lejos"),
            ("swamp", "wine comes a long way", "el vino viene de lejos"),
            ("underground", "wine comes a long way", "el vino viene de lejos"),
        ),
    ),
    _i(
        "water",
        "food",
        2,
        "s",
        "a waterskin of clean water",
        "un odre de agua limpia",
        cheap=(
            ("river", "a clean river runs by", "pasa un río limpio"),
            ("wet", "water is everywhere", "el agua está por todas partes"),
        ),
        dear=(
            ("desert", "water is life in the desert", "en el desierto el agua es vida"),
            ("hot", "it is hot and the wells run low", "hace calor y los pozos bajan"),
            ("swamp", "the water is foul", "el agua está estancada"),
        ),
    ),
    # -- lodging
    _i(
        "bed",
        "lodging",
        10,
        "c",
        "a bed in the common room",
        "una cama en la sala común",
        cheap=(
            (
                "shanty",
                "beds are cheap in the poor quarter",
                "las camas son baratas en el barrio pobre",
            ),
            ("inn", "the inns are many", "las posadas son muchas"),
        ),
        dear=(
            ("walls", "room inside the walls is scarce", "el sitio dentro de las murallas escasea"),
            ("court", "the court fills the beds", "la corte llena las camas"),
        ),
    ),
    _i(
        "room",
        "lodging",
        50,
        "c",
        "a private room",
        "una habitación privada",
        cheap=(("inn", "the inns are many", "las posadas son muchas"),),
        dear=(
            ("walls", "room inside the walls is scarce", "el sitio dentro de las murallas escasea"),
            ("court", "the court fills the best rooms", "la corte llena las mejores habitaciones"),
        ),
    ),
    _i(
        "stabling",
        "lodging",
        10,
        "c",
        "a night's stabling for a horse",
        "una noche de cuadra para un caballo",
        cheap=(
            (
                "stables",
                "there are stables and horse-dealers",
                "hay cuadras y tratantes de caballos",
            ),
            ("herd", "the herds are local", "los rebaños son de la zona"),
            ("nomad", "the people live with their horses", "la gente vive con sus caballos"),
        ),
        dear=(
            ("underground", "fodder is scarce", "el forraje escasea"),
            ("mountain", "fodder is scarce", "el forraje escasea"),
            ("desert", "fodder is scarce", "el forraje escasea"),
        ),
    ),
    _i(
        "bath",
        "lodging",
        5,
        "c",
        "a hot bath",
        "un baño caliente",
        cheap=(
            ("river", "water is plentiful", "el agua abunda"),
            ("wet", "water is plentiful", "el agua abunda"),
        ),
        dear=(
            ("desert", "water is scarce", "el agua escasea"),
            ("tundra", "heating the water costs wood", "calentar el agua cuesta leña"),
            ("cold", "heating the water costs wood", "calentar el agua cuesta leña"),
        ),
    ),
    # -- travel
    _i(
        "horse",
        "travel",
        7500,
        "c",
        "a riding horse",
        "un caballo de montar",
        cheap=(
            ("stables", "horses are bred and sold here", "aquí se crían y venden caballos"),
            ("herd", "the herds are local", "los rebaños son de la zona"),
            ("nomad", "the people are born in the saddle", "la gente nace en la silla"),
            ("plains", "it is good horse country", "es buena tierra de caballos"),
        ),
        dear=(
            ("underground", "no horse is bred here", "aquí no se cría ningún caballo"),
            (
                "mountain",
                "the paths are steep for horses",
                "los caminos son duros para los caballos",
            ),
            (
                "island",
                "there is little room to breed horses",
                "hay poco sitio para criar caballos",
            ),
            ("swamp", "the ground is bad for horses", "el suelo es malo para los caballos"),
            ("tundra", "horses do badly in the cold", "los caballos sufren en el frío"),
        ),
    ),
    _i(
        "mule",
        "travel",
        800,
        "c",
        "a mule",
        "una mula",
        cheap=(
            ("highland", "mules are the beasts of the hills", "en las colinas se usan mulas"),
            ("mountain", "mules are the beasts of the hills", "en las colinas se usan mulas"),
            ("mine", "the mines use many mules", "las minas usan muchas mulas"),
            ("herd", "the herds are local", "los rebaños son de la zona"),
            ("nomad", "the people keep pack animals", "la gente cría bestias de carga"),
        ),
        dear=(
            ("coast", "few mules are bred near the sea", "cerca del mar se crían pocas mulas"),
            ("island", "few mules are bred on an island", "en una isla se crían pocas mulas"),
            ("swamp", "mules do badly in the mud", "las mulas sufren en el barro"),
        ),
    ),
    _i(
        "cart",
        "travel",
        1500,
        "c",
        "a cart",
        "un carro",
        cheap=(
            ("craft", "the wheelwrights are many", "los carreteros son muchos"),
            ("wood", "timber is close", "la madera está cerca"),
            ("plains", "the roads are flat", "los caminos son llanos"),
        ),
        dear=(
            ("desert", "timber is scarce", "la madera escasea"),
            ("tundra", "timber is scarce", "la madera escasea"),
            ("underground", "no cart can come down", "ningún carro puede bajar"),
            ("mountain", "the roads are bad for carts", "los caminos son malos para los carros"),
        ),
    ),
    _i(
        "boat",
        "travel",
        20,
        "c",
        "a day's passage by boat",
        "un día de pasaje en barco",
        "r",
        needs=("water", "coast", "river", "port", "island"),
        cheap=(
            ("sea_route", "a sea route starts here", "aquí empieza una ruta marítima"),
            ("port", "many boats call here", "aquí atracan muchos barcos"),
            ("seafaring", "the people are sailors", "la gente es marinera"),
            ("riverfolk", "the people are boatmen", "la gente es barquera"),
            ("fish", "the fishing boats take passengers", "las barcas de pesca llevan pasajeros"),
        ),
    ),
    # -- arms and gear
    _i(
        "dagger",
        "gear",
        200,
        "c",
        "a dagger",
        "una daga",
        "i",
        cheap=(
            ("mine", "iron is close", "el hierro está cerca"),
            ("war", "smiths and soldiers are many", "los herreros y soldados son muchos"),
            ("craft", "the smiths are many", "los herreros son muchos"),
        ),
        dear=(("no_smith", "there is no smith to make it", "no hay herrero que la haga"),),
    ),
    _i(
        "sword",
        "gear",
        1500,
        "c",
        "a sword",
        "una espada",
        "i",
        cheap=(
            ("mine", "iron is close", "el hierro está cerca"),
            (
                "citadel",
                "the garrison keeps the smiths busy",
                "la guarnición mantiene ocupados a los herreros",
            ),
            ("war", "smiths and soldiers are many", "los herreros y soldados son muchos"),
            ("craft", "the smiths are many", "los herreros son muchos"),
        ),
        dear=(("no_smith", "there is no smith to make it", "no hay herrero que la haga"),),
    ),
    _i(
        "bow",
        "gear",
        2000,
        "c",
        "a bow",
        "un arco",
        "i",
        cheap=(
            ("hunter", "the hunters make their own", "los cazadores fabrican los suyos"),
            ("forest", "the woods are close", "el bosque está cerca"),
            ("wood", "the woodworkers are many", "los carpinteros son muchos"),
        ),
        dear=(
            ("desert", "good wood is scarce", "la buena madera escasea"),
            ("tundra", "good wood is scarce", "la buena madera escasea"),
            ("underground", "good wood is scarce", "la buena madera escasea"),
        ),
    ),
    _i(
        "shield",
        "gear",
        1000,
        "c",
        "a shield",
        "un escudo",
        "i",
        cheap=(
            (
                "citadel",
                "the garrison keeps the smiths busy",
                "la guarnición mantiene ocupados a los herreros",
            ),
            ("war", "smiths and soldiers are many", "los herreros y soldados son muchos"),
            ("wood", "timber is close", "la madera está cerca"),
        ),
        dear=(("no_smith", "there is no smith to make it", "no hay herrero que lo haga"),),
    ),
    _i(
        "mail",
        "gear",
        5000,
        "c",
        "a shirt of mail",
        "una cota de malla",
        "i",
        cheap=(
            ("mine", "iron is close", "el hierro está cerca"),
            ("war", "smiths and soldiers are many", "los herreros y soldados son muchos"),
            ("craft", "the smiths are many", "los herreros son muchos"),
        ),
        dear=(("no_smith", "there is no smith to make it", "no hay herrero que la haga"),),
    ),
    _i(
        "rope",
        "gear",
        100,
        "s",
        "fifty feet of rope",
        "quince metros de cuerda",
        "i",
        cheap=(
            ("port", "the ships use rope", "los barcos gastan cuerda"),
            ("seafaring", "the ships use rope", "los barcos gastan cuerda"),
            ("craft", "the ropemakers are many", "los cordeleros son muchos"),
        ),
    ),
    _i(
        "lantern",
        "gear",
        300,
        "c",
        "a lantern",
        "una linterna",
        "i",
        cheap=(("craft", "the tinkers are many", "los caldereros son muchos"),),
    ),
    _i(
        "firewood",
        "gear",
        4,
        "s",
        "a bundle of firewood",
        "un haz de leña",
        cheap=(
            ("wood", "woodcutters are at work", "los leñadores trabajan"),
            ("forest", "the forest is at the door", "el bosque está a la puerta"),
        ),
        dear=(
            ("desert", "trees are scarce", "los árboles escasean"),
            ("tundra", "trees are scarce", "los árboles escasean"),
            ("underground", "wood must be brought down", "la leña hay que bajarla"),
            ("plains", "few trees grow on the plains", "en la llanura crecen pocos árboles"),
            ("cold", "the long cold eats the wood", "el largo frío se come la leña"),
        ),
    ),
    # -- services
    _i(
        "healer",
        "services",
        100,
        "c",
        "a visit from a healer",
        "la visita de un curandero",
        cheap=(
            ("healers", "healers are many", "los curanderos son muchos"),
            ("temple", "the temple tends the sick", "el templo cuida de los enfermos"),
            ("faith", "the faithful tend the sick", "los fieles cuidan de los enfermos"),
        ),
        dear=(
            (
                "no_healer",
                "the nearest healer lives far off",
                "el curandero más cercano vive lejos",
            ),
        ),
    ),
    _i(
        "scribe",
        "services",
        20,
        "c",
        "a letter written by a scribe",
        "una carta escrita por un escriba",
        cheap=(
            ("scribes", "scribes are many", "los escribas son muchos"),
            ("learning", "scholars are many", "los eruditos son muchos"),
            ("court", "the court keeps scribes", "la corte mantiene escribas"),
        ),
        dear=(("no_scribe", "few can write here", "aquí pocos saben escribir"),),
    ),
    _i(
        "guide",
        "services",
        100,
        "c",
        "a guide for a day",
        "un guía por un día",
        "r",
        cheap=(
            ("guides", "guides are many", "los guías son muchos"),
            (
                "crossroads",
                "travellers keep the guides busy",
                "los viajeros mantienen ocupados a los guías",
            ),
            (
                "travel",
                "travellers keep the guides busy",
                "los viajeros mantienen ocupados a los guías",
            ),
        ),
        dear=(
            ("mountain", "the paths are hard to find", "los caminos cuesta encontrarlos"),
            ("swamp", "the paths are hard to find", "los caminos cuesta encontrarlos"),
            ("desert", "the paths are hard to find", "los caminos cuesta encontrarlos"),
            ("underground", "the paths are hard to find", "los caminos cuesta encontrarlos"),
        ),
    ),
    _i(
        "messenger",
        "services",
        50,
        "c",
        "a messenger to the next town",
        "un mensajero hasta el pueblo vecino",
        "r",
        cheap=(
            ("road", "the road is busy", "el camino está concurrido"),
            ("crossroads", "the roads meet here", "aquí se cruzan los caminos"),
            ("travel", "the roads meet here", "aquí se cruzan los caminos"),
        ),
        dear=(
            ("isolated", "no road leads to the next town", "ningún camino lleva al pueblo vecino"),
            (
                "island",
                "the next town is across the water",
                "el pueblo vecino está al otro lado del agua",
            ),
            ("mountain", "the paths are long and steep", "los caminos son largos y empinados"),
            ("swamp", "the paths are long and wet", "los caminos son largos y encharcados"),
        ),
    ),
    _i(
        "lawyer",
        "services",
        300,
        "l",
        "a lawyer for one case",
        "un abogado para un caso",
        cheap=(
            ("council", "the courts are open to all", "los tribunales están abiertos a todos"),
            ("republic", "the courts are open to all", "los tribunales están abiertos a todos"),
        ),
        dear=(
            (
                "capital_state",
                "the courts of the realm sit here",
                "aquí se sientan los tribunales del reino",
            ),
            ("court", "the court is near and busy", "la corte está cerca y ocupada"),
        ),
    ),
    _i(
        "hand",
        "services",
        20,
        "s",
        "a hired hand for a day",
        "un jornalero por un día",
        cheap=(
            (
                "shanty",
                "the poor quarter is full of idle hands",
                "el barrio pobre está lleno de brazos ociosos",
            ),
            ("farm", "farm hands are many", "los jornaleros son muchos"),
            ("herd", "herdsmen are many", "los pastores son muchos"),
            ("fish", "boat hands are many", "los marineros son muchos"),
        ),
        dear=(
            (
                "court",
                "the great houses take every pair of hands",
                "las casas grandes se llevan todos los brazos",
            ),
            ("mine", "the mines take every pair of hands", "las minas se llevan todos los brazos"),
        ),
    ),
    _i(
        "hired_sword",
        "services",
        300,
        "c",
        "a hired sword for a day",
        "un mercenario por un día",
        "r",
        cheap=(
            ("guards", "guards and soldiers are many", "los guardias y soldados son muchos"),
            ("citadel", "the garrison has men to spare", "la guarnición tiene hombres de sobra"),
            ("war", "soldiers are many", "los soldados son muchos"),
        ),
        dear=(
            ("farm", "few fighters live here", "aquí viven pocos guerreros"),
            ("fish", "few fighters live here", "aquí viven pocos guerreros"),
        ),
    ),
)

# Things made here, listed (up to two) for the first tags of the place that have one
LOCAL_ITEMS: tuple[Item, ...] = tuple(
    Item(
        key,
        "local",
        base,
        kind,
        en,
        es,
        needs=(tag,),
        cheap=((tag, "it is made here", "se hace aquí"),),
        local=True,
    )
    for key, tag, base, kind, en, es in (
        ("local_farm", "farm", 60, "s", "a sack of grain", "un saco de grano"),
        ("local_herd", "herd", 80, "s", "a bale of wool", "un fardo de lana"),
        ("local_fish", "fish", 60, "s", "a barrel of salted fish", "un barril de pescado salado"),
        ("local_mine", "mine", 120, "c", "a sack of ore", "un saco de mineral"),
        ("local_wood", "wood", 100, "c", "a load of timber", "una carga de madera"),
        ("local_craft", "craft", 150, "c", "a well-made tool", "una herramienta bien hecha"),
        (
            "local_trade",
            "trade",
            30,
            "c",
            "a day's room in a warehouse",
            "un día de sitio en un almacén",
        ),
        ("local_faith", "faith", 2, "s", "a candle for the shrine", "una vela para el altar"),
        ("local_learning", "learning", 2000, "l", "a copied book", "un libro copiado"),
        ("local_war", "war", 100, "c", "a bundle of arrows", "un haz de flechas"),
        ("local_court", "court", 800, "l", "a tailored coat", "un abrigo a medida"),
        ("local_art", "art", 1200, "l", "a painted portrait", "un retrato pintado"),
        ("local_food", "food", 400, "c", "a barrel of ale", "un barril de cerveza"),
        ("local_inn", "inn", 400, "c", "a barrel of ale", "un barril de cerveza"),
        ("local_coast", "coast", 50, "s", "a sack of salt", "un saco de sal"),
        ("local_cold", "cold", 300, "c", "a fur cloak", "una capa de piel"),
    )
)

# Pairs that must hold whatever the place: the first costs less than the second
ORDER: tuple[tuple[str, str], ...] = (
    ("bread", "meal"),
    ("meal", "good_meal"),
    ("wine", "fine_wine"),
    ("bed", "room"),
    ("mule", "horse"),
    ("dagger", "sword"),
    ("hand", "hired_sword"),
)

# What is sold most, by tag in order of priority: English, Spanish
SELLS: tuple[tuple[str, str, str], ...] = (
    ("farm", "grain, vegetables and cheese", "grano, verduras y queso"),
    ("herd", "livestock, wool and hides", "ganado, lana y pieles"),
    ("mine", "ore, iron and tools", "mineral, hierro y herramientas"),
    ("wood", "timber, charcoal and barrels", "madera, carbón y toneles"),
    ("fish", "fish, salt and nets", "pescado, sal y redes"),
    ("craft", "cloth, pottery and tools", "telas, cerámica y herramientas"),
    ("faith", "candles, relics and food for pilgrims", "velas, reliquias y comida para peregrinos"),
    ("learning", "books, ink and parchment", "libros, tinta y pergamino"),
    ("war", "arms, mail and horses", "armas, cotas de malla y caballos"),
    ("court", "fine cloth and luxuries", "telas finas y lujos"),
    ("art", "paints, music and curios", "pinturas, música y curiosidades"),
    ("food", "bread, ale and cooked food", "pan, cerveza y comida hecha"),
    ("trade", "goods from far away", "mercancías de lejos"),
    ("port", "goods off the ships", "mercancías de los barcos"),
    ("coast", "fish and salt", "pescado y sal"),
    ("river", "fish and goods from upriver", "pescado y mercancías de río arriba"),
    ("forest", "timber and game", "madera y caza"),
    ("mountain", "stone, ore and wool", "piedra, mineral y lana"),
    ("plains", "grain and cattle", "grano y ganado"),
    ("desert", "water, dates and caravan goods", "agua, dátiles y mercancías de caravana"),
    ("tundra", "furs and dried meat", "pieles y carne seca"),
    ("swamp", "reeds, eels and herbs", "juncos, anguilas y hierbas"),
    ("valley", "wine and fruit", "vino y fruta"),
    ("crime", "things nobody asks about", "cosas sobre las que nadie pregunta"),
)
DEFAULT_SELLS = ("everyday goods", "artículos de todos los días")
