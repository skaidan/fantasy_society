/**
 * The `world` block of a city profile: what the Azgaar world says about a burg and its state.
 *
 * Every text is the user's own file, so it is cleaned (control characters out, white space
 * collapsed, at most 120 characters) and a text that ends up empty is left out. A field the
 * export does not carry is left out too. See `docs/AZGAAR_MAPPINGS.md`.
 */

import type { CityProfileFlow, CityProfileWorld, WorldRelation } from '../services/CityProfile';
import { calendarOf, carriesChronicle, chronicleOf, historyOf } from './history';
import { aroundOf } from './around';
import { nearbyBurgs } from './nearby';
import { sheetOf } from './sheet';
import { hubsOf, travelOf } from './travel';
import { cleanText } from './text';
import type { World, WorldBurg, WorldState, WorldTradeFlow } from './types';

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
  if (burg.precipitation !== undefined && Number.isFinite(burg.precipitation)) {
    block.precipitation = Math.min(255, Math.max(0, Math.round(burg.precipitation)));
  }
  const economy: NonNullable<CityProfileWorld['economy']> = {};
  const finite = (n: number | undefined): n is number => n !== undefined && Number.isFinite(n);
  if (finite(burg.product)) economy.product = burg.product;
  if (finite(burg.treasury)) economy.treasury = burg.treasury;
  if (finite(burg.state?.salesTax)) economy.salesTax = burg.state.salesTax;
  if (Object.keys(economy).length > 0) block.economy = economy;
  return block;
}

/** A burg as a partner of a trade, when its name says something once cleaned. */
function partner({ id, name }: { id: number; name: string }) {
  const cleaned = cleanText(name);
  return cleaned === undefined || id <= 0 ? undefined : { id, name: cleaned };
}

const names = (list: string[]): string[] => list.flatMap((name) => cleanText(name) ?? []);

/** The most tags of a good (the schema says the same). */
const MAX_TAGS = 12;

function flowsOf<K extends 'to' | 'from'>(flows: WorldTradeFlow[], key: K) {
  return flows.flatMap((flow) => {
    const good = cleanText(flow.good);
    const market = partner(flow.market);
    if (good === undefined || market === undefined) return [];
    return [{ good, [key]: market, amount: flow.amount } as CityProfileFlow<K>];
  });
}

/** What the burg produces, the market it belongs to and what it trades. */
function economyFacts(burg: WorldBurg): Partial<CityProfileWorld> {
  const block: Partial<CityProfileWorld> = {};
  const goods = (burg.goods ?? []).flatMap(({ name, tags, amount }) => {
    const cleaned = cleanText(name);
    return cleaned === undefined
      ? []
      : [{ name: cleaned, tags: names(tags).slice(0, MAX_TAGS), amount }];
  });
  if (goods.length > 0) block.goods = goods;
  const center = burg.market && partner(burg.market.center);
  if (burg.market !== undefined && center !== undefined) {
    const { isCenter, dear, cheap } = burg.market;
    block.market = { center, isCenter, dear: names(dear), cheap: names(cheap) };
  }
  const exports = flowsOf(burg.trade?.exports ?? [], 'to');
  const imports = flowsOf(burg.trade?.imports ?? [], 'from');
  if (exports.length > 0 || imports.length > 0) block.trade = { exports, imports };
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
  const province = namedPart(burg.province, ['fullName', 'formName'] as const);
  if (province !== undefined) {
    const seat = burg.province?.burg;
    block.province = seat !== undefined && seat > 0 ? { ...province, seat } : province;
  }
  const culture = namedPart(burg.culture, ['type'] as const);
  if (culture !== undefined) block.culture = culture;
  const religion = namedPart(burg.religion, ['type', 'form', 'deity'] as const);
  if (religion !== undefined) block.religion = religion;
  Object.assign(block, landFacts(world, burg));
  block.capitalOfState = burg.capital;
  Object.assign(block, tradeFacts(world, burg), economyFacts(burg));
  block.neighbours = state !== undefined && burg.state ? neighboursOf(world, burg.state) : [];
  const nearby = nearbyBurgs(world, burg);
  if (nearby.length > 0) block.nearby = nearby;
  const sheet = sheetOf(world, burg);
  if (sheet !== undefined) block.sheet = sheet;
  const calendar = calendarOf(world);
  if (calendar !== undefined) block.calendar = calendar;
  const history = historyOf(world, burg);
  if (history.length > 0) block.history = history;
  if (burg.state && carriesChronicle(world, burg)) {
    const chronicle = chronicleOf(world, burg.state.id);
    if (chronicle !== undefined) block.chronicle = chronicle;
  }
  const around = aroundOf(world, burg);
  if (around.length > 0) block.around = around;
  const travel = travelOf(world, burg);
  if (travel.length > 0) block.travel = travel;
  const hubs = hubsOf(world, burg);
  if (hubs.length > 0) block.hubs = hubs;
  return block as CityProfileWorld;
}
