"""More professions for the key characters (content version 11).

Until version 10 a role had one profession (the keeper of a smithy is a smith) or two. From
version 11 the person who holds the role may have another that fits it: the keeper of a smithy
is a smith, a farrier, a nailsmith or a toolsmith. The old profession is still the first option;
which one a person has is a stable hash of the settlement, the slot and the person
(``society_roles.alternative``), so no random stream is used and the data of a seed does not move
for the people who keep their old profession.

Each slot lists only the *other* professions, all marked as added in version 11 (the filter
``visible`` hides them from older versions). Both genders, both languages.
"""

from __future__ import annotations

from collections.abc import Sequence

from .content import PROFESSIONS_FROM, added, stable_pick, visible
from .society_roles import KEEPERS, LAW, LEADERSHIP, WORSHIP, Prof, p, p2


def alternative(today: Prof, alts: Sequence[Prof], key: str) -> Prof:
    """The profession of a person: ``today`` (the one of every older version) or, from content
    version 11, one of ``alts``, by a stable hash of ``key`` (the settlement, the slot and the
    person). Older versions see no alternative, so they always get ``today``."""
    return stable_pick([today, *visible(alts)], key)


def _new(*profs: Prof) -> tuple[Prof, ...]:
    return tuple(added(PROFESSIONS_FROM, x) for x in profs)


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
