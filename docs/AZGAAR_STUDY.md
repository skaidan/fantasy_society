# Study: what Azgaar's Fantasy Map Generator gives us

Roadmap phase 9, second box. This is a study, not code: it records, field by field, what
[Azgaar's Fantasy Map Generator](https://azgaar.github.io/Fantasy-Map-Generator/) (FMG) holds for
each town (a *burg*), how to read it, how stable it is and what it can add to our lore. Nothing
here is built yet; section 11 proposes the next three roadmap items.

## How this was studied

- **Source read:** `https://github.com/Azgaar/Fantasy-Map-Generator`, depth-1 clone, commit
  `65c74ff` (tag `v1.162.0`, 2026-12-12), app version `1.162.0`
  (`src/services/versioning.ts:29 @ 65c74ff`). The clone was treated as untrusted data: it was only
  read, never built and never installed. Citations are `path:line @ 65c74ff`, paths relative to the
  Azgaar repository.
- **Live check:** the public app at the same version (`FMG.VERSION` was `1.162.0` in the page) was
  driven in headless Edge with a seed (`?seed=123456789&width=1536&height=722&options=default`).
  It produced 637 burgs (plus the placeholder at index 0), 12 states plus the neutral lands, 12 cultures plus "Wildlands", 22 religions plus "No religion" and 150 provinces. From the page
  we saved the `.map` text (`FMG.Services.Save.prepareMapData()`), the *Minimal* and *Full* JSON
  exports (`FMG.Services.ExportJson.exportToJson`), and the watabou link of every burg
  (`FMG.Burgs.getPreview`). The app exposes itself as `window.FMG`
  (`src/app/fmg.ts:263 @ 65c74ff`). These files are kept outside the repository.
- **Our side:** `typescript/src/watabou/url.ts` (`parseWatabouUrl`), `data/city_profiles/city-profile.schema.json`,
  `python/fantasy_lore/models.py`, `maps/rules.py`, `tables.py`.
- Where something is a guess it says **unverified**.

This is a different code base from the one most online descriptions of FMG talk about: it is a
TypeScript rewrite (`src/model`, `src/controllers`, `src/services/io`), with an economy, a
society layer (names with meanings, development, prosperity) and an in-app assistant. Older
sources (one `modules/*.js` file per generator, a `notes` array with ids such as `burg5`) do not
match it. See section 8.

## 1. The burg sheet

### 1.1 The record: `pack.burgs[i]`

`pack.burgs` is an array indexed by burg id. Index 0 is the number `0`, a placeholder, not a burg
(`burgs-generator.ts:94-96 @ 65c74ff`, and `"burgs": [0, {...}]` in the exports). The interface is at
`src/model/political/burgs-generator.ts:36-69 @ 65c74ff`. In the live world the burgs carried exactly
these keys (count of 637 burgs that had each): `cell x y i state culture feature capital tags name
meaning population type coa citadel walls shanty temple group pollTaxPaid treasury product
production` on all 637, `port` on 111, `plaza` on 22. Every other optional key was absent.

| Field | Type | Meaning | Where it comes from |
|---|---|---|---|
| `i` | number | Burg id; equals the array index. | `generate()`, `:91-168` |
| `cell` | number | Index of the pack cell the burg stands on. The way to reach everything geographic (section 2). | `generate()` |
| `x`, `y` | number | Position in map pixels (0..width, 0..height). Ports and river burgs are shifted off the cell centre toward the shore or bank (`getCloseToEdgePoint`, `shiftTowardsRiverBank`, `:233-400`). | |
| `state` | number | State id (index into `pack.states`). 0 = neutral lands. | capitals: own id; towns: `cells.state` |
| `culture` | number | Culture id (`pack.cultures`), taken from the cell. | |
| `name` | string | Proper name, generated from the culture's name base and the burg group (`Toponyms.nameBurgs`, `:613`). | |
| `meaning` | object | What the name says, kept apart from the name: `{pattern, tokens, origin}`, e.g. `{"pattern":"modifier-generic","tokens":["red","meadow"],"origin":"serpents"}`. Only in the newer name system (1.160+). | |
| `feature` | number | Id of the landmass or water feature (`pack.features`) the burg is on. | |
| `capital` | 0/1 | State capital. One per state. | `generateCapitals` |
| `port` | number | 0 = not a port; otherwise the id of the water feature the port trades on (a number, not a flag). | `assignPorts` `:233` |
| `population` | number | In **population points**, see 1.2. | `definePopulation` `:401` |
| `type` | string | The burg's *culture type* from `CULTURE_TYPES`: `Generic, Hunting, Highland, River, Lake, Naval, Nomadic` (`src/data/culture-types.ts:1`). It is geography, not rank; it "slightly affects emblem generation" (UI tip, `burg-editor.ts:~95`). | `getType` `:211` |
| `group` | string | Burg group, the rank/role: `capital, city, fort, monastery, caravanserai, trading_post, village, hamlet, town` in the defaults (`getDefaultGroups` `:458`). User-editable and can be extended, so a world may hold other names. Decides the icon, the label and which watabou generator the preview link uses. | `defineGroup` `:545` |
| `citadel`, `walls`, `plaza`, `shanty`, `temple` | 0/1 | Buildings (`BUILDINGS`, `:29`). `plaza` means a *market centre* (UI tip: "trade center"), set by the economy (`src/model/economy/markets-generator.ts:246,300`), not by the burg generator; the other four are rolled in `defineFeatures` `:428`. | |
| `coa` | object | Coat of arms, see section 4. | `defineEmblem` `:412` |
| `lock` | boolean | The user locked the burg; regeneration keeps it. Absent by default. | |
| `removed` | boolean | Soft delete. Always skip burgs with `removed`. Absent in the live world. | |
| `link` | string | A custom preview URL set by the user (`setLink`, `:1121`, must be http(s)). When set it replaces the generated watabou link (`getPreview`, `:785`). | |
| `MFCG` | string | A watabou city **seed** adopted from a map opened through watabou's "back to FMG" link (`url-params.ts:158`); used as the `seed=` of the burg's city link (`:632`). Older maps stored a number; migration turned that into `link` (`auto-update.ts:1086-1092`). | |
| `note` | string | The user's HTML legend (section 3). | |
| `tags` | string[] | Free tags (`Tags.format`), comma-separated in the UI. | |
| `label` | object | Label placement override. | |
| `production`, `product`, `treasury`, `pollTaxPaid`, `adjustments` | numbers/arrays | Economy results of the last run (units of each good made, gross product, cash, poll tax paid to the state, the user's income adjustments). New in the economy layer; **unverified** how stable they are. | |

Not in the burg itself but part of the sheet: province, religion, biome, height, temperature,
market, prosperity and development, all from the cell (section 2).

### 1.2 Population and units

`burg.population` is **not a head count**. People = `population * scale * urbanization.rate`,
where `scale` is the option `populationRate` (default **1000**) and `rate` is `urbanization`
(default **1**); `urbanDensity` (default **10**) is used only for the watabou `size`
(`options-model.ts:88`, `options-schema.ts:216-218`, `burgs-generator.ts:986-992 setPopulation`
does the inverse, `export-json.ts:112-127 getSettings` writes all three). All three are
user-editable, so **always read them from the export** (`settings.populationRate`,
`settings.urbanization`, `settings.urbanDensity`); do not hardcode 1000.

How it is rolled: `definePopulation` (`:401`): `cells.s[cell] / 5`, times 1.5 for a capital, times
the route connectivity of the cell, times a random factor, rounded to 3 decimals, minimum 0.01.
Live example: burg 1, `population: 3.903` is 3,903 people. Sorted people counts across the 637 live
burgs ran from about 150 to about 9,150 (deciles 148, 393, 595, 973, 1231, 1607, 2142, 2767, 3689,
5182, 9150). These are burg populations only; the rural population is per cell (`cells.pop`).

### 1.3 Features, how they are rolled (`defineFeatures`, `:428`)

`citadel` is certain for a capital, otherwise likelier with population (points > 50: 75%, > 15:
50%, else 10%). `walls`: capital or population > 30, else 75%/50%/10% by size. `shanty`: population
> 60, or likelier above 40. `temple`: population > 50, or likelier above 20/35, or 50% if the cell
has a religion and the state is a Theocracy. Our rules already treat these as facts of the map; see
section 10.

### 1.4 Where each is shown in the UI

- **Burg Editor** (`src/controllers/political/burgs/burg-editor.ts`): `updateBurgValues`, line 306.
  Shows province and state full name, name and meaning, group, type, culture, population (people),
  average temperature and its "like in" comparison, elevation, the seven feature flags (capital, port,
  citadel, walls, plaza, temple, shanty), development, prosperity, wealth, tags, the emblem, and a
  live preview of the watabou map (`updateBurgPreview`, `:650`). Buttons: open the burg map in a
  new tab (`openBurgLink`, `:681`), set a custom preview link (`setCustomPreview`, `:688`), edit the
  legend (`editBurgLegend`, `:748`), edit the emblem, lock, remove.
- **Burgs Overview** (`burgs-overview.ts`): a table and a CSV download (`downloadBurgsData`, `:843`).
  The CSV is a third way to read burgs; its columns (`CSV_COLUMNS`, `:49-85`) are `Id, Burg, Meaning,
  Province, Province Full Name, State, State Full Name, Culture, Religion, Group, Type, Population,
  Market, Product, Wealth, Prosperity, Balance, Adjustments, X, Y, Latitude, Longitude, Elevation,
  Temperature, Temperature likeness, Capital, Port, Citadel, Walls, Plaza, Temple, Shanty Town,
  Emblem, Preview link, Tags` plus economy figures. It already resolves the religion of the cell and the
  names of the state, province and culture, and writes the watabou **Preview link**. Note the
  Emblem column is the COA flattened with its JSON quotes removed and commas turned into
  semicolons (`:~880`), so it cannot be parsed back; the JSON is better.

## 2. Context reachable from a burg

All indexes are into `pack.*` arrays; `c = pack.cells[burg.cell]` (in the Full export the cells are
an array of objects with `i, v, c, p, g, h, area, f, t, haven, harbor, fl, r, conf, biome, s, pop,
culture, burg, routes, state, religion, province, good, market, development, prosperity`,
`export-json.ts:130-200`). **The Minimal export has no cells**, so the cell-based items marked
"cell" below need the Full export or the `.map` (section 5).

| What | How to get it | Notes |
|---|---|---|
| State | `pack.states[burg.state]` | `State`: `src/model/political/states-generator.ts:39-71`. Fields: `name`, `fullName` (e.g. "Shas'nek Theocracy"), `form` (government **type**: `Monarchy`, `Republic`, `Union`, `Theocracy`, `Anarchy`), `formName` (the title: `Kingdom`, `Empire`, `Duchy`, ..., lists at `:108`), `type` (a culture type like the burg's), `capital` (burg id), `culture`, `center` (cell), `neighbors` (state ids), `diplomacy`, `coa`, `military[]` (regiments), `provinces[]` (ids), `area`, `cells`, `urban`, `rural`, `burgs` (count), `economy` (taxes, budget, tariffs, treasury), `alert`, `expansionism`, `note`. |
| Neighbours | `state.neighbors` | Array of state ids. |
| Diplomacy | `state.diplomacy[j]` | Array indexed by state id; the value is that state's relation **to** state j: `Ally, Friendly, Neutral, Suspicion, Enemy, Unknown, Rival, Vassal, Suzerain`, or `"x"` for itself (`src/data/diplomacy.ts:14-62`; set in `generateDiplomacy`, `states-generator.ts:663`). The live state 1 had `["x","x","Suspicion","Neutral",...]`. |
| Capital of the state | `pack.burgs[state.capital]` | |
| Province | cell: `pack.provinces[c.province]` | 0 = none. `Province`: `provinces-generator.ts:22-44`: `name`, `formName` (Parish, ...), `fullName`, `state`, `center`, `burg` (the seat), `coa`, `note`. |
| Culture | `pack.cultures[burg.culture]` (cell also has `culture`) | `Culture`: `cultures-generator.ts:23-49`: `name`, `type` (culture type), `base` (id of the **name base**, e.g. `serpents`, `english`), `ancestry`, `shield` (shield shape for coats of arms), `development` (0-100), `origins`, `expansionism`, `code`, `color`, `note`. Culture 0 is "Wildlands". |
| Religion | cell: `pack.religions[c.religion]` | `Religion`: `religions-generator.ts:16-46`: `name`, `type` (`Folk, Organized, Cult, Heresy`), `form` (`Animism`, `Polytheism`, `Monotheism`, `Syncretism`, `Dark Cult`... lists at `:405-430`), `deity` (string or null; present on organized religions, null on folk ones), `culture`, `center`, `expansion` (`global, state, culture`), `origins`, `note`. Religion 0 is "No religion". The burg has **no religion field of its own**; it is the religion of its cell. |
| Biome | cell: `pack.biomes[c.biome]` | `Biome`: `biomes-generator.ts:7-18`: `name` (13 defaults, e.g. "Temperate deciduous forest", "Hot desert", "Tundra"), `habitability`, `development`, `cost`. |
| Height | cell: `c.h` | 0-100; land starts at 20 (`h < 20` is water, `burgs-generator.ts` `add`). Metres via `heightToMeters` and the exponent `settings.heightExponent` (`units.ts:36`). |
| Temperature | `grid.cells[c.g].temp` | Degrees **Celsius** (integer), whatever the display unit is. The display unit defaults to °F in an `en-US` browser (`options-model.ts:86`), so never read the unit as a hint of what is stored. The Full export has `grid.cells`; Minimal has none. |
| Precipitation | `grid.cells[c.g].prec` | 0..255 index (not millimetres; `precipitation-generator.ts:36-38`). |
| River | cell: `c.r` (river id, 0 = none) | `pack.rivers[...]` with `name`, `type`, `length`, `discharge`, `width`, `parent`, `basin`, `cells[]` (`river-generator.ts:22-42`). `c.fl` is the flux of the cell (`>= 100` is navigable, `MIN_NAVIGABLE_FLUX`, `:19`). |
| Coastline / water | cell `c.t === 1` (coast), `c.haven` (adjacent water cell), `c.harbor` (number of water neighbours; 1 = a safe harbour) | `burg.port` says if it is a port. |
| Landmass | `pack.features[burg.feature]` | `type` is `island`, `lake`, `ocean`..., with a `cells` count. |
| Routes | cell: `c.routes` = `{neighbourCellId: routeId}` | `pack.routes[routeId]`: `group` (`roads`, `trails`, `searoutes`), `points`, `name`, `length` (`routes-generator.ts:185`). `Routes.isCrossroad` (`:889`) is more than 3 connections or more than 2 roads; `getConnectivityRate` (`:1031`) weighs them. |
| Market | cell: `c.market` -> `pack.markets[...]` | `centerBurgId`; the burg with `plaza` is the centre. New (economy). |
| Development and prosperity | cell: `c.development`, `c.prosperity` | 0-100; new in 1.15x-1.16x (economy). **Unverified** which version added them. |
| Markers nearby | `pack.markers[]` with a `cell` | Points of interest with `type`, `name` and a generated `note`. |
| History | `pack.events` | The Chronicle: events with years. |

Index chains used to verify this on the live world: burg 1 -> `cell 2295` -> `biome 6` ("Temperate
deciduous forest"), `religion 13` ("Lal'raz Faith", Organized, Syncretism, deity "Kassesh, The White
Transcendent"), `culture 8` ("Aj'Snaga", base `serpents`, type Nomadic), `state 1` ("Shas'nek Theocracy"),
`province 1` ("Lal'raz Parish"), height 21, `grid.cells[4879]` temp 4, prec 7.

## 3. Notes and legends

- **Today** (1.152.0 onward), a note is the optional field `note` (an HTML string) **on the entity it
  describes**: burgs, states, provinces, cultures, religions, biomes, rivers, routes, markers, zones,
  markets, regiments, journeys and events carry it (`src/model/story/notes.ts:1-37`; entity list in
  `src/model/map-entities.ts:12-29`). The addressing key is `type:id`, e.g. `burg:5`
  (`map-entities.ts:711-713`). The old flat `notes` array (`[{id: "burg5", name, legend}]`, `.map`
  record 4) is deprecated: the record is written empty (`save.ts:152-153`) and the migration that moved
  the text onto the entities is `auto-update.ts:1752-1824`. A file older than 1.152.0 therefore
  holds notes in that array; a current one never does.
- **Allowed content:** HTML limited to a subset (`p div br hr span strong b em i u s strike a img ol ul
  li blockquote code h1-h6 sub sup table tbody tr td`, attributes `href src alt title style colspan
  rowspan`, `src/utils/validation-utils.ts:63-75`). We must treat it as untrusted HTML if we show it
  (escape or sanitise), and strip tags for plain lore.
- **Generated or user text?** A burg has **no generated note**: none of the 637 live burgs had
  `note`. The only generated notes in the live world were 76 on **markers** (a generated legend such
  as "This legendary water source is whispered about in ancient tales...", `markers-generator.ts`)
  and the regiment notes (`military-generator.ts:785`, "Regiment was formed in 620 Khatharb
  Era ..."). A burg note exists only if a person wrote it (Notes editor) or the app's text generator
  filled it for them: `src/controllers/ai-generator.ts` calls OpenAI, Anthropic or a local Ollama
  with the user's own key, and the notes editor is where it is offered (**unverified** wiring). Such text is
  the user's text once saved, and is not marked as machine made.
- **Legends:** `pack.legends` (`.map` record 53) is something else: the map's legend boxes (colour
  keys, `src/types/legend.ts`), not stories.
- **What Azgaar knows about a town** is therefore mostly structural (the fields above), not prose.
  Prose comes from the user's `note` on the burg, its state, province, culture and religion, from
  the **names' meanings** (`meaning`), and from the Chronicle (`pack.events`).

## 4. Coat of arms

- `burg.coa` is a small JSON object, not an image: a heraldic emblem
  `{t1, division?, ordinaries?, charges?, inscriptions?, diaper?, shield?, size?, x?, y?, zoom?}`,
  or a picture emblem `{icon}` (`src/types/emblems.ts`). Example (burg 1): `{"t1":"azure","charges":
  [{"charge":"drakkar","t":"or","p":"e","t2":"or","t3":"or","size":1.5}],"shield":"fantasy1"}`.
  `t1` is the field tincture, `charges[].charge` the figure, `p` its placement, `shield` the shield shape
  (set from the culture, `defineEmblem` `:412-426`). States and provinces have the same object.
- The Burg Editor draws it with the app's own renderer (`EmblemRenderer`, in the page, not a public API).
  The Emblems Editor downloads **SVG, PNG or JPEG** of one emblem (`emblems-editor.ts:719-729`,
  `emblem-image.ts`), and a gallery download exists. There is no batch SVG export from the data, so
  SVG for every burg would need the page (headless browser) or a renderer of our own.
- The COA vocabulary comes from **Armoria** (a separate project by the same author,
  `src/model/political/armoria.ts:7-12`, `armoria.azgaarsfmg.com`). Armoria has its own link and an
  `/api` URL that draws a COA from its string; whether it accepts our objects is **unverified** and it is an
  external service, so do not depend on it.
- Pictures stored by users inside a map are big and live in the `.map` (the wiki says so,
  `docs/wiki/Emblems.md`); art assets have their own licences (section 9).
- For lore, the object is readable as heraldry: tinctures (`azure`, `or`, `argent`...) and charges
  (`drakkar`, `wolfRampant`, `bookClosed`) can become a short blazon in English and Spanish.

## 5. Exports

### 5.1 The `.map` save

Text, **57 records joined by `\r\n`** (`save.ts:148-206`, `prepareMapData` `:72`; verified:
the live file split into 57 lines). The file may be gzip (`.gz`) or base64 text; the loader detects
a `|` in the first 10 characters for plain text and falls back to base64 and then gzip
(`load.ts:206-231`). Line 0 is a header `version|licence text|date|seed|width|height|mapId`, e.g.
`1.162.0|File can be loaded in azgaar.github.io/Fantasy-Map-Generator|2026-12-16|123456789|1536|722|1797440898926`
(`save.ts:76-84`). Records, by 0-based index (`save.ts:149-205` and `load.ts:326-390`):

| Index | Content | Index | Content |
|---|---|---|---|
| 0 | header | 28 | (deprecated crossroad) |
| 1 | settings JSON (`options.map`) | 29 | religions (JSON) |
| 2 | (deprecated coordinates) | 30 | provinces (JSON) |
| 3 | biomes (JSON) | 31 | (deprecated name bases) |
| 4 | (deprecated notes array, now empty) | 32 | rivers (JSON) |
| 5 | SVG (legacy safety copy, about 0.8 MB) | 33 | (deprecated rulers) |
| 6 | grid general (JSON) | 34 | fonts |
| 7-11 | grid cell arrays: `h`, `prec`, `f`, `t`, `temp` (comma lists) | 35 | markers |
| 12 | pack features | 36 | cell routes |
| 13 | cultures (JSON) | 37 | routes |
| 14 | states (JSON) | 38 | zones |
| **15** | **burgs (JSON, same as `pack.burgs`)** | 39 | ice |
| 16-27 | pack cell arrays: `biome`, `burg`, `conf`, `culture`, `fl`, `pop`, `r`, (road), `s`, `state`, `religion`, `province` | 40-47 | goods, markets, deals, market per cell, measurers, labels |
| | | 48-56 | styles, relief, layers, graph override, journeys, legends, prosperity, development, events |

Cell arrays are comma-separated numbers, one per pack cell. A `.map` is the only format that holds
everything (the wiki: "a `.map` file holds everything", `docs/wiki/Data-import.md:11`). The pack cells
are indexed as in the JSON Full export (same ids).

### 5.2 The JSON exports (menu: Export, JSON)

`src/services/io/export-json.ts` (`ExportJsonType`, `:11`). All four have `info` (`version`,
`exportedAt`, `mapName`, `width`, `height`, `seed`, `mapId`, `getMapInfo` `:99`):

| Variant | Shape (live size) | Holds |
|---|---|---|
| **Minimal** (`:56`) | `info, settings, mapCoordinates, pack, nameBases` (1.2 MB) | `pack` has `features, biomes, cultures, burgs, states, provinces, religions, rivers, goods, markers, events, markets, deals, routes, zones, measurers, journeys`. **No cell arrays, no grid.** |
| **Full** (`:40`) | `info, settings, mapCoordinates, pack, grid, nameBases` (7.1 MB) | Minimal's `pack` plus `pack.cells` (one object per cell, 4,645 live), `pack.vertices`, and `grid.cells` (`h, temp, prec, ...`), `grid.points`, `sampling`... |
| PackCells (`:87`) | `info, cells` | The pack cells and entities only. |
| GridCells (`:93`) | `info, cells` | The grid only (heights, temperature, precipitation). |

`settings` (`:112-127`) holds `distanceUnit, distanceScale, areaUnit, heightUnit, heightExponent,
temperatureScale, moneyUnit, populationRate, urbanization, urbanDensity, options` (the whole
options object) `, mapName, stylePreset`.

Other exports (not data we want): SVG, PNG, JPEG, PNG tiles, **GeoJSON** (cells, routes, rivers,
markers, zones; `export.ts:785-879`) and about 20 CSV downloads from the editors (`Csv.download`: Burgs, States,
Cultures, Religions, Provinces, Rivers, Routes, Markers, Markets, Goods, Features, Military, Regiments,
Relations, Notes, Chronicle, Journeys...). Of those, Burgs, States, Cultures, Religions, Provinces,
Rivers, Routes, Markers, Zones, Biomes, Features and Goods can also be uploaded back
(`docs/wiki/Data-import.md`).

### 5.3 Which one to read

**Full JSON** if we want the world around each burg (biome, religion, height, temperature, rivers,
routes of its cell); it is the only JSON with the cells. **Minimal JSON** is enough for the burg,
state, culture, province and diplomacy, but cannot give the religion, biome or climate of a burg
(they live on the cell). The `.map` holds the same plus more, but needs a parser for the 57 records,
and its layout follows the app version. Recommendation: read **Full JSON** first, accept Minimal with a
clear "no cell data" warning, leave `.map` for later. The `.map` has a case too: it is the file users actually
keep, while the JSON is the one the menu calls "export".

### 5.4 Minimal example (one burg and what it points at)

Trimmed from the live world (Full export); `...` is cut text:

```json
{
  "info": { "version": "1.162.0", "seed": "123456789", "width": 1536, "height": 722 },
  "settings": { "populationRate": 1000, "urbanization": 1, "urbanDensity": 10 },
  "pack": {
    "burgs": [0, {
      "i": 1, "name": "Lal'raz", "cell": 2295, "x": 655.48, "y": 356.72,
      "state": 1, "culture": 8, "capital": 1, "port": 1, "feature": 2,
      "population": 3.903, "type": "Naval", "group": "capital",
      "citadel": 1, "walls": 1, "shanty": 0, "temple": 0,
      "coa": { "t1": "azure", "shield": "fantasy1",
               "charges": [{ "charge": "drakkar", "t": "or", "p": "e", "size": 1.5 }] },
      "meaning": { "pattern": "modifier-generic", "tokens": ["red", "meadow"], "origin": "serpents" },
      "tags": []
    }],
    "states": [{ "i": 0, "name": "Neutrals" }, {
      "i": 1, "name": "Shas'nek", "fullName": "Shas'nek Theocracy", "form": "Theocracy",
      "formName": "Theocracy", "capital": 1, "culture": 8, "neighbors": [2],
      "diplomacy": ["x", "x", "Suspicion", "Neutral", "..."]
    }],
    "cultures": [ "...", { "i": 8, "name": "Aj'Snaga", "base": "serpents", "type": "Nomadic", "ancestry": "Serpents" }],
    "religions": [ "...", { "i": 13, "name": "Lal'raz Faith", "type": "Organized", "form": "Syncretism",
                            "deity": "Kassesh, The White Transcendent", "culture": 8 }],
    "provinces": [{ "i": 0 }, { "i": 1, "name": "Lal'raz", "fullName": "Lal'raz Parish", "state": 1, "burg": 1 }],
    "biomes": [ "...", { "i": 6, "name": "Temperate deciduous forest" }]
  },
  "...": "in the Full export: pack.cells[2295] = { biome: 6, religion: 13, province: 1, h: 21, r: 0, haven: 2296, g: 4879, ... }"
}
```

Note: religion and biome are **not** in the burg; they are read from `pack.cells[2295]`.

## 6. The watabou link

`src/model/political/burgs-generator.ts`, `getPreview` (`:785`) picks the generator from the burg's
**group** (`options.map.burgs.groups[].preview`): `watabou-city`, `watabou-village` or none. In the
default groups: `capital`, `city` and `town` use the city generator, `village` and `hamlet` use the
village generator, and `fort`, `monastery`, `caravanserai`, `trading_post` have **no preview at all**
(`getDefaultGroups`, `:458-540`). A `burg.link` (user-set) wins over all of it. Our readers give such a group a link anyway, by its people (a village map up to 1000 people, a city map above), marked not exact (docs/VILLAGE_MAPS_STUDY.md, section 5).

A `.map` does not store the cells next to a burg (the water, the temperature), which a port's city link and a village link need. The readers then take them from the grid the `.map` does store (records 6, 7 and 11: points, heights, temperatures): the grid cell under the burg (`findGridCell`) gives the temperature, and the grid water cell (height under 20) nearest to the burg among the 8 neighbours gives the sea side. A port looks further, up to 8 rings out, as the grid is coarser than the map: on a real map, 14 of 159 ports had no grid water within 3 rings (the coast is 4 to 6 rings away). `burg.port` is the feature id of the port's water, and record 9 holds the feature id of each grid cell, so a port takes the nearest water cell of that feature first (a lake next to a sea port is not its water) and any water cell only when none has the feature. The link is then marked `exact: false` with a reason. A `.map` with no grid points keeps no link for a port or a village.

In the live world: **296 of 637 burgs (46%)** have a city-generator link, 325 (51%) have a village-generator link,
and 16 (3%) have none.

### 6.1 City link (`createWatabouCityLinks`, `:629-694`)

`https://watabou.github.io/city-generator/` with these parameters, **in this order**:

| Param | Value | Derivation |
|---|---|---|
| `name` | burg name | `URLSearchParams` encoding (a space is `+`, `'` is `%27`) |
| `population` | people | `rn(population * scale * urbanization.rate)` |
| `size` | 6..100 | `clamp(ceil(2.13 * ((population * scale) / urbanDensity) ** 0.385), 6, 100)` |
| `seed` | string of digits | `burg.MFCG` if set, else `options.map.seed + String(burg.i).padStart(4, "0")` (map seed 9 digits + 4-digit id gives **13 digits**; the same rule in `seed.ts:21` strips it back) |
| `river` | 0/1 | `cells.r[cell]` non-zero |
| `coast` | 0/1 | `burg.port && cells.haven[cell]` (an inland river port has no coast) |
| `farms` | 0/1 | biome is arable: 5-8, or 1-8 when the cell has a river |
| `citadel` | 0/1 | `burg.citadel` |
| `urban_castle` | 0/1 | `citadel` and `each(2)(i)` (every other burg, a deterministic spread) |
| `hub` | 0/1 | `Routes.isCrossroad(cell)` |
| `plaza` | 0/1 | `burg.plaza` |
| `greens` | 0/1 | the same as `plaza` |
| `temple` | 0/1 | `burg.temple` |
| `walls` | 0/1 | `burg.walls` |
| `shantytown` | 0/1 | `burg.shanty` |
| `style` | `natural` | constant |
| `sea` | 0..2 | only when `coast`: direction of the water (0 east, 0.5 north, 1 west, 1.5 south), 2 decimals |

Example (live burg 1): `https://watabou.github.io/city-generator/?name=Lal%27raz&population=3903&size=22&seed=1234567890001&river=0&coast=1&farms=1&citadel=1&urban_castle=0&hub=0&plaza=0&greens=0&temple=0&walls=1&shantytown=0&style=natural&sea=0.16`.
Check of `size`: 3,903 / 10 = 390.3; 390.3 ^ 0.385 = 9.94; times 2.13 = 21.2; ceil = 22. Correct.

**Seed:** the map seed is `generateSeed()`, `String(Math.floor(Math.random() * 1e9))`
(`probability-utils.ts:128`), so the city seed is 13 digits, **a safe integer** (below 9.007e15), and
if the map seed has fewer than 9 digits it is simply shorter. The burg id is recoverable from the last 4
digits (Azgaar itself does this on the way back, `url-params.ts:87-92`). Careful: a leading zero in a short
seed is lost if parsed as a number; `seedText` keeps the original.

### 6.2 Does it match what `parseWatabouUrl` accepts?

Yes. We parsed **all 296 city links** of the live world with our own
`typescript/src/watabou/url.ts` (compiled alone): **296 accepted, 0 refused**. It returns
`name`, `population`, `size`, `seedText`, `seed` (the 13-digit number), and puts `river coast farms
citadel urban_castle hub plaza greens temple walls shantytown style sea` into `others`
(numbers when numeric, text for `style`). `sea` has decimals and is accepted. `size` ranged from 17 to 51
in this world. No link had an empty name. The clean URL keeps Azgaar's order. One cosmetic
difference: our rebuilt URL writes the `'` of a name unescaped (`Lal'raz`) where Azgaar writes `%27`;
both are the same address for the browser.

We also took one real link, added `&export=json` and fetched it with headless Edge, as
`fantasy-city fetch` does: the page downloaded a JSON in about 3 s whose `values` feature has
`generator: "mfcg"`, `version: "0.11.5"` (the same version we saw before). So **the chain Azgaar link
-> our URL input works unchanged**, including `style=natural` and `sea`.

### 6.3 Village and dwellings links

- **Village** (`createWatabouVillageLinks`, `:696-757`): `https://watabou.github.io/village-generator/`
  with `pop`, `name`, `seed` (same 13 digits), `width`, `height` (from the population: 400 to 1600 by
  thresholds, height = width / 2.05), `style` (`default`, `sand`, `snow`) and `tags`
  (a comma list: `estuary`, `island,district`, `coast`, `confluence`, `river`, `pond`, `highway`,
  `dead end`, `isolated`, `uncultivated`, `farmland`, `no orchards`, `no square`, `palisade`, `sparse`,
  `dense`). It is a different page, and `parseWatabouUrl` refuses it; `parseVillageUrl` reads it (docs/VILLAGE_MAPS_STUDY.md).
  We tried the same URL with `export=json`: no download came within 60 s, so there is probably no JSON
  export there (unverified; it could use another option).
- **Dwellings** (`:759-783`): `https://watabou.github.io/dwellings/` with `pop`, `name` (empty), `seed`,
  `tags` (`small`, `low`, `tall`, `large`). It exists in code but **no default group uses it** (the
  `watabou-dwelling` preview is not assigned in `getDefaultGroups`).

## 7. API and URL parameters

There is **no HTTP API**: FMG is a client-only static site (GitHub Pages) and every export is made in
the browser. What exists are URL parameters (`docs/wiki/URL-parameters.md`,
`src/services/url-params.ts`, `src/app/seed.ts`):

- `maplink=<url>`: load a `.map` from a CORS-enabled URL (`url-params.ts:32-39`, `load.ts:~110`;
  120 s timeout). The wiki says Dropbox works and Google Drive does not.
- `view=1` view-only; `seed`, `width`, `height`, `options=default` (generate a map from a seed;
  reproducible only for the same version and options, per the wiki), `scale`, `x`, `y`, `burg`
  (id or name), `cell`, `preset`, `layers`.
- With `from=MFCG` (set by watabou's city generator when it links back) the app reads `size`, `coast`,
  `port`, `river` and picks the burg that best matches, or, for a 13-character seed, reads the burg
  id from the last 4 digits (`url-params.ts:82-170`). It also **writes** the city generator's `seed`,
  `name`, `size` and flags onto that burg from the referrer (`:154-162`). That is the reverse of our flow
  and is not needed.
- Programmatic access in a page: `window.FMG` (`fmg.ts:263`), the same object the in-app assistant's
  scripts use. A headless browser can call `FMG.Services.ExportJson`, `FMG.Services.Save.prepareMapData()`
  and `FMG.Burgs.getPreview(burg)`; **these are internals, not a public API**.
- A world cannot be recreated from a seed alone with certainty: the result depends on options, map
  size, cell count and the generator version (the wiki says so). Keep the export file.

## 8. Stability across versions

- The authors call the `.map` format "the public API": semantic versioning, **MAJOR** breaks
  maps, **MINOR** needs old maps updated, **PATCH** does not touch the format
  (`versioning.ts:3-14`). The version is the first field of the file and of `info.version`.
- Loading: an **older** file (down to 0.70.0) is migrated automatically by a chain of
  `isOlderThan("x.y.z")` steps (`auto-update.ts:119-2661`, about 50 steps from 1.0.0 to 1.159.0,
  plus `migrateLegacySettings`); a **newer** file is refused; older than 0.70.0 is refused as
  "ancient" (`load.ts:166-190`). So the app itself only goes forward.
- **Nothing migrates the JSON exports**: they are a dump of memory with `info.version`. There is
  no schema and no contract for them. A change of a field in a new version changes the JSON silently.
- Burg-related changes visible in the migration code: `group` (and `MFCG` number to `link`)
  by 1.109.0 (`auto-update.ts:1028-1092`); notes moved off the flat array in 1.152.0 (`:1752`); the name
  system with `meaning` (name bases rework) in 1.160.0 (`:140`); the `.map` svg record became a
  "temporary safety measure" (`save.ts:~120`); the economy fields (`production`, `treasury`...), `development`
  and `prosperity` are recent (**unverified** exactly when).
- The changelog (`docs/wiki/Changelog.md`) lists only user-visible changes.
- **What is safe:** the old core: `i, name, cell, x, y, state, culture, capital, port, population,
  citadel, walls, plaza, temple, shanty` and the entities `states, cultures, religions, provinces,
  biomes, rivers, routes` with their ids and names, and the cell arrays. **Treat as moving:**
  `meaning`, `group` (user-extensible), `type`, `coa` details, economy figures, notes,
  `settings.options` (the whole options tree; it differs between versions).
- **Rule for us:** read `info.version`, keep a list of versions tested (1.162.0 so far), read each
  field defensively (missing is normal), ignore unknown keys, and record the version in the profile
  `source`, as we already do for watabou's.

## 9. Licence

Facts only; no legal advice.

- The generator is under the **MIT licence**, copyright 2017-2024 Max Haniyeu (Azgaar)
  (`LICENSE @ 65c74ff`). The licence file adds a sentence: "You can produce, without restrictions, any
  derivative works from the original software and even reap commercial benefits from the sale of the
  secondary product. The derivates include created maps, map images, screenshots, videos, and other
  materials."
- The project's policy page says the same of the data: "Maps you create are yours, for any purpose,
  commercial included, with no attribution required - though a link back is always appreciated.
  Some bundled assets (fonts, icon sets, coat-of-arms artwork) carry their own licences; see
  Dependencies" (`docs/wiki/Policy.md:73-77`, `docs/wiki/Dependencies.md`).
- What that says for reading **user exports**: the file is the user's map. Reading it needs nothing
  from Azgaar's code, and our code would not copy theirs. What we would **render** from it can
  include the coat-of-arms artwork and icons, which are separately licensed (not checked here; check
  `Dependencies.md` before shipping an image of an emblem).
- The `.map` text contains a licence line (`File can be loaded in azgaar.github.io/Fantasy-Map-Generator`);
  it is a format marker, not a restriction.
- Our own licence situation is unchanged: our lore tables are Open Game Content in the Python
  package, and Azgaar names or notes would be the user's text passed through.
- watabou's own terms for the city generator are a separate question (section 6 depends on his
  site); that is already a point of the earlier URL work.

## 10. What it adds to our lore

"Direct" = fills a field we already have. "Constrains" = the world wins over the dice (as the map
does now: the generator rolls as usual and `profile_rules.apply_profile` overrides what the map
decides). "New" = flavour with no field today. "Ignore" = not used. Our names are the profile
(`data/city_profiles/city-profile.schema.json`) and `Settlement` (`python/fantasy_lore/models.py`).

| Azgaar | Our field | How |
|---|---|---|
| `burg.name` | profile `name`; `Settlement.name` | Direct. Already the `name` param of the URL. |
| `population * scale * rate` | profile `population` | Direct (people). Decides the settlement type through `type_for_population`. |
| `burg.group` | settlement type | Constrains: `capital` -> CAPITAL, `fort` -> FORTIFICATION, `trading_post` / `caravanserai` -> TRADING_POST, `city`/`town` -> CITY by size, `village`/`hamlet` -> VILLAGE. Today the type is only inferred from population; **never** a fortification or trading post (`docs/python-lore.md`). |
| 13-digit URL seed | profile `seed` | Direct (`profileSeed` already uses it); stable per world and burg. |
| `walls` | `features.walls` | Already the watabou `walls` param; the MFCG map carries it. |
| `river` (cell `r`), `port` / `haven` | `features.river`, `features.water`; `Settlement.location` | Same as the watabou params; the map rules pick river/coast locations. |
| `temple` | `buildings.temple`, `worship_places` | Already from the MFCG map; Azgaar's flag would be a second source (and `0` can mean "no major temple"). |
| `citadel`, `shanty`, `plaza` | `Castle/Fortress` landmark, shanty districts, market | Constrains: `plaza` means a market centre (`maps.rules.MARKET_*`); `citadel` the castle landmark. |
| `state.form` (Monarchy, Republic, Union, Theocracy, Anarchy) | `Settlement.leadership` (CITY_GOVERNMENT, CAPITAL_GOVERNMENT) | Constrains: pick the table entry that matches the state's form. Needs a mapping table, e.g. Theocracy -> Theocracy, Monarchy -> Monarchy / Absolute Monarchy, Republic -> Republic, Anarchy -> none/informal. A `Union` has no entry. |
| `state.name`, `fullName`, `formName`, capital | text (new) | New flavour: "a town of the Shas'nek Theocracy". Capital of its state vs province seat. |
| `state.neighbors`, `diplomacy` | factions, relations, hooks | New: border towns, rival or allied states give faction and rumour material (`society/relations.py`, `hooks/world.py`). |
| `state.military`, `alert` | `law_enforcement`, fortification garrison | Constrains / new (**unverified** fit). |
| `province.fullName`, seat (`province.burg`) | text (new) | New flavour; the seat is an administrative centre (fits the `administrative` district type). |
| `culture.name`, `base`, `type`, `ancestry` | names (`names.py`), `demographics` (new) | Constrains: culture base chooses name sets for people and families; `base` ids (`serpents`, `english`...) would need a map to our name tables. Without a match keep ours. |
| `religion` of the cell (`name`, `type`, `form`, `deity`) | `worship_places`, temple names, faction `religious` | Direct for the names of the faith and its deity; constrains the kind of temples (Folk animism vs Organized monotheism). |
| `biome` | `Settlement.location`, `specialty`, shops | Constrains: farmland, forest, desert, tundra change what a town trades and how it looks. Needs our own table for the 13 biomes. |
| `height`, `temperature`, `precipitation` | `condition`, climate prose | New flavour (a cold highland town); `temp` is Celsius, `prec` is an index. |
| `type` (Naval, Nomadic, Hunting...) | specialty, shops | Constrains / new. |
| `cells.routes`, `hub` | `visitor_flow` | Constrains: more connections, more visitors. |
| `production`, `product`, `market`, prosperity | `wealth`, `shops`, `specialty` | Constrains: what goods the burg makes. Economy fields are new and unstable (section 8). |
| `development` of the cell | `condition`, tone | New flavour. |
| `coa` | text (new) | New: a blazon sentence; the SVG is optional and needs the page (section 4). |
| `note` (HTML) | lore (new) | New: the user's own words; show them as written, escaped. Highest value, rare. |
| `meaning` of the name | text (new) | New: "Lal'raz, which means Red Meadow". Needs the tokens' words; they are in the lexicon (`src/model/society/names/lexicon.ts`, **unverified** whether exports carry glosses). |
| `markers` near the burg, `events` | `notable_places`, `hooks` | New: markers are written places with notes; events give history. |
| `tags` | filter | Ignore at first. |
| `x`, `y`, `feature`, `lock`, `removed`, `label`, SVG, styles, labels, zones, journeys, measurers, goods tables | | Ignore (`removed` must exclude the burg). |

Most of the value is: (1) **government, culture, religion and biome constrain** what we already roll;
(2) **state, province, neighbours and diplomacy** are new world context; (3) the user's **notes** and
the name's **meaning** are the only authored prose.

## 11. Proposed plan for the next three roadmap items

### 11.1 Read an Azgaar world export

- A `typescript` reader (library plus CLI) beside `City`: `fantasy-city world <file.json>`. Input: the
  **Full JSON** (and Minimal with a warning that cell data is missing). Output: the world as plain data
  (`World { version, seed, settings, burgs[], states[], cultures[], religions[], provinces[], biomes[] }`)
  plus, for each burg, its resolved context (`state`, `culture`, `religion`, `biome`, `province`,
  `river`, `routes`) and the `city-generator` URL.
- The URL: take it from `FMG.Burgs.getPreview`'s rule rebuilt in our code (section 6.1), **not** from
  the file: the JSON does not hold links except `burg.link`. Keep a test that rebuilds the live example's
  296 links (we have the list), and goes through `parseWatabouUrl`. The roadmap asked to confirm the link against
  Azgaar's code and exports: this study did that for 1.162.0.
- The `.map` reader later (57 records, section 5.1), if users keep `.map` and not JSON.
- Refuse files with a version we have not tested **softly** (warn, read what is there). Skip
  `removed` burgs and the `0` placeholder.
- **Open:** (a) JSON only, or `.map` too? (b) the village links (51% of burgs): we have no map for them
  (the village generator did not export JSON in our try). A village would use its Azgaar sheet and the
  dice only, like a profile without a map. Is that acceptable? (c) the 16 burgs with no preview
  (forts, monasteries, ...). (d) should we also run `fantasy-city fetch` on every city link (about
  2-3 s each, 296 for a world) or only on demand?

### 11.2 The world around each burg in its lore

- A new optional profile block, `world`, next to `source`, carrying what Azgaar knows (state name and
  form, culture, religion, biome, province, neighbours): a contract change like `source` (optional,
  `profileVersion` stays 1, schema plus Python validation, same verdict, goldens).
- Python: `profile_rules` applies it **after** the dice, as the map rules do ("the world wins over the dice"):
  leadership from the state form, worship from the religion, location and specialty from the biome, names
  from the culture. No new dice, as in phase 6. Without `world` every output stays byte for byte as it is.
- **Open:** (a) mapping tables Azgaar to ours (government forms, 13 biomes, culture bases to our name
  sets, 9 relations) need a decision on who writes them and where they live (data files, not code).
  (b) Do we rewrite the culture's **people names** (surnames) from its base? We have no `serpents` set.
  (c) the Spanish text of names that come from Azgaar: proper names stay as they are (as district names do).

### 11.3 The burg's own sheet in the lore

- Use `note` (escaped, shown as the burg's own legend), `meaning`, the coat of arms (as a blazon, no image
  at first), the markers that lie in the burg's cell, the state's and province's notes, and the
  Chronicle events that name the burg. These fill the "what it is known for" and feed the hooks.
- **Open:** (a) how to mark user text vs generated text in the report ("From the world's notes:"). (b) HTML
  to text rules (`<h3>`, lists, links). (c) do we render the COA SVG? It needs a browser (the page) or a
  renderer; leave it out at first. (d) the economy fields (`production`, `treasury`) are new and may move
  between versions: use them for flavour only, behind a version check.

### 11.4 Later (roadmap item 6, a whole world at once)

One settlement per burg is then a loop over 11.1 (an index in Markdown and HTML). The world gives
neighbours, so people and factions can know the next town (`state.neighbors`, `routes`).

## Appendix: facts and numbers measured on the live world

- Azgaar commit `65c74ff` (`v1.162.0`); the deployed page reported `FMG.VERSION = "1.162.0"`.
- Seed `123456789`, 1536 x 722, `options=default`: 638 entries in `pack.burgs` (index 0 placeholder),
  13 entries in `pack.states` (index 0 = neutrals; 12 real: 8 Monarchy, 4 Theocracy), 13 cultures (12 real: 7 Nomadic, 4 Generic,
  1 Hunting), 23 religions (22 real: 12 Folk, 6 Organized, 4 Cult), 151 provinces (150 real), 4,645 pack cells.
- Burg groups: village 325, town 228, city 56, fort 16, capital 12. Burg types: Nomadic 245,
  Generic 211, Naval 111, Hunting 58, Lake 10, River 2. Ports: 111. Market centres (`plaza`): 22.
- Population points to people: 1 point = 1,000 people at the defaults; the burg range was about 150 to 9,150.
- `.map`: 57 records, 2.4 MB (824 KB of it the SVG record). Minimal JSON 1.2 MB, Full JSON 7.1 MB.
- Links: 296 city (all accepted by `parseWatabouUrl`), 325 village, 16 none. City `size` 17 to 51; all
  seeds 13 digits.
- Fetching one real city link with `export=json` in headless Edge: a JSON with `generator: "mfcg"`,
  `version: "0.11.5"` in about 3 s.
- Notes: 0 on burgs, 76 on markers; regiments carry generated notes.
