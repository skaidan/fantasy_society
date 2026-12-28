/**
 * The economy of a world, per burg: what it produces, the market it belongs to and what it
 * trades. Read from the goods catalogue, the burgs' `production`, the markets, the market of each
 * cell and the deals of Azgaar's app. A file that lacks them gives nothing: nothing is invented.
 * See docs/AZGAAR_MAPPINGS.md, "The economy of Azgaar 1.163".
 */

import { flag, isObject, list, num, own, str, strings } from './safe';
import type { WorldGood, WorldMarket, WorldTrade, WorldTradeFlow } from './types';

/** The most goods a burg is said to produce. */
export const MAX_GOODS = 8;
/** The most dear and cheap goods of a market. */
export const MAX_PRICED = 5;
/** The most exports and imports of a burg. */
export const MAX_FLOWS = 6;

/** The kinds of a deal (`DEAL_KINDS` of Azgaar): 3 is kept at home, 4 is a state's order. */
const EXPORT_KINDS = [0];
const IMPORT_KINDS = [1, 2];

/** The records of the file the economy is read from. */
export interface RawEconomy {
  goods: unknown[];
  markets: unknown[];
  deals: unknown[];
  burgs: unknown[];
}

interface Good {
  name: string;
  tags: string[];
  value?: number;
}

export interface BurgEconomy {
  goods?: WorldGood[];
  market?: WorldMarket;
  trade?: WorldTrade;
}

const round = (value: number): number => Math.round(value * 100) / 100;

/** The pairs of `[id, number]` of a list such as `burg.production`. */
function pairs(value: unknown): [number, number][] {
  if (!Array.isArray(value)) return [];
  return value.flatMap((pair): [number, number][] => {
    if (!Array.isArray(pair)) return [];
    const [id, amount] = pair as unknown[];
    return typeof id === 'number' && typeof amount === 'number' && Number.isFinite(amount)
      ? [[id, amount]]
      : [];
  });
}

function catalogue(items: unknown[]): Map<number, Good> {
  const out = new Map<number, Good>();
  for (const item of items) {
    const id = num(item, 'i');
    const name = str(item, 'name');
    if (id === undefined || name === undefined) continue;
    const value = num(item, 'value');
    out.set(id, { name, tags: strings(item, 'tags'), ...(value !== undefined && { value }) });
  }
  return out;
}

/** The names of the burgs that are not removed, by id. */
function burgNames(burgs: unknown[]): Map<number, string> {
  const out = new Map<number, string>();
  burgs.forEach((burg, index) => {
    if (!isObject(burg) || flag(burg, 'removed')) return;
    const id = num(burg, 'i') ?? index;
    const name = str(burg, 'name');
    if (id > 0 && name !== undefined) out.set(id, name);
  });
  return out;
}

/** The deals of each burg: `[burg, market, good, kind, units, price, tax, tariff, carriage]`. */
function dealsByBurg(deals: unknown[]): Map<number, number[][]> {
  const out = new Map<number, number[][]>();
  for (const deal of deals) {
    if (!Array.isArray(deal) || deal.length < 5) continue;
    if (!deal.slice(0, 5).every((n) => typeof n === 'number' && Number.isFinite(n))) continue;
    const row = deal as number[];
    const found = out.get(row[0] as number);
    if (found) found.push(row);
    else out.set(row[0] as number, [row]);
  }
  return out;
}

/** The goods of `production`, the largest first. */
function produced(production: unknown, goods: Map<number, Good>): WorldGood[] {
  return pairs(production)
    .filter(([id, amount]) => amount > 0 && goods.has(id))
    .sort((a, b) => b[1] - a[1] || a[0] - b[0])
    .slice(0, MAX_GOODS)
    .map(([id, amount]) => {
      const good = goods.get(id) as Good;
      return { name: good.name, tags: good.tags, amount: round(amount) };
    });
}

/** The goods a market sells furthest above and below their catalogue value. */
function priced(market: unknown, goods: Map<number, Good>): { dear: string[]; cheap: string[] } {
  const stock = own(market, 'goods');
  const ratios: { id: number; name: string; ratio: number }[] = [];
  for (const [id, good] of goods) {
    const price = num(own(stock, String(id)), 'price');
    if (price === undefined || good.value === undefined || good.value <= 0) continue;
    ratios.push({ id, name: good.name, ratio: price / good.value });
  }
  const pick = (keep: (r: number) => boolean, sign: number): string[] =>
    ratios
      .filter(({ ratio }) => keep(ratio))
      .sort((a, b) => sign * (a.ratio - b.ratio) || a.id - b.id)
      .slice(0, MAX_PRICED)
      .map(({ name }) => name);
  return { dear: pick((r) => r > 1, -1), cheap: pick((r) => r < 1, 1) };
}

/** The units of the deals of the given kinds, summed by good and market, the largest first. */
function flows(
  deals: number[][],
  kinds: number[],
  goods: Map<number, Good>,
  center: (market: number) => { id: number; name: string } | undefined
): WorldTradeFlow[] {
  const sums = new Map<string, { good: number; market: number; units: number }>();
  for (const [, market, good, kind, units] of deals as [number, number, number, number, number][]) {
    if (!kinds.includes(kind) || units <= 0) continue;
    const key = `${good}:${market}`;
    const sum = sums.get(key);
    if (sum) sum.units += units;
    else sums.set(key, { good, market, units });
  }
  const out: WorldTradeFlow[] = [];
  for (const { good, market, units } of [...sums.values()].sort(
    (a, b) => b.units - a.units || a.good - b.good || a.market - b.market
  )) {
    const name = goods.get(good)?.name;
    const partner = center(market);
    if (name === undefined || partner === undefined || round(units) <= 0) continue;
    out.push({ good: name, market: partner, amount: round(units) });
    if (out.length >= MAX_FLOWS) break;
  }
  return out;
}

/**
 * Reads the economy once and gives it burg by burg. `cellMarket` is the market of the burg's cell
 * (0 or `undefined` when the file does not say).
 */
export function economyReader(
  raw: RawEconomy
): (item: unknown, id: number, cellMarket: number | undefined) => BurgEconomy {
  const goods = catalogue(raw.goods);
  const names = burgNames(raw.burgs);
  const deals = dealsByBurg(raw.deals);
  const markets = new Map<number, unknown>();
  const centers = new Map<number, number>();
  for (const market of raw.markets) {
    const id = num(market, 'i');
    if (id === undefined || id <= 0 || flag(market, 'removed')) continue;
    markets.set(id, market);
    const burg = num(market, 'centerBurgId');
    if (burg !== undefined) centers.set(burg, id);
  }
  const center = (market: number): { id: number; name: string } | undefined => {
    const id = num(markets.get(market), 'centerBurgId');
    const name = id === undefined ? undefined : names.get(id);
    return id === undefined || name === undefined ? undefined : { id, name };
  };

  return (item, id, cellMarket) => {
    const out: BurgEconomy = {};
    const made = produced(own(item, 'production'), goods);
    if (made.length > 0) out.goods = made;

    const marketId = markets.has(cellMarket ?? 0) ? (cellMarket as number) : centers.get(id);
    const partner = marketId === undefined ? undefined : center(marketId);
    if (marketId !== undefined && partner !== undefined) {
      out.market = {
        center: partner,
        isCenter: partner.id === id,
        ...priced(markets.get(marketId), goods),
      };
    }

    const burgDeals = deals.get(id) ?? [];
    const exports = flows(burgDeals, EXPORT_KINDS, goods, center);
    const imports = flows(burgDeals, IMPORT_KINDS, goods, center);
    if (exports.length > 0 || imports.length > 0) out.trade = { exports, imports };
    return out;
  };
}

/** The economy tables of a JSON export (`pack`). */
export function jsonEconomy(pack: unknown): Omit<RawEconomy, 'burgs'> {
  return {
    goods: list(pack, 'goods'),
    markets: list(pack, 'markets'),
    deals: list(pack, 'deals'),
  };
}
