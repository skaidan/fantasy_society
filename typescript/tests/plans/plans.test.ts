import { describe, it, expect } from '@jest/globals';
import * as fs from 'fs';
import * as path from 'path';
import { City } from '../../src/models/City';
import { BuildingClassifier } from '../../src/services/BuildingClassifier';
import { fnv1a } from '../../src/watabou/url';
import {
  DWELLINGS_TAGS,
  MAX_PLAN_SEED,
  ONE_PAGE_DUNGEON_TAGS,
  PLAN_RULES,
  PlanUrlError,
  buildingId,
  buildingPlan,
  cellSizeFromAreas,
  decodePlan,
  dwellingsUrl,
  encodePlan,
  footprintToPlan,
  onePageDungeonUrl,
  parseDwellingsUrl,
  parseOnePageDungeonUrl,
  planSeed,
  polygonArea,
  type PlanPoint,
} from '../../src/plans';

describe('identity and plan seed', () => {
  it('builds the id', () => {
    expect(buildingId('9596342540477', 7)).toBe('building:9596342540477:7');
    expect(buildingId(12345, 0)).toBe('building:12345:0');
    expect(() => buildingId('x', -1)).toThrow(RangeError);
    expect(() => buildingId('x', 1.5)).toThrow(RangeError);
    expect(() => buildingId('', 1)).toThrow(RangeError);
  });

  it('gives fixed seeds', () => {
    expect(planSeed(12345, 0)).toBe(1646510171);
    expect(planSeed('abc', 99)).toBe(1428276702);
  });

  it('is 1 + fnv1a mod 2147483646, in range, and stable', () => {
    for (const [seed, index, expected] of [
      [12345, 0, 1 + (fnv1a('building:12345:0') % 2147483646)],
      ['abc', 99, 1 + (fnv1a('building:abc:99') % 2147483646)],
    ] as const) {
      expect(planSeed(seed, index)).toBe(expected);
    }
    for (let i = 0; i < 500; i++) {
      const seed = planSeed('s', i);
      expect(seed).toBeGreaterThanOrEqual(1);
      expect(seed).toBeLessThanOrEqual(MAX_PLAN_SEED);
    }
    expect(planSeed('s', 3)).toBe(planSeed('s', 3));
    expect(planSeed('s', 3)).not.toBe(planSeed('s', 4));
  });

  it('does not depend on the type', () => {
    const a = buildingPlan({ type: 'common_house', mapSeed: 5, index: 2 });
    const b = buildingPlan({ type: 'noble_estate', mapSeed: 5, index: 2 });
    expect(a.tool === 'dwellings' && b.tool === 'dwellings').toBe(true);
    if (a.tool === 'dwellings' && b.tool === 'dwellings') {
      expect(a.recipe.seed).toBe(b.recipe.seed);
    }
  });
});

describe('URLs', () => {
  it('builds a Dwellings URL with a footprint (golden)', () => {
    expect(
      dwellingsUrl({
        seed: 7,
        tags: ['low'],
        footprint: { plan: 'FFFFF0F0', w: 8, h: 4 },
        name: 'Test House',
      })
    ).toBe(
      'https://watabou.github.io/dwellings/?seed=7&tags=low&plan=FFFFF0F0&w=8&h=4&name=Test%20House'
    );
    expect(
      dwellingsUrl({ seed: 1341473638, tags: ['large', 'slab'], floors: 3, rooms: 'tavern' })
    ).toBe(
      'https://watabou.github.io/dwellings/?seed=1341473638&tags=large,slab&floors=3&rooms=tavern'
    );
  });

  it('builds a One Page Dungeon URL (golden)', () => {
    expect(onePageDungeonUrl({ seed: 1302341703, tags: ['large', 'winding'] })).toBe(
      'https://watabou.github.io/one-page-dungeon/?seed=1302341703&tags=large,winding'
    );
    expect(onePageDungeonUrl({ seed: 2, tags: ['no secrets'], name: 'Moon' })).toBe(
      'https://watabou.github.io/one-page-dungeon/?seed=2&tags=no%20secrets&name=Moon'
    );
  });

  it('has the valid tag lists', () => {
    expect(DWELLINGS_TAGS).toHaveLength(16);
    expect(ONE_PAGE_DUNGEON_TAGS).toHaveLength(30);
  });

  it('refuses bad recipes', () => {
    expect(() => dwellingsUrl({ seed: 0 })).toThrow(PlanUrlError);
    expect(() => dwellingsUrl({ seed: MAX_PLAN_SEED + 1 })).toThrow(PlanUrlError);
    expect(() => dwellingsUrl({ seed: 1.5 })).toThrow(PlanUrlError);
    expect(() => dwellingsUrl({ seed: 1, tags: ['smal'] })).toThrow(/not a Dwellings tag/);
    expect(() => dwellingsUrl({ seed: 1, tags: ['small', 'small'] })).toThrow(/twice/);
    expect(() => dwellingsUrl({ seed: 1, floors: 0 })).toThrow(PlanUrlError);
    expect(() => dwellingsUrl({ seed: 1, footprint: { plan: 'F', w: 12, h: 1 } })).toThrow(
      PlanUrlError
    );
    expect(() => dwellingsUrl({ seed: 1, footprint: { plan: 'FF', w: 2, h: 2 } })).toThrow(
      /needs 1/
    );
    expect(() => onePageDungeonUrl({ seed: 1, tags: ['small', 'secrets'] })).toThrow(PlanUrlError);
  });

  it('round-trips through the parsers', () => {
    const recipe = {
      seed: 99,
      tags: ['medium', 'basement'],
      floors: 2,
      rooms: 'tavern' as const,
      footprint: { plan: 'FFFFF0F0', w: 8, h: 4 },
      name: 'The Moon & Sun',
    };
    expect(parseDwellingsUrl(dwellingsUrl(recipe))).toEqual(recipe);
    const dungeon = { seed: 5, tags: ['no secrets', 'temple'], name: 'Moon' };
    expect(parseOnePageDungeonUrl(onePageDungeonUrl(dungeon))).toEqual(dungeon);
  });

  it('refuses other hosts and shapes', () => {
    for (const bad of [
      'https://evil.com/dwellings/?seed=1',
      'http://watabou.github.io/dwellings/?seed=1',
      'https://watabou.github.io@evil.com/dwellings/?seed=1',
      'https://user:pw@watabou.github.io/dwellings/?seed=1',
      'https://watabou.github.io:8443/dwellings/?seed=1',
      'https://watabou.github.io/city-generator/?seed=1',
      'https://watabou.github.io/one-page-dungeon/?seed=1',
      'https://watabou.github.io/dwellings/?seed=1&seed=2',
      'https://watabou.github.io/dwellings/?seed=1&tags=bogus',
      'https://watabou.github.io/dwellings/?seed=1&plan=FF',
      'https://watabou.github.io/dwellings/',
      'javascript:alert(1)',
      '',
      'not a url',
    ]) {
      expect(() => parseDwellingsUrl(bad)).toThrow(PlanUrlError);
    }
    expect(() => parseOnePageDungeonUrl('https://watabou.github.io/dwellings/?seed=1')).toThrow(
      PlanUrlError
    );
    expect(() => parseOnePageDungeonUrl('https://evil.com/one-page-dungeon/?seed=1')).toThrow(
      PlanUrlError
    );
  });

  it('ignores entrance, view and export', () => {
    expect(
      parseDwellingsUrl('https://watabou.github.io/dwellings/?seed=3&entrance=0102&view=plan')
    ).toEqual({ seed: 3 });
    expect(
      parseOnePageDungeonUrl('https://watabou.github.io/one-page-dungeon/?seed=3&export=json')
    ).toEqual({ seed: 3 });
  });
});

describe('building types', () => {
  const base = { mapSeed: 'moon', index: 4 };

  it('has a rule for every type', () => {
    for (const rule of Object.values(PLAN_RULES)) {
      if (rule.tool === 'dwellings') {
        for (const tag of rule.tags) expect(DWELLINGS_TAGS as readonly string[]).toContain(tag);
        expect(rule.floors).toBeGreaterThanOrEqual(1);
      } else if (rule.tool === 'one-page-dungeon') {
        for (const tag of rule.tags) {
          expect(ONE_PAGE_DUNGEON_TAGS as readonly string[]).toContain(tag);
        }
      }
    }
  });

  it.each(['warehouse', 'mill', 'forge', 'market', 'castle', 'other'] as const)(
    'gives no plan for %s',
    (type) => {
      const plan = buildingPlan({ ...base, type });
      expect(plan.tool).toBeNull();
      expect('reason' in plan && plan.reason.length > 0).toBe(true);
    }
  );

  it.each([
    'common_house',
    'tenement',
    'craftsman_workshop',
    'merchant_house',
    'noble_estate',
    'tavern',
    'inn',
    'guardhouse',
    'administrative',
  ] as const)('gives a valid Dwellings link for %s', (type) => {
    const plan = buildingPlan({ ...base, type });
    expect(plan.tool).toBe('dwellings');
    if (plan.tool === 'dwellings') {
      expect(parseDwellingsUrl(plan.url)).toEqual(plan.recipe);
      expect(plan.recipe.floors).toBeGreaterThanOrEqual(1);
    }
  });

  it('gives a One Page Dungeon link for a temple', () => {
    const plan = buildingPlan({ ...base, type: 'temple' });
    expect(plan.tool).toBe('one-page-dungeon');
    if (plan.tool === 'one-page-dungeon')
      expect(parseOnePageDungeonUrl(plan.url)).toEqual(plan.recipe);
  });

  it('sets rooms and floors by type and wealth', () => {
    const noble = buildingPlan({ ...base, type: 'noble_estate' });
    const tavern = buildingPlan({ ...base, type: 'tavern' });
    const poor = buildingPlan({ ...base, type: 'common_house', poor: true });
    const house = buildingPlan({ ...base, type: 'common_house' });
    if (noble.tool !== 'dwellings' || tavern.tool !== 'dwellings') throw new Error('no plan');
    if (poor.tool !== 'dwellings' || house.tool !== 'dwellings') throw new Error('no plan');
    expect(noble.recipe.rooms).toBe('gothic');
    expect(noble.recipe.floors).toBe(3);
    expect(tavern.recipe.rooms).toBe('tavern');
    expect(poor.recipe.floors).toBe(1);
    expect(house.recipe.floors).toBe(2);
  });

  it('adds the footprint when a polygon and a cell size come', () => {
    const square: PlanPoint[] = [
      [0, 0],
      [20, 0],
      [20, 20],
      [0, 20],
    ];
    const plan = buildingPlan({ ...base, type: 'common_house', polygon: square, cellSize: 5 });
    if (plan.tool !== 'dwellings') throw new Error('no plan');
    expect(plan.recipe.footprint).toEqual({ plan: 'FFFF', w: 4, h: 4 });
    expect(plan.url).toContain('plan=FFFF&w=4&h=4');
    expect(plan.footprint?.overlap).toBeGreaterThan(0.99);
  });
});

describe('plan encoding', () => {
  it('encodes the study example: an L of 8 by 4 is FFFFF0F0', () => {
    const row = (full: number) => Array.from({ length: 8 }, (_, i) => i < full);
    const grid = [row(8), row(8), row(4), row(4)];
    expect(encodePlan(grid)).toEqual({ plan: 'FFFFF0F0', w: 8, h: 4 });
    expect(decodePlan({ plan: 'FFFFF0F0', w: 8, h: 4 })).toEqual(grid);
  });

  it('puts the first cell in the lowest bit and pads the end', () => {
    expect(encodePlan([[true, false, false, false]]).plan).toBe('1');
    expect(encodePlan([[false, false, false, true]]).plan).toBe('8');
    expect(encodePlan([[true, true, true]])).toEqual({ plan: '7', w: 3, h: 1 });
    expect(encodePlan([[true, true, true, true, true]]).plan).toBe('F1');
  });

  it('refuses bad grids', () => {
    expect(() => encodePlan([])).toThrow(RangeError);
    expect(() => encodePlan([[true], [true, false]])).toThrow(RangeError);
    expect(() => encodePlan([Array(12).fill(true)])).toThrow(RangeError);
  });
});

function rect(w: number, h: number, angle = 0, cx = 100, cy = -50): PlanPoint[] {
  const c = Math.cos(angle);
  const s = Math.sin(angle);
  return (
    [
      [-w / 2, -h / 2],
      [w / 2, -h / 2],
      [w / 2, h / 2],
      [-w / 2, h / 2],
    ] as PlanPoint[]
  ).map(([x, y]) => [cx + x * c - y * s, cy + x * s + y * c] as PlanPoint);
}

describe('footprintToPlan', () => {
  it('fits squares and rectangles exactly', () => {
    const square = footprintToPlan(rect(10, 10), 2.5);
    expect(square).toMatchObject({ plan: 'FFFF', w: 4, h: 4, cells: 16, shrunk: false });
    expect(square?.overlap).toBeGreaterThan(0.99);
    const wide = footprintToPlan(rect(20, 10), 5);
    expect(wide).toMatchObject({ w: 4, h: 2, cells: 8 });
    expect(wide?.overlap).toBeGreaterThan(0.99);
  });

  it('puts the long side along the width, whatever the input', () => {
    const tall = footprintToPlan(rect(10, 20), 5);
    expect(tall).toMatchObject({ w: 4, h: 2, cells: 8 });
  });

  it('follows an L', () => {
    // 8 by 4 cells of 5 units, the lower-right 4 by 2 corner cut away.
    const L: PlanPoint[] = [
      [0, 0],
      [40, 0],
      [40, 10],
      [20, 10],
      [20, 20],
      [0, 20],
    ];
    const plan = footprintToPlan(L, 5);
    expect(plan).toMatchObject({ plan: 'FFFFF0F0', w: 8, h: 4, cells: 24 });
    expect(plan?.overlap).toBeGreaterThan(0.99);
  });

  it('is the same for a rotated rectangle', () => {
    const straight = footprintToPlan(rect(30, 15), 5);
    for (const angle of [0.3, 0.8, 1.2, 2.5, -0.7]) {
      const turned = footprintToPlan(rect(30, 15, angle), 5);
      expect(turned?.cells).toBe(straight?.cells);
      expect(turned?.w).toBe(6);
      expect(turned?.h).toBe(3);
      expect(turned?.overlap).toBeGreaterThan(0.95);
    }
  });

  it('accepts a closed ring and ignores orientation', () => {
    const open = rect(20, 10);
    const closed = [...open, open[0]];
    expect(footprintToPlan(closed, 5)).toEqual(footprintToPlan(open, 5));
    expect(footprintToPlan([...open].reverse(), 5)?.cells).toBe(8);
  });

  it('shrinks a large shape to 11 by 11', () => {
    const plan = footprintToPlan(rect(200, 100), 5);
    expect(plan).toBeDefined();
    expect(plan?.shrunk).toBe(true);
    expect(plan?.w).toBeLessThanOrEqual(11);
    expect(plan?.h).toBeLessThanOrEqual(11);
    expect(plan?.cellSize).toBeGreaterThan(5);
    expect(plan?.overlap).toBeGreaterThan(0.8);
    const huge = footprintToPlan(rect(5000, 4000, 0.4), 1);
    expect(huge?.w).toBeLessThanOrEqual(11);
    expect(huge?.shrunk).toBe(true);
  });

  it('gives nothing for degenerate polygons', () => {
    expect(footprintToPlan([], 5)).toBeUndefined();
    expect(footprintToPlan([[1, 1]], 5)).toBeUndefined();
    expect(
      footprintToPlan(
        [
          [0, 0],
          [5, 5],
        ],
        5
      )
    ).toBeUndefined();
    expect(
      footprintToPlan(
        [
          [0, 0],
          [5, 5],
          [10, 10],
        ],
        5
      )
    ).toBeUndefined();
    expect(
      footprintToPlan(
        [
          [0, 0],
          [0, 0],
          [0, 0],
        ],
        5
      )
    ).toBeUndefined();
    expect(
      footprintToPlan(
        [
          [0, 0],
          [1, 0],
          [Number.NaN, 4],
        ],
        5
      )
    ).toBeUndefined();
    expect(footprintToPlan(rect(10, 10), 0)).toBeUndefined();
    expect(footprintToPlan(rect(10, 10), Number.NaN)).toBeUndefined();
  });

  it('still gives a cell for a tiny shape', () => {
    const tiny = footprintToPlan(rect(1, 1), 5);
    expect(tiny).toMatchObject({ plan: '1', w: 1, h: 1, cells: 1 });
    expect(tiny?.overlap).toBeLessThan(0.1);
  });
});

describe('cellSizeFromAreas', () => {
  it('is sqrt(median / 20)', () => {
    expect(cellSizeFromAreas([80, 100, 5000])).toBeCloseTo(Math.sqrt(100 / 20), 10);
    expect(cellSizeFromAreas([100, 300])).toBeCloseTo(Math.sqrt(10), 10);
    expect(cellSizeFromAreas([])).toBeUndefined();
    expect(cellSizeFromAreas([0, -1, Number.NaN])).toBeUndefined();
  });
});

describe('the sample cities', () => {
  const samples = path.join(__dirname, '..', '..', '..', 'data', 'samples');

  function rings(name: string): PlanPoint[][] {
    const city = new City(JSON.parse(fs.readFileSync(path.join(samples, `${name}.json`), 'utf-8')));
    const coordinates = city.getBuildingsFeature()?.coordinates as unknown as number[][][][];
    return coordinates.map((polygon) => polygon[0] as unknown as PlanPoint[]);
  }

  // Underhill has 4,861 buildings; every 8th keeps the test quick and is deterministic.
  const cases: Array<[string, number]> = [
    ['moonlight', 1],
    ['greenway_wharf', 1],
    ['underhill', 8],
  ];

  it.each(cases)('%s: fit rate >= 97% and mean overlap >= 0.85', (name, step) => {
    const all = rings(name);
    const cell = cellSizeFromAreas(all.map(polygonArea)) as number;
    let total = 0;
    let fit = 0;
    let overlap = 0;
    for (let i = 0; i < all.length; i += step) {
      const plan = footprintToPlan(all[i], cell);
      expect(plan).toBeDefined();
      if (!plan) continue;
      total++;
      if (!plan.shrunk) fit++;
      overlap += plan.overlap;
      expect(plan.w).toBeLessThanOrEqual(11);
      expect(plan.h).toBeLessThanOrEqual(11);
      expect(decodePlan(plan).flat().filter(Boolean)).toHaveLength(plan.cells);
    }
    expect(fit / total).toBeGreaterThanOrEqual(0.97);
    expect(overlap / total).toBeGreaterThanOrEqual(0.85);
  });

  it('links real Moonlight buildings', () => {
    const city = new City(
      JSON.parse(fs.readFileSync(path.join(samples, 'moonlight.json'), 'utf-8'))
    );
    const classified = new BuildingClassifier(city, { seed: 12345 }).classifyAllBuildings();
    const all = rings('moonlight');
    const cell = cellSizeFromAreas(all.map(polygonArea)) as number;
    const seen = new Set<string>();
    classified.forEach((b, index) => {
      const plan = buildingPlan({
        type: b.type,
        mapSeed: 12345,
        index,
        polygon: all[index],
        cellSize: cell,
      });
      seen.add(b.type);
      if (plan.tool === 'dwellings') expect(parseDwellingsUrl(plan.url)).toEqual(plan.recipe);
    });
    expect(seen.has('common_house')).toBe(true);
  });
});
