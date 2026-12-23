/**
 * District wealth: a guess from what the map shows, always relative to the same city.
 *
 * The district name still wins when it says something (castle, slum; see
 * `districtCharacter.ts`). Otherwise each district gets a score from its houses and its place on
 * the map, and the score is split with fixed thresholds. Pure functions: no randomness.
 */

import type { BuildingCounts } from './districtCharacter';

/** What the map shows about one district. Raw numbers: the comparison with the city is made here. */
export interface DistrictEvidence {
  /** Buildings inside the district. */
  buildingCount: number;
  /** Median footprint area of those buildings (map units squared); 0 when there are none. */
  medianArea: number;
  /** Area of the district polygon (map units squared); 0 when unknown. */
  area: number;
  /** Distance from the district centre to the city centre (plaza, else the buildings' centre); null when unknown. */
  centreDistance: number | null;
  /** True or false when the map has walls; null when it has none. */
  insideWalls: boolean | null;
  /** Count per building type inside the district. */
  counts: BuildingCounts;
}

/** Weights of the parts of the score; each part is in [-1, 1] before its weight. */
export const WEALTH_WEIGHTS = {
  size: 1,
  density: 0.5,
  centre: 1,
  walls: 0.75,
  mix: 0.75,
} as const;

/** A score at or above this is wealthy. */
export const WEALTHY_THRESHOLD = 1.1;
/** A score at or below this is poor. */
export const POOR_THRESHOLD = -0.75;

/** A district needs at least this many buildings for its houses to say anything. */
const MIN_BUILDINGS = 10;
/** Building types whose share makes a district richer. */
const RICH_BUILDINGS = ['noble_estate', 'merchant_house', 'temple'] as const;

function clamp(value: number, low = -1, high = 1): number {
  return Math.min(high, Math.max(low, value));
}

/** log2 of a ratio, clamped to [-1, 1]: twice the city value is +1, half is -1. */
function logRatio(value: number, reference: number): number {
  if (!(value > 0) || !(reference > 0)) return 0;
  return clamp(Math.log2(value / reference));
}

export function median(values: readonly number[]): number {
  if (values.length === 0) return 0;
  const sorted = [...values].sort((a, b) => a - b);
  const mid = sorted.length >> 1;
  return sorted.length % 2 === 1 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
}

function sum(counts: BuildingCounts): number {
  let n = 0;
  for (const value of Object.values(counts)) n += value ?? 0;
  return n;
}

function richShare(counts: BuildingCounts): number {
  const all = sum(counts);
  if (all === 0) return 0;
  let rich = 0;
  for (const type of RICH_BUILDINGS) rich += counts[type] ?? 0;
  return rich / all;
}

/**
 * One score per district (same order): positive is richer than the city's typical district.
 *
 * - size: median house footprint against the median of the districts (bigger houses, richer)
 * - density: buildings per district area against the city's (crowded, poorer)
 * - centre: distance to the city centre against the farthest district (closer, richer)
 * - walls: inside the walls +, outside -, when the map has walls
 * - mix: share of noble estates, merchant houses and temples against the city's
 *
 * A part the map cannot give (too few buildings, no polygon, no centre, no walls) counts as 0.
 */
export function wealthScores(
  districts: readonly DistrictEvidence[],
  city: BuildingCounts
): number[] {
  const withHouses = districts.filter((d) => d.buildingCount >= MIN_BUILDINGS);
  const refArea = median(withHouses.map((d) => d.medianArea).filter((a) => a > 0));
  const densities = withHouses.filter((d) => d.area > 0).map((d) => d.buildingCount / d.area);
  const refDensity = median(densities);
  const distances = districts.map((d) => d.centreDistance).filter((d): d is number => d !== null);
  const maxDistance = distances.length > 0 ? Math.max(...distances) : 0;
  const medianDistance = median(distances);
  const cityRich = richShare(city);

  return districts.map((d) => {
    let score = 0;
    if (d.buildingCount >= MIN_BUILDINGS) {
      score += WEALTH_WEIGHTS.size * logRatio(d.medianArea, refArea);
      if (d.area > 0)
        score -= WEALTH_WEIGHTS.density * logRatio(d.buildingCount / d.area, refDensity);
      if (cityRich > 0) {
        score += WEALTH_WEIGHTS.mix * logRatio(richShare(d.counts), cityRich);
      }
    }
    if (d.centreDistance !== null && maxDistance > 0) {
      // 0 at the median distance, +1 at the centre, -1 at the farthest district
      const span =
        d.centreDistance <= medianDistance ? medianDistance : maxDistance - medianDistance;
      score +=
        span > 0 ? WEALTH_WEIGHTS.centre * clamp((medianDistance - d.centreDistance) / span) : 0;
    }
    if (d.insideWalls !== null) score += WEALTH_WEIGHTS.walls * (d.insideWalls ? 1 : -1);
    return score;
  });
}

/** Split a score: wealthy from `WEALTHY_THRESHOLD`, poor up to `POOR_THRESHOLD`, else moderate. */
export function wealthFromScore(score: number): 'wealthy' | 'moderate' | 'poor' {
  if (score >= WEALTHY_THRESHOLD) return 'wealthy';
  if (score <= POOR_THRESHOLD) return 'poor';
  return 'moderate';
}
