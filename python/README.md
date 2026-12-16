# fantasy-lore

Procedural fantasy settlements and their background lore, in English and Spanish at the same
time. Trading posts, villages, villas, cities, capitals and fortifications, with districts,
notable places, people, factions and rumours. Every result is reproducible from a seed.

It has no dependencies and needs Python 3.10 or newer.

## Install

```bash
pip install fantasy-lore
```

## Use

```bash
fantasy-lore generate --type CITY --seed 42                    # full report, English then Spanish
fantasy-lore generate --type VILLAGE --seed 7 --format json    # the same data as JSON
fantasy-lore generate --type CITY --seed 42 --format html --lang es -o ciudad.html   # printable page
```

A city drawn with watabou's Medieval Fantasy City Generator can decide the districts, the
worship places and more. Turn its JSON export into a profile with the `fantasy-city` npm
package (`npm install -g fantasy-society`) and pipe it in:

```bash
fantasy-city profile city.json --name Underhill --population 5000 --seed 12345 | fantasy-lore generate --profile - --format markdown
```

`--coherent` fixes odd combinations (a poor town with a bank); `--players` leaves the secrets
out of a copy for the players.

## The lore commands need your own data

`fantasy-lore lore ...` builds a place library from two files, `enclaves.md` and
`ENCLAVE_ANALYSIS.md`. The source book is not distributed, so these commands only work when you
point them at a folder with your own copy: `--data-dir PATH` or the `FANTASY_LORE_DATA_DIR`
environment variable. Without it they stop with a clear "file not found" message. `generate`
needs no data files.

## Links

- Try it in the browser (your map never leaves the page): https://skaidan.github.io/fantasy_society/
- Repository and guides: https://github.com/skaidan/fantasy_society ([Python guide](https://github.com/skaidan/fantasy_society/blob/main/docs/python-lore.md))

## License

The code is MIT. The dice tables are Open Game Content under the Open Game License 1.0a. Both
licenses ship with the package: `LICENSE` and `LICENSE-OGL.txt`.
