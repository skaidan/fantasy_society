import { readFileSync } from 'fs';
import { join } from 'path';
import { isPointInPolygon } from '../src/lib';
import { buildMapModel, placeLabel, ringCentroid, ringPath, PALETTE_SIZE } from '../src/mapModel';

const SAMPLES = join(__dirname, '..', '..', 'data', 'samples');
const sample = (name: string): unknown =>
  JSON.parse(readFileSync(join(SAMPLES, `${name}.json`), 'utf-8'));

const square = (x: number, y: number, size: number): number[][] => [
  [x, y],
  [x + size, y],
  [x + size, y + size],
  [x, y + size],
];

function city(extra: unknown[]): unknown {
  return { type: 'FeatureCollection', features: extra };
}

describe('geometry helpers', () => {
  it('writes a closed path with one decimal', () => {
    expect(
      ringPath(
        [
          [0, 0],
          [10.04, 0],
          [10, 10],
        ],
        true
      )
    ).toBe('M0 0L10 0L10 10Z');
    expect(
      ringPath(
        [
          [1, 2],
          [3, 4],
        ],
        false
      )
    ).toBe('M1 2L3 4');
  });

  it('finds the centroid of a square and a flat ring', () => {
    expect(ringCentroid(square(0, 0, 10) as [number, number][])).toEqual([5, 5]);
    expect(
      ringCentroid([
        [0, 0],
        [4, 0],
        [8, 0],
      ])
    ).toEqual([4, 0]);
  });

  it('tells inside from outside', () => {
    const ring = square(0, 0, 10) as [number, number][];
    expect(isPointInPolygon([5, 5], ring)).toBe(true);
    expect(isPointInPolygon([15, 5], ring)).toBe(false);
  });
});

describe('labels', () => {
  const big = square(0, 0, 400) as [number, number][];

  it('puts a name in the middle of a big district', () => {
    const label = placeLabel(big, 'Green Mire');
    expect(label).not.toBeNull();
    expect(label?.x).toBe(200);
    expect(label?.y).toBe(200);
    expect(label?.fontSize).toBeGreaterThanOrEqual(10);
    expect(label?.fontSize).toBeLessThanOrEqual(30);
  });

  it('skips a name that would not fit', () => {
    expect(
      placeLabel(square(0, 0, 20) as [number, number][], 'A very long district name')
    ).toBeNull();
  });

  it('skips an empty name and a ring with no points', () => {
    expect(placeLabel(big, '   ')).toBeNull();
    expect(placeLabel([], 'X')).toBeNull();
  });

  it('skips a bent district whose middle is outside', () => {
    const u: [number, number][] = [
      [0, 0],
      [300, 0],
      [300, 300],
      [200, 300],
      [200, 100],
      [100, 100],
      [100, 300],
      [0, 300],
    ];
    const label = placeLabel(u, 'U');
    // the centroid of this U falls in the notch or in an arm: either way it is inside or null
    if (label !== null) expect(isPointInPolygon([label.x, label.y], u)).toBe(true);
  });

  it('writes the name of a town around a castle outside the castle', () => {
    const castle = square(150, 150, 100) as [number, number][];
    const label = placeLabel(big, 'Old City', 1000, [castle]);
    expect(label).not.toBeNull();
    const point: [number, number] = [label?.x ?? 0, label?.y ?? 0];
    expect(isPointInPolygon(point, big)).toBe(true);
    expect(isPointInPolygon(point, castle)).toBe(false);
  });
});

describe('labels on a whole map', () => {
  const districts = (polygons: Array<[string, number[][]]>): unknown =>
    city([
      {
        id: 'districts',
        type: 'GeometryCollection',
        geometries: polygons.map(([name, ring]) => ({
          type: 'Polygon',
          name,
          coordinates: [ring],
        })),
      },
    ]);

  it('keeps the names of a district and the one drawn inside it apart', () => {
    const model = buildMapModel(
      districts([
        ['Old City', square(0, 0, 1000)],
        ['Castle', square(400, 400, 200)],
      ])
    );
    const [town, castle] = model.districts;
    expect(town.label).not.toBeNull();
    expect(castle.label).not.toBeNull();
    const inner = square(400, -600, 200) as [number, number][]; // the drawing turns y over
    expect(isPointInPolygon([town.label?.x ?? 0, town.label?.y ?? 0], inner)).toBe(false);
    expect(isPointInPolygon([castle.label?.x ?? 0, castle.label?.y ?? 0], inner)).toBe(true);
  });

  it('never leaves two labels on top of each other in the samples', () => {
    for (const name of ['underhill', 'moonlight', 'greenway_wharf']) {
      const labels = buildMapModel(sample(name)).districts.filter((d) => d.label !== null);
      for (const a of labels) {
        for (const b of labels) {
          if (a === b || a.label === null || b.label === null) continue;
          const far =
            Math.abs(a.label.x - b.label.x) * 2 >
              (a.label.fontSize * a.name.length + b.label.fontSize * b.name.length) * 0.58 ||
            Math.abs(a.label.y - b.label.y) * 2 > a.label.fontSize + b.label.fontSize;
          expect(far).toBe(true);
        }
      }
    }
  });

  it('still names every district of the Greenway Wharf sample', () => {
    const model = buildMapModel(sample('greenway_wharf'));
    expect(model.districts.filter((d) => d.label === null).map((d) => d.name)).toEqual([]);
  });
});

describe('buildMapModel', () => {
  it('fits the view box around the districts with a margin', () => {
    const model = buildMapModel(
      city([
        {
          id: 'districts',
          type: 'GeometryCollection',
          geometries: [{ type: 'Polygon', name: 'North', coordinates: [square(100, 200, 1000)] }],
        },
      ])
    );
    expect(model.empty).toBe(false);
    const [x, y, w, h] = model.viewBox.split(' ').map(Number);
    expect(x).toBeLessThan(100);
    expect(y).toBeLessThan(-1200);
    expect(x + w).toBeGreaterThan(1100);
    expect(y + h).toBeGreaterThan(-200);
    expect(w).toBeCloseTo(model.width);
    expect(model.districts).toHaveLength(1);
    expect(model.districts[0].name).toBe('North');
    expect(model.districts[0].label).not.toBeNull();
  });

  it('draws the north at the top and the east on the right, as watabou does', () => {
    const model = buildMapModel(
      city([
        {
          id: 'districts',
          type: 'GeometryCollection',
          geometries: [
            { type: 'Polygon', name: 'North', coordinates: [square(0, 900, 500)] },
            { type: 'Polygon', name: 'South', coordinates: [square(0, 0, 500)] },
            { type: 'Polygon', name: 'East', coordinates: [square(900, 0, 500)] },
          ],
        },
        { id: 'water', type: 'MultiPolygon', coordinates: [[square(0, 900, 10)]] },
        {
          id: 'roads',
          type: 'GeometryCollection',
          geometries: [
            {
              type: 'LineString',
              coordinates: [
                [0, 0],
                [0, 900],
              ],
            },
          ],
        },
      ])
    );
    const [north, south, east] = model.districts.map((d) => d.label);
    // in SVG a smaller y is higher on the page
    expect(north?.y).toBeLessThan(south?.y ?? NaN);
    expect(east?.x).toBeGreaterThan(south?.x ?? NaN);
    const path = (id: string): string | undefined =>
      model.layers.find((l) => l.id === id)?.paths[0].d;
    expect(path('water')).toBe('M0 -900L10 -900L10 -910L0 -910Z');
    expect(path('roads')).toBe('M0 0L0 -900');
  });

  it('is empty for odd inputs and never throws', () => {
    for (const input of [
      null,
      undefined,
      5,
      'x',
      [],
      {},
      { features: 3 },
      city([]),
      city([null, 4]),
    ]) {
      const model = buildMapModel(input);
      expect(model.empty).toBe(true);
      expect(model.layers).toEqual([]);
      expect(model.districts).toEqual([]);
      expect(model.viewBox).toBe('0 0 100 100');
    }
  });

  it('skips broken geometry', () => {
    const model = buildMapModel(
      city([
        {
          id: 'buildings',
          type: 'MultiPolygon',
          coordinates: [
            [square(0, 0, 10)],
            [
              [
                [0, 0],
                [1, NaN],
                [2, 2],
              ],
            ],
            [[['a', 1]]],
            'nope',
            [],
          ],
        },
        {
          id: 'roads',
          type: 'GeometryCollection',
          geometries: [{ type: 'LineString', coordinates: [[0, 0]] }],
        },
      ])
    );
    expect(model.layers.map((l) => l.id)).toEqual(['buildings']);
    expect(model.layers[0].paths).toHaveLength(1);
  });

  it('keeps road and wall widths', () => {
    const model = buildMapModel(
      city([
        {
          id: 'roads',
          type: 'GeometryCollection',
          geometries: [
            {
              type: 'LineString',
              width: 8,
              coordinates: [
                [0, 0],
                [50, 50],
              ],
            },
          ],
        },
        {
          id: 'walls',
          type: 'GeometryCollection',
          geometries: [{ type: 'Polygon', width: 7.6, coordinates: [square(0, 0, 100)] }],
        },
      ])
    );
    const roads = model.layers.find((l) => l.id === 'roads');
    const walls = model.layers.find((l) => l.id === 'walls');
    expect(roads?.paths[0].width).toBe(8);
    expect(walls?.paths[0].width).toBe(7.6);
    expect(walls?.paths[0].d.endsWith('Z')).toBe(true);
  });

  it('gives districts a name, a tone and the profile info', () => {
    const model = buildMapModel(
      city([
        {
          id: 'districts',
          type: 'GeometryCollection',
          geometries: [
            {
              type: 'Polygon',
              name: '<img src=x onerror=alert(1)>',
              coordinates: [square(0, 0, 500)],
            },
            { type: 'Polygon', coordinates: [square(600, 0, 500)] },
          ],
        },
      ]),
      [{ id: 'district_1', name: 'Fallback', population: 90, type: 'noble', wealth: 'wealthy' }]
    );
    expect(model.districts[0].name).toBe('<img src=x onerror=alert(1)>');
    expect(model.districts[0].info).toEqual({ name: '<img src=x onerror=alert(1)>' });
    expect(model.districts[1].name).toBe('Fallback');
    expect(model.districts[1].info.population).toBe(90);
    expect(model.districts.map((d) => d.tone)).toEqual([0, 1]);
  });

  it('cycles the tones', () => {
    const geometries = Array.from({ length: PALETTE_SIZE + 2 }, (_, i) => ({
      type: 'Polygon',
      coordinates: [square(i * 100, 0, 90)],
    }));
    const model = buildMapModel(
      city([{ id: 'districts', type: 'GeometryCollection', geometries }])
    );
    expect(model.districts[PALETTE_SIZE].tone).toBe(0);
  });

  it.each(['underhill', 'moonlight', 'greenway_wharf'])('draws the %s sample', (name) => {
    const model = buildMapModel(sample(name));
    expect(model.empty).toBe(false);
    const ids = model.layers.map((l) => l.id);
    expect(ids).toContain('buildings');
    expect(ids).toContain('roads');
    expect(model.districts.length).toBeGreaterThan(0);
    expect(model.districts.some((d) => d.label !== null)).toBe(true);
    for (const district of model.districts) {
      if (district.label !== null) {
        expect(Number.isFinite(district.label.x)).toBe(true);
        expect(district.label.fontSize).toBeGreaterThan(0);
      }
    }
    expect(model.viewBox.split(' ').every((n) => Number.isFinite(Number(n)))).toBe(true);
  });
});
