import fs from 'fs';
import path from 'path';
import zlib from 'zlib';
import {
  AzgaarFormatError,
  MAX_BURGS,
  MAX_WORLD_BYTES,
  readWorld,
  TESTED_AZGAAR_VERSION,
  type World,
  type WorldBurg,
} from '../../src/azgaar';
import { parseWatabouUrl } from '../../src/watabou/url';
import { parseVillageUrl } from '../../src/watabou/village';
import { worldBlock } from '../../src/azgaar/worldBlock';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
type Json = any;
const FIXTURES = path.join(__dirname, 'fixtures');
const read = (name: string): Buffer => fs.readFileSync(path.join(FIXTURES, name));
const FULL = read('world-full.json');
const MINIMAL = read('world-minimal.json');
const MAP = read('world.map');
const EXPECTED = JSON.parse(read('expected-links.json').toString('utf-8')) as Record<
  string,
  string
>;

const full = readWorld(FULL);
const minimal = readWorld(MINIMAL);
const map = readWorld(MAP);

const burg = (world: World, id: number): WorldBurg => {
  const found = world.burgs.find((b) => b.id === id);
  if (found === undefined) throw new Error(`no burg ${id}`);
  return found;
};

describe('readWorld: the Full JSON', () => {
  it('reads the header and the settings', () => {
    expect(full.format).toBe('json-full');
    expect(full.version).toBe('1.162.0');
    expect(full.seed).toBe('123456789');
    expect(full.mapName).toBe('Matia');
    expect(full.width).toBe(1536);
    expect(full.settings).toEqual({
      populationRate: 1000,
      urbanization: 1,
      urbanDensity: 10,
      distance: { unit: 'km', scale: 2 },
    });
    expect(full.hasCells).toBe(true);
    expect(full.hasGeometry).toBe(true);
    // the fixtures are from 1.162.0, older than the tested version
    expect(full.warnings).toEqual([expect.stringContaining(TESTED_AZGAAR_VERSION)]);
  });

  it('skips the placeholder at index 0 and keeps the ids of the burgs', () => {
    expect(full.burgs.map((b) => b.id)).toEqual([1, 2, 3, 16, 20, 30, 69, 94]);
  });

  it('resolves the context of the capital', () => {
    const b = burg(full, 1);
    expect(b).toMatchObject({
      name: "Lal'raz",
      cell: 2295,
      group: 'capital',
      type: 'Naval',
      people: 3903,
      population: 3.903,
      capital: true,
      port: true,
      citadel: true,
      walls: true,
      temple: false,
      plaza: false,
      shanty: false,
      seed: '1234567890001',
      biome: 'Temperate deciduous forest',
      coast: true,
      island: false,
      height: 21,
      temperature: 4,
    });
    expect(b.state).toMatchObject({
      id: 1,
      name: "Shas'nek",
      fullName: "Shas'nek Theocracy",
      form: 'Theocracy',
      formName: 'Theocracy',
      neighbors: [2],
    });
    expect(b.state?.diplomacy.slice(0, 4)).toEqual(['x', 'x', 'Suspicion', 'Neutral']);
    expect(b.province).toMatchObject({ id: 1, name: "Lal'raz", fullName: "Lal'raz Parish" });
    expect(b.culture).toMatchObject({ id: 8, name: "Aj'Snaga", base: 'serpents', type: 'Nomadic' });
    expect(b.religion).toMatchObject({
      name: "Lal'raz Faith",
      type: 'Organized',
      form: 'Syncretism',
      deity: 'Kassesh, The White Transcendent',
    });
    expect(b.coa).toMatchObject({ t1: 'azure', shield: 'fantasy1' });
    expect(b.meaning).toMatchObject({ pattern: 'modifier-generic', tokens: ['red', 'meadow'] });
    expect(b.river).toBeUndefined();
  });

  it('says whether a burg is on an island, from the features of the map', () => {
    expect(burg(full, 20).island).toBe(true);
    expect(burg(map, 20).island).toBeUndefined();
    expect(burg(minimal, 20).island).toBeUndefined();
  });

  it('gives the river of a burg on one', () => {
    const b = burg(full, 3);
    expect(b.river?.id).toBeGreaterThan(0);
    expect(typeof b.river?.name).toBe('string');
    expect(b.coast).toBe(false);
  });

  it('has the burg groups and no note on a burg that has none', () => {
    expect(burg(full, 94).group).toBe('fort');
    expect(burg(full, 1).note).toBeUndefined();
  });
});

describe('readWorld: links', () => {
  it('writes the link Azgaar writes, byte for byte, for every burg that has one', () => {
    for (const b of full.burgs) {
      if (b.group === 'fort') continue;
      expect(b.link.url).toBe(EXPECTED[String(b.id)]);
      expect(b.link.exact).toBe(true);
    }
  });

  it('says which generator each burg goes to', () => {
    const kinds = Object.fromEntries(full.burgs.map((b) => [b.id, b.link.kind]));
    expect(kinds).toEqual({
      1: 'city',
      2: 'city',
      3: 'city',
      16: 'city',
      20: 'village',
      30: 'village',
      69: 'city',
      94: 'village',
    });
  });

  it('gives a group with no preview a map by its people, never as exact', () => {
    const fort = burg(full, 94).link;
    expect(fort.kind).toBe('village');
    expect(fort.url).toBeDefined();
    expect(fort.exact).toBe(false);
    expect(fort.reason).toMatch(/no watabou preview in Azgaar: a village map by its population/);
  });

  it('gives city links that parseWatabouUrl accepts', () => {
    for (const b of full.burgs.filter((x) => x.link.kind === 'city')) {
      const { params } = parseWatabouUrl(b.link.url as string);
      expect(params.name).toBe(b.name);
      expect(params.population).toBe(b.people);
      expect(params.seedText).toBe(b.seed);
      expect(params.size).toBeGreaterThanOrEqual(6);
    }
  });

  it('keeps the village link as text only', () => {
    const { url } = burg(full, 20).link;
    expect(url).toMatch(/^https:\/\/watabou\.github\.io\/village-generator\/\?pop=/);
    expect(() => parseWatabouUrl(url as string)).toThrow();
  });
});

describe('readWorld: the Minimal JSON', () => {
  it('has the burgs and the entities but nothing of the cells', () => {
    expect(minimal.format).toBe('json-minimal');
    expect(minimal.hasCells).toBe(false);
    expect(minimal.hasGeometry).toBe(false);
    expect(minimal.warnings.join(' ')).toMatch(/Minimal JSON has no cell data/);
    const b = burg(minimal, 1);
    expect(b.state?.name).toBe("Shas'nek");
    expect(b.culture?.name).toBe("Aj'Snaga");
    expect(b.people).toBe(3903);
    for (const key of [
      'religion',
      'biome',
      'province',
      'river',
      'coast',
      'height',
      'temperature',
    ] as const) {
      expect(b[key]).toBeUndefined();
    }
  });

  it('gives the kind of link but no address, and says why', () => {
    expect(burg(minimal, 1).link).toMatchObject({ kind: 'city', exact: false });
    expect(burg(minimal, 1).link.url).toBeUndefined();
    expect(burg(minimal, 1).link.reason).toMatch(/no cell data/);
    expect(burg(minimal, 20).link.kind).toBe('village');
  });
});

describe('readWorld: the .map save', () => {
  it('reads the header and the cell arrays it has', () => {
    expect(map.format).toBe('map');
    expect(map.version).toBe('1.162.0');
    expect(map.seed).toBe('123456789');
    expect(map.mapName).toBe('Matia');
    expect(map.hasCells).toBe(true);
    expect(map.hasGeometry).toBe(false);
    expect(map.warnings.join(' ')).toMatch(/does not store the cells next to the burgs/);
  });

  it('agrees with the Full JSON on everything the .map stores', () => {
    const strip = (world: World) =>
      JSON.parse(
        JSON.stringify({
          ...world,
          format: undefined,
          hasGeometry: undefined,
          warnings: undefined,
          notices: undefined,
          burgs: world.burgs.map((b) => ({
            ...b,
            link: undefined,
            haven: undefined,
            coast: undefined,
            island: undefined,
            height: undefined,
            temperature: undefined,
          })),
        })
      );
    expect(strip(map)).toEqual(strip(full));
  });

  it('gives every burg a link, approximate where the cells next to it are not stored', () => {
    for (const b of map.burgs) expect(b.link.url).toBeDefined();
    for (const id of [3, 69]) {
      expect(burg(map, id).link.url).toBe(EXPECTED[String(id)]);
      expect(burg(map, id).link.exact).toBe(true);
    }
    // ports and villages: the sea side and the temperature come from the grid of the map
    for (const id of [1, 2, 16, 20, 30]) {
      const { link } = burg(map, id);
      // the sea side is taken from the burg's own position, not its cell's centre: it may differ
      const strip = (url?: string) => (url ?? '').replace(/&sea=[\d.]+$/, '');
      expect(strip(link.url)).toBe(strip(EXPECTED[String(id)]));
      expect(link.exact).toBe(false);
      expect(link.origin).toBe('generated');
      expect(link.reason).toMatch(/^approximate: a \.map does not store the cells/);
    }
    expect(burg(map, 1).link.url).toContain('coast=1');
    expect(burg(map, 1).link.url).toContain('sea=');
  });

  it('keeps the old reasons when the .map has no grid points', () => {
    const records = MAP.toString('utf-8').split('\r\n');
    records[6] = '';
    const old = readWorld(records.join('\r\n'));
    expect(old.warnings.join(' ')).toMatch(/keeps no grid points/);
    expect(burg(old, 1).link.url).toBeUndefined();
    expect(burg(old, 1).link.reason).toMatch(/port needs/);
    expect(burg(old, 20).link.url).toBeUndefined();
    expect(burg(old, 20).link.reason).toMatch(/village link needs/);
    expect(burg(old, 3).link.url).toBe(EXPECTED['3']);
  });

  it('reads the base64 and the gzip forms like the plain one', () => {
    const base64 = Buffer.from(encodeURIComponent(MAP.toString('utf-8'))).toString('base64');
    expect(readWorld(base64)).toEqual(map);
    expect(readWorld(zlib.gzipSync(MAP))).toEqual(map);
    expect(readWorld(new Uint8Array(MAP))).toEqual(map);
    expect(readWorld(MAP.toString('utf-8'))).toEqual(map);
  });
});

describe('readWorld: JSON in every form', () => {
  it('reads gzipped and text JSON', () => {
    expect(readWorld(zlib.gzipSync(FULL))).toEqual(full);
    expect(readWorld(FULL.toString('utf-8'))).toEqual(full);
  });
});

describe('readWorld: files that are not worlds', () => {
  it.each([
    ['empty', ''],
    ['text', 'hello world'],
    ['an object', '{}'],
    ['not JSON', '{"info":'],
    ['a list', '[1,2,3]'],
    ['no burgs', JSON.stringify({ info: { version: '1.162.0' }, pack: {} })],
    ['cells only', JSON.stringify({ info: { version: '1.162.0' }, cells: [] })],
    [
      'a watabou city',
      fs.readFileSync(
        path.join(__dirname, '..', '..', '..', 'data', 'samples', 'moonlight.json'),
        'utf-8'
      ),
    ],
    ['a short map', '1.162.0|x|2026-01-01|1|2|3|4\r\n{}'],
  ])('refuses %s with a clear message', (_label, text) => {
    expect(() => readWorld(text)).toThrow(AzgaarFormatError);
  });

  it('says the cells-only export has no burgs', () => {
    expect(() => readWorld(JSON.stringify({ info: { version: '1.162.0' }, cells: [] }))).toThrow(
      /Minimal or Full/
    );
  });

  it('refuses a gzip that unpacks past the limit (a gzip bomb)', () => {
    const bomb = zlib.gzipSync(Buffer.alloc(MAX_WORLD_BYTES + 1024, 0x20));
    expect(bomb.length).toBeLessThan(200_000);
    expect(() => readWorld(bomb)).toThrow(/gzip|larger/);
  });

  it('refuses a file larger than the limit', () => {
    expect(() => readWorld(new Uint8Array(MAX_WORLD_BYTES + 1))).toThrow(/larger/);
  });

  it('refuses a broken gzip', () => {
    expect(() => readWorld(Buffer.from([0x1f, 0x8b, 1, 2, 3, 4]))).toThrow(AzgaarFormatError);
  });
});

describe('readWorld: untrusted data', () => {
  function edit(change: (data: Json) => void): string {
    const data = JSON.parse(FULL.toString('utf-8'));
    change(data);
    return JSON.stringify(data);
  }

  it('warns about another version but still reads', () => {
    const world = readWorld(edit((d) => (d.info.version = '1.200.0')));
    expect(world.warnings[0]).toMatch(/Azgaar 1\.200\.0/);
    expect(world.burgs).toHaveLength(8);
  });

  it('does not let __proto__ keys reach an object', () => {
    const text = edit(
      (d) =>
        (d.pack.burgs[1].coa = JSON.parse(
          '{"t1":"azure","__proto__":{"polluted":true},"constructor":{"x":1}}'
        ))
    );
    const world = readWorld(text);
    const coa = burg(world, 1).coa as Record<string, unknown>;
    expect(Object.keys(coa)).toEqual(['t1']);
    expect(({} as Record<string, unknown>).polluted).toBeUndefined();
    expect(Object.prototype.hasOwnProperty.call(coa, '__proto__')).toBe(false);
  });

  it('reads defensively: wrong types and missing keys are ignored', () => {
    const world = readWorld(
      edit((d) => {
        d.pack.burgs[1].population = 'lots';
        d.pack.burgs[1].name = 5;
        d.pack.burgs[2].state = 99;
        delete d.pack.burgs[3].cell;
        d.pack.burgs[4].extra = { whatever: [1, 2, 3] };
        d.pack.states[1].neighbors = 'none';
      })
    );
    expect(burg(world, 1).people).toBe(0);
    expect(burg(world, 1).name).toBe('');
    expect(burg(world, 2).state).toBeUndefined();
    expect(burg(world, 3).religion).toBeUndefined();
    expect(world.states.find((s) => s.id === 1)?.neighbors).toEqual([]);
  });

  it('leaves out removed burgs', () => {
    const world = readWorld(edit((d) => (d.pack.burgs[2].removed = true)));
    expect(world.burgs.map((b) => b.id)).not.toContain(2);
  });

  it('carries a note raw, untouched', () => {
    const note = '<p onclick="x()">Hello <script>alert(1)</script></p>';
    const world = readWorld(edit((d) => (d.pack.burgs[1].note = note)));
    expect(burg(world, 1).note).toBe(note);
  });

  it('caps the number of burgs read', () => {
    const burgs: unknown[] = [0];
    for (let i = 1; i <= MAX_BURGS + 5; i++) burgs.push({ i, name: `B${i}`, population: 1 });
    const text = JSON.stringify({ info: { version: '1.162.0', seed: '1' }, pack: { burgs } });
    const world = readWorld(text);
    expect(world.burgs).toHaveLength(MAX_BURGS);
    expect(world.warnings.join(' ')).toMatch(/only the first 20000 burgs/);
  });

  it('uses the settings of the file for people and the size of a link', () => {
    const world = readWorld(edit((d) => (d.settings.populationRate = 500)));
    expect(burg(world, 1).people).toBe(1952);
  });
});

describe('readWorld: links the user set, and groups', () => {
  function edit(change: (data: Json) => void): World {
    const data = JSON.parse(FULL.toString('utf-8'));
    change(data);
    return readWorld(JSON.stringify(data));
  }
  const CITY = 'https://watabou.github.io/city-generator/?name=Mine&size=20&seed=7';

  it('wins over the generated one, and its kind says what it is', () => {
    const world = edit((d) => {
      d.pack.burgs[1].link = CITY;
      d.pack.burgs[2].link = 'https://watabou.github.io/village-generator/?pop=100&seed=1';
      d.pack.burgs[3].link = 'https://example.org/my-map.png';
      d.pack.burgs[4].link = 'javascript:alert(1)';
    });
    expect(burg(world, 1).link).toMatchObject({
      kind: 'city',
      url: CITY,
      origin: 'burg.link',
      exact: true,
    });
    expect(burg(world, 2).link.kind).toBe('village');
    expect(burg(world, 3).link).toMatchObject({
      kind: 'custom',
      url: 'https://example.org/my-map.png',
    });
    // not http(s): ignored, the generated link stands
    expect(burg(world, 16).link.origin).toBe('generated');
  });

  it('says none for a group that is not in the settings', () => {
    const world = edit((d) => (d.pack.burgs[1].group = 'gone'));
    expect(burg(world, 1).link).toMatchObject({ kind: 'none' });
    expect(burg(world, 1).link.reason).toMatch(/not in the map settings/);
  });

  it('uses the burg seed of a burg that has its own (MFCG)', () => {
    const world = edit((d) => (d.pack.burgs[3].MFCG = '555'));
    expect(burg(world, 3).seed).toBe('555');
    expect(new URL(burg(world, 3).link.url as string).searchParams.get('seed')).toBe('555');
  });

  it('writes a dwellings link for a group that asks for one', () => {
    const world = edit((d) => {
      const group = d.settings.options.map.burgs.groups.find(
        (g: { name: string }) => g.name === 'fort'
      );
      group.preview = 'watabou-dwelling';
    });
    const { url, kind } = burg(world, 94).link;
    expect(kind).toBe('dwelling');
    expect(url).toMatch(
      /^https:\/\/watabou\.github\.io\/dwellings\/\?pop=\d+&name=&seed=1234567890094&tags=/
    );
  });

  it('clamps the size of a city link from 6 to 100', () => {
    const small = edit((d) => (d.pack.burgs[1].population = 0.01));
    const large = edit((d) => (d.pack.burgs[1].population = 5000));
    const size = (w: World) =>
      Number(new URL(burg(w, 1).link.url as string).searchParams.get('size'));
    expect(size(small)).toBe(6);
    expect(size(large)).toBe(100);
  });
});

// The live world (7 MB), only when its folder is given: FANTASY_CITY_AZGAAR_DIR=<folder with
// world-Full.json, world-Minimal.json, world-123456789.map and burg-links.json>
const LIVE = process.env.FANTASY_CITY_AZGAAR_DIR;
(LIVE ? describe : describe.skip)('the live world (FANTASY_CITY_AZGAAR_DIR)', () => {
  const file = (name: string) => fs.readFileSync(path.join(LIVE as string, name));

  it('rebuilds all 621 links Azgaar wrote, byte for byte', () => {
    const world = readWorld(file('world-Full.json'));
    const captured = new Map(
      (
        JSON.parse(file('burg-links.json').toString('utf-8')) as {
          i: number;
          link: string | null;
        }[]
      ).map((b) => [b.i, b.link])
    );
    let same = 0;
    for (const b of world.burgs) {
      const want = captured.get(b.id);
      if (want === null || want === undefined) {
        expect(b.link.url).toBeUndefined();
        continue;
      }
      expect(b.link.url).toBe(want);
      if (b.link.kind === 'city') parseWatabouUrl(b.link.url as string);
      same++;
    }
    expect(world.burgs).toHaveLength(637);
    expect(same).toBe(621);
  });

  it('reads the .map and the Full JSON as the same world', () => {
    const a = readWorld(file('world-Full.json'));
    const b = readWorld(file('world-123456789.map'));
    const strip = (w: World) =>
      JSON.parse(
        JSON.stringify({
          ...w,
          format: undefined,
          hasGeometry: undefined,
          warnings: undefined,
          notices: undefined,
          burgs: w.burgs.map((x) => ({
            ...x,
            link: undefined,
            haven: undefined,
            coast: undefined,
            island: undefined,
            height: undefined,
            temperature: undefined,
          })),
        })
      );
    expect(strip(b)).toEqual(strip(a));
    // and the links the .map can give are the same
    for (const [i, burgA] of a.burgs.entries()) {
      const url = b.burgs[i].link.url;
      if (url !== undefined) expect(url).toBe(burgA.link.url);
    }
    expect(b.burgs.filter((x) => x.link.kind === 'city' && x.link.url !== undefined)).toHaveLength(
      223
    );
  });
});

describe('readWorld: village maps of small burgs', () => {
  function edit(change: (data: Json) => void): World {
    const data = JSON.parse(FULL.toString('utf-8'));
    change(data);
    return readWorld(JSON.stringify(data));
  }
  const addGroup = (d: Json, name: string, preview: string | null): void =>
    d.settings.options.map.burgs.groups.push({ name, active: true, order: 9, preview });

  it('gives a village link to the villages and a city link to the towns and cities', () => {
    for (const b of full.burgs) {
      if (b.group === 'village') expect(b.link.kind).toBe('village');
      if (b.group === 'capital' || b.group === 'city' || b.group === 'town') {
        expect(b.link.kind).toBe('city');
      }
    }
    expect(full.burgs.filter((b) => b.link.kind === 'village').map((b) => b.id)).toEqual([
      20, 30, 94,
    ]);
  });

  it('reads a village link back with the village parser, seed from the world and the burg', () => {
    for (const b of full.burgs.filter((x) => x.link.kind === 'village')) {
      const params = parseVillageUrl(b.link.url as string);
      expect(params.seed).toBe(`123456789${String(b.id).padStart(4, '0')}`);
      expect(params.name).toBe(b.name);
      expect(params.pop).toBe(b.people);
    }
  });

  it('gives the same village link on every read', () => {
    const again = readWorld(FULL);
    expect(again.burgs.map((b) => b.link.url)).toEqual(full.burgs.map((b) => b.link.url));
  });

  it("writes Azgaar's snow as the village generator's cold style", () => {
    const world = edit((d) => {
      const cellOf = d.pack.burgs.find((b: Json) => b.i === 20).cell;
      const cell = d.pack.cells.find((c: Json) => c.i === cellOf);
      cell.biome = 9;
    });
    expect(parseVillageUrl(burg(world, 20).link.url as string).style).toBe('cold');
    expect(burg(world, 20).link.url).not.toMatch(/style=snow/);
  });

  it('makes a village map of a hamlet whose group has the city preview', () => {
    const world = edit((d) => {
      addGroup(d, 'hamlet', 'watabou-city');
      d.pack.burgs[1].group = 'hamlet';
    });
    expect(burg(world, 1).link.kind).toBe('village');
  });

  it('draws the line for a group the user made at 1000 people', () => {
    const at = (population: number) =>
      edit((d) => {
        addGroup(d, 'outpost', 'watabou-city');
        d.pack.burgs[1].group = 'outpost';
        d.pack.burgs[1].population = population;
      });
    const small = burg(at(1), 1).link;
    expect(burg(at(1), 1).people).toBe(1000);
    expect(small.kind).toBe('village');
    expect(small.exact).toBe(false);
    expect(small.reason).toMatch(/small burgs/);
    expect(burg(at(1.001), 1).people).toBe(1001);
    expect(burg(at(1.001), 1).link.kind).toBe('city');
  });

  it('leaves a town of few people on the city generator, and sends a group with no preview by its people', () => {
    const world = edit((d) => {
      d.pack.burgs[1].population = 0.05;
    });
    expect(burg(world, 1).link.kind).toBe('city');
    expect(burg(full, 94).link.kind).toBe('village');
    const big = edit((d) => {
      d.pack.burgs[8].population = 400; // the fort, now more than 1000 people
    });
    const fort = burg(big, 94);
    expect(fort.people).toBeGreaterThan(1000);
    expect(fort.link.kind).toBe('city');
    expect(fort.link.exact).toBe(false);
    expect(fort.link.reason).toMatch(/no watabou preview in Azgaar: a city map by its population/);
    expect(fort.link.url).toBeDefined();
  });
});

describe('notices', () => {
  it('gives each warning a code, its values and the same English text', () => {
    for (const name of ['world-full.json', 'world-minimal.json', 'world.map']) {
      const world = readWorld(read(name));
      expect(world.notices.map((entry) => entry.text)).toEqual(world.warnings);
    }
  });

  it('names the version and the missing cell data', () => {
    const full = readWorld(read('world-full.json'));
    expect(full.notices).toEqual([
      expect.objectContaining({
        code: 'version',
        params: { version: full.version, tested: TESTED_AZGAAR_VERSION },
      }),
    ]);
    const codes = (name: string) => readWorld(read(name)).notices.map((entry) => entry.code);
    expect(codes('world-minimal.json')).toContain('minimalNoCells');
    expect(codes('world.map')).toContain('approximateCells');
  });
  it('counts the burgs left out', () => {
    const burgs: unknown[] = [0];
    for (let i = 1; i <= MAX_BURGS + 5; i++) burgs.push({ i, name: `B${i}`, population: 1 });
    const text = JSON.stringify({ info: { version: '1.162.0', seed: '1' }, pack: { burgs } });
    expect(readWorld(text).notices).toContainEqual(
      expect.objectContaining({ code: 'burgsLeftOut', params: { limit: MAX_BURGS, skipped: 5 } })
    );
  });
});

describe('the form of a province', () => {
  it('is read and written to the world block, with its seat', () => {
    const raw = JSON.parse(fs.readFileSync(path.join(FIXTURES, 'world-full.json'), 'utf-8'));
    raw.pack.provinces[1].formName = '  March\u0007 ';
    const world = readWorld(JSON.stringify(raw));
    const burg = world.burgs.find((b) => b.province?.id === raw.pack.provinces[1].i)!;
    expect(worldBlock(world, burg).province).toMatchObject({
      formName: 'March',
      seat: raw.pack.provinces[1].burg,
    });
  });
});
