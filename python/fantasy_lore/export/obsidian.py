"""An Obsidian vault: one Markdown note for the settlement and one for each district, person, faction and
notable place, joined by ``[[wikilinks]]`` (the format is described in docs/EXPORT_TOOLS_STUDY.md).

``obsidian_files`` returns the vault as ``{relative path: text}``; nothing is written here. Every
note has a YAML front matter (name, type, tags, aliases, seed, language); a note whose file name
had to change (a character Obsidian forbids) keeps the real title as an alias. The parts that are
only for the game master sit under their own heading and are never built for a players' copy.
"""

import re
from collections.abc import Sequence

from ..i18n import Language
from ..models import Settlement
from .markdown import escape, yaml_quote
from .notes import (
    DISTRICT,
    ENCOUNTERS,
    FACTION,
    FAITH,
    LABELS,
    PERSON,
    PLACE,
    SETTLEMENT,
    WEATHER,
    Block,
    Line,
    Note,
    NoteSet,
    Ref,
    Url,
    build_notes,
)

# Characters that a note name cannot hold or that break a link (and the "%%" comment mark)
_FORBIDDEN = re.compile(r'[*"\\/<>:|?#^\[\]]|%%')

FOLDERS = {
    Language.EN: {PERSON: "People", FACTION: "Factions", PLACE: "Places", DISTRICT: "Districts"},
    Language.ES: {PERSON: "Gente", FACTION: "Facciones", PLACE: "Lugares", DISTRICT: "Distritos"},
}

TAG_KIND = {
    SETTLEMENT: "settlement",
    PERSON: "person",
    FACTION: "faction",
    PLACE: "place",
    DISTRICT: "district",
    WEATHER: "weather",
    FAITH: "faith",
    ENCOUNTERS: "encounters",
}


def file_stem(title: str, fallback: str) -> str:
    """A title as a file name: the forbidden characters become spaces, the white space is
    squeezed and no dot or space ends it (``fallback`` when nothing is left)."""
    stem = " ".join(_FORBIDDEN.sub(" ", title).split()).strip(". ")
    return stem or fallback


def stems(notes: Sequence[Note]) -> dict[str, str]:
    """The file stem of every note, unique in the vault whatever the case (``Name (2)``...)."""
    taken: set[str] = set()
    out: dict[str, str] = {}
    for note in notes:
        base = file_stem(note.title, note.kind)
        stem, n = base, 1
        while stem.casefold() in taken:
            n += 1
            stem = f"{base} ({n})"
        taken.add(stem.casefold())
        out[note.key] = stem
    return out


def _link(stem: str, label: str) -> str:
    label = " ".join(re.sub(r"[|\[\]]", " ", label).split())
    return f"[[{stem}]]" if label == stem or not label else f"[[{stem}|{label}]]"


def _part(part: str | Ref | Url, names: dict[str, str], titles: dict[str, str]) -> str:
    if isinstance(part, Ref):
        return _link(names[part.key], part.label or titles[part.key])
    if isinstance(part, Url):
        return f"[{escape(part.label)}]({part.url})"
    return escape(part).replace("\n", "\\\n")


def _line(line: Line, names: dict[str, str], titles: dict[str, str], depth: int = 0) -> list[str]:
    text = "".join(_part(p, names, titles) for p in line.parts)
    indent = "  " * depth
    out = [f"{indent}- {text}" if line.bullet else text]
    for sub in line.sub:
        out += _line(sub, names, titles, depth + 1)
    return out


def _block(block: Block, names: dict[str, str], titles: dict[str, str], level: int) -> list[str]:
    out: list[str] = []
    if block.heading:
        out += [f"{'#' * level} {escape(block.heading)}", ""]
    previous_bullet = False
    for line in block.lines:
        if previous_bullet and not line.bullet:
            out.append("")
        out += _line(line, names, titles)
        if not line.bullet:
            out.append("")
        previous_bullet = line.bullet
    if previous_bullet:
        out.append("")
    return out


def render_note(
    note: Note,
    notes: NoteSet,
    names: dict[str, str],
    titles: dict[str, str],
    seed: int | None,
    *,
    stem: str | None = None,
    extra: Sequence[str] = (),
) -> str:
    """One note as Markdown with its front matter. ``stem`` is the file name when it is not what
    ``names`` links to (a whole-world vault links by path); ``extra`` are more front matter lines."""
    lab = LABELS[notes.language]
    stem = names[note.key] if stem is None else stem
    tags = [*note.tags]
    aliases = [note.title] if note.title != stem else []
    head = ["---", f"name: {yaml_quote(note.title)}", f"type: {yaml_quote(note.kind)}"]
    head.append("seed: " + ("null" if seed is None else str(seed)))
    head.append(f"language: {yaml_quote(notes.language.value)}")
    head.append("tags: [" + ", ".join(dict.fromkeys(re.sub(r"\W+", "-", t) for t in tags)) + "]")
    head.append("aliases: [" + ", ".join(yaml_quote(a) for a in aliases) + "]")
    if note.secret:
        head.append("gm: true")
    head += extra
    head.append("---")
    body = ["", f"# {escape(note.title)}", ""]
    secret_open = False
    for block in note.blocks:
        if block.secret and not secret_open and not note.secret:
            body += [f"## {escape(lab['master'])}", ""]
            secret_open = True
        level = 3 if block.secret and not note.secret else 2
        body += _block(block, names, titles, level)
    return "\n".join([*head, *body]).rstrip("\n") + "\n"


def vault_files(notes: NoteSet, seed: int | None, prefix: str = "") -> dict[str, str]:
    """The files of one vault: the settlement at the root and a folder for each other kind."""
    names = stems(notes.notes)
    titles = {n.key: n.title for n in notes.notes}
    files: dict[str, str] = {}
    for note in notes.notes:
        folder = (
            ""
            if note.kind in (SETTLEMENT, WEATHER, FAITH, ENCOUNTERS)
            else FOLDERS[notes.language][note.kind] + "/"
        )
        files[f"{prefix}{folder}{names[note.key]}.md"] = render_note(
            note, notes, names, titles, seed
        )
    return files


def obsidian_files(
    settlement: Settlement, languages: Sequence[Language], *, players: bool = False
) -> dict[str, str]:
    """The vault of a settlement: with several languages each has its own folder (``en/``,
    ``es/``) that is a vault by itself."""
    files: dict[str, str] = {}
    for language in languages:
        prefix = f"{language.value}/" if len(languages) > 1 else ""
        notes = build_notes(settlement, language, players=players)
        files |= vault_files(notes, settlement.seed, prefix)
    return files
