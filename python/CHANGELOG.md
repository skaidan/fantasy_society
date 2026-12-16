# Changelog (fantasy-lore, Python)

## Unreleased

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
