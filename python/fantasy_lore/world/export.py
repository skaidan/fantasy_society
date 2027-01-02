"""A whole world, or one state, as one Obsidian vault or one Foundry VTT journal.

``fantasy-lore world DIR --output OUT --format obsidian|foundry`` goes in the same two passes as
the pages of ``world.run``: every settlement is generated alone and what the links need of it is
kept (its people and factions for the ties, the titles of its notes for the links); each one is
then generated again, given its ties, turned into notes and written at once, so the notes of the
world are never all in memory.

Obsidian layout (one vault; with both languages ``en/`` and ``es/`` are two vaults)::

    Index.md                                  the states, and the towns of each one
    <State>/<State>.md                        a state: form of government, relations, its towns
    <State>/<Town>/<Town>.md                  a town
    <State>/<Town>/People|Factions|Places/    its people, public factions and notable places

Every link is written with its path from the vault root (``[[State/Town/People/Mara Holt|Mara
Holt]]``), so two people of the same name in two towns never clash, and the file name inside a town
is unique there (``Name (2)``). A town whose name is also another town's in the same state has its
burg id after the name (``Riverton (12)``). Towns with no state go under "Towns with no state".

Foundry layout: ``index.json`` (the folders and the entries of the index and the states), one
``burgs/<id>-<slug>.json`` per town and ``import-macro.js``. The macro takes all of them at once.
The ids come from the SHA-256 of the burg id, its seed, the kind and the index.

The ties are those of ``world.ties``: a town links to the towns it is tied with and, where a tie
names a person or a faction, that person links to the one at the other end.
"""

import sys
from collections.abc import Callable, Iterator, Mapping, Sequence
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, NamedTuple

from ..enclave import EnclaveGenerator
from ..export import (
    ENCOUNTERS,
    FAITH,
    FOLDERS,
    SETTLEMENT,
    WEATHER,
    Block,
    Line,
    Note,
    NoteSet,
    Ref,
    build_notes,
    file_stem,
    make_id,
    note_heads,
    render_note,
    stems,
    text_line,
    write_tree,
    yaml_quote,
)
from ..export.foundry import _entry, _json
from ..i18n import Language
from ..models import Tie
from ..trade import partner_ids
from .pages import (
    TEXT,
    Link,
    Record,
    StateGroup,
    entry_text,
    group_records,
    nearby_links,
    partner_links,
    state_lines,
)
from .province_pages import ProvinceView, province_blocks, province_views
from .run import (
    Entry,
    Result,
    RunError,
    _progress,
    generate,
    in_state,
    load_entries,
    plan_of,
    prepare_output,
    record_of,
    state_names,
)
from .state_pages import StateView, note_blocks, state_views
from .ties import Plan, Town, make_town, pair_ties

FORMATS = ("obsidian", "foundry")

WORLD = "world"

STATE = "state"

PROVINCE = "province"

LABELS = {
    Language.EN: {
        "index": "Index", "linked": "Linked towns", "ties": "Ties with other towns",
        "states": "States", "state": "State", "provinces": "Provinces",
    },
    Language.ES: {
        "index": "Índice", "linked": "Poblaciones vinculadas", "ties": "Vínculos con otras poblaciones",
        "states": "Estados", "state": "Estado", "provinces": "Provincias",
    },
}  # fmt: skip

MACRO = """\
// Import the world made by `fantasy-lore world --format foundry`.
// Create a Script macro with this text, run it and choose index.json and every file of burgs/.
// The ids are kept, so the links between the entries work; run it once per world.
const input = document.createElement("input");
input.type = "file";
input.accept = ".json";
input.multiple = true;
input.addEventListener("change", async () => {
  const files = [];
  for (const file of input.files) files.push(JSON.parse(await file.text()));
  for (const data of files) {
    if (data.folders) await Folder.createDocuments(data.folders, { keepId: true });
  }
  let count = 0;
  for (const data of files) {
    if (!data.entries.length) continue;
    await JournalEntry.createDocuments(data.entries, { keepId: true });
    count += data.entries.length;
  }
  ui.notifications.info(`Imported ${count} journal entries.`);
});
input.click();
"""


@dataclass(frozen=True)
class Heads:
    """The notes of one town in one language: ``(key, kind, title)`` in order."""

    name: str
    seed: int | None
    items: tuple[tuple[str, str, str], ...]

    @property
    def keys(self) -> frozenset[str]:
        return frozenset(k for k, _, _ in self.items)


def state_of(entry: Entry) -> str | None:
    world = entry.profile.world
    return world.state.name if world is not None and world.state is not None else None


class Layout:
    """Where each state and town goes, made from every profile of the folder (not only the ones
    of the run), so a town has the same path whatever the run selects."""

    def __init__(self, entries: Sequence[Entry], language: Language) -> None:
        self.language = language
        names = sorted(
            {state_of(e) for e in entries}, key=lambda n: (n is None, (n or "").casefold())
        )
        self.states: list[str | None] = names
        taken: set[str] = set()
        self.state_dirs: dict[str | None, str] = {}
        for name in names:
            base = file_stem(name, "state") if name is not None else TEXT[language]["no_state"]
            stem, n = base, 1
            while stem.casefold() in taken:
                n += 1
                stem = f"{base} ({n})"
            taken.add(stem.casefold())
            self.state_dirs[name] = stem
        counts: dict[tuple[str | None, str], int] = {}
        for e in entries:
            key = (state_of(e), file_stem(e.profile.name, "town").casefold())
            counts[key] = counts.get(key, 0) + 1
        self.burg_dirs: dict[int, str] = {}
        self.burg_states: dict[int, str | None] = {e.id: state_of(e) for e in entries}
        used: set[tuple[str | None, str]] = set()
        for e in entries:
            state = state_of(e)
            base = file_stem(e.profile.name, "town")
            if counts[(state, base.casefold())] > 1:
                base = f"{base} ({e.id})"
            key = (state, base.casefold())
            while key in used:  # a name that already ends as "(id)": keep it apart
                base += f" ({e.id})"
                key = (state, base.casefold())
            used.add(key)
            self.burg_dirs[e.id] = f"{self.state_dirs[state]}/{base}"

        self.provinces: list[tuple[str, str]] = sorted(
            {
                (w.state.name, w.province.name)
                for w in (e.profile.world for e in entries)
                if w is not None and w.state is not None and w.province is not None
            }
        )
        self.province_paths: dict[int, str] = {}
        folder = LABELS[language]["provinces"]
        stems_taken: set[str] = set()
        for index, (state, province) in enumerate(self.provinces):
            base = f"{self.state_dirs[state]}/{folder}/{file_stem(province, 'province')}"
            path, n = base, 1
            while path.casefold() in stems_taken:
                n += 1
                path = f"{base} ({n})"
            stems_taken.add(path.casefold())
            self.province_paths[index] = path

    def province_key(self, state: str, name: str) -> str:
        return f"{PROVINCE}:{self.provinces.index((state, name))}"

    def state_key(self, name: str | None) -> str:
        return f"{STATE}:{self.states.index(name)}"

    def state_path(self, index: int) -> str:
        directory = self.state_dirs[self.states[index]]
        return f"{directory}/{directory}"


def obsidian_paths(burg_dir: str, heads: Heads, language: Language) -> dict[str, str]:
    """The path (without ``.md``) of each note of a town, from the vault root."""
    notes = [Note(k, kind, title, ()) for k, kind, title in heads.items]
    names = stems(notes)
    folders = FOLDERS[language]
    return {
        n.key: f"{burg_dir}/{names[n.key]}"
        if n.kind in (SETTLEMENT, WEATHER, FAITH, ENCOUNTERS)
        else f"{burg_dir}/{folders[n.kind]}/{names[n.key]}"
        for n in notes
    }


class Lazy(dict[str, str]):
    """A dict that makes a missing value from its key."""

    def __init__(self, make: Callable[[str], str]) -> None:
        super().__init__()
        self.make = make

    def __missing__(self, key: str) -> str:
        value = self[key] = self.make(key)
        return value


def split_key(key: str) -> tuple[int | None, str]:
    """``burg:12`` and ``x:12:person:p1`` name a note of another town; a plain key is local."""
    if key.startswith("burg:"):
        return int(key[5:]), "settlement"
    if key.startswith("x:"):
        number, rest = key[2:].split(":", 1)
        return int(number), rest
    return None, key


# -- what is added to the notes of a settlement ------------------------------------------------------


def actor_key(tie: Tie) -> str | None:
    if tie.people:
        return f"person:{tie.people[0]}"
    if tie.factions:
        return f"faction:{tie.factions[0]}"
    return None


def tie_pairs(town: Town, towns: Mapping[int, Town], plan: Plan) -> list[tuple[Tie, Tie]]:
    """The ties of a town with the towns of the run, each with the tie as the other town tells
    it (same order as ``ties_of``)."""
    found: list[tuple[Tie, Tie]] = []
    for other_id in town.partners:
        other = towns.get(other_id)
        if other is None:
            continue
        lo, hi = (town, other) if town.id < other.id else (other, town)
        first, second = pair_ties(lo, hi, plan.counts.get((lo.id, hi.id), 0))
        mine, theirs = (first, second) if town is lo else (second, first)
        found += list(zip(mine, theirs, strict=True))
    return found


def with_links(
    notes: NoteSet,
    burg_id: int,
    state_key: str,
    pairs: Sequence[tuple[Tie, Tie]],
    links: Sequence[Link],
    heads: Mapping[int, Heads],
) -> NoteSet:
    """The notes of a town with the links of the world: its state and the index, the towns it is
    tied with (and the people or factions the ties are about, at both ends) and the nearby ones."""
    lab = LABELS[notes.language]
    keys = heads[burg_id].keys
    town_lines: list[Line] = []
    actor_lines: dict[str, list[Line]] = {}
    for mine, theirs in pairs:
        other = mine.town_id
        here, there = actor_key(mine), actor_key(theirs)
        parts: list[Ref | str] = [Ref(f"burg:{other}")]
        if here is not None and there is not None and here in keys and there in heads[other].keys:
            parts += [": ", Ref(here), " / ", Ref(f"x:{other}:{there}")]
            actor_lines.setdefault(here, []).append(
                text_line(Ref(f"x:{other}:{there}"), ", ", Ref(f"burg:{other}"))
            )
        town_lines.append(text_line(*parts))
    extra: dict[str, Block] = {k: Block(lab["ties"], tuple(v)) for k, v in actor_lines.items()}
    first = notes.notes[0]
    top = Block(
        "",
        (
            text_line(f"{lab['state']}: ", Ref(state_key)),
            text_line(f"{lab['index']}: ", Ref(WORLD)),
        ),
    )
    tail: list[Block] = []
    if town_lines:
        tail.append(Block(lab["linked"], tuple(town_lines)))
    near = [k for k in links if not k.partner]
    if near:
        tail.append(
            Block(
                TEXT[notes.language]["nearby"],
                tuple(text_line(Ref(f"burg:{k.id}"), f" ({k.where})") for k in near),
            )
        )
    partners = [k for k in links if k.partner]
    if partners:
        lines = tuple(text_line(Ref(f"burg:{k.id}")) for k in partners)
        tail.append(Block(TEXT[notes.language]["partners"], lines))
    blocks = (top, *first.blocks, *tail)
    out = [replace(first, blocks=tuple(sorted(blocks, key=lambda b: b.secret)))]
    for note in notes.notes[1:]:
        blocks = (*note.blocks, extra[note.key]) if note.key in extra else note.blocks
        out.append(replace(note, blocks=tuple(sorted(blocks, key=lambda b: b.secret))))
    return replace(notes, notes=tuple(out))


def index_notes(
    groups: Sequence[StateGroup],
    language: Language,
    layout: Layout,
    views: Mapping[str, StateView],
    provinces: Mapping[tuple[str, str], ProvinceView],
    players: bool,
) -> list[Note]:
    """The index of the world and a note for each state that has a town in the run."""
    lab, text = LABELS[language], TEXT[language]
    notes: list[Note] = []
    state_lines_ = [text_line(Ref(layout.state_key(g.name)), f" ({g.count})") for g in groups]
    blocks = [Block(lab["states"], tuple(state_lines_))]
    for group in groups:
        everyone = [r for p in group.provinces for r in p.records]
        heading = group.name if group.name is not None else text["no_state"]
        blocks.append(
            Block(
                heading,
                tuple(
                    text_line(Ref(f"burg:{r.id}"), f", {entry_text(r, language)}") for r in everyone
                ),
            )
        )
        form, relations = state_lines(group, language)
        facts: list[Line] = [text_line(f"{lab['index']}: ", Ref(WORLD))]
        if form:
            facts.append(text_line(f"{text['form']}: {form}"))
        if relations:
            facts.append(
                text_line(f"{text['relations']}: {relations[:1].upper() + relations[1:]}.")
            )
        state_blocks = [Block("", tuple(facts))]
        for province in group.provinces:
            lines = [
                text_line(Ref(f"burg:{r.id}"), f", {entry_text(r, language)}")
                for r in province.records
            ]
            key = (group.name or "", province.name or "")
            if key in provinces:
                lines.insert(0, text_line(Ref(layout.province_key(*key)), bullet=False))
            state_blocks.append(
                Block(
                    province.name if province.name is not None else text["no_province"],
                    tuple(lines),
                )
            )
        view = views.get(group.name or "")
        if view is not None:
            state_blocks[1:1] = note_blocks(view, language, players)
        notes.append(
            Note(layout.state_key(group.name), STATE, heading, tuple(state_blocks), ("state",))
        )
    for (state, name), view_ in provinces.items():
        found = province_blocks(view_, language, players, layout.state_key(state), WORLD)
        key_ = layout.province_key(state, name)
        notes.append(Note(key_, PROVINCE, view_.page.full_name, tuple(found), ("province",)))
    return [Note(WORLD, WORLD, lab["index"], tuple(blocks), ("world",)), *notes]


# -- the two formats ---------------------------------------------------------------------------------


def fid(burg_id: int, seed: int | None, kind: str, index: int, language: Language) -> str:
    return make_id(None, f"w-{kind}", index, language, f"{burg_id}:{seed}")


def foundry_ids(
    burg_id: int, heads: Heads, language: Language
) -> tuple[dict[str, str], dict[str, str]]:
    """The entry ids and the page ids of the notes of a town."""
    count: dict[str, int] = {}
    ids: dict[str, str] = {}
    pages: dict[str, str] = {}
    for key, kind, _ in heads.items:
        index = count.get(kind, 0)
        count[kind] = index + 1
        ids[key] = fid(burg_id, heads.seed, kind, index, language)
        pages[key] = fid(burg_id, heads.seed, kind + "-page", index, language)
    return ids, pages


class Writer:
    """What a format does with the notes of each town and with the index."""

    def __init__(
        self,
        sink: Callable[[dict[str, str]], None],
        language: Language,
        languages: Sequence[Language],
        layout: Layout,
        players: bool,
    ) -> None:
        self.players = players
        self.sink = sink
        self.language = language
        self.layout = layout
        self.prefix = f"{language.value}/" if len(languages) > 1 else ""
        self.heads: dict[int, Heads] = {}
        self.entry_of: dict[int, Entry] = {}

    def write(self, files: dict[str, str]) -> None:
        self.sink(files)


class ObsidianWriter(Writer):
    def __init__(self, *args: Any) -> None:
        super().__init__(*args)
        self.cache: dict[int, dict[str, str]] = {}

    def paths(self, burg_id: int) -> dict[str, str]:
        if burg_id not in self.cache:
            self.cache[burg_id] = obsidian_paths(
                self.layout.burg_dirs[burg_id], self.heads[burg_id], self.language
            )
        return self.cache[burg_id]

    def target(self, key: str, own: int | None) -> tuple[str, str]:
        """The link target (a path without ``.md``) and the title of a key."""
        if key == WORLD:
            title = LABELS[self.language]["index"]
            return file_stem(title, "index"), title
        if key.startswith(f"{STATE}:"):
            index = int(key.split(":")[1])
            name = self.layout.states[index]
            return self.layout.state_path(index), name if name is not None else TEXT[self.language][
                "no_state"
            ]
        if key.startswith(f"{PROVINCE}:"):
            index = int(key.split(":")[1])
            return self.layout.province_paths[index], self.layout.provinces[index][1]
        burg, local = split_key(key)
        burg = own if burg is None else burg
        assert burg is not None
        titles = {k: t for k, _, t in self.heads[burg].items}
        return self.paths(burg)[local], titles[local]

    def burg_files(self, burg_id: int, notes: NoteSet, seed: int | None) -> dict[str, str]:
        names = Lazy(lambda k: self.target(k, burg_id)[0])
        titles = Lazy(lambda k: self.target(k, burg_id)[1])
        state = self.layout.burg_states[burg_id]
        extra = [f"burg: {yaml_quote(self.heads[burg_id].name)}", f"burg_id: {burg_id}"]
        if state is not None:
            extra.append(f"state: {yaml_quote(state)}")
        paths = self.paths(burg_id)
        files: dict[str, str] = {}
        for note in notes.notes:
            path = paths[note.key]
            files[f"{self.prefix}{path}.md"] = render_note(
                note, notes, names, titles, seed, stem=path.rsplit("/", 1)[1], extra=extra
            )
        return files

    def index_files(self, notes: Sequence[Note]) -> dict[str, str]:
        ctx = NoteSet(self.language, False, tuple(notes))
        names = Lazy(lambda k: self.target(k, None)[0])
        titles = Lazy(lambda k: self.target(k, None)[1])
        return {
            f"{self.prefix}{names[n.key]}.md": render_note(
                n, ctx, names, titles, None, stem=names[n.key].rsplit("/", 1)[-1]
            )
            for n in notes
        }


class FoundryWriter(Writer):
    def ids_of(self, burg_id: int) -> tuple[dict[str, str], dict[str, str]]:
        return foundry_ids(burg_id, self.heads[burg_id], self.language)

    def folder_id(self, kind: str, index: int) -> str:
        return make_id(None, f"w-folder-{kind}", index, self.language, "world")

    def target(self, key: str, own: int | None) -> tuple[str, str]:
        if key == WORLD:
            return make_id(None, "w-world", 0, self.language, "world"), LABELS[self.language][
                "index"
            ]
        if key.startswith(f"{STATE}:"):
            index = int(key.split(":")[1])
            name = self.layout.states[index]
            return (
                make_id(None, "w-state", index, self.language, "world"),
                name if name is not None else TEXT[self.language]["no_state"],
            )
        if key.startswith(f"{PROVINCE}:"):
            index = int(key.split(":")[1])
            return (
                make_id(None, "w-province", index, self.language, "world"),
                self.layout.provinces[index][1],
            )
        burg, local = split_key(key)
        burg = own if burg is None else burg
        assert burg is not None
        titles = {k: t for k, _, t in self.heads[burg].items}
        return self.ids_of(burg)[0][local], titles[local]

    def burg_files(self, burg_id: int, notes: NoteSet, seed: int | None) -> dict[str, str]:
        ids = Lazy(lambda k: self.target(k, burg_id)[0])
        titles = Lazy(lambda k: self.target(k, burg_id)[1])
        _, pages = self.ids_of(burg_id)
        folder = self.folder_id("burg", burg_id)
        entries = [
            _entry(n, notes, ids, pages, titles, folder, (i + 1) * 100000)
            for i, n in enumerate(notes.notes)
        ]
        stem = self.entry_of[burg_id].stem
        return {f"{self.prefix}burgs/{stem}.json": _json({"entries": entries})}

    def index_files(self, notes: Sequence[Note], done: Sequence[Record]) -> dict[str, str]:
        ctx = NoteSet(self.language, self.players, tuple(notes))
        ids = Lazy(lambda k: self.target(k, None)[0])
        titles = Lazy(lambda k: self.target(k, None)[1])
        world_folder = self.folder_id("world", 0)
        folders: list[dict[str, Any]] = [
            self.folder(world_folder, TEXT[self.language]["title"], None, 0)
        ]
        groups = group_records(list(done))
        for group in groups:
            index = self.layout.states.index(group.name)
            state_folder = self.folder_id("state", index)
            name = group.name if group.name is not None else TEXT[self.language]["no_state"]
            folders.append(self.folder(state_folder, name, world_folder, index))
            for record in (r for p in group.provinces for r in p.records):
                folders.append(
                    self.folder(
                        self.folder_id("burg", record.id), record.name, state_folder, record.id
                    )
                )
        pages = {
            n.key: make_id(None, f"w-{n.kind}-page", i, self.language, "world")
            if n.kind == PROVINCE
            else make_id(None, "w-page", self.slot(n.key), self.language, "world")
            for i, n in enumerate(notes)
        }
        entries = []
        for i, note in enumerate(notes):
            if note.key == WORLD:
                where = world_folder
            else:
                index = int(note.key.split(":")[1])
                if note.kind == PROVINCE:
                    index = self.layout.states.index(self.layout.provinces[index][0])
                where = self.folder_id("state", index)
            entries.append(_entry(note, ctx, ids, pages, titles, where, (i + 1) * 100000))
        return {
            f"{self.prefix}index.json": _json({"folders": folders, "entries": entries}),
            f"{self.prefix}import-macro.js": MACRO,
        }

    @staticmethod
    def slot(key: str) -> int:
        return 0 if key == WORLD else int(key.split(":")[1]) + 1

    def folder(self, ident: str, name: str, parent: str | None, sort: int) -> dict[str, Any]:
        return {
            "_id": ident,
            "name": name,
            "type": "JournalEntry",
            "folder": parent,
            "sort": sort,
            "flags": {},
        }


# -- the run -------------------------------------------------------------------------------------------


class Step(NamedTuple):
    """One unit of work of a run: the ``phase`` ("generating" or "writing"), the number of the town
    just done and how many there are in the phase (the last step, the index, is ``index``, 1 of 1)."""

    phase: str
    number: int
    total: int


def world_steps(
    entries: Sequence[Entry],
    result: Result,
    sink: Callable[[dict[str, str]], None],
    *,
    fmt: str = "obsidian",
    languages: Sequence[Language] = (Language.EN,),
    state: str | None = None,
    players: bool = False,
    coherent: bool = False,
    say: Callable[[str], None],
) -> Iterator[Step]:
    """The run of ``export_world`` in steps, one per town and pass and one for the index: the
    files of each step go to ``sink`` and ``result`` is filled as it goes. The
    state is checked when this is called, the rest as the steps are taken, so a page can take
    a few steps at a time and stay alive between them."""
    chosen = [e for e in entries if state is None or in_state(e, state)]
    if state is not None and not chosen:
        known = ", ".join(state_names(list(entries))) or "none"
        raise RunError(f"no burg of a state named '{state}' (the states are: {known})", 2)
    return _steps(entries, chosen, result, sink, fmt, languages, players, coherent, say)


def _steps(
    entries: Sequence[Entry],
    chosen: list[Entry],
    result: Result,
    sink: Callable[[dict[str, str]], None],
    fmt: str,
    languages: Sequence[Language],
    players: bool,
    coherent: bool,
    say: Callable[[str], None],
) -> Iterator[Step]:
    plan = plan_of(list(entries))
    generator = EnclaveGenerator()
    writers: dict[Language, ObsidianWriter | FoundryWriter] = {}
    for language in languages:
        cls = ObsidianWriter if fmt == "obsidian" else FoundryWriter
        writer: ObsidianWriter | FoundryWriter = cls(
            sink, language, languages, Layout(entries, language), players
        )
        writer.entry_of = {e.id: e for e in entries}
        writers[language] = writer

    towns: dict[int, Town] = {}
    records: dict[Language, dict[int, Record]] = {lang: {} for lang in languages}
    for number, entry in enumerate(chosen, 1):
        _progress(say, "generating", number, len(chosen))
        try:
            settlement = generate(generator, entry, coherent)
            heads = {
                lang: Heads(
                    settlement.name, settlement.seed, note_heads(settlement, lang, players=players)
                )
                for lang in languages
            }
        except Exception as exc:  # one burg must not stop the world
            say(f"Error: {entry.source.name}: {exc}")
            result.errors += 1
            result.skipped += 1
            yield Step("generating", number, len(chosen))
            continue
        towns[entry.id] = make_town(settlement, entry.id, plan)
        for lang in languages:
            writers[lang].heads[entry.id] = heads[lang]
            records[lang][entry.id] = record_of(entry, settlement, lang)
        yield Step("generating", number, len(chosen))

    done: list[int] = []
    todo = [e for e in chosen if e.id in towns]
    for number, entry in enumerate(todo, 1):
        _progress(say, "writing", number, len(todo))
        try:
            settlement = generate(generator, entry, coherent)
            pairs = tie_pairs(towns[entry.id], towns, plan)
            settlement.ties = [mine for mine, _ in pairs]
            for lang in languages:
                writer = writers[lang]
                links = nearby_links(records[lang], settlement.world, lang)
                links += partner_links(records[lang], partner_ids(settlement.trade), entry.id)
                notes = with_links(
                    build_notes(settlement, lang, players=players),
                    entry.id,
                    writer.layout.state_key(state_of(entry)),
                    pairs,
                    links,
                    writer.heads,
                )
                writer.write(writer.burg_files(entry.id, notes, settlement.seed))
        except RunError:
            raise
        except Exception as exc:
            say(f"Error: {entry.source.name}: {exc}")
            result.errors += 1
            result.skipped += 1
            yield Step("writing", number, len(todo))
            continue
        result.written += 1
        result.ties += len(settlement.ties)
        done.append(entry.id)
        yield Step("writing", number, len(todo))

    if done:
        for lang in languages:
            writer = writers[lang]
            recs = [records[lang][i] for i in done]
            groups = group_records(recs)
            views = state_views(groups, entries, lang)
            provinces = province_views(groups, entries, lang, views)
            index = index_notes(groups, lang, writer.layout, views, provinces, players)
            if isinstance(writer, ObsidianWriter):
                writer.write(writer.index_files(index))
            else:
                assert isinstance(writer, FoundryWriter)
                writer.write(writer.index_files(index, recs))
        yield Step("index", 1, 1)


def export_world(
    folder: Path,
    out: Path,
    *,
    fmt: str = "obsidian",
    languages: Sequence[Language] = (Language.EN,),
    state: str | None = None,
    players: bool = False,
    coherent: bool = False,
    force: bool = False,
    say: Callable[[str], None] | None = None,
) -> Result:
    """Write the vault or the journal of a folder of profiles (or of one of its states) to ``out``."""
    say = say or (lambda line: print(line, file=sys.stderr))
    entries, problems = load_entries(folder, say)
    steps = world_steps(
        entries,
        result := Result(errors=problems),
        lambda files: write_tree(out, files, force=True),
        fmt=fmt,
        languages=languages,
        state=state,
        players=players,
        coherent=coherent,
        say=say,
    )
    prepare_output(out, force)
    for _ in steps:
        pass
    say(
        f"{result.written} settlements written to {out} with {result.ties} ties"
        + (f"; {result.skipped} skipped" if result.skipped else "")
    )
    return result
