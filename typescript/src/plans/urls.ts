/**
 * Dwellings and One Page Dungeon URLs (docs/BUILDING_PLANS_STUDY.md, section 2).
 *
 * Builders make the link; parsers read one back and refuse any other host, scheme, path, user
 * info or port, as `parseWatabouUrl` does for the city generator. The link is only ever opened by
 * a person: nothing here fetches. The builders never write `export`.
 *
 * TODO: `entrance` (one door edge of the footprint) is left out on purpose. The study read it in
 * the page's source but never tested it. The parser ignores it, `view` and any key it does not know.
 */

import { MAX_PLAN_SEED } from './identity';

export const DWELLINGS_URL = 'https://watabou.github.io/dwellings/';
export const ONE_PAGE_DUNGEON_URL = 'https://watabou.github.io/one-page-dungeon/';

/** Dwellings' footprint limit: `w` and `h` of at most 11 cells (`MAX_SIZE` in the page's script). */
export const MAX_PLAN_CELLS = 11;
/** The most floors we send (a sample house had five, with the cellar). */
export const MAX_FLOORS = 9;

/** The 16 tags of Dwellings. */
export const DWELLINGS_TAGS = [
  'small',
  'medium',
  'large',
  'square',
  'low',
  'tall',
  'slab',
  'mechanical',
  'organic',
  'hallways',
  'spiral',
  'basement',
  'stairwell',
  'blank',
  'transparent',
  'generic',
] as const;
export type DwellingsTag = (typeof DWELLINGS_TAGS)[number];

/** The 30 public tags of One Page Dungeon. */
export const ONE_PAGE_DUNGEON_TAGS = [
  'chaotic',
  'ordered',
  'winding',
  'compact',
  'cramped',
  'spacious',
  'large',
  'small',
  'medium',
  'string',
  'flat',
  'deep',
  'secret',
  'no secrets',
  'treasure',
  'dangerous',
  'round',
  'square',
  'colonnades',
  'dry',
  'wet',
  'flooded',
  'temple',
  'tomb',
  'dwelling',
  'crumbling',
  'multi-level',
  'single-level',
  'backdoor',
  'no backdoor',
] as const;
export type OnePageDungeonTag = (typeof ONE_PAGE_DUNGEON_TAGS)[number];

/** Room sets of Dwellings. The regular set is the absence of `rooms`. */
export const DWELLINGS_ROOMS = ['gothic', 'tavern'] as const;
export type DwellingsRooms = (typeof DWELLINGS_ROOMS)[number];

/** A footprint as Dwellings takes it: `plan` is the bit map in hexadecimal, `w` by `h` cells. */
export interface PlanBitmap {
  plan: string;
  w: number;
  h: number;
}

export interface DwellingsRecipe {
  /** Whole number from 1 to 2147483646. */
  seed: number;
  tags?: readonly string[];
  /** Whole number of floors; leave out to let the generator choose. */
  floors?: number;
  rooms?: DwellingsRooms;
  footprint?: PlanBitmap;
  /** A title only; it does not shape the plan. */
  name?: string;
}

export interface OnePageDungeonRecipe {
  seed: number;
  tags?: readonly string[];
  name?: string;
}

/** The text is not a valid recipe or not a Dwellings / One Page Dungeon URL; the message says why. */
export class PlanUrlError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'PlanUrlError';
  }
}

function checkSeed(seed: unknown): number {
  if (typeof seed !== 'number' || !Number.isInteger(seed) || seed < 1 || seed > MAX_PLAN_SEED) {
    throw new PlanUrlError(`the seed must be a whole number from 1 to ${MAX_PLAN_SEED}`);
  }
  return seed;
}

function checkTags(
  tags: readonly string[] | undefined,
  valid: readonly string[],
  tool: string
): string[] {
  if (tags === undefined) return [];
  const seen = new Set<string>();
  for (const tag of tags) {
    if (!valid.includes(tag)) {
      throw new PlanUrlError(`"${tag}" is not a ${tool} tag (valid: ${valid.join(', ')})`);
    }
    if (seen.has(tag)) throw new PlanUrlError(`the tag "${tag}" appears twice`);
    seen.add(tag);
  }
  return [...tags];
}

function checkBitmap(bitmap: PlanBitmap): PlanBitmap {
  const { plan, w, h } = bitmap;
  for (const [key, value] of [
    ['w', w],
    ['h', h],
  ] as const) {
    if (!Number.isInteger(value) || value < 1 || value > MAX_PLAN_CELLS) {
      throw new PlanUrlError(`"${key}" must be a whole number from 1 to ${MAX_PLAN_CELLS}`);
    }
  }
  if (!/^[0-9A-F]+$/.test(plan)) {
    throw new PlanUrlError('"plan" must be upper-case hexadecimal digits');
  }
  const digits = Math.ceil((w * h) / 4);
  if (plan.length !== digits) {
    throw new PlanUrlError(`"plan" needs ${digits} hexadecimal digits for ${w} by ${h}`);
  }
  return { plan, w, h };
}

function checkFloors(floors: number): number {
  if (!Number.isInteger(floors) || floors < 1 || floors > MAX_FLOORS) {
    throw new PlanUrlError(`"floors" must be a whole number from 1 to ${MAX_FLOORS}`);
  }
  return floors;
}

function query(entries: Array<[string, string]>): string {
  return entries
    .map(([k, v]) => {
      const value =
        k === 'tags' ? v.split(',').map(encodeURIComponent).join(',') : encodeURIComponent(v);
      return `${k}=${value}`;
    })
    .join('&');
}

/** Dwellings link for a recipe. Parameter order: seed, tags, floors, rooms, plan, w, h, name. */
export function dwellingsUrl(recipe: DwellingsRecipe): string {
  const entries: Array<[string, string]> = [['seed', String(checkSeed(recipe.seed))]];
  const tags = checkTags(recipe.tags, DWELLINGS_TAGS, 'Dwellings');
  if (tags.length > 0) entries.push(['tags', tags.join(',')]);
  if (recipe.floors !== undefined) entries.push(['floors', String(checkFloors(recipe.floors))]);
  if (recipe.rooms !== undefined) {
    if (!DWELLINGS_ROOMS.includes(recipe.rooms)) {
      throw new PlanUrlError(`"rooms" must be one of ${DWELLINGS_ROOMS.join(', ')}`);
    }
    entries.push(['rooms', recipe.rooms]);
  }
  if (recipe.footprint !== undefined) {
    const { plan, w, h } = checkBitmap(recipe.footprint);
    entries.push(['plan', plan], ['w', String(w)], ['h', String(h)]);
  }
  if (recipe.name !== undefined && recipe.name !== '') entries.push(['name', recipe.name]);
  return `${DWELLINGS_URL}?${query(entries)}`;
}

/** One Page Dungeon link for a recipe. Parameter order: seed, tags, name. */
export function onePageDungeonUrl(recipe: OnePageDungeonRecipe): string {
  const entries: Array<[string, string]> = [['seed', String(checkSeed(recipe.seed))]];
  const tags = checkTags(recipe.tags, ONE_PAGE_DUNGEON_TAGS, 'One Page Dungeon');
  if (tags.length > 0) entries.push(['tags', tags.join(',')]);
  if (recipe.name !== undefined && recipe.name !== '') entries.push(['name', recipe.name]);
  return `${ONE_PAGE_DUNGEON_URL}?${query(entries)}`;
}

function openUrl(text: string, path: string): URL {
  const raw = typeof text === 'string' ? text.trim() : '';
  if (raw === '') throw new PlanUrlError('the URL is empty');
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    throw new PlanUrlError(`not a URL: ${raw}`);
  }
  const wanted = `https://watabou.github.io${path}`;
  if (url.protocol !== 'https:') {
    throw new PlanUrlError(`the URL must start with ${wanted} (https only)`);
  }
  if (url.username !== '' || url.password !== '') {
    throw new PlanUrlError('the URL must not contain a user name or a password');
  }
  if (url.hostname !== 'watabou.github.io' || url.port !== '') {
    throw new PlanUrlError(`only ${wanted} is accepted, not ${url.origin}${url.pathname}`);
  }
  if (![path, path.slice(0, -1), `${path}index.html`].includes(url.pathname)) {
    throw new PlanUrlError(`only ${wanted} is accepted, not the path ${url.pathname}`);
  }
  return url;
}

function readParams(url: URL): Map<string, string> {
  const params = new Map<string, string>();
  for (const [key, value] of url.searchParams) {
    if (params.has(key)) throw new PlanUrlError(`the parameter "${key}" appears twice`);
    params.set(key, value);
  }
  return params;
}

function readInt(params: Map<string, string>, key: string): number | undefined {
  const value = params.get(key);
  if (value === undefined) return undefined;
  if (!/^\d+$/.test(value)) {
    throw new PlanUrlError(`"${key}" must be a whole number, got "${value}"`);
  }
  return Number(value);
}

function readTags(params: Map<string, string>): string[] | undefined {
  const value = params.get('tags');
  return value === undefined || value === '' ? undefined : value.split(',');
}

/**
 * Read a Dwellings URL back into a recipe.
 *
 * @throws PlanUrlError for another host, scheme, path, user info or port; a repeated parameter; a
 * seed, tag, floors, rooms or footprint that Dwellings would not accept.
 */
export function parseDwellingsUrl(text: string): DwellingsRecipe {
  const params = readParams(openUrl(text, '/dwellings/'));
  const seed = readInt(params, 'seed');
  if (seed === undefined) throw new PlanUrlError('the URL has no seed');
  const recipe: DwellingsRecipe = { seed: checkSeed(seed) };
  const tags = readTags(params);
  if (tags !== undefined) recipe.tags = checkTags(tags, DWELLINGS_TAGS, 'Dwellings');
  const floors = readInt(params, 'floors');
  if (floors !== undefined) recipe.floors = checkFloors(floors);
  const rooms = params.get('rooms');
  if (rooms !== undefined) {
    if (!(DWELLINGS_ROOMS as readonly string[]).includes(rooms)) {
      throw new PlanUrlError(`"rooms" must be one of ${DWELLINGS_ROOMS.join(', ')}`);
    }
    recipe.rooms = rooms as DwellingsRooms;
  }
  const plan = params.get('plan');
  if (plan !== undefined) {
    const w = readInt(params, 'w');
    const h = readInt(params, 'h');
    if (w === undefined || h === undefined) throw new PlanUrlError('"plan" needs "w" and "h"');
    recipe.footprint = checkBitmap({ plan, w, h });
  }
  const name = params.get('name');
  if (name !== undefined && name !== '') recipe.name = name;
  return recipe;
}

/** Read a One Page Dungeon URL back into a recipe; `export` and unknown keys are dropped. */
export function parseOnePageDungeonUrl(text: string): OnePageDungeonRecipe {
  const params = readParams(openUrl(text, '/one-page-dungeon/'));
  const seed = readInt(params, 'seed');
  if (seed === undefined) throw new PlanUrlError('the URL has no seed');
  const recipe: OnePageDungeonRecipe = { seed: checkSeed(seed) };
  const tags = readTags(params);
  if (tags !== undefined) recipe.tags = checkTags(tags, ONE_PAGE_DUNGEON_TAGS, 'One Page Dungeon');
  const name = params.get('name');
  if (name !== undefined && name !== '') recipe.name = name;
  return recipe;
}
