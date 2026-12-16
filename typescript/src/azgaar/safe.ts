/**
 * Defensive reading of untrusted JSON. A file is data, never code: keys are read one by one by
 * name, never copied over an object, and nothing is evaluated.
 */

const DANGEROUS = new Set(['__proto__', 'constructor', 'prototype']);
const MAX_DEPTH = 24;
const MAX_NODES = 20_000;

export function isObject(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

/** An own property, or undefined. */
export function own(value: unknown, key: string): unknown {
  return isObject(value) && Object.prototype.hasOwnProperty.call(value, key)
    ? value[key]
    : undefined;
}

export function str(value: unknown, key: string): string | undefined {
  const found = own(value, key);
  return typeof found === 'string' ? found : undefined;
}

export function num(value: unknown, key: string): number | undefined {
  const found = own(value, key);
  return typeof found === 'number' && Number.isFinite(found) ? found : undefined;
}

/** A 0/1 or true/false flag. */
export function flag(value: unknown, key: string): boolean {
  const found = own(value, key);
  return found === true || (typeof found === 'number' && found !== 0);
}

export function list(value: unknown, key: string): unknown[] {
  const found = own(value, key);
  return Array.isArray(found) ? found : [];
}

export function numbers(value: unknown, key: string): number[] {
  return list(value, key).filter((n): n is number => typeof n === 'number' && Number.isFinite(n));
}

export function strings(value: unknown, key: string): string[] {
  return list(value, key).filter((s): s is string => typeof s === 'string');
}

/**
 * A copy of a piece of data (a coat of arms, a name's meaning) without the keys that could
 * reach an object's prototype, and at most `MAX_DEPTH` deep and `MAX_NODES` large.
 * Anything else (functions cannot come from JSON) is dropped.
 */
export function clean(value: unknown): unknown {
  let nodes = 0;
  const copy = (item: unknown, depth: number): unknown => {
    if (++nodes > MAX_NODES || depth > MAX_DEPTH) return undefined;
    if (item === null || typeof item === 'string' || typeof item === 'boolean') return item;
    if (typeof item === 'number') return Number.isFinite(item) ? item : undefined;
    if (Array.isArray(item)) return item.map((entry) => copy(entry, depth + 1));
    if (isObject(item)) {
      const out: Record<string, unknown> = Object.create(null) as Record<string, unknown>;
      for (const key of Object.keys(item)) {
        if (DANGEROUS.has(key)) continue;
        out[key] = copy(item[key], depth + 1);
      }
      // a plain object again, so it prints and compares as one
      return Object.fromEntries(Object.entries(out));
    }
    return undefined;
  };
  return copy(value, 0);
}

/** Parse JSON text; undefined when it is not JSON. */
export function parseJson(text: string): unknown {
  try {
    return JSON.parse(text);
  } catch {
    return undefined;
  }
}
