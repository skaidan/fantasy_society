# Design: city → enclave integration

Status: **TypeScript side implemented (profile, schema, `fantasy-city profile`); Python side proposed.**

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
| `districts[].type`, `wealth` | `services/districtCharacter.ts`. `getDistricts()` still returns the fixed `mixed` / `moderate`; the profile derives both (see below) |

**District type and wealth.** The classifier gives every district nearly the same
building mix, so the mix alone says little; watabou's district names carry more.
In order:

1. Name keywords, whole word, any case: slums → residential/poor; castle, palace, court → noble/wealthy; fortress, military, citadel, barracks → administrative/moderate; dock, harbour, harbor, wharf → merchant/moderate; fair, market, bazaar → merchant/moderate; forge, smithy, foundry → craftsman/moderate; temple, abbey, cathedral → temple/moderate. Simple plurals match too (castles, wharves, foundries). A name ending in road, street, lane, way or row ("Castle Road") is a street, so the name rule is skipped. First row that matches wins.
2. Building mix: for districts with at least 20 buildings, a noble, merchant, craftsman or temple share at least 1.5 times the city share and at least 3 points above it (noble → wealthy, the others moderate). Largest excess wins.
3. Otherwise `mixed` / `moderate`.

Nothing is inferred as `poor` from the mix, and `wealth` is never `mixed` in a profile. In the three samples only the name rule fires.

**Population.** `population` is the requested total, not a measured one. Some of
it is unhoused (buildings have limited capacity) and a few dozen buildings at the
edge of a map lie in no district, so the districts' populations can add up to
less (Underhill: 4,965 of 5,000). A district with no buildings has population 0
(Greenway Wharf's "Castle"). District names can repeat (Underhill has two "North
Docks"); keep both, the `id` tells them apart.

The contract is `data/city_profiles/city-profile.schema.json` (JSON Schema 2020-12,
no extra fields). One profile per sample city is committed next to it.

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

`fantasy-city profile` (installed as the `fantasy-city` bin, `dist/cli.js`) prints the
profile to stdout, or writes it with `--output FILE`. Exit codes: 0 ok, 1 error
(file, JSON, city), 2 usage error (including invalid name, population or seed).
`fantasy-lore generate --profile` is not implemented yet.

## Steps

1. **Done.** TypeScript: derive district type and wealth, then `buildCityProfile(city, options)` and its type.
2. **Done on the TypeScript side.** Shared contract: a JSON Schema in `data/city_profiles/`, plus one committed profile per sample city. The TypeScript tests check that built profiles equal the committed ones and validate; the Python tests should validate the same files.
3. Python: load and validate the profile, then apply the table above. Existing snapshots must not change.
4. `fantasy-city profile` is done, with a CI step that diffs its output against the committed Underhill profile. `fantasy-lore --profile` and the end-to-end job remain.

## Decisions

- **Villas store their districts.** Step 3 adds a `VillaDetails` section with the same `District` type as cities, filled from the profile. Without a profile a villa has no districts, as today.
- **Lore is always written in full in English and Spanish**, from the same dice rolls.

## Open questions

- **District lore.** How to turn the stored districts into narrative is still to be decided. Until then they are data only.
