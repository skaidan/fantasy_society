"""The burg's own sheet in words: the coat of arms, the meaning of the name, the markers and the
battles of the Chronicle (public), and the notes of the world's author (the game master's only).

Nothing here draws dice. Every name and note comes from the user's Azgaar file, so it stays as
given (never translated) and the renderers escape it. The notes are shown as their author wrote
them, under their own heading, and are never used in any other sentence: they can hold secrets,
so they are written only into the game master's copy (``hooks.master_for``) and the players' JSON
has them removed (``enclave.settlement_to_dict``). See ``docs/AZGAAR_MAPPINGS.md``.
"""

from .heraldry import blazon
from .i18n import Language, join_en, join_es
from .models import Settlement
from .name_meaning import gloss
from .world_info import ProfileWorld
from .world_sheet import SheetMarker

# the kinds of marker that Azgaar generates -> (English, Spanish)
MARKER_TYPES = {
    "battlefields": ("battlefield", "campo de batalla"),
    "bridges": ("bridge", "puente"),
    "brigands": ("brigands", "bandoleros"),
    "canoes": ("canoes", "canoas"),
    "caves": ("cave", "cueva"),
    "circuses": ("circus", "circo"),
    "customs-houses": ("customs house", "aduana"),
    "dances": ("dance", "baile"),
    "disturbed-burials": ("disturbed burial", "tumba profanada"),
    "dungeons": ("dungeon", "mazmorra"),
    "encounters": ("encounter", "encuentro"),
    "fairs": ("fair", "feria"),
    "guild-halls": ("guild hall", "sede de un gremio"),
    "hill-monsters": ("hill monster", "monstruo de las colinas"),
    "hot-springs": ("hot spring", "fuente termal"),
    "inns": ("inn", "posada"),
    "jousts": ("joust", "torneo"),
    "lake-monsters": ("lake monster", "monstruo del lago"),
    "libraries": ("library", "biblioteca"),
    "lighthouses": ("lighthouse", "faro"),
    "merchant-houses": ("merchant house", "casa de mercaderes"),
    "migration": ("migration", "migración"),
    "mines": ("mine", "mina"),
    "mirage": ("mirage", "espejismo"),
    "necropolises": ("necropolis", "necrópolis"),
    "party": ("party", "fiesta"),
    "pirates": ("pirates", "piratas"),
    "portals": ("portal", "portal"),
    "rifts": ("rift", "grieta"),
    "ruins": ("ruins", "ruinas"),
    "sacred-forests": ("sacred forest", "bosque sagrado"),
    "sacred-mountains": ("sacred mountain", "montaña sagrada"),
    "sacred-palm-groves": ("sacred palm grove", "palmeral sagrado"),
    "sacred-pineries": ("sacred pine wood", "pinar sagrado"),
    "sea-monsters": ("sea monster", "monstruo marino"),
    "statues": ("statue", "estatua"),
    "volcanoes": ("volcano", "volcán"),
    "war": ("war", "guerra"),
    "water-sources": ("water source", "manantial"),
    "waterfalls": ("waterfall", "cascada"),
}

NOTES_HEADING = {Language.EN: "From the notes of the world", Language.ES: "De las notas del mundo"}
NOTES_NOTE = {
    Language.EN: "what the world's author wrote about this place, as written and never translated",
    Language.ES: "lo que el autor del mundo escribió sobre este lugar, tal cual y sin traducir",
}

LABELS = {
    Language.EN: {
        "arms": "Coat of arms", "meaning": "Name meaning", "markers": "Markers",
        "events": "Chronicle",
    },
    Language.ES: {
        "arms": "Escudo de armas", "meaning": "Significado del nombre", "markers": "Marcadores",
        "events": "Crónica",
    },
}  # fmt: skip
ABOUT = {
    Language.EN: {
        "burg": "About the burg", "province": "About the province", "state": "About the state",
        "culture": "About the culture", "religion": "About the faith",
        "marker": "About the marker",
    },
    Language.ES: {
        "burg": "Sobre el burgo", "province": "Sobre la provincia", "state": "Sobre el estado",
        "culture": "Sobre la cultura", "religion": "Sobre la fe", "marker": "Sobre el marcador",
    },
}  # fmt: skip
QUOTES = {Language.EN: ("“", "”"), Language.ES: ("«", "»")}


def _marker_label(marker: SheetMarker, language: Language) -> str:
    """``Snag Purifying Well (water source)``; the kind only when we have its words and the name
    does not already say it."""
    kind = MARKER_TYPES.get(marker.type or "")
    if kind is None:
        return marker.name
    word = kind[0 if language is Language.EN else 1]
    if word.lower() in marker.name.lower():
        return marker.name  # "Pepji Library" does not need "(library)"
    return f"{marker.name} ({word})"


# -- the public sentences and rows ---------------------------------------------------------------


def arms_text(w: ProfileWorld, language: Language) -> str | None:
    """The blazon of the coat of arms, or ``None`` when there is none or it cannot be said."""
    if w.sheet is None or w.sheet.arms is None:
        return None
    return blazon(w.sheet.arms, language)


def meaning_text(w: ProfileWorld, language: Language) -> str | None:
    """The meaning of the name as a phrase, or ``None`` (Spanish lacks a word of it)."""
    if w.sheet is None or w.sheet.meaning is None:
        return None
    return gloss(w.sheet.meaning, language)


def _markers(w: ProfileWorld, language: Language) -> list[str]:
    return [_marker_label(m, language) for m in w.sheet.markers] if w.sheet else []


def _events(w: ProfileWorld) -> list[tuple[int, str]]:
    return [(e.year, e.name) for e in w.sheet.events] if w.sheet else []


def sheet_sentences(s: Settlement, language: Language) -> list[str]:
    """The sentences of the sheet for the world paragraph of the lore: arms, meaning, markers and
    battles. A part with nothing to say is left out; without a sheet the list is empty."""
    w = s.world
    if w is None or w.sheet is None:
        return []
    en = language is Language.EN
    out: list[str] = []
    blazoned = arms_text(w, language)
    if blazoned:
        out.append(
            f"Its coat of arms is blazoned {blazoned}."
            if en
            else f"Su escudo se blasona {blazoned}."
        )
    meant = meaning_text(w, language)
    if meant:
        out.append(
            f'The name {s.name} means "{meant}".'
            if en
            else f'El nombre {s.name} significa "{meant}".'
        )
    markers = _markers(w, language)
    if markers:
        join = join_en if en else join_es
        out.append(
            f"The world map marks {join(markers)} here."
            if en
            else f"El mapa del mundo señala aquí {join(markers)}."
        )
    events = _events(w)
    if events:
        listed = "; ".join(f"{name} ({year})" for year, name in events)
        if en:
            out.append(
                f"The chronicle records a battle here: {listed}."
                if len(events) == 1
                else f"The chronicle records battles here: {listed}."
            )
        else:
            out.append(
                f"La crónica recoge una batalla aquí: {listed}."
                if len(events) == 1
                else f"La crónica recoge batallas aquí: {listed}."
            )
    return out


def sheet_rows(w: ProfileWorld, language: Language) -> list[tuple[str, str]]:
    """The rows of the WORLD / MUNDO section for the sheet (public parts only)."""
    label = LABELS[language]
    rows: list[tuple[str, str]] = []
    blazoned = arms_text(w, language)
    if blazoned:
        rows.append((label["arms"], blazoned))
    meant = meaning_text(w, language)
    if meant:
        rows.append((label["meaning"], meant))
    markers = _markers(w, language)
    if markers:
        rows.append((label["markers"], "; ".join(markers)))
    events = _events(w)
    if events:
        rows.append((label["events"], "; ".join(f"{year}: {name}" for year, name in events)))
    return rows


# -- the notes: the game master's copy only ------------------------------------------------------


def _quoted(label: str, text: str, language: Language) -> str:
    """``label: "text"``; the lines of the note after the first are indented, so a line of the note
    never starts a list or a heading."""
    left, right = QUOTES[language]
    first, *rest = text.split("\n")
    lines = [f"{label}: {left}{first}", *[f"  {line}" for line in rest]]
    lines[-1] += right
    return "\n".join(lines)


def _subject(w: ProfileWorld, about: str) -> str | None:
    if about == "province" and w.province is not None:
        return w.province.full_name or w.province.name
    if about == "state" and w.state is not None:
        return w.state.full_name or w.state.name
    if about == "culture":
        return w.culture
    if about == "religion" and w.religion is not None:
        return w.religion.name
    return None


def world_notes_block(s: Settlement, language: Language) -> str:
    """The notes of the world's author and of its markers, as written, with their own heading;
    empty without any. For the game master only: nothing else uses these texts."""
    w = s.world
    if w is None or w.sheet is None:
        return ""
    entries: list[str] = []
    for note in w.sheet.notes:
        label = ABOUT[language][note.about]
        subject = _subject(w, note.about)
        if subject:
            label = f"{label} ({subject})"
        entries.append(_quoted(label, note.text, language))
    for marker in w.sheet.markers:
        if marker.note:
            label = f"{ABOUT[language]['marker']} {marker.name}"
            entries.append(_quoted(label, marker.note, language))
    if not entries:
        return ""
    return f"{NOTES_HEADING[language]}:\n" + "\n".join(entries)
