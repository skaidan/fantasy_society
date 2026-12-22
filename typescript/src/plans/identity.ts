/**
 * Identity and plan seed of a building (docs/BUILDING_PLANS_STUDY.md, section 6.1).
 *
 * A building of a watabou map has no id in the file; the n-th polygon is `building_n`. Its
 * identity is the map's seed text and that index. The plan seed is a hash of the identity and
 * nothing else: not the building type and not the profile seed, so re-rolling types never
 * reshuffles a plan. Pure: no network, no randomness.
 */

import { fnv1a } from '../watabou/url';

/** Dwellings reads seeds from 1 to 2147483646 safely (a multiplicative generator modulo 2^31 - 1). */
export const MAX_PLAN_SEED = 2147483646;

/** `building:<mapSeed>:<index>`. The map seed is the URL's `seed` text, or the profile's seed. */
export function buildingId(mapSeed: string | number, index: number): string {
  if (!Number.isInteger(index) || index < 0) {
    throw new RangeError(`the building index must be a whole number from 0, got ${index}`);
  }
  const seed = String(mapSeed);
  if (seed === '') throw new RangeError('the map seed is empty');
  return `building:${seed}:${index}`;
}

/** The plan seed of an identity: `1 + fnv1a(id) mod 2147483646`, a whole number from 1 to 2147483646. */
export function planSeedOf(id: string): number {
  return 1 + (fnv1a(id) % MAX_PLAN_SEED);
}

/** The plan seed of the building at `index` of the map with `mapSeed`. */
export function planSeed(mapSeed: string | number, index: number): number {
  return planSeedOf(buildingId(mapSeed, index));
}
