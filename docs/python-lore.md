# Python: enclave settlements and city lore

The `python/` project (package `fantasy_lore`) holds two related tools. Both are
based on the Spanish RPG supplement *Enclaves Espectaculares* and use the data
files in `data/`.

| Tool | Module | Input | Output |
|---|---|---|---|
| Autobuild | `fantasy_lore.autobuild_system` | dice tables hardcoded in the module | procedural settlements (JSON / text) |
| Lore builder | `fantasy_lore.lore_builder` | `data/enclaves.md`, `data/ENCLAVE_ANALYSIS.md` | `data/enclave_lore/` (JSON + Markdown) |

## Setup

```bash
cd python
pip install -e .[dev]
pytest
```

Requires Python 3.10+; there are no runtime dependencies. Run every command below
from `python/`. Paths to `data/` are resolved by `fantasy_lore/paths.py`
(`REPO_ROOT`, `DATA_DIR`, `ENCLAVES_MD`, `ANALYSIS_MD`, `LORE_OUTPUT_DIR`), so the
working directory does not matter for data access.

On Windows consoles the tools print emoji and box characters; set
`PYTHONIOENCODING=utf-8` if you see `UnicodeEncodeError`.

## 1. Autobuild system

Generates a settlement by "rolling dice" through the book's tables, cascading
modifiers forward (a roll never changes earlier results). Output is reproducible
for a given seed.

### Settlement types

`SettlementType`: `TRADING_POST` (Puesto Comercial), `VILLAGE` (Pueblo), `VILLA`,
`CITY` (Ciudad), `CAPITAL`, `FORTIFICATION` (Fortificacion). All six have
generators.

### The three steps

1. **Basic information** - location, age, specialty, visitor flow, condition, size.
2. **Community** - demographics, population density, leadership, law
   enforcement, crime rate, wealth, attitude.
3. **Places of interest** - shops (count depends on size), services, worship
   places. Types add their own data (districts for cities, garrison, purpose and
   morale for fortifications).

Modifier cascade (trading post): age modifies visitor flow; visitor flow modifies
size and crime; condition modifies wealth; law enforcement and population density
modify crime.

### Command line

```bash
# Interactive menu (generate, view, export to ./enclave_autobuild/)
python -m fantasy_lore.autobuild_cli

# Alternative interactive CLI
python -m fantasy_lore.enclave_cli

# Full non-interactive report: all fields, every shop/service, lore
python -m fantasy_lore.full_info FORTIFICATION 6578
python -m fantasy_lore.full_info CITY --seed 9999
python -m fantasy_lore.full_info --type VILLA --seed 555
python -m fantasy_lore.full_info            # random type and seed

# Built-in demo of all six types
python -m fantasy_lore.autobuild_system
```

`full_info` type aliases: `FORT`/`FORTIFICATION`, `PUEBLO`/`VILLAGE`, `VILLA`,
`CIUDAD`/`CITY`, `CAPITAL`, `TRADING`/`POST`/`TRADING_POST`.

### Library

```python
from fantasy_lore import EnclavAutobuildSystem, SettlementType

system = EnclavAutobuildSystem()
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

The class name `EnclavAutobuildSystem` (sic) is public API and is kept as is.

## 2. Lore builder

Extracts places (shops, services, worship places, pregenerated locations) from
the two data files and generates template-based narrative lore for each
(about 120 places).

### Command line

```bash
python -m fantasy_lore.lore_builder            # build and export both formats
python -m fantasy_lore.lore_cli build
python -m fantasy_lore.lore_cli export         # JSON + Markdown to data/enclave_lore/
python -m fantasy_lore.lore_cli list [json]
python -m fantasy_lore.lore_cli search inn
python -m fantasy_lore.lore_cli details Blacksmith
python -m fantasy_lore.lore_cli filter shop    # shop | service | worship | location | district | fortification
python -m fantasy_lore.lore_cli export-type shop shops.json
python -m fantasy_lore.lore_cli stats
python -m fantasy_lore.lore_cli help
```

Running the builder or CLI rewrites `data/enclave_lore/enclave_lore.json` and
`.md`; lore text contains random variation, so expect diffs after a run.

### Library

```python
from fantasy_lore import EnclaveLorelibrary, PlaceType
from fantasy_lore.paths import ANALYSIS_MD, ENCLAVES_MD, LORE_OUTPUT_DIR

lib = EnclaveLorelibrary(str(ANALYSIS_MD), str(ENCLAVES_MD))
places = lib.build()
lib.export_json(str(LORE_OUTPUT_DIR / "enclave_lore.json"))
lib.export_markdown(str(LORE_OUTPUT_DIR / "enclave_lore.md"))

shops = [p for p in places if p.place_type == PlaceType.SHOP]
```

Each `Place` has `name`, `place_type`, `description`, `enclave_type`
(`general` or `pregenerated`), `characteristics` and `lore`.

Classes: `EnclaveAnalysisExtractor` (reads `ENCLAVE_ANALYSIS.md`),
`EnclavesMarkdownExtractor` (reads `enclaves.md`), `LoreBuilder` (templates per
place type), `EnclaveLorelibrary` (orchestrator and exporters).

### Examples

`python/examples/lore_examples.py` walks through filtering by type, searching,
custom exports and statistics:

```bash
python examples/lore_examples.py
```

It writes `shops_only.json` and `services_guide.md` into `data/enclave_lore/`.

## Tests

`python/tests/` covers every settlement type with a fixed seed, determinism,
exports, the lore builder against `data/*.md`, and the interactive CLI's display
code (no stdin needed).

## Historical material

Earlier status reports and the original per-feature guides (including the Spanish
rules explanation `ENCLAVE_GUIDE_ES.md`) are in `docs/archive/`. They may describe
removed code or outdated limitations (for example "only trading posts are
implemented").
