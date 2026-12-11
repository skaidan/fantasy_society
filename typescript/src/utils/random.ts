/**
 * Seeded random number generation.
 *
 * Every service takes an injectable {@link Rng}, so output is reproducible
 * for a given seed. `Math.random()` is only used to pick a default seed when
 * the caller supplies neither a seed nor an Rng.
 */

export interface Rng {
  /** Next float in [0, 1). */
  next(): number;
  /** Integer in [0, maxExclusive). */
  int(maxExclusive: number): number;
  /** Integer in [minInclusive, maxInclusive]. */
  range(minInclusive: number, maxInclusive: number): number;
  /** True with the given probability (default 0.5). */
  bool(probability?: number): boolean;
  /** Pick a random element; throws RangeError on an empty list. */
  pick<T>(items: readonly T[]): T;
}

/** Options accepted by services that consume randomness. */
export interface RngOptions {
  /** Ready-made generator; takes precedence over `seed`. */
  rng?: Rng;
  /** Seed for a new generator. Random when omitted. */
  seed?: number;
}

/** Create a deterministic generator using the Mulberry32 algorithm. */
export function createRng(seed: number): Rng {
  let state = seed | 0;

  const next = (): number => {
    state = (state + 0x6d2b79f5) | 0;
    let t = Math.imul(state ^ (state >>> 15), 1 | state);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };

  const int = (maxExclusive: number): number => Math.floor(next() * maxExclusive);

  return {
    next,
    int,
    range: (minInclusive, maxInclusive) =>
      minInclusive + Math.floor(next() * (maxInclusive - minInclusive + 1)),
    bool: (probability = 0.5) => next() < probability,
    pick: <T>(items: readonly T[]): T => {
      if (items.length === 0) throw new RangeError('Cannot pick from an empty list');
      return items[int(items.length)];
    },
  };
}

/**
 * Resolve service options to an Rng: explicit `rng`, else a generator from
 * `seed`, else a generator seeded from `Math.random()`.
 */
export function resolveRng(options: RngOptions = {}): Rng {
  if (options.rng) return options.rng;
  const seed = options.seed ?? Math.floor(Math.random() * 1000000);
  return createRng(seed);
}
