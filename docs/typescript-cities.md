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

Node 18+. Tests load samples from the repo-root `data/samples` (`../../../data/samples` relative to `tests/<dir>/`).

## Modules (`typescript/src/`)

| Path | Contents |
|---|---|
| `types/` | `city.types.ts` (GeoJSON export shape), `society.types.ts`, `city-config.types.ts` (District, Building, BuildingOccupancy, Business, Profession, CityConfiguration) |
| `models/` | `City` (typed accessors for features: buildings, roads, districts, water, rivers, walls, greens), `Society` |
| `parsers/` | `CityJsonParser` (`parse(string)`, `parseObject(unknown)`; throws `ParsingError` / `ValidationError`) |
| `validators/` | `CityValidator` |
| `services/CityAnalyzer` | extracts districts and buildings, assigns buildings to districts (point-in-polygon), area/center, distribution analysis |
| `services/BuildingClassifier` | seeded classification of every building into a type (`classifyAllBuildings`, `getClassificationReport`) |
| `services/PopulationDistributor` | seeded distribution of a total population across classified buildings into households (`distributePopulation`, `generateStatistics`) |
| `generators/` | `SocietyGenerator`, `FactionGenerator`, `NPCGenerator` |
| `utils/` | geometry helpers and seeded random |

## Usage

```ts
import { City } from '../src/models/City';
import { BuildingClassifier } from '../src/services/BuildingClassifier';
import { PopulationDistributor } from '../src/services/PopulationDistributor';
import fs from 'fs';

const city = new City(JSON.parse(fs.readFileSync('../data/samples/underhill.json', 'utf-8')));
const classifier = new BuildingClassifier(city, 42);
const buildings = classifier.classifyAllBuildings();

const distributor = new PopulationDistributor(city, classifier, 5600, 12345);
const occupancies = distributor.distributePopulation(buildings);
console.log(distributor.generateStatistics(occupancies));
```

Runnable examples are in `typescript/examples/`: `example.mjs` (society
generation), `example-building-classification.ts`,
`example-population-distribution.ts`.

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

### Planned

Profession mapping (buildings to professions), districts with wealth/type
attributes, and NPC/faction generation on top of the occupancy data. Linking
cities with the Python lore/enclave generator was removed and is pending a new
design.
