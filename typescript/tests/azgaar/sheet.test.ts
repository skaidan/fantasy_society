import path from 'path';
import fs from 'fs';
import Ajv2020 from 'ajv/dist/2020';
import { armsOf, meaningOf, readWorld, sheetOf, worldBlock, type World } from '../../src/azgaar';
import { maplessProfile } from '../../src/azgaar/profiles';
import { EVENTS, FULL, MAP, MARKERS, MINIMAL, NOTE, withSheet, type Json } from './sheetWorld';

const ROOT = path.join(__dirname, '..', '..', '..');
const schema = JSON.parse(
  fs.readFileSync(path.join(ROOT, 'data', 'city_profiles', 'city-profile.schema.json'), 'utf-8')
);
const validate = new Ajv2020({ allErrors: true, strict: true }).compile(schema);

const read = (data: Json): World => readWorld(JSON.stringify(data));
const burgOf = (world: World, id = 1) => world.burgs.find((b) => b.id === id)!;

describe('armsOf', () => {
  it('reads the field, the division, the ordinaries and the charges with their counts', () => {
    expect(
      armsOf({
        t1: 'azure',
        division: { division: 'perFess', t: 'or', line: 'wavy' },
        ordinaries: [{ ordinary: 'fess', t: 'argent' }],
        charges: [
          { charge: 'drakkar', t: 'or', p: 'abc' },
          { charge: 'anchor', t: 'gules', p: 'e' },
        ],
      })
    ).toEqual({
      field: 'azure',
      division: { kind: 'perFess', tincture: 'or', line: 'wavy' },
      ordinaries: [{ kind: 'fess', tincture: 'argent' }],
      charges: [
        { charge: 'drakkar', tincture: 'or', count: 3 },
        { charge: 'anchor', tincture: 'gules', count: 1 },
      ],
    });
  });

  it('has none without a readable field', () => {
    expect(armsOf({ icon: 'x.png' })).toBeUndefined();
    expect(armsOf({ t1: 'tenn�' })).toBeUndefined();
    expect(armsOf({ t1: '' })).toBeUndefined();
    expect(armsOf({ t1: 'a b' })).toBeUndefined();
    expect(armsOf({ t1: '<script>' })).toBeUndefined();
    expect(armsOf({ t1: 5 })).toBeUndefined();
    expect(armsOf(undefined)).toBeUndefined();
  });

  it('keeps a field pattern and a plain field, and drops a part with a bad term', () => {
    expect(armsOf({ t1: 'chequy-or-purpure' })).toEqual({ field: 'chequy-or-purpure' });
    expect(armsOf({ t1: 'tenné' })).toEqual({ field: 'tenné' });
    expect(
      armsOf({
        t1: 'gules',
        division: { division: 'per fess!', t: 'or' },
        ordinaries: [
          { ordinary: 'bend', t: 'or\n' },
          { ordinary: 'pale', t: 'or' },
        ],
        charges: [
          { charge: 'x'.repeat(81), t: 'or', p: 'e' },
          { charge: 'key', t: 'or' },
        ],
      })
    ).toEqual({
      field: 'gules',
      ordinaries: [{ kind: 'pale', tincture: 'or' }],
      charges: [{ charge: 'key', tincture: 'or', count: 1 }],
    });
  });

  it('caps the parts and the count', () => {
    const arms = armsOf({
      t1: 'argent',
      ordinaries: Array.from({ length: 5 }, () => ({ ordinary: 'pale', t: 'or' })),
      charges: Array.from({ length: 9 }, () => ({
        charge: 'key',
        t: 'or',
        p: 'ABCDEFGHIJKLMNOPQRST',
      })),
    });
    expect(arms?.ordinaries).toHaveLength(3);
    expect(arms?.charges).toHaveLength(6);
    expect(arms?.charges?.[0]?.count).toBe(16);
  });

  it('is not fooled by prototype keys', () => {
    const coa = JSON.parse(
      '{"t1":"or","__proto__":{"t1":"x"},"charges":[{"charge":"key","t":"or","constructor":1}]}'
    );
    expect(armsOf(coa)).toEqual({
      field: 'or',
      charges: [{ charge: 'key', tincture: 'or', count: 1 }],
    });
  });
});

describe('meaningOf', () => {
  it('keeps the plain words of the three patterns that have no proper name', () => {
    expect(meaningOf({ pattern: 'modifier-generic', tokens: ['red', 'meadow'] })).toEqual({
      pattern: 'modifier-generic',
      tokens: ['red', 'meadow'],
    });
    expect(
      meaningOf({ pattern: 'compound', tokens: ['old', 'island', 'city'] })?.tokens
    ).toHaveLength(3);
    expect(meaningOf({ pattern: 'feature', tokens: ['ferry'] })).toEqual({
      pattern: 'feature',
      tokens: ['ferry'],
    });
  });

  it('leaves out a name that has a proper name in it, or odd words', () => {
    expect(meaningOf({ pattern: 'owner-generic', tokens: ['~Lozzho', 'bridge'] })).toBeUndefined();
    expect(
      meaningOf({ pattern: 'modifier-generic', tokens: ['~Lozzho', 'bridge'] })
    ).toBeUndefined();
    expect(meaningOf({ pattern: 'relative', tokens: ['south', 'x'] })).toBeUndefined();
    expect(meaningOf({ pattern: 'modifier-generic', tokens: ['red'] })).toBeUndefined();
    expect(meaningOf({ pattern: 'modifier-generic', tokens: ['Red', 'meadow'] })).toBeUndefined();
    expect(meaningOf({ pattern: 'modifier-generic', tokens: ['a<b', 'c'] })).toBeUndefined();
    expect(meaningOf({ pattern: '__proto__', tokens: ['a', 'b'] })).toBeUndefined();
    expect(meaningOf({ pattern: 'constructor', tokens: ['a'] })).toBeUndefined();
    expect(meaningOf(undefined)).toBeUndefined();
    expect(meaningOf({ tokens: 'red' })).toBeUndefined();
  });
});

describe('the sheet of a burg, in every format', () => {
  const full = read(withSheet());

  it('has the arms, the meaning, the notes, the markers on its own cell and the battles', () => {
    expect(sheetOf(full, burgOf(full))).toEqual({
      arms: {
        field: 'azure',
        division: { kind: 'perFess', tincture: 'or', line: 'wavy' },
        ordinaries: [{ kind: 'fess', tincture: 'argent', line: 'straight' }],
        charges: [{ charge: 'drakkar', tincture: 'or', count: 3 }],
      },
      meaning: { pattern: 'modifier-generic', tokens: ['red', 'meadow'] },
      notes: [
        { about: 'burg', text: 'Founding\nBuilt by Ana & Bo.\none\ntwo' },
        { about: 'province', text: 'Province note' },
        { about: 'state', text: 'The Theocracy keeps a secret.' },
        { about: 'culture', text: 'Culture note' },
      ],
      markers: [{ name: 'The Red Boar', type: 'inns', note: 'Ask for Maya.' }, { name: 'Odd One' }],
      events: [
        { year: -5, name: 'Older Fight' },
        { year: 622, name: 'Battle of the Ford' },
      ],
    });
  });

  it('goes into the world block, which validates against the schema', () => {
    const block = worldBlock(full, burgOf(full));
    expect(block.sheet?.arms?.field).toBe('azure');
    const profile = maplessProfile(burgOf(full), full);
    expect(validate(profile)).toBe(true);
    for (const b of full.burgs) expect(validate(maplessProfile(b, full))).toBe(true);
  });

  it('has no sheet key for a burg the world says nothing about beyond its arms', () => {
    const bare = JSON.parse(FULL) as Json;
    for (const b of bare.pack.burgs) {
      delete b.coa;
      delete b.meaning;
    }
    const world = read(bare);
    for (const b of world.burgs) {
      expect(worldBlock(world, b)).not.toHaveProperty('sheet');
      expect(validate(maplessProfile(b, world))).toBe(true);
    }
  });

  it('leaves a burg alone that has no markers, notes or battles', () => {
    const sheet = sheetOf(full, burgOf(full, 2));
    expect(sheet).not.toHaveProperty('markers');
    expect(sheet).not.toHaveProperty('events');
  });

  it('caps the markers at 3, the events at 5 and the notes of an entity at one each', () => {
    const data = withSheet();
    data.pack.markers = Array.from({ length: 8 }, (_, i) => ({
      type: 'inns',
      cell: 2295,
      i,
      name: `Inn ${i}`,
    }));
    data.pack.events = Array.from({ length: 9 }, (_, i) => ({
      type: 'battle',
      name: `Battle ${i}`,
      start: String(100 + i),
      cell: 2295,
      i,
    }));
    const sheet = sheetOf(read(data), burgOf(read(data)));
    expect(sheet?.markers).toHaveLength(3);
    expect(sheet?.events?.map((e) => e.year)).toEqual([100, 101, 102, 103, 104]);
    expect(sheet?.notes).toHaveLength(4);
  });

  it('cleans a hostile note and never keeps markup', () => {
    const data = withSheet();
    const burg = data.pack.burgs.find((b: Json) => b.i === 1);
    burg.note =
      '<img src=x onerror=alert(1)><script>steal()</script><a href="javascript:x()">link</a>&lt;script&gt;' +
      '\u0000‮<!-- c -->' +
      'x'.repeat(5000);
    const world = read(data);
    const text = sheetOf(world, burgOf(world))?.notes?.[0]?.text ?? '';
    // eslint-disable-next-line no-control-regex
    expect(text).not.toMatch(/<img|<script>steal|javascript|onerror=alert|\u0000|‮|<!--/);
    expect(text).toContain('<script>'); // the entity became the text "<script>", never markup
    expect(Array.from(text).length).toBeLessThanOrEqual(1500);
    expect(validate(maplessProfile(burgOf(world), world))).toBe(true);
  });

  it('cleans the name and the note of a marker', () => {
    const data = withSheet();
    data.pack.markers = [
      {
        type: 'inns',
        cell: 2295,
        i: 0,
        name: 'A\u0000\nB '.repeat(80),
        note: `<p>${'y'.repeat(900)}</p>`,
      },
    ];
    const world = read(data);
    const marker = sheetOf(world, burgOf(world))?.markers?.[0];
    expect(Array.from(marker?.name ?? '').length).toBeLessThanOrEqual(120);
    // eslint-disable-next-line no-control-regex
    expect(marker?.name).not.toMatch(/[\u0000-\u001f]/);
    expect(Array.from(marker?.note ?? '').length).toBeLessThanOrEqual(400);
    expect(validate(maplessProfile(burgOf(world), world))).toBe(true);
  });

  it('reads the same sheet from the Minimal JSON, which carries markers and events too', () => {
    const data = JSON.parse(MINIMAL) as Json;
    const burg = data.pack.burgs.find((b: Json) => b.i === 1);
    burg.note = NOTE;
    data.pack.markers = MARKERS;
    data.pack.events = EVENTS;
    const world = read(data);
    expect(world.format).toBe('json-minimal');
    const sheet = sheetOf(world, burgOf(world));
    expect(sheet?.notes?.[0]).toEqual({
      about: 'burg',
      text: 'Founding\nBuilt by Ana & Bo.\none\ntwo',
    });
    expect(sheet?.markers?.[0]?.name).toBe('The Red Boar');
    expect(sheet?.events).toHaveLength(2);
    expect(sheet?.arms?.field).toBeDefined();
    expect(validate(maplessProfile(burgOf(world), world))).toBe(true);
  });

  it('reads the sheet from a .map save: records 35 (markers), 56 (events), burgs, states', () => {
    const records = MAP.split('\r\n');
    const patch = (index: number, change: (value: Json) => void) => {
      const value = JSON.parse(records[index] as string) as Json;
      change(value);
      records[index] = JSON.stringify(value);
    };
    patch(15, (burgs) => {
      burgs.find((b: Json) => b.i === 1).note = NOTE;
    });
    patch(14, (states) => {
      states.find((s: Json) => s.i === 1).note = '<p>state note</p>';
    });
    records[35] = JSON.stringify(MARKERS);
    records[56] = JSON.stringify(EVENTS);
    const world = readWorld(records.join('\r\n'));
    expect(world.format).toBe('map');
    const sheet = sheetOf(world, burgOf(world));
    expect(sheet?.notes).toEqual([
      { about: 'burg', text: 'Founding\nBuilt by Ana & Bo.\none\ntwo' },
      { about: 'state', text: 'state note' },
    ]);
    expect(sheet?.markers?.map((m) => m.name)).toEqual(['The Red Boar', 'Odd One']);
    expect(sheet?.events?.map((e) => e.year)).toEqual([-5, 622]);
    expect(validate(maplessProfile(burgOf(world), world))).toBe(true);
  });

  it('reads the old flat notes of a file older than 1.152.0 (.map record 4 and JSON `notes`)', () => {
    const legacy = [
      { id: 'burg1', name: "Lal'raz", legend: '<p>old burg note</p>' },
      { id: 'state1', name: 'Shas', legend: 'old state note' },
      { id: 'marker0', name: 'x', legend: 'old marker note' },
      { id: 'burg2', name: 'x', legend: '' },
      { id: 'river3', name: 'x', legend: 'a river' },
    ];
    const records = MAP.split('\r\n');
    records[4] = JSON.stringify(legacy);
    const markers = [{ type: 'inns', cell: 2295, i: 0, name: 'The Red Boar' }];
    records[35] = JSON.stringify(markers);
    const fromMap = readWorld(records.join('\r\n'));
    const json = JSON.parse(FULL) as Json;
    json.notes = legacy;
    json.pack.markers = markers;
    for (const world of [fromMap, read(json)]) {
      const sheet = sheetOf(world, burgOf(world));
      expect(sheet?.notes).toEqual([
        { about: 'burg', text: 'old burg note' },
        { about: 'state', text: 'old state note' },
      ]);
      expect(sheet?.markers).toEqual([
        { name: 'The Red Boar', type: 'inns', note: 'old marker note' },
      ]);
    }
  });

  it('a note on the entity wins over the old flat one', () => {
    const data = withSheet();
    data.notes = [{ id: 'burg1', name: 'x', legend: 'the old note' }];
    const world = read(data);
    expect(sheetOf(world, burgOf(world))?.notes?.[0]?.text).toContain('Founding');
  });

  it('ignores a battle without a year, a cell or a name', () => {
    const data = withSheet();
    data.pack.events = [
      { type: 'battle', name: 'No year', start: 'soon', cell: 2295, i: 0 },
      { type: 'battle', name: 'No cell', start: '5', i: 1 },
      { type: 'battle', name: '', start: '6', cell: 2295, i: 2 },
      { type: 'battle', start: '7', cell: 2295, i: 3 },
    ];
    const world = read(data);
    expect(world.events).toHaveLength(2);
    expect(sheetOf(world, burgOf(world))).not.toHaveProperty('events');
  });
});
