/**
 * The `world.history` and `world.calendar` of a city profile: the events of Azgaar's Chronicle
 * that touch a burg. See `docs/AZGAAR_MAPPINGS.md`.
 *
 * An event touches a burg when it names its state (a war or campaign it fought, a vassalage, an
 * alliance, an act such as a cession), or when it happened on the burg's cell or, for a battle,
 * no farther from the burg than the farthest of the burgs of its `nearby` list. Nothing is
 * invented: a state whose name the map no longer has is left out of the names. Every name is the
 * user's own file and is cleaned.
 */

import type {
  CityProfileChronicle,
  CityProfileChronicleEvent,
  CityProfileEvent,
  CityProfileWorld,
  HistoryRole,
} from '../services/CityProfile';
import { MAX_NEARBY } from './nearby';
import { cleanText } from './text';
import type { World, WorldBurg, WorldEvent } from './types';

/** The most events of the list, state names of an event and tags (the schema says the same). */
export const MAX_HISTORY = 12;
const MAX_STATES = 6;
const MAX_TAGS = 6;
/** The most events of a state's chronicle and of the burgs one of them happened by. */
export const MAX_CHRONICLE = 200;
const MAX_NEAR = 3;

/** A plain word, for a type of event or a tag. */
const TERM = /^[a-z][a-z-]{0,29}$/;

export function calendarOf(world: World): CityProfileWorld['calendar'] {
  const calendar = world.settings.calendar;
  if (calendar === undefined) return undefined;
  const era = cleanText(calendar.era);
  const eraShort = cleanText(calendar.eraShort);
  return {
    year: calendar.year,
    ...(era !== undefined && { era }),
    ...(eraShort !== undefined && { eraShort }),
  };
}

/** The square of the distance within which a battle is near: that of the farthest nearby burg. */
function reachOf(world: World, burg: WorldBurg): number {
  const squared = world.burgs
    .filter((other) => other.id !== burg.id)
    .map((other) => (other.x - burg.x) ** 2 + (other.y - burg.y) ** 2)
    .filter(Number.isFinite)
    .sort((a, b) => a - b);
  return squared.slice(0, MAX_NEARBY).pop() ?? 0;
}

/** The event happened on the burg's cell or, for a battle, within its reach. */
function happenedBy(event: WorldEvent, burg: WorldBurg, reach: number): boolean {
  if (burg.cell >= 0 && event.cell === burg.cell) return true;
  if (event.type !== 'battle' || event.x === undefined || event.y === undefined) return false;
  return (event.x - burg.x) ** 2 + (event.y - burg.y) ** 2 <= reach;
}

interface Part {
  role?: HistoryRole;
  states: number[];
  allies?: number[];
}

/** What the burg's state (`state`, 0 in neutral lands) has to do with an event; `near` says the
 * event happened by the burg. `undefined` when it does not touch the burg. */
function partOf(event: WorldEvent, state: number, near: boolean): Part | undefined {
  const named = (ids: number[]): boolean => state > 0 && ids.includes(state);
  const others = (ids: number[]): number[] => ids.filter((id) => id !== state && id > 0);
  const { attackers, defenders } = event;
  switch (event.type) {
    case 'war':
    case 'battle': {
      if (event.type === 'battle' && !near) return undefined;
      if (named(attackers))
        return { role: 'attacker', states: others(defenders), allies: others(attackers) };
      if (named(defenders))
        return { role: 'defender', states: others(attackers), allies: others(defenders) };
      return near ? { states: others([...attackers, ...defenders]) } : undefined;
    }
    case 'vassalage': {
      const { suzerain = 0, vassal = 0 } = event;
      if (state > 0 && suzerain === state) return { role: 'suzerain', states: others([vassal]) };
      if (state > 0 && vassal === state) return { role: 'vassal', states: others([suzerain]) };
      return near ? { states: others([suzerain, vassal]) } : undefined;
    }
    case 'alliance':
      if (named(event.states)) return { role: 'ally', states: others(event.states) };
      return near ? { states: others(event.states) } : undefined;
    default:
      if (named(event.states)) {
        return {
          role: event.states[0] === state ? 'first' : 'other',
          states: others(event.states),
        };
      }
      return near ? { states: others(event.states) } : undefined;
  }
}

/** An event as the profile carries it, or `undefined` when it cannot be told. */
function entryOf(
  event: WorldEvent,
  part: Part,
  names: Map<number, string | undefined>,
  now: number | undefined
): CityProfileEvent | undefined {
  const name = cleanText(event.name);
  if (name === undefined || !TERM.test(event.type)) return undefined;
  if (now !== undefined && event.year > now) return undefined;
  const named = (ids: number[] | undefined): string[] =>
    (ids ?? []).flatMap((id) => names.get(id) ?? []).slice(0, MAX_STATES);
  const states = named(part.states);
  const allies = named(part.allies);
  const tags = event.tags.filter((tag) => TERM.test(tag)).slice(0, MAX_TAGS);
  const end = event.end !== undefined && event.end >= event.year ? event.end : undefined;
  return {
    type: event.type,
    name,
    year: event.year,
    ...(end !== undefined && (now === undefined || end <= now) && { end }),
    ...(part.role !== undefined && { role: part.role }),
    ...(states.length > 0 && { states }),
    ...(allies.length > 0 && { allies }),
    ...(tags.length > 0 && { tags }),
  };
}

const stateNames = (world: World): Map<number, string | undefined> =>
  new Map(world.states.map((s) => [s.id, cleanText(s.name)]));

/** The side of the state in a war or a battle. */
function sideOf(event: WorldEvent, state: number): 'attackers' | 'defenders' | undefined {
  if (event.attackers.includes(state)) return 'attackers';
  return event.defenders.includes(state) ? 'defenders' : undefined;
}

/**
 * How a war or a battle ended for the state, only from what the file says: the winner of a battle,
 * the side that won more of a war's battles, or else a vassalage between the two sides begun as the
 * war ended.
 */
function resultOf(world: World, event: WorldEvent, state: number): 'won' | 'lost' | undefined {
  const side = sideOf(event, state);
  if (side === undefined) return undefined;
  if (event.type === 'battle') {
    if (event.winner === undefined) return undefined;
    return event.winner === side ? 'won' : 'lost';
  }
  if (event.type !== 'war' || event.end === undefined) return undefined;
  let score = 0;
  for (const battle of world.events) {
    if (battle.type !== 'battle' || battle.parent !== event.id || !battle.winner) continue;
    const mine = sideOf(battle, state);
    if (mine !== undefined) score += battle.winner === mine ? 1 : -1;
  }
  if (score !== 0) return score > 0 ? 'won' : 'lost';
  const foes = side === 'attackers' ? event.defenders : event.attackers;
  const end = event.end;
  for (const bond of world.events) {
    if (bond.type !== 'vassalage' || bond.year < end || bond.year > end + 1) continue;
    const { suzerain = 0, vassal = 0 } = bond;
    if (suzerain === state && foes.includes(vassal)) return 'won';
    if (vassal === state && foes.includes(suzerain)) return 'lost';
  }
  return undefined;
}

/**
 * The chronicle of a state, for its page: every event that names it, at any year up to the present,
 * with how a war or a battle ended for it and which of its burgs an event happened by; and the year
 * it was founded, which is that of the independence that made it, when the Chronicle has one.
 * `undefined` when the file says neither.
 */
export function chronicleOf(world: World, state: number): CityProfileChronicle | undefined {
  if (state <= 0) return undefined;
  const now = world.settings.calendar?.year;
  const names = stateNames(world);
  const burgs = world.burgs
    .filter((burg) => burg.state?.id === state)
    .map((burg) => ({ burg, reach: reachOf(world, burg) }));

  const found: { entry: CityProfileChronicleEvent; id: number }[] = [];
  let founded: number | undefined;
  for (const event of world.events) {
    // partOf drops a far battle, so each one is asked as near; with no role the state is not in it
    const own = partOf(event, state, event.type === 'battle');
    if (own?.role === undefined) continue;
    const entry = entryOf(event, own, names, now);
    if (entry === undefined) continue;
    const near = burgs
      .filter(({ burg, reach }) => happenedBy(event, burg, reach))
      .map(({ burg }) => burg.id)
      .slice(0, MAX_NEAR);
    const result = resultOf(world, event, state);
    if (event.tags.includes('independence') && own.role === 'first') {
      founded = Math.min(founded ?? entry.year, entry.year);
    }
    found.push({
      id: event.id,
      entry: { ...entry, ...(result && { result }), ...(near.length > 0 && { near }) },
    });
  }
  // when there are too many, the battles go first and then the oldest
  const events = found
    .sort(
      (a, b) =>
        Number(a.entry.type === 'battle') - Number(b.entry.type === 'battle') ||
        b.entry.year - a.entry.year ||
        b.id - a.id
    )
    .slice(0, MAX_CHRONICLE)
    .sort((a, b) => a.entry.year - b.entry.year || a.id - b.id)
    .map(({ entry }) => entry);
  if (events.length === 0 && founded === undefined) return undefined;
  return { ...(founded !== undefined && { founded }), events };
}

/** The burg whose profile carries the chronicle of its state: the capital, else the first one. */
export function carriesChronicle(world: World, burg: WorldBurg): boolean {
  const state = burg.state?.id ?? 0;
  if (state <= 0) return false;
  const own = world.burgs.filter((other) => other.state?.id === state);
  const carrier = own.find((other) => other.capital) ?? own[0];
  return carrier?.id === burg.id;
}

/**
 * The events that touch the burg, at most 12, by year (the newest last). When there are more,
 * those still going on stay, then the newest ones. An event after the current year is left out.
 */
export function historyOf(world: World, burg: WorldBurg): CityProfileEvent[] {
  const state = burg.state?.id ?? 0;
  const reach = reachOf(world, burg);
  const now = world.settings.calendar?.year;
  const names = stateNames(world);

  const found: { entry: CityProfileEvent; id: number; open: boolean }[] = [];
  for (const event of world.events) {
    const part = partOf(event, state, happenedBy(event, burg, reach));
    if (part === undefined) continue;
    const entry = entryOf(event, part, names, now);
    if (entry === undefined) continue;
    const lasting = ['war', 'alliance', 'vassalage'].includes(event.type);
    const over = event.end !== undefined && event.end >= event.year;
    found.push({ id: event.id, open: lasting && !over, entry });
  }
  return found
    .sort((a, b) => Number(b.open) - Number(a.open) || b.entry.year - a.entry.year || b.id - a.id)
    .slice(0, MAX_HISTORY)
    .sort((a, b) => a.entry.year - b.entry.year || a.id - b.id)
    .map(({ entry }) => entry);
}
