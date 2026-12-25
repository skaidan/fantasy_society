import fs from 'fs';
import path from 'path';
import { readWorld, type World, type WorldBurg } from '../../src/azgaar';
import { buildLink, wantsVillageMap, type LinkBurg } from '../../src/azgaar/links';

const MAP = fs.readFileSync(path.join(__dirname, 'fixtures', 'world.map'), 'utf-8').split('\r\n');
const SPACING = 12;
const CELLS_X = 128;
const CELLS_Y = 61;
const at = (col: number, row: number): number => row * CELLS_X + col;

/** The fixture map with a grid of dry land and the water cells given (index to point). */
function withWater(
  water: Record<number, [number, number]>,
  keepPoints = true,
  features?: Record<number, number>
): World {
  const records = [...MAP];
  const grid = JSON.parse(records[6]);
  const heights = new Array<number>(CELLS_X * CELLS_Y).fill(40);
  for (const [index, point] of Object.entries(water)) {
    heights[Number(index)] = 10;
    grid.points[Number(index)] = point;
  }
  records[6] = keepPoints ? JSON.stringify(grid) : '';
  records[7] = heights.join(',');
  if (features !== undefined) {
    const ids = new Array<number>(CELLS_X * CELLS_Y).fill(0);
    for (const [index, id] of Object.entries(features)) ids[Number(index)] = id;
    records[9] = ids.join(',');
  }
  return readWorld(records.join('\r\n'));
}
const burg = (world: World, id: number): WorldBurg => {
  const found = world.burgs.find((b) => b.id === id);
  if (found === undefined) throw new Error(`no burg ${id}`);
  return found;
};
const param = (url: string | undefined, key: string): string | null =>
  new URL(url ?? 'https://x.invalid/').searchParams.get(key);

// burg 1 (a port): x 655.48, y 356.72 -> column 54, row 29
const PORT = { col: 54, row: 29, x: 655.48, y: 356.72 };

describe('the grid cell under a burg of a .map', () => {
  it('finds the cell as Azgaar does: floor of position over spacing', () => {
    expect(Math.floor(PORT.x / SPACING)).toBe(PORT.col);
    expect(Math.floor(PORT.y / SPACING)).toBe(PORT.row);
    // water only in the grid cell north of the burg, with its point due north
    const world = withWater({ [at(PORT.col, PORT.row - 1)]: [PORT.x, PORT.y - 10] });
    expect(param(burg(world, 1).link.url, 'coast')).toBe('1');
    expect(param(burg(world, 1).link.url, 'sea')).toBe('0.5');
  });

  it('gives the temperature of that cell to a village', () => {
    // burg 20: x 281.6, y 477.3 -> column 23, row 39
    const records = [...MAP];
    const temps = records[11].split(',');
    temps[at(23, 39)] = '2';
    records[11] = temps.join(',');
    const cold = burg(readWorld(records.join('\r\n')), 20).link.url ?? '';
    expect(param(cold, 'style')).toBe('cold');
    expect(param(burg(withWater({}), 20).link.url, 'style')).not.toBe('cold');
  });
});

describe('the water next to a port of a .map', () => {
  it('takes the nearest of the water cells around the burg', () => {
    const world = withWater({
      [at(PORT.col, PORT.row - 1)]: [PORT.x, PORT.y - 12], // north, far
      [at(PORT.col, PORT.row + 1)]: [PORT.x, PORT.y + 4], // south, near
    });
    expect(param(burg(world, 1).link.url, 'sea')).toBe('1.5');
  });

  it('turns the direction into the sea value Azgaar writes', () => {
    const west = withWater({ [at(PORT.col - 1, PORT.row)]: [PORT.x - 10, PORT.y] }); // due west
    expect(param(burg(west, 1).link.url, 'sea')).toBe('1');
  });

  it('looks further for a port than for a village (the grid is coarser than the map)', () => {
    const far = { [at(PORT.col, PORT.row - 6)]: [PORT.x, PORT.y - 60] as [number, number] };
    expect(param(burg(withWater(far), 1).link.url, 'coast')).toBe('1');
    const none = withWater({ [at(PORT.col, PORT.row - 9)]: [PORT.x, PORT.y - 90] });
    expect(param(burg(none, 1).link.url, 'coast')).toBe('0');
    expect(burg(none, 1).link.url).toBeDefined();
  });

  it('takes the water of the feature the port names, not a nearer water of another one', () => {
    // burg 1 is a port of feature 1: a lake (feature 2) is next to it, the sea (feature 1) is 5 rings north
    const lake = at(PORT.col - 1, PORT.row);
    const sea = at(PORT.col, PORT.row - 5);
    const world = withWater({ [lake]: [PORT.x - 10, PORT.y], [sea]: [PORT.x, PORT.y - 50] }, true, {
      [lake]: 2,
      [sea]: 1,
    });
    expect(param(burg(world, 1).link.url, 'sea')).toBe('0.5');
    // the same grid with no feature ids keeps the nearest water
    const plain = withWater({ [lake]: [PORT.x - 10, PORT.y], [sea]: [PORT.x, PORT.y - 50] });
    expect(param(burg(plain, 1).link.url, 'sea')).toBe('1');
  });

  it('falls back to any water when no cell has the feature of the port', () => {
    const water = at(PORT.col, PORT.row - 2);
    const world = withWater({ [water]: [PORT.x, PORT.y - 20] }, true, { [water]: 7 });
    expect(param(burg(world, 1).link.url, 'coast')).toBe('1');
    expect(burg(world, 1).link.exact).toBe(false);
  });
});

describe('a .map without grid points', () => {
  it('keeps no link for a port or a village, and says why', () => {
    const old = withWater({}, false);
    expect(burg(old, 1).link.url).toBeUndefined();
    expect(burg(old, 1).link.reason).toMatch(/port needs/);
    expect(burg(old, 20).link.url).toBeUndefined();
  });
});

describe('a group with no preview', () => {
  const settings = readWorld(MAP.join('\r\n')).settings;
  const base: LinkBurg = {
    id: 94,
    name: 'Fort',
    cell: 3440,
    population: 1,
    port: false,
    citadel: false,
    walls: false,
    plaza: false,
    temple: false,
    shanty: false,
    preview: null,
    group: 'monastery',
    groupKnown: true,
  };
  const cells = {
    hasCells: true,
    hasGeometry: true,
    river: () => 0,
    biome: () => 5,
    routes: () => undefined,
    routeGroup: () => undefined,
    confluence: () => 0,
    haven: () => 0,
    point: () => undefined,
    temperature: () => 15,
    featureCells: () => undefined,
  };

  it('goes to the village map by its people, up to the limit', () => {
    expect(wantsVillageMap(base, settings)).toBe(true);
    const link = buildLink(base, '123456789', settings, cells);
    expect(link.kind).toBe('village');
    expect(link.exact).toBe(false);
    expect(link.reason).toMatch(/no watabou preview in Azgaar: a village map by its population/);
  });

  it('goes to the city map above the limit', () => {
    const big = { ...base, population: 100000 };
    expect(wantsVillageMap(big, settings)).toBe(false);
    const link = buildLink(big, '123456789', settings, cells);
    expect(link.kind).toBe('city');
    expect(link.exact).toBe(false);
    expect(link.reason).toMatch(/a city map by its population/);
  });

  it('leaves a group that is not in the settings without a link', () => {
    const link = buildLink({ ...base, groupKnown: false }, '123456789', settings, cells);
    expect(link.kind).toBe('none');
  });

  it('keeps the dwelling generator for a dwelling preview', () => {
    const link = buildLink({ ...base, preview: 'watabou-dwelling' }, '1', settings, cells);
    expect(link.kind).toBe('dwelling');
    expect(link.exact).toBe(true);
  });
});
