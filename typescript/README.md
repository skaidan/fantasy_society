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
