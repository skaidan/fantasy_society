# TypeScript: city parsing and analysis

The `typescript/` project reads cities exported as JSON from
[watabou's Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator),
validates them, classifies buildings, and distributes a population across them.
The export format is described in [JSON_SCHEMA.md](JSON_SCHEMA.md). Sample cities
(`underhill`, `moonlight`, `greenway_wharf`) are in `data/samples/`.

## Setup

```bash
cd typescript
npm install
npm test               # jest (ts-jest)
npm run test:coverage
npm run lint
npm run build          # tsc -> dist/
```

Node 20+. ESLint 9 flat config in `eslint.config.mjs`. Tests load samples from the repo-root `data/samples` (`../../../data/samples` relative to `tests/<dir>/`).

## Modules (`typescript/src/`)

| Path | Contents |
|---|---|
| `types/` | `city.types.ts` (GeoJSON export shape), `city-config.types.ts` (District, Building, Business, Profession, CityConfiguration), `population.types.ts` (Household, BuildingOccupancy, PopulationDistributionStats) |
| `models/` | `City` (typed accessors for features: buildings, roads, districts, water, rivers, walls, greens) |
| `parsers/` | `CityJsonParser` (`parse(string)`, `parseObject(unknown)`; throws `ParsingError` / `ValidationError`) |
| `validators/` | `CityValidator` (`validate(unknown)` returns `{ ok: true, value: CityExport }` or `{ ok: false, errors: string[] }`) |
| `services/CityAnalyzer` | extracts districts and buildings, assigns buildings to districts (point-in-polygon), area/center, distribution analysis |
| `services/BuildingClassifier` | seeded classification of every building into a type (`classifyAllBuildings`, `getClassificationReport`) |
| `services/PopulationDistributor` | seeded distribution of a total population across classified buildings into households (`distributePopulation`); `generateStatistics(occupancies, requestedPopulation?)` reports `unhoused` |
| `services/population/` | pure helpers: `households.ts` (household and role creation, taking an `Rng`) and `statistics.ts` (`generateStatistics(occupancies)`) |
| `services/CityProfile`, `services/districtCharacter` | `buildCityProfile(city, { name, population, seed })` builds the city profile (see below); `deriveDistrictCharacter` derives a district's type and wealth from its name and building mix |
| `cli.ts` | `fantasy-city` command (`main(argv, io)`); not part of the library entry |
| `utils/` | geometry helpers and type guards (`isPolygonRing`), seeded Mulberry32 `Rng` (`createRng`, `resolveRng`) |

## Usage

Everything is exported from the package root (`fantasy-society`; inside this repo,
`typescript/src/index.ts`). Run from the repository root:

```ts
import fs from 'fs';
import {
  BuildingClassifier,
  City,
  CityJsonParser,
  PopulationDistributor,
  generateStatistics,
} from 'fantasy-society';

const raw = fs.readFileSync('data/samples/underhill.json', 'utf-8');
const city = new City(new CityJsonParser().parse(raw));
const classifier = new BuildingClassifier(city, { seed: 42 });
const buildings = classifier.classifyAllBuildings();

const distributor = new PopulationDistributor(5600, { seed: 12345 });
const occupancies = distributor.distributePopulation(buildings);
console.log(generateStatistics(occupancies, 5600));
```

Runnable examples are in `typescript/examples/`: `example-building-classification.ts` and
`example-population-distribution.ts`.

### Randomness

Services take `{ rng?: Rng; seed?: number }`. Pass a `seed` for reproducible
output, or an `Rng` from `createRng(seed)` to share one generator. With neither,
a seed is drawn from `Math.random()` (the only use of it in `src/`). Output for a
given seed is pinned by snapshot tests (generated with the Mulberry32 generator; they were regenerated deliberately when it replaced the old LCGs) (`tests/snapshots.test.ts`) over the three
sample cities.

## Design notes

### Data available from the export

A typical city has thousands of building polygons (Underhill: 4,861), a few
named districts (15), plus roads, walls, rivers and water. Buildings carry only
geometry and district membership; type, size, purpose and wealth have to be
inferred, which is what the classifier does.

### Building classification

Approximate target shares (see `BuildingClassifier` for the actual rules, which
also depend on district and location):

- Noble estates: 1-2 per district, 15-40 inhabitants
- Merchant houses: 5-10% of buildings, 8-20 inhabitants
- Craftsman workshops: 10-15%, 4-12 inhabitants
- Common housing: 60-70%, 4-8 inhabitants
- Public buildings (temples, taverns, markets, guard houses, administration):
  variable occupancy

### Population distribution

Total population (for example 5,600 for Underhill) is spread over buildings
respecting capacity: roughly 10-15% in noble/merchant houses, 20-30% in
workshops, 55-70% in common housing, the rest in public buildings. Households
get roles (owner, family, servants, apprentices). All steps are seeded so output
is reproducible.

### City profile and command line

`buildCityProfile` summarises a city for the Python generator: features
(walls, river, water, each present and non-empty), building counts, and
districts with `type`, `wealth`, population and the count of each building type inside
them (`buildings`, omitted for a district with no buildings; the per-type sum can be lower than
the total because of buildings that lie in no district). The format and the district
rules are in [INTEGRATION_DESIGN.md](INTEGRATION_DESIGN.md); the contract is
`data/city_profiles/city-profile.schema.json`. `population` is the requested
total, so the districts can add up to less.

```bash
cd typescript
npm run build
node dist/cli.js profile ../data/samples/underhill.json --name Underhill --population 5000 --seed 12345 > profile.json
node dist/cli.js --help
```

(`npx fantasy-city` works once the package is installed.) Exit codes: 0 ok,
1 error, 2 usage error.

Regenerate the committed profiles (after changing the classifier, the
distributor or the district rules; review the diff):

```bash
cd typescript && npm run build
node dist/cli.js profile ../data/samples/underhill.json --name Underhill --population 5000 --seed 12345 --output ../data/city_profiles/underhill.json
node dist/cli.js profile ../data/samples/moonlight.json --name Moonlight --population 2000 --seed 12345 --output ../data/city_profiles/moonlight.json
node dist/cli.js profile ../data/samples/greenway_wharf.json --name "Greenway Wharf" --population 1800 --seed 12345 --output ../data/city_profiles/greenway_wharf.json
```

`tests/services/CityProfile.test.ts` fails if a committed file differs from
what the code builds.

### From a watabou URL (`fetch`, `profile --url`)

A watabou URL (`https://watabou.github.io/city-generator/?name=...&population=...&size=...&seed=...`)
returns the generator app, not JSON. With `export=json` added, the app downloads its own JSON
export by itself. `fantasy-city` does that in a headless browser, so the map is produced by
watabou's public page and its `export=json` option, not by this project. The same URL gives the
same map for the same generator `version`; the profile records it as `source.version`.

```bash
fantasy-city fetch "<url>" [--output FILE] [--timeout SECONDS]
fantasy-city profile --url "<url>" [--name N] [--population P] [--seed S] [--output FILE] [--timeout SECONDS]

# one line, URL to HTML
fantasy-city profile --url "<url>" | fantasy-lore generate --profile - --format html > city.html
```

- Name and population default to the URL's `name` and `population`; `--name`, `--population`
  and `--seed` override them, and one of them must come from somewhere.
- Seed: the URL's `seed` when it is a safe integer. Otherwise (text, too large, or missing) the
  seed is the FNV-1a 32-bit hash of the `seed` text, or of the clean URL when there is none, so
  the same URL always gives the same seed. The CLI prints a note on standard error when it maps.
- Only `https://watabou.github.io/city-generator/` (with or without `index.html`) is accepted: no
  other host, no `http:`, no user info, no port, no repeated parameters. The `export` parameter
  and the fragment are dropped.
- Needs a browser: Edge, then Chrome, or the one named in `FANTASY_CITY_BROWSER` (`msedge`,
  `chrome`), plus the optional dependency `playwright-core` (installed with the package where it
  can be). With no browser the command says so and exits 1. The browser runs headless in a fresh
  context, every request outside `watabou.github.io` is blocked, downloads go to a temporary
  folder that is deleted afterwards, and the wait is 60 seconds (`--timeout`).
- The URL must carry a `size` parameter, as the addresses the generator gives do. Without it the
  page does not export and the command times out.
- The result is checked (`values.generator` is `mfcg`) before it is used. The profile gets
  `source { url, generator, version }` (the clean URL, `mfcg`, the export's version). Profiles
  built from a file have no `source` and are byte for byte what they were.
- Tests use a fake browser. A live test runs only with `FANTASY_CITY_LIVE=1`
  (`FANTASY_CITY_LIVE=1 npx jest tests/watabou/fetch`).

### Planned

Profession mapping (buildings to professions). The unfinished society/faction/NPC generators were removed; the
TypeScript side is cities only. The Python side of the city-enclave link is pending (see INTEGRATION_DESIGN.md).
