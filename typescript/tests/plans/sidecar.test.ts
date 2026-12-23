import fs from 'fs';
import os from 'os';
import path from 'path';
import Ajv2020 from 'ajv/dist/2020';
import { runCli } from '../../src/cli';
import {
  buildingId,
  mapSeedOf,
  parseDwellingsUrl,
  parseOnePageDungeonUrl,
  planSeed,
  plansFromJson,
  PlansOptionsError,
  serializePlans,
  type PlansSidecar,
} from '../../src/plans';

const DATA = path.join(__dirname, '..', '..', '..', 'data');
const PROFILES = path.join(DATA, 'city_profiles');
const read = (file: string) => fs.readFileSync(file, 'utf-8');

const validate = new Ajv2020({ allErrors: true, strict: true, validateFormats: false }).compile(
  JSON.parse(read(path.join(PROFILES, 'city-plans.schema.json')))
);

/** [sample, public buildings of its committed profile, of which with a tool] */
const SAMPLES = [
  { file: 'moonlight', recipes: 16, linked: 11 },
  { file: 'underhill', recipes: 89, linked: 71 },
  { file: 'greenway_wharf', recipes: 17, linked: 15 },
];

function build(file: string, extra: Partial<Parameters<typeof plansFromJson>[1]> = {}) {
  const profile = JSON.parse(read(path.join(PROFILES, `${file}.json`)));
  return plansFromJson(read(path.join(DATA, 'samples', `${file}.json`)), {
    seed: profile.seed,
    ...extra,
  });
}

describe.each(SAMPLES)('plans sidecar: $file', ({ file, recipes, linked }) => {
  const sidecar = build(file);
  const profile = JSON.parse(read(path.join(PROFILES, `${file}.json`)));

  it('has a recipe for each public building of the profile', () => {
    const counts = profile.buildings;
    const expected = ['temple', 'tavern', 'inn', 'market', 'guardhouse', 'administrative'].reduce(
      (sum, type) => sum + (counts[type] ?? 0),
      0
    );
    expect(expected).toBe(recipes);
    expect(sidecar.recipes).toHaveLength(recipes);
    expect(sidecar.recipes.filter((r) => r.tool !== null)).toHaveLength(linked);
    const indexes = sidecar.recipes.map((r) => r.index);
    expect(indexes).toEqual([...indexes].sort((a, b) => a - b));
    expect(new Set(indexes).size).toBe(indexes.length);
  });

  it('gives every URL a recipe the parsers read back', () => {
    for (const r of sidecar.recipes) {
      expect(r.id).toBe(buildingId('12345', r.index));
      if (r.tool === null) {
        expect(r.plan).toBeNull();
        expect(r.reason).toMatch(/no watabou tool/);
        expect(r.url).toBeUndefined();
        continue;
      }
      expect(r.seed).toBe(planSeed('12345', r.index));
      expect(r.toolVersion).toBeNull();
      if (r.tool === 'dwellings') {
        const parsed = parseDwellingsUrl(r.url as string);
        expect(parsed.seed).toBe(r.seed);
        expect(parsed.tags).toEqual(r.tags);
        expect(parsed.floors).toBe(r.floors);
        expect(parsed.footprint).toEqual({ plan: r.plan, w: r.w, h: r.h });
      } else {
        expect(parseOnePageDungeonUrl(r.url as string).seed).toBe(r.seed);
        expect(r.plan).toBeUndefined();
      }
    }
  });

  it('is stable byte for byte and fits the schema', () => {
    expect(serializePlans(build(file))).toBe(serializePlans(sidecar));
    expect(validate(JSON.parse(serializePlans(sidecar)))).toBe(true);
  });

  it('adds the buildings asked for, and only those', () => {
    const publicIndexes = new Set(sidecar.recipes.map((r) => r.index));
    const extra = [0, 1, 2, 3].find((i) => !publicIndexes.has(i)) as number;
    const more = build(file, { buildings: [extra] });
    expect(more.recipes).toHaveLength(recipes + 1);
    expect(more.recipes.find((r) => r.index === extra)).toBeDefined();
    expect(validate(JSON.parse(serializePlans(more)))).toBe(true);
  });
});

describe('plans sidecar: options', () => {
  it('rejects an index out of range', () => {
    expect(() => build('moonlight', { buildings: [999999] })).toThrow(PlansOptionsError);
    expect(() => build('moonlight', { buildings: [-1] })).toThrow(PlansOptionsError);
  });

  it('rejects --only-public with extra buildings', () => {
    expect(() => build('moonlight', { buildings: [0], onlyPublic: true })).toThrow(
      PlansOptionsError
    );
  });

  it('takes the map seed from the profile URL when there is one', () => {
    expect(mapSeedOf(7)).toBe('7');
    const url = 'https://watabou.github.io/city-generator/?size=26&seed=9596342540477&name=Tarn';
    expect(mapSeedOf(9596342540477, url)).toBe('9596342540477');
    expect(mapSeedOf(7, 'https://watabou.github.io/city-generator/?size=26')).toBe('7');
    expect(() => mapSeedOf(7, 'https://example.com/')).toThrow(PlansOptionsError);
    expect(build('moonlight', { sourceUrl: url }).mapSeed).toBe('9596342540477');
  });
});

describe('the committed example', () => {
  it('is what the command writes for Moonlight, and fits the schema', () => {
    const committed = read(path.join(PROFILES, 'moonlight.plans.json'));
    expect(serializePlans(build('moonlight'))).toBe(committed);
    const parsed = JSON.parse(committed) as PlansSidecar;
    expect(validate(parsed)).toBe(true);
    expect(parsed.recipes).toHaveLength(16);
  });

  it('is refused by the schema when a recipe is wrong', () => {
    const parsed = JSON.parse(read(path.join(PROFILES, 'moonlight.plans.json')));
    const dwellings = parsed.recipes.find((r: { tool: string }) => r.tool === 'dwellings');
    expect(validate({ ...parsed, planFormat: 2 })).toBe(false);
    expect(validate({ ...parsed, recipes: [{ ...dwellings, toolVersion: '1' }] })).toBe(false);
    expect(validate({ ...parsed, recipes: [{ ...dwellings, extra: 1 }] })).toBe(false);
    expect(validate({ ...parsed, recipes: [{ ...dwellings, tool: null }] })).toBe(false);
  });
});

describe('fantasy-city plans', () => {
  async function run(argv: string[]) {
    let out = '';
    let err = '';
    const code = await runCli(argv, { stdout: (t) => (out += t), stderr: (t) => (err += t) });
    return { code, out, err };
  }
  const MAP = path.join(DATA, 'samples', 'moonlight.json');
  const PROFILE = path.join(PROFILES, 'moonlight.json');
  const EXAMPLE = read(path.join(PROFILES, 'moonlight.plans.json'));

  it('prints the example for a profile, and the same for --seed', async () => {
    const withProfile = await run(['plans', MAP, '--profile', PROFILE]);
    expect(withProfile).toEqual({ code: 0, out: EXAMPLE, err: '' });
    expect((await run(['plans', MAP, '--seed', '12345'])).out).toBe(EXAMPLE);
  });

  it('writes to --output', async () => {
    const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'plans-')), 'a.json');
    const { code, out } = await run(['plans', MAP, '--profile', PROFILE, '--output', file]);
    expect(code).toBe(0);
    expect(out).toBe('');
    expect(read(file)).toBe(EXAMPLE);
  });

  it('adds --building indexes, several times', async () => {
    const { code, out } = await run([
      'plans',
      MAP,
      '--seed',
      '12345',
      '--building',
      '0',
      '--building',
      '1',
    ]);
    expect(code).toBe(0);
    const indexes = (JSON.parse(out) as PlansSidecar).recipes.map((r) => r.index);
    expect(indexes).toEqual(expect.arrayContaining([0, 1]));
    expect(indexes.length).toBeGreaterThanOrEqual(16);
  });

  it('accepts --only-public', async () => {
    expect((await run(['plans', MAP, '--seed', '12345', '--only-public'])).out).toBe(EXAMPLE);
  });

  it('fails on a missing map or profile with exit 1', async () => {
    const missing = path.join(DATA, 'nope.json');
    const noMap = await run(['plans', missing, '--seed', '1']);
    expect(noMap.code).toBe(1);
    expect(noMap.err).toMatch(/^Error: cannot read /);
    const noProfile = await run(['plans', MAP, '--profile', missing]);
    expect(noProfile.code).toBe(1);
    expect(noProfile.err).toMatch(/cannot read profile/);
  });

  it('fails on usage errors with exit 2', async () => {
    for (const argv of [
      ['plans'],
      ['plans', MAP],
      ['plans', MAP, '--seed', '1', '--profile', PROFILE],
      ['plans', MAP, '--seed', 'x'],
      ['plans', MAP, '--seed', '1', '--building', 'x'],
      ['plans', MAP, '--seed', '1', '--building', '-3'],
      ['plans', MAP, '--seed', '1', '--building', '999999'],
      ['plans', MAP, '--seed', '1', '--building', '0', '--only-public'],
    ]) {
      const { code, err } = await run(argv);
      expect({ argv, code }).toEqual({ argv, code: 2 });
      expect(err).toMatch(/^Error: /);
    }
  });

  it('fails with exit 1 on a map that is not a city', async () => {
    const file = path.join(fs.mkdtempSync(path.join(os.tmpdir(), 'plans-')), 'bad.json');
    fs.writeFileSync(file, '{"nope": 1}');
    expect((await run(['plans', file, '--seed', '1'])).code).toBe(1);
  });

  it('prints help for plans', async () => {
    const { code, out } = await run(['plans', '--help']);
    expect(code).toBe(0);
    expect(out).toMatch(/fantasy-city plans/);
  });
});
