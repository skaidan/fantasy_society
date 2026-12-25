# Fantasy Society

Tools for generating fantasy worldbuilding material around cities made with
[watabou's Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator).
The repository holds two independent subprojects that share a `data/` folder.

```
data/         shared inputs and generated output
  ENCLAVE_ANALYSIS.md                notes on the source tables (documentation)
                                     (the source book, enclaves.md, is not distributed: see below)
  samples/                           example city exports (watabou JSON)
  enclave_lore/                      the place library the `lore` commands read (JSON)
python/       fantasy_lore: enclave settlement generator and place library
typescript/   city JSON parser, validator, building classifier, population distributor
web/          static page: upload a map and see it next to its lore
docs/         guides, roadmap and design notes
```

## Install

```bash
pip install fantasy-lore          # the fantasy-lore command (Python 3.10+)
npm install -g fantasy-society    # the fantasy-city command (Node 20+)
```

Not published yet: both packages are ready and wait for the first release
([docs/RELEASING.md](docs/RELEASING.md)). Until then, use a checkout as described below.

## Python (lore only)

Generates procedural settlements (trading posts, villages, villas, cities,
capitals, fortifications) and background lore for places. The dice tables are Open Game
Content (see [License](#license)).

```bash
cd python
pip install -e ".[dev]"
pytest
fantasy-lore generate --type CITY --seed 1234   # full report for one settlement
fantasy-lore lore stats                         # the place library (shops, services, worship)
fantasy-lore interactive                        # interactive generator menu
```

`--coherent` fixes odd combinations (a poor town with a bank, a fishing village in the desert); it is off by default.

Every settlement says which version of the lore made it (`"content": 1` in the JSON, `Content: 1`
next to the seed in the report), so a seed keeps giving the same settlement as the lore grows;
`--content N` asks for an older version.

All lore is produced in English and Spanish at the same time (`--lang en|es|both`, default `both`).

Guide: [docs/python-lore.md](docs/python-lore.md)

## TypeScript (cities only)

Parses and validates cities exported from the watabou generator, classifies
buildings and distributes a population across them.

```bash
cd typescript
npm install
npm test
```

A whole Azgaar world: `fantasy-city world map.json --profiles dir` writes one profile per burg (with
its nearest burgs; `--state` keeps one state), and `fantasy-lore world dir --output out` turns them
into one page per settlement, ties between neighbouring towns and an index
([docs/AZGAAR_MAPPINGS.md](docs/AZGAAR_MAPPINGS.md)).

Guide: [docs/typescript-cities.md](docs/typescript-cities.md). Export format:
[docs/JSON_SCHEMA.md](docs/JSON_SCHEMA.md).

## Web page

Online at https://skaidan.github.io/fantasy_society/ (published from `main` by
`.github/workflows/pages.yml`).

A static page that takes a watabou map and shows it next to its settlement, with Markdown,
HTML and JSON downloads. Python runs in the browser (Pyodide) and the map never leaves it.
See [web/README.md](web/README.md).

### Getting a watabou map without downloading it by hand

watabou has no API: its page makes the JSON export in the browser and saves it as a file. A page on
another site cannot read that file, so there are two ways to skip the "save, then choose the file"
step:

- **On the web page**, an optional userscript (Tampermonkey or Violentmonkey):
  [`web/userscript/fantasy-society-bridge.user.js`](web/userscript/fantasy-society-bridge.user.js).
  With it installed, "Fetch the JSON automatically" opens the map on watabou in a new tab and the JSON
  comes back to the page by itself. The script acts only in a tab the page opened and sends the file
  only to the page. Without it, the manual way works as before.
- **From the command line**, `fantasy-city fetch URL --output city.json` (or `fantasy-city world FILE
  --profiles DIR --fetch` for every city of an Azgaar world) opens the page in a headless Edge or
  Chrome. This needs the optional package `playwright-core`.

How the userscript works and what is fragile: [docs/WATABOU_BRIDGE_STUDY.md](docs/WATABOU_BRIDGE_STUDY.md).

## From a watabou URL to a report

```bash
fantasy-city profile --url "https://watabou.github.io/city-generator/?name=Underhill&population=5000&size=26&seed=12345" | fantasy-lore generate --profile - --format html > underhill.html
```

The map is produced by watabou's own public page and its `export=json` option, in a headless
Edge or Chrome; the same URL gives the same map for the same generator `version`, which the
profile keeps in `source.version`. Details: [docs/typescript-cities.md](docs/typescript-cities.md).

## Status

The city-to-enclave integration is implemented on both sides: the TypeScript package writes a
city profile and the Python package generates a settlement from it
([docs/INTEGRATION_DESIGN.md](docs/INTEGRATION_DESIGN.md)), whose lore describes each district.
The next steps are in [docs/LIVING_SETTLEMENTS.md](docs/LIVING_SETTLEMENTS.md).

End to end:

```bash
cd typescript && npm ci && npm run build && cd ..
node typescript/dist/cli.js profile data/samples/underhill.json --name Underhill --population 5000 --seed 12345 --output profile.json
cd python && pip install -e . && fantasy-lore generate --profile ../profile.json --format json
```

Or in one command line, piping the profile (`--profile -` reads it from standard input):

```bash
node typescript/dist/cli.js profile data/samples/underhill.json --name Underhill --population 5000 --seed 12345 | fantasy-lore generate --profile - --format lore
```

The source book of the tables is not part of the repository, and nothing needs it. The `lore` commands
read the place library from `enclave_lore.json`, which ships with the package
(`python/fantasy_lore/data/enclave_lore.json`; `data/enclave_lore/enclave_lore.json` is the same
file, and a test checks it).

To print or keep a settlement, write it as Markdown (with Obsidian front matter) or as one
self-contained HTML page; the content is that of `--format full`, and `--players` leaves out
the game master's truths:

```bash
fantasy-lore generate --type city --seed 42 --format markdown --output ciudad.md
fantasy-lore generate --type city --seed 42 --format html --lang es --output ciudad.html
```

The quality and architecture plan, and what was done in each phase, is in
[docs/ROADMAP.md](docs/ROADMAP.md). A study of what Azgaar's Fantasy Map Generator exports and what it can add to the lore:
[docs/AZGAAR_STUDY.md](docs/AZGAAR_STUDY.md).

## License

- The code is under the MIT License: [LICENSE](LICENSE).
- The dice tables of the settlement generator (the rolls, ranges, probabilities, modifiers
  and result labels in `python/fantasy_lore/tables.py`, and their Spanish labels in
  `translations_es.py`) are Open Game Content under the Open Game License 1.0a:
  [LICENSE-OGL.txt](LICENSE-OGL.txt) has the designation, the license and its copyright
  notice. Nothing else in the repository is Open Game Content.
