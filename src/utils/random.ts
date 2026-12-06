/**
 * Seeded Random Number Generator
 * Provides deterministic random values for reproducible generation
 */

/**
 * Create a seeded random function using Linear Congruential Generator
 * Based on MINSTD (Park and Miller)
 */
export function createSeededRandom(seed?: number): () => number {
  let currentSeed = seed ?? Date.now();

  return function random(): number {
    currentSeed = (currentSeed * 9301 + 49297) % 233280;
    return currentSeed / 233280;
  };
}

/**
 * Alternative: Create a seeded random using the Mulberry32 algorithm
 * More modern and passes statistical tests better
 */
export function createSeededRandomMulberry32(seed?: number): () => number {
  let s = seed ?? Date.now();

  return function random(): number {
    s |= 0;
    s = (s + 0x6d2b79f5) | 0;
    let t = Math.imul(s ^ (s >>> 15), 1 | s);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
