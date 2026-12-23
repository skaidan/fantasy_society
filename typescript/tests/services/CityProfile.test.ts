import fs from 'fs';
import path from 'path';
import Ajv2020 from 'ajv/dist/2020';
import { City } from '../../src/models/City';
import { plansFromJson, PUBLIC_BUILDING_TYPES } from '../../src/plans';
import { CityJsonParser } from '../../src/parsers/CityJsonParser';
import {
  buildCityProfile,
  InvalidProfileOptionsError,
  serializeCityProfile,
} from '../../src/services/CityProfile';

const DATA = path.join(__dirname, '..', '..', '..', 'data');
const PROFILES = path.join(DATA, 'city_profiles');
const SEED = 12345;
const PUBLIC: Record<string, true> = Object.fromEntries(
  PUBLIC_BUILDING_TYPES.map((t) => [t, true])
);

/** Samples with the name and population of their committed profile. */
const SAMPLES = [
  { file: 'underhill', name: 'Underhill', population: 5000 },
  { file: 'moonlight', name: 'Moonlight', population: 2000 },
  { file: 'greenway_wharf', name: 'Greenway Wharf', population: 1800 },
];

function loadCity(file: string): City {
  const raw = fs.readFileSync(path.join(DATA, 'samples', `${file}.json`), 'utf-8');
  return new City(new CityJsonParser().parse(raw));
}

const schema = JSON.parse(
  fs.readFileSync(path.join(PROFILES, 'city-profile.schema.json'), 'utf-8')
);
const validate = new Ajv2020({ allErrors: true, strict: true }).compile(schema);

describe.each(SAMPLES)('city profile: $file', ({ file, name, population }) => {
  const city = loadCity(file);
  const profile = buildCityProfile(city, { name, population, seed: SEED });
  const committed = fs.readFileSync(path.join(PROFILES, `${file}.json`), 'utf-8');

  it('equals the committed profile', () => {
    expect(serializeCityProfile(profile)).toBe(committed);
    expect(profile).toEqual(JSON.parse(committed));
  });

  it('validates against the schema', () => {
    expect(validate(profile)).toBe(true);
    expect(validate.errors).toBeNull();
  });

  it('is deterministic for a seed', () => {
    expect(buildCityProfile(city, { name, population, seed: SEED })).toEqual(profile);
  });

  it('never places more people than requested', () => {
    const sum = profile.districts.reduce((total, d) => total + d.population, 0);
    expect(sum).toBeLessThanOrEqual(population);
    expect(sum).toBeGreaterThan(0);
  });

  it('counts the buildings of each district, never more than the city has', () => {
    const total = profile.buildings as Record<string, number>;
    const sums: Record<string, number> = {};
    for (const d of profile.districts) {
      for (const [type, count] of Object.entries(d.buildings ?? {})) {
        expect(Number.isInteger(count)).toBe(true);
        expect(count).toBeGreaterThanOrEqual(1);
        expect(total[type]).toBeDefined();
        sums[type] = (sums[type] ?? 0) + (count as number);
      }
    }
    for (const [type, sum] of Object.entries(sums)) {
      expect(sum).toBeLessThanOrEqual(total[type]);
    }
    expect(Object.keys(sums).length).toBeGreaterThan(0);
  });

  it('keeps one entry per district with a unique id', () => {
    const ids = profile.districts.map((d) => d.id);
    expect(new Set(ids).size).toBe(ids.length);
  });
});

describe('city profile content', () => {
  it('keeps duplicate district names, told apart by id', () => {
    const profile = buildCityProfile(loadCity('underhill'), {
      name: 'U',
      population: 5000,
      seed: SEED,
    });
    const docks = profile.districts.filter((d) => d.name === 'North Docks');
    expect(docks.map((d) => d.id)).toEqual(['district_9', 'district_12']);
  });

  it('reports water only when the feature has content', () => {
    const moonlight = buildCityProfile(loadCity('moonlight'), {
      name: 'M',
      population: 2000,
      seed: SEED,
    });
    expect(moonlight.features).toEqual({ walls: true, river: true, water: false });
  });

  it('lists only building types present, in a fixed order', () => {
    const profile = buildCityProfile(loadCity('moonlight'), {
      name: 'M',
      population: 2000,
      seed: SEED,
    });
    expect(Object.keys(profile.buildings)).not.toContain('tenement');
    expect(Object.keys(profile.buildings)[0]).toBe('noble_estate');
  });

  it('rejects a profile with an extra field', () => {
    const profile = buildCityProfile(loadCity('moonlight'), {
      name: 'M',
      population: 2000,
      seed: SEED,
    });
    expect(validate({ ...profile, extra: 1 })).toBe(false);
    expect(validate({ ...profile, districts: [{ ...profile.districts[0], type: 'bogus' }] })).toBe(
      false
    );
  });

  it('rejects district buildings that are unknown, zero or not integers', () => {
    const profile = buildCityProfile(loadCity('moonlight'), {
      name: 'M',
      population: 2000,
      seed: SEED,
    });
    const district = (buildings: unknown) => ({
      ...profile,
      districts: [{ ...profile.districts[0], buildings }],
    });
    expect(validate(district({ temple: 1 }))).toBe(true);
    expect(validate(district({ castle: 1 }))).toBe(false);
    expect(validate(district({ temple: 0 }))).toBe(false);
    expect(validate(district({ temple: 1.5 }))).toBe(false);
    expect(
      validate({ ...profile, districts: [{ ...profile.districts[0], buildings: undefined }] })
    ).toBe(true);
  });

  it('leaves a district with no buildings without the field', () => {
    const profile = buildCityProfile(loadCity('greenway_wharf'), {
      name: 'G',
      population: 1800,
      seed: SEED,
    });
    const empty = profile.districts.filter((d) => d.population === 0);
    expect(empty.length).toBeGreaterThan(0);
    for (const d of empty) expect(d.buildings).toBeUndefined();
  });
});

describe('city profile options', () => {
  const city = loadCity('moonlight');

  it.each([
    [{ name: '', population: 100, seed: 1 }, /name/],
    [{ name: '   ', population: 100, seed: 1 }, /name/],
    [{ name: 'X', population: 0, seed: 1 }, /population/],
    [{ name: 'X', population: -5, seed: 1 }, /population/],
    [{ name: 'X', population: 1.5, seed: 1 }, /population/],
    [{ name: 'X', population: NaN, seed: 1 }, /population/],
    [{ name: 'X', population: 100, seed: 1.5 }, /seed/],
    [{ name: 'X', population: 100, seed: NaN }, /seed/],
  ])('rejects %j', (options, message) => {
    expect(() => buildCityProfile(city, options)).toThrow(InvalidProfileOptionsError);
    expect(() => buildCityProfile(city, options)).toThrow(message);
  });

  it('trims the name', () => {
    expect(buildCityProfile(city, { name: ' Moon ', population: 100, seed: 1 }).name).toBe('Moon');
  });
});

describe.each(SAMPLES)('public buildings of the profile: $file', ({ file, name, population }) => {
  const profile = buildCityProfile(loadCity(file), { name, population, seed: SEED });
  const sidecar = plansFromJson(
    fs.readFileSync(path.join(DATA, 'samples', `${file}.json`), 'utf-8'),
    {
      seed: SEED,
    }
  );
  const listed = profile.districts.flatMap((d) => d.publicBuildings ?? []);

  it('lists a building of the sidecar with the same type and URL, never twice', () => {
    const byIndex = new Map(sidecar.recipes.map((r) => [r.index, r]));
    expect(new Set(listed.map((b) => b.index)).size).toBe(listed.length);
    expect(listed.length).toBeGreaterThan(0);
    for (const building of listed) {
      const recipe = byIndex.get(building.index);
      expect(recipe).toBeDefined();
      expect(building.type).toBe(recipe?.type);
      expect(building.plan).toBe(recipe?.url ?? null);
    }
  });

  it('counts at most the public buildings of the sidecar, and as the districts count them', () => {
    expect(listed.length).toBeLessThanOrEqual(sidecar.recipes.length);
    for (const district of profile.districts) {
      const counts: Record<string, number> = {};
      for (const b of district.publicBuildings ?? []) counts[b.type] = (counts[b.type] ?? 0) + 1;
      for (const [type, count] of Object.entries(counts)) {
        expect((district.buildings as Record<string, number>)[type]).toBe(count);
      }
      const indexes = (district.publicBuildings ?? []).map((b) => b.index);
      expect(indexes).toEqual([...indexes].sort((a, b) => a - b));
    }
  });

  it('leaves the key out of a district with no public building', () => {
    for (const district of profile.districts) {
      if (district.publicBuildings === undefined) {
        expect(Object.keys(district.buildings ?? {}).some((t) => t in PUBLIC)).toBe(false);
      }
    }
  });
});

describe('public buildings in the schema', () => {
  const profile = buildCityProfile(loadCity('moonlight'), {
    name: 'M',
    population: 2000,
    seed: SEED,
  });
  const withList = (publicBuildings: unknown) => ({
    ...profile,
    districts: [{ ...profile.districts[0], publicBuildings }],
  });

  it('accepts a profile without the key (an old profile)', () => {
    const bare = { ...profile.districts[0] };
    delete bare.publicBuildings;
    expect(validate({ ...profile, districts: [bare] })).toBe(true);
  });

  it('accepts a list, and a null plan', () => {
    expect(validate(withList([{ index: 3, type: 'market', plan: null }]))).toBe(true);
  });

  it('rejects an empty list, a bad type, a missing plan or an extra field', () => {
    expect(validate(withList([]))).toBe(false);
    expect(validate(withList([{ index: 3, type: 'forge', plan: null }]))).toBe(false);
    expect(validate(withList([{ index: 3, type: 'market' }]))).toBe(false);
    expect(validate(withList([{ index: -1, type: 'market', plan: null }]))).toBe(false);
    expect(validate(withList([{ index: 3, type: 'market', plan: null, x: 1 }]))).toBe(false);
  });
});
