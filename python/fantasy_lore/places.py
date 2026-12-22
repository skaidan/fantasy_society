"""Notable places: a few shops, services and worship places with a name, a trait and a story.

They are chosen only from the finished lists of the settlement (after the map has been
applied), so a map without a tavern never gets one. The choice uses a random stream of its own
(``derived_rng(seed, "places")``), never the dice, so no other field depends on it. The lore is
written from the stored data and draws nothing.
"""

import re
from collections.abc import Sequence

from .content import visible
from .dice import derived_rng
from .district_lore import ROLLED, district_paragraphs
from .i18n import Language, LocalizedText, district_name, upper_first
from .models import District, NotablePlace, Settlement, SettlementType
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
        return upper_first(en), upper_first(es)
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
        pool = [(i, _name_pair(kind, i)[0]) for i in range(len(visible(NAMES[family])))]
        # no repeated name, and if possible no word shared with a name already chosen
        fresh = [(i, n) for i, n in pool if n not in taken]
        free = [i for i, n in fresh if not _words(n) & used_words] or [i for i, _ in fresh]
        name_en, name_es = _name_pair(kind, rng.choice(free))
        taken.add(name_en)
        used_words |= _words(name_en)
        traits = visible(TRAITS[family])
        trait_en, trait_es = traits[rng.randrange(len(traits))]
        stories = visible(STORIES[family])
        story_en, story_es = stories[rng.randrange(len(stories))]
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
# "Then there is ..." cannot open the section
FIRST_OPENINGS = (0, 1, 2, 4)


def _articles_es(name: str) -> dict[str, str]:
    """The article of a Spanish name that opens with its kind ("Templo de ...")."""
    if name.startswith(FEMININE_PREFIXES):
        return {"El": "La", "el": "la", "del": "de la"}
    return {"El": "El", "el": "el", "del": "del"}


def place_ref(
    place: NotablePlace, language: Language, *, start: bool = False, of: bool = False
) -> str:
    """The name of a place inside a sentence: temples and shrines take their article, the
    others are titles ("The Drunken Stag", "El Caldero Azul") and stay as they are.

    With ``of`` the Spanish form follows "de": "del Altar de la Puerta Suave", but "de El
    Caldero Azul" (a title is never contracted). English ignores it ("of the Altar", "of The").
    """
    name = place.name.get(language)
    es = language is Language.ES
    if place.kind in PREFIXES:
        articles = _articles_es(name)
        article = "the" if not es else articles["del" if of else "el"]
        name = f"{article} {name}"
    elif of:
        name = f"de {name}" if es else name
    return upper_first(name) if start else name


# Where a place stands, said once in its own paragraph ({d} is the district with its article)
WHERE_EN = [
    "It stands in {d}.",
    "It lies in {d}.",
    "{D} is where it stands.",
    "It is in {d}.",
]
WHERE_ES = [
    "Está en {d}.",
    "Se encuentra en {d}.",
    "Se alza en {d}.",
    "Queda en {d}.",
]


def district_phrase(district: District, language: Language) -> str:
    """A district inside a sentence: rolled names take their article, a map's are bare."""
    name = district_name(district, language)
    if district.id is None and district.name in ROLLED:
        article = ROLLED[district.name][1]
        return f"the {name}" if language is Language.EN else f"{article.lower()} {name}"
    return name


def where_sentence(
    place: NotablePlace, index: int, districts: list[District], language: Language
) -> str:
    """The sentence that tells the district of a place, or nothing when it has none."""
    if place.district is None:
        return ""
    where = district_phrase(districts[place.district], language)
    templates: Sequence[str] = visible(WHERE_EN if language is Language.EN else WHERE_ES)
    return templates[index % len(templates)].format(d=where, D=upper_first(where))


def place_paragraph(
    place: NotablePlace,
    index: int,
    language: Language,
    districts: list[District] | None = None,
) -> str:
    """The paragraph of one place: its name and kind, where it stands (when the map says),
    its trait and its story."""
    en = language is Language.EN
    a_kind = ENTRIES[place.kind][1 if en else 2]
    if place.kind in PREFIXES:
        templates = NAMED_OPENING_EN if en else NAMED_OPENING_ES
    else:
        templates = OPENING_EN if en else OPENING_ES
    frames = visible(templates)
    opening = frames[index % len(frames)].format(
        name=place.name.get(language),
        a_kind=a_kind,
        A_kind=upper_first(a_kind),
        **_articles_es(place.name.es),
    )
    where = where_sentence(place, index, districts, language) if districts else ""
    parts = [opening, where, place.trait.get(language), place.story.get(language)]
    return " ".join(part for part in parts if part)


def place_paragraphs(
    places: list[NotablePlace], language: Language, districts: list[District] | None = None
) -> list[str]:
    """One paragraph per place. The first opening depends on the first name, without dice, so
    that settlements do not all introduce their places with the same sentences."""
    if not places:
        return []
    start = FIRST_OPENINGS[sum(map(ord, places[0].name.en)) % len(FIRST_OPENINGS)]
    return [place_paragraph(p, start + i, language, districts) for i, p in enumerate(places)]


# What a district paragraph adds for the places that stand there: the first, then the others
STAND_EN = [
    "{P} stands here.",
    "Here stands {P}.",
    "{P} is found here.",
    "You will find {P} here.",
]
ALSO_EN = [
    "{P} also stands here.",
    "In the same district stands {P}.",
    "{P} is here too.",
]
STAND_ES = [
    "{P} se alza aquí.",
    "Aquí se encuentra {P}.",
    "Aquí está {P}.",
    "En este distrito se encuentra {P}.",
]
ALSO_ES = [
    "También se alza aquí {P}.",
    "En el mismo distrito está {P}.",
    "Aquí está también {P}.",
]


def district_place_sentences(places: list[NotablePlace], language: Language, variant: int) -> str:
    """What a district paragraph says of the notable places in it: one sentence for each, with
    the variant counted (never rolled) so neighbouring districts do not read alike."""
    en = language is Language.EN
    stand, also = (STAND_EN, ALSO_EN) if en else (STAND_ES, ALSO_ES)
    first, more = visible(stand), visible(also)
    sentences = []
    for i, place in enumerate(places):
        templates: Sequence[str] = first if i == 0 else more
        template = templates[(variant + i) % len(templates)]
        ref = place_ref(place, language, start=template.startswith("{P}"))
        sentences.append(template.format(P=ref))
    return " ".join(sentences)


def districts_with_places(
    districts: list[District], language: Language, places: list[NotablePlace]
) -> list[str]:
    """One paragraph per district, with a sentence for each notable place that stands in it;
    a district with no place says nothing new."""
    paragraphs = district_paragraphs(districts, language)
    counted = 0
    for index in range(len(districts)):
        here = [p for p in places if p.district == index]
        if here:
            paragraphs[index] += " " + district_place_sentences(here, language, counted)
            counted += 1
    return paragraphs
