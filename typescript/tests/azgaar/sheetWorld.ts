/**
 * A world with a full sheet for the tests: the fixture Full JSON (see `fixtures/README.md`) with a
 * note, a coat of arms, a meaning, markers and battles put into burg 1 (cell 2295) and its state,
 * province and culture. The fixtures themselves have none of these.
 */

import fs from 'fs';
import path from 'path';

// eslint-disable-next-line @typescript-eslint/no-explicit-any
export type Json = any;
const FIXTURES = path.join(__dirname, 'fixtures');
export const FULL = fs.readFileSync(path.join(FIXTURES, 'world-full.json'), 'utf-8');
export const MINIMAL = fs.readFileSync(path.join(FIXTURES, 'world-minimal.json'), 'utf-8');
export const MAP = fs.readFileSync(path.join(FIXTURES, 'world.map'), 'utf-8');

export const NOTE =
  '<h3>Founding</h3><p>Built by <b>Ana</b> &amp; Bo.</p><ul><li>one</li><li>two</li></ul>';
export const MARKERS = [
  {
    icon: 'x',
    type: 'inns',
    x: 1,
    y: 1,
    cell: 2295,
    i: 0,
    name: 'The Red Boar',
    note: '<p>Ask for Maya.</p>',
  },
  { icon: 'x', type: 'ruins', x: 1, y: 1, cell: 9999, i: 1, name: 'Far Ruins', note: 'elsewhere' },
  { icon: 'x', type: 'Bad Type!', x: 1, y: 1, cell: 2295, i: 2, name: 'Odd One' },
  { icon: 'x', type: 'mines', x: 1, y: 1, cell: 2295, i: 3, name: '   ' },
];
export const EVENTS = [
  { type: 'war', name: 'A War', start: '10', end: '12', attackers: [1], defenders: [2], i: 0 },
  { type: 'battle', name: 'Battle of the Ford', start: '622-03-14', cell: 2295, i: 1 },
  { type: 'battle', name: 'Other Battle', start: '700', cell: 5, i: 2 },
  { type: 'battle', name: 'Older Fight', start: '-5', cell: 2295, i: 3 },
  { type: 'custom', name: 'Not a battle', start: '800', cell: 2295, i: 4 },
];

/** The fixture Full JSON with a sheet put into burg 1 (cell 2295) and its world. */
export function withSheet(): Json {
  const data = JSON.parse(FULL) as Json;
  const burg = data.pack.burgs.find((b: Json) => b.i === 1);
  burg.note = NOTE;
  burg.coa = {
    t1: 'azure',
    division: { division: 'perFess', t: 'or', line: 'wavy' },
    ordinaries: [{ ordinary: 'fess', t: 'argent', line: 'straight' }],
    charges: [{ charge: 'drakkar', t: 'or', p: 'abc', size: 1 }],
    shield: 'fantasy1',
  };
  burg.meaning = { pattern: 'modifier-generic', tokens: ['red', 'meadow'], origin: 'serpents' };
  data.pack.states[1].note = '<p>The <i>Theocracy</i> keeps a secret.</p>';
  data.pack.provinces[1].note = 'Province note';
  data.pack.cultures[8].note = '<script>x()</script>Culture note';
  data.pack.religions[13].note = '';
  data.pack.markers = MARKERS;
  data.pack.events = EVENTS;
  return data;
}
