import fs from 'fs';
import path from 'path';
import Ajv2020 from 'ajv/dist/2020';
import { City } from '../../src/models/City';
import { CityJsonParser } from '../../src/parsers/CityJsonParser';
import {
  buildCityProfile,
  InvalidProfileOptionsError,
  serializeCityProfile,
  type ProfileSource,
} from '../../src/services/CityProfile';

const DATA = path.join(__dirname, '..', '..', '..', 'data');
const PROFILES = path.join(DATA, 'city_profiles');
const city = new City(
  new CityJsonParser().parse(fs.readFileSync(path.join(DATA, 'samples', 'moonlight.json'), 'utf-8'))
);
const OPTIONS = { name: 'Moonlight', population: 2000, seed: 12345 };
const SOURCE: ProfileSource = {
  url: 'https://watabou.github.io/city-generator/?size=26&seed=7',
  generator: 'mfcg',
  version: '0.11.5',
};
const validate = new Ajv2020({ allErrors: true, strict: true }).compile(
  JSON.parse(fs.readFileSync(path.join(PROFILES, 'city-profile.schema.json'), 'utf-8'))
);

describe('profile source', () => {
  it('is written last, only when given, and the rest is untouched', () => {
    const plain = serializeCityProfile(buildCityProfile(city, OPTIONS));
    expect(plain).toBe(fs.readFileSync(path.join(PROFILES, 'moonlight.json'), 'utf-8'));
    expect(plain).not.toContain('"source"');
    const withSource = buildCityProfile(city, { ...OPTIONS, source: SOURCE });
    expect(Object.keys(withSource).at(-1)).toBe('source');
    expect(withSource.source).toEqual(SOURCE);
    const rest: Partial<typeof withSource> = { ...withSource };
    delete rest.source;
    expect(serializeCityProfile(rest as typeof withSource)).toBe(plain);
  });

  it('validates against the schema, and a bad one does not', () => {
    expect(validate(buildCityProfile(city, { ...OPTIONS, source: SOURCE }))).toBe(true);
    const base = buildCityProfile(city, OPTIONS);
    for (const bad of [
      { url: 'https://evil.example/city-generator/', generator: 'mfcg', version: '1' },
      { url: 'http://watabou.github.io/city-generator/', generator: 'mfcg', version: '1' },
      { url: SOURCE.url, generator: '', version: '1' },
      { url: SOURCE.url, generator: 'mfcg' },
      { ...SOURCE, extra: true },
    ]) {
      expect(validate({ ...base, source: bad })).toBe(false);
    }
  });

  it('refuses a source that is not a clean watabou URL', () => {
    for (const url of [
      'https://evil.example/city-generator/',
      'https://watabou.github.io/city-generator/?seed=1&export=json',
      'https://watabou.github.io/city-generator',
      'not a url',
    ]) {
      expect(() => buildCityProfile(city, { ...OPTIONS, source: { ...SOURCE, url } })).toThrow(
        InvalidProfileOptionsError
      );
    }
    expect(() =>
      buildCityProfile(city, { ...OPTIONS, source: { ...SOURCE, version: ' ' } })
    ).toThrow('source.version must be a non-empty string');
  });
});
