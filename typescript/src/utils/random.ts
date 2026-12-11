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
  /** Pick a random element of a non-empty list. */
  pick<T>(items: readonly T[]): T;
}

/** Options accepted by services that consume randomness. */
export interface RngOptions {
  /** Ready-made generator; takes precedence over `seed`. */
  rng?: Rng;
  /** Seed for a new generator. Random when omitted. */
  seed?: number;
}

/**
 * Underlying generator algorithms.
 *
 * - `lcg`: linear congruential generator (a=9301, c=49297, m=233280) with an
 *   integer state. Used by `BuildingClassifier`.
 * - `lcg-fractional`: the same recurrence applied to its own normalised
 *   output (state in [0, 1)). Its output is confined to roughly
 *   [0.211, 0.251], so it is a poor generator; kept only so existing
 *   `PopulationDistributor` output stays identical.
 */
export type RngAlgorithm = 'lcg' | 'lcg-fractional';

export function createRng(seed: number, algorithm: RngAlgorithm = 'lcg'): Rng {
  let state = seed;

  const next =
    algorithm === 'lcg'
      ? (): number => {
          state = (state * 9301 + 49297) % 233280;
          return state / 233280;
        }
      : (): number => {
          state = ((state * 9301 + 49297) % 233280) / 233280;
          return state;
        };

  const int = (maxExclusive: number): number => Math.floor(next() * maxExclusive);

  return {
    next,
    int,
    range: (minInclusive, maxInclusive) =>
      minInclusive + Math.floor(next() * (maxInclusive - minInclusive + 1)),
    bool: (probability = 0.5) => next() < probability,
    pick: <T>(items: readonly T[]): T => items[int(items.length)],
  };
}

/**
 * Resolve service options to an Rng: explicit `rng`, else a generator from
 * `seed`, else a generator seeded from `Math.random()`.
 */
export function resolveRng(options: RngOptions = {}, algorithm: RngAlgorithm = 'lcg'): Rng {
  if (options.rng) return options.rng;
  const seed = options.seed ?? Math.floor(Math.random() * 1000000);
  return createRng(seed, algorithm);
}
