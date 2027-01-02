"""Who holds the key roles of a settlement, from the labels of its tables.

Every label of every leadership, government and commander table, of every law enforcement
table, of every list of worship places and every kind of notable place has an explicit entry
here (the tests check that none is missing). A profession is stored with its feminine and
masculine forms in both languages, so the Spanish always agrees with the person.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from functools import cache

from ..i18n import LocalizedText
from ..pickers import stable_pick


@dataclass(frozen=True)
class Prof:
    """A profession in both genders: English and Spanish, masculine and feminine."""

    en_m: str
    en_f: str
    es_m: str
    es_f: str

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


# More professions for the key characters.
#
# The person who holds a role may have one of several professions that fit it: the keeper of a smithy
# is a smith, a farrier, a nailsmith or a toolsmith. The first one is the role's own; which one a
# person has is a stable hash of the settlement, the slot and the person (``alternative``), so no
# random stream is used.
#
# Each slot lists only the *other* professions, both genders, both languages.


def alternative(today: Prof, alts: Sequence[Prof], key: str) -> Prof:
    """The profession of a person: ``today`` (the role's own) or one of ``alts``, by a stable hash
    of ``key`` (the settlement, the slot and the person)."""
    return stable_pick([today, *alts], key)


def _new(*profs: Prof) -> tuple[Prof, ...]:
    return tuple(x for x in profs)


# -- keepers of the shops, services and places of notable places --------------------------------

_SMITH = _new(
    p("farrier", "herrador", "herradora"),
    p("nailsmith", "clavero", "clavera"),
    p("toolsmith", "forjador de herramientas", "forjadora de herramientas"),
)

_ARMOR = _new(
    p("helmet smith", "casquero", "casquera"),
    p("mail maker", "fabricante de cotas de malla"),
    p("plate smith", "forjador de placas", "forjadora de placas"),
)

_BANK = _new(
    p("money changer", "cambista"),
    p("treasurer", "tesorero", "tesorera"),
    p("ledger keeper", "llevador de cuentas", "llevadora de cuentas"),
)

_INN = _new(
    p("hosteler", "hostelero", "hostelera"),
    p2("landlord", "landlady", "dueño de la posada", "dueña de la posada"),
    p("steward", "administrador", "administradora"),
)

_COMPANY = _new(
    p("sergeant major", "sargento mayor"),
    p("recruiter", "reclutador", "reclutadora"),
    p("paymaster of the company", "pagador de la compañía", "pagadora de la compañía"),
)

_HEALER = _new(
    p("bonesetter", "componedor de huesos", "componedora de huesos"),
    p2("midwife", "midwife", "partero", "partera"),
    p("barber-surgeon", "cirujano barbero", "cirujana barbera"),
    p("infirmarian", "enfermero", "enfermera"),
)

_STABLE = _new(
    p("stable master", "jefe de cuadras", "jefa de cuadras"),
    p("horse trader", "tratante de caballos", "tratante de caballos"),
    p("horse breaker", "domador de caballos", "domadora de caballos"),
)

KEEPER_ALTS: dict[str, tuple[Prof, ...]] = {
    "Alchemist": _new(
        p("distiller", "destilador", "destiladora"),
        p("assayer", "ensayador", "ensayadora"),
        p("natural philosopher", "filósofo natural", "filósofa natural"),
    ),
    "Armor Smith": _ARMOR,
    "Armorer": _ARMOR,
    "Artificer": _new(
        p("clockmaker", "relojero", "relojera"),
        p("instrument maker", "fabricante de instrumentos"),
        p("inventor", "inventor", "inventora"),
    ),
    "Artist": _new(
        p("painter", "pintor", "pintora"),
        p("sculptor", "escultor", "escultora"),
        p("illuminator", "iluminador", "iluminadora"),
    ),
    "Baker": _new(
        p("pastry cook", "pastelero", "pastelera"),
        p("master baker", "maestro panadero", "maestra panadera"),
        p("oven keeper", "hornero", "hornera"),
    ),
    "Bank": _BANK,
    "Banking": _BANK,
    "Banking Houses": _BANK
    + _new(p("factor of the house", "factor de la casa", "factora de la casa")),
    "Blacksmith": _SMITH,
    "Blacksmiths": _SMITH,
    "Butcher": _new(
        p("pork butcher", "chacinero", "chacinera"),
        p("sausage maker", "salchichero", "salchichera"),
        p("master butcher", "maestro carnicero", "maestra carnicera"),
    ),
    "Carpenter": _new(
        p("joiner", "ensamblador", "ensambladora"),
        p("wheelwright", "carpintero de carros", "carpintera de carros"),
        p("cabinetmaker", "ebanista"),
    ),
    "Cooper": _new(
        p("cask maker", "barrilero", "barrilera"),
        p("vat maker", "tonelero de cubas", "tonelera de cubas"),
    ),
    "Herbalist": _new(
        p("herb gatherer", "recolector de hierbas", "recolectora de hierbas"),
        p("apothecary", "boticario", "boticaria"),
        p("poultice maker", "preparador de cataplasmas", "preparadora de cataplasmas"),
    ),
    "Jeweler": _new(
        p("goldsmith", "orfebre"),
        p("silversmith", "platero", "platera"),
        p("gem cutter", "lapidario", "lapidaria"),
        p("gem setter", "engastador", "engastadora"),
    ),
    "Leatherworker": _new(
        p("saddler", "guarnicionero", "guarnicionera"),
        p("bootmaker", "fabricante de botas"),
        p("harness maker", "arnesero", "arnesera"),
    ),
    "Library": _new(
        p("archivist", "archivero", "archivera"),
        p("bookbinder", "encuadernador", "encuadernadora"),
        p("cataloguer", "catalogador", "catalogadora"),
    ),
    "Mage Shop": _new(
        p("enchanter", "encantador", "encantadora"),
        p("charm seller", "vendedor de talismanes", "vendedora de talismanes"),
        p("dealer in arcane reagents", "tratante de ingredientes arcanos"),
    ),
    "Mage's Tower": _new(
        p("wizard", "hechicero", "hechicera"),
        p("tower scholar", "erudito de la torre", "erudita de la torre"),
        p("astronomer", "astrónomo", "astrónoma"),
    ),
    "Mason": _new(
        p("plasterer", "yesero", "yesera"),
        p("master builder", "maestro de obras", "maestra de obras"),
        p("tiler", "solador", "soladora"),
    ),
    "Potter": _new(
        p("tile maker", "tejero", "tejera"),
        p("brick maker", "ladrillero", "ladrillera"),
        p("glazer", "vidriador", "vidriadora"),
    ),
    "Scribe": _new(
        p("copyist", "copista"),
        p("notary", "notario", "notaria"),
        p("clerk", "escribano", "escribana"),
    ),
    "Tailor": _new(
        p("clothier", "pañero", "pañera"),
        p("hatter", "sombrerero", "sombrerera"),
        p("glover", "guantero", "guantera"),
        p2("dressmaker", "dressmaker", "modisto", "modista"),
    ),
    "Tavern": _new(
        p("alehouse keeper", "dueño de la cervecería", "dueña de la cervecería"),
        p("wine seller", "vinatero", "vinatera"),
        p("cellar master", "bodeguero", "bodeguera"),
    ),
    "Tinker": _new(
        p("pot mender", "remendón de ollas", "remendona de ollas"),
        p("pewterer", "estañador", "estañadora"),
        p("knife grinder", "afilador", "afiladora"),
        p("tinsmith", "hojalatero", "hojalatera"),
    ),
    "Weaver": _new(
        p("wool comber", "cardador", "cardadora"),
        p("linen weaver", "tejedor de lino", "tejedora de lino"),
        p("tapestry weaver", "tapicero", "tapicera"),
        p("fuller", "batanero", "batanera"),
    ),
    "Weaponsmith": _new(
        p("bladesmith", "forjador de espadas", "forjadora de espadas"),
        p("bowyer", "fabricante de arcos"),
        p("fletcher", "fabricante de flechas"),
        p("spear smith", "forjador de lanzas", "forjadora de lanzas"),
    ),
    "Caravan Master": _new(
        p("caravan guide", "guía de caravanas"),
        p("route master", "maestro de rutas", "maestra de rutas"),
        p("wagon master", "maestro de carretas", "maestra de carretas"),
    ),
    "Grand Inns": _INN,
    "Inn": _INN,
    "Lodging": _INN + _new(p("lodging keeper", "casero", "casera")),
    "Guard Companies": _COMPANY,
    "Guard Hire": _COMPANY,
    "Hired Blades": _COMPANY
    + _new(p("blade captain", "capitán de espadas", "capitana de espadas")),
    "Guides": _new(
        p("pathfinder", "explorador", "exploradora"),
        p("tracker", "rastreador", "rastreadora"),
        p("scout", "batidor", "batidora"),
    ),
    "Healer": _HEALER,
    "Healers": _HEALER,
    "Master Healers": _new(
        p("physician", "médico", "médica"),
        p("surgeon", "cirujano", "cirujana"),
        p("chief physician", "médico jefe", "médica jefa"),
    ),
    "Information Broker": _new(
        p("newsmonger", "vendedor de noticias", "vendedora de noticias"),
        p("fixer", "intermediario", "intermediaria"),
        p("go-between", "mediador", "mediadora"),
    ),
    "Mages Guild": _new(
        p("warden of the mages", "guardián del gremio de magos", "guardiana del gremio de magos"),
        p("lorekeeper of the mages", "archivero de los magos", "archivera de los magos"),
    ),
    "Miller": _new(
        p("flour merchant", "harinero", "harinera"),
        p("millwright", "constructor de molinos", "constructora de molinos"),
    ),
    "Moneylender": _new(
        p("pawnbroker", "prendero", "prendera"),
        p("usurer", "usurero", "usurera"),
    ),
    "Quartermaster": _new(
        p("supply master", "encargado de suministros", "encargada de suministros"),
        p("provisioner", "proveedor", "proveedora"),
        p("storekeeper", "almacenero", "almacenera"),
    ),
    "Stable": _STABLE,
    "Stables": _STABLE,
    "Thieves Den": _new(
        p("fence", "perista"),
        p("master thief", "maestro ladrón", "maestra ladrona"),
        p("smuggler", "contrabandista"),
    ),
}

# -- places of worship (also the keepers of the places that are worship) -------------------------

_SENIOR = _new(
    p("treasurer", "tesorero", "tesorera"),
    p("master of rites", "maestro de ritos", "maestra de ritos"),
    p("archdeacon", "arcediano", "arcediana"),
    p("sacristan", "sacristán", "sacristana"),
)

_SHRINE = _new(
    p("warden", "custodio", "custodia"),
    p("hermit", "ermitaño", "ermitaña"),
)

WORSHIP_ALTS: dict[str, tuple[Prof, ...]] = {
    "Temple": _new(
        p2("deacon", "deaconess", "diácono", "diaconisa"),
        p("cantor", "cantor", "cantora"),
        p("steward", "mayordomo", "mayordoma"),
    ),
    "Shrine": _SHRINE,
    "Shrines": _SHRINE,
    "Cult Location": _new(
        p("cult warden", "custodio del culto", "custodia del culto"),
        p("master of rites", "maestro de ritos", "maestra de ritos"),
        p("officiant", "oficiante"),
    ),
    "Altar": _new(
        p("altar warden", "custodio del altar", "custodia del altar"),
        p("sexton", "sacristán", "sacristana"),
        p("acolyte of the altar", "acólito del altar", "acólita del altar"),
    ),
    "Altars": _new(
        p("altar warden", "custodio de los altares", "custodia de los altares"),
        p("sexton", "sacristán", "sacristana"),
    ),
    "Sacred Grove": _new(
        p2("druid", "druid", "druida", "druidesa"),
        p("grove warden", "custodio de la arboleda", "custodia de la arboleda"),
        p("grove tender", "cuidador de la arboleda", "cuidadora de la arboleda"),
    ),
    "Sacred Site": _new(
        p("pilgrim guide", "guía de peregrinos"),
        p("site warden", "vigilante del lugar sagrado"),
        p(
            "keeper of the old stones",
            "guardián de las piedras antiguas",
            "guardiana de las piedras antiguas",
        ),
    ),
    "Sacred Sites": _new(
        p("pilgrim guide", "guía de peregrinos"),
        p("site warden", "vigilante de los lugares sagrados"),
    ),
    "Great Temple": _SENIOR,
    "Temple District": _SENIOR,
    "Sacred Temples": _SENIOR,
    "Cathedral": _new(
        p("dean", "deán", "deana"),
        p2("canon", "canon", "canónigo", "canonesa"),
        p2("bishop", "bishop", "obispo", "obispa"),
    ),
    "Grand Cathedral": _new(
        p("dean", "deán", "deana"),
        p2("archbishop", "archbishop", "arzobispo", "arzobispa"),
        p2("canon", "canon", "canónigo", "canonesa"),
    ),
    "Monastic Communities": _new(
        p("cellarer", "despensero", "despensera"),
        p("almoner", "limosnero", "limosnera"),
        p("novice master", "maestro de novicios", "maestra de novicias"),
    ),
    "Holy Orders": _new(
        p("preceptor", "preceptor", "preceptora"),
        p("commander of the order", "comendador de la orden", "comendadora de la orden"),
        p("master of the order", "maestre de la orden", "maestra de la orden"),
    ),
    "Chapel": _new(
        p("bell ringer", "campanero", "campanera"),
        p("lay reader", "lector", "lectora"),
        p("hedge priest", "cura rural"),
    ),
}

# The keepers of the places of worship use the alternatives of the worship place they stand for
for _kind, _prof in KEEPERS.items():
    if _kind not in KEEPER_ALTS:
        for _label, _worship in WORSHIP.items():
            if _worship is _prof:
                KEEPER_ALTS[_kind] = WORSHIP_ALTS[_kind if _kind in WORSHIP_ALTS else _label]
                break

# -- order: the law of a settlement ---------------------------------------------------------------

_CAPTAIN = _new(
    p("guard lieutenant", "teniente de la guardia"),
    p("gate captain", "capitán de la puerta", "capitana de la puerta"),
    p("watch commander", "comandante de la ronda"),
    p("master of arms", "maestro de armas", "maestra de armas"),
)

_MARSHAL = _new(
    p("provost", "preboste"),
    p("war marshal", "mariscal de guerra"),
    p("high warden", "alcaide mayor", "alcaidesa mayor"),
)

LAW_ALTS: dict[str, tuple[Prof, ...]] = {
    "Sheriff": _new(
        p("reeve", "corregidor", "corregidora"),
        p("justiciar", "justicia"),
        p("bailiff", "bailío", "bailía"),
    ),
    "Small guard": _CAPTAIN,
    "Well-equipped guard": _CAPTAIN,
    "Organized guard": _CAPTAIN,
    "Professional guard": _CAPTAIN,
    "Overwhelming presence": _MARSHAL,
    "Overwhelming": _MARSHAL,
    "Militia": _new(
        p("militia sergeant", "sargento de la milicia"),
        p("muster master", "jefe de la leva", "jefa de la leva"),
        p("militia drillmaster", "instructor de la milicia", "instructora de la milicia"),
    ),
    "Local watch": _new(
        p("watch corporal", "cabo de la ronda"),
        p("night warden", "vigilante nocturno", "vigilante nocturna"),
        p("watch master", "maestro de la ronda", "maestra de la ronda"),
    ),
    "Local guard": _new(
        p("guard corporal", "cabo de la guardia"),
        p("gate sergeant", "sargento de la puerta"),
        p("patrol leader", "jefe de patrulla", "jefa de patrulla"),
    ),
    "Weak": _new(
        p("warden", "celador", "celadora"),
        p("beadle", "alguacil menor"),
        p("constable's deputy", "ayudante del alguacil"),
    ),
    "Moderate": _new(
        p("watch lieutenant", "teniente de la ronda"),
        p("ward captain", "capitán de barrio", "capitana de barrio"),
        p("watch commander", "comandante de la ronda"),
    ),
    "Strong": _new(
        p("city guard lieutenant", "teniente de la guardia urbana"),
        p("warden of the gates", "guardián de las puertas", "guardiana de las puertas"),
        p("warden of the walls", "guardián de las murallas", "guardiana de las murallas"),
    ),
    "Extensive guard": _new(
        p("master of the guard", "maestre de la guardia", "maestra de la guardia"),
        p("guard commander", "comandante de la guardia"),
    ),
    "Professional city watch": _new(
        p("watch inspector", "inspector de la guardia", "inspectora de la guardia"),
        p(
            "master of the city watch",
            "maestro de la guardia urbana",
            "maestra de la guardia urbana",
        ),
    ),
    "Army garrison": _new(
        p("garrison governor", "gobernador de la guarnición", "gobernadora de la guarnición"),
        p("garrison colonel", "coronel de la guarnición", "coronela de la guarnición"),
    ),
    "Elite guard": _new(
        p("lieutenant of the elite guard", "teniente de la guardia de élite"),
        p("sworn guard commander", "comandante de la guardia jurada"),
    ),
    "Overwhelming military presence": _new(
        p("field marshal", "mariscal de campo"),
        p("army commander", "comandante del ejército"),
        p("quartermaster general", "intendente general"),
    ),
}

# What the officers of a fortification are (the law of a fortification and its council)
OFFICER_ALTS: tuple[Prof, ...] = _new(
    p("sergeant-at-arms", "sargento de armas"),
    p("lieutenant", "teniente"),
    p("ensign", "alférez"),
    p("siege engineer", "ingeniero de asedio", "ingeniera de asedio"),
    p("gate officer", "oficial de puertas"),
)

# -- leadership -----------------------------------------------------------------------------------

_ALDERMAN = _new(
    p2("alderman", "alderwoman", "regidor", "regidora"),
    p("burgher councillor", "concejal burgués", "concejala burguesa"),
    p("guild representative", "representante del gremio"),
)

_MAYOR = _new(
    p("burgomaster", "burgomaestre"),
    p("reeve", "corregidor", "corregidora"),
    p("chief magistrate", "magistrado principal", "magistrada principal"),
)

_KING = _new(
    p("regent", "regente"),
    p2("prince", "princess", "príncipe", "princesa"),
    p2("duke", "duchess", "duque", "duquesa"),
)

LEADERSHIP_ALTS: dict[str, tuple[Prof, ...]] = {
    "No leader": _new(
        p("senior factor", "factor principal", "factora principal"),
        p("market elder", "decano del mercado", "decana del mercado"),
    ),
    "Hereditary ruler": _new(
        p2("baron", "baroness", "barón", "baronesa"),
        p2("count", "countess", "conde", "condesa"),
        p("clan chief", "jefe de clan", "jefa de clan"),
    ),
    "Merchant prince": _new(
        p("caravan magnate", "magnate de las caravanas"),
        p("head of a trading house", "cabeza de casa comercial"),
        p2("wool baron", "wool baroness", "barón de la lana", "baronesa de la lana"),
    ),
    "Criminal/Underworld": _new(
        p("master of thieves", "maestro de ladrones", "maestra de ladrones"),
        p2("smuggler king", "smuggler queen", "rey del contrabando", "reina del contrabando"),
        p("gang leader", "jefe de banda", "jefa de banda"),
    ),
    "Oligarchy": _new(
        p("patrician", "patricio", "patricia"),
        p("magnate", "magnate"),
        p("elder burgher", "burgués principal", "burguesa principal"),
    ),
    "Local council": _ALDERMAN,
    "Council": _ALDERMAN,
    "Elected leader": _MAYOR,
    "Democracy": _MAYOR,
    "Cooperative": _new(
        p(
            "chair of the cooperative",
            "presidente de la cooperativa",
            "presidenta de la cooperativa",
        ),
        p(
            "treasurer of the cooperative",
            "tesorero de la cooperativa",
            "tesorera de la cooperativa",
        ),
    ),
    "Anarcho-syndicalist commune": _new(
        p("delegate of the commune", "delegado de la comuna", "delegada de la comuna"),
        p("moderator of the commune", "moderador de la comuna", "moderadora de la comuna"),
    ),
    "No formal leader": _new(
        p("old shepherd", "viejo pastor", "vieja pastora"),
        p("wise neighbour", "vecino sabio", "vecina sabia"),
        p("old smith", "viejo herrero", "vieja herrera"),
    ),
    "Hereditary elder": _new(
        p("head of the oldest family", "cabeza de la familia más antigua"),
        p("clan elder", "anciano del clan", "anciana del clan"),
        p2("patriarch", "matriarch", "patriarca", "matriarca"),
    ),
    "Council of elders": _new(
        p("elder of the hearth", "anciano del hogar", "anciana del hogar"),
        p(
            "keeper of the old ways",
            "guardián de las viejas costumbres",
            "guardiana de las viejas costumbres",
        ),
        p("speaker of the elders", "portavoz de los ancianos"),
    ),
    "Charismatic leader": _new(
        p("preacher", "predicador", "predicadora"),
        p("orator", "orador", "oradora"),
        p2("folk hero", "folk heroine", "héroe popular", "heroína popular"),
    ),
    "Local lord/lady": _new(
        p2("baron", "baroness", "barón", "baronesa"),
        p("squire", "hidalgo", "hidalga"),
        p2("lord of the manor", "lady of the manor", "señor del feudo", "señora del feudo"),
    ),
    "Monarchy": _KING,
    "Absolute Monarchy": _KING,
    "Constitutional Monarchy": _new(
        p("regent", "regente"),
        p2("prince", "princess", "príncipe", "princesa"),
    ),
    "Republic": _new(
        p("praetor", "pretor", "pretora"),
        p("first consul", "primer cónsul", "primera cónsul"),
    ),
    "Theocracy": _new(
        p("oracle", "oráculo"),
        p("pontiff", "pontífice"),
        p("hierophant", "hierofante"),
    ),
    "Autocracy": _new(
        p("tyrant", "tirano", "tirana"),
        p("usurper", "usurpador", "usurpadora"),
        p("warlord", "señor de la guerra", "señora de la guerra"),
    ),
    "Mixed": _new(
        p("justice", "juez", "jueza"),
        p("syndic", "síndico", "síndica"),
        p("prefect", "prefecto", "prefecta"),
    ),
    "Royal Republic": _new(
        p("high steward", "alto mayordomo", "alta mayordoma"),
        p("chancellor", "canciller"),
    ),
    "Representative Democracy": _new(
        p("speaker of the assembly", "portavoz de la asamblea"),
        p("chancellor", "canciller"),
    ),
    "Council of Houses": _new(
        p2("duke", "duchess", "duque", "duquesa"),
        p2("marquess", "marchioness", "marqués", "marquesa"),
    ),
    "Empire": _new(
        p2("high king", "high queen", "rey supremo", "reina suprema"),
        p("overlord", "soberano", "soberana"),
    ),
    "Military Commander": _new(
        p("captain-general", "capitán general", "capitana general"),
        p("fort commander", "comandante del fuerte"),
    ),
    "Local Noble": _new(
        p("keeper of the castle", "guardián del castillo", "guardiana del castillo"),
        p("seneschal", "senescal", "senescala"),
    ),
    "Mercenary Captain": _new(
        p("sellsword captain", "capitán de mercenarios", "capitana de mercenarios"),
        p("company commander", "jefe de la compañía", "jefa de la compañía"),
        p("free captain", "capitán libre", "capitana libre"),
    ),
    "Royal Officer": _new(
        p("crown captain", "capitán de la corona", "capitana de la corona"),
        p("royal castellan", "alcaide real", "alcaidesa real"),
    ),
    "Elder/Leader": _new(
        p("old campaigner", "viejo veterano", "vieja veterana"),
        p("war elder", "anciano de guerra", "anciana de guerra"),
    ),
    "Autonomous": _new(
        p("self-appointed captain", "capitán autoproclamado", "capitana autoproclamada"),
        p("outpost commander", "comandante de avanzada"),
    ),
}

# "Council" of a fortification (a council of officers)
FORTIFICATION_COUNCIL_ALTS: tuple[Prof, ...] = OFFICER_ALTS

# Every label of the tables that has a rule here must have a rule there (the tests check it)
assert set(LEADERSHIP_ALTS) <= set(LEADERSHIP)

assert set(LAW_ALTS) <= set(LAW)

assert set(KEEPER_ALTS) <= set(KEEPERS)

assert set(WORSHIP_ALTS) <= set(WORSHIP) | set(KEEPERS)


@cache
def professions() -> tuple[Prof, ...]:
    """Every profession of this module, to find the other gender of one that a person has."""
    found: list[Prof] = []
    todo: list[object] = list(globals().values())
    while todo:
        value = todo.pop(0)
        if isinstance(value, Prof):
            found.append(value)
        elif isinstance(value, Rule):
            todo.extend(value.professions)
        elif isinstance(value, dict):
            todo.extend(value.values())
        elif isinstance(value, (list, tuple)):
            todo.extend(value)
    return tuple(dict.fromkeys(found))
