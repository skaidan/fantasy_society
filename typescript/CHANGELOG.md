# Changelog

## Unreleased

Added:

- `world.province` of a burg gains `formName` (County, Duchy...) and `seat` (the id of the province's head burg); `WorldProvince.formName` is new (#?)
- The `world` block of a burg gains `travel` (the at most 8 burgs nearest along the map's routes, with distance, legs by kind of route and land, border and inn) and, for state capitals, `hubs`; new `travelOf` and `hubsOf` (`azgaar/travel.ts`), `WorldRoute.points` and `ground` (#124)
- The `world` block of one burg per state (the capital, else the first) gains `chronicle`: the year the state was founded, when an independence act says, and every Chronicle event that names it, with `result` and `near`; new `chronicleOf` and `carriesChronicle` (`azgaar/history.ts`), `WorldEvent.winner` (#123)
- The `world` block of a burg gains `precipitation` (the yearly precipitation of its cell as Azgaar keeps it, from the grid of a Full JSON or a `.map`); `WorldBurg.precipitation` is new (#117)
- The `world` block of a burg gains `around`: at most 10 markers and Chronicle battles within a day's travel (48 km), nearest first, with type, name, the first sentence of the note, direction, distance, unit and route; new `aroundOf` and `aroundSpots` (`azgaar/around.ts`), `WorldMarker.x`/`y` and `WorldEvent.parent` (#116)
- The `world` block of a burg gains `calendar` (the current year and the era of the map) and `history` (at most 12 events of the Chronicle that touch the burg: the wars, alliances and vassalages of its state, the battles near it, the acts and other events that name its state or cell). `World.events` now holds every event with a type and a start year, with its end, place and states, and `WorldSettings.calendar` is new (#113)
- `World.notices`: the warnings of `readWorld` as data, one `WorldNotice` (`{ code, params, text }`) for each entry of `World.warnings`, in the same order, so a caller can say them in its own words; the codes are `version` (`version`, `tested`), `mapNoCells`, `minimalNoCells`, `approximateCells`, `noGridPoints` and `burgsLeftOut` (`limit`, `skipped`). `warnings` and what `fantasy-city world` prints do not change (#110).
- `mapSvgOf`: the SVG drawing a `.map` holds, as text (untrusted: show it only as an image) (#108).
- Azgaar 1.163.2 is the tested version: the biome table is read from the settings of a 1.163 `.map`, a `.map` burg gets `height`, `temperature`, `coast` and `island` (from the grid and the burg's feature, in older saves with grid points too), and the `world` block gains `goods`, `market` and `trade` when the file has the economy (#105).
- The `world` block of a burg gains `currency` (the map's money, from `moneyUnit` of a JSON export or `options.map.units.money.unit` of a `.map`), `people`, `features` (`walls`, `citadel`, `plaza`, `temple`, `shanty`), `temperature`, `economy` (`product`, `treasury` and the state's `salesTax`) and `culture.type`, all optional and left out when the file does not carry them (`city-profile.schema.json` and the `world_info` validation of `fantasy-lore` say the same); the lore reads them for its prices and market days. The profiles of the Python tests are regenerated (#102).
- `profileStem(burg, profile)` and `nameSlug(name)` (`azgaar/profiles.ts`): the file name (without `.json`) that `fantasy-city world --profiles` gives a burg's profile, `<id>-<slug>`, now shared with the web page (which needs the names the links of `fantasy-lore world` are made from); the command's output does not change.
- `villageUrl`, `parseVillageUrl`, `VILLAGE_TAGS`, `VillageUrlError` (`watabou/village.ts`): the watabou Village Generator link (seed, tags, width, height, name, pop, style; `export` never) and its parser, which refuses other hosts, schemes, paths, user info and ports. `wantsVillageMap` and `VILLAGE_MAX_PEOPLE` (1000) in `azgaar/links.ts`: a `village` or `hamlet` group, a village preview, or a group the user made with a city preview and at most 1000 people gets a `village` link in `readWorld` (`LinkBurg.group` is new); towns and cities keep the city link. The links of Azgaar's default groups are unchanged.
- `publicBuildings` in the profile (`CityProfilePublicBuilding`): for each district, its public buildings as `{ index, type, plan }` (the plan URL that `fantasy-city plans` writes, null for a market), built by `planContext` and `recipeOf` (`plans/sidecar.ts`), which the sidecar now uses too. Optional in `city-profile.schema.json` (old profiles still validate; `profileVersion` stays 1); with a `source.url` the URLs use its seed text. The three committed profiles are regenerated (they only gain the list).
- `fantasy-city plans <map> [--profile P | --seed N] [--only-public] [--building N ...] [--output FILE]` and `plansFromJson`, `serializePlans`, `mapSeedOf`, `PUBLIC_BUILDING_TYPES` (`plans/sidecar.ts`): the sidecar `<city>.plans.json` (`planFormat: 1`) with a recipe (tool, seed, tags, floors, footprint bit map, URL, `toolVersion: null`) for each public building and any index asked for; types with no tool are listed with `plan: null` and a reason. Offline: nothing is fetched. JSON Schema `data/city_profiles/city-plans.schema.json` (also exported as `fantasy-society/city-plans.schema.json`) and the example `data/city_profiles/moonlight.plans.json`.

Changed:

- Every port of an Azgaar `.map` finds its sea side: a port looks up to 8 rings of the map's grid for water (it was 3, and 14 of 159 ports of a real map found none, so their link had `coast=0` and no `sea`), taking first the water of the feature the burg names in `burg.port` (record 9 holds the feature of each grid cell), then any water; the links stay not exact and the Full JSON does not change (#91)
- `readWorld` of a `.map` with the grid records (6, 7 and 11) makes the watabou link of every port and village from the map's grid: the grid cell under the burg (`findGridCell`) gives the temperature, the nearest grid water cell its sea side (a port looks up to 3 rings out). `LinkCells` gains `approximate` and `gridAt`, `LinkBurg` gains `x` and `y`. Such a link has `exact: false` and a reason; a `.map` with no grid points keeps no link, as before. A group with no preview (fort, monastery, caravanserai, trading post) now gets a link by its people: a village map up to `VILLAGE_MAX_PEOPLE`, a city map above, `exact: false` (before: `kind: 'none'`). Full JSON links are unchanged. The village tag of a one-cell island is now two tags, `island` and `district` (it was one unknown tag that would have thrown). Fetching profiles still follows only exact city links (#85)
- A district's `wealth` in the profile is guessed from the map, relative to the same city (`districtWealth.ts`, `districtEvidence.ts`): footprint of its houses, building density, distance to the plazas, inside or outside the walls, and its share of noble, merchant and temple buildings. Names such as castle or slum still decide; the three committed profiles are regenerated (Underhill 4 wealthy, 7 moderate, 4 poor; Moonlight 1, 4, 3; Greenway Wharf 1, 6, 2; before, almost every district was moderate). `deriveDistrictCharacter` takes an optional score as fourth argument.

Added:

- `plans/` (pure, offline; first steps of the building-plan links, `docs/BUILDING_PLANS_STUDY.md` 6.6): `buildingId`, `planSeed` and `planSeedOf` (`1 + fnv1a("building:<mapSeed>:<index>") mod 2147483646`, independent of the building type); `dwellingsUrl`, `onePageDungeonUrl` and their parsers `parseDwellingsUrl`, `parseOnePageDungeonUrl`, which refuse other hosts, `http:`, user info, ports, other paths and unknown tags (`DWELLINGS_TAGS`, `ONE_PAGE_DUNGEON_TAGS`, `PlanUrlError`); `PLAN_RULES` and `buildingPlan` (tags, room set and floors per building type; warehouse, mill, forge, market, castle and other return no plan with a reason); `footprintToPlan`, `encodePlan`, `decodePlan`, `cellSizeFromAreas` and `polygonArea` (oriented bounding rectangle, one cell size per city, half-cell rule, best of four offsets, 11 by 11 limit, overlap measure). Nothing fetches, nothing is stored and the generated output does not change. `entrance` is not built (untested in Dwellings).

Added:

- `world.nearby` and `world.id` in the profile: the 5 nearest burgs with compass direction,
  distance in the map's own unit and scale, and the route (`road`, `trail`, `sea`) that joins them.
  `readWorld` reads the routes, the distance setting and each burg's haven (`World.routes`,
  `WorldSettings.distance`, `WorldBurg.haven`); `nearby.ts` exports `nearbyBurgs`,
  `compassDirection` and `routeBetween`. The JSON schema describes both fields.
- `fantasy-city world --state ID|NAME` keeps the burgs of one state (also with `--burg`).

Added:

- The burg's own sheet in the `world` block (`world.sheet`): the coat of arms, the meaning of the name when it is plain words, the notes, the markers on the burg's cell and the battles of the Chronicle on it. `sheetOf`, `armsOf`, `meaningOf` and `htmlToText` are exported; `World` has `markers` and `events`. Notes are turned from HTML to plain text and never evaluated; the old flat notes of a `.map` are read too. The JSON schema describes the new part.
- `profileFromJson(text, options)`: the whole pipeline (parse, city, profile) in one call; it also returns the parsed export. The CLI, `worldProfiles` and the web page use it. `errorMessage(error)` is exported too, and `worldProfiles` and its types are now exported from the library entry.

Changed:

- `worldProfiles` does no IO: the `fetch` and `launcher` and `timeoutMs` options are replaced by `fetchMap(url) => Promise<{ json, source }>` (given, it fetches; the CLI gives the browser fetch). `main` is removed from `cli.ts`: `runCli` is the one dispatcher (exit codes and messages unchanged).

Removed:

- The unused types of `city-config.types.ts`: `BuildingOccupancyConfig`, `NpcOccupant`, `BusinessReference`, `ProfessionCategory`, `ProfessionTemplate`, `Profession`, `BusinessType`, `Business`, `PopulationDistribution`, `CityConfiguration`, `GuardStation`, `CityConfigurationOptions`, `CityConfigurationReport`.
- The unused `ValidationResult`, `ParseOptions` and `CitySummary` types and the `isMetadataFeature` and `isBuildingsFeature` guards of `city.types.ts`.
- The exports (now module-private) `WATABOU_PATH`, `MAX_TEXT`, `MAX_NEIGHBOURS` and `ProfileMode`; the district character constants (`DEFAULT_CHARACTER`, `MIN_BUILDINGS_FOR_MIX`, `MIX_RATIO_THRESHOLD`, `MIX_MARGIN_THRESHOLD`, `MIX_CHARACTERS`, `ROAD_WORDS`, `wordForms`) and the household helpers (`createHouseholdRoles`, `createPublicBuildingRoles`, `getPublicBuildingRoles`, `determineWealthClass`, `getProfessionForBuildingType`, `calculateHouseholdCount`) are no longer exported from their modules; `BrowserSession` and `FetchedMap` of `watabou/fetch.ts` likewise.

Added:

- The optional `world` block of the city profile (generator `azgaar`, its version, the burg group, state with form and form name, province, culture, religion with deity, biome, height, port, coast, river, island, capital of its state, neighbouring states and their relation) and the optional `mapless: true`. `worldProfiles` writes `world` on every profile and `mapless` on every burg that got no watabou map; `CityProfileOptions.world`, `CityProfileWorld`, `WorldRelation`, `worldBlock` and `cleanText` are exported, and `WorldBurg.island` is read from the map's features of a Full JSON. Texts are cleaned to 120 characters with no control characters. Profiles built from a file or a URL are unchanged. See `docs/AZGAAR_MAPPINGS.md`.
- `fantasy-city world <file>`: reads an Azgaar Fantasy Map Generator export (Full JSON, Minimal JSON, or the `.map` save in plain text, base64 or gzip; tested against 1.162.0) and prints a JSON summary of its burgs. `--profiles DIR` writes one profile per burg (`--fetch` goes through the watabou fetch for burgs with a city link; the others get a map-less profile with `districts: []` and no `source`), `--burg` picks one. `readWorld`, `buildLink`, `burgSeed` and the `World` types are exported. Limits: 64 MiB before and after gunzip, 20,000 burgs.
- `fantasy-city fetch <url>` and `fantasy-city profile --url <url>`: a watabou city-generator URL as an input (headless Edge or Chrome through the optional `playwright-core`; `FANTASY_CITY_BROWSER`). `parseWatabouUrl`, `exportUrl`, `profileSeed` are exported.
- Optional `source { url, generator, version }` in the city profile (schema, `CityProfile.source`, `CityProfileOptions.source`). Profiles built from a file are unchanged.
- `buildCityProfile(city, { name, population, seed })` and the `CityProfile` type: the JSON contract with the Python package (`data/city_profiles/city-profile.schema.json`, one committed profile per sample city). Validates its options (`InvalidProfileOptionsError`).
- `deriveDistrictCharacter` (`services/districtCharacter.ts`): district `type` and `wealth` from the district name, then the building mix. `CityAnalyzer.getDistricts()` is unchanged.
- `fantasy-city profile` command (`bin`, `dist/cli.js`). The library entry does not export it.
- `ajv` as a dev dependency, for the schema tests.

Breaking changes (0.1.0, no external users yet):

- Removed the unfinished society generators (`SocietyGenerator`, `FactionGenerator`, `NPCGenerator`), the `SocietyModel` and the society types. The package is cities only.
- Removed `createSeededRandom` and `createSeededRandomMulberry32`. Use `createRng(seed)` (Mulberry32) or `resolveRng({ rng, seed })`.
- Random output changed: both services now use Mulberry32 (the old population LCG was degenerate, output stuck in ~[0.21, 0.25]), so results differ from earlier versions for the same seed.
- `BuildingClassifier` constructor: `new BuildingClassifier(city, { seed?, rng? })` instead of `(city, seed)`.
- `PopulationDistributor` constructor: `new PopulationDistributor(totalPopulation, { seed?, rng? })`; the unused `city` and `classifier` parameters were dropped.
- `PopulationDistributor.generateStatistics` is now the free function `generateStatistics(occupancies, requestedPopulation?)`; `unhoused` is computed from `requestedPopulation`.
- `CityValidator.validate` returns `{ ok: true, value } | { ok: false, errors }` instead of `string[]`, and now checks every feature (string `type`; `coordinates` for buildings, `geometries` for districts).
- `BuildingClassifier` now keeps public building types (temple, tavern, inn, market, guardhouse, administrative) instead of overwriting them with `common_house`, and no longer drops buildings outside known districts.
- Population types moved to `types/population.types.ts`; the city-config `BuildingOccupancy` was renamed `BuildingOccupancyConfig`. City-config types (`Building`, `BuildingType`, `District`, ...) are now exported from the package root.
- ESLint 9 flat config (`eslint.config.mjs`) replaces `.eslintrc.cjs`.
