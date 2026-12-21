/**
 * The `world` block of a city profile: what the Azgaar world says about a burg and its state.
 *
 * Every text is the user's own file, so it is cleaned (control characters out, white space
 * collapsed, at most 120 characters) and a text that ends up empty is left out. A field the
 * export does not carry is left out too. See `docs/AZGAAR_MAPPINGS.md`.
 */

import type { CityProfileWorld, WorldRelation } from '../services/CityProfile';
import { nearbyBurgs } from './nearby';
import { sheetOf } from './sheet';
import { cleanText } from './text';
import type { World, WorldBurg } from './types';

/** The most neighbouring states of the block (the schema says the same). */
const MAX_NEIGHBOURS = 12;

const RELATIONS: readonly string[] = [
  'Ally',
  'Friendly',
  'Neutral',
  'Suspicion',
  'Enemy',
  'Unknown',
  'Rival',
  'Vassal',
  'Suzerain',
];

export { cleanText };

/** The text fields of an object, cleaned, and only those that are left. */
function texts<K extends string>(
  source: Partial<Record<K, string | undefined>>,
  keys: readonly K[]
): Partial<Record<K, string>> {
  const out: Partial<Record<K, string>> = {};
  for (const key of keys) {
    const value = cleanText(source[key]);
    if (value !== undefined) out[key] = value;
  }
  return out;
}

/**
 * The world block of a burg. The keys are in a fixed order, so the same world always writes the
 * same file; a field the export does not carry is left out.
 */
export function worldBlock(world: World, burg: WorldBurg): CityProfileWorld {
  const block: Partial<CityProfileWorld> = {
    generator: 'azgaar',
    version: cleanText(world.version) ?? 'unknown',
    id: burg.id,
  };
  const group = cleanText(burg.group);
  if (group !== undefined) block.group = group;

  // Neutral lands (state 0), the default culture (0) and no province (0) say nothing
  const state = burg.state !== undefined && burg.state.id > 0 ? burg.state : undefined;
  const stateName = cleanText(state?.name);
  const neighbours: CityProfileWorld['neighbours'] = [];
  if (state !== undefined && stateName !== undefined) {
    block.state = {
      name: stateName,
      ...texts(state, ['fullName', 'form', 'formName'] as const),
    };
    for (const id of state.neighbors) {
      const other = world.states.find((s) => s.id === id);
      const name = cleanText(other?.name);
      const relation = state.diplomacy[id];
      if (other === undefined || other.id <= 0 || name === undefined) continue;
      if (relation === undefined || !RELATIONS.includes(relation)) continue;
      if (neighbours.length >= MAX_NEIGHBOURS) break;
      neighbours.push({ name, relation: relation as WorldRelation });
    }
  }

  const provinceName = cleanText(burg.province?.name);
  if (burg.province !== undefined && burg.province.id > 0 && provinceName !== undefined) {
    block.province = { name: provinceName, ...texts(burg.province, ['fullName'] as const) };
  }
  const cultureName = cleanText(burg.culture?.name);
  if (burg.culture !== undefined && burg.culture.id > 0 && cultureName !== undefined) {
    block.culture = { name: cultureName };
  }
  const religionName = cleanText(burg.religion?.name);
  if (burg.religion !== undefined && burg.religion.id > 0 && religionName !== undefined) {
    block.religion = {
      name: religionName,
      ...texts(burg.religion, ['type', 'form', 'deity'] as const),
    };
  }
  const biome = cleanText(burg.biome);
  if (biome !== undefined) block.biome = biome;
  if (burg.height !== undefined && Number.isFinite(burg.height)) {
    block.height = Math.min(100, Math.max(0, Math.round(burg.height)));
  }
  block.port = burg.port;
  if (burg.coast !== undefined) block.coast = burg.coast;
  if (world.hasCells) block.river = burg.river !== undefined;
  if (burg.island !== undefined) block.island = burg.island;
  block.capitalOfState = burg.capital;
  block.neighbours = neighbours;
  const nearby = nearbyBurgs(world, burg);
  if (nearby.length > 0) block.nearby = nearby;
  const sheet = sheetOf(world, burg);
  if (sheet !== undefined) block.sheet = sheet;
  return block as CityProfileWorld;
}
