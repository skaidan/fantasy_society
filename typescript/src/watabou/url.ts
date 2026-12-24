/**
 * watabou city-generator URLs.
 *
 * A URL such as `https://watabou.github.io/city-generator/?size=26&seed=9596342540477&name=Tarn`
 * names a map: the same URL gives the same map for the same generator version. The page returns
 * watabou's app, not JSON, but the app downloads its JSON export by itself when `export=json` is
 * added (see `exportUrl`).
 *
 * We load this URL in a browser (see `fetch.ts`), so only one origin is ever accepted:
 * `https://watabou.github.io/city-generator/`. This module is pure: no network, no DOM.
 */

export const WATABOU_ORIGIN = 'https://watabou.github.io';
const WATABOU_PATH = '/city-generator/';

/** The text is not a watabou city-generator URL; the message says why. */
export class WatabouUrlError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'WatabouUrlError';
  }
}

export interface WatabouParams {
  name?: string;
  population?: number;
  /** The `seed` parameter as written. */
  seedText?: string;
  /** The seed when it is a safe integer; see `profileSeed` for the rest. */
  seed?: number;
  size?: number;
  /** Every other parameter (citadel, walls, river, gates...): numbers when numeric, else text. */
  others: Record<string, number | string>;
}

export interface ParsedWatabouUrl {
  /** The URL without `export` and without any fragment, parameters in the order given. */
  url: string;
  params: WatabouParams;
}

const INTEGER = /^-?\d+$/;
const PATHS = new Set([WATABOU_PATH, '/city-generator', `${WATABOU_PATH}index.html`]);

function numeric(value: string): number | undefined {
  if (value.trim() === '') return undefined;
  const number = Number(value);
  return Number.isFinite(number) ? number : undefined;
}

/** Only `https://watabou.github.io/city-generator/` passes; any other URL says why not. */
function checkOrigin(url: URL): void {
  if (url.protocol !== 'https:') {
    throw new WatabouUrlError(
      `the URL must start with ${WATABOU_ORIGIN}${WATABOU_PATH} (https only)`
    );
  }
  if (url.username !== '' || url.password !== '') {
    throw new WatabouUrlError('the URL must not contain a user name or a password');
  }
  if (url.hostname !== 'watabou.github.io' || url.port !== '') {
    throw new WatabouUrlError(
      `only ${WATABOU_ORIGIN}${WATABOU_PATH} is accepted, not ${url.origin}${url.pathname}`
    );
  }
  if (!PATHS.has(url.pathname)) {
    throw new WatabouUrlError(
      `only ${WATABOU_ORIGIN}${WATABOU_PATH} is accepted, not the path ${url.pathname}`
    );
  }
}

/** The parameters in the order given; one that appears twice is refused. */
function queryEntries(url: URL): Array<[string, string]> {
  const entries: Array<[string, string]> = [];
  const seen = new Set<string>();
  for (const [key, value] of url.searchParams) {
    if (seen.has(key)) throw new WatabouUrlError(`the parameter "${key}" appears twice`);
    seen.add(key);
    entries.push([key, value]);
  }
  return entries;
}

/** Read one parameter into `params` (`name`, `population`, `size`, `seed` or any other). */
function readParam(params: WatabouParams, key: string, value: string): void {
  if (key === 'name') {
    params.name = value;
  } else if (key === 'population' || key === 'size') {
    const number = numeric(value);
    if (number === undefined)
      throw new WatabouUrlError(`"${key}" must be a number, got "${value}"`);
    params[key] = number;
  } else if (key === 'seed') {
    params.seedText = value;
    if (INTEGER.test(value) && Number.isSafeInteger(Number(value))) params.seed = Number(value);
  } else {
    params.others[key] = numeric(value) ?? value;
  }
}

/**
 * Check that a text is a watabou city-generator URL and read its parameters.
 *
 * @throws WatabouUrlError for anything else: another host, `http:`, `javascript:`, user info
 * (`https://watabou.github.io@evil.com/`), another path, a parameter given twice.
 */
export function parseWatabouUrl(text: string): ParsedWatabouUrl {
  const raw = typeof text === 'string' ? text.trim() : '';
  if (raw === '') throw new WatabouUrlError('the URL is empty');
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    throw new WatabouUrlError(`not a URL: ${raw}`);
  }
  checkOrigin(url);
  const entries = queryEntries(url);

  const params: WatabouParams = { others: {} };
  const kept: Array<[string, string]> = [];
  for (const [key, value] of entries) {
    if (key === 'export') continue; // ours to set, never part of the map
    kept.push([key, value]);
    readParam(params, key, value);
  }
  return { url: buildUrl(kept), params };
}

function buildUrl(entries: Array<[string, string]>): string {
  const query = entries.map(([k, v]) => `${encodeURIComponent(k)}=${encodeURIComponent(v)}`);
  return `${WATABOU_ORIGIN}${WATABOU_PATH}${query.length > 0 ? `?${query.join('&')}` : ''}`;
}

/** The same URL with `export=json` set (replacing any `export`): the app downloads the JSON. */
export function exportUrl(parsed: ParsedWatabouUrl): string {
  const url = new URL(parsed.url);
  const entries = [...url.searchParams].filter(([key]) => key !== 'export');
  return buildUrl([...entries, ['export', 'json']]);
}

/** FNV-1a (32 bits) of a text: a stable number from 0 to 4294967295. */
export function fnv1a(text: string): number {
  let hash = 0x811c9dc5;
  for (const byte of new TextEncoder().encode(text)) {
    hash ^= byte;
    hash = Math.imul(hash, 0x01000193) >>> 0;
  }
  return hash;
}

/**
 * The seed of the profile for a URL.
 *
 * Our seeds are safe integers. The URL's own `seed` is used when it is one. Otherwise (a seed
 * that is not an integer, too large, or missing) the seed is the FNV-1a hash of the `seed` text,
 * or of the clean URL when there is none: always the same number for the same URL.
 */
export function profileSeed(parsed: ParsedWatabouUrl): number {
  const { seed, seedText } = parsed.params;
  if (seed !== undefined) return seed;
  return fnv1a(seedText ?? parsed.url);
}
