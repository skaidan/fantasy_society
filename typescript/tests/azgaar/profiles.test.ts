import fs from 'fs';
import os from 'os';
import path from 'path';
import Ajv2020 from 'ajv/dist/2020';
import { readWorld, type World } from '../../src/azgaar';
import { burgProfileSeed, maplessProfile, worldProfiles } from '../../src/azgaar/profiles';
import { runCli } from '../../src/cli';
import type { BrowserLauncher } from '../../src/watabou/fetch';

const ROOT = path.join(__dirname, '..', '..', '..');
const FIXTURES = path.join(__dirname, 'fixtures');
const world: World = readWorld(fs.readFileSync(path.join(FIXTURES, 'world-full.json')));
const RAW = fs.readFileSync(path.join(ROOT, 'data', 'samples', 'moonlight.json'), 'utf-8');
const schema = JSON.parse(
  fs.readFileSync(path.join(ROOT, 'data', 'city_profiles', 'city-profile.schema.json'), 'utf-8')
);
const validate = new Ajv2020({ allErrors: true, strict: true }).compile(schema);

function fake(download: string | Error): { launcher: BrowserLauncher; urls: string[] } {
  const urls: string[] = [];
  return {
    urls,
    launcher: {
      async launch() {
        return {
          async download(url) {
            urls.push(url);
            if (download instanceof Error) throw download;
            return download;
          },
          async close() {},
        };
      },
    },
  };
}

const burg = (id: number) => world.burgs.find((b) => b.id === id)!;

describe('maplessProfile', () => {
  it('is made from the sheet alone and validates against the schema', () => {
    for (const b of world.burgs) {
      const profile = maplessProfile(b);
      expect(validate(profile)).toBe(true);
      expect(profile.districts).toEqual([]);
      expect(profile).not.toHaveProperty('source');
    }
  });

  it('has the name, seed, people and features of the burg', () => {
    expect(maplessProfile(burg(1))).toEqual({
      profileVersion: 1,
      name: "Lal'raz",
      seed: 1234567890001,
      population: 3903,
      features: { walls: true, river: false, water: true },
      buildings: {},
      districts: [],
    });
  });

  it('names a temple and a market from the flags', () => {
    const b = { ...burg(2), temple: true, plaza: true };
    expect(maplessProfile(b).buildings).toEqual({ temple: 1, market: 1 });
  });

  it('keeps the population above zero and names a nameless burg', () => {
    const b = { ...burg(2), people: 0, name: ' ' };
    expect(maplessProfile(b)).toMatchObject({ population: 1, name: 'Burg 2' });
  });
});

describe('burgProfileSeed', () => {
  it('uses the number of a digit seed and a hash of any other', () => {
    expect(burgProfileSeed(burg(1))).toBe(1234567890001);
    const other = { ...burg(1), seed: 'my-seed' };
    expect(Number.isSafeInteger(burgProfileSeed(other))).toBe(true);
    expect(burgProfileSeed(other)).toBe(burgProfileSeed({ ...other }));
    expect(burgProfileSeed({ ...burg(1), seed: '99999999999999999999' })).not.toBe(1e20);
  });
});

describe('worldProfiles', () => {
  it('makes map-less profiles for every burg without --fetch', async () => {
    const results = await worldProfiles(world);
    expect(results).toHaveLength(8);
    expect(results.every((r) => r.mode === 'mapless' && r.note === undefined)).toBe(true);
  });

  it('fetches the burgs that have an exact city link, and only those', async () => {
    const { launcher, urls } = fake(RAW);
    const lines: string[] = [];
    const results = await worldProfiles(world, {
      fetch: true,
      launcher,
      onProgress: (l) => lines.push(l),
    });
    const fetched = results.filter((r) => r.mode === 'fetched').map((r) => r.burg.id);
    expect(fetched).toEqual([1, 2, 3, 16, 69]);
    expect(urls).toHaveLength(5);
    const first = results[0].profile;
    expect(first.source).toMatchObject({ generator: 'mfcg' });
    expect(first.source?.url).toContain('seed=1234567890001');
    expect(first.name).toBe("Lal'raz");
    expect(first.seed).toBe(1234567890001);
    expect(validate(first)).toBe(true);
    const village = results.find((r) => r.burg.id === 20)!;
    expect(village.mode).toBe('mapless');
    expect(village.note).toBeDefined();
    expect(results.find((r) => r.burg.id === 94)!.note).toMatch(/no preview/);
    expect(lines.length).toBeGreaterThan(0);
  });

  it('falls back to map-less when a fetch fails, and gives up after three in a row', async () => {
    const { launcher, urls } = fake(new Error('boom'));
    const results = await worldProfiles(world, { fetch: true, launcher });
    expect(results.every((r) => r.mode === 'mapless')).toBe(true);
    expect(urls).toHaveLength(3);
    expect(results[0].note).toMatch(/could not be fetched \(boom\)/);
    expect(results[3].note).toMatch(/given up/);
  });

  it('selects burgs and reports each profile as it is made', async () => {
    const seen: number[] = [];
    const results = await worldProfiles(world, {
      select: (b) => b.id === 3 || b.id === 20,
      onProfile: (r) => void seen.push(r.burg.id),
    });
    expect(results.map((r) => r.burg.id)).toEqual([3, 20]);
    expect(seen).toEqual([3, 20]);
  });
});

describe('fantasy-city world', () => {
  const FILE = path.join(FIXTURES, 'world-full.json');
  async function run(argv: string[], launcher?: BrowserLauncher) {
    let out = '';
    let err = '';
    const code = await runCli(
      argv,
      { stdout: (t) => (out += t), stderr: (t) => (err += t) },
      { launcher }
    );
    return { code, out, err };
  }
  const tmp = () => fs.mkdtempSync(path.join(os.tmpdir(), 'fc-world-'));

  it('prints a JSON summary', async () => {
    const { code, out } = await run(['world', FILE]);
    expect(code).toBe(0);
    const summary = JSON.parse(out);
    expect(summary.counts).toEqual({ burgs: 8, links: { city: 5, village: 2, none: 1 } });
    expect(summary.burgs[0].state.name).toBe("Shas'nek");
  });

  it('reads the .map and the Minimal JSON, and warns on stderr', async () => {
    const minimal = await run(['world', path.join(FIXTURES, 'world-minimal.json')]);
    expect(minimal.code).toBe(0);
    expect(minimal.err).toMatch(/^Warning: .*no cell data/);
    const map = await run(['world', path.join(FIXTURES, 'world.map')]);
    expect(map.code).toBe(0);
    expect(JSON.parse(map.out).format).toBe('map');
  });

  it('picks a burg by id or by name', async () => {
    expect(JSON.parse((await run(['world', FILE, '--burg', '3'])).out).burgs).toHaveLength(1);
    const byName = JSON.parse((await run(['world', FILE, '--burg', "lal'raz"])).out);
    expect(byName.burgs.map((b: { id: number }) => b.id)).toEqual([1]);
    const unknown = await run(['world', FILE, '--burg', 'nowhere']);
    expect(unknown.code).toBe(2);
    expect(unknown.out).toBe('');
  });

  it('writes map-less profiles with --profiles', async () => {
    const dir = tmp();
    const { code, out, err } = await run(['world', FILE, '--profiles', dir]);
    expect(code).toBe(0);
    expect(out).toBe('');
    expect(fs.readdirSync(dir)).toHaveLength(8);
    expect(fs.existsSync(path.join(dir, '1-lal-raz.json'))).toBe(true);
    const profile = JSON.parse(fs.readFileSync(path.join(dir, '1-lal-raz.json'), 'utf-8'));
    expect(validate(profile)).toBe(true);
    expect(err).toMatch(/8 profiles written to .* \(0 with a map, 8 map-less\)/);
  });

  it('fetches with --fetch, one at a time, and writes the source', async () => {
    const dir = tmp();
    const { launcher, urls } = fake(RAW);
    const { code, err } = await run(
      ['world', FILE, '--profiles', dir, '--fetch', '--burg', '1'],
      launcher
    );
    expect(code).toBe(0);
    expect(urls).toHaveLength(1);
    expect(urls[0]).toContain('seed=1234567890001');
    expect(err).toMatch(/fetching/);
    const profile = JSON.parse(fs.readFileSync(path.join(dir, '1-lal-raz.json'), 'utf-8'));
    expect(profile.source.url).toContain('seed=1234567890001');
  });

  it('has usage and file errors', async () => {
    expect((await run(['world', FILE, '--fetch'])).code).toBe(2);
    expect((await run(['world'])).code).toBe(2);
    expect((await run(['world', FILE, '--timeout', '0', '--profiles', tmp()])).code).toBe(2);
    const bad = path.join(tmp(), 'bad.json');
    fs.writeFileSync(bad, '{"hello":1}');
    const result = await run(['world', bad]);
    expect(result.code).toBe(1);
    expect(result.err).toMatch(/^Error: /);
    expect((await run(['world', path.join(tmp(), 'missing.json')])).code).toBe(1);
  });
});
