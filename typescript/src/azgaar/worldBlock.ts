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
import type { World, WorldBurg, WorldState } from './types';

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
 * A named part of the burg (state, province, culture, religion) with the text fields asked for,
 * or `undefined` when it says nothing: the neutral lands, the default culture and no province
 * (id 0) and a name that is empty once cleaned.
 */
function namedPart<K extends string>(
  item: ({ id: number; name: string } & Partial<Record<K, string | undefined>>) | undefined,
  keys: readonly K[]
): ({ name: string } & Partial<Record<K, string>>) | undefined {
  const name = cleanText(item?.name);
  if (item === undefined || item.id <= 0 || name === undefined) return undefined;
  return { name, ...texts(item, keys) };
}

/** The states that border this one and have a relation the schema knows, at most 12. */
function neighboursOf(world: World, state: WorldState): CityProfileWorld['neighbours'] {
  const neighbours: CityProfileWorld['neighbours'] = [];
  for (const id of state.neighbors) {
    const other = world.states.find((s) => s.id === id);
    const name = cleanText(other?.name);
    const relation = state.diplomacy[id];
    if (other === undefined || other.id <= 0 || name === undefined) continue;
    if (relation === undefined || !RELATIONS.includes(relation)) continue;
    if (neighbours.length >= MAX_NEIGHBOURS) break;
    neighbours.push({ name, relation: relation as WorldRelation });
  }
  return neighbours;
}

/** The facts of the cell of the burg that the export carries. */
function landFacts(world: World, burg: WorldBurg): Partial<CityProfileWorld> {
  const block: Partial<CityProfileWorld> = {};
  const biome = cleanText(burg.biome);
  if (biome !== undefined) block.biome = biome;
  if (burg.height !== undefined && Number.isFinite(burg.height)) {
    block.height = Math.min(100, Math.max(0, Math.round(burg.height)));
  }
  block.port = burg.port;
  if (burg.coast !== undefined) block.coast = burg.coast;
  if (world.hasCells) block.river = burg.river !== undefined;
  if (burg.island !== undefined) block.island = burg.island;
  return block;
}

const FEATURES = ['walls', 'citadel', 'plaza', 'temple', 'shanty'] as const;

/** What the prices of the lore read: the money, the size, the buildings and the economy. */
function tradeFacts(world: World, burg: WorldBurg): Partial<CityProfileWorld> {
  const block: Partial<CityProfileWorld> = {};
  const currency = cleanText(world.settings.money);
  if (currency !== undefined) block.currency = currency;
  if (Number.isFinite(burg.people) && burg.people > 0) block.people = Math.round(burg.people);
  const features = FEATURES.filter((feature) => burg[feature]);
  if (features.length > 0) block.features = [...features];
  if (burg.temperature !== undefined && Number.isFinite(burg.temperature)) {
    block.temperature = Math.round(burg.temperature);
  }
  const economy: NonNullable<CityProfileWorld['economy']> = {};
  const finite = (n: number | undefined): n is number => n !== undefined && Number.isFinite(n);
  if (finite(burg.product)) economy.product = burg.product;
  if (finite(burg.treasury)) economy.treasury = burg.treasury;
  if (finite(burg.state?.salesTax)) economy.salesTax = burg.state.salesTax;
  if (Object.keys(economy).length > 0) block.economy = economy;
  return block;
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

  const state = namedPart(burg.state, ['fullName', 'form', 'formName'] as const);
  if (state !== undefined) block.state = state;
  const province = namedPart(burg.province, ['fullName'] as const);
  if (province !== undefined) block.province = province;
  const culture = namedPart(burg.culture, ['type'] as const);
  if (culture !== undefined) block.culture = culture;
  const religion = namedPart(burg.religion, ['type', 'form', 'deity'] as const);
  if (religion !== undefined) block.religion = religion;
  Object.assign(block, landFacts(world, burg));
  block.capitalOfState = burg.capital;
  Object.assign(block, tradeFacts(world, burg));
  block.neighbours = state !== undefined && burg.state ? neighboursOf(world, burg.state) : [];
  const nearby = nearbyBurgs(world, burg);
  if (nearby.length > 0) block.nearby = nearby;
  const sheet = sheetOf(world, burg);
  if (sheet !== undefined) block.sheet = sheet;
  return block as CityProfileWorld;
}
