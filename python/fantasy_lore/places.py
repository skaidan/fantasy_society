"""Notable places: a few shops, services and worship places with a name, a trait and a story.

They are chosen only from the finished lists of the settlement (after the map has been
applied), so a map without a tavern never gets one. The choice uses a random stream of its own
(``derived_rng(seed, "places")``), never the dice, so no other field depends on it. The lore is
written from the stored data and draws nothing.
"""

import re

from .dice import derived_rng
from .i18n import Language, LocalizedText
from .models import NotablePlace, Settlement, SettlementType
from .places_names import NAMES
from .places_text import STORIES, TRAITS

# How many notable places each type has at most
PLACE_COUNTS = {
    SettlementType.VILLAGE: 2,
    SettlementType.TRADING_POST: 2,
    SettlementType.FORTIFICATION: 2,
    SettlementType.VILLA: 3,
    SettlementType.CITY: 5,
    SettlementType.CAPITAL: 6,
}

# Entry of a table -> (family, English kind with article, Spanish kind with article)
ENTRIES: dict[str, tuple[str, str, str]] = {
    # shops
    "Alchemist": ("mage", "an alchemist's workshop", "un taller de alquimista"),
    "Armor Smith": ("smith", "an armorer's forge", "un taller de armero"),
    "Artificer": ("mage", "an artificer's workshop", "un taller de artífice"),
    "Artist": ("craft", "an artist's studio", "un estudio de artista"),
    "Baker": ("food", "a bakery", "una panadería"),
    "Bank": ("bank", "a bank", "un banco"),
    "Blacksmith": ("smith", "a smithy", "una herrería"),
    "Butcher": ("food", "a butcher's shop", "una carnicería"),
    "Carpenter": ("craft", "a carpenter's workshop", "una carpintería"),
    "Cooper": ("craft", "a cooper's workshop", "una tonelería"),
    "Herbalist": ("healer", "an herbalist's shop", "una herboristería"),
    "Jeweler": ("craft", "a jeweler's workshop", "una joyería"),
    "Leatherworker": ("craft", "a leatherworker's workshop", "un taller de cuero"),
    "Library": ("library", "a library", "una biblioteca"),
    "Mage Shop": ("mage", "a mage's shop", "una tienda de magia"),
    "Mage's Tower": ("mage", "a mage's tower", "una torre de mago"),
    "Mason": ("craft", "a mason's yard", "un taller de cantería"),
    "Potter": ("craft", "a pottery", "una alfarería"),
    "Scribe": ("scribe", "a scribe's office", "un despacho de escriba"),
    "Tailor": ("craft", "a tailor's shop", "una sastrería"),
    "Tavern": ("tavern", "a tavern", "una taberna"),
    "Tinker": ("craft", "a tinker's workshop", "un taller de calderero"),
    "Weaver": ("craft", "a weaver's workshop", "un taller de tejedor"),
    "Weaponsmith": ("smith", "a weaponsmith's forge", "una forja de armas"),
    # services
    "Armorer": ("smith", "an armorer's forge", "un taller de armero"),
    "Banking": ("bank", "a banking house", "una casa de banca"),
    "Banking Houses": ("bank", "a banking house", "una casa de banca"),
    "Blacksmiths": ("smith", "a smithy", "una herrería"),
    "Caravan Master": (
        "travel",
        "a caravan master's office",
        "una oficina de maestro de caravanas",
    ),
    "Grand Inns": ("inn", "a grand inn", "una gran posada"),
    "Guard Companies": ("guards", "a guard company", "una compañía de guardias"),
    "Guard Hire": ("guards", "a guard-hire outfit", "una agencia de alquiler de guardias"),
    "Guides": ("travel", "a guides' lodge", "una casa de guías"),
    "Healer": ("healer", "a healer's house", "una casa de curandero"),
    "Healers": ("healer", "a house of healers", "una casa de curanderos"),
    "Hired Blades": ("guards", "a company of hired blades", "una compañía de espadas de alquiler"),
    "Information Broker": (
        "intrigue",
        "an information broker's den",
        "la guarida de un corredor de información",
    ),
    "Inn": ("inn", "an inn", "una posada"),
    "Lodging": ("inn", "a lodging house", "una casa de huéspedes"),
    "Mages Guild": ("mage", "a mages' guildhall", "un gremio de magos"),
    "Master Healers": ("healer", "a house of master healers", "una casa de maestros curanderos"),
    "Miller": ("food", "a mill", "un molino"),
    "Moneylender": ("bank", "a moneylender's counting house", "una casa de préstamos"),
    "Quartermaster": ("stores", "a quartermaster's store", "un almacén de intendencia"),
    "Stable": ("stables", "a stable", "un establo"),
    "Stables": ("stables", "a stable", "un establo"),
    "Thieves Den": ("intrigue", "a thieves' den", "una guarida de ladrones"),
    # worship
    "Altar": ("shrine", "an altar", "un altar"),
    "Altars": ("shrine", "an altar", "un altar"),
    "Cathedral": ("temple", "a cathedral", "una catedral"),
    "Chapel": ("temple", "a chapel", "una capilla"),
    "Cult Location": ("shrine", "a cult site", "un lugar de culto"),
    "Grand Cathedral": ("temple", "a grand cathedral", "una gran catedral"),
    "Great Temple": ("temple", "a great temple", "un gran templo"),
    "Sacred Grove": ("grove", "a sacred grove", "una arboleda sagrada"),
    "Sacred Site": ("shrine", "a sacred site", "un lugar sagrado"),
    "Sacred Sites": ("shrine", "a sacred site", "un lugar sagrado"),
    "Sacred Temples": ("temple", "a sacred temple", "un templo sagrado"),
    "Shrine": ("shrine", "a shrine", "un santuario"),
    "Shrines": ("shrine", "a shrine", "un santuario"),
    "Temple": ("temple", "a temple", "un templo"),
}

# Entries that never become a place of their own, each with its reason
NEVER_NOTABLE = {
    "Temple District": "an area of the settlement, not a place or a business",
    "Holy Orders": "communities of people, not a place",
    "Monastic Communities": "communities of people, not a place",
    "Scholars": "people, not a place or a business",
    "Information Network": "a web of contacts with no single place",
}

# Words that open the name of a temple or a shrine, by entry: (English, Spanish)
PREFIXES = {
    "Temple": ("Temple", "Templo"),
    "Great Temple": ("Temple", "Templo"),
    "Sacred Temples": ("Temple", "Templo"),
    "Cathedral": ("Cathedral", "Catedral"),
    "Grand Cathedral": ("Cathedral", "Catedral"),
    "Chapel": ("Chapel", "Capilla"),
    "Shrine": ("Shrine", "Santuario"),
    "Shrines": ("Shrine", "Santuario"),
    "Altar": ("Altar", "Altar"),
    "Altars": ("Altar", "Altar"),
}
# Cult sites and sacred sites are named with the bare phrase ("The Humble Seed")

# Families whose pools hold the end of a name ("the Quiet Veil"), not a whole name
TAIL_FAMILIES = ("temple", "shrine")

GROUPS = ("shop", "service", "worship")
HEADING = {Language.EN: "NOTABLE PLACES", Language.ES: "LUGARES DESTACADOS"}


def family_of(kind: str) -> str:
    return ENTRIES[kind][0]


def _name_pair(kind: str, index: int) -> tuple[str, str]:
    en, es = NAMES[family_of(kind)][index]
    if kind in PREFIXES:
        prefix_en, prefix_es = PREFIXES[kind]
        return f"{prefix_en} of {en}", f"{prefix_es} {es}"
    if family_of(kind) in TAIL_FAMILIES:  # a bare phrase: "the X" -> "The X", "del X" -> "El X"
        es = re.sub(r"^de (?=l[ao]s? |las? )", "", es)
        es = "El " + es[4:] if es.startswith("del ") else es
        return en[0].upper() + en[1:], es[0].upper() + es[1:]
    return en, es


def _words(name: str) -> set[str]:
    return set(name.lower().split()) - {"the", "of"}


def choose_places(settlement: Settlement) -> list[NotablePlace]:
    """Pick the notable places of a finished settlement; the dice are never touched."""
    candidates = [
        (group, kind)
        for group, items in zip(
            GROUPS,
            (settlement.shops, settlement.services, settlement.worship_places),
            strict=True,
        )
        for kind in items
        if kind in ENTRIES
    ]
    count = PLACE_COUNTS[settlement.settlement_type]
    rng = derived_rng(settlement.seed if settlement.seed is not None else 0, "places")
    order = list(candidates)
    rng.shuffle(order)

    picked: list[tuple[str, str]] = []
    families: set[str] = set()
    if count >= 3:  # variety: a worship place when there is one
        for group, kind in order:
            if group == "worship":
                picked.append((group, kind))
                families.add(family_of(kind))
                break
    for group, kind in order:
        if len(picked) >= count:
            break
        if family_of(kind) not in families:
            picked.append((group, kind))
            families.add(family_of(kind))
    picked.sort(key=lambda item: candidates.index(item))  # shops, services, worship

    places: list[NotablePlace] = []
    taken: set[str] = set()
    used_words: set[str] = set()
    for group, kind in picked:
        family = family_of(kind)
        pool = [(i, _name_pair(kind, i)[0]) for i in range(len(NAMES[family]))]
        # no repeated name, and if possible no word shared with a name already chosen
        fresh = [(i, n) for i, n in pool if n not in taken]
        free = [i for i, n in fresh if not _words(n) & used_words] or [i for i, _ in fresh]
        name_en, name_es = _name_pair(kind, rng.choice(free))
        taken.add(name_en)
        used_words |= _words(name_en)
        trait_en, trait_es = TRAITS[family][rng.randrange(len(TRAITS[family]))]
        story_en, story_es = STORIES[family][rng.randrange(len(STORIES[family]))]
        places.append(
            NotablePlace(
                kind=kind,
                group=group,
                name=LocalizedText(name_en, name_es),
                trait=LocalizedText(trait_en, trait_es),
                story=LocalizedText(story_en, story_es),
            )
        )
    return places


OPENING_EN = [
    "{name} is {a_kind}.",
    "Visitors will hear of {name}, {a_kind}.",
    "{A_kind} goes by the name of {name}.",
    "Then there is {name}, {a_kind}.",
    "{name}, {a_kind}, deserves a mention.",
]
OPENING_ES = [
    "{name} es {a_kind}.",
    "Cualquier visitante oirá hablar de {name}, {a_kind}.",
    "{A_kind} lleva el nombre de {name}.",
    "Otro nombre conocido es {name}, {a_kind}.",
    "{name}, {a_kind}, merece una mención.",
]
# Entries whose name already says what they are ("Shrine of ..."): the opening does not repeat it
NAMED_OPENING_EN = [
    "The {name} is a place of worship.",
    "Visitors will hear of the {name}.",
    "The {name} is a place the faithful know well.",
    "Then there is the {name}.",
    "The {name} deserves a mention.",
]
NAMED_OPENING_ES = [
    "{El} {name} es un lugar de culto.",
    "Cualquier visitante oirá hablar {del} {name}.",
    "{El} {name} es un lugar que los fieles conocen bien.",
    "Otro lugar conocido es {el} {name}.",
    "{El} {name} merece una mención.",
]
FEMININE_PREFIXES = ("Catedral", "Capilla")
OPENINGS = len(OPENING_EN)
# "Then there is ..." cannot open the section
FIRST_OPENINGS = (0, 1, 2, 4)


def _articles_es(name: str) -> dict[str, str]:
    """The article of a Spanish name that opens with its kind ("Templo de ...")."""
    if name.startswith(FEMININE_PREFIXES):
        return {"El": "La", "el": "la", "del": "de la"}
    return {"El": "El", "el": "el", "del": "del"}


def place_paragraph(place: NotablePlace, index: int, language: Language) -> str:
    """The paragraph of one place: its name and kind, its trait and its story."""
    en = language is Language.EN
    a_kind = ENTRIES[place.kind][1 if en else 2]
    if place.kind in PREFIXES:
        templates = NAMED_OPENING_EN if en else NAMED_OPENING_ES
    else:
        templates = OPENING_EN if en else OPENING_ES
    opening = templates[index % OPENINGS].format(
        name=place.name.get(language),
        a_kind=a_kind,
        A_kind=a_kind[0].upper() + a_kind[1:],
        **_articles_es(place.name.es),
    )
    return f"{opening} {place.trait.get(language)} {place.story.get(language)}"


def place_paragraphs(places: list[NotablePlace], language: Language) -> list[str]:
    """One paragraph per place. The first opening depends on the first name, without dice, so
    that settlements do not all introduce their places with the same sentences."""
    if not places:
        return []
    start = FIRST_OPENINGS[sum(map(ord, places[0].name.en)) % len(FIRST_OPENINGS)]
    return [place_paragraph(p, start + i, language) for i, p in enumerate(places)]
