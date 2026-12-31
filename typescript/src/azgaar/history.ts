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

import type { CityProfileEvent, CityProfileWorld, HistoryRole } from '../services/CityProfile';
import { MAX_NEARBY } from './nearby';
import { cleanText } from './text';
import type { World, WorldBurg, WorldEvent } from './types';

/** The most events of the list, state names of an event and tags (the schema says the same). */
export const MAX_HISTORY = 12;
const MAX_STATES = 6;
const MAX_TAGS = 6;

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

/**
 * The events that touch the burg, at most 12, by year (the newest last). When there are more,
 * those still going on stay, then the newest ones. An event after the current year is left out.
 */
export function historyOf(world: World, burg: WorldBurg): CityProfileEvent[] {
  const state = burg.state?.id ?? 0;
  const reach = reachOf(world, burg);
  const now = world.settings.calendar?.year;
  const names = new Map(world.states.map((s) => [s.id, cleanText(s.name)]));
  const named = (ids: number[] | undefined): string[] =>
    (ids ?? []).flatMap((id) => names.get(id) ?? []).slice(0, MAX_STATES);

  const found: { entry: CityProfileEvent; id: number; open: boolean }[] = [];
  for (const event of world.events) {
    const name = cleanText(event.name);
    if (name === undefined || !TERM.test(event.type)) continue;
    if (now !== undefined && event.year > now) continue;
    const battle = event.type === 'battle';
    const near =
      (burg.cell >= 0 && event.cell === burg.cell) ||
      (battle &&
        event.x !== undefined &&
        event.y !== undefined &&
        (event.x - burg.x) ** 2 + (event.y - burg.y) ** 2 <= reach);
    const part = partOf(event, state, near);
    if (part === undefined) continue;
    const states = named(part.states);
    const allies = named(part.allies);
    const tags = event.tags.filter((tag) => TERM.test(tag)).slice(0, MAX_TAGS);
    const lasting = ['war', 'alliance', 'vassalage'].includes(event.type);
    const end = event.end !== undefined && event.end >= event.year ? event.end : undefined;
    found.push({
      id: event.id,
      open: lasting && end === undefined,
      entry: {
        type: event.type,
        name,
        year: event.year,
        ...(end !== undefined && (now === undefined || end <= now) && { end }),
        ...(part.role !== undefined && { role: part.role }),
        ...(states.length > 0 && { states }),
        ...(allies.length > 0 && { allies }),
        ...(tags.length > 0 && { tags }),
      },
    });
  }
  return found
    .sort((a, b) => Number(b.open) - Number(a.open) || b.entry.year - a.entry.year || b.id - a.id)
    .slice(0, MAX_HISTORY)
    .sort((a, b) => a.entry.year - b.entry.year || a.id - b.id)
    .map(({ entry }) => entry);
}
