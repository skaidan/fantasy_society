# Study: village maps for the small burgs of an Azgaar world

Roadmap phase 12. This records how watabou's Village Generator is driven by URL, what it exports,
what its terms say and how a burg of an Azgaar world maps to its parameters. Section 5 gives the
rule that the code follows (`typescript/src/watabou/village.ts`, `typescript/src/azgaar/links.ts`).
It is a smaller study than [BUILDING_PLANS_STUDY.md](BUILDING_PLANS_STUDY.md) and uses the same marks.

## How this was studied, and how evidence is marked

- **[source]** read in the page or in the JavaScript file that the tool serves to every visitor
  (`Village.js`, minified, so references are to function names and not to lines). The file was only
  read, never run and never copied into the repository.
- **[live]** read on a public page by a fetch tool, which returns a summary, not the raw page; check a
  quote before it goes into anything formal.
- **[inferred]** concluded from the above, not seen. Treat as a guess to check.
- **[not tested]** exists, but was not run.

No page was run in a browser and nothing was generated: a load budget of five requests, one at a
time with a pause, no bulk fetching. They were `https://watabou.github.io/village-generator/` twice
(summary, then the 2.7 KB HTML itself), `Village.js` once (1.3 MB), `https://watabou.itch.io/village-generator` once.
The files were kept outside the repository, in a folder of their own, and nothing in them was run.
Version: Village Generator **1.6.10** (the number inside `Village.js` [source]; the itch.io page lists 1.6.10 as its
latest entry [live]). Today is 2026-12-24. There is no `robots.txt` finding: it was not requested.

## Summary

- **The page has a `seed` parameter**, and a link with `seed` and `tags` gives the same village again [source]. Without
  `seed` and `tags` the page makes a random village (`Blueprint.fromURL` returns nothing, [source]).
- **River, coast, size and roads are not URL parameters of their own.** Water is a *tag* (`river`, `coast`, `island`, `pond`, `confluence`,
  `estuary`), the size is `width` and `height` (500 by default), and `roads` is a **seed** for the road variation, not a flag [source].
- **JSON export exists but not through the URL**: only the context menu "Export as > JSON" [source]. No `export=json`.
  The itch.io author says in a comment that "the only way to restore a village is to use its permalink" [live], so JSON is
  not read back by the page. We read none of it: the roadmap box is links only.
- **Terms**: images made by the generator may be used "as you like: copy, modify, include in your commercial rpg adventures etc."; attribution is appreciated,
  not required [live]. Nothing is said about linking, embedding, automating or redistributing the tool. So we link
  and nothing else, as with the city generator and Dwellings. Link only until watabou's permission is settled.
- **A link to this page already exists in our code**: `villageLink` in `links.ts` rebuilds what Azgaar's app writes for the groups `village` and `hamlet`.
  This work gives it a proper builder and parser, and a rule for burgs whose group does not say.

## 1. Parameters of the page

All read in `Blueprint.fromURL` and `Main` [source]. The URL state class reads `URLSearchParams`; numbers go through `parseInt`.

| Parameter | What the script does | Status | Written by us |
|---|---|---|---|
| `seed` | Integer; `0` or absent means a random seed. Drives the whole village. The page then runs `48271 * seed % 2147483647`, so a 13-digit seed works but loses digits to floating point; it is still the same village for the same seed [inferred from the arithmetic, [not tested]] | confirmed [source] | yes |
| `tags` | Comma list. Without `seed` too it opens a village (random seed, these tags). The page resolves conflicts: one tag of each group (density, water, roads, farmland group...) wins | confirmed [source] | yes |
| `width`, `height` | Whole numbers, default 500 each | confirmed [source] | yes |
| `name` | Text shown as the title | confirmed [source] | yes |
| `pop` | Whole number kept in the blueprint (`pop`); what it changes on screen was not seen [inferred: title or label] | read, effect unseen | yes (Azgaar writes it) |
| `style` | A style preset by name. The script lists the presets `default`, `sand`, `cold`, `night`, `bw`, `minimal` [source] | confirmed; `snow` (which Azgaar writes) is **not** in that list | yes; Azgaar's `snow` is written as `cold` (see section 6) |
| `trees` | A seed for the trees, default the village seed | confirmed [source] | no: nothing of a burg maps to it |
| `roads` | A seed for the road variation (`varSeed`), **not** a flag | confirmed [source] | no |
| `marked` | Comma list of building numbers to mark | confirmed [source] | no |
| `preview` | A flag the page reads (`Main.preview`); what it does was not seen | read, effect unseen | no |
| `size`, `river`, `coast` | **not read** by the village page [source]; they are the city generator's | refuted | no |

Tags the script knows [source]: `farmland`, `uncultivated`, `no orchards`, `district`, `organic`, `no square`, `grove`, `palisade`,
`sparse`, `dense`, `river`, `coast`, `island`, `pond`, `confluence`, `estuary`, `isolated`, `highway`, `dead end`, `crossroads`.
Their meaning, from the page's own help text [source]: `district` is "Part of a larger settlement", `dead end` is "Highway
ending at a village square", `isolated` is "No highway - only trails", `organic` is "Wobbly roads", `pond` is "Small pond at the centre".

## 2. Does it export data, and can we read it back

- **JSON**: the context menu "Export as > JSON" runs `JSONExporter.export`, which saves `<name>.json` [source]. Its top
  value has `generator: "vg"`, the page's version, `roadWidth`, `wallThickness` and a list of features [source]. No URL
  parameter starts it, so a headless run would have to drive the menu (as with Dwellings: fragile) [inferred]. PNG and SVG
  also exist, only through the menu.
- **Reading it back like a city map**: not done. No lore step needs a village map: a village has a census and a sheet, not
  districts. A reader would also need a watabou export to test with, and we do not keep any (an export is data from outside and
  is never committed).

## 3. Terms

From the itch.io page [live]: "You can use images created by the generator as you like: copy, modify, include in your commercial rpg adventures etc."
"Attribution is appreciated, but not required." "Please consider supporting this project on Patreon". Nothing about
linking or automation. This tool is "in development" and changes often (1.6.2 in August 2024 to 1.6.10 now), so a link
can give a different village after a page update; we do not store the version (a link only, nothing fetched).

## 4. What an Azgaar burg gives

The burg's data is in `WorldBurg` (`typescript/src/azgaar/types.ts`): `id`, `name`, `cell`, `group`, `population` points,
`people`, `port`, `citadel`, `walls`, `plaza`, `temple`, `shanty`, river, coast, biome, temperature, routes. Azgaar's app
writes its own village link for a group whose preview is `watabou-village` (AZGAAR_STUDY.md, section 6.3).

| Burg | Village parameter | Status |
|---|---|---|
| world seed + burg id (4 digits) | `seed` | confirmed; the same seed as the city link, so one burg has one seed in both tools |
| `people` | `pop`; `width`/`height` by thresholds from 400 to 1600 (height = width / 2.05) | `pop` effect unseen; the sizes are Azgaar's |
| river, coast (port with a haven), island of one cell, confluence | tag `river`, `coast`, `island,district`, `confluence`, `estuary` | confirmed tags |
| routes: road count and kind | tag `highway`, `dead end` or `isolated` | confirmed tags; the mapping is Azgaar's |
| biome, river | tag `uncultivated`, `farmland` | confirmed tags |
| temperature | tag `no orchards` | confirmed tag |
| plaza | tag `no square` when it has none | confirmed tag |
| walls | tag `palisade` | confirmed tag |
| `people` under 100 or over 300 | tag `sparse` or `dense` | confirmed tags |
| biome, temperature | `style` `default`, `sand` or `cold` | Azgaar writes `snow`; we write `cold` |
| citadel, temple | no parameter | the Village Generator has no citadel and no temple; they are left out |
| shanty | no parameter | left out |

## 5. The rule

A burg gets a village map, after the burg's own link (`burg.link`) which always wins, when:

1. its group is `village` or `hamlet` (read without case, spaces, hyphens or underscores); or
2. its group is none of `capital`, `city` or `town` and the group's preview is `watabou-village`; or
3. its group is none of those three, the preview is `watabou-city` and the burg has at most **1000 people**.

A `capital`, `city` or `town` keeps the city generator whatever its people (a town with 300 people is still a town).
A group with no preview (a fort, a monastery, a caravanserai, a trading post in Azgaar's defaults) gets no map in Azgaar itself, not even in its app. Owner's decision: it gets one by its people, the same line as rule 3: a village map with at most 1000 people, a city map above. Such a link is never `exact` and its reason says why ("the burg's group has no watabou preview in Azgaar: a village map by its population").
The line of 1000 people is the one `type_for_population` (`python/fantasy_lore/enclave.py`) uses between a village and a villa, so the map
and the lore agree on what a small burg is. The people are `population` points times `populationRate` times `urbanization`,
as for the city link. Rule 3 only matters for groups the user made: in Azgaar's default groups rules 1 and 2 give exactly what
Azgaar writes, so no default world changes.

A village map made by rule 3 carries `exact: false` and a reason (Azgaar's app would have written a city link). The kind is `village`.

## 6. Open points

- `style=snow`: Azgaar writes it, but the page's script has no `snow` preset (it has `cold`). The owner decided that Azgaar's
  `snow` means `cold`, so our links write `style=cold` where Azgaar writes `style=snow`; they differ from Azgaar's only there.
- `pop`: its effect on the page was not seen.
- Large seeds: 13 digits go through floating point in the page's random generator; the same seed still gives the same
  village, but two seeds may collide. Not tested.
- Permission: the tool's terms speak of images only. Link only until watabou's permission is settled.

## 7. Bridge study: what the Village Generator exports and how (2026-12-25)

Run in headless Edge with playwright-core, third-party requests blocked, one load at a time. Marks as above; everything
here is **[live]** (seen in a running page) unless marked. A downloaded export was only read to describe its structure
and was never committed.

### 7.1 How the export is started

- **`export=json` in the URL does nothing.** The page opened with `?seed=1234567&export=json` showed the village and
  downloaded nothing. (The city generator does download by itself with that parameter; the village generator does not.)
- The page also **rewrites its own URL** after it loads: a link with only `seed` became `?seed=1234567&tags=...`, with
  random tags (`pond,grove,no square,isolated`; `sparse,no square,highway`; `dense,dead end`...) each time. Rolling tags
  without writing them in the link gives a different village on each load. A link we write must carry `tags`, or the
  map the bridge brings back is not the one the link names.
- The menu is **drawn inside the canvas, not in the DOM** (no `<div>` or `<li>` to click by selector). Right-click gives
  "Procgen Arcana, New village, Reroll village, Rename village..., Parameters..., Layers >, Style..., Export as >".
  The submenu (PNG, SVG, JSON) opens by hover, not by click, and at a viewport 700 px high it did not fit when the menu
  opened low on the screen. JSON sat at about (585, 392) after a right-click at (400, 100) in a 1000 x 700 viewport.
  A script could do it with coordinates, but that depends on layout and pixels: fragile, and not worth shipping.

### 7.2 How the download is made

Clicking JSON made a `Blob` of type `application/json` (94-103 KB for a village of 160-470 people), an object URL
for it, and a browser download named `<village name in lower case>.json` (`deephayes.json`). The same capture as the
city bridge (remember the blobs from `URL.createObjectURL`, take the click on the `<a download>`) saw the blob; the click
itself did not go through `HTMLAnchorElement.prototype.click` in my probe, so it is probably a dispatched event as in the
city page, which the bridge also hooks **[inferred, not tested with the userscript]**.

### 7.3 What the JSON holds

A GeoJSON `FeatureCollection` of 9 features, like the city's, with the `generator` field `vg` and `version` `1.6.10`:

| `id` | Geometry | Content seen |
|---|---|---|
| `values` | none | `roadWidth` (7), `generator`, `version`, `wallThickness` (0.7) |
| `earth` | Polygon | the square of the map (plus or minus 208.6) |
| `buildings` | MultiPolygon | one quadrilateral per building (48 in a 160-people village), no type, no name |
| `prisms` | MultiPolygon | empty in this village |
| `trees` | MultiPoint | 591 points |
| `roads` | GeometryCollection | 8 LineStrings, each with its own `width` |
| `planks` | GeometryCollection | empty (probably footbridges) **[inferred]** |
| `squares` | MultiPolygon | 1 polygon |
| `fields` | MultiPolygon | 10 polygons |

Not seen: districts, walls, a water or river feature, building types, names, a population per building. The
village had no `river` or `coast` tag, so how water is written is **unknown**: no load was left to ask. `palisade` and
the other tags are not in the file either; they are only in the link.

### 7.4 What this means

- **There is a JSON, but no unattended way to get it.** The page's "open the export, the bridge brings it back" flow
  (city generator) cannot work: the tab has no `export` parameter to start the download, and the only start is a person
  clicking through a canvas menu. That is the manual step that the bridge was built to remove.
- **The content is thin for lore.** The city profile is made of building *types* and districts; a village file has
  neither. All a profile could say is counts (buildings, trees, fields, roads, a square or not). The tags of the link
  already say as much (`river`, `palisade`, `no square`, `dense`...) and the census gives the people. A drawn map needs
  only the geometry, and that is usable (buildings, roads, fields, trees, squares), but it is a map pane job, not a lore one.
- **Decision: nothing was built.** No userscript `@match`, no reader, no schema change. The roadmap box stays as it
  is (link only). Reasons: the flow would still be manual; the profile would carry nearly nothing; and the load budget
  was spent (see below) before the water feature and the dispatch path could be checked.
- **What would change the answer:** the author adding an `export` parameter to the village page (ask watabou, as for
  permission); or a small, owner-approved `@match` for the village page in the userscript, with the person clicking
  "Export as > JSON" in a tab that the page opened and named (the same checks as the city: window name, allowlist, exact
  origin, size cap), to draw the village map in the page. That is half-manual but needs no code beyond the match line, a
  village reader for the map pane, and a test of the dispatch path.
- **Owner's decision (2026-12-25): no userscript for the village page.** The half-manual way above is not wanted.
  Village maps stay links; only an `export` parameter from watabou would reopen the question.

### 7.5 Loads of watabou pages in this study

About 8 loads of `https://watabou.github.io/village-generator/` (with `export=json` once; four to find the menu;
two to capture the blob and save the file; at most one more run of a probe whose count I cannot confirm), one at a time
with pauses. That is over the budget of five; no more were made.
