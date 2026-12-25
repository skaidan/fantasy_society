/**
 * The shareable link: the choices of the page written into the address hash, read back strictly.
 *
 * No DOM here. A hash value only ever sets a form field: it is parsed to a number, an enum or a
 * short text first, and what the page does with it is what it does with the same text typed in.
 * The hash is never sent to a server (it stays in the browser), and nothing but settings is kept:
 * never a map or a world.
 */

import type { Lang } from './i18n';
import { readWatabouUrl } from './pipeline';

/** What a link can carry. Every field is optional: a missing one keeps the page's default. */
export interface ShareSettings {
  /** A world of Azgaar instead of a city. */
  mode?: 'world';
  /** The id of one of the bundled maps. */
  sample?: string;
  name?: string;
  population?: number;
  seed?: number;
  /** A lore version from 1; the latest is the default and is not written. */
  lore?: number;
  lang?: Lang;
  players?: boolean;
  coherent?: boolean;
  /** A watabou URL the parser accepts. */
  url?: string;
  /** The id of a burg of the world, and the name of the state its list is narrowed to. */
  burg?: number;
  state?: string;
}

/** What the decoder checks a value against. */
export interface ShareContext {
  /** The ids of the bundled maps. */
  samples: readonly string[];
  /** Whether a watabou URL is one the page accepts (default: the library's parser). */
  acceptUrl?: (text: string) => boolean;
}

const MAX_TEXT = 80;
const MAX_URL = 1000;
const MAX_NUMBER = 1_000_000_000;

/** `-12`, `0`, `12`: no sign but the minus, no spaces, no exponent, no leading plus. */
function wholeNumber(text: string): number | undefined {
  if (!/^-?\d{1,15}$/.test(text)) return undefined;
  const value = Number(text);
  return Number.isSafeInteger(value) ? value : undefined;
}

function positive(text: string): number | undefined {
  const value = wholeNumber(text);
  return value !== undefined && value >= 1 && value <= MAX_NUMBER ? value : undefined;
}

/** A short single line of text without control characters, or `undefined`. */
function plainText(text: string, max: number): string | undefined {
  for (const char of text) {
    const code = char.codePointAt(0) ?? 0;
    // control characters and the two Unicode line separators
    if (code < 32 || (code >= 127 && code <= 159) || code === 0x2028 || code === 0x2029) {
      return undefined;
    }
  }
  const clean = text.trim();
  return clean === '' || clean.length > max ? undefined : clean;
}

function flag(text: string): boolean | undefined {
  return text === '1' ? true : text === '0' ? false : undefined;
}

function defaultAccept(text: string): boolean {
  return readWatabouUrl(text).ok;
}

/** One `key=value` pair of the hash, decoded; `undefined` when the escapes are broken. */
function splitPair(pair: string): [string, string] | undefined {
  const at = pair.indexOf('=');
  if (at <= 0) return undefined;
  try {
    return [pair.slice(0, at), decodeURIComponent(pair.slice(at + 1))];
  } catch {
    return undefined;
  }
}

/**
 * Read a hash (`#a=1&b=2` or the same without the `#`). Unknown keys, repeated keys (the first
 * wins) and values that do not pass their check are ignored. It never throws.
 */
export function decodeSettings(hash: string, context: ShareContext): ShareSettings {
  const out: ShareSettings = {};
  const seen = new Set<string>();
  const accept = context.acceptUrl ?? defaultAccept;
  const body = hash.startsWith('#') ? hash.slice(1) : hash;
  for (const pair of body.split('&')) {
    const parts = splitPair(pair);
    if (parts === undefined) continue;
    const [key, value] = parts;
    if (seen.has(key)) continue;
    seen.add(key);
    switch (key) {
      case 'mode':
        if (value === 'world') out.mode = 'world';
        break;
      case 'sample':
        if (context.samples.includes(value)) out.sample = value;
        break;
      case 'name': {
        const text = plainText(value, MAX_TEXT);
        if (text !== undefined) out.name = text;
        break;
      }
      case 'pop': {
        const number = positive(value);
        if (number !== undefined) out.population = number;
        break;
      }
      case 'seed': {
        const number = wholeNumber(value);
        if (number !== undefined) out.seed = number;
        break;
      }
      case 'lore': {
        const number = /^\d{1,4}$/.test(value) ? positive(value) : undefined;
        if (number !== undefined) out.lore = number;
        break;
      }
      case 'lang':
        if (value === 'en' || value === 'es') out.lang = value;
        break;
      case 'players': {
        const on = flag(value);
        if (on !== undefined) out.players = on;
        break;
      }
      case 'coherent': {
        const on = flag(value);
        if (on !== undefined) out.coherent = on;
        break;
      }
      case 'url': {
        const text = plainText(value, MAX_URL);
        if (text !== undefined && accept(text)) out.url = text;
        break;
      }
      case 'burg': {
        const number = wholeNumber(value);
        if (number !== undefined && number >= 0 && number <= MAX_NUMBER) out.burg = number;
        break;
      }
      case 'state': {
        const text = plainText(value, MAX_TEXT);
        if (text !== undefined) out.state = text;
        break;
      }
      default:
        break;
    }
  }
  return out;
}

/** A value for the hash: escaped, but with the characters of a URL that need no escape kept. */
function escapeValue(value: string): string {
  return encodeURIComponent(value)
    .replace(/%3A/g, ':')
    .replace(/%2F/g, '/')
    .replace(/%3F/g, '?')
    .replace(/%2C/g, ',');
}

/** The hash, without the `#`: short, with the keys in a fixed order. Empty when nothing is set. */
export function encodeSettings(settings: ShareSettings): string {
  const pairs: Array<[string, string]> = [];
  if (settings.mode === 'world') pairs.push(['mode', 'world']);
  if (settings.sample !== undefined) pairs.push(['sample', settings.sample]);
  if (settings.seed !== undefined) pairs.push(['seed', String(settings.seed)]);
  if (settings.name !== undefined) pairs.push(['name', settings.name]);
  if (settings.population !== undefined) pairs.push(['pop', String(settings.population)]);
  if (settings.lore !== undefined) pairs.push(['lore', String(settings.lore)]);
  if (settings.lang !== undefined) pairs.push(['lang', settings.lang]);
  if (settings.players === true) pairs.push(['players', '1']);
  if (settings.coherent === true) pairs.push(['coherent', '1']);
  if (settings.url !== undefined) pairs.push(['url', settings.url]);
  if (settings.burg !== undefined) pairs.push(['burg', String(settings.burg)]);
  if (settings.state !== undefined) pairs.push(['state', settings.state]);
  return pairs.map(([key, value]) => `${key}=${escapeValue(value)}`).join('&');
}

/** Whether a hash carried anything the page understands. */
export function hasSettings(settings: ShareSettings): boolean {
  return Object.keys(settings).length > 0;
}

// ---- the last choice, kept in the browser ----

export const STORAGE_KEY = 'fantasy-society:settings';

/** The part of `Storage` that is used (a test gives a plain object). */
export interface SettingsStore {
  getItem(key: string): string | null;
  setItem(key: string, value: string): void;
  removeItem(key: string): void;
}

/** The kept choice, read as strictly as a hash; nothing, or a store that fails, gives `{}`. */
export function loadStored(store: SettingsStore | undefined, context: ShareContext): ShareSettings {
  try {
    const text = store?.getItem(STORAGE_KEY);
    return typeof text === 'string' ? decodeSettings(text, context) : {};
  } catch {
    return {};
  }
}

/** Keep the choice (only settings, in the same form as the hash). A full or blocked store is ignored. */
export function saveStored(store: SettingsStore | undefined, settings: ShareSettings): void {
  try {
    const text = encodeSettings(settings);
    if (text === '') store?.removeItem(STORAGE_KEY);
    else store?.setItem(STORAGE_KEY, text);
  } catch {
    // the browser does not let the page keep anything: the link still works
  }
}

export function clearStored(store: SettingsStore | undefined): void {
  try {
    store?.removeItem(STORAGE_KEY);
  } catch {
    // nothing to clear
  }
}

// ---- copying the link ----

export type CopyResult = 'copied' | 'selected' | 'failed';

export interface CopyEnv {
  /** `navigator.clipboard.writeText`, when the browser has it and the page may use it. */
  writeText?: (text: string) => Promise<void>;
  /** The fallback: show the text selected so the person can copy it; `false` if it cannot. */
  select: (text: string) => boolean;
}

/** Copy with the Clipboard API; when it is missing or refuses, select the text instead. */
export async function copyText(text: string, env: CopyEnv): Promise<CopyResult> {
  if (env.writeText !== undefined) {
    try {
      await env.writeText(text);
      return 'copied';
    } catch {
      // refused (no permission, not a secure page): fall through to the selection
    }
  }
  try {
    return env.select(text) ? 'selected' : 'failed';
  } catch {
    return 'failed';
  }
}
