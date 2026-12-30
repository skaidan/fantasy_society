# Web page: map to lore

A static page. Choose a watabou city export (or one of the three samples), set the name,
population, seed and language, press Generate, and read the settlement next to its map.
The Markdown, HTML and JSON downloads are the bytes that
`fantasy-city profile ... | fantasy-lore generate --profile - --format X --lang L` writes.
Two more downloads, "Obsidian vault (.zip)" and "Foundry VTT journal (.zip)", are zips of the
files that `generate --format obsidian|foundry --output DIR` writes for the same options (see
"Obsidian and Foundry downloads").

Online at https://skaidan.github.io/fantasy_society/. The workflow
`.github/workflows/pages.yml` builds this folder and publishes `dist/` on GitHub Pages each
time `main` changes the page, the city library, the Python package or the samples.

## A watabou URL

The "watabou URL" field takes the address of a map at
`https://watabou.github.io/city-generator/`. When it is valid (the same parser as
`fantasy-city`, so the same messages when it is not) the name, population and seed of the form
are taken from it, and a button opens the address with `export=json` in a new tab
(`rel="noopener noreferrer"`): watabou's own page downloads the JSON export, and you choose that
file in the page. The page never fetches watabou itself.

For one click and no file to choose there is an optional **userscript**,
[`userscript/fantasy-society-bridge.user.js`](userscript/fantasy-society-bridge.user.js) (copied to
the built site; Tampermonkey or Violentmonkey offer to install it from the page's link). With it
installed, a second button, "Fetch the JSON automatically", opens the export in a tab named
`fantasy-society-bridge|<origin of the page>` and the script, which acts only in a tab with that
name, posts the JSON to this page, which feeds it through the same path as a chosen file. Without
the script the button times out after 60 s with a message; the manual way is unchanged. How it
works and what it checks: [docs/WATABOU_BRIDGE_STUDY.md](../docs/WATABOU_BRIDGE_STUDY.md).
`node tests/bridge-e2e.mjs` runs it end to end in a headless browser (3 loads of watabou). When a map file is used while a valid URL
is in the field, the profile built in the page carries `source` with that URL, so the report
shows a "Source" line. A map from a sample has no `source`. The URL needs a `size` parameter, as
copied from the generator, for the page to export.

## An Azgaar world

Choose "An Azgaar world" / "Un mundo de Azgaar" above the form to read a world of Azgaar's
Fantasy Map Generator instead of a city map:

1. Choose the file (or drop it on the page). The file types are the ones `fantasy-city world`
   reads, detected from the content: the `.map` save and the Full JSON export (the most
   detail: religion, biome, river, height and the exact map links), the Minimal JSON export
   (works, with no cell data), and a gzip of any of them (opened in the page with the browser's
   `DecompressionStream`, since the library gunzips with Node's zlib). A file that is not an
   Azgaar export, one over 64 MiB (also after unpacking) or one with no burgs is refused with a
   message in the page language; a large file shows what it is doing (reading, then "Preparing
   the burgs: 300 of 637").
2. Pick a burg: the list is grouped by state; the state select and the search box (name, kind
   such as city or village, state, or an id; accents and case ignored) narrow it. The list shows
   at most 400 burgs at a time. The check box "Only this state's world" is the command's
   `--state`: the ties and the nearby burgs then stay inside the state.
3. Press "Generate the lore". The language, players' copy, coherent and lore version options
   work as for a city. The map pane shows the world map (see "The world map"), and beside the
   lore a link opens the burg's map on watabou in a new tab (a city link for a city, a village
   link for a village, none for a fort). Nothing is fetched from watabou or Azgaar.
4. To see the burg's own map, download its JSON from watabou and load it with "Load its map
   (JSON)" beside the link (see "A burg's city map"). Once there is a report, choosing another
   burg (in the list, or with a click on the world map) shows that burg's report at once.

The page makes the profile of every burg with the same code as `fantasy-city world --profiles DIR`
(`readWorld`, `worldProfiles`, map-less: no map is fetched) and hands them to
`fantasy_lore.web.load_world`. `fantasy_lore.web.render_world` then gives the page that
`fantasy-lore world DIR --output OUT [--state S]` writes for the burg, with its ties and its
nearby burgs, byte for byte (the smoke test compares them). It does not run the whole world: the plan
of the ties is made from every profile, and only the burg and the towns it has ties with (four at
most) are generated (`world_run.burg_page`), so a burg of a world of 637 takes about as long as one
settlement. The page shows a copy without the links to the other files (there is no folder), while
the downloads are the bytes the command writes. The seed, name and population of a burg are the
world's: the fields of a city are hidden.

### The world map

The map pane shows the world as soon as the file is read, with the chosen burg marked and named.
It pans and zooms like a city map; choosing a burg centres on it, and a click near a burg (of the
states the filter shows) chooses it. Dots mark the burgs, coloured by state.

- A `.map` file holds Azgaar's own SVG drawing (record 5, `mapSvgOf` in the city library). The
  page shows it **only as an image** (a `blob:` address in an SVG `<image>`, allowed by `img-src`
  in the page's policy): an image runs no script and loads nothing from elsewhere, and its markup
  never enters the page. `src/worldMap.ts` sets its size to the map's, takes off the saved zoom
  and adds the few rules of Azgaar's stylesheet that the save lacks (coasts as lines, land colour
  only on land, centred names). Layers hidden in Azgaar stay hidden. Because it is an image, the
  map's web fonts, its texture and pattern files and its burg and anchor icons are not there.
- A JSON export has no drawing: the page draws the burgs on a plain ground.

### A burg's city map

The City Generator's and the Village Generator's JSON are read as the city mode reads them. The
profile is made as `fantasy-city world --fetch` makes one (`profileFromJson` with the burg's name,
people and seed and the world block, `src/burgMap.ts`), replaces that burg's profile
(`fantasy_lore.web.set_world_profile`), and the report is made again; the pane draws the city map,
with "World map / City map" to switch. The world stays loaded. The loaded maps are kept in memory
for the visit, marked in the burg list, and used by the downloads, the whole-world ones included.
A file named after another city is accepted, with a note (the export itself names no city); the
profile then has no "Source" link. A `.json` watabou export dropped on the page while a report is
shown is taken as that burg's map. The page never fetches watabou.

## Obsidian and Foundry downloads

`fantasy_lore.web.export_files` returns what `export.settlement_tree` gives (the files the command
writes into its folder) as JSON `{path: text}`; `src/zip.ts` zips them in the browser: a store-only
writer (no compression, no dependency) with CRC-32, UTF-8 names (flag bit 11) and the time fixed at
1980-01-01, so the same files always give the same zip. The files are saved as `<name>-obsidian.zip`
and `<name>-foundry.zip` (for a burg, `<its file name>-obsidian.zip`). The page's language is `en` or
`es`; `both` (`en/` and `es/` folders) is for the command line and the bridge.

**A burg of a world** is exported alone, as a settlement (`export_world_files`, option (a) of the
study): its notes link to one another and its ties with other towns are lines of text, made as in the
world run, not links, because the other towns are not in the zip. Exporting the burg with its tie
partners path-qualified, as `world --format obsidian` does, would mean running that command's two
passes on a subset and writing a state and an index that are not in the zip; the single-burg zip needs
no link that could dangle.

**The whole world, or one state**, has its own two buttons in the world picker, "World as an Obsidian
vault (.zip)" and "World as a Foundry VTT journal (.zip)" (and their Spanish names). With "All states"
chosen they hold every burg; with a state chosen, that state only (the line above the buttons says
which, and burgs with no state cannot be downloaded alone). The zip holds exactly the files that
`fantasy-lore world DIR --output OUT --format obsidian|foundry [--state S] [--players]` writes for the
same world, byte for byte (the page's language is `en` or `es`, so no `en/` and `es/` folders; the
Python test uses `--lang both` too). It is the command's own code: `world_export.world_steps` is the
command's run cut into steps (one per burg in each of its two passes, and one for the index), and
`export_world` just takes them all and writes to disk.

The page cannot run Python in a worker, so it takes the steps itself (`src/worldExport.ts`,
`fantasy_lore.web.start_world_export`, `step_world_export`, `cancel_world_export`): steps are taken
until 40 ms have passed, then the event loop gets a turn, so the page stays alive, shows "Generating
the burgs: 12 / 458" and "Writing the notes: 12 / 458", and the Cancel button stops the run (nothing is
downloaded). The files of each step are handed over at once and go into the zip (`ZipBuilder` in
`src/zip.ts`, which keeps each file's bytes once and gives the parts to a `Blob` without joining
them), so Python never holds the whole world and the page holds it once.

Measured on the 458-burg world of the owner (one state of it is a fraction): CPython 3.13 makes the
Obsidian vault in 41 s (8 241 files, 16 M characters, `--lang both` the same time) and the Foundry
journal in 42 s (21 M characters); Pyodide (Node) makes the vault in 65 s (about 1.6 times slower),
and no step takes more than 0.18 s, which is how long the page may stay still. A whole world takes
about a minute in the browser, so the page shows its progress and can be cancelled.

## Share and print

**A link.** The page writes its choice into the address hash (`#...`), never the query, so nothing
reaches a server. `src/share.ts` encodes and decodes it (pure, tested). Keys, in this order, each
only when it matters:

| key | value |
| --- | --- |
| `mode` | `world` (an Azgaar world; a city is the default and is not written) |
| `sample` | the id of a bundled map: `underhill`, `moonlight`, `greenway_wharf` |
| `seed`, `pop`, `name` | whole numbers and a short text (`pop` and `name` only when they are not the sample's own) |
| `lore` | the lore version, from 1 (the latest is the default and is not written) |
| `lang` | `en` or `es` |
| `players`, `coherent` | `1` when on |
| `url` | the watabou URL, when it was entered and the parser accepts it |
| `burg`, `state` | a world: the burg's id and the name of the state its list is narrowed to |

Example: `#sample=moonlight&seed=77&lore=18&lang=es&players=1`.

Opening a link restores the form. A link to a bundled map (`sample=`) also generates the same
settlement at once. A link without `sample` (the map was a file or a URL) fills the form and says
that the map file is missing: a file from your computer cannot travel in a link, and neither can a
world file. A world link selects the state and the burg once the same world file is chosen again.
Values are parsed strictly (whole numbers only, `lang` and the flags exactly, a watabou URL only if
`parseWatabouUrl` accepts it, a text at most 80 characters with no control character); an unknown
key, a repeated key or an invalid value is ignored and the default stays. A value only sets a form
field, never markup: no code of the page writes HTML from it (a test reads the sources for that).
A lore version waits until Python has said which versions exist, and falls back to the latest if
there is none such.

The hash is replaced as the form changes (`history.replaceState`: the history is not filled).
"Copy link" uses the Clipboard API; if the browser refuses, the link is shown in a field, selected,
with a message to press Ctrl+C. The same text is kept in `localStorage` (settings only, never a map
or a world) and restored when the page opens without a hash; a link wins over it. "Reset" clears
it, empties the hash and reloads the page.

**Print.** "Print" calls `window.print()` (so does Ctrl+P). Just before the browser prints
(`beforeprint`), `src/printSheet.ts` parses the report's `srcdoc` (parsing runs nothing), takes out
scripts, frames and event attributes, and puts it in `#print-sheet` after a copy of the map's SVG
(city mode); `afterprint` removes it. `@media print` in `style.css` shows only that sheet: no
controls, buttons, file inputs, cards or compass; the colours are the light ones whatever the page
shows; the text is black on white at 11.5 pt; links show no address and no underline; a heading
never ends a page; a map is as wide as the page and not taller than 55% of it. What the page shows is what
prints: with the players' view on, the players' version.

## Privacy

Nothing is uploaded. The map is read in the browser, the profile is built in the browser and
the lore is generated in the browser. The only requests the page makes are for its own files
and for Pyodide, from the jsDelivr CDN (the page has no analytics and no font service: its two typefaces are files in `fonts/`).

## Build and serve

```bash
cd web
npm install
npm run build      # writes web/dist/ (git-ignored)
npm run serve      # http://127.0.0.1:8000/ (any static server works: python -m http.server -d dist)
```

The page needs `http://`, not `file://`, to load its files.

## Checks

```bash
npm test               # jest: map geometry, zoom maths, page labels, report style, the profile pipeline, world files and the burg list
npm run typecheck
npm run lint
npm run format:check
npm run smoke          # Pyodide in Node: the bridge against the real command line (run build first)
```

The smoke test runs `python -m fantasy_lore` from `../python` (set `PYTHON` to choose the
interpreter) and compares it with what the zipped package prints in Pyodide.

## How it works

- `src/main.ts` is the page. `src/pipeline.ts` parses the export and builds the city profile
  with the TypeScript library in `../typescript/src` (it is imported, not copied).
  The tests check the profiles are the committed ones, byte for byte.
- Click a building to see its card (`src/planCard.ts`, no DOM): type, district, the notable place
  of the lore that stands there, and a "See the plan" link. The buildings are classified in the page
  with the profile's seed (the same classifier as `fantasy-city profile`), so a building's index is
  the one in `fantasy-city plans` and in the lore's `building`, and the URL is made by `recipeOf`,
  the same code as the sidecar and the profile: the three agree. The link opens watabou's
  Dwellings (or One Page Dungeon for a temple) in a new tab only when you click it
  (`rel="noopener noreferrer"`); the page fetches nothing from watabou. A market, or a type with no
  tool, says why on the card. Escape or the close button closes the card; the buildings that
  the lore names are reachable with Tab, the rest by pointer. The card carries a credit line for
  watabou's generators.
- `src/mapModel.ts` turns the export into plain data (paths, labels, a fitted view box) and has
  no DOM; `src/svgView.ts` draws it with `createElementNS` and `textContent`. Text from the file
  is never parsed as markup.
- `build.mjs` bundles the page with esbuild and packs `python/fantasy_lore/**/*.py` (sources
  only) into `dist/fantasy_lore.zip`.
- The page loads Pyodide the first time you press Generate (a few seconds, then cached by the
  browser), unpacks the zip and calls `fantasy_lore.web.render`. That function runs the
  `generate --profile -` command itself, so its output and its error messages are the command
  line's.
- `src/worldExport.ts` (no DOM) takes the steps of a whole-world download, with the progress, the
  turns for the page and the cancel as hooks (tested with a fake engine).
- `src/worldFile.ts` (no DOM) reads an Azgaar file and makes the profile files; `src/worldList.ts`
  (no DOM) groups, filters and searches the burgs and checks the burg's map link (https, and
  watabou's host for the links the library writes). `src/main.ts` holds the mode and the pickers.
- The "Coherent settlement" checkbox is the command's `--coherent` (see
  [Coherence rules](../docs/python-lore.md#coherence-rules-phase-8)); the bridge passes it on.
- Changing the language or the players' copy renders again from the same profile and seed: the
  settlement does not change. The coherent option changes the settlement the way the command
  does (same seed, a few fields fixed).
- The "Lore version" select is the command's `--content N`: "Latest (16)" (the default, nothing
  sent) and then every version from 1 to the latest with a short label of what it added, in the page
  language. The number of the latest version and the labels come from Python at run time
  (`fantasy_lore.web.content_versions`, labels in `python/fantasy_lore/content_labels.py`, which a
  test keeps in step with `CONTENT_VERSION`), so the page starts Python when it opens to fill the
  list. A change renders again from the same profile and seed, as the coherent option does. The page
  keeps its last choice, the version included (see "Share and print"). The report
  and the downloads say the version (`Content: 1` next to the seed, `"content": 1` in the JSON). See
  [The content version](../docs/python-lore.md#the-content-version).
- The report is shown in `<iframe sandbox srcdoc>` with an empty `sandbox`: no scripts and no
  same origin. A browser prints an iframe at the size of its box, so the page prints the report
  from a copy it makes for the occasion (see "Share and print").

## The design

The page is a map sheet with its gazetteer: the map is the page and the controls serve it.

- **First view:** a sample city is drawn at once (drawing needs no Python) with the form beside
  it. Choosing a file, a sample or a watabou URL redraws the map straight away.
- **After Generate (wide screens):** the map fills the left pane; the right pane has a summary
  line (name, population, seed, language) with an Edit button, the downloads, and the report,
  which scrolls on its own. Edit swaps the report for the form until you press Generate. At
  820px or less it is one column: map, controls, report; touch targets are 44px.
- **Map:** wheel or pinch to zoom, drag to pan, and the +, - and fit buttons. With the keyboard:
  arrows, plus, minus and 0 when the map has focus. Hovering, focusing (Tab) or tapping a
  district opens a card with its name, type, wealth and population, so districts whose label was
  dropped are reachable too. North is always up: the compass only says so. The maths of the view
  is in `src/mapView.ts` (no DOM, tested); `src/mapPane.ts` listens to the pointer and keyboard.
- **Colours:** one set of CSS variables in `style.css` (`:root`, and the same names under
  `prefers-color-scheme: dark`) serves the page and the map: sea, land, sheet, ink and madder.
  The report (see below) takes the same values; a test checks the two copies agree.
- **Type:** Alegreya for the title, the names on the map and the report; Alegreya Sans for the
  controls. Both are SIL OFL, from the pinned `@fontsource/alegreya` and
  `@fontsource/alegreya-sans` dev dependencies. `build.mjs` copies the woff2 files that
  `style.css` names (latin and latin-ext, only the weights used) into `dist/fonts/`, with the
  licence texts. The CSP needs no change: `default-src 'self'` covers fonts.
- **The report:** it is still the exported HTML in the sandboxed iframe. `src/reportStyle.ts`
  adds a stylesheet to the copy shown in the page (page colours, Alegreya, and the title hidden
  because the summary line already names the settlement). The downloads are the exported bytes,
  not that copy. A sandboxed frame has an opaque origin, so its font files need CORS:
  GitHub Pages sends `Access-Control-Allow-Origin: *`, and `serve.mjs` does the same. Without
  it the report falls back to Georgia.
## Pyodide version

One constant, `PYODIDE_VERSION` in `src/config.ts`, names the release loaded from the CDN.
The `pyodide` dev dependency in `package.json` must be the same version (the smoke test
checks it).

## Content Security Policy

`index.html` has a CSP `<meta>`: scripts only from the page and jsDelivr, with
`'wasm-unsafe-eval'` for Pyodide's WebAssembly. `style-src` has `'unsafe-inline'` because the
report iframe (`srcdoc`) inherits the policy and the exported HTML has its own `<style>`.
