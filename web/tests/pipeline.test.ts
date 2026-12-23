import { readFileSync } from 'fs';
import { join } from 'path';
import {
  buildProfile,
  exportVersion,
  ProfileFailure,
  readWatabouUrl,
  sourceOf,
} from '../src/pipeline';

const DATA = join(__dirname, '..', '..', 'data');
const read = (...parts: string[]): string => readFileSync(join(DATA, ...parts), 'utf-8');

describe('buildProfile', () => {
  it.each([
    ['underhill', 'Underhill', 5000],
    ['moonlight', 'Moonlight', 2000],
    ['greenway_wharf', 'Greenway Wharf', 1800],
  ])('writes the committed profile of %s, byte for byte', (file, name, population) => {
    const built = buildProfile(read('samples', `${file}.json`), { name, population, seed: 12345 });
    expect(built.profileJson).toBe(read('city_profiles', `${file}.json`));
    expect(built.profile.name).toBe(name);
  });

  it('gives the parser message for text that is not JSON', () => {
    expect(() => buildProfile('{nope', { name: 'X', population: 10, seed: 1 })).toThrow(
      ProfileFailure
    );
    expect(() => buildProfile('{nope', { name: 'X', population: 10, seed: 1 })).toThrow(
      /^Invalid JSON/
    );
  });

  it('gives the validation message for JSON that is not a city', () => {
    expect(() => buildProfile('{}', { name: 'X', population: 10, seed: 1 })).toThrow(
      /^Validation failed/
    );
  });

  it('refuses bad options with the library message', () => {
    const text = read('samples', 'underhill.json');
    expect(() => buildProfile(text, { name: ' ', population: 10, seed: 1 })).toThrow(
      'name must be a non-empty string'
    );
    expect(() => buildProfile(text, { name: 'X', population: 0, seed: 1 })).toThrow(
      'population must be a positive integer'
    );
    expect(() => buildProfile(text, { name: 'X', population: 10, seed: 1.5 })).toThrow(
      'seed must be an integer'
    );
    expect(() => buildProfile(text, { name: 'X', population: NaN, seed: 1 })).toThrow(
      'population must be a positive integer'
    );
  });
});

describe('watabou URL', () => {
  const URL_TEXT =
    'https://watabou.github.io/city-generator/?name=Underhill&population=1200&size=26&seed=7&export=json#x';

  it('fills the form from a valid URL and builds the export link', () => {
    const reading = readWatabouUrl(`  ${URL_TEXT}  `);
    if (!reading.ok) throw new Error(reading.message);
    expect(reading.name).toBe('Underhill');
    expect(reading.population).toBe(1200);
    expect(reading.seed).toBe(7);
    expect(reading.parsed.url).toBe(
      'https://watabou.github.io/city-generator/?name=Underhill&population=1200&size=26&seed=7'
    );
    expect(reading.exportUrl).toBe(`${reading.parsed.url}&export=json`);
  });

  it('maps a seed that is not an integer to a stable number', () => {
    const a = readWatabouUrl('https://watabou.github.io/city-generator/?size=9&seed=hello');
    const b = readWatabouUrl('https://watabou.github.io/city-generator/?size=9&seed=hello');
    if (!a.ok || !b.ok) throw new Error('should be valid');
    expect(a.seed).toBe(1335831723);
    expect(b.seed).toBe(a.seed);
  });

  it.each([
    'https://evil.example/city-generator/?seed=1',
    'http://watabou.github.io/city-generator/?seed=1',
    'javascript:alert(1)',
    'https://watabou.github.io@evil.example/city-generator/',
    'not a url',
  ])('refuses %s with the parser message', (text) => {
    const reading = readWatabouUrl(text);
    expect(reading.ok).toBe(false);
    if (!reading.ok) expect(reading.message).not.toBe('');
  });

  it('writes source into the profile only when asked, after every other key', () => {
    const text = read('samples', 'underhill.json');
    const reading = readWatabouUrl(URL_TEXT);
    if (!reading.ok) throw new Error(reading.message);
    const options = { name: 'Underhill', population: 5000, seed: 12345 };
    const plain = buildProfile(text, options);
    const withSource = buildProfile(text, { ...options, source: sourceOf(reading.parsed, text) });
    expect(plain.profileJson).toBe(read('city_profiles', 'underhill.json'));
    const parsed = JSON.parse(withSource.profileJson) as Record<string, unknown>;
    expect(parsed.source).toEqual({
      url: reading.parsed.url,
      generator: 'mfcg',
      version: exportVersion(text),
    });
    expect(Object.keys(parsed).pop()).toBe('source');
    delete parsed.source;
    // The plan links take their seeds from the source URL when there is one, so leave them out
    const withoutPlans = (profile: Record<string, unknown>): Record<string, unknown> => ({
      ...profile,
      districts: (profile.districts as Record<string, unknown>[]).map(
        ({ publicBuildings, ...rest }) => ({
          ...rest,
          publicBuildings: (publicBuildings as Record<string, unknown>[] | undefined)?.map(
            ({ plan, ...building }) => ({ ...building, plan: plan === null ? null : 'plan' })
          ),
        })
      ),
    });
    expect(withoutPlans(parsed)).toEqual(
      withoutPlans(JSON.parse(plain.profileJson) as Record<string, unknown>)
    );
  });

  it('reads the generator version of an export, or says unknown', () => {
    const live = JSON.stringify({
      features: [{ id: 'values', generator: 'mfcg', version: '0.11.5' }],
    });
    expect(exportVersion(live)).toBe('0.11.5');
    expect(exportVersion('{}')).toBe('unknown');
    expect(exportVersion('nope')).toBe('unknown');
  });
});
