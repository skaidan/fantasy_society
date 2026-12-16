import { readFileSync } from 'fs';
import { join } from 'path';
import { buildProfile, ProfileFailure } from '../src/pipeline';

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
