# Python: enclave settlements and city lore

The `python/` project (package `fantasy_lore`) holds two related tools. Both are
based on the Spanish RPG supplement *Enclaves Espectaculares* and use the data
files in `data/`.

| Tool | Module | Input | Output |
|---|---|---|---|
| Settlement generator | `fantasy_lore.enclave` (`EnclaveGenerator`) | dice tables in `fantasy_lore/tables.py` | procedural settlements (JSON / text) |
| Lore builder | `fantasy_lore.lore_builder` | `data/enclaves.md`, `data/ENCLAVE_ANALYSIS.md` | `data/enclave_lore/` (JSON + Markdown) |

## Setup

```bash
cd python
pip install -e ".[dev]"
pytest
```

Requires Python 3.10+; there are no runtime dependencies. Installing registers the
`fantasy-lore` command (`python -m fantasy_lore` is equivalent).

### Data directory

The lore builder reads `enclaves.md` and `ENCLAVE_ANALYSIS.md` and writes to
`enclave_lore/`. The directory holding them is resolved by `fantasy_lore/paths.py`
(`data_dir()`, `enclaves_md()`, `analysis_md()`, `lore_output_dir()`) in this order:

1. the `--data-dir PATH` option of the CLI (or the argument of the path functions),
2. the `FANTASY_LORE_DATA_DIR` environment variable,
3. the repository's `data/` folder, which only exists in a repository checkout
   (editable install). With a regular install, pass `--data-dir` (before or after
   the subcommand) or set `FANTASY_LORE_DATA_DIR`, e.g.
   `fantasy-lore --data-dir ~/lore-data lore build` or
   `export FANTASY_LORE_DATA_DIR=~/lore-data`.

Settlement generation needs no data files.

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
   places. Types add their own data (districts for cities, garrison, purpose and
   morale for fortifications).
4. `_lore` - narrative text from the generated fields.

The dice tables are module-level constants in `fantasy_lore/tables.py`
(`CITY_LOCATION`, `COMMON_CRIME_RATE`, ...); `generators/GENERATORS` maps each
`SettlementType` to its class.

Modifier cascade (trading post): age modifies visitor flow; visitor flow modifies
size and crime; condition modifies wealth; law enforcement and population density
modify crime.

### Command line

```bash
fantasy-lore generate --type CITY --seed 1234            # full report (all fields + lore)
fantasy-lore generate --type VILLA --seed-text dragon    # seed derived from text (= --seed 925260)
fantasy-lore generate --type FORTIFICATION --name "Fort Blackwood"
fantasy-lore generate                                    # random type and seed
fantasy-lore generate --type VILLAGE --count 5 --seed 100        # 5 summaries, seeds 100..104
fantasy-lore generate --type CITY --seed 1 --format json         # same JSON as export_to_json
fantasy-lore interactive                                 # menu: generate, batch, view, export
```

`--type` is a case-insensitive `SettlementType` name or value (`CITY` or `city`,
`TRADING_POST` or `trading_post`). `--format` is `full` (default for one
settlement), `summary` (default with `--count` > 1) or `json` (an array when
`--count` > 1). The seed is printed so any random result can be reproduced.

A demo of all six types lives in `python/examples/settlement_demo.py`.

### Library

```python
from fantasy_lore import EnclaveGenerator, SettlementType

system = EnclaveGenerator()
s = system.generate_settlement(SettlementType.FORTIFICATION, name="Fort Blackwood", seed=6578)

print(s.location, s.size, s.wealth, s.shops, s.services, s.worship_places)
print(s.lore)                              # narrative text

json_str = system.export_to_json(s)
text_str = system.export_to_text(s)
both = system.export_to_both(s)            # {"json": ..., "text": ...}

villages = system.generate_multiple(10, SettlementType.VILLAGE)
```

`Settlement` is a dataclass with the common fields (`settlement_type`, `name`,
`seed`, the step 1-3 fields, `modifiers`, `lore`) and an optional, typed `details`
section for the types that have extra data. Omit `seed` for a random result; the
same seed gives the same settlement.

### Settlement JSON

`export_to_json` (and `fantasy-lore generate --format json`) writes the whole
settlement. Rules:

- `settlement_type` is the enum value (`"city"`).
- Table results (location, age, specialty, visitor flow, condition, size,
  demographics, attitude, population density, leadership, law enforcement,
  crime rate, wealth) are `Entry` objects: `{"label": "Coast", "description":
  "Near water and maritime trade"}`. In text, an entry reads `"Coast - Near water
  and maritime trade"` (just the label when `description` is empty). A field a type
  does not roll has an empty label. Code compares `label`, never substrings.
- `shops`, `services` and `worship_places` are lists of strings; `modifiers` maps
  a modifier name to an integer; `lore` is the narrative text.
- `details` is `null` for trading posts and villas, otherwise an object:

| Type | `details` fields |
|---|---|
| `village` | `adversities` (list of strings), `adversities_count` |
| `city` | `districts` (list of `{name, population, character}`), `landmarks` |
| `capital` | `regions_influenced`, `government_buildings`, `landmarks` |
| `fortification` | `fortification_type`, `garrison_size`, `purpose`, `morale` (entries), `garrison_soldiers`, `military_features`, `support_features` |

In Python the same data is `settlement.details`, one of `VillageDetails`,
`CityDetails`, `CapitalDetails` or `FortificationDetails` (check with `isinstance`). `Entry`, the details classes and `District` are importable from `fantasy_lore`. The unused `Characteristic` class and `Settlement.characteristics` field were removed.

```json
{
  "settlement_type": "village",
  "name": "Village #237",
  "seed": 1,
  "location": {"label": "Desert", "description": "Arid lands"},
  "age": {"label": "Recent", "description": ""},
  "size": {"label": "Small", "description": ""},
  "shops": ["Baker", "Tailor"],
  "modifiers": {"density": -5, "adversity": -4},
  "details": {"adversities": [], "adversities_count": 0},
  "lore": "Village: Village #237\n..."
}
```

(abbreviated: the real output has every field.)

## 2. Lore builder

Parses places (shops, services, worship places) from the two data files: the
`PASO 3` tables of `ENCLAVE_ANALYSIS.md` and the shop, service and worship lists of the
pregenerated enclaves in `enclaves.md`, and generates template-based narrative lore for each
(about 80 places).

### Command line

```bash
fantasy-lore lore build                    # JSON + Markdown to <data dir>/enclave_lore/
fantasy-lore lore list [--type shop] [--json]   # shop | service | worship | location | district | fortification
fantasy-lore lore search inn
fantasy-lore lore show Blacksmith
fantasy-lore lore export-type shop shops.json
fantasy-lore lore stats
fantasy-lore --data-dir /path/to/data lore build   # use another data folder
```

`lore build` rewrites `enclave_lore.json` and `.md` in the output directory. It uses a
fixed seed (`DEFAULT_LORE_SEED`), so the committed files are reproduced exactly.

### Library

```python
from fantasy_lore import LoreLibrary, PlaceType
from fantasy_lore.paths import analysis_md, enclaves_md, lore_output_dir

lib = LoreLibrary(str(analysis_md()), str(enclaves_md()))
places = lib.build()
lib.export_json(str(lore_output_dir() / "enclave_lore.json"))
lib.export_markdown(str(lore_output_dir() / "enclave_lore.md"))

shops = [p for p in places if p.place_type == PlaceType.SHOP]
```

Each `Place` has `name`, `place_type`, `description`, `enclave_type`
(`general` or `pregenerated`), `characteristics` and `lore`.

Classes: `EnclaveAnalysisExtractor` (reads `ENCLAVE_ANALYSIS.md`),
`EnclavesMarkdownExtractor` (reads `enclaves.md`), `LoreBuilder` (templates per
place type), `LoreLibrary` (orchestrator and exporters).

### Examples

`python/examples/lore_examples.py` walks through filtering by type, searching,
custom exports and statistics:

```bash
python examples/lore_examples.py
```

It writes `shops_only.json` and `services_guide.md` into `data/enclave_lore/`.

## Tests

`python/tests/` covers every settlement type with a fixed seed, determinism,
exports, golden-file snapshots, the lore builder against `data/*.md`, the data-dir
resolution and the `fantasy-lore` CLI (including the interactive menu, driven with
patched `input`).

## Historical material

Earlier status reports and per-feature guides (including the Spanish rules
explanation `ENCLAVE_GUIDE_ES.md`) were removed from the repository. They remain in
git history and describe code that no longer exists:

```bash
git show adf2ef1:docs/archive/ENCLAVE_GUIDE_ES.md
```
