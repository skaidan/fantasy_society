# Changelog

Every change merged into `main`, newest first, with the pull request that made it. Nothing has
been released yet, so all of it is under **Unreleased**. The packages keep their own, more detailed
changelogs: [python/CHANGELOG.md](python/CHANGELOG.md) (`fantasy-lore`) and
[typescript/CHANGELOG.md](typescript/CHANGELOG.md) (`fantasy-society`). The plan is in
[docs/ROADMAP.md](docs/ROADMAP.md).

Every pull request adds its line here.

## Unreleased

### Provinces (phase 17)

- A page for each province in a world run and in the Obsidian and Foundry world exports: its towns, its governor, its mood, the way to the capital and hooks, linked from the state page and the index; the `world.province` block gains `formName` and `seat` ([docs/PROVINCES.md](docs/PROVINCES.md)) (#?)

### Travel (phase 17)

- Travel between burgs: days on foot, on horse and by ship along Azgaar's routes, with the price and the road's colour, in each burg's page; a table of the capitals in the world index and the neighbouring capitals on the state pages ([docs/TRAVEL.md](docs/TRAVEL.md)) (#124)

### Project health (phase 20)

- `scripts/update_goldens.py` regenerates every golden of the Python tests at once (and the jest snapshots with `--typescript`), so a change in the lore no longer leaves one behind; the contributor guide asks for the full suite once, at the end of a change (#120)
- The Python package is organised by subject: one package each for legends, hooks, society, factions, places, world and the rest, instead of about 165 flat modules and their numbered fragments; no output changes ([docs/PYTHON_LAYOUT.md](docs/PYTHON_LAYOUT.md)) (#118)

### More of the world (phase 17)

- Each state of a world has a page of its own, linked from the index: its history from the map's Chronicle by century (also before its towns were founded), its towns, how it stands today and hooks for the game master; the capital's profile carries it in `world.chronicle` ([docs/HISTORY.md](docs/HISTORY.md#the-pages-of-the-states)) (#123)

### Deeper lore (phase 16)

- Time passes: `fantasy-lore generate --after N` gives the same settlement N seasons later, with births, deaths, marriages, factions, rumours and notices that moved on and a section "Since then" ([docs/TIME_PASSES.md](docs/TIME_PASSES.md)) (#122)
- Every settlement has encounter tables for the game master: the streets by day and by night and the roads around, on a die that fits its size, by district, wealth, crime, siting and biome, naming things of the sheet ([docs/ENCOUNTERS.md](docs/ENCOUNTERS.md)) (#121)
- Every settlement has a faith: its tenets, holy days tied to the festivals, clergy, how it gets along with the people and other faiths, with a secret and a hook for the game master ([docs/FAITH.md](docs/FAITH.md)) (#119)
- A "Weather through the year" / "El tiempo del año" section: what each season brings here (sky, land, what people do, one or two hazards and ties to festivals, food, trade, places around and notices), from the biome, temperature, water, height and, new in the city profile, the map's precipitation (`world.precipitation`); an omen and an adventure for the game master ([docs/WEATHER.md](docs/WEATHER.md)) (#117)
- An "Around the town" / "Alrededores" section: 4 to 8 lairs, ruins, shrines, haunted spots and other places within a day's travel, with their danger and, for the game master only, a secret; in an Azgaar world the map's markers and battles come first, carried in the city profile's `world.around` ([docs/AROUND.md](docs/AROUND.md)) (#116)
- A "Notice board" / "Tablón de anuncios" section: 4 to 8 jobs, bounties, requests and odd notices as they are posted, with who posted them, a reward in the local money and, for the game master only, what is behind some of them ([docs/NOTICE_BOARD.md](docs/NOTICE_BOARD.md)); in the HTML report the notices are small cards (#115)
- People at a glance: every living named person (key characters, their families and the residents of a census) has a look, a voice and a habit in every format (three labelled lines for key characters, one line for family members and residents); the players' copy swaps a habit that betrays a secret for a harmless one ([docs/PEOPLE_AT_A_GLANCE.md](docs/PEOPLE_AT_A_GLANCE.md)) (#114)
- A "A short history" / "Breve historia" section: when and why the settlement was founded and by whom, three to five events since and how they are remembered; in an Azgaar world the wars, battles, vassalages and acts of the map's Chronicle that touch the burg, in the years of its calendar, which the city profile now carries ([docs/HISTORY.md](docs/HISTORY.md)) (#113)
- A "Laws and punishments" / "Leyes y castigos" section: what is forbidden here and why, who judges and how, the usual fines (in the local money) and sentences, and how it really works; who is bought is for the game master only ([docs/LAWS.md](docs/LAWS.md)) (#112)
- Changed: only the latest lore is supported. The content versions are gone (`--content`, the `content` argument and JSON field, the page's "Lore version" select), and the test suites are much faster (#111)
- Fixed: in Spanish, the article of a town's name keeps its capital and is not contracted ("de El Paso", "a Las Peñas", not "del Paso", "a las Peñas"), in every content version; other names contract as before (#107)
- Content version 22, the new default: an "Eating and drinking" / "Comer y beber" section with the dishes and drinks of the place, its taverns and inns with a house speciality and the price of a meal, and customs at table; in an Azgaar world from the map's food goods, land, culture and faith ([docs/FOOD_AND_DRINK.md](docs/FOOD_AND_DRINK.md)) (#109)
- Content version 21: a "Trade" / "Comercio" section with what the settlement makes and sells, what it buys, what passes through and a trade note; in an Azgaar 1.163 world the goods and partner markets are the map's, else they follow the facts of the place and the burgs around it; world pages, vaults and journals link the partner burgs ([docs/TRADE.md](docs/TRADE.md)) (#106)

### Azgaar 1.163

- A 1.163.2 world is read in full and no longer warns: biome names again, height, temperature, coast and island of a `.map` burg, and the burg's goods, market and trade in its profile (#105)

### Web page

- The world map marks the places within a day's travel of the chosen burg, with their names on hover (#116)
- The notices of the notice board look like small cards in the report, in the colours of the page (#115)
- Fixed: in world mode, Generate did nothing after the page was reopened (the hidden city fields were empty and the browser refused the form); they are now disabled in world mode (#103)
- Fixed: with the page in Spanish, world mode no longer shows English: the warnings about the file, Azgaar's default burg groups (also in the search), the library's messages, the status lines, which now change with the language, and the burg group, state title and religion kind of the report (#110)
- World mode shows the world map (Azgaar's own drawing of a `.map`, only as an image; the burgs as dots for a JSON export), with the chosen burg marked and click to choose; a burg's watabou JSON can be loaded beside its link, drawing its city map and lore with the world still loaded (#108)

### Keeping up with watabou and Azgaar (phase 26)

- A weekly CI job (`.github/workflows/sources.yml`) checks the latest Azgaar release (GitHub API) and watabou's devlog feed against `data/tested_sources.json` and opens or updates an `upstream-versions` issue when either is newer; `scripts/check_sources.py` does the work, with tests (#97)

### Export to other tools (phase 14)

- Fixed: Spanish text no longer says "de El Club", "a El Club" or "de Las Máscaras" before a name that starts with its article: it now reads "del Club", "al Club" and "de las Máscaras", in every content version, for factions, places and towns alike; the goldens changed on purpose (#99)
- The roadmap gains phases 16 to 26 (phase 26 keeps up with watabou and Azgaar: City Generator 0.12.0 came out on 2026-12-18, Azgaar releases weekly; phases 21 to 25: play at the table, with an adventure engine whose parts combine into millions of adventures per settlement type, beyond the walls, language and culture, your own content, pictures) and, from phase 16 to 20: deeper lore (prices, trade, food, laws, history, people at a glance, a notice board, dangers around, weather, religion, encounters, time passing), more of the world (Azgaar's history, travel times, provinces, economy, culture names), a faster and friendlier web page (a worker, offline use, rerolling one part, editing, comparing), more tools and formats (a Foundry module, more note tools, PDF, a local service, a container) and project health (property tests, coverage, timings, a gallery, a Spanish style guide, a version diff) (#94)

- Obsidian vault and Foundry journal: a note per district (kind, wealth, size, buildings, paragraph; its places, people and factions) linked both ways with the settlement, people, places and factions, also in the whole-world exports (`python/CHANGELOG.md`) (#98)
- docs: the village generator study (`docs/VILLAGE_MAPS_STUDY.md`, section 7) records what its JSON export holds (GeoJSON of buildings, roads, fields, trees, squares) and why the bridge cannot fetch it: `export=json` does nothing and the export is a canvas menu, so nothing was built (#93)
- The web page downloads a whole Azgaar world, or one state of it, as an Obsidian vault or a Foundry VTT journal: "World as an Obsidian vault (.zip)" / "Mundo como bóveda de Obsidian (.zip)" and "World as a Foundry VTT journal (.zip)" / "Mundo como diario de Foundry VTT (.zip)", with the files that `fantasy-lore world --format obsidian|foundry [--state S]` writes for the same world (byte for byte; tested in Python against the command and in the web against a fixture); the run is the command's, cut into steps (`world_export.world_steps`, which `export_world` also uses, with the same output), taken by the page 40 ms at a time with a progress line ("12 / 458") and a Cancel button, and the zip is built as the files arrive; a world of 458 burgs takes 41 s in CPython and 65 s in Pyodide, with no step over 0.18 s (#95)
- CI: the Python tests run in four shards per Python version (a stable hash of each test id, `FANTASY_SHARD=k/N` read by `python/tests/conftest.py`), so a pull request waits for a quarter of the suite instead of all of it; `scripts/check_test_shards.py` proves the shards are the full collection with no test twice, and the check names `python (3.10)` and `python (3.13)` stay (#92)
- Every port of an Azgaar `.map` finds its sea side: a port looks up to 8 rings of the map's grid for water (it was 3, and 14 of 159 ports of a real map found none, so their link had `coast=0` and no `sea`), taking first the water of the feature the burg names in `burg.port` (record 9 holds the feature of each grid cell), then any water; the links stay not exact and the Full JSON does not change (#91)
- The web page has an optional one-click way to bring a watabou map in: with the userscript `web/userscript/fantasy-society-bridge.user.js` installed (Tampermonkey or Violentmonkey), the button "Fetch the JSON automatically" / "Traer el JSON automáticamente" opens watabou's export in a tab and the script posts the JSON back to the page (checked on both sides: allowed origins, the opened tab, a 20 MB cap), which reads it like a chosen file; the manual way stays, [docs/WATABOU_BRIDGE_STUDY.md](docs/WATABOU_BRIDGE_STUDY.md) records the study and what is fragile (#89)
- The web page has a shareable link and a print layout: the choice (bundled map, seed, name, population, lore version, language, players' view, coherent, watabou URL; for a world, the burg and state) is written into the address hash, `#sample=moonlight&seed=77&lore=18&lang=es`, read back strictly (an invalid value is ignored) and kept in `localStorage` as the last choice, with "Copy link" / "Copiar enlace" (Clipboard API, or the link shown selected) and "Reset" / "Restablecer"; "Print" / "Imprimir" gives a clean black-on-white sheet with the map scaled to the page width and the report, without controls (#90)
- Internal, no change in any output: the most complex functions of the three packages are split into smaller ones (the faction fit and the family shapes of the lore, the world block and the watabou link of a burg, the note reader and the keys of the map pane) and the checks of the JSON readers (`city_profile.py`, `world_info.py`, `world_sheet.py`) and two geometry helpers of the city library and the page are written once (#87)
- Every burg of an Azgaar `.map` gets a watabou link: the ports and the villages, which had none because a `.map` does not store the water next to a burg, now take the sea side and the temperature from the grid the `.map` does store (marked not exact, with the reason; the Full JSON stays exact), and a group with no preview in Azgaar (a fort, a monastery...) gets a village map up to 1000 people and a city map above (#85)
- The web page has two more downloads, "Obsidian vault (.zip)" / "Bóveda de Obsidian (.zip)" and "Foundry VTT journal (.zip)" / "Diario de Foundry VTT (.zip)", for a settlement and for a burg of an Azgaar world: a zip with the files that `fantasy-lore generate --format obsidian|foundry --output DIR` writes (byte for byte, with the page's language, players, coherent and lore-version options); a burg is exported alone, as a settlement, with its ties as text; the zip is written in the browser by a small store-only writer (`web/src/zip.ts`, no dependency) and is the same every time (#84)
- `fantasy-lore generate --format obsidian` writes an Obsidian vault (a note for the settlement and one for each person, faction and notable place, joined by `[[wikilinks]]` both ways) and `--format foundry` a Foundry VTT journal (a JSON per entry, a combined `journal.json` and an `import-macro.js` that keeps the ids so the `@UUID` links work), in English and Spanish, with `--players` leaving out every secret; the folder comes from `--output DIR`; the other formats do not change, and [docs/EXPORT_TOOLS_STUDY.md](docs/EXPORT_TOOLS_STUDY.md) records the study (#82)
- `fantasy-lore world --format obsidian|foundry` writes a whole Azgaar world, or one `--state`, as one vault (an index, a note per state, a folder per town with its people, factions and places) or one journal (folders per state and town, an import macro), with links between the towns that are tied or near and between the people at the two ends of a tie, paths for links so equal names in two towns never clash, `--lang both` and `--players` as in a settlement; the other world formats do not change (#83)

### More of the web page (phase 13)

- The web page reads Azgaar worlds: an "An Azgaar world" / "Un mundo de Azgaar" mode loads a `.map`, a Full or Minimal JSON export or a gzip of them in the browser (no upload), lists the burgs by state with a state filter and a search, and shows the lore of the chosen burg with the world around it, as `fantasy-lore world` writes it (ties with neighbouring towns, nearby burgs, `--state`), byte for byte, with the language, format, players, coherent and lore-version options and a link that opens the burg's city or village map on watabou in a new tab; only the burg and its tie partners are generated (`world_run.burg_page`, `fantasy_lore.web.load_world` and `render_world`), and a file that is not an Azgaar export is refused in both languages (#81)
- The web page chooses the content version: a "Lore version" / "Versión del relato" select with the latest by default and every version from 1 to the latest, each with a short label (`python/fantasy_lore/content_labels.py`), sent through the bridge as `--content N` for every output; the smoke test compares content 1, 8 and the latest with the command line (#80)

### Maps

- A village map link for the small burgs of an Azgaar world: `villageUrl` and `parseVillageUrl` (`typescript/src/watabou/village.ts`) build and read watabou Village Generator links (seed, tags, width, height, name, pop, style; any other host refused), and a burg of a `village` or `hamlet` group, or of a group the user made with at most 1000 people, gets that link in `fantasy-city world` while towns and cities keep the city link, and Azgaar's `snow` style is written as the generator's `cold`; links only, nothing is fetched, no output of the default worlds changes, and [docs/VILLAGE_MAPS_STUDY.md](docs/VILLAGE_MAPS_STUDY.md) records the study (phase 12, village maps) (#79).
- The web page: click a building on the map and a card shows its type, its district, the notable place of the lore that stands there and a "See the plan" / "Ver el plano" link that opens watabou's Dwellings (or One Page Dungeon for a temple) in a new tab, with a credit line; the URL is made by the same code as `fantasy-city plans`, a market or a type with no tool says why instead of a link, and Escape closes the card; nothing is fetched from watabou (phase 12, building plans) (#78).
- Each notable place of the lore gets the building of the map that suits it and a "Plan" link: the city profile has an optional `publicBuildings` list per district (index, type and plan URL, from the same code as `fantasy-city plans`), and the places in the JSON gain `building` and `plan`, with a `Plan:` / `Plano:` line in the text and a link in Markdown and HTML; the building is chosen by a stable hash, never the same for two places, and without the list nothing changes. The three sample profiles and their lore goldens change on purpose; households come later (phase 12, building plans) (#77).
- `fantasy-city plans` writes a sidecar `<city>.plans.json` with the plan links (Dwellings, One Page Dungeon) of the public buildings of a city map and any building asked for, with a JSON schema and an example; offline, nothing is fetched (phase 12, building plans) (#76).
- A district's wealth is guessed from the map (size and density of its houses, distance to the centre, inside or outside the walls, noble, merchant and temple buildings), relative to the same city, so far fewer districts are all `moderate` (#68).

### Much more lore (phase 11)

The lore grows in content versions: a new version only adds options, so `--content N` gives an old
seed the same text forever, and the latest version is the default.

- Content version 20: prices and market days, a new section of the lore: about 31 things in six groups (food, lodging, travel, arms and gear, services, made here) each with a price moved by the wealth, size, specialty, land and trade of the place and, in an Azgaar world, by the variables of the map (people, port, market centre, walls, routes, culture type, temperature, sales tax, economy), counted in the world's own money when Azgaar names one (or in the three coins of the state), with a note on why a price is cheap or dear, and the days of the market and the great fair; the profile of a burg gains `currency`, `people`, `features`, `temperature`, `economy` and `culture.type`; `--content 19` and below give the same text as before (#102).
- Content version 19: the local legends reach their full volume, 56 origins, 33 actors, 60 objects, 30 outcomes, 45 sayings and 35 truths (5.2 billion combinations), with pieces for every kind of place, every type of settlement, every terrain, the faiths and the factions, in eerie, tragic, comic, romantic, heroic and shameful tones, and truths the game master can play at once; two settlements now share a legend 18 times less often (0.006 % of them), and worlds of up to 174,762 burgs get distinct legends (#101).
- Content version 19: local legends, a new section of the lore: every notable place has a legend (what happened, what people say now and, for the game master, what is really so) built from six independent pieces (an origin, an actor, an object, an outcome, a saying and a truth, 30 + 20 + 27 + 18 + 22 + 13 in this first batch, 83 million combinations) that fit the kind of place, the terrain, the faith and the factions; no two legends of a world share a skeleton, at most 3 % of the burgs of a whole world tell the same story as a nearby burg and say so, and the truth is for the game master only; it shows in the text, Markdown, HTML, JSON and the notes of the places of the Obsidian and Foundry exports, and `--content 18` and below give the same text as before (#100).
- Content version 18: festivals and customs, a new section of the lore: every settlement keeps 2 to 4 yearly festivals (fewer for a hamlet or a fort, more for a city or a capital) with a name, a season, what happens, who leads it (a person, a public faction or the ruler, by name) and sometimes a hook, and 1 to 3 local customs, drawn from 97 festival kinds and 149 customs that fit the type, the terrain and climate, what the place lives from, its faith and the factions it has; it shows in the text, Markdown, HTML, JSON and the Obsidian and Foundry exports, a hook that reveals a secret is for the game master only, and `--content 17` and below give the same text as before (#96).
- Content version 17: rumours of their own kind for the 36 kinds of faction that content version 10 added (smugglers, mercenaries, healers, ratcatchers, relic dealers...): at least 6 for a public faction and 4 for a hidden one of each kind (244 in all), agreeing in Spanish with the name of the faction; before, a faction of those kinds could only be named by the general rumours; `--content 16` and below give the same text as before (#86).
- Content version 16: the rest of the Spanish agreement with feminine and plural faction names: in the faction paragraph the strength, the goal and the members sentences, and in the lines of the game master the hidden factions ("Las Tutoras de los Herederos ... Es fácil no reparar en ellas", "Los Hermanos de la Mano Vacía (ocultos: ...), dirigidos por ..."), agree with the name, not with the kind (44 texts); `--content 15` and below give the same text as before (#75).
- Content version 15: the Spanish agrees with factions whose name is feminine or plural ("Las Lanzas Libres deben ...", "La Puerta Roja ... sola"): the gender and number are read from the name and 449 texts (reasons, rumours, ties, goals, methods and openings) carry agreement marks; `--content 14` and below give the same text as before (#74).
- Content version 14: many more given names and surnames (600 given names, 302 feminine and 298 masculine, and 600 surnames, 400 more than before), in the same style as the old ones; `--content 13` and below give the same names as before (#73).
- Content version 13: the ties between neighbouring towns of a world have 15 wordings for each of the 17 kinds (3 before), 8 to 11 secrets for the kinds that have one and 13 colours for each mood; `--content 12` and below give the same ties as before (#72).
- Content version 12: many more sentences for the districts (12 for every rich, poor and moderate
  kind of district instead of 3 to 8) and three wordings for each sentence of the world and of the
  map (the state, the land, the neighbours, the walls, the buildings, the coat of arms...), in
  English and Spanish (#71).
- Content version 11: many more professions (the work of a village, the keeper of each shop and
  place of worship, the heads of order and government) and three phrases for every label of the
  village, trading post and fortification texts instead of one, in English and Spanish (#70).
- Content version 10: about twice as many factions in every settlement, 36 new kinds of faction
  (smugglers, a secret cult, a rival house, a company of players, gravediggers...), more named
  people to lead them, and the text no longer says that a district has moderate wealth (#69).
- Content version 9: the sentences of the people, the factions and the notable places no longer
  come in the same order in every settlement (each settlement has its own order), and each has
  many more ways to open and to go on, in English and Spanish (#67).
- Content version 8: the notable places draw their traits and stories from many more texts,
  997 new traits and 871 new stories over the 18 kinds of place, in English and Spanish (#66).
- Content version 7: the reasons why the head of a household lives alone grow from 6 to 30, each
  with the youngest age it suits (#64).
- Content version 6: the goals and the methods of each of the 14 kinds of faction grow from 10 to
  60 each, 1400 new options; 73 of the new goals are private and only a hidden faction has them
  (#63).
- Content version 5: the reasons of the relations grow from 8 to 40 for each of the 18 kinds of
  bond and its two ends, 576 new reasons (#62).
- Content version 4: the rumours about the people and the factions grow from 112 to 508 variants
  (#61), and the general rumours about the place, the world and the landmarks from 127 to 817,
  each with its truth for the game master (#60).
- Content version 3: three times more traits, wants and secrets for the people, about 1000 to 1300
  of each (#59).
- Content version 2: many more traits, wants and secrets for the people and for each role (#58).
- A content version in every settlement: `--content N` in the command line, `content=` in Python,
  a `content` field in the JSON and a row in the report; version 1 is the first lore, byte for byte
  (#57).
- How varied the lore is and how soon a reader meets a repeat, pool by pool, with a plan to grow it
  ([docs/LORE_VARIANTS.md](docs/LORE_VARIANTS.md), `scripts/count_lore_variants.py`) (#55).

### Building plans (phase 12)

- A stable Dwellings link for each building of a city map: a seed per building, the plan rules by
  building type and the footprint as a Dwellings bit map (`typescript/src/plans/`) (#56).
- A study of watabou's floor-plan tools, their parameters, exports and terms
  ([docs/BUILDING_PLANS_STUDY.md](docs/BUILDING_PLANS_STUDY.md)) (#54).
- Roadmap: phase 12, a floor plan for each building (#48).

### Worlds: watabou URLs and Azgaar (phase 9)

- A whole Azgaar world at once: one page per burg, an index, the nearest towns of each burg and the
  ties between them, some of them secret, `fantasy-city world --state` and `fantasy-lore world`
  (#52).
- Each Azgaar burg's own sheet in its lore: coat of arms, meaning of the name, notes, markers and
  battles (#51).
- The world around each burg shapes its lore: state and government, culture, religion, biome and
  neighbours; Anarchy reads as a cooperative and a monastery as a religious villa (#39).
- Read an Azgaar world export (Full and Minimal JSON and the `.map` save) and write a profile for
  every burg, with or without a city map (#38).
- A study of what Azgaar's Fantasy Map Generator gives
  ([docs/AZGAAR_STUDY.md](docs/AZGAAR_STUDY.md)) (#37).
- watabou city-generator URLs as an input: `fantasy-city fetch <url>` and `profile --url`, and a
  URL field on the web page (#36).
- Roadmap: phase 9 (#35).

### The web page (phases 7 and 10)

- The watabou link in the report no longer wipes the report: links open in a new tab (#53).
- A new design: the map as an atlas sheet with its report beside it, light and dark themes, a map
  you can zoom, pan and point at (#50).
- The map is drawn with the north at the top, as watabou shows it (#49).
- A district's name is never written over the district inside it (#34).
- The page is published on GitHub Pages (#31).
- A web page that shows a watabou map next to its lore (#30).
- Roadmap: phase 10 (#44).

### Code quality

- Tests: the biggest Python tests are split by settlement type, seed part, profile or template so that `pytest -n auto` spreads them (every case still checked; 6843 tests become 8115), and CI runs them with `--dist worksteal`: the full suite takes 7 min 40 s instead of 14 min on a 16-core machine (#88)
- Tests: shared helpers and a settlement cache, lint once in CI, parallel pytest (#47).
- Python: one structure for the lore of every settlement type (#46).
- The CI package check reads the packaged lore file (#43).
- Python: the lore commands read the committed library, not the book (#42).
- Python: shared language helpers, no import knot, one filter for hook variants, the report by
  sections (#41).
- TypeScript: one CLI dispatcher, one profile pipeline, no IO in the Azgaar library (#40).
- Roadmap: phase 11, much more lore (#45).

### Output, coherence and distribution (phases 6 to 8)

- PyPI and npm packages, ready to release; nothing is published (#33).
- Optional coherence rules between fields (`--coherent`) (#32).
- The dice tables are Open Game Content under OGL 1.0a (`LICENSE-OGL.txt`) (#29).
- Export a settlement as Markdown and HTML (#28).
- The source book is no longer in the repository (#27).
- One command from the map to the lore, with the profile on standard input (#26).
- Shops, services and temples placed in their district (#25).
- The rest of the city profile is used: walls, markets, guardhouses, noble estates and workshops
  (#24).

### Living settlements (phase 5)

- The census of a village, every inhabitant (#23).
- Rumours about people and factions (#22).
- Factions and the relations between people, families and factions, with their secrets (#21).
- People, families and key characters (#20).
- Rumours that name the settlement's own places (#19).
- Rumours and adventure hooks, with a copy for the players and the truths for the game master
  (#18).
- Notable places with a name, a trait and a story (#17).
- A proper name for every unnamed settlement (#15).
- Design of the society in four steps (#16) and of the living settlements (#13).

### Complete and bilingual lore

- The districts of every settlement are narrated (#14).
- The lore tells every generated field, in both languages (#12).
- Settlements generated from a city map (#11).
- All the lore in English and in Spanish (#10).
- The city profile: the TypeScript half of the city-to-settlement integration (#9).

### Foundations (phases 0 to 4)

- Archived reports removed and the city-to-settlement integration designed (#8).
- Python: a typed settlement model, clean JSON and real place extraction (#7).
- TypeScript: one random generator, classifier and population fixes (#6).
- Python: the package split into modules and one command line (#5).
- Reproducible seeding, lore builder fixes and a working TypeScript build (#4).
- CI on Python 3.10 and 3.13, lint fixes, and the roadmap (#3).
- Safety net: snapshot tests, ruff, mypy and CI (#2).
- A connector for watabou's Medieval Fantasy City Generator GeoJSON (#1).

### Documentation

- The roadmap gets every pending step of phases 11 and 12, the village maps for the small burgs of
  a world, phases 13 (more of the web page) and 14 (export to other tools), a list of what waits on
  the owner, and this changelog (#65).
