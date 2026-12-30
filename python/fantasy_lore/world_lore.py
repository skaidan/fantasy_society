"""The world around a burg in words: a paragraph for the lore, the WORLD section of the full
report, the faith of the places of worship and the rumours about the neighbouring states.

Nothing here draws dice. Every proper name comes from the user's own Azgaar file, so it stays as
given (it is never translated) and the renderers escape it. A part the world does not carry is
left out of the sentence. See ``docs/AZGAAR_MAPPINGS.md``.
"""

from .content import settlement_key
from .i18n import Language, join_en, join_es, upper_first
from .models import NotablePlace, Settlement
from .report import Fields, Section
from .world_info import ProfileWorld, WorldNearby
from .world_more import say, world_key
from .world_sheet_lore import sheet_rows, sheet_sentences
from .world_tables import HOOK_BY_RELATION

HEADING = {Language.EN: "WORLD", Language.ES: "MUNDO"}

# Azgaar's name of a biome -> how each language says "the land around it is ..."
BIOME_EN = {
    "Marine": "sea", "Hot desert": "hot desert", "Cold desert": "cold desert",
    "Savanna": "savanna", "Grassland": "grassland",
    "Tropical seasonal forest": "tropical seasonal forest",
    "Temperate deciduous forest": "temperate deciduous forest",
    "Tropical rainforest": "tropical rainforest", "Temperate rainforest": "temperate rainforest",
    "Taiga": "taiga", "Tundra": "tundra", "Glacier": "glacier", "Wetland": "wetland",
}  # fmt: skip
BIOME_ES = {
    "Marine": "mar", "Hot desert": "desierto cálido", "Cold desert": "desierto frío",
    "Savanna": "sabana", "Grassland": "pradera",
    "Tropical seasonal forest": "bosque tropical estacional",
    "Temperate deciduous forest": "bosque caducifolio templado",
    "Tropical rainforest": "selva tropical", "Temperate rainforest": "selva templada",
    "Taiga": "taiga", "Tundra": "tundra", "Glacier": "glaciar", "Wetland": "humedal",
}  # fmt: skip
# The forms of a state Azgaar has; any other word stays as given
FORM_ES = {
    "Monarchy": "monarquía", "Republic": "república", "Union": "unión",
    "Theocracy": "teocracia", "Anarchy": "anarquía",
}  # fmt: skip
# Azgaar's default titles of a state and its words for a religion; one the user wrote stays as it is
TITLE_ES = {
    "Duchy": "ducado", "Grand Duchy": "gran ducado", "Principality": "principado",
    "Kingdom": "reino", "Empire": "imperio", "Marches": "marcas", "Dominion": "dominio",
    "Protectorate": "protectorado", "Tsardom": "zarato", "Khaganate": "kanato",
    "Shogunate": "sogunato", "Caliphate": "califato", "Emirate": "emirato",
    "Despotate": "despotado", "Ulus": "ulus", "Horde": "horda", "Satrapy": "satrapía",
    "Beylik": "beylicato", "Republic": "república", "Federation": "federación",
    "Trade Company": "compañía comercial", "Most Serene Republic": "serenísima república",
    "Oligarchy": "oligarquía", "Tetrarchy": "tetrarquía", "Triumvirate": "triunvirato",
    "Diarchy": "diarquía", "Junta": "junta", "Free City": "ciudad libre", "City-state": "ciudad-estado",
    "Union": "unión", "League": "liga", "Confederation": "confederación",
    "United Kingdom": "reino unido", "United Republic": "república unida",
    "United Provinces": "provincias unidas", "Commonwealth": "mancomunidad",
    "Heptarchy": "heptarquía", "Theocracy": "teocracia", "Brotherhood": "hermandad",
    "Thearchy": "tearquía", "See": "sede", "Holy State": "estado sagrado",
    "Free Territory": "territorio libre", "Council": "consejo", "Commune": "comuna",
    "Community": "comunidad",
}  # fmt: skip
RELIGION_ES = {
    "Folk": "popular", "Organized": "organizada", "Cult": "culto", "Heresy": "herejía",
    "Shamanism": "chamanismo", "Animism": "animismo", "Polytheism": "politeísmo",
    "Ancestor Worship": "culto a los antepasados", "Nature Worship": "culto a la naturaleza",
    "Totemism": "totemismo", "Monotheism": "monoteísmo", "Dualism": "dualismo",
    "Pantheism": "panteísmo", "Non-theism": "no teísmo", "Dark Cult": "culto oscuro",
    "Sect": "secta", "Syncretism": "sincretismo", "Deism": "deísmo", "Henotheism": "henoteísmo",
}  # fmt: skip
# What the burg's state is to a neighbour (Azgaar's diplomacy), in the report
RELATION_EN = {
    "Ally": "ally", "Friendly": "friendly", "Neutral": "neutral", "Suspicion": "suspicion",
    "Enemy": "enemy", "Unknown": "unknown", "Rival": "rival", "Vassal": "vassal of",
    "Suzerain": "suzerain of",
}  # fmt: skip
RELATION_ES = {
    "Ally": "alianza", "Friendly": "buenas relaciones", "Neutral": "neutralidad",
    "Suspicion": "recelo", "Enemy": "guerra", "Unknown": "sin trato", "Rival": "rivalidad",
    "Vassal": "vasallaje", "Suzerain": "señorío",
}  # fmt: skip
# The sentence about the neighbours of the lore, by relation: what the state does to them
STATE_EN = {
    "Ally": "allied with", "Friendly": "on friendly terms with", "Suspicion": "wary of",
    "Rival": "a rival of", "Enemy": "at war with", "Vassal": "a vassal of",
    "Suzerain": "suzerain over",
}  # fmt: skip
STATE_ES = {
    "Ally": "mantiene una alianza con", "Friendly": "tiene buenas relaciones con",
    "Suspicion": "desconfía de", "Rival": "es rival de", "Enemy": "está en guerra con",
    "Vassal": "rinde vasallaje a", "Suzerain": "ejerce el señorío sobre",
}  # fmt: skip
# Where a nearby burg lies, as "to the ..." / "al ...", and what joins the two
DIRECTION_EN = {
    "N": "north", "NE": "north-east", "E": "east", "SE": "south-east", "S": "south",
    "SW": "south-west", "W": "west", "NW": "north-west",
}  # fmt: skip
DIRECTION_ES = {
    "N": "norte", "NE": "noreste", "E": "este", "SE": "sureste", "S": "sur",
    "SW": "suroeste", "W": "oeste", "NW": "noroeste",
}  # fmt: skip
ROUTE_EN = {"road": "by road", "trail": "by a trail", "sea": "by sea"}
ROUTE_ES = {"road": "por camino", "trail": "por un sendero", "sea": "por mar"}
# The words of the burg groups of Azgaar; a group the user made stays as it is
GROUP_EN = {
    "capital": "capital", "city": "city", "town": "town", "village": "village", "hamlet": "hamlet",
    "fort": "fort", "trading_post": "trading post", "caravanserai": "caravanserai",
    "monastery": "monastery",
}  # fmt: skip
GROUP_ES = {
    "capital": "capital", "city": "ciudad", "town": "villa", "village": "aldea", "hamlet": "caserío",
    "fort": "fuerte", "trading_post": "puesto comercial", "caravanserai": "caravasar",
    "monastery": "monasterio",
}  # fmt: skip
# How many nearby burgs the sentence of the lore names (the report row has them all)
LORE_NEARBY = 3

RELATION_ORDER = ("Ally", "Friendly", "Suspicion", "Rival", "Enemy", "Vassal", "Suzerain")


def biome_name(world: ProfileWorld, language: Language) -> str | None:
    if world.biome is None:
        return None
    table = BIOME_EN if language is Language.EN else BIOME_ES
    return table.get(world.biome, world.biome)


def form_name(form: str, language: Language) -> str:
    return form.lower() if language is Language.EN else FORM_ES.get(form, form.lower())


def title_name(title: str, language: Language) -> str:
    """The title of a state (``Kingdom``); English keeps the file's word."""
    return title if language is Language.EN else TITLE_ES.get(title, title)


def religion_word(word: str, language: Language) -> str:
    """The type or form of a religion, however its capitals are written."""
    if language is Language.EN:
        return word
    return next((es for en, es in RELIGION_ES.items() if en.lower() == word.lower()), word)


def _state_sentence(s: Settlement, w: ProfileWorld, language: Language) -> str:
    state = w.state
    if state is None:
        return ""
    full = state.full_name or state.name
    slot = "world_lore:_state_sentence:" + ("1" if w.capital_of_state else "2")
    return say(slot, settlement_key(s), language, name=s.name, full=full)


def _land_sentence(w: ProfileWorld, language: Language, key: str | None = None) -> str:
    parts = []
    en = language is Language.EN
    key = key or world_key(w)
    if w.province is not None:
        full = w.province.full_name or w.province.name
        parts.append(say("world_lore:_land_sentence:1", key, language, full=full))
    biome = biome_name(w, language)
    if biome is not None:
        parts.append(say("world_lore:_land_sentence:2", key, language, biome=biome))
    if not parts:
        return ""
    text = ", and ".join(parts) if en else ", y ".join(parts)
    return upper_first(text) + "."


def _people_sentence(w: ProfileWorld, language: Language, key: str | None = None) -> str:
    en = language is Language.EN
    key = key or world_key(w)
    parts = []
    if w.culture is not None:
        parts.append(say("world_lore:_people_sentence:1", key, language, culture=w.culture))
    r = w.religion
    if r is not None:
        faith = say("world_lore:_people_sentence:2", key, language, religion=r.name)
        if r.deity:
            faith += say("world_lore:_people_sentence:3", key, language, deity=r.deity)
        parts.append(faith)
    if not parts:
        return ""
    text = ", and ".join(parts) if en else ", y ".join(parts)
    return upper_first(text) + "."


def relations_clauses(w: ProfileWorld, language: Language, key: str | None = None) -> str:
    """What the burg's state is to its neighbours, as one clause ("allied with A and wary of B");
    empty without a state or without a relation worth telling (neutral and unknown are left out)."""
    if w.state is None or not w.neighbours:
        return ""
    en = language is Language.EN
    join = join_en if en else join_es
    key = key or world_key(w)
    clauses = []
    for relation in RELATION_ORDER:
        names = [n.name for n in w.neighbours if n.relation == relation]
        if names:
            what = say(f"world_lore:relations_clauses:{relation}", key, language)
            clauses.append(f"{what} {join(names)}")
    return join(clauses) if clauses else ""


def _neighbours_sentence(w: ProfileWorld, language: Language, key: str | None = None) -> str:
    key = key or world_key(w)
    clauses = relations_clauses(w, language, key)
    if not clauses or w.state is None:
        return ""
    return say(
        "world_lore:_neighbours_sentence:1", key, language, state=w.state.name, clauses=clauses
    )


def distance_text(value: float, language: Language) -> str:
    """A distance as people say it: whole above ten, one decimal below; "1,200" / "1.200"."""
    number = round(value) if value >= 10 else round(value, 1)
    text = f"{number:,}".replace(",", ".") if language is Language.ES else f"{number:,}"
    return text[:-2] if text.endswith(".0") else text


def nearby_where(n: WorldNearby, language: Language) -> str:
    """ "110 km to the north-west, by road" / "a 110 km al noroeste, por camino"."""
    en = language is Language.EN
    point = (DIRECTION_EN if en else DIRECTION_ES)[n.direction]
    where = f"to the {point}" if en else f"al {point}"
    if n.distance is not None and n.unit is not None:
        far = distance_text(n.distance, language)
        where = f"{far} {n.unit} {where}" if en else f"a {far} {n.unit} {where}"
    if n.by is not None:
        where += ", " + (ROUTE_EN if en else ROUTE_ES)[n.by]
    return where


def _nearby_sentence(w: ProfileWorld, language: Language, key: str | None = None) -> str:
    near = w.nearby[:LORE_NEARBY]
    if not near:
        return ""
    en = language is Language.EN
    items = [f"{n.name} ({nearby_where(n, language)})" for n in near]
    lead = say(
        "world_lore:_nearby_sentence:" + ("1" if len(items) == 1 else "2"),
        key or world_key(w),
        language,
    )
    return f"{lead} {join_en(items) if en else join_es(items)}."


def group_word(group: str, language: Language) -> str:
    key = group.strip().lower().replace(" ", "_").replace("-", "_")
    table = GROUP_EN if language is Language.EN else GROUP_ES
    return table.get(key, group)


def _nearby_row(w: ProfileWorld, language: Language) -> str:
    items = []
    for n in w.nearby:
        about = ", ".join(
            x for x in (group_word(n.group, language) if n.group else "", n.state) if x
        )
        where = nearby_where(n, language)
        items.append(f"{n.name} ({about}; {where})" if about else f"{n.name} ({where})")
    return "; ".join(items)


def world_paragraph(s: Settlement, language: Language) -> str:
    """The paragraph for the lore; empty without a world (or when it says nothing to tell)."""
    w = s.world
    if w is None:
        return ""
    key = settlement_key(s)
    parts = [
        _state_sentence(s, w, language),
        _land_sentence(w, language, key),
        _people_sentence(w, language, key),
        _neighbours_sentence(w, language, key),
        _nearby_sentence(w, language, key),
        *sheet_sentences(s, language),
    ]
    return " ".join(p for p in parts if p)


# -- the full report ---------------------------------------------------------------------------

LABELS = {
    Language.EN: {
        "state": "State", "form": "Form of government", "province": "Province",
        "culture": "Culture", "religion": "Religion", "deity": "Deity", "biome": "Biome",
        "neighbours": "Neighbours", "group": "Burg group", "nearby": "Nearby places",
    },
    Language.ES: {
        "state": "Estado", "form": "Forma de gobierno", "province": "Provincia",
        "culture": "Cultura", "religion": "Religión", "deity": "Deidad", "biome": "Bioma",
        "neighbours": "Vecinos", "group": "Grupo del burgo", "nearby": "Poblaciones cercanas",
    },
}  # fmt: skip


def world_report_section(s: Settlement, language: Language) -> Section | None:
    """The WORLD / MUNDO section of the full report; ``None`` without a world."""
    w = s.world
    if w is None:
        return None
    label = LABELS[language]
    en = language is Language.EN
    rows: list[tuple[str, str]] = []
    if w.group:
        rows.append((label["group"], group_word(w.group, language)))
    if w.state is not None:
        rows.append((label["state"], w.state.full_name or w.state.name))
        form = w.state.form
        if form and w.state.form_name and w.state.form_name.lower() != form.lower():
            title = title_name(w.state.form_name, language)
            rows.append((label["form"], f"{form_name(form, language)} ({title})"))
        elif form or w.state.form_name:
            alone = title_name(w.state.form_name or "", language)
            rows.append((label["form"], form_name(form, language) if form else alone))
    if w.province is not None:
        rows.append((label["province"], w.province.full_name or w.province.name))
    if w.culture is not None:
        rows.append((label["culture"], w.culture))
    if w.religion is not None:
        words = (religion_word(x, language) for x in (w.religion.type, w.religion.form) if x)
        kind = ", ".join(dict.fromkeys(words))
        rows.append((label["religion"], f"{w.religion.name} ({kind})" if kind else w.religion.name))
        if w.religion.deity:
            rows.append((label["deity"], w.religion.deity))
    biome = biome_name(w, language)
    if biome is not None:
        rows.append((label["biome"], biome))
    relations = RELATION_EN if en else RELATION_ES
    if w.neighbours:
        rows.append(
            (
                label["neighbours"],
                "; ".join(f"{n.name} ({relations[n.relation]})" for n in w.neighbours),
            )
        )
    if w.nearby:
        rows.append((label["nearby"], _nearby_row(w, language)))
    rows += sheet_rows(w, language)
    if not rows:
        return None
    return Section(HEADING[language], (Fields(tuple(rows), "plain4"),))


# -- the faith of the places of worship ----------------------------------------------------------


def faith_sentence(w: ProfileWorld, language: Language, key: str | None = None) -> str:
    """The sentence a place of worship adds to its story, or empty without a religion."""
    r = w.religion
    if r is None:
        return ""
    key = key or world_key(w)
    text = say("world_lore:faith_sentence:1", key, language, religion=r.name)
    if r.deity:
        text += say("world_lore:faith_sentence:2", key, language, deity=r.deity)
    return text + "."


def add_faith(s: Settlement, places: list[NotablePlace]) -> None:
    """Tell the faith of the world in the story of each notable place of worship (in place)."""
    if s.world is None or s.world.religion is None:
        return
    for place in places:
        if place.group != "worship":
            continue
        en = faith_sentence(s.world, Language.EN, settlement_key(s))
        es = faith_sentence(s.world, Language.ES, settlement_key(s))
        place.story = type(place.story)(f"{place.story.en} {en}", f"{place.story.es} {es}")


def faction_kind(s: Settlement, kind: str, phrase: str, language: Language) -> str:
    """The phrase of a faction's kind; a religious order names the faith of the world."""
    if kind != "temple" or s.world is None or s.world.religion is None:
        return phrase
    name = s.world.religion.name
    return f"{phrase} of {name}" if language is Language.EN else f"{phrase} de {name}"


def neighbours_of(w: ProfileWorld | None, hook: str) -> list[str]:
    """The names of the neighbours whose relation gives this kind of hook (``HOOK_BY_RELATION``)."""
    if w is None:
        return []
    return [n.name for n in w.neighbours if HOOK_BY_RELATION.get(n.relation) == hook]
