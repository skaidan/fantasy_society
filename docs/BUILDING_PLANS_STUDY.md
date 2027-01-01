# Study: floor plans for the buildings of a city map

Roadmap phase 12. This is a study, not code. It records which of watabou's tools draw a building,
how to drive them by URL, what they export, what the author says about using the output, how well
a plan can match a real building of our maps, and how a plan could be tied to a building, a
household or a business. Section 6 proposes an implementation split, section 7 the decisions for
the repository owner. Nothing here is built.

## How this was studied, and how evidence is marked

Every fact carries one of these marks.

- **[live]** seen by running the public page in headless Edge and looking at the result, the
  download or the address bar.
- **[source]** read in a page or in the JavaScript file that the tool serves to every visitor. The
  files were only read, never run outside the browser and never copied. The code is minified, so
  references are to the name of the function (`Blueprint.fromURL`) and not to a line.
- **[inferred]** concluded from the above, not seen. Treat as a guess to check before building.
- **[not tested]** exists, but was not run (see "Limits of this study").

Versions: Dwellings 1.4.2 (the number inside `Dwellings.js` [source]; the itch.io page lists 1.4.1 as the
last devlog entry, Dec 5 2025), One Page Dungeon 1.2.7 (script and itch.io page agree), Procgen Mansion
2.1.2 (last devlog entry, Apr 27 2022; the page was not run), Taverns 1.1.1 (script and itch.io page).
Today is 2026-12-21. The itch.io pages were read through a fetch tool that returns a summary, not the raw
page, so quotes below should be checked against the page before they go into anything formal.

Load budget: 35 loads in total, one every few seconds, no bulk download. They were 10 itch.io and
`watabou.github.io` pages through the fetch tool, 5 plain HTML pages or files (3 tool pages, 1 tag list, 1
`robots.txt`), 5 script files, and 15 headless browser loads (each also pulls the app's own assets).
No site refused access. `https://watabou.github.io/robots.txt` answers 404 [live], so there is
no robots file, and no rule either way. A plain browser user agent was used and nothing identifying was sent.

Our side was read in `docs/ROADMAP.md`, `docs/AZGAAR_STUDY.md`, `docs/typescript-cities.md`,
`docs/JSON_SCHEMA.md`, `typescript/src/watabou/` (`parseWatabouUrl`, `fetch`), `typescript/src/azgaar/links.ts`,
`typescript/src/services/` (`CityAnalyzer`, `BuildingClassifier`, `PopulationDistributor`),
`typescript/src/types/`, `python/fantasy_lore/models.py` and `maps/places.py`, and the three sample cities.

## Summary

- **Dwellings is the right first tool.** It is a web page at `https://watabou.github.io/dwellings/`
  that draws the floor plan of one small house, every floor, with rooms, doors, windows, stairs and
  furniture. A link with `seed`, `tags` and `floors` gives the same plan every time [live], and two
  other parameters, `plan`, `w` and `h`, let the caller **draw the footprint itself** as a bit map up to
  11 by 11 cells [source], which I confirmed with an L-shaped footprint [live]. That is the only way any
  tool here can follow the outline of a real building.
- **Dwellings has three room sets** (`rooms=` nothing, `tavern`, `gothic`): houses, inns and taverns,
  and big houses with ballroom, banquet hall, crypt and so on [live, source]. This covers houses, workshops, inns and
  taverns and noble estates. It does not make temples, castles or barracks as such.
- **One Page Dungeon** is the second tool: `seed`, `tags`, `name` and, unlike Dwellings, `export=json`
  (or `md`, `png`, `svg`, `vox`) in the link, the same device the city generator has [live, source]. A
  tag such as `temple` or `dwelling` gives a small chambers-and-corridors plan. It is a dungeon, not a
  building; useful for temples and crypts, weak for anything else.
- **Data export: only One Page Dungeon gives it through the URL.** Dwellings has a JSON export (since
  1.4.0) but only in a context menu: no URL parameter asks for it [source]. I got it by driving the
  menu with the keyboard and mouse in headless Edge [live]; that is fragile. Procgen Mansion, Taverns and Castle in
  the Mist have no usable data export.
- **Terms.** The itch.io pages of Dwellings, One Page Dungeon, Taverns, Procgen Mansion and
  Castle in the Mist say the plans or images may be used "as you like", commercially too, with
  attribution appreciated and not required. Nothing says anything about linking, automating,
  embedding, rate limits or redistributing the generator, its code or a copy of the data. See section 4.
- **Fit.** In our three sample cities, 98 to 99 percent of the buildings fit a plan of at most 11 by 11
  cells at a cell of about 3.5 map units, and a rasterised footprint covers the real one with a
  mean overlap of 0.88 to 0.89 (section 5). A plan cannot match slanted walls or the exact
  proportions; it can match "same rough shape, same relative size, entrance on the street side".
- **Recommendation.** Link, do not store. Compute a stable seed per building from the map's seed and the
  building's index, build a Dwellings URL (plus the footprint bit map) on demand, keep only a small
  recipe (about 100 bytes) for the places the lore names, and record the Dwellings version so a changed
  generator can be spotted. Everything in section 6 is cheap and offline except opening the link.

## 1. Which watabou tools make buildings or interiors

Official addresses come from `https://watabou.itch.io/` (the author's page list [live]) and
`https://watabou.github.io/` ("Procgen Arcana", footer "(c) 2022-2026 Oleg Dolya" [live]). The
`watabou.github.io` page links six generators: Realm, City, Village, Cave/Glade, Dungeon, Dwelling.
The others live only as itch.io pages, with an HTML5 build inside the page, apart from Procgen Mansion and
Taverns, which also have a bare page on `watabou.github.io` (both answered 200 [live]).

| Tool | Address | Version | What it draws | Fit to us |
|---|---|---|---|---|
| Dwellings | `https://watabou.github.io/dwellings/` (itch: `watabou.itch.io/dwellings`) | 1.4.2 [source] | "Tiny plans of tiny multi-storey houses" (itch text): floors with rooms, doors, windows, stairs, furniture, a basement, a roof, and an elevation view [live] | Main tool. Houses, workshops, inns, taverns, noble houses |
| One Page Dungeon | `https://watabou.github.io/one-page-dungeon/` | 1.2.7 | A one-page dungeon map with title, story and numbered notes [live] | Temples, crypts, vaults, prisons; poor for ordinary buildings |
| Procgen Mansion | `https://watabou.github.io/mansion/` (also itch) | 2.1.2 (devlog) | Mansion in 3D with a floor plan view | Noble estates, but see below |
| Taverns | `https://watabou.github.io/taverns/` (also itch) | 1.1.1 | Small taverns and inns, floor by floor | Taverns and inns, but see below |
| Castle in The Mist | `watabou.itch.io/castle-in-the-mist` (itch only) | none listed ("Prototype") | A castle in 3D with a "ground plans" update (Jun 2023) | Not usable: no parameters, no export |
| Fantasy Manor, Winter Mansion, The Haunting of... | itch only | not read | Plans of manors and a haunted house (itch list text only) | Not read |
| Neighbourhood, Urban Places | itch only | not read | Streets, buildings, squares; a larger scale than one building | Not read; they draw blocks, not one building |
| City Viewer, Toy Town | itch only | not read | 3D viewers of cities made by the city generator | Not plans |

Facts from the scripts [source]:

- **Procgen Mansion** reads `seed`, `size` (1 to 3), `w`, `h`, `plan` (a footprint bit map, like Dwellings), `doors`,
  `towers`, `obranching`, `omdepth`, `omheight` and `mode` (`3d` or `plan`). Exports: OBJ, PNG, SVG. No JSON.
  It was **not run**, so the parameters are read, not seen.
- **Taverns** reads no `seed` or `tags` from the URL (its URL helper exists but the only keys the code
  asks it for are display ones) [source]; its itch page lists only Enter to generate and no parameters. So a Taverns plan **cannot be reproduced from a link** [inferred from source and the page]. Exports: PNG and SVG of one floor or the whole tavern
  (itch page). The same shapes are available through `rooms=tavern` in Dwellings, which does take a seed [live].
- **Castle in The Mist**: no parameters, no export listed, no download ("no" when asked, per the page).

The Azgaar generator already builds a Dwellings link (`createWatabouDwellingLinks`, section 6.3 of
`AZGAAR_STUDY.md`) with `pop`, `name` and `tags`. Dwellings reads **neither `pop` nor a non-empty `name` for
generation**: the only keys the script asks for are `rooms seed tags floors plan w h entrance name view`
[source]. `pop` is ignored and `name` is only a title. The `tags` it sends (`small`, `low`, `tall`, `large`) are all valid.

## 2. URL parameters, and what was tested

### 2.1 Dwellings

All read by `Blueprint.fromURL` and `URLState` in `Dwellings.js` [source]:

| Parameter | Meaning | Notes |
|---|---|---|
| `seed` | whole number (read with `parseInt`) | If there is no `seed`, no `tags` and no `floors`, the page makes a random house. Page updates the address bar with the seed it used [live] |
| `tags` | comma list | 16 known tags: `small medium large square low tall slab mechanical organic hallways spiral basement stairwell blank transparent generic`. Meanings are in the script, see below |
| `floors` | whole number | Number of floors; `0` or absent means "let the generator choose" |
| `rooms` | `gothic` or `tavern` | Anything else is the regular set |
| `plan` | footprint bit map | Needs `w` and `h`; see 2.3 |
| `w`, `h` | size in cells of that bit map | The code accepts at most 11 for each (`ta.MAX_SIZE = 11`); beyond that it ignores `plan` and draws its own shape [source] |
| `entrance` | one door edge on the footprint | Four hex digits, the grid coordinates of the two ends of the edge [source]; not tested |
| `name` | text | A title only (shown briefly and used for the export file name) [live: the generated name `swamp_residence` was the file name; a given `name` was in the URL, not tested for the file] |
| `view` | `plan` or `elevation` | Sets the starting view |

Meaning of tags (the script's own text [source]): `small`, `medium`, `large` size the ground floor
(`small` is 10 to 16 cells, `medium` 16 to 24, `large` 24 to 34, from the shape function); `square` rectangular ground plan;
`low` and `tall` few or many floors; `slab` all floors the same shape; `mechanical` inner walls bisect the outer shape;
`organic` inner walls follow it; `hallways` more corridors; `spiral` spiral staircase; `stairwell` stairs one above
the other; `basement` a cellar floor; `blank` and `transparent` fewest and most windows; `generic` no special rooms.
Tags of one kind exclude each other (`small` removes `large`).

Tests [live]. Same page, headless Edge, 1000 by 800 window:

1. `?seed=1341473638&tags=large,slab` loaded twice, in separate browser sessions: **the two screenshots are byte for
   byte identical** (same MD5). Same URL gives the same plan.
2. `seed=1341473639`, same tags: different plan. The seed matters.
3. `seed=1341473638&tags=small`: a different, smaller footprint and room set. Tags matter.
4. `tags=small&floors=3`: the floor tabs show a basement `B`, `GF`, `1F`, `2F` and roof `R`; with no `floors`
   there were two floors and a roof. `floors` changes the result.
5. `rooms=tavern` and `rooms=gothic` with the same seed and tags: **the same footprint, the same walls**, but
   other room names and furniture (tavern: "Common room", "Kitchen"; gothic: "Grand foyer", "Anatomical theatre", "Fencing room", "Ritual
   room"). The room pools, read from the page's console messages, are: regular house, special rooms drawn from study,
   library, workshop, laboratory, observatory, greenhouse, chapel, studio, trophy, armoury, lookout, vault, passage; tavern: common
   room, guest room, kitchen, cellar, dormitory, hall, office; gothic: a long list with anatomical theatre,
   attic, ballroom, banquet hall, bathroom, cellar, conservatory, crypt, dungeon, fencing room, gallery, grand foyer, hall of armour and more.
6. Custom footprint, see 2.3.

Not tested: `entrance`, `view`, `name` in a file name, other tags one by one, seeds above 2^31, other versions.
A seed is run through a multiplicative generator modulo 2147483647, so any seed from 1 to 2147483646 is sound; `0` is "no seed" and a
13-digit seed such as Azgaar's loses precision in the multiplication, though it stays deterministic [inferred].

### 2.2 One Page Dungeon

Read by `Blueprint.fromURL` in `Dungeon.js` [source]: `seed`, `tags` (comma list), `name` (URL-encoded), `export`. The itch page's own example is
`?seed=1302341703&tags=large,winding` (the page text). The author also says a `notes` parameter "is not
currently supported", and "it is not possible to request a specific number of rooms", so size goes by
tags (`small`, `medium`, `large`) (comment, as returned by the fetch tool).

`export` takes `json`, `md`, `png`, `svg`, `vox` [source], and downloads the file as the page opens [live: `json` and `md`]. This is
the same device `fantasy-city fetch` already uses for the city generator, on the same host.

30 public tags [source]: `chaotic ordered winding compact cramped spacious large small medium string flat deep
secret "no secrets" treasure dangerous round square colonnades dry wet flooded temple tomb dwelling crumbling multi-level single-level backdoor "no backdoor"`.
`temple` adds altars, `tomb` coffins, `dwelling` "a throne at the last room, more wells and tapestries". A word in the title can also
set tags (`chapel` gives small, compact, temple; `house` gives small, compact, square, secret, dwelling) [source, `assets/tags.txt`].

Tests [live]: `seed=1302341703&tags=large,winding` gave "Labyrinth of the Moon God" in both the JSON run and the
Markdown run (same seed, same title); `tags=small,temple` with the same seed gave "House of the Diamond Queen",
8 rectangles instead of 214. Seed and tags both matter.

### 2.3 The footprint parameter (Dwellings), tested

`plan` is a bit map, row by row, left to right, four cells per hexadecimal digit with the lowest bit first
(`encodeBitmap` and `fromCode` [source]). `w` and `h` say the width and height. Our test footprint was an L: 8 cells wide, 4 high,
top two rows full, bottom two rows only the left 4 cells, which is `FFFFF0F0`. Link:
`?seed=7&tags=low&plan=FFFFF0F0&w=8&h=4&name=Test+House`. The page drew **exactly that L**, 24 cells, with
rooms inside it (bedroom, room, living room, bathroom, laboratory) [live; screenshot kept]. So a footprint can be
specified from outside, which no other tool here allows. The in-page "Blueprint" editor writes the same
three parameters [source].

### 2.4 Parameters that do not exist

No tool takes a building type, a name for the owner, a number of rooms, a size in metres, or a population.
Dwellings and One Page Dungeon take only the parameters above; Azgaar's `pop` and an empty `name` are ignored by Dwellings [source].

## 3. Exports

Saved to `S\plans\` (outside the repository) [live]. All from `seed=1341473638&tags=large,slab` in Dwellings and
`seed=1302341703&tags=large,winding` in One Page Dungeon.

| File | Tool | Size | What it is |
|---|---|---|---|
| `dwellings-sample.json` | Dwellings, menu Export, as JSON | 24 KB | Every floor of the house: data |
| `dwellings-sample-floor2.svg` | Dwellings, Export, as SVG | 232 KB | One floor as vectors, 1300 by 1200 units |
| `dwellings-sample-floor3.png` | Dwellings, Export, as PNG | 2.1 MB | One floor, 2600 by 2400 pixels |
| `one-page-dungeon-sample.json` | One Page Dungeon, `export=json` | 12.6 KB | The whole dungeon: data |
| `one-page-dungeon-sample.md` | One Page Dungeon, `export=md` | 0.7 KB | Title, story, numbered notes, and the link |
| `dwellings-screenshot-large-slab.png`, `dwellings-screenshot-custom-L-plan.png` | screenshots | | what the page shows |

The SVG and PNG are of the floor that was on screen when they were exported (my keystrokes to open the menu moved the floor tab on; the file names say which floor).

### 3.1 Dwellings JSON (menu only)

Menu: right-click, Export, "as JSON" (also "as PNG", "as SVG", "Advanced..." for several floors at once) [live].
The menu is drawn inside the canvas, so a program has to move the pointer over "Export" and press the right-arrow key before the
sub-menu opens; this worked in headless Edge only that way [live]. The URL has no export parameter [source].
The 1.4.0 devlog entry is called "JSON export and improved stairs"; the author's comments say the data is
"only useful for those who want to import these plans into their own tools" and that **there is no import**.

Structure (keys seen in the real file [live]):

```
{ floors: [ { level, rooms: [ { name?, cells: [ {i, j}, ... ] } ],
              doors:   [ { edge: { cell: {i, j}, dir: "n|s|e|w" }, type?: "REGULAR" } ],
              windows: [ { cell: {i, j}, dir } ],
              stairs:  [ { cell: {i, j}, dir, up: true|false } ] } ],
  exit:   { cell: {i, j}, dir },     // the street door
  spiral: { cell: {i, j}, dir } }    // only with a spiral stair
```

In the sample, five floors: levels 0 to 3 and -1 (the cellar), 5 to 7 rooms each, GF with 29 cells in a 6 by 7
box, named rooms such as Kitchen, Stairhall, Living room, Study, Bedroom, Library, Bathroom, Cellar, Storage, Corridor; some rooms have no name.
Cells are grid positions, not metres: **there is no scale**. The file has **no seed, no tags, no version and no name**, so it is
not self-describing; keep the recipe next to it. Furniture is not in the JSON.

### 3.2 One Page Dungeon JSON and Markdown (by URL)

JSON keys [live]: `version` ("1.2.7"), `title`, `story`, `rects` (rooms: `x, y, w, h`, 214 in the sample), `doors`
(`x, y, dir {x,y}, type`), `notes` (`text`, `ref`, `pos`), `columns`, `water`. Markdown is a title, the story in italics, the numbered
notes, and the permalink. Unlike Dwellings, this file carries its own version.
The notes are generated text (monsters, loot), usable as ideas for a place.

### 3.3 Not exported by either

Elevation views, 3D: Procgen Mansion exports OBJ, PNG, SVG; Taverns PNG and SVG; Castle in The Mist nothing. I did not run those exports.

## 4. Terms of use

The quotes for Dwellings and One Page Dungeon were checked against the raw pages on 2026-12-21. The others were read through a summarising fetch tool; check them before relying on the wording.

- Dwellings (`https://watabou.itch.io/dwellings`): "You can use plans created by the generator as you like: copy, modify, include in your commercial rpg adventures etc." and "Attribution is appreciated, but not required."
- One Page Dungeon (`https://watabou.itch.io/one-page-dungeon`): "You can use images created by the generator as you like: copy, modify, include in your commercial rpg adventures etc."
- Taverns (`https://watabou.itch.io/taverns`): the same sentence, for "plans". Procgen Mansion
  (`https://watabou.itch.io/procgen-mansion`) and Castle in The Mist (`https://watabou.itch.io/castle-in-the-mist`): the same, for "images"; the Mansion page adds that the generator itself is not covered and that permission for it depends on the use (as summarised; check).
- Each page asks the reader to consider supporting the project on Patreon.
- On automation, the author's comment on One Page Dungeon: an API is not possible "since all my generators are purely client-side applications" (as returned by the fetch tool). On Dwellings, the author gave a link with `seed` and `tags` to a user asking how to share a house.
- The root page `https://watabou.github.io/` carries only "(c) 2022-2026 Oleg Dolya".

**Not stated anywhere I read:**

- Any licence for the **code** of the generators, which is served as readable JavaScript. No licence file or notice was seen. Do not copy it; we do not.
- Whether a **link** to a generated plan, or **opening it automatically** in a headless browser, or **embedding** it in a frame, is welcome. Nothing forbids it; nothing allows it. `robots.txt` does not exist.
- Any limit on requests. Plan loading is client-side, so each load fetches a 1.3 MB script from GitHub Pages (Dwellings) or 1.2 MB (One Page Dungeon); on-demand use is gentle, bulk use is not.
- Whether the **JSON** counts as "plans created by the generator". It is the same plan in data form, and the author calls it meant for "their own tools", but the sentence says "plans" and "images".
- Redistribution of a **collection** of plans, or of our own code that talks to the generator.

Reading of this for us [inferred, not legal advice]: using the plans in our output is clearly allowed; linking to the
generator is the natural thing and the same as Azgaar does; keeping a **recipe** (seed and tags) is only our own data. Committing
exports is not needed and this study commits none. Print a credit line such as "Plans: Dwellings by Oleg Dolya (watabou)" although not required.
An explicit answer from the author would settle automation and embedding; this study contacts nobody.

## 5. Fit to our data

Method: from `data/samples/` (watabou city exports, generator 0.11.5), every building polygon (`buildings`
MultiPolygon) [live, computed]. Units are watabou's map units; the map says a road is 8 units wide
(`roadWidth` 8), so units are probably close to metres, but **the file does not say** [inferred].

| | Underhill | Moonlight | Greenway Wharf |
|---|---|---|---|
| Buildings | 4,861 | 622 | 573 |
| Area p10 / median / p90 (units squared) | 153 / 274 / 494 | 151 / 241 / 378 | 143 / 243 / 417 |
| Smallest / largest | 53 / 2,572 | 76 / 2,887 | 81 / 2,683 |
| Corners: 4 / 5 / 6 / 7 or more | 75% / 19% / 4% / 2% | 68% / 17% / 9% / 6% | 62% / 21% / 10% / 7% |
| All corners within 12 degrees of right angles | 76% (sample) | 60% | 57% |
| Rectangularity (area / smallest bounding rectangle) median | 0.97 | 0.93 | 0.92 |
| Long side p10 / median / p90 | 15.6 / 21.0 / 29.2 | 15.6 / 20.3 / 26.3 | 14.8 / 20.3 / 28.6 |
| Short side p10 / median / p90 | 9.5 / 14.1 / 20.0 | 9.6 / 13.6 / 18.1 | 9.4 / 13.5 / 19.2 |
| Aspect (long/short) median / p90 | 1.5 / 2.2 | 1.5 / 2.3 | 1.5 / 2.2 |
| City size in the profile | 5,000 people | 2,000 | 1,800 |

Types in the profile: Underhill has 24 noble estates, 123 merchant houses, 557 workshops, 4,068 common
houses, and 12 temples, 15 taverns, 14 inns, 18 markets, 18 guardhouses, 12 administrative buildings (89 public
buildings). Moonlight has 1 temple, 2 taverns, 4 inns, 5 markets, 3 guardhouses, 1 administrative; Greenway Wharf 2, 3, 3, 2, 3, 4.
So **a city has thousands of buildings but only tens of named public ones**, which is what makes on-demand plans workable.

What the tool can draw: a footprint of one connected shape made of whole cells on a grid of up to 11 by 11 [source], either generated
(`small` 10 to 16 cells, `medium` 16 to 24, `large` 24 to 34, polyomino shapes or, with `square`, a rectangle of 2 to 8 by 2 to 8 cells) or supplied. Every
Dwellings wall is along the grid, so **all corners are right angles**.

Experiment [live data, my own script]: for each building, take its smallest bounding rectangle, lay a grid on it with one
cell of about 3.5 units (the side is the square root of the city's median area divided by 20, so a median building is about 20
cells, to sit between `medium` and `large`), keep the cells that are at least half inside, and measure the overlap with the real
outline (intersection over union, best of four grid offsets). Underhill: 600 buildings picked at random;
the other two: all of them.

| | Underhill | Moonlight | Greenway Wharf |
|---|---|---|---|
| Cell side (units) | 3.7 | 3.5 | 3.5 |
| Cells per building p10 / median / p90 | 10 / 20 / 40 | 12 / 20 / 31 | 12 / 20 / 34 |
| Fits 11 by 11 | 98.2% | 98.9% | 97.7% |
| Overlap p10 / median / p90 | 0.81 / 0.90 / 0.97 | 0.81 / 0.89 / 0.96 | 0.81 / 0.88 / 0.95 |
| Mean overlap | 0.89 | 0.89 | 0.88 |

**Can a plan match a given footprint? Not exactly; close in shape and relative size.** What it keeps: the overall outline, the L and
T shapes, the relative sizes of buildings, the orientation of the long side. What it loses: non-right angles (24 to 43 percent of buildings have at least one),
the fine proportions (the grid rounds to a third of a cell), the real size in metres (no scale in the tool), and the 1 to 3 percent of buildings that are larger than
11 cells on a side, which would have to be shrunk. The plan is also drawn upright on the grid, so the entrance
has to be given with `entrance` if it should face the street [source, not tested]; otherwise the street door is somewhere on the outline.
Cell size is my assumption; the tool's own scale is not stated, so the median-area rule only keeps buildings in proportion
to each other **inside one city** and not between cities.

How close if we do not match the footprint at all: use `tags` only (`small`, `medium`, `large`, `square`). The generated shape
then has no relation to the building on the map [live: footprints changed with the seed].

## 6. Proposal

### 6.1 Stable identity of a building

A building of a watabou map has **no id in the file**: `buildings` is a list of polygons without properties, and our code calls the n-th one
`building_n` (`CityAnalyzer.getBuildings`). The order is that of watabou's export, so it is stable for the same URL and the same generator
version, which `fantasy-city fetch` already records (`source.version`) [source]. Its **type** is not in the file; our classifier
draws it from the seed it is given and the district, so type depends on our seed and the identity does not.

- Identity: the map's seed text and the index: `building:<mapSeed>:<index>`. The map seed is the URL's `seed` when there is a URL (Azgaar burgs give 13 digits), otherwise the profile's seed, as `profileSeed` does today.
- Plan seed: `1 + fnv1a("<identity>") mod 2147483646` (the 32-bit FNV-1a hash already in `typescript/src/watabou/url.ts`). That is a whole number from 1 to 2147483646, which Dwellings reads safely (section 2.1).
- Do not derive the plan seed from the classified type or the profile seed, so that re-rolling types does not reshuffle floors.
  The type only chooses tags, so changing a building's type changes the look of its plan and not its seed.

### 6.2 Tool and tags by type

Proposal [inferred from the tag meanings and the tested room sets; only the tavern and gothic sets were looked at live]. All Dwellings unless noted.
`footprint` means the bit map of section 2.3 and 6.4 is also sent.

| Building type | Link | Why |
|---|---|---|
| `common_house` | `tags=small` or `medium`, `low`, `footprint`; 1 to 2 floors | Plain houses |
| `tenement` | `medium,tall,slab,stairwell`, `footprint` | Same plan on each floor, stairs in a stack, like flats |
| `craftsman_workshop` | `medium,low` (no `generic`), `footprint` | A workshop room appears at random among the special rooms; cannot be forced |
| `merchant_house` | `medium,tall,basement`, `footprint` | A cellar for stock |
| `noble_estate` | `large,tall`, `rooms=gothic`, `footprint` | Ballroom, banquet hall, conservatory, crypt in the pool |
| `tavern`, `inn` | `rooms=tavern`, `medium` or `large` (inn: `tall`), `basement` | Common room, guest room, kitchen, cellar, dormitory |
| `temple` | One Page Dungeon `tags=small,temple,compact,single-level` (or `large,temple,ordered`) | The only tool with altars and a temple tag; it is a chambers map, not a church plan |
| `guardhouse`, `administrative` | `rooms=gothic` or regular with `generic` (no special rooms), `medium`, `footprint` | No barracks or office set exists; the plain house is the honest answer |
| `warehouse`, `mill`, `forge`, `market`, `other` | none by default | Dwellings has no big hall, mill wheel or forge. A market is open ground, not a plan |
| a cellar under any house | add `basement` | the `B` floor of Dwellings [live] |
| a castle | none | The only tool is 3D, with no parameters; Procgen Mansion is the closest and was not tested |

Floors: `floors` from the wealth and type (one to three) rather than leave it to chance; leave `tags` `low` or `tall` to the generator. This mapping is a decision for the owner (section 7).

### 6.3 How the household or business reaches the plan

(Built for the notable places in step 6 of 6.6; households are still to do.) Today the lore does not know a building. `NotablePlace` and `Household` (Python) carry only `district` (an index), and the profile carries
**counts per district**, not building ids. The TypeScript `Household` has `buildingId`, but that is not in the profile. Two things are needed:

1. **A concrete building for each place the lore names.** After the lore has placed a notable place in a district
   (`maps.places.place_in_districts`), pick the building: among the buildings of the matching type in that district,
   the one whose `fnv1a(identity of the place)` falls first. To do that the profile needs, per district, the list of indexes of its
   public buildings (temple, tavern, inn, market, guardhouse, administrative: 89 in Underhill). This is a small, optional addition to the
   profile (schema version bump, absent = today's behaviour).
2. **A household** of the census sits in a district today. It can get a building the same way (a common or craftsman house of the
   district, chosen by the household id), or none; only the "key characters" and the named places need it.

The plan then belongs to the building, and the lore says "the house on the corner (plan)". The lore text itself does not change, so
the generated output of a given seed stays as it is.

### 6.4 Plan by link, by stored data, or by recipe

| Option | What is kept | Cost | Problem |
|---|---|---|---|
| **A. Link only** | nothing; the URL is built from identity + type + footprint | zero storage; no browser; works for all thousands of buildings | the plan changes if watabou changes the generator and the link is not versioned [inferred; devlogs show updates, e.g. "Three generators have been updated" Feb 2025]; no data to search or index |
| **B. Recipe** (recommended) | per building: tool, seed, tags, floors, `plan`, `w`, `h`, `entrance`, generator version: about 100 bytes | tiny; the URL is rebuilt from it; the version lets us warn when it differs | still not data; opening needs the net |
| **C. Plan data** (JSON) | the full JSON of section 3 | 24 KB for one house of the sample (for 4,861 buildings, about 115 MB; for 30 named places, under 1 MB); and a browser automation that clicks through a menu | Dwellings gives data only through its menu [source, live]; fragile, may break with any UI change; the file has no version or seed so it must be wrapped; terms for data are not stated |

Recommendation: **B for the places the lore names, A for everything else**, and C only as an option for One Page Dungeon, whose `export=json` is in the URL like the city generator's.
A map's "attached" plan is then a sidecar file (below), not data inside watabou's own file.

Where it is kept: the city map is watabou's file and we do not write it; the profile is ours but is per city, small and checked
byte for byte by tests. Proposal: a **sidecar** `<city>.plans.json` (`planFormat: 1`, the map's seed and generator version, and a list of
recipes keyed by building index), written by a new command, with the profile unchanged apart from the optional public-building list above.

### 6.5 On demand

- Never generate in bulk. The plan of a building is a URL string made when asked: in the web page, a click on a building (or on a place in
  the lore) shows a card with type, district, occupants, and the link to the plan, opening in a new tab. The page does not load the
  generator itself. Embedding it in a frame was **not tested** (GitHub Pages sends no frame ban in the headers I saw, but the page's own
  rules about frames are unknown [inferred]); a link is the safe default.
- Building the URL costs microseconds and no request. A request to watabou happens only when a person opens the link, or when an
  optional command fetches One Page Dungeon JSON for one building.
- For anything fetched in a headless browser, reuse the pattern of `fantasy-city fetch`: one at a time, a pause between, only
  `watabou.github.io` allowed, a stop after three failures.

### 6.6 Implementation split

Steps 1 to 5 are built in `typescript/src/plans/` (see `typescript-cities.md`); the entrance edge is left as a TODO. Each step is one small branch, with tests, and none changes today's generated output.

1. **Identity (done).** `buildingId(mapSeed, index)` and `planSeed(...)` in `typescript/src/`, built on the existing `fnv1a`. Unit tests with fixed expected numbers.
2. **URL builders (done).** `dwellingsUrl(recipe)` and `onePageDungeonUrl(recipe)` (and a parser that refuses other hosts, as `parseWatabouUrl` does); golden URL tests. Includes the tag validation list of section 2.1 so a typo is caught.
3. **Type table (done).** The table of 6.2 as data with tests per building type; plus floors.
4. **Footprint to bit map (done).** `footprintToPlan(polygon, cellSize)`: oriented bounding rectangle, grid, half-cell rule, hexadecimal encoding, the 11 by 11 limit, entrance edge toward the nearest road. Tests with squares, an L, a rotated rectangle, and the three samples (fit rate at least 97 percent and mean overlap at least 0.85, as measured here).
5. **Sidecar command (done).** `fantasy-city plans <map> [--profile P] [--only-public] --output FILE`; writes recipes for the public buildings and any index asked for. Schema and a committed small example (our own synthetic one, not a watabou export).
6. **Profile and lore (done; households later).** Optional `publicBuildings` per district in the profile (`index`, `type`, `plan`), built by the same code as the `plans` command (`recipeOf`), so the two agree. Python (`maps/plans.py`) gives each notable place that stands in a district a building of a matching type, chosen by the SHA-256 of the place's identity (`place:<seed>:<kind>:<English name>`) and the building's index (the lowest wins, no random draw), never the same building for two places; the place gains `building` and `plan` in the JSON and a "Plan:" / "Plano:" line (a link in Markdown and HTML). No list (an older profile, a dice-rolled map, a world): nothing changes. Households get no building yet: that is a later step. The output of the three committed profiles changes on purpose (their profile now carries the list).
7. **Web page (done).** The page draws the map, so a click on any building (a transparent outline above the districts, one per classified building, numbered as the sidecar) opens a card: type, district, the notable place of the lore that stands there (read from the lore JSON `building` field), and "See the plan" / "Ver el plano" (`target="_blank"`, `rel="noopener noreferrer"`) with the credit line of decision 7. The URL comes from `recipeOf`, the same code as the sidecar and the profile; a market or any type with no tool shows the reason instead of a link. Esc or the close button closes it; buildings the lore names can be reached with the keyboard, the others by pointer. The lore in the report already carries its own plan links (step 6). Static, no new network call.
8. **Optional later.** One Page Dungeon JSON by the headless browser for temples, with a live test behind an environment flag like `FANTASY_CITY_LIVE`; a Dwellings JSON path only if the author adds a URL parameter.
9. **Check.** Before step 7 ships, a live test (flag-gated) opens a handful of recipe URLs and checks the page's console reports the same seed and tags, to catch a generator change.

## 7. Decisions for the repository owner

1. **Link, recipe or data?** **Taken: links only** (no plan data stored; a small recipe only for the places the lore names). Recommendation was: link for all buildings, recipe (about 100 bytes) for the named ones, no stored plan data in v1. Reason: Dwellings gives data only through a menu, and the terms for data are unstated.
2. **Where the plans live.** Recommendation: a sidecar `<city>.plans.json`, not a change to watabou's map file, and an optional public-building index in the profile.
3. **Which tools in v1.** Recommendation: Dwellings only (regular, tavern, gothic rooms). Add One Page Dungeon for temples after the terms question is settled. Leave out Procgen Mansion (not run), Taverns (no seed in the link), Castle in The Mist (no parameters).
4. **Match the footprint or only the size tags?** Recommendation: match it by the bit map (cheap, offline, mean overlap about 0.89), with a switch to turn it off. Risk: the bit map is a feature of the author's own editor; if the author changes its format the link breaks, so the recipe records the version.
5. **Cell size.** Recommendation: one cell size per city from its median building, so relative sizes hold, and say plainly that plans have no real scale. Confirm against what a cell means in Dwellings before printing a size in metres anywhere.
6. **Floors and wealth.** Recommendation: one floor for poor houses, two for common, three for merchants and nobles, via `floors`. This is a design choice of ours, not data from the map (every `Building` has `floors: 1` today).
7. **Terms.** Recommendation: rely on the stated "use as you like" for plans, link and do not host or mirror, add a credit line, commit no exports. Ask the author about automated fetching and embedding only if the owner wants to automate beyond opening a link; this study asked nobody.
8. **Version pinning.** Recommendation: record the Dwellings version in each recipe (read from the page on the optional live check) and warn when it moves, as profiles already record the city generator's version.
9. **Entrance toward the street.** Recommendation: yes, send `entrance` when the footprint is sent, once the edge encoding has been tested (not done here).
10. **Types without a good tool** (warehouse, mill, forge, market, castle). Recommendation: no plan, say so on the card. A plan that is a house with a mill's name is worse than none.

## Limits of this study

- Tested live: Dwellings parameters `seed`, `tags`, `floors`, `rooms`, `plan`/`w`/`h`; same-URL determinism (once, two sessions); JSON, SVG and
  PNG export of Dwellings through the menu; One Page Dungeon `seed`, `tags`, `export=json` and `export=md`.
- Read in source only: Dwellings `entrance`, `view`, `name`, the 11-cell limit, the tag list and meanings; One Page Dungeon tags and export list (`png`, `svg`, `vox` not run); Procgen Mansion and Taverns parameters and exports.
- Not run at all: Procgen Mansion, Taverns, Castle in The Mist, Fantasy Manor, Winter Mansion, The Haunting of..., Neighbourhood, Urban Places.
- Determinism was checked in one Edge version on one day; the same URL on another version of the generator may differ.
- The overlap numbers come from my own script on the three sample cities (Underhill sampled at 600 of 4,861); the cell size is an assumption.
- The terms were read on the raw pages for Dwellings and One Page Dungeon, and through a summarising fetch tool for the rest. Nothing here is legal advice.
