"""A Foundry VTT journal: one journal entry (one text page) for the settlement and for each district,
person, faction and notable place, joined by ``@UUID[JournalEntry.<id>]{label}`` links.

``foundry_files`` returns ``{relative path: text}``: one JSON per entry (for "Import Data" on a
journal entry), ``journal.json`` (the folder and every entry, for the macro) and
``import-macro.js`` (a script macro that creates them keeping their ids, which is what makes the
links between entries work). See docs/EXPORT_TOOLS_STUDY.md. The ids come from a SHA-256 of the
seed, the kind and the index: no random draw, the same bytes for the same seed. The text of
the game master is wrapped in ``<section class="secret">``, which Foundry hides from players, and
is not built for a players' copy.
"""

import hashlib
import html
import json
import re
import unicodedata
from collections.abc import Sequence
from typing import Any

from .export_notes import DISTRICT, LABELS, SETTLEMENT, Line, Note, NoteSet, Ref, Url, build_notes
from .i18n import Language
from .models import Settlement

ALPHABET = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
ID_LENGTH = 16
# Document ownership levels of Foundry: NONE hides it from players, OBSERVER lets them read it
OWNERSHIP_GM = 0
OWNERSHIP_PLAYERS = 2
_FILE = re.compile(r"[^a-z0-9]+")

MACRO = """\
// Import the journal made by `fantasy-lore generate --format foundry`.
// Create a Script macro with this text, run it and choose journal.json.
// The ids are kept, so the links between the entries work; run it once per world.
const input = document.createElement("input");
input.type = "file";
input.accept = ".json";
input.addEventListener("change", async () => {
  const data = JSON.parse(await input.files[0].text());
  await Folder.create(data.folder, { keepId: true });
  for (const folder of data.folders ?? []) await Folder.create(folder, { keepId: true });
  await JournalEntry.createDocuments(data.entries, { keepId: true });
  ui.notifications.info(`Imported ${data.entries.length} journal entries.`);
});
input.click();
"""


def make_id(seed: int | None, kind: str, index: int, language: Language, name: str = "") -> str:
    """A 16-character alphanumeric id from the SHA-256 of the seed, the kind and the index (and
    the language, so the two vaults of a run never share an id). Without a seed the name stands in."""
    digest = hashlib.sha256(
        f"foundry:{seed if seed is not None else name}:{kind}:{index}:{language.value}".encode()
    ).digest()
    number = int.from_bytes(digest, "big")
    out = []
    for _ in range(ID_LENGTH):
        number, rest = divmod(number, len(ALPHABET))
        out.append(ALPHABET[rest])
    return "".join(out)


def _ascii(text: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFKD", text) if not unicodedata.combining(c))


def _label(text: str) -> str:
    """A link label: the characters that would close or open a link removed."""
    return " ".join(re.sub(r"[{}\[\]]", " ", text).split())


def _part(part: str | Ref | Url, ids: dict[str, str], titles: dict[str, str]) -> str:
    if isinstance(part, Ref):
        label = html.escape(_label(part.label or titles[part.key]), quote=False)
        return f"@UUID[JournalEntry.{ids[part.key]}]{{{label}}}"
    if isinstance(part, Url):
        return f'<a href="{html.escape(part.url, quote=True)}">{html.escape(part.label)}</a>'
    return html.escape(part, quote=False).replace("\n", "<br>")


def _lines(lines: Sequence[Line], ids: dict[str, str], titles: dict[str, str]) -> str:
    out: list[str] = []
    items: list[str] = []

    def flush() -> None:
        if items:
            out.append("<ul>" + "".join(items) + "</ul>")
            items.clear()

    def item(line: Line) -> str:
        text = "".join(_part(p, ids, titles) for p in line.parts)
        nested = "<ul>" + "".join(item(s) for s in line.sub) + "</ul>" if line.sub else ""
        return f"<li>{text}{nested}</li>"

    for line in lines:
        if line.bullet:
            items.append(item(line))
        else:
            flush()
            out.append("<p>" + "".join(_part(p, ids, titles) for p in line.parts) + "</p>")
    flush()
    return "".join(out)


def _content(note: Note, notes: NoteSet, ids: dict[str, str], titles: dict[str, str]) -> str:
    """The HTML of the page: blocks in order, the secret ones inside a ``secret`` section."""
    out: list[str] = []
    master = html.escape(LABELS[notes.language]["master"], quote=False)
    first_secret = True
    for block in note.blocks:
        part = ""
        if block.secret and first_secret and not note.secret:
            part += f"<h2>{master}</h2>"
            first_secret = False
        if block.heading:
            part += (
                f"<h3>{html.escape(block.heading, quote=False)}</h3>"
                if block.secret
                else (f"<h2>{html.escape(block.heading, quote=False)}</h2>")
            )
        part += _lines(block.lines, ids, titles)
        out.append(f'<section class="secret">{part}</section>' if block.secret else part)
    return "".join(out)


def _entry(
    note: Note,
    notes: NoteSet,
    ids: dict[str, str],
    page_ids: dict[str, str],
    titles: dict[str, str],
    folder: str,
    sort: int,
) -> dict[str, Any]:
    return {
        "_id": ids[note.key],
        "name": note.title,
        "pages": [
            {
                "_id": page_ids[note.key],
                "name": note.title,
                "type": "text",
                "title": {"show": False, "level": 1},
                "text": {"format": 1, "content": _content(note, notes, ids, titles)},
                "sort": 0,
                "ownership": {"default": -1},
                "flags": {},
            }
        ],
        "folder": folder,
        "sort": sort,
        "ownership": {"default": OWNERSHIP_PLAYERS if notes.players else OWNERSHIP_GM},
        "flags": {},
    }


def _json(data: Any) -> str:
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def foundry_files(
    settlement: Settlement, languages: Sequence[Language], *, players: bool = False
) -> dict[str, str]:
    """The journal of a settlement; with several languages each has its own folder."""
    files: dict[str, str] = {}
    for language in languages:
        prefix = f"{language.value}/" if len(languages) > 1 else ""
        notes = build_notes(settlement, language, players=players)
        files |= journal_files(notes, settlement, prefix)
        files[f"{prefix}import-macro.js"] = MACRO
    return files


def journal_files(notes: NoteSet, settlement: Settlement, prefix: str = "") -> dict[str, str]:
    seed, language = settlement.seed, notes.language
    kinds: dict[str, int] = {}
    ids: dict[str, str] = {}
    page_ids: dict[str, str] = {}
    for note in notes.notes:
        index = kinds.get(note.kind, 0)
        kinds[note.kind] = index + 1
        ids[note.key] = make_id(seed, note.kind, index, language, settlement.name)
        page_ids[note.key] = make_id(seed, note.kind + "-page", index, language, settlement.name)
    folder_id = make_id(seed, "folder", 0, language, settlement.name)
    titles = {n.key: n.title for n in notes.notes}
    # the districts have a folder of their own inside the settlement's (none without districts)
    sub_id = make_id(seed, "folder", 1, language, settlement.name)
    subfolders: list[dict[str, Any]] = []
    if any(n.kind == DISTRICT for n in notes.notes):
        name = LABELS[language]["districts"]
        subfolders = [
            {"_id": sub_id, "name": name, "type": "JournalEntry", "folder": folder_id}
            | {"sort": 0, "flags": {}}
        ]
    entries = [
        _entry(
            n,
            notes,
            ids,
            page_ids,
            titles,
            sub_id if n.kind == DISTRICT else folder_id,
            (i + 1) * 100000,
        )
        for i, n in enumerate(notes.notes)
    ]
    folder: dict[str, Any] = {
        "_id": folder_id,
        "name": settlement.name,
        "type": "JournalEntry",
        "folder": None,
        "sort": 0,
        "flags": {},
    }
    data: dict[str, Any] = {"folder": folder}
    if subfolders:
        data["folders"] = subfolders
    files = {f"{prefix}journal.json": _json({**data, "entries": entries})}
    used: set[str] = set()
    for number, (note, entry) in enumerate(zip(notes.notes, entries, strict=True), 1):
        stem = _FILE.sub("-", _ascii(note.title).lower()).strip("-")[:40].strip("-") or note.kind
        name = f"{number:02d}-{note.kind}-{stem}.json"
        assert name not in used
        used.add(name)
        files[f"{prefix}entries/{name}"] = _json(entry)
    assert notes.notes[0].kind == SETTLEMENT
    return files
