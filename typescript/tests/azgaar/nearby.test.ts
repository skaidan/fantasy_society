import fs from 'fs';
import path from 'path';
import Ajv2020 from 'ajv/dist/2020';
import { compassDirection, MAX_NEARBY, nearbyBurgs, routeBetween } from '../../src/azgaar/nearby';
import { readWorld, worldBlock, type World } from '../../src/azgaar';
import { maplessProfile } from '../../src/azgaar/profiles';

const ROOT = path.join(__dirname, '..', '..', '..');
const FIXTURES = path.join(__dirname, 'fixtures');
const full = readWorld(fs.readFileSync(path.join(FIXTURES, 'world-full.json')));
const minimal = readWorld(fs.readFileSync(path.join(FIXTURES, 'world-minimal.json')));
const map = readWorld(fs.readFileSync(path.join(FIXTURES, 'world.map')));
const schema = JSON.parse(
  fs.readFileSync(path.join(ROOT, 'data', 'city_profiles', 'city-profile.schema.json'), 'utf-8')
);
const validate = new Ajv2020({ allErrors: true, strict: true }).compile(schema);
const burg = (world: World, id: number) => world.burgs.find((b) => b.id === id)!;

describe('compassDirection', () => {
  const here = { x: 100, y: 100 };

  it('says south for a larger y, because the map grows downwards', () => {
    expect(compassDirection(here, { x: 100, y: 150 })).toBe('S');
    expect(compassDirection(here, { x: 100, y: 50 })).toBe('N');
  });

  it('gives each of the eight points', () => {
    const at = (dx: number, dy: number) => compassDirection(here, { x: 100 + dx, y: 100 + dy });
    expect(at(50, 0)).toBe('E');
    expect(at(50, -50)).toBe('NE');
    expect(at(0, -50)).toBe('N');
    expect(at(-50, -50)).toBe('NW');
    expect(at(-50, 0)).toBe('W');
    expect(at(-50, 50)).toBe('SW');
    expect(at(0, 50)).toBe('S');
    expect(at(50, 50)).toBe('SE');
  });

  it('puts the edges of a sector on the nearer point', () => {
    expect(compassDirection(here, { x: 200, y: 79 })).toBe('E');
    expect(compassDirection(here, { x: 200, y: 20 })).toBe('NE');
    expect(compassDirection(here, { x: 20, y: 200 })).toBe('SW');
    expect(compassDirection(here, { x: 99, y: 101 })).toBe('SW');
  });

  it('does not fail for two burgs on the same spot', () => {
    expect(compassDirection(here, here)).toBe('E');
  });
});

describe('nearbyBurgs', () => {
  it('lists the five nearest burgs, nearest first', () => {
    const near = nearbyBurgs(full, burg(full, 1));
    expect(near.map((n) => n.id)).toEqual([16, 2, 94, 69, 20]);
    const distances = near.map((n) => n.distance as number);
    expect(distances).toEqual([...distances].sort((a, b) => a - b));
    expect(near).toHaveLength(MAX_NEARBY);
  });

  it('never lists the burg itself and gives fewer when the world is small', () => {
    const lone = { ...full, burgs: [burg(full, 1), burg(full, 2)] };
    expect(nearbyBurgs(lone, burg(full, 1)).map((n) => n.id)).toEqual([2]);
    expect(nearbyBurgs({ ...full, burgs: [burg(full, 1)] }, burg(full, 1))).toEqual([]);
  });

  it('breaks a tie of distance by the lower id', () => {
    const a = { ...burg(full, 1), id: 1, x: 0, y: 0 };
    const b = { ...burg(full, 2), id: 9, x: 10, y: 0 };
    const c = { ...burg(full, 3), id: 5, x: 0, y: 10 };
    const world = { ...full, burgs: [a, b, c] };
    expect(nearbyBurgs(world, a).map((n) => n.id)).toEqual([5, 9]);
  });

  it('tells where each lies: the map grows down, so a larger y is south', () => {
    const near = nearbyBurgs(full, burg(full, 1));
    expect(near.find((n) => n.id === 16)?.direction).toBe('NW');
    expect(near.find((n) => n.id === 2)?.direction).toBe('SE');
    expect(near.find((n) => n.id === 20)?.direction).toBe('W');
  });

  it('measures in the unit and the scale of the map, and not at all without them', () => {
    const near = nearbyBurgs(full, burg(full, 1));
    expect(near[0]).toMatchObject({ distance: 110.2, unit: 'km' });
    const unitless = { ...full, settings: { ...full.settings, distance: undefined } };
    for (const n of nearbyBurgs(unitless, burg(full, 1))) {
      expect(n).not.toHaveProperty('distance');
      expect(n).not.toHaveProperty('unit');
    }
  });

  it('cleans the names, the unit and the state of what the file says', () => {
    const rude = { ...burg(full, 16), name: ' Bad\u0000\n  name ', group: '\u0007' };
    const world = {
      ...full,
      burgs: [burg(full, 1), rude],
      settings: { ...full.settings, distance: { unit: 'le\u0001agues', scale: 1 } },
    };
    const [entry] = nearbyBurgs(world, burg(full, 1));
    expect(entry.name).toBe('Bad name');
    expect(entry).not.toHaveProperty('group');
    expect(entry.unit).toBe('le agues');
    const nameless = { ...rude, name: '   ' };
    expect(nearbyBurgs({ ...world, burgs: [burg(full, 1), nameless] }, burg(full, 1))[0].name).toBe(
      'Burg 16'
    );
  });
});

describe('what routes join', () => {
  it('links two burgs that follow one another along a road, and not the ones with one between', () => {
    expect(routeBetween(full, 16, 1)).toBe('road');
    expect(routeBetween(full, 1, 2)).toBe('road');
    expect(routeBetween(full, 16, 2)).toBeUndefined();
    expect(routeBetween(full, 2, 94)).toBe('trail');
    expect(routeBetween(full, 20, 3)).toBe('trail');
  });

  it('does not depend on the order of the two burgs', () => {
    expect(routeBetween(full, 94, 69)).toBe('trail');
    expect(routeBetween(full, 69, 94)).toBe('trail');
  });

  it('tells a sea route through the haven of a port, in the Full JSON only', () => {
    expect(routeBetween(full, 2, 30)).toBe('sea');
    expect(routeBetween(minimal, 2, 30)).toBeUndefined();
    expect(routeBetween(map, 2, 30)).toBeUndefined();
  });

  it('is the same in the Full JSON, the Minimal JSON and the .map for roads and trails', () => {
    for (const world of [minimal, map]) {
      for (const [a, b] of [
        [16, 1],
        [1, 2],
        [2, 94],
        [94, 69],
        [20, 3],
      ]) {
        expect(routeBetween(world, a, b)).toBe(routeBetween(full, a, b));
      }
    }
  });

  it('keeps the best kind when two routes join the same pair', () => {
    const both = {
      ...full,
      routes: [
        {
          id: 1,
          group: 'searoutes',
          cells: [burg(full, 1).haven as number, burg(full, 2).haven as number],
        },
        { id: 2, group: 'trails', cells: [burg(full, 1).cell, burg(full, 2).cell] },
      ],
    };
    expect(routeBetween(both, 1, 2)).toBe('trail');
    expect(routeBetween({ ...both, routes: [both.routes[0]] }, 1, 2)).toBe('sea');
  });

  it('ignores a route group the user made', () => {
    const odd = {
      ...full,
      routes: [{ id: 1, group: 'ferries', cells: [burg(full, 1).cell, burg(full, 2).cell] }],
    };
    expect(routeBetween(odd, 1, 2)).toBeUndefined();
  });
});

describe('the nearby list in the profile', () => {
  it('is in the world block, with the id of the burg, and validates against the schema', () => {
    for (const world of [full, minimal, map]) {
      for (const b of world.burgs) {
        const profile = maplessProfile(b, world);
        expect(profile.world?.id).toBe(b.id);
        expect(profile.world?.nearby?.length).toBeGreaterThan(0);
        expect(validate(profile)).toBe(true);
      }
    }
  });

  it('gives the same burgs and directions whatever the format', () => {
    const slim = (world: World) =>
      worldBlock(world, burg(world, 94)).nearby?.map((n) => [n.id, n.direction, n.distance]);
    expect(slim(minimal)).toEqual(slim(full));
    expect(slim(map)).toEqual(slim(full));
  });

  it('is left out when the world has one burg', () => {
    const alone = { ...full, burgs: [burg(full, 1)] };
    expect(worldBlock(alone, burg(full, 1))).not.toHaveProperty('nearby');
  });
});
