# Roadmap: code quality and architecture

Plan for bringing both subprojects to a maintainable state. Phases are done in
order, one branch and PR each. Rule for every phase: **generator output must not
change unless the phase says so** — the seed-based snapshot tests
(`python/tests/test_snapshots.py`) are the guard. Regenerate goldens with
`UPDATE_SNAPSHOTS=1 pytest` only when a change in output is intended.

Status legend: `[x]` done, `[ ]` pending.

## Phase 0 — Safety net ✅

- [x] Seed-based snapshot tests for the 6 settlement types (seeds 1, 42, 6578)
- [x] Ruff and mypy configured in `python/pyproject.toml`; safe autofixes applied (510 → 0 issues)
- [x] GitHub Actions CI: Python job (ruff, format, mypy, pytest) and TypeScript job (tsc, eslint, prettier, jest)

## Phase 0.5 — Green CI ✅

- [x] Minimum Python raised to 3.10 (3.9 is EOL and unavailable on current runners)
- [x] CI: current action versions, Node 22, Python 3.10 / 3.13 matrix, all check steps reported
- [x] Fix the 3 ESLint errors in `PopulationDistributor`
- [x] Apply prettier to the 20 unformatted TypeScript files; force LF line endings via `.gitattributes`

## Phase 1 — Bugs and build ✅

TypeScript
- [x] Align the module system: `package.json` declared `"type": "module"` but `tsconfig` emits CommonJS, so `dist/` could not run. CommonJS was kept (`"type": "module"` removed) for ts-jest/ts-node simplicity and because no consumer needs ESM; ESM consumers can still import CJS
- [x] Remove the path aliases (`@validators/*`, `@types/*`, …): `tsc` does not rewrite them, so `dist/` breaks at runtime, and `@types/*` collides with the npm scope
- [x] Complete the public API in `src/index.ts`: export the services (`BuildingClassifier`, `CityAnalyzer`, `PopulationDistributor`) and `utils/random`
- [x] Add `exports`, `types` and `files` to `package.json`
- [x] Make the `clean` script cross-platform (`rimraf` instead of `rm -rf`)
- [x] `npm run typecheck` covers `src` and `tests` (`tsconfig.test.json`), and CI runs it plus `npm run build`; `engines.node` is `>=20`

Python
- [x] `DiceRoller` must own a `random.Random(seed)` instance instead of seeding the global `random` module; pass it everywhere, settlement names included
- [x] Batch generation in `enclave_cli.py` asks for a seed and then ignores it
- [x] Library code raises on missing input files instead of printing and continuing with empty content; replace `print` in library code with `logging`
- [x] Seed the lore builder so `data/enclave_lore/` is reproducible
- [x] String seeds in the CLI used Python's per-process randomized `hash()`; replaced by a stable `seed_from_text` (SHA-256)

## Phase 2 — Python architecture

- [ ] Move the dice tables out of code (a `tables/` module or JSON), sharing the common ones (location, age, condition — today `location_table` is copied 6 times)
- [ ] `BaseSettlementGenerator` with the fixed steps (basic info → community → places → lore); each type only declares its tables and lore template
- [ ] Type `Settlement`: base fields plus optional typed sections (`CityDetails`, `FortificationDetails`, …) instead of ~17 attributes added at runtime and `hasattr` checks in the CLIs
- [ ] Structured table entries (`key`, `label`, modifiers) instead of `"Label - description"` strings parsed with `'Strategic' in str(...)`
- [ ] Separate formatting (text, JSON, Markdown) from generation
- [ ] One CLI with argparse subcommands (`fantasy-lore generate | show | lore | interactive`) registered in `[project.scripts]`, replacing `autobuild_cli.py`, `enclave_cli.py`, `full_info.py` and `lore_cli.py`
- [ ] Real extraction in `lore_builder.py` (today the regex already contains the names it "extracts")
- [ ] Fix misspelled public names (`EnclavAutobuildSystem`, `EnclaveLorelibrary`) and unify identifier language (`_paso_1` → English), without deprecated aliases
- [ ] Data directory configurable (argument / env var); `paths.py` only as default, so non-editable installs work
- [ ] Enable mypy `check_untyped_defs` (209 errors today, almost all from `Optional` settlement state; should vanish with the refactor)

## Phase 3 — TypeScript architecture

- [ ] One `Rng` interface in `utils/random.ts` (Mulberry32), injected into every service and generator. Replaces the 6 current PRNG implementations; IDs must come from it too, not `Math.random()`
- [ ] Split `PopulationDistributor` (731 lines): distribution, household roles, statistics. Move its types to `src/types/` and drop the unused `_city` / `_classifier` constructor parameters
- [ ] Type guards instead of `as unknown as` casts in `CityAnalyzer`; validator returns a typed result instead of `string[]` + cast in the parser
- [ ] No `console` / `process.env.DEBUG` in library code (`SocietyGenerator`)
- [ ] ESLint 9 flat config + typescript-eslint v8

## Phase 4 — Cleanup and scope

- [ ] Remove the unfinished society generators (`SocietyGenerator`, `FactionGenerator`, `NPCGenerator`) and the `Society` model; the TypeScript side is "cities only"
- [ ] Stop versioning `data/enclave_lore/` or always generate it with a fixed seed
- [ ] Delete `docs/archive/` (kept in git history)
- [ ] Update README and guides; design the new city → enclave integration

## Decisions

| Decision | Status |
|---|---|
| Minimum Python version | 3.10 (taken in phase 0.5) |
| Society generators in TypeScript: finish or remove | remove (phase 4) |
| Break CLI / class names or keep deprecated aliases | break, no aliases (phase 2) |
| Delete `docs/archive/` | delete (phase 4) |
