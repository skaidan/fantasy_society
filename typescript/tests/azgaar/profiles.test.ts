import fs from 'fs';
import os from 'os';
import path from 'path';
import Ajv2020 from 'ajv/dist/2020';
import { cleanText, readWorld, worldBlock, type World } from '../../src/azgaar';
import {
  burgProfileSeed,
  maplessProfile,
  nameSlug,
  profileStem,
  worldProfiles,
} from '../../src/azgaar/profiles';
import { runCli } from '../../src/cli';
import { withSheet } from './sheetWorld';
import { serializeCityProfile } from '../../src/services/CityProfile';
import { fetchWatabouMap, type BrowserLauncher } from '../../src/watabou/fetch';

/** The CLI's fetcher, with a fake browser. */
const fetcher = (launcher: BrowserLauncher) => (url: string) => fetchWatabouMap(url, { launcher });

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
      mapless: true,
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
      fetchMap: fetcher(launcher),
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
    expect(results.find((r) => r.burg.id === 94)!.note).toMatch(/no watabou preview/);
    expect(lines.length).toBeGreaterThan(0);
  });

  it('falls back to map-less when a fetch fails, and gives up after three in a row', async () => {
    const { launcher, urls } = fake(new Error('boom'));
    const results = await worldProfiles(world, { fetchMap: fetcher(launcher) });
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
    expect(summary.counts).toEqual({ burgs: 8, links: { city: 5, village: 3 } });
    expect(summary.burgs[0].state.name).toBe("Shas'nek");
  });

  it('reads the .map and the Minimal JSON, and warns on stderr', async () => {
    const minimal = await run(['world', path.join(FIXTURES, 'world-minimal.json')]);
    expect(minimal.code).toBe(0);
    expect(minimal.err).toMatch(/^Warning: .*no cell data/m);
    const map = await run(['world', path.join(FIXTURES, 'world.map')]);
    expect(map.code).toBe(0);
    expect(map.err).toMatch(/height, temperature and coast of the burgs come from the map's grid/);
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

  it('picks the burgs of a state by its id, its name or its full name', async () => {
    const ids = async (state: string) =>
      JSON.parse((await run(['world', FILE, '--state', state])).out).burgs.map(
        (b: { id: number }) => b.id
      );
    expect(await ids('2')).toEqual([2, 16]);
    expect(await ids('blesia')).toEqual([2, 16]);
    expect(await ids("Shas'nek Theocracy")).toEqual([1]);
    const unknown = await run(['world', FILE, '--state', 'Nowhere']);
    expect(unknown.code).toBe(2);
    expect(unknown.out).toBe('');
  });

  it('takes --state and --burg together, and keeps the nearby burgs of the whole world', async () => {
    const both = async (burg: string) =>
      JSON.parse((await run(['world', FILE, '--state', '2', '--burg', burg])).out).burgs.length;
    expect(await both('16')).toBe(1);
    expect(await both('1')).toBe(0);
    const dir = tmp();
    const { code } = await run(['world', FILE, '--profiles', dir, '--state', 'Blesia']);
    expect(code).toBe(0);
    expect(fs.readdirSync(dir).sort()).toEqual(['16-zassen.json', '2-ad-ostia.json']);
    const profile = JSON.parse(fs.readFileSync(path.join(dir, '16-zassen.json'), 'utf-8'));
    expect(profile.world.id).toBe(16);
    expect(profile.world.nearby.map((n: { id: number }) => n.id)).toContain(1);
    expect(validate(profile)).toBe(true);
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

describe('the world block', () => {
  const minimal = readWorld(fs.readFileSync(path.join(FIXTURES, 'world-minimal.json')));
  const map = readWorld(fs.readFileSync(path.join(FIXTURES, 'world.map')));
  const data = () => JSON.parse(fs.readFileSync(path.join(FIXTURES, 'world-full.json'), 'utf-8'));

  it('has the state, province, culture, religion, biome and neighbours of the capital', () => {
    expect(worldBlock(world, burg(1))).toEqual({
      generator: 'azgaar',
      version: '1.162.0',
      id: 1,
      group: 'capital',
      state: {
        name: "Shas'nek",
        fullName: "Shas'nek Theocracy",
        form: 'Theocracy',
        formName: 'Theocracy',
      },
      province: { name: "Lal'raz", fullName: "Lal'raz Parish", seat: 1 },
      culture: { name: "Aj'Snaga", type: 'Nomadic' },
      religion: {
        name: "Lal'raz Faith",
        type: 'Organized',
        form: 'Syncretism',
        deity: 'Kassesh, The White Transcendent',
      },
      biome: 'Temperate deciduous forest',
      height: 21,
      port: true,
      coast: true,
      river: false,
      island: false,
      capitalOfState: true,
      people: 3903,
      features: ['walls', 'citadel'],
      temperature: 4,
      economy: { product: 61.89, treasury: 19.74 },
      neighbours: [{ name: 'Blesia', relation: 'Suspicion' }],
      nearby: [
        {
          id: 16,
          name: 'Zassen',
          group: 'town',
          state: 'Blesia',
          direction: 'NW',
          distance: 110.2,
          unit: 'km',
          by: 'road',
        },
        {
          id: 2,
          name: 'Ad Ostia',
          group: 'capital',
          state: 'Blesia',
          direction: 'SE',
          distance: 204.3,
          unit: 'km',
          by: 'road',
        },
        {
          id: 94,
          name: 'Castrum Decimum',
          group: 'fort',
          state: 'Vicia',
          direction: 'SE',
          distance: 300.6,
          unit: 'km',
        },
        {
          id: 69,
          name: 'Vigdiszar',
          group: 'town',
          state: 'Vicia',
          direction: 'SE',
          distance: 454.5,
          unit: 'km',
        },
        {
          id: 20,
          name: "Hamon's Tor",
          group: 'village',
          state: 'Launland',
          direction: 'W',
          distance: 785.7,
          unit: 'km',
        },
      ],
      sheet: {
        arms: { field: 'azure', charges: [{ charge: 'drakkar', tincture: 'or', count: 1 }] },
        meaning: { pattern: 'modifier-generic', tokens: ['red', 'meadow'] },
      },
      // told in travel.test.ts
      travel: expect.any(Array),
      hubs: expect.any(Array),
    });
  });

  it('writes the keys in a fixed order', () => {
    expect(Object.keys(worldBlock(world, burg(1)))).toEqual([
      'generator',
      'version',
      'id',
      'group',
      'state',
      'province',
      'culture',
      'religion',
      'biome',
      'height',
      'port',
      'coast',
      'river',
      'island',
      'capitalOfState',
      'people',
      'features',
      'temperature',
      'economy',
      'neighbours',
      'nearby',
      'sheet',
      'travel',
      'hubs',
    ]);
  });

  it('tells what the prices read: the money, the sales tax and the buildings of the burg', () => {
    const raw = data();
    raw.settings.moneyUnit = '  florin\u0001 ';
    raw.pack.states[1].economy = { salesTax: 0.08 };
    const w = readWorld(JSON.stringify(raw));
    expect(w.settings.money).toContain('florin');
    const block = worldBlock(w, burg2(w, 1));
    expect(block.currency).toBe('florin');
    expect(block.economy).toEqual({ product: 61.89, treasury: 19.74, salesTax: 0.08 });
    expect(block.features).toEqual(['walls', 'citadel']);
    expect(Object.keys(block).indexOf('currency')).toBe(
      Object.keys(block).indexOf('capitalOfState') + 1
    );
    expect(validate(maplessProfile(burg2(w, 1), w))).toBe(true);
    // the money of a .map is in the options of the map
    expect(worldBlock(map, map.burgs[0]).currency).toBeUndefined();
    const mapText = fs.readFileSync(path.join(FIXTURES, 'world.map'), 'utf-8');
    const withMoney = mapText.replace('"units":{', '"units":{"money":{"unit":"crown"},');
    const saved = readWorld(withMoney);
    expect(saved.settings.money).toBe('crown');
    expect(worldBlock(saved, saved.burgs[0]).currency).toBe('crown');
  });

  it('leaves out the money and the economy a file does not carry', () => {
    const none = worldBlock(minimal, minimal.burgs[0]);
    expect(none).not.toHaveProperty('currency');
    expect(none).not.toHaveProperty('temperature');
    const raw = data();
    for (const b of raw.pack.burgs.slice(1)) {
      delete b.product;
      delete b.treasury;
    }
    const w = readWorld(JSON.stringify(raw));
    expect(worldBlock(w, burg2(w, 1))).not.toHaveProperty('economy');
  });

  it('knows the island of a burg that is on one', () => {
    expect(worldBlock(world, burg(20)).island).toBe(true);
  });

  it('leaves out what a Minimal JSON and a .map do not carry', () => {
    const small = worldBlock(minimal, minimal.burgs[0]);
    for (const key of ['province', 'religion', 'biome', 'height', 'coast', 'river', 'island']) {
      expect(small).not.toHaveProperty(key);
    }
    expect(small.state?.name).toBe("Shas'nek");
    const saved = worldBlock(map, map.burgs[0]);
    // height and temperature come from the map's grid; the fixture keeps no coast distances
    // (record 10) and no feature subtypes, so it says nothing of the coast or an island
    expect(saved.height).toBeGreaterThanOrEqual(20);
    expect(saved.temperature).toBeDefined();
    for (const key of ['coast', 'island']) expect(saved).not.toHaveProperty(key);
    expect(saved.river).toBe(false);
    expect(saved.religion?.name).toBe("Lal'raz Faith");
  });

  it('validates against the schema, in every format, for every burg', () => {
    for (const w of [world, minimal, map]) {
      for (const b of w.burgs) {
        const profile = maplessProfile(b, w);
        expect(validate(profile)).toBe(true);
        expect(profile.world).toEqual(worldBlock(w, b));
      }
    }
  });

  it('says nothing of neutral lands, province 0 or the default culture', () => {
    const raw = data();
    raw.pack.burgs[1].state = 0;
    raw.pack.burgs[1].culture = 0;
    const w = readWorld(JSON.stringify(raw));
    const block = worldBlock(w, burg2(w, 1));
    expect(block).not.toHaveProperty('state');
    expect(block).not.toHaveProperty('culture');
    expect(block.neighbours).toEqual([]);
    expect(validate(maplessProfile(burg2(w, 1), w))).toBe(true);
  });

  it('cleans the text of the file: control characters, white space, length', () => {
    expect(cleanText('  a\u0000b\u001f \n c\u007fd  ')).toBe('a b c d');
    expect(cleanText('\u0000\u0001 ')).toBeUndefined();
    expect(cleanText(undefined)).toBeUndefined();
    expect(Array.from(cleanText('x'.repeat(500)) as string)).toHaveLength(120);
    expect(cleanText('<b>Ünï &amp; "x"</b>')).toBe('<b>Ünï &amp; "x"</b>');
    const raw = data();
    raw.pack.states[1].name = `Evil\u0007${'y'.repeat(300)}`;
    raw.pack.states[1].fullName = '\u0001';
    raw.pack.religions[raw.pack.cells[0].religion ?? 0].deity = 'a\nb';
    const w = readWorld(JSON.stringify(raw));
    const block = worldBlock(w, burg2(w, 1));
    expect(block.state?.name).toHaveLength(120);
    expect(block.state).not.toHaveProperty('fullName');
    expect(validate(maplessProfile(burg2(w, 1), w))).toBe(true);
  });

  it('keeps only the neighbours and relations the contract knows, at most twelve', () => {
    const raw = data();
    const states = raw.pack.states;
    states[1].neighbors = [2, 0, 1, 99, 3];
    states[1].diplomacy = ['x', 'x', 'Enemy', 'Strange', 'x'];
    const w = readWorld(JSON.stringify(raw));
    expect(worldBlock(w, burg2(w, 1)).neighbours).toEqual([
      { name: states[2].name, relation: 'Enemy' },
    ]);
    for (let i = 0; i < 20; i++) {
      states.push({ i: states.length, name: `S${i}`, neighbors: [], diplomacy: [], provinces: [] });
    }
    states[1].neighbors = states.slice(2).map((s: { i: number }) => s.i);
    states[1].diplomacy = states.map(() => 'Ally');
    const many = readWorld(JSON.stringify(raw));
    expect(worldBlock(many, burg2(many, 1)).neighbours).toHaveLength(12);
  });

  it('is on the profile of a fetched burg too, after the source', async () => {
    const { launcher } = fake(RAW);
    const results = await worldProfiles(world, {
      fetchMap: fetcher(launcher),
      select: (b) => b.id === 1,
    });
    const { profile } = results[0];
    expect(Object.keys(profile).slice(-2)).toEqual(['source', 'world']);
    expect(profile).not.toHaveProperty('mapless');
    expect(profile.world).toEqual(worldBlock(world, burg(1)));
    expect(validate(profile)).toBe(true);
  });
});

/** The file name the CLI gives a burg (`slug` of the CLI): ASCII, lower case, hyphens. */
function slugOf(name: string): string {
  const text = name
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 40);
  return text === '' ? 'burg' : text;
}

function burg2(w: World, id: number) {
  return w.burgs.find((b) => b.id === id)!;
}

describe('the profiles the Python tests read', () => {
  const DIR = path.join(ROOT, 'python', 'tests', 'data', 'world');

  it('are exactly what the world command writes for the fixture world', () => {
    const files = fs.readdirSync(DIR).sort();
    expect(files).toHaveLength(world.burgs.length);
    for (const b of world.burgs) {
      const file = files.find((f) => f.startsWith(`${b.id}-`));
      expect(file).toBeDefined();
      const committed = fs.readFileSync(path.join(DIR, file as string), 'utf-8');
      // these predate the burg's sheet and stay as they are: the sheet has its own profile below
      const profile = maplessProfile(b, world);
      delete profile.world?.sheet;
      // nor the id and the nearby burgs, which came with the whole-world run (see below)
      delete profile.world?.id;
      delete profile.world?.nearby;
      delete profile.world?.travel;
      delete profile.world?.hubs;
      // nor what the prices read (the people, the buildings, the temperature, the economy...)
      for (const key of ['currency', 'people', 'features', 'temperature', 'economy'] as const) {
        delete profile.world?.[key];
      }
      if (profile.world?.culture !== undefined) delete profile.world.culture.type;
      delete profile.world?.province?.formName;
      delete profile.world?.province?.seat;
      expect(serializeCityProfile(profile)).toBe(committed);
    }
  });

  it('has the whole-world ones, exactly what the world command writes (with the nearby burgs)', () => {
    const whole = path.join(ROOT, 'python', 'tests', 'data', 'whole');
    for (const b of world.burgs) {
      const file = path.join(whole, `${b.id}-${slugOf(b.name)}.json`);
      const text = serializeCityProfile(maplessProfile(b, world));
      if (process.env.UPDATE_SNAPSHOTS === '1') {
        fs.mkdirSync(whole, { recursive: true });
        fs.writeFileSync(file, text);
      }
      expect(fs.readFileSync(file, 'utf-8')).toBe(text);
    }
    expect(fs.readdirSync(whole)).toHaveLength(world.burgs.length);
  });

  it('has one with the sheet of a burg that has notes, a marker and a battle', () => {
    const sheetWorld = readWorld(JSON.stringify(withSheet()));
    const profile = maplessProfile(
      sheetWorld.burgs.find((b) => b.id === 1)!,
      sheetWorld
    );
    delete profile.world?.id;
    delete profile.world?.nearby;
    const file = path.join(ROOT, 'python', 'tests', 'data', 'sheet', 'lal-raz.json');
    if (process.env.UPDATE_SNAPSHOTS === '1') {
      fs.mkdirSync(path.dirname(file), { recursive: true });
      fs.writeFileSync(file, serializeCityProfile(profile));
    }
    expect(serializeCityProfile(profile)).toBe(fs.readFileSync(file, 'utf-8'));
    expect(profile.world?.sheet?.notes).toHaveLength(4);
    expect(validate(profile)).toBe(true);
  });
});

describe('profileStem', () => {
  it('is the file name that `world --profiles` writes: the id and the slug of the name', () => {
    const burg = world.burgs[0]!;
    expect(profileStem(burg, maplessProfile(burg, world))).toBe(
      `${burg.id}-${nameSlug(burg.name)}`
    );
    expect(nameSlug("Hamon's Tor")).toBe('hamon-s-tor');
    expect(nameSlug('Ñandú Ça')).toBe('nandu-ca');
    expect(nameSlug('***')).toBe('burg');
    expect(nameSlug('a'.repeat(60))).toHaveLength(40);
  });
});
