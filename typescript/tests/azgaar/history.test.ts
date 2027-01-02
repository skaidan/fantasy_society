import fs from 'fs';
import path from 'path';
import { chronicleOf, historyOf, MAX_HISTORY } from '../../src/azgaar/history';
import { readWorld } from '../../src/azgaar/read';
import type { World, WorldEvent } from '../../src/azgaar/types';
import { worldBlock } from '../../src/azgaar/worldBlock';

const FIXTURE = path.join(__dirname, 'fixtures', 'world-1163.map');
const world = (): World => readWorld(fs.readFileSync(FIXTURE, 'utf-8'));

const event = (extra: Partial<WorldEvent>): WorldEvent => ({
  id: 100,
  type: 'war',
  name: 'A War',
  year: 1000,
  attackers: [],
  defenders: [],
  states: [],
  tags: [],
  ...extra,
});

describe('the calendar and the history of a burg', () => {
  it('reads the calendar and the events of the state of the burg, newest last', () => {
    const w = world();
    const block = worldBlock(w, w.burgs[0]);
    expect(block.calendar).toEqual({ year: 1200, era: 'Test Era', eraShort: 'TE' });
    expect(block.history).toEqual([
      {
        type: 'custom',
        name: 'Independence of Alder from Brack',
        year: 900,
        end: 900,
        role: 'first',
        states: ['Brack'],
        tags: ['independence'],
      },
      {
        type: 'war',
        name: 'Alder-Brackian War',
        year: 1027,
        end: 1028,
        role: 'defender',
        states: ['Brack'],
        tags: ['war'],
      },
      {
        type: 'battle',
        name: 'Fight at the Ford',
        year: 1027,
        role: 'defender',
        states: ['Brack'],
      },
      {
        type: 'vassalage',
        name: 'Cresh under Alder',
        year: 1132,
        role: 'suzerain',
        states: ['Cresh'],
        tags: ['vassalage'],
      },
    ]);
  });

  it('gives a neutral burg only what happened near it', () => {
    const w = world();
    expect(historyOf(w, w.burgs[1])).toEqual([
      { type: 'battle', name: 'Fight at the Ford', year: 1027, states: ['Brack', 'Alder'] },
    ]);
  });

  it('leaves out a battle farther than the nearby burgs, and what has not happened yet', () => {
    const w = world();
    w.events = [
      event({ type: 'battle', name: 'Far', x: 500, y: 500, cell: 9 }),
      event({ name: 'Later', year: 1300, attackers: [1], defenders: [2] }),
      event({ name: 'Elsewhere', attackers: [2], defenders: [3] }),
      event({ name: ' ', attackers: [1], defenders: [2] }),
    ];
    expect(historyOf(w, w.burgs[0])).toEqual([]);
  });

  it('keeps at most 12, those still going on first', () => {
    const w = world();
    w.events = [
      event({ id: 1, name: 'Old and open', year: 10, attackers: [1], defenders: [2, 3] }),
      ...Array.from({ length: 20 }, (_, i) =>
        event({ id: i + 2, year: 100 + i, end: 100 + i, attackers: [2], defenders: [1] })
      ),
    ];
    const history = historyOf(w, w.burgs[0]);
    expect(history).toHaveLength(MAX_HISTORY);
    expect(history[0]).toMatchObject({ name: 'Old and open', states: ['Brack', 'Cresh'] });
    expect(history.map((e) => e.year).slice(1)).toEqual(
      Array.from({ length: 11 }, (_, i) => 109 + i)
    );
  });
});

describe('the chronicle of a state', () => {
  it('keeps every event of the state, in order, on the profile of its capital only', () => {
    const w = world();
    const chronicle = worldBlock(w, w.burgs[0]).chronicle;
    expect(chronicle?.founded).toBe(900);
    expect(chronicle?.events.map((e) => [e.year, e.type, e.role])).toEqual([
      [900, 'custom', 'first'],
      [1027, 'war', 'defender'],
      [1027, 'battle', 'defender'],
      [1132, 'vassalage', 'suzerain'],
    ]);
    expect(chronicle?.events[2].near).toContain(w.burgs[0].id);
    expect(chronicle?.events[1].result).toBe('won'); // the battle of the war was won
    expect(worldBlock(w, w.burgs[1]).chronicle).toBeUndefined();
  });

  it('says how a war ended from its battles or the vassalage that followed, never else', () => {
    const w = world();
    const war = event({ id: 1, year: 100, end: 101, attackers: [1], defenders: [2] });
    const result = () => chronicleOf(w, 1)?.events[0].result;
    w.events = [war];
    expect(result()).toBeUndefined();
    w.events = [war, event({ id: 2, type: 'vassalage', year: 101, suzerain: 1, vassal: 2 })];
    expect(result()).toBe('won');
    w.events = [
      war,
      event({
        id: 3,
        type: 'battle',
        year: 100,
        parent: 1,
        attackers: [1],
        defenders: [2],
        winner: 'defenders',
      }),
    ];
    expect(result()).toBe('lost');
    expect(chronicleOf(w, 3)).toBeUndefined();
  });
});
