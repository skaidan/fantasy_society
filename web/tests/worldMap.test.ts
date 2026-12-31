import { burgMap, looksLikeCityExport, replaceProfile } from '../src/burgMap';
import { mapSvgOf } from '../src/lib';
import { loadWorldBytes } from '../src/worldFile';
import { burgDots, imageSvg, mapSize, nearestBurg, placeDots } from '../src/worldMap';
import type { World, WorldBurg } from '../src/lib';
import { readFileSync } from 'node:fs';
import { join } from 'node:path';

const SVG =
  '<svg id="map" width="800" height="600">\n<g id="viewbox" transform="translate(5 5) scale(2)">' +
  '<script>alert(1)</script><g id="labels"><text>Ñandú</text></g></g></svg>';

/** A small `.map`: the header, the settings, the SVG in record 5 and one burg in record 15. */
function mapText(svg: string): string {
  const records = Array.from({ length: 40 }, () => '');
  records[0] = '1.163.2|File|2026-01-01|42|1600|900|1';
  records[1] = '{}';
  records[5] = svg;
  records[15] = JSON.stringify([
    {},
    { i: 1, name: 'Ash Ford', cell: 1, x: 10, y: 20, population: 2, capital: 1 },
  ]);
  return records.join('\r\n');
}

const burg = (id: number, x: number, y: number, extra: Partial<WorldBurg> = {}): WorldBurg =>
  ({ id, x, y, capital: false, ...extra }) as WorldBurg;

const world = (burgs: WorldBurg[], extra: Partial<World> = {}): World =>
  ({ burgs, ...extra }) as World;

describe('the drawing of a .map', () => {
  it('is the svg record, with CRLF inside it repaired', () => {
    const svg = mapSvgOf(mapText(SVG.replace('\n', '\r\n')));
    expect(svg).toBe(SVG);
  });

  it('is read from base64 text too', () => {
    const text = Buffer.from(encodeURIComponent(mapText(SVG))).toString('base64');
    expect(mapSvgOf(text)).toBe(SVG);
  });

  it('is absent in a JSON export and in a .map without one', () => {
    expect(mapSvgOf('{"info":{}}')).toBeUndefined();
    expect(mapSvgOf(mapText(''))).toBeUndefined();
  });

  it('comes with the loaded world', async () => {
    const loaded = await loadWorldBytes(new TextEncoder().encode(mapText(SVG)));
    expect(loaded.svg).toBe(SVG);
    expect(loaded.world.burgs).toHaveLength(1);
  });

  it('is made into an image of the whole map', () => {
    const out = imageSvg(SVG, { width: 1600, height: 900 }) as string;
    const root = out.slice(0, out.indexOf('>'));
    expect(root).toContain('xmlns="http://www.w3.org/2000/svg"');
    expect(root).toContain('width="1600"');
    expect(root).toContain('height="900"');
    expect(root).toContain('viewBox="0 0 1600 900"');
    expect(out).not.toContain('transform=');
    expect(out).not.toContain('script');
    expect(out).toContain('Ñandú');
    expect(out).toContain('<style>#coastline{fill:none}');
  });

  it('refuses what is not an svg', () => {
    expect(imageSvg('<html></html>', { width: 1, height: 1 })).toBeUndefined();
  });
});

describe('the simple map of a JSON export', () => {
  const burgs = [
    burg(1, 100, 50, { capital: true, state: { id: 2 } as WorldBurg['state'] }),
    burg(2, 300, 200),
    burg(3, Number.NaN, 0),
  ];

  it('takes the size of the file, else what holds the burgs', () => {
    expect(mapSize(world(burgs, { width: 1000, height: 500 }))).toEqual({
      width: 1000,
      height: 500,
    });
    expect(mapSize(world(burgs.slice(0, 2)))).toEqual({ width: 315, height: 210 });
    expect(mapSize(world([]))).toEqual({ width: 1000, height: 1000 });
  });

  it('has a dot per placed burg, coloured by state, capitals on top', () => {
    expect(burgDots(world(burgs))).toEqual([
      { id: 2, x: 300, y: 200, tone: null, capital: false },
      { id: 1, x: 100, y: 50, tone: 2, capital: true },
    ]);
  });

  it('picks the nearest burg within the radius, among those allowed', () => {
    const dots = burgDots(world(burgs));
    expect(nearestBurg(dots, 104, 53, 10)).toBe(1);
    expect(nearestBurg(dots, 200, 125, 10)).toBeUndefined();
    expect(nearestBurg(dots, 200, 125, 500, new Set([2]))).toBe(2);
    expect(nearestBurg(dots, 101, 50, 10, new Set([2]))).toBeUndefined();
  });
});

describe('the city map of a burg', () => {
  const text = readFileSync(
    join(__dirname, '..', '..', 'data', 'samples', 'underhill.json'),
    'utf-8'
  );
  const load = async () => loadWorldBytes(new TextEncoder().encode(mapText(SVG)));

  it('has the name, people and seed of the burg and the world block', async () => {
    const { world: loaded } = await load();
    const map = burgMap(loaded, loaded.burgs[0], text, 'ash_ford (2).json');
    expect(map.fileName).toBe('1-ash-ford.json');
    expect(map.otherName).toBeUndefined();
    expect(map.built.profile.name).toBe('Ash Ford');
    expect(map.built.profile.population).toBe(loaded.burgs[0].people);
    expect(map.built.profile.world?.id).toBe(1);
    expect(map.built.profile.mapless).toBeUndefined();
    expect(map.built.profile.districts.length).toBeGreaterThan(0);
  });

  it('says the name of a file of another city, and keeps the burg', async () => {
    const { world: loaded } = await load();
    const map = burgMap(loaded, loaded.burgs[0], text, 'underhill.json');
    expect(map.otherName).toBe('underhill');
    expect(map.built.profile.name).toBe('Ash Ford');
    expect(map.built.profile.source).toBeUndefined();
  });

  it('refuses a file that is not a city export', async () => {
    const { world: loaded } = await load();
    expect(() => burgMap(loaded, loaded.burgs[0], '{"info":{}}', 'x.json')).toThrow();
  });

  it("replaces only that burg's profile", () => {
    const files = '[{"name":"1-a.json","profile":{"a":1}},{"name":"2-b.json","profile":{"b":2}}]';
    expect(JSON.parse(replaceProfile(files, '2-b.json', '{"b":3}'))).toEqual([
      { name: '1-a.json', profile: { a: 1 } },
      { name: '2-b.json', profile: { b: 3 } },
    ]);
    expect(() => replaceProfile(files, '3-c.json', '{}')).toThrow('3-c.json');
  });

  it('tells a city export from an Azgaar one', () => {
    expect(looksLikeCityExport(text)).toBe(true);
    expect(looksLikeCityExport('{"info":{},"pack":{}}')).toBe(false);
  });
});

describe('placeDots', () => {
  it('marks the markers within a day of the burg, and nothing for a burg that is not there', () => {
    const w = {
      ...world([burg(1, 0, 0, { cell: 1 })]),
      settings: { distance: { unit: 'km', scale: 1 } } as World['settings'],
      markers: [
        { id: 0, type: 'ruins', name: 'Near', cell: 2, x: 10, y: 0 },
        { id: 1, type: 'ruins', name: 'Far', cell: 3, x: 500, y: 0 },
      ],
      events: [],
      routes: [],
    };
    expect(placeDots(w, 1)).toEqual([{ x: 10, y: 0, name: 'Near' }]);
    expect(placeDots(w, 9)).toEqual([]);
  });
});
