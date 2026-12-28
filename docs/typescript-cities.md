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
| `types/` | `city.types.ts` (GeoJSON export shape), `city-config.types.ts` (District, Building), `population.types.ts` (Household, BuildingOccupancy, PopulationDistributionStats) |
| `models/` | `City` (typed accessors for features: buildings, roads, districts, water, rivers, walls, greens) |
| `parsers/` | `CityJsonParser` (`parse(string)`, `parseObject(unknown)`; throws `ParsingError` / `ValidationError`) |
| `validators/` | `CityValidator` (`validate(unknown)` returns `{ ok: true, value: CityExport }` or `{ ok: false, errors: string[] }`) |
| `services/CityAnalyzer` | extracts districts and buildings, assigns buildings to districts (point-in-polygon), area/center, distribution analysis |
| `services/BuildingClassifier` | seeded classification of every building into a type (`classifyAllBuildings`, `getClassificationReport`) |
| `services/PopulationDistributor` | seeded distribution of a total population across classified buildings into households (`distributePopulation`); `generateStatistics(occupancies, requestedPopulation?)` reports `unhoused` |
| `services/population/` | pure helpers: `households.ts` (household and role creation, taking an `Rng`) and `statistics.ts` (`generateStatistics(occupancies)`) |
| `services/CityProfile`, `services/districtCharacter` | `buildCityProfile(city, { name, population, seed })` builds the city profile (see below); `deriveDistrictCharacter` derives a district's type and wealth from its name and building mix |
| `plans/` | pure, offline building-plan links: plan seed per building (`planSeed`), Dwellings and One Page Dungeon URL builders and parsers, plan rules per building type (`PLAN_RULES`, `buildingPlan`), footprint to Dwellings bit map (`footprintToPlan`); see "Building plan links" below |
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

A district also carries `publicBuildings` (optional; left out when it has none): its public
buildings (temple, tavern, inn, market, guardhouse, administrative) in index order, each as
`{ index, type, plan }`, where `index` is the building's place in the map's list and `plan` the URL
that `fantasy-city plans` writes for it (null for a market, which has no plan tool). They are built
by the same function (`recipeOf` in `plans/sidecar.ts`), so the profile and the sidecar agree; with
a `source.url` the URLs are made from its seed text, as `plans --profile` does. The Python lore reads
the list to give each notable place its building. The key is optional, so older profiles still
validate and load; `profileVersion` stays 1.

How `wealth` is guessed: a district name that says castle, palace, court (wealthy) or slum (poor) decides.
For every other district `districtWealth.ts` makes a score from the map, relative to the same city:
the median footprint of its houses against the districts' median (weight 1), its buildings per area
against the city's (0.5, crowded is poorer), its distance to the city centre (1; the plazas, else the
middle of the buildings), inside or outside the walls (0.75, when the map has walls), and its share of
noble estates, merchant houses and temples (0.75). A score of 1.1 or more is wealthy, -0.75 or less
is poor, the rest moderate. A part the map cannot give counts as 0. No randomness.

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

### From an Azgaar world (`world`)

```bash
fantasy-city world <file> [--burg ID|NAME]
fantasy-city world <file> --profiles DIR [--fetch] [--burg ID|NAME] [--state ID|NAME] [--timeout SECONDS]
```

`readWorld(bytes | text)` (exported from the package root, with `buildLink`, `burgSeed` and the
`World` types) turns an Azgaar export into a `World`: the burgs with the context Azgaar knows for
each (state, province, culture, religion, biome, river, height, temperature, coat of arms, note)
and the watabou preview link.

- Formats, detected from the content: Full JSON, Minimal JSON, and the `.map` save (plain text,
  base64, or gzip, as Azgaar's own loader detects them). A JSON that is only `PackCells` or
  `GridCells` is refused. Minimal has no cell data, so the burg has no religion, biome, province,
  river, height, temperature or coast, and no exact link (the world carries a warning). A `.map`
  stores the cell arrays (biome, religion, province, river, routes) but not the geometry (the
  cell points, harbour), so it gives no exact link for a port or a village; height, temperature
  and coast come from its grid (see [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md)). The readers are
  checked against Azgaar 1.163.2; another version is a warning.
- The link is rebuilt in our code (`links.ts`) from Azgaar's `createWatabouCityLinks`,
  `createWatabouVillageLinks` and `createWatabouDwellingLinks`, so it needs no browser. Its
  `kind` is `city`, `village`, `dwelling`, `custom` (a link the user set on the burg that is
  none of those) or `none` (a group with no preview, such as a fort). A user `burg.link` (http or
  https) wins. Against a live world of 637 burgs, the Full JSON gives the 621 links Azgaar wrote
  byte for byte (296 city, 325 village; 16 burgs have none).
- Village maps: `villageUrl` and `parseVillageUrl` (`watabou/village.ts`) build and read the Village Generator link; `wantsVillageMap` (`links.ts`) says which burgs get it: a `village` or `hamlet` group, a group with the village preview, or a group the user made with the city preview and at most 1000 people (`VILLAGE_MAX_PEOPLE`, the line between a village and a villa in the lore). `capital`, `city` and `town` keep the city link. Links only, nothing is fetched; see [VILLAGE_MAPS_STUDY.md](VILLAGE_MAPS_STUDY.md).
- A burg's seed is the map seed plus its id padded to four digits (13 digits), or the burg's
  `MFCG` seed when set. People are `population * populationRate * urbanization`.
- `worldProfiles(world, { fetch, launcher, select, onProfile, onProgress })`. With `--fetch`, a
  burg with an exact city link goes through the watabou fetch (one at a time, progress on
  standard error) and gets the full profile with `source`. Everything else (no `--fetch`, a
  village, no link, a link the file cannot give, a failed fetch) gets a map-less profile: name,
  seed, population, `features {walls, river, water}`, a temple or a market from the burg's
  flags, `districts: []`, `mapless: true` and no `source`, because no map was read. After three
  fetches fail in a row the rest are map-less. A map-less profile tells Python that its counts
  are not facts (no tavern on the map does not mean no tavern).
- Every profile, fetched or not, has the `world` block (`worldBlock`): the burg group, its state
  with the form and the neighbouring states and their relation, the province, culture, religion
  and deity, the biome, the height, and whether it is a port, on the coast, on a river, on an
  island, the capital of its state, and, from the economy, its goods, market and trade. A field the file does not carry is left out (a Minimal JSON
  has no cells; an old `.map` with no grid points has no height or coast), and neutral lands (state 0) give no
  state. Every text is cleaned: control characters out, white space collapsed, 120 characters.
  The Python side puts it in the lore: see [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md).
- The burg's own sheet (`sheetOf`, `world.sheet`): the coat of arms, the meaning of the name when it
  is made of plain words, the notes (HTML turned into plain text by `htmlToText`, never evaluated,
  and read from the old flat `.map` notes too), the markers on the burg's cell (3 at most) and the
  battles of the Chronicle on its cell (5 at most). See [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md).
  `World` now has `markers` and `events`.
- The nearest burgs (`world.nearby`, from `nearby.ts`): up to 5, with the compass direction (8
  points; Azgaar's y grows southwards), the distance in the map's own unit and scale when the file
  has them, and `by` (`road`, `trail`, `sea`) when a route joins two burgs. `world.id` is the burg's
  id. `readWorld` also reads `routes`, the distance setting and each burg's `haven`. See
  [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md#the-nearest-burgs-worldnearby).
- `--state ID|NAME` keeps one state's burgs (alone or with `--burg`); an unknown one is a usage
  error. The profiles can then be turned into pages by `fantasy-lore world`.
- Files are `<id>-<slug>.json` in `--profiles DIR` (`profileStem(burg, profile)`; `nameSlug` is the slug). The web page makes the same profiles in the browser, without a fetch, and lists the burgs of a world to pick one.
- Limits: 64 MiB before and after gunzip (a gzip bomb stops at the limit), 20,000 burgs, no
  `eval`, keys such as `__proto__` are dropped. A note is turned into plain text (`htmlToText`) and nothing renders it.
- Tests: `tests/azgaar/` with small trimmed fixtures (`tests/azgaar/fixtures/README.md`). With
  `FANTASY_CITY_AZGAAR_DIR=<folder with world-Full.json, world-123456789.map and burg-links.json>`
  the live test compares every link byte for byte.

### Building plan links (`plans/`)

Steps 1 to 5 of [BUILDING_PLANS_STUDY.md](BUILDING_PLANS_STUDY.md) section 6.6. Links only: the owner chose not to store plan data. The `plans` command and the `publicBuildings` list of the profile use this (step 6), and nothing here touches the network. Households get no building yet (later).

- `buildingId(mapSeed, index)` is `building:<mapSeed>:<index>`; `planSeed(mapSeed, index)` is `1 + fnv1a(id) mod 2147483646`. The type is not part of it.
- `dwellingsUrl({ seed, tags, floors, rooms, footprint, name })` and `onePageDungeonUrl({ seed, tags, name })` build the links; `parseDwellingsUrl` and `parseOnePageDungeonUrl` read them back and throw `PlanUrlError` for another host, scheme, path, user info, port, repeated parameter or unknown tag. `entrance` is left out (TODO: untested).
- `PLAN_RULES[type]` gives tool, tags, room set and floors (poor houses 1, common 2, merchants and nobles 3). `buildingPlan({ type, mapSeed, index, polygon?, cellSize?, poor?, name? })` gives `{ tool, recipe, url }`, plus `footprint` (with `overlap`) when a polygon and a cell size are given, or `{ tool: null, reason }` for warehouse, mill, forge, market, castle and other.
- `cellSizeFromAreas(areas)` is one cell size per city (side whose square is a twentieth of the median building area). `footprintToPlan(ring, cellSize)` returns `{ plan, w, h, cells, overlap, cellSize, shrunk }`, or `undefined` for a degenerate polygon. On the three samples it fits 11 by 11 for 98.3 to 99.2 percent of the buildings, with a mean overlap of 0.884 to 0.890.

#### The `plans` command (sidecar)

```bash
node dist/cli.js plans ../data/samples/moonlight.json --profile ../data/city_profiles/moonlight.json --output moonlight.plans.json
node dist/cli.js plans map.json --seed 12345 --building 7 --building 90     # also buildings 7 and 90
```

Writes `<city>.plans.json` (`planFormat: 1`, schema `data/city_profiles/city-plans.schema.json`, example `data/city_profiles/moonlight.plans.json`): the map's seed text (`mapSeed`: the seed of the profile's `source.url`, else the profile's seed) and the seed that drew the types (`typeSeed`), the generator and its version, one `cellSize` for the city and a list of `recipes` sorted by building `index`. The map file has no seed, so give `--profile` (its `seed` draws the building types as `profile` does, so the types match the profile's counts) or `--seed N`.

- By default a recipe for each public building: temple, tavern, inn, market, guardhouse, administrative. `--building N` (repeatable) adds any index; a bad index is a usage error (exit 2). `--only-public` says the default out loud and cannot be combined with `--building`.
- A Dwellings recipe has `tool`, `seed`, `tags`, `floors`, `rooms` (when there is a room set), the footprint `plan` bit map with `w` and `h` (null when the polygon is degenerate), the `url` and `toolVersion: null`. The temple is a One Page Dungeon recipe (`seed`, `tags`, `url`). A type with no good tool (market, warehouse, mill, forge, other) is listed with `tool: null`, `plan: null` and a `reason`, and no URL.
- `toolVersion` is always null: nothing is fetched, no network at all, and the tool's version is unknown. `entrance` is not written (its edge encoding is untested; the TODO stays in `footprint.ts`).
- The text is the same byte for byte for the same map and options. Public buildings per sample: Moonlight 16 (11 with a plan, the 5 markets without), Underhill 89 (71), Greenway Wharf 17 (15).

### Planned

Profession mapping (buildings to professions). The unfinished society/faction/NPC generators were removed; the
TypeScript side is cities only. The Python side of the city-enclave link is pending (see INTEGRATION_DESIGN.md).
