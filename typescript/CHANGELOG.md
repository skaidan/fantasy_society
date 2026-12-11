# Changelog

## Unreleased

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
