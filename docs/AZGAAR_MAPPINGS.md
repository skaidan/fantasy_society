# From an Azgaar world to our lore: the mapping tables

Phase 9, step 4. The tables below are the ones the user approved on 2026-12-16. They say how the
world around a burg (read from an [Azgaar](https://azgaar.github.io/Fantasy-Map-Generator/)
export by `fantasy-city world`, see [typescript-cities.md](typescript-cities.md)) decides fields
of the settlement that the generators otherwise roll.

The rule is the one of the map: **the world wins over the dice**. The generators roll everything
first, exactly as they do without a world, and `world.rules.apply_world` then overrides only the
fields a table below names. A field the world says nothing about (a Minimal export has no biome,
no height) keeps its roll. A profile without a `world` block gives the same output as before, byte
for byte. The tables are data (`python/fantasy_lore/world/tables.py`), and `tests/test_world.py`
has a test for each row.

## The `world` block of the profile

Optional, `profileVersion` stays 1. `fantasy-city world --profiles` writes it for every burg;
`fantasy-city profile` and `--url` do not. The contract is
[`city-profile.schema.json`](../data/city_profiles/city-profile.schema.json); the Python validation
(`world/info.py`) gives the same verdict, which `tests/test_world.py` checks case by case.

| Field | Meaning | Absent when |
|---|---|---|
| `generator`, `version` | `azgaar` and the version that wrote the export | never |
| `group` | the burg group (`capital`, `city`, `town`, `village`, `hamlet`, `fort`, `trading_post`, `caravanserai`, `monastery`, or one the user made) | the burg has none |
| `state` | `name`, `fullName`, `form` (Monarchy, Republic, Union, Theocracy, Anarchy), `formName` (Kingdom, Empire...) | neutral lands (state 0) |
| `province` | `name`, `fullName`, `formName` (County, Duchy...), `seat` (the id of its head burg) | no province, or the file has no cells |
| `culture` | `name` | the default culture (0) |
| `religion` | `name`, `type`, `form`, `deity` | the file has no cells |
| `biome` | Azgaar's name of the biome | the file has no cells |
| `height` | the cell's height, 0 to 100 (land from 20) | a Minimal JSON, or a `.map` with no grid points |
| `port`, `capitalOfState` | flags of the burg | never |
| `currency` | the name of the map's money (`moneyUnit`; in a `.map`, `options.map.units.money.unit`); one unit is a gold coin of a troy ounce | the file does not carry it |
| `people` | the burg's people (population points times the map's rate and urbanization) | the burg has none |
| `features` | the buildings the burg has: `walls`, `citadel`, `plaza` (a market centre), `temple`, `shanty` | the burg has none |
| `temperature` | mean yearly temperature of the cell, rounded, in Celsius | a Minimal JSON, or a `.map` with no grid points |
| `precipitation` | yearly precipitation of the cell (`grid.cells.prec`, hundreds of millimetres), 0 to 255 | a Minimal JSON, or a `.map` with no grid points |
| `economy` | `product` and `treasury` of the burg and `salesTax` of its state (Azgaar 1.163 and the later economy), only those the file has | the file has none |
| `culture.type` | Azgaar's culture type (Generic, Naval, Nomadic, Highland, Lake, River, Hunting) | the culture has none |
| `coast` | the cell touches water | a Minimal JSON, or a `.map` without grid points or coast distances |
| `river` | the cell has a river | the file has no cells |
| `island` | the cell is on an island, an isle or a lake island (not the continent) | a Minimal JSON, or the features of the map give no subtype |
| `goods`, `market`, `trade` | the burg's economy: see "The economy of Azgaar 1.163" below | the file has no goods, markets or deals |
| `id` | the burg's id in the map (so a profile can be found by the `nearby` of another) | never (written by `fantasy-city world`) |
| `nearby` | up to 5 nearest burgs: see "The nearest burgs" below | the world has one burg |
| `sheet` | the burg's own sheet: see "The burg's own sheet" below | the burg has nothing to say |
| `neighbours` | up to 12 `{name, relation}`: the neighbouring states and what the burg's state is to each (`Ally`, `Friendly`, `Neutral`, `Suspicion`, `Enemy`, `Unknown`, `Rival`, `Vassal`, `Suzerain`) | the burg has no state |

Every text is the user's own and untrusted: at most 120 characters, no control characters (the
TypeScript side cleans them, both validations refuse them). The renderers escape every name
(HTML and Markdown) and never translate one.

`mapless: true`, a new optional top-level field, marks a profile for which no city map was read.
`worldProfiles` sets it for every burg that got no watabou map. A fetched profile has the map's own
districts and counts and does not have it.

## 1. Burg group to settlement type

| Group | Type |
|---|---|
| capital | CAPITAL |
| city | CITY |
| town | VILLA |
| village, hamlet | VILLAGE |
| fort | FORTIFICATION |
| trading_post, caravanserai | TRADING_POST |
| monastery | VILLA, with the focus Religious |
| any other (a group the user made) | by population, as before (`type_for_population`) |

The group is read without case, spaces or hyphens (`Trading Post` is `trading_post`). An explicit
`--type` still beats the profile's. Before this table a profile never gave a fortification or a
trading post.

## 2. Form of the state to government

Only cities and capitals take the government of their state. Villas, villages and fortifications
keep their own leadership dice, except under Anarchy. Neutral lands (no state) and a form Azgaar
does not have keep the dice.

| Form | City | Capital |
|---|---|---|
| Monarchy | Monarchy | Empire if `formName` is Empire; otherwise Absolute Monarchy or Constitutional Monarchy, rolled on a stream of its own (`derived_rng(seed, "world-government")`), so nothing else moves |
| Republic | Republic (Oligarchy if `formName` is Oligarchy or Trade Company) | Representative Democracy (Council of Houses if `formName` is Oligarchy or Trade Company) |
| Union | Mixed | Council of Houses |
| Theocracy | Theocracy | Theocracy |
| Anarchy | Cooperative | Cooperative |

Anarchy acts as a **cooperative**: "Cooperative" ("Cooperativa") is an entry of no dice table, so
no seed without a world changes. It is the government of cities and capitals and the leadership
of villas and villages under Anarchy, ruled by a council of stewards of the cooperative
(`society.roles.LEADERSHIP`). Trading posts under Anarchy take their existing entry,
"Anarcho-syndicalist commune".

## 3. Location, by priority

1. **Water**: a port, or the cell touches water: Coast.
2. **River**: River.
3. **Height** 60 or more: Mountains.
4. Then the **biome**:

| Biome | Terrain | In a city |
|---|---|---|
| Hot desert, Cold desert | Desert | Plains |
| Savanna, Grassland | Plains | Plains |
| Tropical seasonal forest, Temperate deciduous forest, Tropical rainforest, Temperate rainforest, Taiga | Forest | Forest |
| Tundra, Glacier | Tundra | Plains |
| Wetland | Swamp | Valley |
| Marine | none (the rolled location stays) | |

(The approved text said "the five forests and Taiga"; Azgaar 1.162.0 has four forest biomes and
Taiga, and all five give Forest.)

A capital and a fortification have their own lists of locations:

| Capital | | Fortification | |
|---|---|---|---|
| water | Coastal Harbor | water | Coastal Defense |
| river | River Crossing | river | River Crossing |
| island | Island | desert biome | Desert Stronghold |
| height 60 or more | Mountain Pass | forest biome | Forest Outpost |
| plains biome | Great Plains | height 60 or more | Mountain Pass |
| otherwise | Central Valley | island | Island Fortress |
| | | otherwise | Plains Fort |

A world that says nothing about the land (a Minimal export with a burg that is not a port) keeps
the rolled location. When the profile also has a map, the world is applied after the map rules.

**Village production**, from the land: water gives Fishing; height 60 or more with Mountains as
the location gives Mining; then the biome: forest or Taiga Forestry, Grassland Agriculture,
Savanna Livestock. A biome with none (a desert, tundra, wetland) keeps the rolled production.
Mining is taken only when the location is Mountains, so the production always fits the coherence
rules (a river village on a high cell keeps River and its rolled production or the biome's).

## 4. Religion

The faith name and its deity are text:

- the lore paragraph ("the faith here is Lal'raz Faith, which honours Kassesh, The White
  Transcendent");
- every notable place of worship adds "Its keepers follow Lal'raz Faith, which honours ..." to its
  story;
- the religious order (the faction of kind `temple`) is "a religious order of Lal'raz Faith".

The kind of place of worship (Temple, Shrine, Altar...) stays dice.

## 5. Culture

The culture name goes into the lore paragraph ("Its people are of the Aj'Snaga culture"). The
names of people and families stay ours: they come from our own tables, not from Azgaar's name
bases.

## 6. Diplomacy to rumours

Azgaar writes, in the diplomacy of a state, what that state is to the other one ("Vassal" means it
is a vassal of it). The hooks name one neighbour with that relation and are available only when
the profile has one:

| Relation | Hook |
|---|---|
| Ally, Friendly | `world_friendship` |
| Suspicion, Rival | `world_tension` |
| Enemy | `world_conflict` |
| Vassal (the burg's state owes tribute) | `world_tribute_owed` |
| Suzerain (the neighbour owes it tribute) | `world_tribute_due` |
| Neutral, Unknown | none |

Each has two variants, in both languages, and draws on the usual hook stream, so a settlement
without a world never gets one. The WORLD section of the report and the lore paragraph also list
the neighbours (the lore leaves out neutral and unknown ones).

## The burg's own sheet (`world.sheet`)

Optional, inside `world`; `profileVersion` stays 1. A profile without it produces exactly the same
text as before. The schema, the Python validation and the TypeScript type give the same verdict
(`tests/test_world_sheet.py` checks about 55 broken sheets and the edge cases against all of them).

| Part | What it carries | Rules |
|---|---|---|
| `arms` | `field` (the tincture, or a pattern such as `chequy-or-purpure-small`), `division {kind, tincture, line}`, up to 3 `ordinaries {kind, tincture, line}`, up to 6 `charges {charge, tincture, count}` | terms are identifiers (letters, digits, `_`, `-`, 80 at most); a burg with no readable field has no arms; the count is the length of the charge's placement, 1 to 16 |
| `meaning` | `pattern` and `tokens` | only the patterns made of plain words: `modifier-generic` (2 words), `compound` (3), `feature` (1). A name built from roots (`~Lozzho`) is not carried |
| `notes` | up to 5 `{about, text}`, `about` being `burg`, `province`, `state`, `culture` or `religion` | plain text of at most 1,500 characters; line breaks allowed, no other control character |
| `markers` | up to 3 named markers on the burg's own cell: `{name, type, note}` | the note is at most 400 characters |
| `events` | up to 5 `{year, name}` of the Chronicle, oldest first | only events that name the burg by its id or its cell |

### Notes: from HTML to text

Azgaar stores a note as HTML. The TypeScript side (`htmlText.ts`) turns it into plain text and never
evaluates it: tags are dropped, the content of `script` and `style` and comments too (an unclosed
one drops the rest), entities are decoded once, paragraphs, list items and `br` give line breaks,
control, bidi and zero-width characters are removed, white space is collapsed and the text is cut
at a word end with an ellipsis. The Python side validates again and does not trust the input.
A note on a state, culture or religion is used only when it is a real one (id above 0). The old
flat notes of a `.map` (record 4, `burg5`, `state3`, `marker12`) are read too, and the entity's own
`note` wins over them.

### Events

Azgaar's Chronicle (`pack.events`) has no common key to a burg. Only battles carry a `cell`; wars,
alliances and vassalages name states only. A battle is linked to a burg when its cell is the
burg's cell. An event with no reliable link is left out rather than guessed. (The live world of 637
burgs has no battles, so it gives no events.)

### In the lore

- **Arms** are a sentence in the lore ("Its coat of arms is blazoned azure, a drakkar or." / "Su
  escudo se blasona de azur, un drakkar de oro.") and a row in WORLD / MUNDO, in simple heraldic
  English and Spanish. A charge, ordinary, division or tincture with no translation is left out,
  never shown raw. When what remains would be only the plain field, the arms are not said, so
  that they do not say less than they are.
- **Meaning** is said only in the language that can say it well (a word with no Spanish gives the
  English sentence only): `The name Lal'raz means "red meadow".` / `El nombre Lal'raz significa
  "prado rojo".`
- **Markers** and **events** are public: the markers' names in one sentence and a row, the events
  one dated entry each. A marker's note is not.
- **Notes** are for the game master only. They sit under the heading "From the notes of the world"
  / "De las notas del mundo" in the master block of the report (text, Markdown, HTML and the lore
  of the JSON), as the world's author wrote them, never translated and never used to build another
  sentence. They are left out of the players' copy in every format, in the JSON too (`notes` and
  each marker's `note` are removed). All of it is escaped like any other foreign text.
- The sheet adds text. It does not set a field, and it draws no dice on any existing stream.

### What each format can give

| | Full JSON | Minimal JSON | `.map` |
|---|---|---|---|
| arms, meaning | yes | yes | yes |
| notes of burg, state, province, culture, religion | yes | yes | yes (entity notes, and the flat record 4) |
| markers (`pack.markers`) | yes | yes | yes (record 35) |
| events (`pack.events`) | yes | yes | yes (record 56) |

## The calendar and the history (`world.calendar`, `world.history`)

Optional, inside `world`. Read from the Chronicle of the map (`pack.events`, record 56 of a `.map`)
and its calendar (`options.map.lore.calendar`), in the shape Azgaar 1.163 writes them.

`calendar` is `{year, era, eraShort}`: the current year and the era. `history` is at most 12
events that touch the burg, by year, the newest last, each `{type, name, year, end, role, states,
allies, tags}`:

| Event of Azgaar | Its fields | When it touches the burg | `role` and `states` |
|---|---|---|---|
| `war` (a campaign too) | `attackers`, `defenders`, `start`, `end` | the burg's state is on a side | `attacker` or `defender`; `states` the other side, `allies` its own |
| `battle` | `cell`, `x`, `y`, `attackers`, `defenders`, `parent` | near: on the burg's cell, or no farther than the farthest burg of `nearby` | the side of the burg's state, if it fought; else both sides in `states` |
| `vassalage` | `suzerain`, `vassal` | the burg's state is one of them | `suzerain` or `vassal`; `states` the other |
| `alliance` | `states` | the burg's state is in it | `ally`; `states` the others |
| `custom` (acts: tags `independence`, `cession`, `capital`, `annexation`; or the user's own) | `states` | the burg's state is named, or the event has the burg's cell | `first` when it is the first of `states`, else `other` |

A war, alliance or vassalage with no `end` is still going on. An end before the start is ignored.
A state that the map no longer has is left out of the names; an event with no name is left out, and
one that starts after the current year too. When more than 12 touch the burg, those still going on
stay, then the newest. A province or a burg is named by no event other than by `cell`.

## The chronicle of a state (`world.chronicle`)

Optional. `{founded, events}` for the state of the burg, in one profile per state only: the
capital's, else that of the first burg of the state. A run over a folder of profiles reads it for
the [state pages](HISTORY.md#the-pages-of-the-states). The state's name and form are `world.state`
and its capital is the burg with `capitalOfState`.

- `events`: every event of the Chronicle that names the state, at any year up to the current one,
  by year, each as in `history` plus two fields. At most 200; when there are more, the battles go
  first and then the oldest. An event that only happened near a burg, without naming the state, is
  not here.
- `near`: at most 3 ids of burgs of the state the event happened by (its cell, or for a battle the
  reach of `history`).
- `result` (`won` or `lost`, for the state): a battle's `winner`; for a war that ended, the side
  that won more of its battles (`parent`), else a vassalage between the two sides begun in the year
  it ended or the next. Absent when the file says neither.
- `founded`: the year of the `independence` act whose first state is this one. Azgaar keeps no
  other founding year, so it is absent for the other states.

Names are cleaned as everywhere; notes are not read. Checked against Azgaar 1.165.0's
`model/story/events.ts` and `model/political/states-generator.ts`, which write the acts
`independence` (new state, old one), `cession` (giver, receiver), `capital` and `annexation`
(ruler, then the merged). Azgaar writes no act for a change of government or of ruling family: the
pages tell them only when the user tags an event `form` (or `government`, `reform`) or `dynasty`
(or `succession`).

## Travel (`world.travel`, `world.hubs`)

From `pack.routes` (`{i, group, feature, points: [[x, y, cell]]}`, `routes-generator.ts` of Azgaar
1.163), the distance unit and scale, each cell's biome and height, the port burgs and the `inns`
markers. `travel` is the at most 8 burgs nearest by route; `hubs` is only on a state capital (or a
big burg when there are few states). The graph, the legs and the rules are in
[TRAVEL.md](TRAVEL.md). Nothing is written without routes, unit or scale.

## The places around (`world.around`)

At most 10 markers of the map and battles of its Chronicle within a day's travel of the burg
(48 km, about 30 miles), nearest first (a tie goes by name). The reader measures in the map's
distance unit (`km`, `mi`, `lg`, `vr`, `nmi`, `nlg`) and says nothing without a unit and a scale it
knows.

| Field | From |
|---|---|
| `type` | the marker's type (`ruins`, `volcanoes`...; `party` is left out), or `battle` |
| `name` | the marker's or the battle's name; a place with no name is left out |
| `note` | the first sentence of the marker's note as text, at most 200 characters |
| `year`, `war` | of a battle: its year and the name of the war it is part of (`parent`) |
| `direction`, `distance`, `unit` | from the burg's point to the place's |
| `by` | `road`, `trail` or `sea` when a route passes through the place's cell |

A marker or battle on the burg's own cell is in the town: the sheet tells it. See
[AROUND.md](AROUND.md) for the section the lore writes.

## The nearest burgs (`world.nearby`)

`world.nearby` lists up to 5 burgs, nearest first: `{id, name, group?, state?, direction, distance?,
unit?, by?}`. The contract is the same in the schema, Python and TypeScript, and `profileVersion`
stays 1.

- **Direction** is one of 8 compass points (`N NE E SE S SW W NW`), in 45 degree steps from the
  burg to the other one. Azgaar's map y grows downwards, so north is the smaller y: the angle is
  `atan2(from.y - to.y, to.x - from.x)`. A test places burgs on each side of one.
- **Nearest** is by the straight line on the map, ties broken by the id.
- **Distance** is the straight line times the map's own scale (`settings.distanceScale`), rounded
  to 0.1, with the map's own `unit` (km, mi, ...). It is given only when the file carries both the
  unit and the scale; a distance without a unit is refused by the schema and by Python. It is not a
  travel time and none is made up.
- **`by`** (`road`, `trail`, `sea`) is given when the two burgs follow one another along one route
  (`pack.routes`) with no other burg between them. A road wins over a trail and a trail over the
  sea. A burg is on a route through its own cell; a sea route reaches a port through its haven.
  Nothing is said when no route links them.

### What each format can give

| | Full JSON | Minimal JSON | `.map` |
|---|---|---|---|
| burg x, y (direction, nearest) | yes | yes | yes |
| distance unit and scale | yes | yes | yes (options record) |
| roads and trails (`by`) | yes | yes | yes (record 37) |
| sea routes (`by: sea`) | yes (the havens are in the cells) | no (no cells, so no haven) | no (the havens are not read) |

Against the live world (637 burgs, 2 km per unit): 7 roads, 396 trails and 113 sea routes; 74 of the
sea routes link two or more burgs through the havens against 14 through the burg cells alone.

### Several burgs at once

`fantasy-city world <file> --profiles DIR --state ID|NAME` writes only the burgs of one state
(by id, name or full name, not case sensitive; with `--burg` it must be that burg's state). Their
`nearby` still names burgs of other states, so a run of one state and a run of the whole world read
the same profiles.

`fantasy-lore world DIR --output OUT [--format html|markdown|json] [--lang en|es] [--state NAME]
[--players] [--coherent] [--force]` reads a folder of such profiles and writes one page per burg
and an index. Every page links back to the index and to the nearest burgs that are in the run; the
index is grouped by state, then province, capital first and then by population, with a list of
contents by state. File names are the profile's own `<id>-<slug>`; a name from the map never
becomes a path. HTML is plain and static (no script). Progress goes to stderr; a profile that does
not validate is reported and skipped and the exit status is 1. A directory that is not empty is
refused without `--force`, and with it nothing is deleted.

### Ties with other towns

Only in a `fantasy-lore world` run. Each settlement is made exactly as it is alone (pass 1); then
neighbouring pairs, where either lists the other in `nearby`, get 1 or 2 ties (at most 4 per town)
between people and factions that exist in both towns:

- 17 kinds (cousins, an elder's kin, foster children, half-siblings, old comrades, a debt,
  letters, an apprentice, a betrothal, a childhood friend, a family split between the towns,
  shared councils, pilgrims, a shared watch, trade, a feud, smuggling), each with 3 wordings in
  English and Spanish, told from both sides with the right names and gender.
- Each pair has its own random stream (`derived_rng` over both seeds and ids), so one state and
  the whole world give the same ties for the same pair; the plan reads every profile of the
  folder, whatever the run selects. Exclusive ties (an apprentice, a betrothed) are decided by the
  person, so two towns never claim the same one.
- Rival, enemy, allied and bound states colour the tie ("Neither X nor Y would approve").
- A tie never contradicts what the society says of a person (age, family, factions); only public
  factions are named.
- Some ties have a secret, in the master's copy only ("For the game master" / "Para el máster").
  The players' copy has none in any format.
- The section is titled TIES WITH OTHER TOWNS / LAZOS CON OTRAS POBLACIONES in every format.

## The world in the report

- A **paragraph** at the start of the lore, before the map paragraph: the state (and whether the
  burg is its capital), the province, the surrounding country, the culture, the faith, and the
  state's relations with its neighbours. A part the world does not carry is left out.
- A **WORLD / MUNDO** section in the full report (text, Markdown and HTML), after MAP: group,
  state, form of government, province, culture, religion and deity, biome, height, neighbours,
  and the nearby places ("The nearest places are ...", each with its direction, distance and route).
  The players' copy has it too: nothing in it is a secret.

## A burg with no city map (`mapless`)

Every burg of a world gets a profile, also those without a watabou map. For those the districts
and the building counts are not facts:

- the MAP section says "City map: none: the buildings are not known" and lists only what the sheet
  says (walls, river, open water, a temple, a market centre);
- the lore says that no map of its streets and buildings exists;
- the rules that read an absence from the map (no tavern on the map means none, no market means no
  market text, no noble estate means no noble government) do not apply: the rolled places stand.
  The facts of the sheet still do: no walls means no gates.

## The economy of Azgaar 1.163

Read from Azgaar's source at version 1.163.2 (merge commit `3cd1a6b` of
github.com/Azgaar/Fantasy-Map-Generator, pull request 2098; there is no `v1.163.2` tag), compared
with the tag `v1.162.0`. Files: `src/services/io/save.ts`, `load.ts` and `export-json.ts`,
`src/types/economy.ts`, `src/model/economy/` (`deals.ts`, `trade.ts`, `production-generator.ts`,
`markets-generator.ts`), `src/model/graph/pack-generator.ts`.

### The records of a `.map`

57 records joined by CRLF (`prepareMapData` of `save.ts`). The only change from 1.162.0 is record
3: the biome table moved to `options.map.biomes`, and record 3 is now empty. Records 2 (map
coordinates), 4 (flat notes), 31 (name bases), 33 (rulers), 41 (goods) and 45 (custom icons) are
deprecated and empty in both.

| Record | Content |
|---|---|
| 0 | `version`, licence text, date, seed, width, height, map id, joined by `\|` |
| 1 | `options.map` as JSON: among others `lore`, `units`, `burgs.groups`, `goods` (the catalogue) and, from 1.163, `biomes` |
| 5 | the SVG |
| 6 | the grid: `spacing`, `cellsX`, `cellsY`, `boundary`, `points`, `features` |
| 7 to 11 | per grid cell: height, precipitation, feature, distance to the coast (1 is land next to water), temperature |
| 12, 13, 14, 15 | pack features, cultures, states, burgs (JSON) |
| 16 to 28 | per pack cell: biome, burg, confluence, culture, flux, population, river, (road, unused), suitability, state, religion, province, (unused) |
| 29, 30, 32 | religions, provinces, rivers |
| 34, 35, 36, 37 | fonts, markers, the routes of each cell, routes |
| 38, 39, 40 | zones, ice, the good deposit of each pack cell |
| 42 | markets (JSON) |
| 43 | deals (JSON) |
| 44 | the market of each pack cell (0 for none) |
| 46 to 53 | measurers, labels, style, relief, layers, graph override, journeys, legends |
| 54, 55 | prosperity and development per pack cell |
| 56 | Chronicle events |

A `.map` keeps no pack cell geometry: on load Azgaar rebuilds the cells from the grid
(`pack-generator.ts`). So there are no pack `h` or `t` records to read. The reader takes a burg's
height, temperature, precipitation and coast from the nearest land point of the grid around the burg (a burg's
cell is made from such a point), and `island` from the feature of the burg (`burg.feature`,
record 12, `subtype`). A river port whose grid cell is not next to water has `coast: false`.

### The data

- A good: `{i, name, tags, value, unit, carriage, ...}`.
- `burg.production`: `[[goodId, units], ...]`, what the burg made in the last economy run.
- A market (record 42): `{i, centerBurgId, color, name?, goods: {goodId: {stock, price}}, rural?, feePaid?}`.
- A deal (record 43): `[burg, market, good, kind, units, price, tax, tariff, carriage]`, a burg's
  trade with a market in one good and kind, summed over the run. The kinds (`DEAL_KINDS`) are 0 a
  sale of the burg to the market, 1 an input it bought, 2 goods it bought for its demand, 3 goods
  it kept of its own production, 4 an order of its state (the burg is the state's seat).

The deals do not join two burgs: each is between a burg and a market.

### What the profile carries

- `world.goods`: `[{name, tags, amount}]` from `burg.production`, at most 8, the largest first.
- `world.market`: `{center: {id, name}, isCenter, dear, cheap}`. The market of the burg's cell
  (record 44), else the market centred on the burg. A market is named by its centre burg. `dear`
  and `cheap` are up to 5 goods whose `price` there is furthest above and below the catalogue
  `value`.
- `world.trade`: `{exports: [{good, to, amount}], imports: [{good, from, amount}]}`, at most 6 of
  each, the largest first. `to` and `from` are a market, named by its centre burg (it can be the
  burg itself). Exports are the sales; imports are the inputs and the demand, added up by good and
  market. Goods kept at home and state orders are not trade and are left out.

`fantasy-lore` validates these fields and carries them on `ProfileWorld`; nothing is generated
from them yet and they are not in the lore's JSON.

### The JSON exports

Full and Minimal JSON hold `pack.goods`, `pack.markets` and `pack.deals` (and `pack.biomes` is
still the key of the biome table); the Full JSON also has `market` on each cell. The same fields
are read from them. A Minimal JSON has no cells, so only the centre burg of a market gets
`world.market`.

## Coherence

`--coherent` keeps working. The fields the world fixed (`Settlement.world_set`: location,
leadership, specialty) are never moved by a coherence rule: the rule is skipped and is not held
against the world (`coherence.violations`). The rest is checked as before.

## Limits

- The tables were written against Azgaar 1.162.0. Another version still reads, with a warning,
  and a biome or a form this table does not know keeps the dice.
- Burg `type` (Naval, Nomadic...) and the economy fields are not used yet. Routes are used only to say how two burgs are joined (`nearby.by`); nothing is said of travel time.
- Name meanings built from roots (`~Name`) are not carried. Heraldic terms with no Spanish word
  (a few obscure crosses and helmets) leave the arms out of the Spanish text.
