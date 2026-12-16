# fantasy-society

Parse a city exported from watabou's [Medieval Fantasy City Generator](https://watabou.itch.io/medieval-fantasy-city-generator),
classify its buildings, distribute a population across them, and write a **city profile**: a small
JSON file that the Python package [`fantasy-lore`](https://pypi.org/project/fantasy-lore/) turns
into a settlement with lore, in English and Spanish.

Needs Node 20 or newer. Written in TypeScript; the types are included.

## Install

```bash
npm install -g fantasy-society     # the fantasy-city command
npm install fantasy-society        # or as a library
```

## Command line

```bash
fantasy-city profile city.json --name Underhill --population 5000 --seed 12345 > underhill.json
fantasy-city profile city.json --name Underhill --population 5000 --seed 12345 | fantasy-lore generate --profile - --format markdown
```

### From a watabou URL

```bash
fantasy-city fetch "https://watabou.github.io/city-generator/?size=26&seed=1" --output city.json
fantasy-city profile --url "https://watabou.github.io/city-generator/?name=Underhill&population=5000&size=26&seed=12345" | fantasy-lore generate --profile - --format html > underhill.html
```

The map is produced by watabou's own public page: `fetch` opens the URL with `export=json` added in
a headless browser, which makes the page download its JSON export. The same URL gives the same map
for the same generator `version` (the profile keeps it in `source.version`). It needs Edge or
Chrome on the machine and the optional `playwright-core` package (`FANTASY_CITY_BROWSER` names
the browser, `msedge` or `chrome`). Only `https://watabou.github.io/city-generator/` URLs are
accepted, and the browser is blocked from every other address. A URL needs a `size` parameter
(the generator writes one when you copy the address); without it the page does not export.
See `docs/typescript-cities.md` in the repository.

### From an Azgaar world

```bash
fantasy-city world world.json                       # a JSON summary of every burg
fantasy-city world world.map --burg 1               # one burg, by id or name
fantasy-city world world.json --profiles profiles/  # one map-less profile per burg
fantasy-city world world.json --profiles profiles/ --fetch --burg Underhill
```

Reads an export of [Azgaar's Fantasy Map Generator](https://azgaar.github.io/Fantasy-Map-Generator/)
(tested against 1.162.0): the Full JSON, the Minimal JSON (no cell data, so no religion, biome,
river or height; it warns) or the `.map` save (plain text, base64 or gzip). Every burg gets a
profile; a burg with a city link goes through the watabou fetch when `--fetch` is given, and the
others get a profile made from the burg's sheet alone (name, seed, people, walls, river, water)
and `mapless: true`. Every profile carries a `world` block (state and its form, province, culture,
religion, biome, neighbouring states) that `fantasy-lore` puts in the lore.
The file is untrusted: 64 MiB at most before and after gunzip. See `docs/typescript-cities.md`.

## Library

```ts
import { City, CityJsonParser, buildCityProfile, serializeCityProfile } from 'fantasy-society';

const city = new City(new CityJsonParser().parse(jsonText));
const profile = buildCityProfile(city, { name: 'Underhill', population: 5000, seed: 12345 });
console.log(serializeCityProfile(profile));
```

The JSON Schema of the profile is exported as `fantasy-society/city-profile.schema.json`.

## Try it in the browser

https://skaidan.github.io/fantasy_society/ draws the map next to its settlement; the map never
leaves the page.

## License

MIT (see `LICENSE`). This package has no Open Game Content: the dice tables, which are under the
Open Game License 1.0a, are only in the Python package `fantasy-lore`, which ships that license.

Repository and guides: https://github.com/skaidan/fantasy_society
