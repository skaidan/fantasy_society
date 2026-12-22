"""Who holds the key roles of a settlement, from the labels of its tables.

Every label of every leadership, government and commander table, of every law enforcement
table, of every list of worship places and every kind of notable place has an explicit entry
here (the tests check that none is missing). A profession is stored with its feminine and
masculine forms in both languages, so the Spanish always agrees with the person.
"""

from dataclasses import dataclass

from .i18n import LocalizedText


@dataclass(frozen=True)
class Prof:
    """A profession in both genders: English and Spanish, masculine and feminine."""

    en_m: str
    en_f: str
    es_m: str
    es_f: str
    since: int = 1  # the content version that added it (see ``content``)

    def text(self, gender: str) -> LocalizedText:
        """The profession of a person of ``gender`` (``"f"`` or ``"m"``)."""
        if gender == "f":
            return LocalizedText(self.en_f, self.es_f)
        return LocalizedText(self.en_m, self.es_m)


def p(en: str, es_m: str, es_f: str | None = None) -> Prof:
    """One English word for both genders; the Spanish one defaults to the same form."""
    return Prof(en, en, es_m, es_f if es_f is not None else es_m)


def p2(en_m: str, en_f: str, es_m: str, es_f: str) -> Prof:
    """Different words for each gender in both languages."""
    return Prof(en_m, en_f, es_m, es_f)


@dataclass(frozen=True)
class Rule:
    """A role: ``kind`` (``ruler``, ``council`` or ``informal`` for leadership), the
    professions it can take, the standings of a family that fits it (most likely first), the
    range of ages and the pools of traits that are specific to it."""

    kind: str
    professions: tuple[Prof, ...]
    standings: tuple[str, ...]
    ages: tuple[int, int] = (30, 68)
    tags: tuple[str, ...] = ()


def _r(kind, profs, standings, ages=(30, 68), tags=()):
    return Rule(kind, tuple(profs), tuple(standings), ages, tuple(tags))


LORD = p2("lord", "lady", "señor", "señora")
KING = p2("king", "queen", "rey", "reina")
MAYOR = p("mayor", "alcalde", "alcaldesa")
COUNCILLOR = p("councillor", "concejal", "concejala")
OLIGARCH = p("oligarch", "oligarca")
ELDER = p2("elder", "elder", "anciano", "anciana")
HIGH_PRIEST = p2("high priest", "high priestess", "sumo sacerdote", "suma sacerdotisa")
CAPTAIN_GUARD = p2(
    "captain of the guard",
    "captain of the guard",
    "capitán de la guardia",
    "capitana de la guardia",
)
MARSHAL = p2(
    "marshal of the guard",
    "marshal of the guard",
    "mariscal de la guardia",
    "mariscal de la guardia",
)

# Leadership of every settlement type: the label of the table -> the rule
LEADERSHIP: dict[str, Rule] = {
    # trading post
    "No leader": _r(
        "informal",
        [
            p("veteran trader", "comerciante veterano", "comerciante veterana"),
            p("old caravan hand", "viejo caravanero", "vieja caravanera"),
        ],
        ["common", "craft", "merchant"],
        (42, 70),
    ),
    "Hereditary ruler": _r("ruler", [LORD], ["noble", "merchant", "common"], (30, 70), ["ruler"]),
    "Merchant prince": _r(
        "ruler",
        [p("merchant prince", "magnate del comercio")],
        ["merchant", "noble"],
        (34, 68),
        ["ruler"],
    ),
    "Criminal/Underworld": _r(
        "ruler",
        [p("crime boss", "cabecilla del hampa")],
        ["poor", "common", "merchant"],
        (30, 65),
        ["ruler"],
    ),
    "Oligarchy": _r("council", [OLIGARCH], ["merchant", "noble", "craft"], (36, 70), ["ruler"]),
    "Local council": _r(
        "council", [COUNCILLOR], ["craft", "common", "merchant"], (34, 68), ["ruler"]
    ),
    "Elected leader": _r("ruler", [MAYOR], ["common", "craft", "merchant"], (32, 66), ["ruler"]),
    # only ever from a world (the form Anarchy); in no dice table
    "Cooperative": _r(
        "council",
        [p("steward of the cooperative", "gestor de la cooperativa", "gestora de la cooperativa")],
        ["common", "craft", "merchant"],
        (34, 66),
        ["ruler"],
    ),
    "Anarcho-syndicalist commune": _r(
        "informal",
        [p("spokesperson of the commune", "portavoz de la comuna")],
        ["common", "poor", "craft"],
        (34, 66),
    ),
    # village
    "No formal leader": _r(
        "informal",
        [
            p("respected neighbour", "vecino respetado", "vecina respetada"),
            p("old farmer", "viejo labrador", "vieja labradora"),
        ],
        ["common", "craft", "poor"],
        (45, 72),
    ),
    "Hereditary elder": _r(
        "ruler",
        [p("hereditary elder", "anciano de linaje", "anciana de linaje")],
        ["common", "craft", "noble"],
        (55, 78),
        ["ruler"],
    ),
    "Council of elders": _r("council", [ELDER], ["common", "craft"], (55, 78), ["ruler"]),
    "Charismatic leader": _r(
        "ruler",
        [p("charismatic leader", "líder carismático", "líder carismática")],
        ["common", "craft", "poor"],
        (28, 60),
        ["ruler"],
    ),
    # villa
    "Local lord/lady": _r("ruler", [LORD], ["noble", "merchant"], (30, 70), ["ruler"]),
    "Council": _r("council", [COUNCILLOR], ["craft", "merchant", "common"], (34, 68), ["ruler"]),
    # city governments
    "Monarchy": _r("ruler", [KING], ["noble"], (30, 70), ["ruler"]),
    "Republic": _r("ruler", [p("consul", "cónsul")], ["merchant", "noble"], (36, 68), ["ruler"]),
    "Theocracy": _r("ruler", [HIGH_PRIEST], ["common", "noble", "craft"], (40, 72), ["ruler"]),
    "Democracy": _r("ruler", [MAYOR], ["common", "craft", "merchant"], (34, 66), ["ruler"]),
    "Autocracy": _r(
        "ruler", [p("autocrat", "autócrata")], ["noble", "merchant", "common"], (34, 68), ["ruler"]
    ),
    "Mixed": _r(
        "council",
        [p("magistrate", "magistrado", "magistrada")],
        ["merchant", "noble", "craft"],
        (36, 68),
        ["ruler"],
    ),
    # capital governments
    "Absolute Monarchy": _r("ruler", [KING], ["noble"], (30, 70), ["ruler"]),
    "Constitutional Monarchy": _r(
        "ruler",
        [
            p2(
                "constitutional king",
                "constitutional queen",
                "rey constitucional",
                "reina constitucional",
            )
        ],
        ["noble"],
        (30, 70),
        ["ruler"],
    ),
    "Royal Republic": _r(
        "ruler",
        [p("first magistrate", "primer magistrado", "primera magistrada")],
        ["noble", "merchant"],
        (38, 68),
        ["ruler"],
    ),
    "Representative Democracy": _r(
        "ruler",
        [p("president of the assembly", "presidente de la asamblea", "presidenta de la asamblea")],
        ["merchant", "craft", "noble"],
        (36, 66),
        ["ruler"],
    ),
    "Council of Houses": _r(
        "council",
        [p("head of a noble house", "cabeza de casa noble")],
        ["noble"],
        (38, 70),
        ["ruler"],
    ),
    "Empire": _r(
        "ruler",
        [p2("emperor", "empress", "emperador", "emperatriz")],
        ["noble"],
        (34, 70),
        ["ruler"],
    ),
    # fortification commanders
    "Military Commander": _r(
        "ruler",
        [p("commander", "comandante")],
        ["common", "craft", "noble"],
        (36, 62),
        ["ruler", "soldier"],
    ),
    "Local Noble": _r(
        "ruler",
        [p2("castellan", "castellan", "alcaide", "alcaidesa")],
        ["noble"],
        (30, 66),
        ["ruler"],
    ),
    "Mercenary Captain": _r(
        "ruler",
        [p2("mercenary captain", "mercenary captain", "capitán mercenario", "capitana mercenaria")],
        ["common", "poor", "craft"],
        (30, 58),
        ["ruler", "soldier"],
    ),
    "Royal Officer": _r(
        "ruler",
        [p("royal officer", "oficial real")],
        ["noble", "merchant", "craft"],
        (32, 62),
        ["ruler", "soldier"],
    ),
    "Elder/Leader": _r(
        "ruler",
        [p("veteran leader", "líder veterano", "líder veterana")],
        ["common", "craft"],
        (50, 72),
        ["ruler", "soldier"],
    ),
    "Autonomous": _r(
        "ruler",
        [p("independent commander", "comandante independiente")],
        ["common", "craft", "poor"],
        (34, 62),
        ["ruler", "soldier"],
    ),
}

# "Council" of a fortification is a council of officers, not of citizens
FORTIFICATION_COUNCIL = _r(
    "council",
    [p("officer", "oficial")],
    ["common", "craft", "merchant"],
    (34, 62),
    ["ruler", "soldier"],
)

# Law enforcement: label -> rule; "None" has nobody
LAW: dict[str, Rule | None] = {
    "None": None,
    "Sheriff": _r("law", [p("sheriff", "alguacil")], ["common", "craft"], (30, 60), ["guard"]),
    "Small guard": _r("law", [CAPTAIN_GUARD], ["common", "craft"], (28, 56), ["guard"]),
    "Well-equipped guard": _r("law", [CAPTAIN_GUARD], ["common", "craft"], (28, 56), ["guard"]),
    "Overwhelming presence": _r(
        "law", [MARSHAL], ["common", "craft", "noble"], (34, 60), ["guard"]
    ),
    "Militia": _r(
        "law",
        [
            p2(
                "militia captain",
                "militia captain",
                "capitán de la milicia",
                "capitana de la milicia",
            )
        ],
        ["common", "craft", "poor"],
        (26, 58),
        ["guard"],
    ),
    "Local watch": _r(
        "law",
        [p("watch sergeant", "sargento de la ronda")],
        ["common", "craft"],
        (26, 54),
        ["guard"],
    ),
    "Organized guard": _r("law", [CAPTAIN_GUARD], ["common", "craft"], (28, 56), ["guard"]),
    "Local guard": _r(
        "law",
        [p("guard sergeant", "sargento de la guardia")],
        ["common", "craft"],
        (26, 54),
        ["guard"],
    ),
    "Professional guard": _r("law", [CAPTAIN_GUARD], ["common", "craft"], (28, 56), ["guard"]),
    "Weak": _r(
        "law", [p("constable", "alguacil")], ["common", "poor", "craft"], (26, 54), ["guard"]
    ),
    "Moderate": _r(
        "law",
        [
            p2(
                "captain of the watch",
                "captain of the watch",
                "capitán de la ronda",
                "capitana de la ronda",
            )
        ],
        ["common", "craft"],
        (28, 56),
        ["guard"],
    ),
    "Strong": _r(
        "law",
        [
            p2(
                "captain of the city guard",
                "captain of the city guard",
                "capitán de la guardia urbana",
                "capitana de la guardia urbana",
            )
        ],
        ["common", "craft", "merchant"],
        (30, 58),
        ["guard"],
    ),
    "Overwhelming": _r("law", [MARSHAL], ["common", "craft", "noble"], (34, 60), ["guard"]),
    "Extensive guard": _r(
        "law",
        [
            p2(
                "high captain of the guard",
                "high captain of the guard",
                "capitán general de la guardia",
                "capitana general de la guardia",
            )
        ],
        ["craft", "noble", "common"],
        (34, 60),
        ["guard"],
    ),
    "Professional city watch": _r(
        "law",
        [p("commander of the city watch", "comandante de la guardia urbana")],
        ["common", "craft"],
        (32, 58),
        ["guard"],
    ),
    "Army garrison": _r(
        "law",
        [p("garrison general", "general de la guarnición")],
        ["noble", "craft", "common"],
        (38, 64),
        ["guard", "soldier"],
    ),
    "Elite guard": _r(
        "law",
        [
            p2(
                "captain of the elite guard",
                "captain of the elite guard",
                "capitán de la guardia de élite",
                "capitana de la guardia de élite",
            )
        ],
        ["noble", "craft"],
        (32, 56),
        ["guard"],
    ),
    "Overwhelming military presence": _r(
        "law",
        [
            p2(
                "marshal of the army",
                "marshal of the army",
                "mariscal del ejército",
                "mariscal del ejército",
            )
        ],
        ["noble", "craft"],
        (38, 64),
        ["guard", "soldier"],
    ),
}

# In a fortification law_enforcement is empty: an officer under the commander keeps order
FORTIFICATION_OFFICER = _r(
    "officer",
    [p("garrison officer", "oficial de la guarnición")],
    ["common", "craft", "noble"],
    (26, 54),
    ["soldier"],
)

# Who leads worship, from the first place of worship of the settlement
WORSHIP: dict[str, Prof] = {
    "Temple": p2("priest", "priestess", "sacerdote", "sacerdotisa"),
    "Shrine": p2(
        "keeper of the shrine",
        "keeper of the shrine",
        "guardián del santuario",
        "guardiana del santuario",
    ),
    "Cult Location": p2(
        "keeper of the cult site",
        "keeper of the cult site",
        "guardián del lugar de culto",
        "guardiana del lugar de culto",
    ),
    "Altar": p2(
        "keeper of the altar", "keeper of the altar", "guardián del altar", "guardiana del altar"
    ),
    "Sacred Grove": p2(
        "keeper of the grove",
        "keeper of the grove",
        "guardián de la arboleda",
        "guardiana de la arboleda",
    ),
    "Sacred Site": p2(
        "keeper of the sacred site",
        "keeper of the sacred site",
        "guardián del lugar sagrado",
        "guardiana del lugar sagrado",
    ),
    "Great Temple": p2(
        "senior priest", "senior priestess", "sacerdote principal", "sacerdotisa principal"
    ),
    "Cathedral": p2("prelate", "prelate", "prelado", "prelada"),
    "Grand Cathedral": p2("prelate", "prelate", "prelado", "prelada"),
    "Shrines": p2(
        "keeper of the shrines",
        "keeper of the shrines",
        "guardián de los santuarios",
        "guardiana de los santuarios",
    ),
    "Altars": p2(
        "keeper of the altars",
        "keeper of the altars",
        "guardián de los altares",
        "guardiana de los altares",
    ),
    "Sacred Sites": p2(
        "keeper of the sacred sites",
        "keeper of the sacred sites",
        "guardián de los lugares sagrados",
        "guardiana de los lugares sagrados",
    ),
    "Temple District": p2(
        "senior priest", "senior priestess", "sacerdote principal", "sacerdotisa principal"
    ),
    "Sacred Temples": p2(
        "senior priest", "senior priestess", "sacerdote principal", "sacerdotisa principal"
    ),
    "Monastic Communities": p2("abbot", "abbess", "abad", "abadesa"),
    "Holy Orders": p2("prior", "prioress", "prior", "priora"),
    "Chapel": p2("chaplain", "chaplain", "capellán", "capellana"),
}
WORSHIP_STANDINGS = ("common", "craft", "noble")
WORSHIP_AGES = (30, 72)


def _k(en_m, en_f, es_m, es_f):
    return p2(en_m, en_f, es_m, es_f)


# Who runs a notable place, by the entry it comes from (every key of ``places.ENTRIES``)
KEEPERS: dict[str, Prof] = {
    "Alchemist": p("alchemist", "alquimista"),
    "Armor Smith": p("armorer", "armero", "armera"),
    "Artificer": p("artificer", "artífice"),
    "Artist": p("artist", "artista"),
    "Baker": p("baker", "panadero", "panadera"),
    "Bank": p("banker", "banquero", "banquera"),
    "Blacksmith": p("smith", "herrero", "herrera"),
    "Butcher": p("butcher", "carnicero", "carnicera"),
    "Carpenter": p("carpenter", "carpintero", "carpintera"),
    "Cooper": p("cooper", "tonelero", "tonelera"),
    "Herbalist": p("herbalist", "herbolario", "herbolaria"),
    "Jeweler": p("jeweler", "joyero", "joyera"),
    "Leatherworker": p("leatherworker", "talabartero", "talabartera"),
    "Library": p("librarian", "bibliotecario", "bibliotecaria"),
    "Mage Shop": p("mage", "mago", "maga"),
    "Mage's Tower": p("tower mage", "mago de la torre", "maga de la torre"),
    "Mason": p("mason", "albañil"),
    "Potter": p("potter", "alfarero", "alfarera"),
    "Scribe": p("scribe", "escriba"),
    "Tailor": p("tailor", "sastre", "sastra"),
    "Tavern": p("tavern keeper", "tabernero", "tabernera"),
    "Tinker": p("tinker", "calderero", "calderera"),
    "Weaver": p("weaver", "tejedor", "tejedora"),
    "Weaponsmith": p("weaponsmith", "forjador de armas", "forjadora de armas"),
    "Armorer": p("armorer", "armero", "armera"),
    "Banking": p("banker", "banquero", "banquera"),
    "Banking Houses": p("banker", "banquero", "banquera"),
    "Blacksmiths": p("smith", "herrero", "herrera"),
    "Caravan Master": p("caravan master", "maestro de caravanas", "maestra de caravanas"),
    "Grand Inns": p("innkeeper", "posadero", "posadera"),
    "Guard Companies": p("company captain", "capitán de compañía", "capitana de compañía"),
    "Guard Hire": p("company captain", "capitán de compañía", "capitana de compañía"),
    "Guides": p("guide", "guía"),
    "Healer": p("healer", "curandero", "curandera"),
    "Healers": p("healer", "curandero", "curandera"),
    "Hired Blades": p("company captain", "capitán de compañía", "capitana de compañía"),
    "Information Broker": p(
        "information broker", "corredor de información", "corredora de información"
    ),
    "Inn": p("innkeeper", "posadero", "posadera"),
    "Lodging": p("innkeeper", "posadero", "posadera"),
    "Mages Guild": p(
        "guildmaster of the mages", "maestro del gremio de magos", "maestra del gremio de magos"
    ),
    "Master Healers": p("master healer", "maestro curandero", "maestra curandera"),
    "Miller": p("miller", "molinero", "molinera"),
    "Moneylender": p("moneylender", "prestamista"),
    "Quartermaster": p("quartermaster", "intendente"),
    "Stable": p("ostler", "encargado de las cuadras", "encargada de las cuadras"),
    "Stables": p("ostler", "encargado de las cuadras", "encargada de las cuadras"),
    "Thieves Den": p("den keeper", "dueño de la guarida", "dueña de la guarida"),
    "Altar": WORSHIP["Altar"],
    "Altars": WORSHIP["Altar"],
    "Cathedral": WORSHIP["Cathedral"],
    "Chapel": WORSHIP["Chapel"],
    "Cult Location": WORSHIP["Cult Location"],
    "Grand Cathedral": WORSHIP["Grand Cathedral"],
    "Great Temple": WORSHIP["Great Temple"],
    "Sacred Grove": WORSHIP["Sacred Grove"],
    "Sacred Site": WORSHIP["Sacred Site"],
    "Sacred Sites": WORSHIP["Sacred Site"],
    "Sacred Temples": WORSHIP["Sacred Temples"],
    "Shrine": WORSHIP["Shrine"],
    "Shrines": WORSHIP["Shrine"],
    "Temple": WORSHIP["Temple"],
}

# By family of place: standings of the family (most likely first), ages and pools of traits
FAMILY_RULES: dict[str, tuple[tuple[str, ...], tuple[int, int], tuple[str, ...]]] = {
    "tavern": (("craft", "common"), (26, 64), ("trader",)),
    "inn": (("craft", "common", "merchant"), (28, 66), ("trader",)),
    "smith": (("craft", "common"), (24, 62), ("trader",)),
    "healer": (("craft", "common", "poor"), (28, 70), ("healer",)),
    "temple": (("common", "craft", "poor"), (30, 72), ("priest",)),
    "shrine": (("common", "poor", "craft"), (26, 74), ("priest",)),
    "grove": (("common", "poor", "craft"), (28, 74), ("priest",)),
    "bank": (("merchant", "noble", "craft"), (32, 68), ("trader",)),
    "scribe": (("craft", "merchant", "common"), (26, 66), ()),
    "library": (("craft", "merchant", "common"), (28, 72), ()),
    "mage": (("merchant", "craft", "noble"), (28, 72), ()),
    "stables": (("common", "craft", "poor"), (22, 62), ("trader",)),
    "travel": (("merchant", "craft", "common"), (28, 64), ("trader",)),
    "food": (("craft", "common"), (24, 64), ("trader",)),
    "stores": (("common", "craft"), (28, 62), ("trader",)),
    "craft": (("craft", "common", "merchant"), (24, 66), ("trader",)),
    "guards": (("common", "craft", "poor"), (28, 58), ("guard",)),
    "intrigue": (("poor", "common", "merchant"), (28, 66), ()),
}
