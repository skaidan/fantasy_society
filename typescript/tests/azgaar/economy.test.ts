/** A synthetic 1.163-shaped `.map` (made by hand, see fixtures/README.md). */

import Ajv2020 from 'ajv/dist/2020';
import * as fs from 'fs';
import * as path from 'path';
import { maplessProfile, readWorld, TESTED_AZGAAR_VERSION } from '../../src/azgaar';
import { worldBlock } from '../../src/azgaar/worldBlock';

const FIXTURE = path.join(__dirname, 'fixtures', 'world-1163.map');
const RECORDS = fs.readFileSync(FIXTURE, 'utf-8').split('\r\n');
const world = readWorld(RECORDS.join('\r\n'));
const block = (id: number, w = world) =>
  worldBlock(
    w,
    w.burgs.find((b) => b.id === id)!
  );
const edit = (index: number, text: string) =>
  readWorld(RECORDS.map((record, i) => (i === index ? text : record)).join('\r\n'));

const AFORD = { id: 1, name: 'Aford' };

describe('a 1.163 .map', () => {
  it('is the tested version', () => {
    expect(world.version).toBe(TESTED_AZGAAR_VERSION);
    expect(world.warnings.join(' ')).not.toMatch(/checked against/);
  });

  it('reads the biome table of the settings and the place of each burg from the grid', () => {
    expect(block(1)).toMatchObject({
      biome: 'Test forest',
      height: 30,
      temperature: 11,
      coast: true,
      island: true,
    });
    expect(block(2)).toMatchObject({ height: 46, temperature: 15, coast: false });
  });

  it('takes the land next to a burg that stands on a water square', () => {
    const records = JSON.parse(RECORDS[15] as string);
    records[1].x = 9;
    expect(block(1, edit(15, JSON.stringify(records)))).toMatchObject({ height: 30, coast: true });
  });

  it('gives what a burg produces, the largest first', () => {
    expect(block(1).goods).toEqual([
      { name: 'Salt', tags: ['food'], amount: 6 },
      { name: 'Timber', tags: ['construction', 'fuel'], amount: 2.5 },
    ]);
    expect(block(3)).not.toHaveProperty('goods');
  });

  it('gives the market of the cell of a burg, and what is dear and cheap there', () => {
    const prices = { dear: ['Timber'], cheap: ['Salt'] };
    expect(block(1).market).toEqual({ center: AFORD, isCenter: true, ...prices });
    expect(block(2).market).toEqual({ center: AFORD, isCenter: false, ...prices });
    expect(block(3)).not.toHaveProperty('market');
  });

  it('gives the sales as exports and the purchases as imports, not what is kept or ordered', () => {
    expect(block(1).trade).toEqual({
      exports: [{ good: 'Salt', to: AFORD, amount: 5 }],
      imports: [],
    });
    expect(block(2).trade).toEqual({
      exports: [{ good: 'Timber', to: AFORD, amount: 0.5 }],
      imports: [{ good: 'Salt', from: AFORD, amount: 1.25 }],
    });
    expect(block(3)).not.toHaveProperty('trade');
  });

  it('takes the market a burg is the centre of when the cells do not say', () => {
    const none = edit(44, '');
    expect(block(1, none).market?.isCenter).toBe(true);
    expect(block(2, none)).not.toHaveProperty('market');
  });

  it('gives no economy when the records are empty or broken', () => {
    for (const text of ['', '{', '[1,2]', '[[1]]']) {
      const w = edit(43, text);
      expect(block(1, w)).not.toHaveProperty('trade');
    }
    expect(block(1, edit(42, ''))).not.toHaveProperty('market');
  });

  it('writes profiles the schema accepts', () => {
    const schema = path.join(__dirname, '../../../data/city_profiles/city-profile.schema.json');
    const validate = new Ajv2020({ strict: true }).compile(
      JSON.parse(fs.readFileSync(schema, 'utf-8'))
    );
    for (const b of world.burgs) expect(validate(maplessProfile(b, world))).toBe(true);
  });

  it('reads the same economy from a Full JSON export', () => {
    const settings = JSON.parse(RECORDS[1] as string);
    const json = readWorld(
      JSON.stringify({
        info: { version: '1.163.2', seed: '42' },
        settings: { options: { map: settings } },
        grid: { cells: [{ i: 0, temp: 11 }] },
        pack: {
          cells: [{ i: 0, g: 0, market: 1, biome: 1, f: 2, t: 1, h: 30 }],
          burgs: JSON.parse(RECORDS[15] as string),
          biomes: settings.biomes,
          goods: settings.goods,
          markets: JSON.parse(RECORDS[42] as string),
          deals: JSON.parse(RECORDS[43] as string),
        },
      })
    );
    for (const key of ['goods', 'market', 'trade'] as const) {
      expect(block(1, json)[key]).toEqual(block(1)[key]);
    }
  });
});

describe('the yearly precipitation of a burg', () => {
  const cells = RECORDS[7]!.split(',').length;
  const wet = edit(8, new Array<number>(cells).fill(14).join(','));

  it('is read from the grid of a .map', () => {
    expect(block(1, wet).precipitation).toBe(14);
    expect(block(2, wet).precipitation).toBe(14);
  });

  it('is left out when the .map has none, or one that does not fit the grid', () => {
    expect(block(1)).not.toHaveProperty('precipitation');
    expect(block(1, edit(8, '14,14'))).not.toHaveProperty('precipitation');
  });

  it('is read from the grid cells of a Full JSON export and passes the schema', () => {
    const settings = JSON.parse(RECORDS[1] as string);
    const json = readWorld(
      JSON.stringify({
        info: { version: '1.163.2', seed: '42' },
        settings: { options: { map: settings } },
        grid: { cells: [{ i: 0, temp: 11, prec: 3 }] },
        pack: {
          cells: [{ i: 0, g: 0, biome: 1, f: 2, t: 1, h: 30 }],
          burgs: JSON.parse(RECORDS[15] as string),
          biomes: settings.biomes,
        },
      })
    );
    expect(block(1, json).precipitation).toBe(3);
    const schema = JSON.parse(
      fs.readFileSync(
        path.join(__dirname, '../../../data/city_profiles/city-profile.schema.json'),
        'utf-8'
      )
    ) as object;
    const validate = new Ajv2020({ strict: false }).compile(schema);
    const burg = json.burgs.find((b) => b.id === 1)!;
    expect(validate(maplessProfile(burg, json))).toBe(true);
  });
});
