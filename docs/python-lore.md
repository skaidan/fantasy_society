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

`SettlementType`: `TRADING_POST` (Puesto Comercial), `VILLAGE` (Pueblo), `VILLA`,
`CITY` (Ciudad), `CAPITAL`, `FORTIFICATION` (Fortificacion). All six have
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

`--type` is a case-insensitive `SettlementType` name (`TRADING_POST`, `VILLAGE`,
`VILLA`, `CITY`, `CAPITAL`, `FORTIFICATION`). `--format` is `full` (default for one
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

`Settlement` is a dataclass with `settlement_type`, `name`, `seed`, the step 1-3
fields above, plus `characteristics`, `modifiers` and `lore`. Type-specific
extras (`districts`, `garrison_size`, `garrison_soldiers`, `purpose`, `morale`)
exist on the matching types. Omit `seed` for a random result; the same seed gives
the same settlement.

## 2. Lore builder

Extracts places (shops, services, worship places, pregenerated locations) from
the two data files and generates template-based narrative lore for each
(about 120 places).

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

Earlier status reports and the original per-feature guides (including the Spanish
rules explanation `ENCLAVE_GUIDE_ES.md`) are in `docs/archive/`. They may describe
removed code or outdated limitations (for example "only trading posts are
implemented").
