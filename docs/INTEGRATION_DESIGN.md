# Design: city → enclave integration

Status: **proposed, not implemented.**

Goal: take a city exported from watabou's generator, analyse it with the
TypeScript package, and generate a matching settlement with the Python package,
so that the districts, shops and places of worship in the lore are the ones on
the map.

## Approach: a JSON file between the two packages

The TypeScript side writes a **city profile**; the Python side reads it. Neither
package imports or launches the other, so each keeps its own tests and releases.

```
watabou export ──> typescript: parse, classify, populate ──> city-profile.json
                                                                    │
settlement JSON + lore <── python: generate with the profile <──────┘
```

Alternatives rejected:

- **Port one side to the other language.** Two implementations of the same rules to keep in step.
- **Launch Node from Python (or the reverse).** Both runtimes needed at run time, and errors are hard to trace.

## The city profile

```json
{
  "profileVersion": 1,
  "name": "Underhill",
  "seed": 12345,
  "population": 5000,
  "features": { "walls": true, "river": true, "water": true },
  "buildings": { "temple": 12, "tavern": 15, "market": 18, "common_house": 4068 },
  "districts": [
    { "id": "district_0", "name": "Old Town", "type": "merchant", "wealth": "wealthy", "population": 640 }
  ]
}
```

| Field | Source in the TypeScript package |
|---|---|
| `name`, `population`, `seed` | Given by the caller; the watabou export contains none of them |
| `features` | Presence of non-empty `walls`, `rivers` and `water` features |
| `buildings` | Count per `BuildingType` from `BuildingClassifier` |
| `districts[].id`, `name` | `CityAnalyzer.getDistricts()`; the names come from the watabou export |
| `districts[].population` | `generateStatistics().byDistrict` |
| `districts[].type`, `wealth` | **To be written.** `getDistricts()` returns the fixed values `mixed` and `moderate`; derive both from the mix of building types in each district |

`profileVersion` changes only when a field is removed or changes meaning. Python
rejects versions it does not know.

## How Python uses it

`EnclaveGenerator.generate_settlement(..., profile=None)`. Without a profile,
output stays exactly as it is today.

| Settlement field | With a profile |
|---|---|
| `settlement_type` | Chosen from the population unless given (see below) |
| `name` | From the profile |
| `details.districts` | One per profile district; `wealth` maps to `character`, relative population to Small / Medium / Large |
| `worship_places` | Count limited by the number of temples; none if the map has none |
| `services` | Inns and taverns only if the map has them |
| `location` | Limited to river or coast entries when the map has that water |
| Everything else | Rolled on the tables, as today |

Population to type follows `data/ENCLAVE_ANALYSIS.md`: up to 1,000 village, up
to 15,000 villa, up to 100,000 city, above that capital. Trading posts and
fortifications are never inferred; the caller asks for them.

The rule when both disagree: **the map wins over the dice.**

### Reproducibility

Same profile and same seed must give the same settlement. Constrained fields must
still consume the dice rolls they would have used, so that adding a constraint to
one field does not change the unrelated ones.

## Commands

```bash
npx fantasy-city profile underhill.json --name Underhill --population 5000 --seed 12345 > city-profile.json
fantasy-lore generate --profile city-profile.json --format full
```

The TypeScript package has no command line today; `profile` would be its first command.

## Steps

1. TypeScript: derive district type and wealth from their buildings, then `buildCityProfile(city, options)` and its type, with snapshots for the three sample cities.
2. Shared contract: a JSON Schema in `data/`, plus one committed profile per sample city. Both test suites validate against them, so a change on one side breaks the build.
3. Python: load and validate the profile, then apply the table above. Existing snapshots must not change.
4. The two commands, and an end-to-end CI job.

## Open questions

- **Villas have no `details` section.** A mid-sized map with districts needs either a `VillaDetails` or to drop the districts.
- **Language.** Places extracted from `enclaves.md` are in Spanish and the generator tables are in English. Decide on one before mixing them in the same lore.
