import fs from 'fs';
import path from 'path';
import Ajv2020 from 'ajv/dist/2020';
import {
  hubsOf,
  readWorld,
  travelOf,
  worldBlock,
  type World,
  type WorldBurg,
} from '../../src/azgaar';
import { maplessProfile } from '../../src/azgaar/profiles';

const ROOT = path.join(__dirname, '..', '..', '..');
const FIXTURES = path.join(__dirname, 'fixtures');
const full = readWorld(fs.readFileSync(path.join(FIXTURES, 'world-full.json')));
const schema = JSON.parse(
  fs.readFileSync(path.join(ROOT, 'data', 'city_profiles', 'city-profile.schema.json'), 'utf-8')
);
const validate = new Ajv2020({ allErrors: true, strict: true }).compile(schema);
const burg = (world: World, id: number) => world.burgs.find((b) => b.id === id)!;

/** A small world: cell n is the point (n * 10, 0) unless a route says otherwise; 1 unit a pixel. */
function small(
  burgs: [id: number, cell: number, port?: boolean, state?: number][],
  routes: [group: string, cells: number[], ys?: number[]][]
): World {
  return {
    ...full,
    settings: { ...full.settings, distance: { unit: 'km', scale: 1 } },
    markers: [],
    burgs: burgs.map(([id, cell, port = false, state = 1]): WorldBurg => {
      const base = burg(full, 1);
      return {
        ...base,
        id,
        cell,
        port,
        capital: false,
        haven: undefined,
        name: `B${id}`,
        state: { ...base.state!, id: state, name: `S${state}` },
      };
    }),
    routes: routes.map(([group, cells, ys], i) => ({
      id: i,
      group,
      cells,
      points: cells.map((cell, j): [number, number] => [cell * 10, ys?.[j] ?? 0]),
    })),
  };
}

describe('travel along the routes', () => {
  it('takes the shortest way, over the kinds of route, not the fewest segments', () => {
    const world = small(
      [
        [1, 0],
        [2, 4, false, 2],
      ],
      [
        ['roads', [0, 4], [0, 100]],
        ['trails', [0, 1, 2]],
        ['roads', [2, 3, 4]],
      ]
    );
    world.routes[0].points = [
      [0, 0],
      [400, 0],
    ];
    const [way] = travelOf(world, world.burgs[0]);
    expect(way).toMatchObject({ id: 2, distance: 40, unit: 'km', border: true, state: 'S2' });
    expect(way.legs).toEqual([
      { by: 'road', distance: 20 },
      { by: 'trail', distance: 20 },
    ]);
  });

  it('goes to sea and back to land only at a port', () => {
    const routes: Parameters<typeof small>[1] = [
      ['roads', [0, 1]],
      ['searoutes', [1, 2, 3]],
      ['roads', [3, 4]],
    ];
    const burgs = (port: boolean) =>
      small(
        [
          [1, 0],
          [2, 1, port],
          [3, 3, port],
          [4, 4],
        ],
        routes
      );
    const open = burgs(true);
    const closed = burgs(false);
    expect(travelOf(open, open.burgs[0]).map((t) => t.id)).toEqual([2, 3, 4]);
    expect(travelOf(open, open.burgs[0])[2].legs.map((l) => l.by)).toEqual(['road', 'sea']);
    expect(travelOf(closed, closed.burgs[0]).map((t) => t.id)).toEqual([2]);
  });

  it('keeps the eight nearest and says nothing without routes, a unit or a scale', () => {
    const line = [...Array(12).keys()];
    const world = small(
      line.map((i) => [i + 1, i]),
      [['roads', line]]
    );
    expect(travelOf(world, world.burgs[0]).map((t) => t.id)).toEqual([2, 3, 4, 5, 6, 7, 8, 9]);
    const first = world.burgs[0];
    expect(travelOf({ ...world, routes: [] }, first)).toEqual([]);
    for (const distance of [undefined, { unit: 'cubits', scale: 1 }, { unit: 'km', scale: 0 }]) {
      const settings = { ...world.settings, distance };
      expect(travelOf({ ...world, settings }, first)).toEqual([]);
    }
  });

  it('gives the hubs the way to each other, and only the hubs', () => {
    const line = [...Array(12).keys()];
    const world = small(
      line.map((i) => [i + 1, i]),
      [['roads', line]]
    );
    world.burgs[11].capital = true;
    world.burgs[11].people = 1;
    const to = hubsOf(world, world.burgs[11]);
    // one capital: the five biggest burgs join it
    expect(to).toHaveLength(5);
    expect(hubsOf(world, world.burgs[10])).toEqual([]);
  });

  it('writes travel in the profiles of the fixtures, valid by the schema', () => {
    const block = worldBlock(full, burg(full, 1));
    expect(block.travel?.map((t) => t.id)).toContain(2);
    expect(block.travel?.[0].legs.length).toBeGreaterThan(0);
    const profile = maplessProfile(burg(full, 1), full);
    expect(validate(profile)).toBe(true);
  });
});
