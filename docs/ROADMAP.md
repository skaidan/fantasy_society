# Roadmap

The plan of the whole project: first bringing both subprojects to a maintainable state (phases 0
to 4), then the features (phases 5 onwards). Phases are done in order, one branch and PR each, and
every merged change is written down in [CHANGELOG.md](../CHANGELOG.md). Rule for every phase: **generator output must not
change unless the phase says so** — the seed-based snapshot tests
(`python/tests/test_snapshots.py`) are the guard. Regenerate all the goldens with
`python scripts/update_goldens.py` only when a change in output is intended.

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

## Phase 2a — Python structure ✅

- [x] Dice tables moved out of the generators into `tables.py` (one definition per distinct table; the identical crime-rate table of villa/city/capital is shared as `COMMON_CRIME_RATE`)
  - The original "share the common tables" idea turned out to apply only to the crime-rate table; the location, age and other tables differ per type.
- [x] `SettlementGenerator` base class with the fixed steps (basic info → community → places → lore); each type declares its tables and lore template
- [x] Formatting separated from generation (`formatting.py` returns strings; the CLI and the interactive menu only print)
- [x] One CLI with argparse subcommands (`fantasy-lore generate | lore | interactive`) registered in `[project.scripts]`, replacing `autobuild_cli.py`, `enclave_cli.py`, `full_info.py` and `lore_cli.py`
- [x] Misspelled public names fixed (`EnclaveGenerator`, `LoreLibrary`) and identifiers unified in English (`_paso_1` → `_basic_info`), without deprecated aliases
- [x] Data directory configurable (`--data-dir`, `FANTASY_LORE_DATA_DIR`). The built-in default only works from a repository checkout; non-editable installs must pass `--data-dir` or set `FANTASY_LORE_DATA_DIR`

## Phase 2b — Python model ✅

- [x] Type `Settlement`: base fields plus optional typed sections (`CityDetails`, `FortificationDetails`, …) instead of ~17 attributes added at runtime and `getattr` checks in `formatting.py`
- [x] JSON export omits class-specific fields (districts, garrison, …) because they are not dataclass fields; the typed sections must be included in the export
- [x] Structured table entries: `Entry(label, description)` replaces the `"Label - description"` strings, and code compares `label` instead of substrings. Modifiers were not folded into `Entry`; they stay as extra elements of the table tuples (e.g. `(Entry("Recent"), -5, -4)`)
- [x] `SettlementType` values in English (`puestos_comerciales` → `trading_post`, …); regenerate the golden snapshots and update `docs/JSON_SCHEMA.md` if affected
- [x] Real extraction in `lore_builder.py`: `ENCLAVE_ANALYSIS.md` is parsed from the `PASO 3` subsections (`Default:` / `Examples:` lines); `enclaves.md` from the `Tiendas` / `Servicios` list lines and the `Tamaño` of each `Lugar de culto` of the pregenerated enclaves. Known limits: only the pregenerated enclaves (not the generator tables of `enclaves.md`) are read; chapter tutorial examples and dice instructions are skipped; secret places of worship (`Secreto`) are not named; plural/singular names are merged by a simple Spanish rule; names stay in Spanish
- [x] Enable mypy `check_untyped_defs` (done: the typed sections removed the 33 `attr-defined` errors)

## Phase 3 — TypeScript architecture ✅

- [x] One `Rng` interface in `utils/random.ts` injected into every service (`createRng`, `RngOptions`), Mulberry32 only. Replaces the old LCG variants (one was degenerate, output stuck in ~[0.21, 0.25]); snapshots were updated deliberately for this
- [x] Split `PopulationDistributor` (731 lines): distribution, household roles, statistics. Move its types to `src/types/` and drop the unused `_city` / `_classifier` constructor parameters
- [x] Type guards instead of `as unknown as` casts in `CityAnalyzer`; validator returns a typed result instead of `string[]` + cast in the parser
- [x] No `console` / `process.env.DEBUG` in library code (`SocietyGenerator`)
- [x] ESLint 9 flat config + typescript-eslint v8
- [x] `BuildingClassifier` no longer overwrites public building types (temple, tavern, ...) with `common_house`; snapshots regenerated deliberately
- [x] Review fixes: the validator checks every feature (type, buildings/districts shape); household count used `rng.int(1)` (always 1, now 1-2); `BuildingClassifier` no longer drops buildings outside known districts; `unhoused` statistic computed; `CityAnalyzer` casts replaced by guards; city-config types exported from the package root (`BuildingOccupancy` there renamed `BuildingOccupancyConfig`); `typescript/CHANGELOG.md` added

## Phase 4 — Cleanup and scope ✅

- [x] Remove the unfinished society generators (`SocietyGenerator`, `FactionGenerator`, `NPCGenerator`) and the `Society` model; the TypeScript side is "cities only"
- [x] `data/enclave_lore/` stays versioned and is always generated with a fixed seed; a test checks that `enclave_lore.json` matches a fresh build (superseded: the JSON is now the source and is loaded by `LoreLibrary.load`)
- [x] Delete `docs/archive/` (kept in git history)
- [x] Update README and guides; design the new city → enclave integration ([INTEGRATION_DESIGN.md](INTEGRATION_DESIGN.md))

## Phase 4.5 — Complete and bilingual lore ✅

- [x] Bilingual lore (English and Spanish): every settlement and every place carries its complete lore in both languages, written from the same dice rolls; outputs show both by default (`--lang en|es|both`)
- [x] City → enclave integration: `fantasy-lore generate --profile`, districts stored for every settlement type, end-to-end CI job
- [x] Complete lore: the narrative of every settlement type tells every generated field in both languages (visitor flow, specialty, garrison, crime, wealth, full shop, service and worship lists, ...); the data for a given type and seed is unchanged, only the text; a coverage test iterates the dataclass fields
- [x] Districts are narrated in every settlement type: one short paragraph per district, in English and Spanish, from its stored type, wealth and inhabitants (`places/districts.py`)

## Phase 5 — Living settlements

Design: [LIVING_SETTLEMENTS.md](LIVING_SETTLEMENTS.md). Each part uses its own random
stream derived from the seed, so the fields generated today do not change.
In this order:

- [x] Proper names: a settlement with no name given gets one that fits its type and location, instead of "Village #754"
- [x] Notable places: some shops, services and worship places of each settlement get a name, a trait and a story
- [x] Rumours and adventure hooks, derived from the settlement's data (crime, adversities, morale, districts...) and from its notable places, with the truth behind each one in a separate section for the game master
- [x] Society, step 1: people, families and key characters (who rules, who keeps order, who leads worship, who runs each notable place)
- [x] Society, step 2: factions and the relations between people, families and factions, with their secrets
- [x] Society, step 3: rumours about people and factions
- [x] Society, step 4: optional census with every inhabitant of a village

## Phase 6 — Make more of the map

- [x] Use the rest of the city profile: walls, markets, guardhouses, noble estates and workshops are exported today but ignored by Python
- [x] Place shops, services and temples in their district; needs building counts per district in the profile
- [x] One command from the watabou JSON to the finished lore: `fantasy-city profile ... | fantasy-lore generate --profile -`, checked byte for byte in the integration CI job
- [x] A better guess of each district's wealth from the map (house size and density, distance to the centre, walls, noble, merchant and temple buildings), relative to the city, so not almost every district is moderate

## Phase 7 — Output and distribution

- [x] Export a settlement as Markdown and HTML, ready to print or to use in Obsidian
- [x] Review the rights to the content taken from the source book before publishing any package: the book is no longer in the repository; no prose or proper name of it is copied (checked for runs of five words or more); the dice tables are Open Game Content under OGL 1.0a, designated with the license and its notice in `LICENSE-OGL.txt`
- [x] Installable packages on PyPI and npm (prepared; first release pending, see `docs/RELEASING.md`). The Python package reads no data files to generate (only the `lore` commands need the user's own data directory) and ships `LICENSE` and `LICENSE-OGL.txt`, the OGL going with every copy of the tables; the npm package has no Open Game Content, so it ships only `LICENSE`
- [x] Web page: upload a map and see it next to its lore

## Phase 8 — Coherence

- [x] Optional rules between fields, to avoid odd combinations (a destitute city with every luxury shop). Off by default, because they change the data of a given seed

## Phase 9 — Worlds: watabou URLs and Azgaar

[Azgaar's Fantasy Map Generator](https://azgaar.github.io/Fantasy-Map-Generator/) makes whole
worlds, and the towns inside them (burgs) open in watabou's city generator with the same URL
format we read. The goal: from a world to the lore of each of its towns, with the world shaping
the story.

- [x] watabou URLs as an input: `fantasy-city fetch <url>` and `fantasy-city profile --url <url>` (watabou's own `export=json` option; the URL needs a `size`), the URL kept in the profile as its source; on the web page, a URL field that fills the settings and opens the export
- [x] Study what Azgaar gives us before building on it: the information of each burg's sheet in the editor (population, type, culture, religion, state, province, coat of arms, features, notes and legends), every export format (the `.map` save, the JSON exports) and any API or URL parameters it offers. Write down, field by field, what is there, how stable it is across versions, and what it can add to our lore. Done: [docs/AZGAAR_STUDY.md](AZGAAR_STUDY.md) (read against Azgaar 1.162.0 and a live export)
- [x] Read an Azgaar world export: its burgs (name, population, position, flags such as capital, port, walls, temple) and, for each, the watabou URL Azgaar builds for it (to confirm against Azgaar's code and exports when we start), so every town of a world goes through the URL input Done: `fantasy-city world` reads the Full and Minimal JSON and the `.map` save, rebuilds each burg's watabou link (621 of 621 equal Azgaar's), and writes a profile for every burg (map-less when there is no city map or no `--fetch`); the world context for the lore comes next
- [x] Use the world around each burg in its lore: state and its government, culture, religion, biome and neighbours. As with the map, the world wins over the dice. Done: the optional `world` block and `mapless` of the profile, the tables of [docs/AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md) (group to type, form of the state to government with a world-only Cooperative for Anarchy, land to location and village production), a world paragraph and `WORLD` section, the faith in the places of worship, and rumours about the neighbouring states
- [x] Enrich the lore with each burg's own sheet: what Azgaar already knows about a town (its religion and culture names, its coat of arms, its notes and legends, what it is known for) fills our fields and feeds the stories, instead of being rolled again
- [x] A whole world (or one state) at once: one settlement per burg, people and factions that know the neighbouring towns, and an index in Markdown and HTML. Done: `fantasy-city world --profiles DIR [--state ID|NAME]` writes each burg's `world.nearby`, and `fantasy-lore world DIR --output OUT` writes one page per burg, the ties between neighbouring towns and an index ([AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md#the-nearest-burgs-worldnearby))

## Phase 10 — The web page

- [x] The city map on the page was drawn upside down, as if south were north: watabou's coordinates grow to the north and SVG's grow downwards. The page now draws it the way watabou shows it, and a test pins the orientation
- [x] Redesign the web page: an atlas sheet where the map is the page (two panes on wide screens, one column on phones), the colours taken from the map in a light and a dark theme, Alegreya and Alegreya Sans self-hosted, a map you can zoom, pan and point at (a card with each district's name, type, wealth and population), and the report styled to match. Designed with Anthropic's `frontend-design` guidance; the page stays static and keeps every feature

## Phase 11 — Much more lore

- [x] Many more options everywhere the lore draws from: narrative sentences, people (traits, wants, secrets, roles), families, factions and their goals, relations, rumours and their truths, notable places, districts and names, in English and Spanish. Count today's variants per pool first, find the ones players see repeated soonest, and grow them by an order of magnitude. A new option in a dice table changes what an existing seed gives, so decide first how to keep old seeds (a content version in the output, or new options only in pools that are not dice tables). The count and the options are in [LORE_VARIANTS.md](LORE_VARIANTS.md). The steps of its section 5:
  - [x] Count the variants of every pool and how soon a reader meets a repeat (`scripts/count_lore_variants.py`)
  - [x] A content version, so old seeds keep their text (`--content N`, version 1 is the first lore)
  - [x] Traits, wants and secrets of the people (content versions 2 and 3)
  - [x] Rumours about the place, the world and the people, and their truths (content version 4)
  - [x] Reasons of the relations (content version 5)
  - [x] Goals and methods of the factions (content version 6)
  - [x] Why a head of household lives alone (content version 7)
  - [x] Notable places: traits and stories (content version 8)
  - [x] Frames chosen by position (people, faction and place paragraphs): a hash of the settlement instead, and many more frames (content version 9)
  - [x] Many more factions, 36 more kinds of faction, more named people to lead them, and no "moderate" wealth in the text (content version 10)
  - [x] Professions, and the label prose of the fortification, village and other generators (content version 11)
  - [x] Districts, and the world and map sentences (content version 12)
  - [x] Ties between towns (content version 13)
  - [x] Names, last (content version 14)
- [x] Rumours of their own kind for the 36 newer kinds of faction (content version 17)
- [x] Spanish agreement with faction names that are feminine or plural ("Las Hermanas…"): the gender and number are read from the name, and 449 Spanish texts that said a faction as masculine singular (reasons, rumours, ties, goals, methods and the openings of the faction paragraph) carry agreement marks (content version 15; the rest in the faction paragraph and the master lines, content version 16)

## Phase 12 — Building plans

- [ ] A floor plan for each building, attached to the city map file, made with watabou's other tools (the dwellings generator first; others for castles, temples or cellars where one fits). Study first, as with Azgaar: which tools there are, their URL parameters, whether they export data or only images, and their terms of use. Then link each building of the map to its plan: a stable seed per building, a plan that suits its type, size and footprint, and the household or business that the lore puts in it. Plans are made on demand, not for the thousands of buildings of a city at once; decide whether the map file carries the plan itself or its URL. Study done: [docs/BUILDING_PLANS_STUDY.md](BUILDING_PLANS_STUDY.md) (Dwellings first, with its footprint parameter; link or recipe, not stored data); the box stays open until the plans are built. The steps of the study's section 6.6:
  - [x] Library: a stable identity and seed for each building, the Dwellings and One Page Dungeon URLs and their parsers, the plan rules by type, the footprint as a Dwellings bit map (`typescript/src/plans/`)
  - [ ] Entrance toward the street (`entrance`), once its edge encoding is tested in Dwellings
  - [x] Sidecar command: `fantasy-city plans <map> --output FILE`, the recipes of the public buildings (`typescript/src/plans/sidecar.ts`, schema `data/city_profiles/city-plans.schema.json`)
  - [x] Profile and lore: an optional `publicBuildings` list per district in the profile, and each notable place gets its building and a "Plan" link (`building` and `plan` in the JSON, a line in the text, a link in Markdown and HTML). Households get no building yet: that is a later step
  - [x] Web page: click a building and see a card with its type, district, the place of the lore that stands there and a "See the plan" link that opens Dwellings (or One Page Dungeon for a temple) in a new tab; a market or a type with no tool says why on the card (`web/src/planCard.ts`)
  - [ ] A flag-gated live check that a handful of recipe URLs still give the same plan
- [x] A village map for each small burg of an Azgaar world, made with watabou's Village Generator: a hamlet or a village (by type or a low population) gets a link that opens a village map with a stable seed (from the world and the burg), while towns and cities keep the city generator. Study first, as with Dwellings and gently with watabou's site: its URL parameters (seed, size, river, coast, roads) and whether it exports data that could be read back the way a city map is. Link only until watabou's permission is settled. Done: [docs/VILLAGE_MAPS_STUDY.md](VILLAGE_MAPS_STUDY.md), `villageUrl` and `parseVillageUrl`, and the rule of `wantsVillageMap` (a `village` or `hamlet` group, a village preview, or at most 1000 people in a group the user made); links only, nothing is fetched

## Phase 13 — More of the web page

- [x] Choose the content version on the page. Removed later: only the latest lore is supported, so the page has no such select
- [x] Azgaar worlds on the page: load a world export, pick a burg (or a state) and see its lore with the world around it, as `fantasy-city world` and `fantasy-lore world` do from the command line. Done: an "An Azgaar world" mode that reads the `.map`, the Full or Minimal JSON or a gzip of them in the browser, lists the burgs by state with a search, and shows the burg's page of `fantasy-lore world` (ties, nearby burgs, `--state`) through the bridge, one burg at a time, with a link to its city or village map on watabou

## Phase 14 — Export to other tools

- [x] Export for virtual tabletops and note apps: a Foundry VTT journal (one entry for the settlement, one for each person, faction and notable place) and Obsidian notes with one note per person and links between them. Study the formats first; the Markdown export of phase 7 is the starting point. Done: `fantasy-lore generate --format obsidian|foundry --output DIR` (a vault of linked notes; a journal of entries with a macro that keeps the ids), studied in [EXPORT_TOOLS_STUDY.md](EXPORT_TOOLS_STUDY.md). Whole world done: `fantasy-lore world --format obsidian|foundry` (one vault or journal, with links between tied and nearby towns). Left for later: the downloads on the web page
- [x] Bring a watabou map into the web page without saving and choosing the file: an optional userscript posts the JSON export from watabou's tab back to the page ([docs/WATABOU_BRIDGE_STUDY.md](WATABOU_BRIDGE_STUDY.md)); the city generator only, checked in Edge

## Phase 15 — Depth and polish

The open items above wait on the owner or on watabou, so this phase adds new work.

- [x] A shareable link on the web page: the choice (bundled map, seed, name, population, lore version, language, players, coherent, watabou URL, world burg) in the address hash, a "Copy link" button, the last choice kept in the browser, and a print layout (`@media print` and a "Print" button) that pages the report with its map
- [x] Festivals and customs (content version 18): two to four yearly festivals per settlement (name, season, what happens, who leads it, a hook) and one to three local customs, chosen by type, climate, specialty, religion and factions. Done: 97 festival kinds, 149 customs and 49 patrons with conditions on type, terrain and climate, specialty, faith, government, factions, people and notable places, chosen on a random stream of their own; in the text, Markdown, HTML, JSON, the world pages and the Obsidian and Foundry exports, and a hook that reveals a secret is for the game master only (#96)
- [x] The Python tests split over several CI jobs, so a pull request waits minutes instead of a quarter of an hour. Done: four shards per Python version by a stable hash of each test id, a job that proves every test runs exactly once, and the old check names kept as aggregates (4 to 7 min a shard, from 12 to 22 min)
- [x] Ports of a `.map` with no grid water within three rings (15 of 159 in a real world): search further, so every port gets its sea side. Done: `burg.port` is the feature id of the port's water, so a port looks for the nearest grid cell of that water, up to 8 rings (0 of 159 without a coast)
- [x] Districts in the Obsidian vault and the Foundry journal: a note per district with its places, people and factions, linked both ways. Done: `Districts/<name>.md` (Foundry: a "Districts" folder inside the settlement's) with kind, wealth, size, buildings, paragraph and the places, people and factions of the district, linked both ways with the settlement, person, place and faction notes; factions are tied only through where their leader and members live or work; whole-world exports get them for every burg with districts
- [x] Village maps through the bridge: study, gently, whether the Village Generator exports data the page could read, as the city generator does. Done: [docs/VILLAGE_MAPS_STUDY.md](VILLAGE_MAPS_STUDY.md) section 7: the Village Generator has no `export` parameter (its JSON is only in a menu drawn inside the canvas) and its GeoJSON holds untyped buildings, trees, roads and fields; the owner decided against a userscript for it, so village maps stay links
- [x] Local legends tied to the notable places (a later content version): what happened there, what people say, what is true. Done, PR 1 of 2 (the engine and the first batch, content version 19): every notable place has a legend built from six independent pieces (origin, actor, object, outcome, saying, truth) with conditions on the kind of place, the settlement, the terrain, the faith, the factions and, in an Azgaar world, its wars; the design, the formula and the guarantee are in [docs/LOCAL_LEGENDS.md](LOCAL_LEGENDS.md): no two legends of a world share a skeleton (a seeded bijection with a lane for each slot), at most 3 % wander from burg to burg and say so, and the truth is for the game master only. First batch: 30 origins, 20 actors, 27 objects, 18 outcomes, 22 sayings and 13 truths (83 million skeletons)
- [x] Local legends, more pieces: reach the full volume of docs/LOCAL_LEGENDS.md (50 origins, 30 actors, 60 objects, 30 outcomes, 40 sayings, 25 truths). Done, PR 2 of 2 (still content version 19): 56 origins, 33 actors, 60 objects, 30 outcomes, 45 sayings and 35 truths, 5.2 billion skeletons (the 2.7 billion of the design, and more), with pieces for every kind of notable place, every type of settlement (hamlet to capital and fortification), every terrain and climate, every setting of faith and government and the kinds of faction; tests check that each place kind, settlement type and land fits at least 0.15 % of the skeletons. The lanes are widened from 65,536 to 1,048,576 slots, so burg ids up to 174,762 never share a lane (the first batch stopped at 10,922); the share of skeletons that two settlements share fell from 0.108 % to 0.006 %

## Phase 16 — Deeper lore

The lore has no versions: each item changes the lore that every seed reads.

- [x] Prices and market days: what a meal, a bed, a horse, a sword or a healer costs here, moved by the settlement's wealth, specialty and trade, in the world's own currency when Azgaar names one; which days the market is held. Done (content version 20): about 31 things in six groups (food, lodging, travel, arms and gear, services, made here), each price the base price times the facts of the place and, in an Azgaar world, the variables of the map (the people, port, plaza, walls, citadel, temple, shanty town, routes and distance to the capital, culture type, temperature, height, the sales tax and the product of the economy), in the world's own money (Azgaar's `moneyUnit` is the gold coin; silver and copper are the coins of the state, 14 made-up families), rounded like people do, with a note on why a price is cheap or dear; market days (daily, weekly or monthly, a generic day of the week, where, what is sold most) and a great fair tied to a festival of content version 18; the design and the table of variables are in [docs/PRICES_AND_MARKETS.md](PRICES_AND_MARKETS.md)
- [x] What the settlement makes, buys and sells: its trade goods, where they go and where they come from (in a world, the neighbouring towns and the routes between them). Done (content version 21): a section "Trade" with 2 to 5 goods sold and 2 to 5 bought, what passes through and a trade note; in an Azgaar world with an economy the goods, the partner markets, the dear and cheap goods and the sales tax of the map, else the facts of the place and the burgs or lands around it; the design is in [docs/TRADE.md](TRADE.md)
- [x] Food and drink: the dishes and drinks of its inns and taverns, from the biome, the culture and the specialty; a house speciality for each tavern. Done (content version 22): a section "Eating and drinking" with 3 to 6 dishes, 2 to 4 drinks, the taverns and inns with a house speciality, who drinks there and the price of a meal, and up to 2 customs at table; in an Azgaar world the food goods, the land, the culture and the faith of the map; the design is in [docs/FOOD_AND_DRINK.md](FOOD_AND_DRINK.md)
- [x] Laws and punishments: what is forbidden here, how a crime is judged and by whom, the usual fines and sentences, from the government, the law enforcement and the crime rate. Done: a section "Laws and punishments" with 3 to 6 local laws and why, who judges and how, 4 to 8 crimes with their sentences (fines in the local money at the scale of the prices) and how it really works, with who is bought for the game master only; 113 laws, 46 courts and 50 punishments, and almost no two places share a list of laws; the design is in [docs/LAWS.md](LAWS.md)
- [x] A short history: when and why the settlement was founded, three to five events since, and how its people remember them (in a world, from Azgaar's own wars, rebellions and vassalages). Done: a section "A short history" with the founding, 3 to 5 events and 1 or 2 lines of memory, the truth for the game master, and one law that may point at an event; in a world the Chronicle's wars, battles, vassalages, alliances and acts that touch the burg, in the years of its calendar; the design is in [docs/HISTORY.md](HISTORY.md)
- [x] People at a glance: a look, a voice and a habit for every named person, so a game master can play them on the spot. Done: the key characters, their families and the residents of a census have the three in every format, and the players' copy swaps a habit that betrays a secret for a harmless one; the design is in [docs/PEOPLE_AT_A_GLANCE.md](PEOPLE_AT_A_GLANCE.md)
- [x] A notice board: jobs, bounties and requests posted in the settlement, made from its hooks, its factions and its dangers, with a reward in the local currency. Done: a section "Notice board" with 4 to 8 notices as they are posted, from 65 kinds, with who posted them, a reward that fits the prices and what the poster can pay, and for the game master what is behind some; dangers around the town wait for their own item; the design is in [docs/NOTICE_BOARD.md](NOTICE_BOARD.md)
- [x] Dangers and places around it: lairs, ruins, shrines and haunted spots within a day's travel, from the biome and, in a world, from Azgaar's markers (volcanoes, ruins, dungeons...). Done: a section "Around the town" with 4 to 8 places, each with a name, where it lies, what is there and how dangerous it is, tied to the notices, legends, history, faith and trade, with a secret for the game master; the map's markers and battles within a day come first; the design is in [docs/AROUND.md](AROUND.md)
- [x] Weather through the year: each season with what the sky and land do, what people do and its hazards, from the biome, temperature, water, height and precipitation, tied to festivals, food, trade, places and notices ([WEATHER.md](WEATHER.md))
- [x] Religion in depth: a section "Faith" with the faith's tenets, holy days tied to the festivals, clergy, how it gets along with the people, minor faiths and a secret and a hook for the game master ([FAITH.md](FAITH.md))
- [x] Encounter tables: a section "Encounters" for the game master with the streets by day and by night and the roads around on a d6 to d20, by district, wealth, crime, siting and biome, with entries that name things of the sheet ([ENCOUNTERS.md](ENCOUNTERS.md))
- [x] Time passes: the same settlement a season or a year later, with births, deaths, marriages, faction gains and losses and the hooks that played out, from the same seed. Done: `--after N` (1 to 8 seasons) and a section "Since then"; the rest of the sheet follows the changes; whole-world runs and the web page do not offer it yet ([docs/TIME_PASSES.md](TIME_PASSES.md))

## Phase 17 — More of the world

- [x] Azgaar's history in the lore: the wars, rebellions, conquests and vassalages of the file, told in the states and the burgs they touched. The burg part is done ([docs/HISTORY.md](HISTORY.md)): each burg's page tells what touched it and its state since its founding. Done: each state has its own page in a world run, linked from the index, with its whole Chronicle by century (also what happened before its burgs were founded), its towns, today and hooks ([docs/HISTORY.md](HISTORY.md#the-pages-of-the-states))
- [x] Travel between burgs: days on foot, on horse and by ship along Azgaar's routes, in the burg's page and in the world index. Done: the eight nearest burgs by route in each burg's page, the capitals' table in the index and the neighbours' capitals on the state pages ([docs/TRAVEL.md](TRAVEL.md))
- [x] Provinces as regions: a short page per province (its towns, its governor, its mood). Done: a page per province in a world run and in the Obsidian and Foundry exports, linked from the state page and the index ([docs/PROVINCES.md](PROVINCES.md))
- [ ] Azgaar's economy (1.163): treasury, taxes and production per burg, used for the burg's wealth and its trade
- [ ] People's names from the burg's culture: Azgaar's name bases for the culture of each burg, so a town of one culture sounds like it
- [x] Check the readers against Azgaar 1.163 and make it the tested version, so a 1.163 file no longer warns. Done: checked against the source of 1.163.2; only the biome table moved (into `options.map`); a `.map` now also gives height, temperature, coast and island, and the profile carries the burg's goods, market and trade ([AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md))

## Phase 18 — The web page, faster and friendlier

- [ ] Python in a Web Worker, so generating a settlement or a world never freezes the page
- [ ] Offline use: the page and Python cached by a service worker, so it opens without a connection after the first visit
- [ ] Reroll one part: keep the settlement and draw only its factions, its rumours or its festivals again
- [ ] Edit the lore: rename a person or a place, or rewrite a line, kept in the browser and carried into the downloads
- [ ] Two settlements side by side, to compare seeds or lore versions
- [ ] Search in the report, and keyboard shortcuts for the common actions
- [ ] An accessibility pass (screen readers, contrast, focus order, the map pane by keyboard) and a phone layout check

## Phase 19 — More tools and formats

- [ ] A Foundry VTT module (a package Foundry installs) instead of an import macro
- [ ] More note and campaign tools: a Notion or LegendKeeper friendly Markdown, and a World Anvil import file, from the same notes as Obsidian
- [ ] A PDF straight from the command line (`--format pdf`), from the print layout
- [ ] A local web service (`fantasy-lore serve`): the page's features over HTTP on `localhost`, for other tools to call
- [ ] A container image with both command lines, for people who do not want to install Python and Node

## Phase 20 — Project health

- [ ] Property-based tests (Hypothesis) for the generators: any seed and any profile give a valid settlement in both languages
- [ ] Test coverage measured in CI, with a floor that may only go up
- [ ] Generation time per settlement type measured in CI, so a slow change is noticed
- [ ] A documentation site with a gallery: one sample of every settlement type, in both languages and every format
- [ ] A Spanish style guide (`docs/STYLE_ES.md`) and a check of every Spanish text against it (articles before faction names, agreement, accents, capitals)
- [ ] `fantasy-lore diff`: what changes for a seed between two releases, to review a change quickly
- [ ] A guide for adding content (a rumour, a festival, a faction kind) without breaking older versions
- [x] The content modules grouped by subject into packages, instead of about 165 flat modules ([PYTHON_LAYOUT.md](PYTHON_LAYOUT.md))
- [ ] Python 3.14 in the CI matrix; dependency updates and code scanning turned on
- [ ] Audit the Python test suite (about 8,800 tests): find tests that overlap or check the same thing twice (for example per-module coverage tests that the snapshots and the distinctness tests already cover), tests that no longer guard anything, and parametrized grids larger than they need to be; merge or remove them without losing a guarantee, and measure the count and the time before and after

## Phase 21 — At the table

- [ ] A one-shot from a settlement: one hook grown into three to five scenes, with the people and places involved, a twist and a reward
- [ ] This week in town: a short sheet of what happens in the next days (an arrival, a quarrel, a rumour that turns out true), for session prep
- [ ] A passer-by on demand (`fantasy-lore npc`): one more person who fits the settlement, its people and its factions, without changing the rest
- [ ] Shop stock: what each shop has today, at what price, and one odd item
- [ ] A night at the tavern: who is there tonight, what they talk about, the game being played and what could start a fight
- [ ] Faction clocks: a track for each faction's goal, which time passing moves on
- [ ] Quest chains: a faction's goal turned into a run of three jobs, each one leading to the next
- [ ] Handouts for the players: a wanted poster, a letter, a notice, a broadsheet page, ready to print
- [ ] System-neutral difficulty tags for dangers and people; study stat blocks under an open licence before adding any

### Adventure seeds and how they combine

An adventure is put together from parts, so a few hundred options of each give millions of different
adventures, every one tied to the settlement's own people, places and factions. Each part is a pool
that grows as the rest of the lore does.

- [ ] An adventure engine: premise × who is behind it × what they want × where it happens × who asks for help × the complication × the twist × the stakes × the reward × the clock, each drawn so that it fits the settlement (a fishing village gets no court intrigue, a capital no lost sheep), with a target of at least a million distinct adventures per settlement type and a test that counts them
- [ ] Premises, at least 40 kinds, each with its own scenes:
  - mystery: a murder, a disappearance, a theft from a locked room, a poisoning, a forged will, a body that is not who it seems
  - heist and recovery: steal back a relic, rob the tax chest, swap a forgery for the real thing, rescue a hostage from a house
  - hunt: a beast in the fields, a killer in the alleys, a smuggler's boat, a deserter, an escaped prisoner
  - escort and delivery: a witness to the trial, a dowry, a sick child to the healer, a secret letter, a caravan through bad country
  - defence: a siege, a raid at dawn, a flood, a fire, a riot, a plague quarter to hold
  - intrigue: an election, a succession, a marriage alliance, a guild vote, a coup, a strike, a trial to win or to lose
  - the uncanny: a haunting, a curse, a cult's rite, a vanishing street, a well that answers, a portrait that ages
  - social: a feast to save, a wedding to stop, a duel to prevent, a feud to end, a debt to collect, a funeral that goes wrong
  - festival trouble: one of the settlement's own festivals (content version 18) and the thing that goes wrong this year
- [ ] Who is behind it, with a motive and a method: a faction (its goal and its methods from the lore), a person (from their wants and secrets), a family, an outsider, a creature, or nobody (an accident, a misunderstanding)
- [ ] Complications, at least 60: a rival party, the law on the wrong side, a storm, a festival day, a betrayal by the patron, a hostage, a deadline moved up, a witness who lies, a friend who is involved
- [ ] Twists, at least 60: the victim staged it, the patron is the culprit, two factions want the same thing for different reasons, the monster is protecting something, the thief was returning it, the rumour was true all along
- [ ] Who asks the players for help, and why them: hired, accused, stranded, heirs, old debts, a favour owed, chosen by an omen, in the wrong place at the wrong time
- [ ] Places for each scene, from the settlement: its notable places and their buildings (with their floor plans), its districts, the land around (phase 22), with the people found there
- [ ] Rewards that are not only coin: a favour from a faction, a title, a house, a map, a secret, a debt forgiven, a place at the table, an enemy made
- [ ] Clocks and consequences: what happens if the players do nothing, step by step, and how the settlement changes after each ending (feeding time passing, phase 16)
- [ ] Tone and size as options: light, grim or comic; one scene, one session or a short arc of three adventures linked by the same people
- [ ] Adventures between towns of a world: a feud between two burgs, a messenger who never arrived, a trade war, a border dispute, a pilgrimage, built from Azgaar's ties and routes
- [ ] Random tables to print: the same pools as d6, d12, d20 and d100 tables, per settlement, so a game master can roll at the table instead of generating
- [ ] Reroll one part of an adventure (only the twist, only the culprit) and keep the rest, on the page and in the command line
- [ ] An adventure of the day on the web page: one seed a day, the same for everyone, with a link to share it

## Phase 22 — Beyond the walls

- [ ] A dungeon for each danger nearby: a One Page Dungeon link with a stable seed and tags that fit the site
- [ ] The land around: a ring of sites, roads and travel encounters within a day's walk, by biome
- [ ] Inns and waystations on the roads between towns of a world
- [ ] Ships in port: names, captains, cargo and where each is bound; caravans arriving and leaving a trading town
- [ ] Nomad camps as a settlement type of their own
- [ ] Ruins: a dead settlement drawn from the same tables, told in the past tense, with what is left to find
- [ ] Deeper forts, monasteries and caravanserais: the rules, routines and people that only they have

## Phase 23 — Language and culture

- [ ] A third language for the lore (French or Portuguese): study the cost first (dictionaries, agreement, tests)
- [ ] Names with a voice: people and places of one culture built from one small set of sounds, so they sound alike
- [ ] Sayings, songs and proverbs of the settlement, from its trade, its faith and its history
- [ ] Coats of arms for families and factions, drawn as SVG, as burgs already get from Azgaar
- [ ] The world's calendar: festivals on Azgaar's own months and days when the world has them

## Phase 24 — Your own content

- [ ] Content packs: a YAML or JSON file of your own rumours, festivals, names or shops, loaded with `--pack`, kept apart from the lore of the package
- [ ] Your own tables from a CSV (names, shops, dishes), checked and loaded like a pack
- [ ] Templates for the Markdown and HTML output, so a game master can change the layout without code
- [ ] A translator's guide and the page's texts in a file of their own, so a new language can be added by a contributor

## Phase 25 — Pictures

- [ ] A map of our own for a settlement with no watabou map: a simple plan of streets, districts and the notable places, drawn as SVG
- [ ] A graph of who knows whom: people, families and factions and their ties, in the page and as a Mermaid diagram in Obsidian
- [ ] A history timeline, drawn from the settlement's and the world's events
- [ ] Simple portraits for people and banners for factions, drawn as SVG from their traits
- [ ] The notable places as pins on the city map of the page, and a small overview of the whole world with its burgs

## Phase 26 — Keeping up with watabou and Azgaar

Both tools keep changing. Checked on 2026-12-25:

- **Azgaar's Fantasy Map Generator** releases about once a week: v1.157.0 on 2026-11-09 and v1.163.1 on 2026-12-21, with 1.163.2 already in files people save. The changes touch what we read: the 1.163 climate rework, Köppen classes in the Full JSON, a rework of goods, migrations of biomes and the loading code. We test against 1.163.2.
- **watabou's City Generator** publishes its updates in its devlog on itch.io (`watabou.itch.io/medieval-fantasy-city-generator/devlog`, with an RSS feed). Releases come a few times a year: 0.11.0 to 0.11.4 in 2024, then 0.12.0-preview on 2026-11-13, 0.12.0-preview-2 on 2026-12-03 and **0.12.0 on 2026-12-18**. Our schema and the three bundled profiles come from 0.11.5. The same devlog announces the Village Generator and Dwellings updates ("Three generators have been updated", 2025-02-03). Those tools have no feed of their own.

The items:

- [ ] City Generator 0.12.0: export a few maps, compare their JSON with our reader and schema (`values`, districts, buildings, the fields `CityAnalyzer` reads), fix what changed, and regenerate the bundled profiles if their maps must follow; the same URL may now give a different map, so say it in the docs and keep `source.version` in every profile
- [ ] A warning when a map comes from a generator version we have not tested (the city, village and dwellings `version` field), in the page and in the command line, as the Azgaar reader already does for its version
- [ ] A table of tested versions in the docs (the data is in `data/tested_sources.json` already; Azgaar 1.162.0, City Generator 0.11.5, Village Generator 1.6.10, Dwellings, One Page Dungeon 1.2.7), updated with every check
- [ ] Azgaar 1.163: read a fresh 1.163 export of every kind (`.map`, Minimal and Full JSON), check the record order of the `.map` and the burg fields, compare `createWatabouCityLinks` and the other link code with ours, and make 1.163 the tested version (with phase 17)
- [ ] An upgrade checklist (`docs/UPGRADING_SOURCES.md`) and a script that lists, through the GitHub API, what changed between two Azgaar tags in the files we depend on (loading and saving, burgs, links, exports)
- [x] A weekly job in CI, read-only and light (`.github/workflows/sources.yml`, `scripts/check_sources.py`): the latest Azgaar release from the GitHub API and the newest post of watabou's devlog feed (one request a week); when either is newer than the tested version (`data/tested_sources.json`), it opens or updates an issue labelled `upstream-versions`. The owner approved the request on 2026-12-25; what to do when it opens is in [UPGRADING_SOURCES.md](UPGRADING_SOURCES.md)
- [ ] Use what the new versions bring: Azgaar's Köppen climate per cell for weather and festivals, its goods for trade, and whatever 0.12.0 adds to the city map
- [ ] Fixtures per format version: a small synthetic file for every format change we support, so an old file keeps reading after a new version lands

## Waiting on the owner

Things only the owner of the repository can do or decide:

- [ ] The first release on PyPI and npm (prepared in phase 7; see [RELEASING.md](RELEASING.md))
- [ ] Ask watabou about automated use of the generators (fetching, embedding); until then the project only links to them
- [ ] Ask GitHub Support to purge the pull-request refs that still hold the removed source book
- [ ] Keep or remove `data/enclave_lore/shops_only.json` and `data/enclave_lore/services_guide.md`

## Decisions

| Decision | Status |
|---|---|
| Minimum Python version | 3.10 (taken in phase 0.5) |
| Building plans: store plan data or link to watabou | link only, with a small recipe for the places the lore names (phase 12) |
| How to grow the lore | change it directly and regenerate the goldens: the lore has no versions, so a seed may give other texts after a release |
| Keep the content versions made before the first release | no: only the latest lore is supported |
| Society generators in TypeScript: finish or remove | removed (phase 3) |
| Break CLI / class names or keep deprecated aliases | break, no aliases (phase 2) |
| Delete `docs/archive/` | deleted (phase 4) |
| Society | full society in Python, new implementation (phase 5); TypeScript stays "cities only" |
