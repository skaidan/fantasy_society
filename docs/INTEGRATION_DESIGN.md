# Design: city → enclave integration

Status: **implemented on both sides** (TypeScript: profile, schema, `fantasy-city profile`; Python: `fantasy-lore generate --profile`). The stored districts are narrated in the lore of every settlement type (see Decisions).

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
| `districts` (top level, every type) | One per profile district (a profile with no districts keeps the rolled ones), same order; `wealth` maps to `character` (wealthy → Rich, moderate → Moderate, poor → Poor), population relative to the mean to Small (< 0.5x) / Medium / Large (> 1.5x); keeps `id`, `type` and `inhabitants` |
| `worship_places` | Count limited by the number of temples; none if the map has none. A fortification's rolled `Chapel` support feature is also dropped when there is no temple |
| `services`, `shops` | Inn-like entries only if the map has inns, Tavern only if it has taverns |
| `location` | River entries need `features.river`, coast entries `features.water`; with water on the map only matching entries are chosen, without it they are excluded. Chosen from the same roll, no extra draw |
| `map` | The flags and the building counts of the profile, kept as they are (see Phase 6) |
| `leadership`, `law_enforcement`, `details` (landmarks, government buildings, military features), `society`, `hooks` | Fitted to walls, markets, guardhouses, noble estates, workshops, merchant houses and administrative buildings (see Phase 6) |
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
`fantasy-lore generate --profile FILE` accepts `--type`, `--name`, `--seed`, `--format`, `--lang` and `--output` (explicit arguments beat the profile) and rejects `--count` above 1. An invalid profile exits with 1 and names the field.

## Steps

1. **Done.** TypeScript: derive district type and wealth, then `buildCityProfile(city, options)` and its type.
2. **Done on the TypeScript side.** Shared contract: a JSON Schema in `data/city_profiles/`, plus one committed profile per sample city. The TypeScript tests check that built profiles equal the committed ones and validate; the Python tests should validate the same files.
3. **Done.** Python: `city_profile.py` (strict validation, tested against the JSON Schema) and `profile_rules.py` (the table above, applied after the rolls). Existing text snapshots do not change; the JSON snapshots gained the top-level `districts`.
4. **Done.** `fantasy-city profile` has a CI step that diffs its output against the committed Underhill profile, and the `integration` job builds the TypeScript CLI, creates the Underhill profile, generates the settlement with Python and checks name, district names and worship count (`scripts/check_profile_integration.py`).

## Phase 6, step 1: the rest of the profile

Python used the counts of temples, taverns and inns and the river and water flags, and ignored
the rest. It now keeps `features` and `buildings` in `Settlement.map` (absent from the JSON
without a profile) and fits more fields under the same rule: the map wins over the dice, after
the rolls and with no new dice. A constrained field keeps its roll when it fits; otherwise it
takes the entry at the same position among the entries that fit (`map_rules.constrained_entry`),
so every field the rules do not touch stays as it was. The profile contract does not change.

| Map says | Rule | Where |
|---|---|---|
| no walls | no `Gates` landmark (city, capital); no `Walls` or `Gates` military feature (fortification) | `details` |
| walls | a fortification lists `Walls` | `details` |
| no market | no `Market Hall` landmark; a rolled `Market Square` district becomes another type; no rumour variant, faction goal or method, relation reason or notable place that speaks of a market | `details`, `districts`, texts |
| no guardhouse | the law is not one of the strongest entries of its type | `law_enforcement` |
| guardhouses | the law is not `None` (trading post, village) | `law_enforcement` |
| no noble estate | no noble government (monarchy, hereditary ruler, lord, council of houses, castellan), no noble family, no `noble` / `court` / `household` faction, no `Castle/Fortress` or `Grand Palace` landmark, no `Royal Palace` | `leadership`, `society`, `details` |
| noble estates | a noble family is possible for a councillor, officer or informal leader (5% + 1% per estate, at most 30%, own stream) | `society` |
| no workshop, no merchant house | no `guild`, no `merchants` faction | `society` |
| administrative buildings | a capital lists at most that many government buildings | `details` |

Decisions: a text that says "market", "gates" or the walls of a city is left out of the choice
when the map has none (`map_rules.CLAIMS`, a pattern on the English source of each catalogue,
checked by a test against every hook, goal, reason and notable place); noble standing needs an
estate on the map, so the governments that are noble by definition are excluded without one; the
profile's district types are the map's own words and are told as they are; the paragraph that
tells the map takes the size of each count from the inhabitants of the districts (a thousand
without districts). Not done here: buildings per district (step 2 of the phase, a contract
change) and the one-command pipeline (step 3).

## Decisions

- **Districts are stored for every settlement type**, in a top-level `Settlement.districts` (not inside the details of one type). A district keeps `name`, `population` (Small / Medium / Large) and `character` (Rich / Moderate / Poor) and gains optional `id`, `type` and `inhabitants`, which are `null` when the district was rolled. Map names are proper names: they are never translated.
- **Same dice, then the map.** The generators roll as always and the profile overrides afterwards (`profile_rules.apply_profile`); with a profile an automatic name still draws its number, so the other fields equal those of the same type and seed without a profile.
- **Lore is always written in full in English and Spanish**, from the same dice rolls, after the map has been applied; with no worship, services or shops the lists read "none" / "ninguno" and the fortification text omits the sentence.
- **District lore.** Every settlement with districts tells them in `lore.en` and `lore.es`: one paragraph of one or two connected sentences per district, in order, naming it and telling only what is stored (type, wealth, size or exact inhabitants). A city's paragraphs replace its old list; the other types place the section before their community / governance / military-infrastructure section. The wording rotates by counting, never by dice, so the RNG and every other field stay the same. Nobody lives in a district with 0 inhabitants, and repeated names read as "another district called X". A settlement without districts shows no section.
