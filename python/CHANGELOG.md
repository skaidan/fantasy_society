# Changelog (fantasy-lore, Python)

## Unreleased

- Added: `fantasy-lore world DIR --output OUT [--format html|markdown|json] [--lang en|es]
  [--state NAME] [--players] [--coherent] [--force]`, a whole Azgaar world at once: one page per
  burg, an index grouped by state and province with links, and ties between neighbouring towns.
  New modules `world_run`, `world_pages`, `world_ties`, `world_ties_text` and `world_ties_report`.
  `Settlement.ties` holds the ties (empty outside a world run, so single output is byte-identical).
  Ties have 17 kinds with 3 wordings in English and Spanish, use their own random stream per
  pair of towns and tell secrets only in the game master's copy.
- Added: `world.id` and `world.nearby` (up to 5 nearest burgs with direction, distance, unit and
  route) in the profile, validated like the schema and told in the lore and in the WORLD / MUNDO
  section. A profile without them gives byte-identical output.

- Added: the burg's own sheet. A profile's `world.sheet` (coat of arms, meaning of the name, notes,
  markers, events) is validated like the rest of the world block and told in the lore and in the
  WORLD / MUNDO section, in English and Spanish. New modules `world_sheet`, `heraldry`,
  `heraldry_tables`, `heraldry_charges`, `name_meaning` and `world_sheet_lore`. The notes are for the
  game master only: they are in the master block and absent from the players' text, Markdown, HTML
  and JSON. A profile without a sheet gives byte-identical output.
- The `lore` commands (`list`, `search`, `show`, `export-type`, `stats`) read the place library
  from `enclave_lore.json`, which now ships inside the package
  (`fantasy_lore/data/enclave_lore.json`, the same bytes as `data/enclave_lore/enclave_lore.json`).
  They work in English and Spanish with no other file. `--data-dir` / `FANTASY_LORE_DATA_DIR`
  still point at another `enclave_lore/enclave_lore.json`.
- Removed `lore build`, the book extractors (`EnclaveAnalysisExtractor`,
  `EnclavesMarkdownExtractor`), the lore template builder (`LoreBuilder`), `DEFAULT_LORE_SEED`,
  `paths.enclaves_md` / `paths.analysis_md` and the translation tables only they used. The JSON
  is the source of the library; the book is not needed.
- `fantasy_lore.lore_builder` is now `fantasy_lore.lore_library`. New `LoreLibrary.load`,
  `place_from_dict` and `paths.lore_json`; `LoreLibrary.export_json` is its exact inverse.
- Removed `LoreLibrary.export_markdown`; `data/enclave_lore/enclave_lore.md` is no longer generated and was removed.
