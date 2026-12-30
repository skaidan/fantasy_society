/** The burgs of a loaded world as the page lists them: by state, filtered by a search. No DOM. */

import { groupWord } from './i18n';
import type { World, WorldBurg } from './lib';

/** Burgs of no state ("neutral lands") are listed under this id. */
export const NO_STATE = 0;

export interface BurgItem {
  id: number;
  name: string;
  /** Capital, city, town, village, fort... */
  group: string;
  /** The id of its state, `NO_STATE` for none. */
  stateId: number;
  stateName: string | undefined;
  people: number;
}

export interface StateItem {
  id: number;
  name: string;
  burgs: number;
}

export function burgItems(world: World): BurgItem[] {
  return world.burgs.map((burg) => ({
    id: burg.id,
    name: burg.name.trim() === '' ? `Burg ${burg.id}` : burg.name.trim(),
    group: burg.group ?? '',
    stateId: burg.state?.id ?? NO_STATE,
    stateName: burg.state?.name,
    people: burg.people,
  }));
}

/** The states that have burgs, by name; `NO_STATE` is not one of them. */
export function stateItems(burgs: BurgItem[]): StateItem[] {
  const found = new Map<number, StateItem>();
  for (const burg of burgs) {
    if (burg.stateId === NO_STATE || burg.stateName === undefined) continue;
    const item = found.get(burg.stateId) ?? { id: burg.stateId, name: burg.stateName, burgs: 0 };
    item.burgs++;
    found.set(burg.stateId, item);
  }
  return [...found.values()].sort((a, b) => a.name.localeCompare(b.name));
}

/** Lower case, no accents: "Ñandú" is found by "nandu". */
export function fold(text: string): string {
  return text.normalize('NFKD').replace(/[̀-ͯ]/g, '').toLowerCase();
}

export interface BurgFilter {
  /** Only the burgs of this state (`NO_STATE`: those with none); `undefined`: every state. */
  stateId?: number;
  /** Words that must all be in the name, the group (in either language) or the state's name (an id also matches). */
  query?: string;
}

export function filterBurgs(burgs: BurgItem[], filter: BurgFilter): BurgItem[] {
  const words = fold(filter.query ?? '')
    .split(/\s+/)
    .filter((word) => word !== '');
  return burgs.filter((burg) => {
    if (filter.stateId !== undefined && burg.stateId !== filter.stateId) return false;
    const group = `${burg.group} ${groupWord('en', burg.group)} ${groupWord('es', burg.group)}`;
    const haystack = fold(`${burg.name} ${group} ${burg.stateName ?? ''}`);
    return words.every((word) => haystack.includes(word) || String(burg.id) === word);
  });
}

export interface BurgGroup {
  stateId: number;
  /** `undefined` for the burgs of no state. */
  stateName: string | undefined;
  burgs: BurgItem[];
}

/** The burgs under their states: states by name, the burgs of no state last, burgs by name. */
export function groupByState(burgs: BurgItem[]): BurgGroup[] {
  const groups = new Map<number, BurgGroup>();
  for (const burg of burgs) {
    const group = groups.get(burg.stateId) ?? {
      stateId: burg.stateId,
      stateName: burg.stateName,
      burgs: [],
    };
    group.burgs.push(burg);
    groups.set(burg.stateId, group);
  }
  for (const group of groups.values()) {
    group.burgs.sort((a, b) => a.name.localeCompare(b.name) || a.id - b.id);
  }
  return [...groups.values()].sort((a, b) => {
    if (a.stateId === NO_STATE) return 1;
    if (b.stateId === NO_STATE) return -1;
    return (a.stateName ?? '').localeCompare(b.stateName ?? '');
  });
}

export type MapLink = {
  kind: 'city' | 'village' | 'dwelling' | 'custom';
  url: string;
  host: string;
};

/**
 * The link of a burg's map for the page to open in a new tab: only an `https` address, and for
 * the ones the library writes only watabou's own host. `undefined` when the burg has none (a
 * group that is not in the map's settings, a file that lacks what the link needs) or the address is not one the page opens.
 */
export function mapLinkOf(burg: WorldBurg): MapLink | undefined {
  const { kind, url } = burg.link;
  if (kind === 'none' || url === undefined) return undefined;
  let parsed: URL;
  try {
    parsed = new URL(url);
  } catch {
    return undefined;
  }
  if (parsed.protocol !== 'https:' || parsed.username !== '' || parsed.password !== '') {
    return undefined;
  }
  if (kind !== 'custom' && parsed.hostname !== 'watabou.github.io') return undefined;
  return { kind, url: parsed.href, host: parsed.hostname };
}
