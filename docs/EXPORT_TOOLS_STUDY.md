# Export to Foundry VTT and Obsidian: study (phase 14)

What the two formats need, what was decided, and what is left out. Nothing here was fetched from
watabou or Azgaar; the only pages read are the public documentation listed under Sources.

## Sources

- Foundry VTT, "Journal Entries" (<https://foundryvtt.com/article/journal/>): a journal entry is a
  document with one or more pages; `@UUID[some-uuid]{label}` links to a document, a page or a
  header.
- Foundry VTT API v12, `BaseJournalEntryPage` (<https://foundryvtt.com/api/v12/classes/foundry.documents.BaseJournalEntryPage.html>):
  the page fields `type`, `title`, `text`, `sort` and `ownership`.
- Obsidian, "Internal links" (<https://obsidian.md/help/links>): `[[Note]]`, `[[Note|label]]`,
  paths from the vault root; `# | ^ : %% [[ ]]` may not work inside a link target.

The rest (the shape of the JSON, `keepId`, `<section class="secret">`, the forbidden file-name
characters) is from the maintainer's knowledge of Foundry v12/v13 and Obsidian and was not
checked against the running programs. See "What is not verified".

## Foundry VTT

- A **JournalEntry** has `_id`, `name`, `pages` (embedded documents), `folder`, `sort`,
  `ownership` and `flags`. A page of type `text` has `text: {format: 1, content: "<html>"}`
  (format 1 is HTML, 2 Markdown), `title: {show, level}`, `sort` and `ownership`
  (`default: -1` inherits the entry's).
- Ids are 16 alphanumeric characters. They are made here from the SHA-256 of
  `foundry:<seed>:<kind>:<index>:<language>` (the settlement name stands in for a missing
  seed) written in base 62: no random draw, the same seed gives the same bytes.
- Links: `@UUID[JournalEntry.<id>]{label}` between entries; inside an entry
  `@UUID[JournalEntry.<id>.JournalEntryPage.<id>]`. Both need the real ids.
- Hidden text: `<section class="secret">` inside a page is shown to the game master only.
  The game master's text of a note goes in one, and is not built for the players' copy.
- A **compendium pack** is LevelDB and needs a module to install: out of scope.

### Decisions

- One JSON per entry (`entries/NN-kind-name.json`, what "Import Data" on a journal entry takes)
  **and** one combined `journal.json` (`{"folder": ..., "entries": [...]}`) with
  `import-macro.js`, a script macro that creates the folder and the entries with
  `keepId: true`. Reason: the import of one file into an existing entry is expected to keep
  the id the entry already has (not the one in the file), so the links between entries would
  point nowhere; the macro keeps every id and needs no module. Without the links, the one-file
  import still gives the text.
- One entry per settlement, district, person, public faction and notable place; the game
  master's copy also has one entry per hidden faction. Entries sit in one folder named after the
  settlement; the districts are in a "Districts" / "Distritos" folder inside it, which
  `journal.json` lists under `folders` (only when there are districts) and the macro creates
  right after the first one. In a whole-world journal the districts sit in the folder of their burg.
- Ownership: the game master's copy is `default: 0` (nobody but the game master sees it), the
  players' copy `default: 2` (observer).
- Both languages: `en/` and `es/` folders, each complete, with different ids.

## Obsidian

- A vault is a folder of Markdown files. Notes link with `[[File name]]` or
  `[[File name|label]]`; the file name is the title of the note.
- Front matter (YAML): `name`, `type`, `seed`, `language`, `tags`, `aliases`, and `gm: true`
  on the notes that are only for the game master.
- File names cannot hold `* " \ / < > : | ? # ^ [ ]` (and `%%` breaks links): each is
  replaced by a space; a name that came out different keeps the real title as an alias. File names
  are unique in the vault ignoring case (`Name (2)`), so a link by name never clashes.
- Layout: the settlement note at the root; `Districts/`, `People/`, `Factions/`, `Places/`
  (`Distritos/`, `Gente/`, `Facciones/`, `Lugares/` in Spanish). `Districts/` exists only when the
  settlement has districts. With both languages, `en/` and `es/` are two vaults.
- A district note holds its kind and wealth (as the lore tells them: no wealth for a moderate
  district from content version 10), its size (with the inhabitants when the profile gives
  them), its paragraph, the count of each building type when the profile gives them, and
  lists of its notable places (those whose `district` is it), its people (those who live there
  or run a place that stands there) and its factions. The model has no seat for a faction, so a
  faction is tied to a district only through its leader and members: it is listed where one of
  them lives or works, and its own note lists those districts under "Present in". Nothing else
  is inferred. Hidden factions appear in a district only in the game master's copy, under "For
  the game master".
- Links: settlement to every note (the districts included) and back; person and place to their
  district and back; person to faction (leader, member), to the place
  they run, to relatives who are key characters and to the people and factions of their bonds;
  faction to leader, members and bonds; place to the people who run it. The parts for the game
  master (secret, hidden factions, secret bonds, the truths of the rumours) sit under
  "For the game master" at the end of the note and are not built for a players' copy.

## Command line

`fantasy-lore generate --format obsidian|foundry --output DIR [--lang en|es|both] [--players]
[--content N] [--force]`: one settlement, a folder (a zip would need a writer and is not needed).
`DIR` must be new or empty unless `--force`; nothing is deleted. The notes come from the same
report data as Markdown and HTML, so they follow `--content`; the other formats are untouched.

## A whole world

`fantasy-lore world DIR --output OUT --format obsidian|foundry [--state NAME] [--lang en|es|both]
[--players]` writes one vault or one journal for the world. Decisions:

- Obsidian layout: `Index.md`, `<State>/<State>.md`, `<State>/<Town>/<Town>.md` and
  `People|Factions|Places` under the town. The state is the folder because a world is read by
  state first; a town without a state goes under "Towns with no state".
- Equal names: every link is the path from the vault root, `[[State/Town/People/Name|Name]]`, which
  Obsidian resolves exactly, so two "Mara Holt" in two towns are two different notes with no
  suffix. File names stay unique inside a town (`Name (2)`); two towns of a state with one name
  are told apart by the burg id in the folder (`Town (12)`). The folders come from every profile
  of the folder, not from the run, so `--state` gives the same paths as the whole world.
- Ties: a town note lists the towns it is tied with and, where the tie names a person or a faction,
  that one and the one at the other end; both people link to each other. Nearby towns (the ones in
  the run) are links too.
- Foundry: folders world, state and town (nested), `index.json` (folders, world and state entries),
  one `burgs/<stem>.json` per town and a macro that takes the files together. Ids hash the burg id,
  its seed, the kind and the index, so they are unique across the world and the two languages.
- Towns are generated twice and written one by one, as `world` does; the notes of the world are
  never all in memory.

## The web page

The page offers "Obsidian vault (.zip)" and "Foundry VTT journal (.zip)" beside the other downloads.
`web.export_files` returns the files of `settlement_tree` as JSON and `web/src/zip.ts` (a store-only
zip writer, deterministic, no dependency) zips them, so the zip holds exactly the files
`generate --format obsidian|foundry --output DIR` writes for the same options (the smoke test compares
every file). For a burg of an Azgaar world the choice is (a): the burg alone as a settlement export
(`web.export_world_files`, from `world_run.burg_settlement`), its ties with other towns as plain text.
Reason: option (b), the burg with its tie partners path-qualified, needs the world export's two passes
on a subset plus a state note and an index that would link to towns not in the zip; (a) reuses
`settlement_tree` and cannot leave a link dangling. The whole world stays with `world --format`.

## Left out

- Districts have no note of their own (they are lines of the settlement and the person notes).
- Foundry: no actors, scenes or compendium packs.

## What is not verified

- That "Import Data" really keeps (or replaces) the entry id: the macro does not depend on it.
- That Foundry v13 still reads the page JSON as written here (no `_stats` is written; Foundry
  fills it in when it migrates).
- Nothing was opened in Foundry VTT or Obsidian; the tests check the files (links resolve, JSON
  parses, ids are unique and stable).
