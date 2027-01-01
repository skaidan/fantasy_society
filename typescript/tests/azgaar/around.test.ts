import fs from 'fs';
import path from 'path';
import { aroundOf, MAX_AROUND, MAX_AROUND_NOTE } from '../../src/azgaar/around';
import { readWorld } from '../../src/azgaar/read';
import type { World, WorldMarker } from '../../src/azgaar/types';
import { worldBlock } from '../../src/azgaar/worldBlock';

const FIXTURE = path.join(__dirname, 'fixtures', 'world-1163.map');
const world = (): World => readWorld(fs.readFileSync(FIXTURE, 'utf-8'));

const marker = (id: number, extra: Partial<WorldMarker> = {}): WorldMarker => ({
  id,
  name: `Place ${id}`,
  type: 'ruins',
  cell: 100 + id,
  x: 14 + id / 10,
  y: 5,
  ...extra,
});

describe('the places around a burg', () => {
  it('lists the markers and battles within a day, nearest first', () => {
    const w = world();
    expect(worldBlock(w, w.burgs[0]).around).toEqual([
      {
        type: 'volcanoes',
        name: 'Mount Smoke',
        note: 'An active volcano.',
        direction: 'N',
        distance: 8,
        unit: 'km',
      },
      {
        type: 'sacred-forests',
        name: 'Green Wood',
        direction: 'S',
        distance: 20,
        unit: 'km',
      },
      {
        type: 'ruins',
        name: 'Old Hall',
        note: 'A hall with no roof.',
        direction: 'E',
        distance: 20,
        unit: 'km',
        by: 'road',
      },
    ]);
  });

  it('tells a battle of the Chronicle with its war, from another burg', () => {
    const w = world();
    const found = aroundOf(w, w.burgs[1]).find((place) => place.type === 'battle');
    expect(found).toMatchObject({
      name: 'Fight at the Ford',
      year: 1027,
      war: 'Alder-Brackian War',
      direction: 'NW',
    });
  });

  it('says nothing without a unit and a scale it can measure', () => {
    const w = world();
    w.settings.distance = undefined;
    expect(aroundOf(w, w.burgs[0])).toEqual([]);
    w.settings.distance = { unit: 'spans', scale: 2 };
    expect(aroundOf(w, w.burgs[0])).toEqual([]);
    expect(worldBlock(w, w.burgs[0])).not.toHaveProperty('around');
  });

  it('measures a day in the unit of the map', () => {
    const w = world();
    w.settings.distance = { unit: 'lg', scale: 1 };
    w.events = [];
    w.markers = [marker(1, { x: 23 }), marker(2, { x: 25 })];
    expect(aroundOf(w, w.burgs[0]).map((place) => place.name)).toEqual(['Place 1']);
  });

  it('caps the list and the note, and drops what is not a place', () => {
    const w = world();
    w.events = [];
    w.markers = [
      ...Array.from({ length: 20 }, (_, i) => marker(i + 1, { note: 'word '.repeat(100) })),
      marker(30, { type: 'Bad Type!' }),
      marker(31, { x: undefined, y: undefined }),
      marker(32, { x: 14 }),
    ];
    const around = aroundOf(w, w.burgs[0]);
    expect(around).toHaveLength(MAX_AROUND);
    expect(around.map((place) => place.name).slice(0, 2)).toEqual(['Place 1', 'Place 2']);
    expect(Array.from(around[0].note ?? '').length).toBeLessThanOrEqual(MAX_AROUND_NOTE);
  });
});
