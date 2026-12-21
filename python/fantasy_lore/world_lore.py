"""The world around a burg in words: a paragraph for the lore, the WORLD section of the full
report, the faith of the places of worship and the rumours about the neighbouring states.

Nothing here draws dice. Every proper name comes from the user's own Azgaar file, so it stays as
given (it is never translated) and the renderers escape it. A part the world does not carry is
left out of the sentence. See ``docs/AZGAAR_MAPPINGS.md``.
"""

from .i18n import Language, join_en, join_es, upper_first
from .models import NotablePlace, Settlement
from .report import Fields, Section
from .world_info import ProfileWorld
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
RELATION_ORDER = ("Ally", "Friendly", "Suspicion", "Rival", "Enemy", "Vassal", "Suzerain")


def biome_name(world: ProfileWorld, language: Language) -> str | None:
    if world.biome is None:
        return None
    table = BIOME_EN if language is Language.EN else BIOME_ES
    return table.get(world.biome, world.biome)


def form_name(form: str, language: Language) -> str:
    return form.lower() if language is Language.EN else FORM_ES.get(form, form.lower())


def _state_sentence(s: Settlement, w: ProfileWorld, language: Language) -> str:
    state = w.state
    if state is None:
        return ""
    full = state.full_name or state.name
    if language is Language.EN:
        if w.capital_of_state:
            return f"{s.name} is the capital of the {full}."
        return f"{s.name} belongs to the {full}."
    if w.capital_of_state:
        return f"{s.name} es la capital del estado de {full}."
    return f"{s.name} pertenece al estado de {full}."


def _land_sentence(w: ProfileWorld, language: Language) -> str:
    parts = []
    en = language is Language.EN
    if w.province is not None:
        full = w.province.full_name or w.province.name
        parts.append(f"It lies in {full}" if en else f"Se halla en {full}")
    biome = biome_name(w, language)
    if biome is not None:
        parts.append(
            f"the country around it is {biome}" if en else f"el paisaje de alrededor es de {biome}"
        )
    if not parts:
        return ""
    text = ", and ".join(parts) if en else ", y ".join(parts)
    return upper_first(text) + "."


def _people_sentence(w: ProfileWorld, language: Language) -> str:
    en = language is Language.EN
    parts = []
    if w.culture is not None:
        parts.append(
            f"Its people are of the {w.culture} culture"
            if en
            else f"Su gente pertenece a la cultura {w.culture}"
        )
    r = w.religion
    if r is not None:
        faith = f"the faith here is {r.name}" if en else f"la fe de aquí es {r.name}"
        if r.deity:
            faith += f", which honours {r.deity}" if en else f", que venera a {r.deity}"
        parts.append(faith)
    if not parts:
        return ""
    text = ", and ".join(parts) if en else ", y ".join(parts)
    return upper_first(text) + "."


def _neighbours_sentence(w: ProfileWorld, language: Language) -> str:
    if w.state is None or not w.neighbours:
        return ""
    en = language is Language.EN
    table = STATE_EN if en else STATE_ES
    join = join_en if en else join_es
    clauses = []
    for relation in RELATION_ORDER:
        names = [n.name for n in w.neighbours if n.relation == relation]
        if names:
            clauses.append(f"{table[relation]} {join(names)}")
    if not clauses:
        return ""
    lead = f"{w.state.name} is" if en else w.state.name
    return f"{lead} {join(clauses)}."


def world_paragraph(s: Settlement, language: Language) -> str:
    """The paragraph for the lore; empty without a world (or when it says nothing to tell)."""
    w = s.world
    if w is None:
        return ""
    parts = [
        _state_sentence(s, w, language),
        _land_sentence(w, language),
        _people_sentence(w, language),
        _neighbours_sentence(w, language),
        *sheet_sentences(s, language),
    ]
    return " ".join(p for p in parts if p)


# -- the full report ---------------------------------------------------------------------------

LABELS = {
    Language.EN: {
        "state": "State", "form": "Form of government", "province": "Province",
        "culture": "Culture", "religion": "Religion", "deity": "Deity", "biome": "Biome",
        "neighbours": "Neighbours", "group": "Burg group",
    },
    Language.ES: {
        "state": "Estado", "form": "Forma de gobierno", "province": "Provincia",
        "culture": "Cultura", "religion": "Religión", "deity": "Deidad", "biome": "Bioma",
        "neighbours": "Vecinos", "group": "Grupo del burgo",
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
        rows.append((label["group"], w.group))
    if w.state is not None:
        rows.append((label["state"], w.state.full_name or w.state.name))
        form = w.state.form
        if form and w.state.form_name and w.state.form_name.lower() != form.lower():
            rows.append((label["form"], f"{form_name(form, language)} ({w.state.form_name})"))
        elif form or w.state.form_name:
            rows.append(
                (label["form"], form_name(form, language) if form else w.state.form_name or "")
            )
    if w.province is not None:
        rows.append((label["province"], w.province.full_name or w.province.name))
    if w.culture is not None:
        rows.append((label["culture"], w.culture))
    if w.religion is not None:
        kind = ", ".join(x for x in (w.religion.type, w.religion.form) if x)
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
    rows += sheet_rows(w, language)
    if not rows:
        return None
    return Section(HEADING[language], (Fields(tuple(rows), "plain4"),))


# -- the faith of the places of worship ----------------------------------------------------------


def faith_sentence(w: ProfileWorld, language: Language) -> str:
    """The sentence a place of worship adds to its story, or empty without a religion."""
    r = w.religion
    if r is None:
        return ""
    if language is Language.EN:
        text = f"Its keepers follow {r.name}"
        return text + (f", which honours {r.deity}." if r.deity else ".")
    text = f"Sus guardianes siguen {r.name}"
    return text + (f", que venera a {r.deity}." if r.deity else ".")


def add_faith(s: Settlement, places: list[NotablePlace]) -> None:
    """Tell the faith of the world in the story of each notable place of worship (in place)."""
    if s.world is None or s.world.religion is None:
        return
    for place in places:
        if place.group != "worship":
            continue
        en = faith_sentence(s.world, Language.EN)
        es = faith_sentence(s.world, Language.ES)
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
