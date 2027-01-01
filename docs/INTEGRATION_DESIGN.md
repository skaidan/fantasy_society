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
    {
      "id": "district_0", "name": "Old Town", "type": "merchant", "wealth": "wealthy", "population": 640,
      "buildings": { "temple": 1, "tavern": 3, "market": 2, "common_house": 310 }
    }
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
| `districts[].buildings` | Count per `BuildingType` of the buildings that lie inside the district (optional; see below) |
| `districts[].type`, `wealth` | `services/districtCharacter.ts`. `getDistricts()` still returns the fixed `mixed` / `moderate`; the profile derives both (see below) |

**District type and wealth.** The classifier gives every district nearly the same
building mix, so the mix alone says little; watabou's district names carry more.
In order:

1. Name keywords, whole word, any case: slums → residential/poor; castle, palace, court → noble/wealthy; fortress, military, citadel, barracks → administrative/moderate; dock, harbour, harbor, wharf → merchant/moderate; fair, market, bazaar → merchant/moderate; forge, smithy, foundry → craftsman/moderate; temple, abbey, cathedral → temple/moderate. Simple plurals match too (castles, wharves, foundries). A name ending in road, street, lane, way or row ("Castle Road") is a street, so the name rule is skipped. First row that matches wins.
2. Building mix: for districts with at least 20 buildings, a noble, merchant, craftsman or temple share at least 1.5 times the city share and at least 3 points above it (noble → wealthy, the others moderate). Largest excess wins.
3. Otherwise `mixed`.

Wealth: a name or a mix that says `wealthy` or `poor` (castle, palace, court, slums; noble estates) decides. Every other district gets its wealth from the map, always relative to the same city (`services/districtWealth.ts`): a score from the median footprint of its houses against the city's (bigger, richer), its building density (crowded, poorer), its distance to the city centre (the plazas, else the middle of the buildings; closer, richer), being inside or outside the walls, and its share of noble estates, merchant houses and temples against the city's. The score is split at fixed thresholds: wealthy from 1.1, poor up to -0.75, else moderate. `wealth` is never `mixed` in a profile. In the three samples this gives about a quarter wealthy, a third to a half moderate and a fifth to a third poor.

**Population.** `population` is the requested total, not a measured one. Some of
it is unhoused (buildings have limited capacity) and a few dozen buildings at the
edge of a map lie in no district, so the districts' populations can add up to
less (Underhill: 4,965 of 5,000). A district with no buildings has population 0
(Greenway Wharf's "Castle"). District names can repeat (Underhill has two "North
Docks"); keep both, the `id` tells them apart.

**Buildings per district.** `districts[].buildings` has the same keys and rules as the
top-level `buildings` (only the types the district has, integers of at least 1) and is
omitted for a district with no buildings. It is optional: profiles written before it still
validate and mean "the map does not say" (Python then places nothing). `profileVersion`
stays 1, because nothing was removed or changed in meaning. The per-type sum over the
districts can be lower than the top-level total: the same few buildings at the edge of the
map that lie in no district (see Population) count in the city and in no district, and
they are never assigned to one.

**Source (optional).** `source: { "url", "generator", "version" }` says which watabou URL the
map came from: `url` is the city-generator URL without the `export` parameter, `generator` is
`mfcg` and `version` is the generator version of the export. It is written by
`fantasy-city profile --url` (and by the web page when a URL is given with the map file) and
left out for a map read from a file, so those profiles do not change. `profileVersion` stays 1
(the field is new and optional). The URL must be `https://watabou.github.io/city-generator/`
with a query and no fragment, space, angle bracket or quote; Python and the schema give the same
verdict. Python keeps it in `Settlement.map.source` (JSON `map.source`, only when present) and the
full report, Markdown and HTML print one line in the MAP section ("Source: <url>" / "Fuente:
<url>"; in HTML a link with `rel="noopener noreferrer"`). The same URL gives the same map for the
same generator `version`.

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
| `districts[].buildings`, `notable_places[].district`, `place_districts` | Where the shops, services and worship places stand, from the counts of each district (see Phase 6, step 2); absent from the JSON when the profile has no per-district counts |
| `districts[].publicBuildings` (profile), `notable_places[].building` and `plan` | The public buildings of each district (index, type, plan URL) and the building each notable place gets from them (phase 12, step 6); absent when the profile has no list; households get none yet |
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

# or in one command line: --profile - reads the profile from standard input
npx fantasy-city profile underhill.json --name Underhill --population 5000 --seed 12345 | fantasy-lore generate --profile - --format full
```

`fantasy-city profile` (installed as the `fantasy-city` bin, `dist/cli.js`) prints the
profile to stdout, or writes it with `--output FILE`. Exit codes: 0 ok, 1 error
(file, JSON, city), 2 usage error (including invalid name, population or seed).
`fantasy-lore generate --profile FILE` accepts `--type`, `--name`, `--seed`, `--format`, `--lang` and `--output` (explicit arguments beat the profile) and rejects `--count` above 1. `--profile -` reads the profile from standard input as UTF-8 (a BOM is dropped), so the two tools chain in one pipe; the result is identical to reading the same profile from a file. An invalid profile exits with 1 and names the field.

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
takes the entry at the same position among the entries that fit (`maps.rules.constrained_entry`),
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
when the map has none (`maps.rules.CLAIMS`, a pattern on the English source of each catalogue,
checked by a test against every hook, goal, reason and notable place); noble standing needs an
estate on the map, so the governments that are noble by definition are excluded without one; the
profile's district types are the map's own words and are told as they are; the paragraph that
tells the map takes the size of each count from the inhabitants of the districts (a thousand
without districts). Not done here: the one-command pipeline (step 3).

## Phase 6, step 2: shops, services and temples in their district

The contract gains `districts[].buildings` (see above). With it, every shop, service and
worship place that needs a building is given a district of the map. It runs after the notable
places are chosen and before the people are built, with its own stream
(`derived_rng(seed, "map-places")`), so no other field moves. Without a profile, or with a
profile that has no per-district counts, nothing is placed and the JSON is as before.

Every kind of place has a rule (`maps/places.py`, found by the family of the entry and, for a few
entries, by the label). The choice is weighted by the number of matching buildings in each
district; when no district has any, by district type (twice as likely when its wealth suits).
Labels are compared, never descriptions.

| Kind of place | Building types (weight: how many) | Else district type (wealth) |
|---|---|---|
| temple, cathedral, chapel | `temple` | temple |
| shrine, altar, cult or sacred site | `temple` | temple, residential, mixed |
| sacred grove | - | residential, mixed, craftsman (poor, moderate) |
| tavern | `tavern` | mixed, residential, merchant (poor, moderate) |
| inn, lodging, grand inns | `inn` | merchant, mixed |
| stables | `inn`, `warehouse` | merchant, mixed, industrial |
| baker, butcher | `market` | residential, mixed, craftsman |
| miller | `mill` | industrial, craftsman |
| smiths and armorers | `forge`, `craftsman_workshop` | craftsman, industrial |
| other crafts | `craftsman_workshop` | craftsman, industrial, mixed |
| mages, alchemists, artificers | - | merchant, noble, administrative, mixed (wealthy) |
| banks, moneylenders | `merchant_house` | merchant, noble (wealthy) |
| healers, herbalists | - | residential, mixed, temple (poor, moderate) |
| library, scribe | `administrative` | administrative, merchant, noble, temple |
| caravan master, guides | `merchant_house`, `warehouse` | merchant, mixed |
| guard hire, hired blades | `guardhouse` | administrative, mixed |
| information broker, thieves den | - | mixed, residential, industrial (poor) |
| quartermaster | `warehouse`, `guardhouse` | administrative, mixed, industrial |

A district where nobody lives gets only a temple or a shrine. An entry that is an area or
people (`Temple District`, `Holy Orders`, `Monastic Communities`, `Scholars`, `Information
Network`) is never placed. A kind that the map has only outside every district (the building
exists in the total but in no district) is left without a district: the list and the lore
stay as they were.

Where it is stored: `District.buildings`, `NotablePlace.district` (index into `districts`) and
`Settlement.place_districts` (`{"shops" | "services" | "worship": {entry: index}}`); each
appears in the JSON only when set, and a notable place and its entry in the lists agree.
People follow: a keeper whose place story needs the household (`together`, `children`) lives in
the district of the place when it has room (otherwise the place moves to where the family lives,
if a place of its kind may stand there, or is left without a district); every other home stays
as step 1 chose it. The lore tells where each notable place stands twice and in different words:
the district paragraph adds a sentence for the places in it, and the paragraph of the place says
its district. The full report lists the district beside each shop, service and place. The
rumours do not name districts: they never contradict where a place stands because they never
say it.

## Phase 9, step 4: the world around a burg

`fantasy-city world` writes two more optional things in the profile (`profileVersion` stays 1):
`world`, what the Azgaar world says about the burg (state, form of government, province, culture,
religion, biome, height, port, coast, river, island, capital of its state, neighbouring states and
their relation), and `mapless: true` for a burg with no watabou map. Both are in the schema and
validated the same way on both sides; `fantasy-city profile` and `--url` write neither. Python
applies them after the map: the group decides the type, the form of the state the government, the
land the location, and the lore gains a paragraph, a `WORLD` section, the faith in the places of
worship and rumours about the neighbours. The tables are in [AZGAAR_MAPPINGS.md](AZGAAR_MAPPINGS.md).

## Decisions

- **Districts are stored for every settlement type**, in a top-level `Settlement.districts` (not inside the details of one type). A district keeps `name`, `population` (Small / Medium / Large) and `character` (Rich / Moderate / Poor) and gains optional `id`, `type` and `inhabitants`, which are `null` when the district was rolled. Map names are proper names: they are never translated.
- **Same dice, then the map.** The generators roll as always and the profile overrides afterwards (`profile_rules.apply_profile`); with a profile an automatic name still draws its number, so the other fields equal those of the same type and seed without a profile.
- **Lore is always written in full in English and Spanish**, from the same dice rolls, after the map has been applied; with no worship, services or shops the lists read "none" / "ninguno" and the fortification text omits the sentence.
- **District lore.** Every settlement with districts tells them in `lore.en` and `lore.es`: one paragraph of one or two connected sentences per district, in order, naming it and telling only what is stored (type, wealth, size or exact inhabitants). A city's paragraphs replace its old list; the other types place the section before their community / governance / military-infrastructure section. The wording rotates by counting, never by dice, so the RNG and every other field stay the same. Nobody lives in a district with 0 inhabitants, and repeated names read as "another district called X". A settlement without districts shows no section.
