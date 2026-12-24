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
