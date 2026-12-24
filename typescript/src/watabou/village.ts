/**
 * watabou Village Generator URLs (docs/VILLAGE_MAPS_STUDY.md).
 *
 * `villageUrl` writes the link and `parseVillageUrl` reads one back, refusing any other host,
 * scheme, path, user info or port, as `parseWatabouUrl` does for the city generator. The link is
 * only ever opened by a person: nothing here fetches, and `export` is never written (the page
 * has no URL parameter for its JSON export; the study found it only in a context menu).
 *
 * Only parameters that the study read in the page's script (Village 1.6.10) are written: `seed`,
 * `tags`, `width`, `height`, `name`, `pop` and `style`. `trees`, `roads` (a seed, not a flag),
 * `marked` and `preview` are read by the page but are left out: nothing of a burg maps to them.
 */

export const VILLAGE_URL = 'https://watabou.github.io/village-generator/';

/** The tags the page's script lists (`xc.tags` plus `crossroads`, which it also reads). */
export const VILLAGE_TAGS = [
  'farmland',
  'uncultivated',
  'no orchards',
  'district',
  'organic',
  'no square',
  'grove',
  'palisade',
  'sparse',
  'dense',
  'river',
  'coast',
  'island',
  'pond',
  'confluence',
  'estuary',
  'isolated',
  'highway',
  'dead end',
  'crossroads',
] as const;

/** A village generator link that cannot be built or read; the message says why. */
export class VillageUrlError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'VillageUrlError';
  }
}

export interface VillageParams {
  /** The `seed` as written: digits only, and not zero (zero means a random village). */
  seed: string;
  tags?: string[];
  width?: number;
  height?: number;
  name?: string;
  /** The people of the village; the page reads it as a whole number. */
  pop?: number;
  style?: string;
}

const DIGITS = /^\d+$/;
const KNOWN_TAGS: ReadonlySet<string> = new Set(VILLAGE_TAGS);

function checked(params: VillageParams): void {
  if (!DIGITS.test(params.seed) || /^0+$/.test(params.seed)) {
    throw new VillageUrlError(`the seed must be digits and not zero, got "${params.seed}"`);
  }
  for (const tag of params.tags ?? []) {
    if (!KNOWN_TAGS.has(tag)) throw new VillageUrlError(`unknown village tag "${tag}"`);
  }
  for (const key of ['width', 'height', 'pop'] as const) {
    const value = params[key];
    if (value !== undefined && !(Number.isInteger(value) && value >= 0)) {
      throw new VillageUrlError(`"${key}" must be a whole number, got ${String(value)}`);
    }
  }
}

/** The link of a village map: the same URL always gives the same village for one page version. */
export function villageUrl(params: VillageParams): string {
  checked(params);
  const query = new URLSearchParams();
  if (params.pop !== undefined) query.set('pop', String(params.pop));
  if (params.name !== undefined) query.set('name', params.name);
  query.set('seed', params.seed);
  if (params.width !== undefined) query.set('width', String(params.width));
  if (params.height !== undefined) query.set('height', String(params.height));
  if (params.style !== undefined) query.set('style', params.style);
  if (params.tags !== undefined && params.tags.length > 0) query.set('tags', params.tags.join(','));
  return `${VILLAGE_URL}?${query.toString()}`;
}

/**
 * Read a village generator URL.
 *
 * @throws VillageUrlError for another host, `http:`, user info, another path, a port, a parameter
 * given twice, a seed that is not digits, or a number that is not whole.
 */
export function parseVillageUrl(text: string): VillageParams {
  const raw = typeof text === 'string' ? text.trim() : '';
  let url: URL;
  try {
    url = new URL(raw);
  } catch {
    throw new VillageUrlError(raw === '' ? 'the URL is empty' : `not a URL: ${raw}`);
  }
  if (url.protocol !== 'https:' || url.username !== '' || url.password !== '') {
    throw new VillageUrlError(`only ${VILLAGE_URL} is accepted (https, no user info)`);
  }
  const paths = new Set([
    '/village-generator/',
    '/village-generator',
    '/village-generator/index.html',
  ]);
  if (url.hostname !== 'watabou.github.io' || url.port !== '' || !paths.has(url.pathname)) {
    throw new VillageUrlError(`only ${VILLAGE_URL} is accepted, not ${url.origin}${url.pathname}`);
  }
  const found = new Map<string, string>();
  for (const [key, value] of url.searchParams) {
    if (found.has(key)) throw new VillageUrlError(`the parameter "${key}" appears twice`);
    found.set(key, value);
  }
  const seed = found.get('seed');
  if (seed === undefined) throw new VillageUrlError('the URL has no seed');
  const params: VillageParams = { seed };
  const whole = (key: 'width' | 'height' | 'pop'): void => {
    const value = found.get(key);
    if (value === undefined) return;
    if (!DIGITS.test(value)) throw new VillageUrlError(`"${key}" must be a whole number`);
    params[key] = Number(value);
  };
  whole('pop');
  whole('width');
  whole('height');
  const tags = found.get('tags');
  if (tags !== undefined && tags !== '') params.tags = tags.split(',');
  const name = found.get('name');
  if (name !== undefined) params.name = name;
  const style = found.get('style');
  if (style !== undefined) params.style = style;
  checked(params);
  return params;
}
