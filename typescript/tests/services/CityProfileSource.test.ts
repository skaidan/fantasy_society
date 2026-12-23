import fs from 'fs';
import path from 'path';
import Ajv2020 from 'ajv/dist/2020';
import { plansFromJson } from '../../src/plans';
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
    // the plan URLs are made from the URL's seed text, so they are the one thing that moves
    const bare = (profile: typeof withSource) => ({
      ...profile,
      districts: profile.districts.map((district) => {
        const copy = { ...district };
        delete copy.publicBuildings;
        return copy;
      }),
    });
    expect(serializeCityProfile(bare(rest as typeof withSource))).toBe(
      serializeCityProfile(bare(buildCityProfile(city, OPTIONS)))
    );
  });

  it('makes the plan URLs from the seed of the URL, as `fantasy-city plans --profile` does', () => {
    const withSource = buildCityProfile(city, { ...OPTIONS, source: SOURCE });
    const sidecar = plansFromJson(
      fs.readFileSync(path.join(DATA, 'samples', 'moonlight.json'), 'utf-8'),
      { seed: OPTIONS.seed, sourceUrl: SOURCE.url }
    );
    const byIndex = new Map(sidecar.recipes.map((r) => [r.index, r.url ?? null]));
    const listed = withSource.districts.flatMap((d) => d.publicBuildings ?? []);
    expect(listed.length).toBeGreaterThan(0);
    for (const b of listed) expect(b.plan).toBe(byIndex.get(b.index));
    const plain = buildCityProfile(city, OPTIONS).districts.flatMap((d) => d.publicBuildings ?? []);
    expect(listed.map((b) => b.plan)).not.toEqual(plain.map((b) => b.plan));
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
