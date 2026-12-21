# From an Azgaar world to our lore: the mapping tables

Phase 9, step 4. The tables below are the ones the user approved on 2026-12-16. They say how the
world around a burg (read from an [Azgaar](https://azgaar.github.io/Fantasy-Map-Generator/)
export by `fantasy-city world`, see [typescript-cities.md](typescript-cities.md)) decides fields
of the settlement that the generators otherwise roll.

The rule is the one of the map: **the world wins over the dice**. The generators roll everything
first, exactly as they do without a world, and `world_rules.apply_world` then overrides only the
fields a table below names. A field the world says nothing about (a Minimal export has no biome,
no height) keeps its roll. A profile without a `world` block gives the same output as before, byte
for byte. The tables are data (`python/fantasy_lore/world_tables.py`), and `tests/test_world.py`
has a test for each row.

## The `world` block of the profile

Optional, `profileVersion` stays 1. `fantasy-city world --profiles` writes it for every burg;
`fantasy-city profile` and `--url` do not. The contract is
[`city-profile.schema.json`](../data/city_profiles/city-profile.schema.json); the Python validation
(`world_info.py`) gives the same verdict, which `tests/test_world.py` checks case by case.

| Field | Meaning | Absent when |
|---|---|---|
| `generator`, `version` | `azgaar` and the version that wrote the export | never |
| `group` | the burg group (`capital`, `city`, `town`, `village`, `hamlet`, `fort`, `trading_post`, `caravanserai`, `monastery`, or one the user made) | the burg has none |
| `state` | `name`, `fullName`, `form` (Monarchy, Republic, Union, Theocracy, Anarchy), `formName` (Kingdom, Empire...) | neutral lands (state 0) |
| `province` | `name`, `fullName` | no province, or the file has no cells |
| `culture` | `name` | the default culture (0) |
| `religion` | `name`, `type`, `form`, `deity` | the file has no cells |
| `biome` | Azgaar's name of the biome | the file has no cells |
| `height` | the cell's height, 0 to 100 (land from 20) | the file has no geometry (a `.map`, a Minimal JSON) |
| `port`, `capitalOfState` | flags of the burg | never |
| `coast` | the cell touches water | the file has no geometry |
| `river` | the cell has a river | the file has no cells |
| `island` | the cell is on an island, an isle or a lake island (not the continent) | the file has no map features (a `.map`, a Minimal JSON) |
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
(`society_roles.LEADERSHIP`). Trading posts under Anarchy take their existing entry,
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

## The world in the report

- A **paragraph** at the start of the lore, before the map paragraph: the state (and whether the
  burg is its capital), the province, the surrounding country, the culture, the faith, and the
  state's relations with its neighbours. A part the world does not carry is left out.
- A **WORLD / MUNDO** section in the full report (text, Markdown and HTML), after MAP: group,
  state, form of government, province, culture, religion and deity, biome, height, neighbours.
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

## Coherence

`--coherent` keeps working. The fields the world fixed (`Settlement.world_set`: location,
leadership, specialty) are never moved by a coherence rule: the rule is skipped and is not held
against the world (`coherence.violations`). The rest is checked as before.

## Limits

- The tables were written against Azgaar 1.162.0. Another version still reads, with a warning,
  and a biome or a form this table does not know keeps the dice.
- Burg `type` (Naval, Nomadic...), `cells.routes` and the economy fields are not used yet.
- Name meanings built from roots (`~Name`) are not carried. Heraldic terms with no Spanish word
  (a few obscure crosses and helmets) leave the arms out of the Spanish text.
