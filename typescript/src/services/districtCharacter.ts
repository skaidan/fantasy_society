/**
 * District character: the `type` and `wealth` of a district.
 *
 * The classifier gives every district almost the same building mix, so the mix
 * alone says little. watabou's district names do carry information ("Southern
 * Slums", "Castle", "Deep Docks"), so the name is read first and the building
 * mix is only a fallback.
 *
 * Pure functions: no randomness, no city access.
 */

import type { BuildingType, DistrictType, DistrictWealth } from '../types/city-config.types';

export interface DistrictCharacter {
  type: DistrictType;
  wealth: DistrictWealth;
}

/** Count of buildings per type; absent types count as zero. */
export type BuildingCounts = Partial<Record<BuildingType, number>>;

/** Used when neither the name nor the building mix says anything. */
export const DEFAULT_CHARACTER: DistrictCharacter = { type: 'mixed', wealth: 'moderate' };

/**
 * Name keywords, checked in this order; the first row with a word in the name
 * wins. A word matches only as a whole word, case-insensitive ("Court" matches
 * "Iron Court", "Courtyard" does not).
 */
export const NAME_KEYWORDS: ReadonlyArray<{
  words: readonly string[];
  character: DistrictCharacter;
}> = [
  { words: ['slum', 'slums'], character: { type: 'residential', wealth: 'poor' } },
  { words: ['castle', 'palace', 'court'], character: { type: 'noble', wealth: 'wealthy' } },
  {
    words: ['fortress', 'military', 'citadel', 'barracks'],
    character: { type: 'administrative', wealth: 'moderate' },
  },
  {
    words: ['dock', 'docks', 'harbour', 'harbor', 'wharf'],
    character: { type: 'merchant', wealth: 'moderate' },
  },
  {
    words: ['fair', 'market', 'bazaar'],
    character: { type: 'merchant', wealth: 'moderate' },
  },
  {
    words: ['forge', 'smithy', 'foundry'],
    character: { type: 'craftsman', wealth: 'moderate' },
  },
  { words: ['temple', 'abbey', 'cathedral'], character: { type: 'temple', wealth: 'moderate' } },
];

/** A district needs at least this many buildings for its mix to count. */
export const MIN_BUILDINGS_FOR_MIX = 20;
/** A building type stands out when its share is at least this multiple of the city share... */
export const MIX_RATIO_THRESHOLD = 1.5;
/** ...and exceeds the city share by at least this much (0.03 = 3 percentage points). */
export const MIX_MARGIN_THRESHOLD = 0.03;

/** Building types that can characterise a district, with the character each gives. */
export const MIX_CHARACTERS: ReadonlyArray<{
  building: BuildingType;
  character: DistrictCharacter;
}> = [
  { building: 'noble_estate', character: { type: 'noble', wealth: 'wealthy' } },
  { building: 'merchant_house', character: { type: 'merchant', wealth: 'moderate' } },
  { building: 'craftsman_workshop', character: { type: 'craftsman', wealth: 'moderate' } },
  { building: 'temple', character: { type: 'temple', wealth: 'moderate' } },
];

function total(counts: BuildingCounts): number {
  let sum = 0;
  for (const value of Object.values(counts)) sum += value ?? 0;
  return sum;
}

/** Character given by the district name, or null when no keyword matches. */
export function characterFromName(name: string): DistrictCharacter | null {
  const tokens = new Set(
    name
      .toLowerCase()
      .split(/[^a-z]+/)
      .filter(Boolean)
  );
  for (const row of NAME_KEYWORDS) {
    if (row.words.some((word) => tokens.has(word))) return { ...row.character };
  }
  return null;
}

/**
 * Character given by the building mix, or null when no type clearly exceeds the
 * city average. If several do, the one with the largest excess wins (ties go to
 * the earlier entry of `MIX_CHARACTERS`).
 */
export function characterFromMix(
  district: BuildingCounts,
  city: BuildingCounts
): DistrictCharacter | null {
  const districtTotal = total(district);
  const cityTotal = total(city);
  if (districtTotal < MIN_BUILDINGS_FOR_MIX || cityTotal === 0) return null;

  let best: DistrictCharacter | null = null;
  let bestExcess = 0;
  for (const { building, character } of MIX_CHARACTERS) {
    const share = (district[building] ?? 0) / districtTotal;
    const cityShare = (city[building] ?? 0) / cityTotal;
    const excess = share - cityShare;
    if (share >= cityShare * MIX_RATIO_THRESHOLD && excess >= MIX_MARGIN_THRESHOLD) {
      if (excess > bestExcess) {
        best = { ...character };
        bestExcess = excess;
      }
    }
  }
  return best;
}

/**
 * Derive a district's type and wealth: name keywords first, then building
 * shares clearly above the city average, else `mixed` / `moderate`.
 */
export function deriveDistrictCharacter(
  name: string,
  district: BuildingCounts,
  city: BuildingCounts
): DistrictCharacter {
  return characterFromName(name) ?? characterFromMix(district, city) ?? { ...DEFAULT_CHARACTER };
}
