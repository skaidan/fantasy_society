# Changelog

## Unreleased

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
