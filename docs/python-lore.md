# Python: enclave settlements and city lore

The `python/` project (package `fantasy_lore`) holds two related tools. Both use
the data files in `data/`; the dice tables are Open Game Content (`LICENSE-OGL.txt`).

| Tool | Module | Input | Output |
|---|---|---|---|
| Settlement generator | `fantasy_lore.enclave` (`EnclaveGenerator`) | dice tables in `fantasy_lore/tables.py` | procedural settlements (JSON / text) |
| Place library | `fantasy_lore.lore_library` | `enclave_lore.json` (shipped in the package) | place queries (`fantasy-lore lore ...`) |

## Setup

```bash
cd python
pip install -e ".[dev]"
pytest
```

Requires Python 3.10+; there are no runtime dependencies. Installing registers the
`fantasy-lore` command (`python -m fantasy_lore` is equivalent).

### Data directory

The place library reads `enclave_lore/enclave_lore.json`. Without a data directory it uses the
copy shipped inside the package (`fantasy_lore/data/enclave_lore.json`, which is also
`data/enclave_lore/enclave_lore.json` of the repository: a test checks they are the same bytes).
The directory is resolved by `fantasy_lore/paths.py` (`data_dir()`, `lore_json()`,
`lore_output_dir()`) in this order:

1. the `--data-dir PATH` option of the CLI (or the argument of the path functions),
2. the `FANTASY_LORE_DATA_DIR` environment variable,
3. the copy of `enclave_lore.json` packaged with the library (the default for `lore_json()`
   when neither of the above is given).

With a data directory, `lore_json()` is `<data dir>/enclave_lore/enclave_lore.json`, e.g.
`fantasy-lore --data-dir ~/lore-data lore stats` or `export FANTASY_LORE_DATA_DIR=~/lore-data`.

Settlement generation needs no data files.

## Bilingual lore (English and Spanish)

All the lore is written in English and in Spanish at the same time. A settlement is
generated once (one sequence of dice rolls) and its narrative is built twice from the finished
fields, so both languages tell exactly the same facts; neither draws any dice. The same
holds for the places of the library, whose English and Spanish texts come from one template choice.
Spanish follows the vocabulary of the source book: *puesto comercial*,
*pueblo*, *villa*, *ciudad*, *capital*, *fortificación*, *afluencia de visitantes*, *fuerzas
del orden*, *lugar de culto*...

- **Command line**: `generate` and the lore commands (`lore list | search | show |
  stats`) take `--lang en|es|both` (`-l`), default `both`. For `summary`, `full` and `lore`,
  `both` prints the English version first and the Spanish one after it, each under a heading
  (`==== ENGLISH ====`, `==== ESPAÑOL ====`). `--format json` always carries both languages and
  ignores `--lang`. The interactive menu shows and exports both.
- **Encoding**: the CLI writes UTF-8 to the console, to pipes and to `-o FILE`, whatever the
  Windows code page (`fantasy_lore.cli.run` reconfigures `stdout` and `stderr`).
- **Names**: a settlement's name is a proper name, the same in both languages (see
  "Proper names" below); only the heading that states the type changes (`Village: Cindercot` /
  `Pueblo: Cindercot`). A name given with `--name` or by a profile is never changed.
- **Library**: `settlement.lore` is a `LocalizedText(en, es)`; `.get(Language.ES)` picks one.
  `settlement_summary` / `settlement_full(settlement, language=Language.EN)` produce the whole
  report in either language, and `export_to_text(settlement, language=None)` returns one
  language, or both under their headings when `language` is `None`.
- **JSON**: `"lore"` is an object `{"en": "...", "es": "..."}`. Every other field stays
  canonical English data (labels such as `"Coast"` or `"Very High"` are identifiers that code
  compares, not text to read); the Spanish version of those values appears only in the
  reports and in the Spanish lore. The place JSON (`enclave_lore.json`) has `{"en", "es"}`
  objects for `name`, `description` and `lore`, and `{"en": [...], "es": [...]}` for
  `characteristics`.
  **Breaking change:** `lore` used to be a single string and is now this `{"en", "es"}` object,
  in settlements and in places. `lore list --json` does not include the lore of the places
  (name, type, description, enclave type and characteristics only); use `lore show` or the
  `enclave_lore.json` file for the text.

### The sheet of a burg from an Azgaar world

`world.sheet` of a profile (coat of arms, meaning of the name, notes, markers, events) is told in
both languages by `heraldry.py` (with its tables `heraldry_tables.py` and `heraldry_charges.py`),
`name_meaning.py` and `world_sheet_lore.py`. The vocabulary is held here, not in the TypeScript
package: a term with no translation is left out of that language, never shown raw. The notes are
the game master's: they are in the master block of the full report and never in a copy for the
players. See [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md#the-burgs-own-sheet-worldsheet). To add a
charge, add one line to `heraldry_charges.py` (`key = english ; spanish ; gender`).

### A whole world (`world`)

```bash
fantasy-lore world DIR --output OUT [--format html|markdown|json] [--lang en|es]
                   [--state NAME] [--players] [--coherent] [--force]
```

`DIR` holds the profiles `fantasy-city world --profiles` wrote. One file per burg and an index
(`index.html`, `index.md` or `index.json`) go to `OUT`, which must be empty (or `--force`, which
never deletes). The pages tell the nearest burgs (`world.nearby`) with links, and each pair of
neighbouring towns gets ties between their people and factions. Modules: `world_run` (the run),
`world_pages` (pages and index), `world_ties` (the plan and the ties), `world_ties_text` (the
wordings) and `world_ties_report` (the section). See
[AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md#ties-with-other-towns). The live world of 637 burgs takes
about 10 seconds and 51 MiB at most.

### Adding or fixing a translation

1. `fantasy_lore/translations_es.py` holds `CATALOG`, a dictionary from the English string to
   the Spanish one (labels and descriptions of every table, shops, services, landmarks,
   adversities, report labels...). Add the new English string there.
2. If one English word needs two Spanish forms depending on what it describes (gender or
   number: *"Good"* is *Bueno* for the condition but *Buena* for the morale), add the
   exception to `CONTEXTUAL` as `("Good", "condition"): "Bueno"`. The context is the field
   name used by the code (`condition`, `morale`, `law_enforcement`, `garrison_size`...);
   descriptions use `<field>_description`. The plain `CATALOG` entry is the fallback.
3. A missing key never crashes: `translate()` logs a warning (`missing translation (es)...`) and
   returns the English text. `tests/test_i18n.py` walks every string of `tables.py` and 1800
   generated settlements (6 types x 300 seeds) and fails if any is untranslated or if English
   is left in the Spanish lore.
4. Places: the library is `enclave_lore.json`: add the place with its `en` and `es` texts there (and
   in `python/fantasy_lore/data/`, the packaged copy). Places are keyed on the English name.
5. New narrative templates must have the same facts in both languages (a template of
   `_lore_en` needs its `_lore_es`) and must not put a table value where it has to agree with
   a noun: use a neutral slot (`Al mando: {leadership}`, a list after a colon) or one phrase per
   value. The prose of the settlements
   uses the per-label phrase dictionaries of `prose_es.py` (and `prose_en.py` for English); a test checks that each covers
   every label of its table.
6. Regenerate the Spanish goldens with `UPDATE_SNAPSHOTS=1 python -m pytest
   tests/test_text_snapshots.py`; this only rewrites `*.es.txt` (the English goldens are
   never regenerated).

## 1. Settlement generator

Generates a settlement by "rolling dice" through the book's tables, cascading
modifiers forward (a roll never changes earlier results). Output is reproducible
for a given seed.

### Settlement types

`SettlementType`: `TRADING_POST`, `VILLAGE`, `VILLA`, `CITY`, `CAPITAL`,
`FORTIFICATION`. Their values (used in the JSON) are the snake_case names:
`trading_post`, `village`, `villa`, `city`, `capital`, `fortification`. All six have
generators.

### The steps

Every generator subclasses `SettlementGenerator` (`generators/base.py`), whose
`generate()` runs the same four steps in a fixed order:

1. `_basic_info` - location, age, specialty, visitor flow, condition, size.
2. `_community` - demographics, population density, leadership, law
   enforcement, crime rate, wealth, attitude.
3. `_places` - shops (count depends on size), services, worship
   places. Types add their own data (landmarks for cities, garrison, purpose and
   morale for fortifications).
4. `_lore_en` and `_lore_es` - the narrative text in English and in Spanish, from the
   generated fields (no dice); the base class stores both in `settlement.lore`.

After the profile is applied, and only when no name was given, the settlement is named from
its type and its final location (see "Proper names"). The number that used to name it
(`Village #754`) is still drawn from the dice and thrown away, so every other field of a given
type and seed is exactly what it was.

The dice tables are module-level constants in `fantasy_lore/tables.py`
(`CITY_LOCATION`, `COMMON_CRIME_RATE`, ...); `generators/GENERATORS` maps each
`SettlementType` to its class.

Modifier cascade (trading post): age modifies visitor flow; visitor flow modifies
size and crime; condition modifies wealth; law enforcement and population density
modify crime.

### Command line

```bash
fantasy-lore lore list [--type shop] [--json]   # shop | service | worship | location | district | fortification
fantasy-lore lore search inn               # also: lore search posada, lore search "médico" or "MEDICO"
fantasy-lore lore show Blacksmith          # or: lore show herrero (--lang en|es|both)
fantasy-lore lore export-type shop shops.json
fantasy-lore lore stats
fantasy-lore --data-dir /path/to/data lore stats   # use <data dir>/enclave_lore/enclave_lore.json
```

`lore build` no longer exists: the JSON is the source, not a build output.

### Library

```python
from fantasy_lore import LoreLibrary, PlaceType
from fantasy_lore.paths import lore_json

lib = LoreLibrary.load(lore_json())
places = lib.all_places
shops = [p for p in places if p.place_type == PlaceType.SHOP]
```

Each `Place` has a localized `name`, `description` and `lore` (`LocalizedText`), localized
`related_characteristics` (`LocalizedList`), `place_type` and `enclave_type` (`general` or
`pregenerated`). The English name is the key of the place (`Baker` / `Panadero`, `Inn` /
`Posada`). `lore search` and `lore show` match the name in either language, ignoring case and
accents. `LoreLibrary.load` and `LoreLibrary.export_json` are exact inverses
(`place_from_dict` / `place_to_dict` for one place): loading the committed file and exporting it
gives the same bytes.

### Examples

`python/examples/lore_examples.py` walks through filtering by type, searching,
custom exports and statistics:

```bash
python examples/lore_examples.py
```

It loads the library and writes `shops_only.json` and `services_guide.md` into `data/enclave_lore/`.

## Tests

`python/tests/` covers every settlement type with a fixed seed, determinism,
exports, golden-file snapshots (English and Spanish text, JSON), the translation catalog, the place library (load/export round trip, queries), the data-dir
resolution and the `fantasy-lore` CLI (including the interactive menu, driven with
patched `input`).

## Historical material

Earlier status reports and per-feature guides (including the Spanish rules
explanation `ENCLAVE_GUIDE_ES.md`) were removed from the repository. They remain in
git history and describe code that no longer exists:

```bash
git show adf2ef1:docs/archive/ENCLAVE_GUIDE_ES.md
```
