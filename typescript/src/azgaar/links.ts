/**
 * The watabou link of a burg, written as Azgaar's app writes it.
 *
 * Rebuilt from `createWatabouCityLinks`, `createWatabouVillageLinks` and
 * `createWatabouDwellingLinks` in `src/model/political/burgs-generator.ts` (Azgaar 1.162.0,
 * commit 65c74ff); see docs/AZGAAR_STUDY.md, section 6. The file does not hold links (except a
 * user's own `burg.link`), so they are made again here. A link is only given when everything
 * it needs is in the file; otherwise `url` is absent and `reason` says why.
 */

import { parseWatabouUrl, WatabouUrlError } from '../watabou/url';
import { VILLAGE_URL, villageUrl } from '../watabou/village';
import type { BurgLink, LinkKind, WorldSettings } from './types';

/** What a link needs from the cell of the burg. Absent parts are unknown, never guessed. */
export interface LinkCells {
  /** The cell arrays are there (river, biome, routes of the cell). */
  hasCells: boolean;
  /** The geometry of the cells is there (neighbouring water, point, grid temperature). */
  hasGeometry: boolean;
  river(cell: number): number;
  biome(cell: number): number | undefined;
  /** Routes at a cell: neighbour cell to route id. */
  routes(cell: number): Record<string, number> | undefined;
  routeGroup(routeId: number): string | undefined;
  confluence(cell: number): number;
  haven(cell: number): number;
  point(cell: number): [number, number] | undefined;
  /** Mean yearly temperature of the grid cell under a pack cell. */
  temperature(cell: number): number | undefined;
  /** Number of cells of a feature (an island of one cell...). */
  featureCells(feature: number): number | undefined;
  /**
   * The cells next to a burg are not stored (a `.map`), but the map's grid is: `gridAt` reads the
   * grid at a position of the map, so a link can be made, approximately. Absent when the file
   * has the cells (their own data is used) or has no grid.
   */
  approximate?: boolean;
  gridAt?(x: number, y: number, reach: number, feature?: number): GridSpot | undefined;
}

/** What the grid of the map says at a position (`LinkCells.gridAt`). */
export interface GridSpot {
  /** Mean yearly temperature of the grid cell at the position. */
  temperature?: number;
  /** Position of the grid water cell (height under 20) nearest to the position, in the first ring of cells around the burg's cell that has water, up to the reach asked. */
  water?: [number, number];
}

/** The reason an approximate link carries. */
export const APPROXIMATE_REASON =
  "approximate: a .map does not store the cells next to the burg, so the sea side and the water are taken from the map's grid; the Full JSON gives the exact link";
/** The reason of a link made for a group that has no preview. */
const NO_PREVIEW_REASON = "the burg's group has no watabou preview in Azgaar";

/** What the rules read of a burg. */
export interface LinkBurg {
  id: number;
  name: string;
  cell: number;
  /** Position of the burg on the map (used by approximate links). */
  x?: number;
  y?: number;
  /** The burg's group (`village`, `hamlet`, `town`...), as the file spells it. */
  group?: string;
  /** Azgaar's population points. */
  population: number;
  port: boolean;
  /** The feature id of the water a port trades on (`burg.port`, a number in Azgaar). */
  portFeature?: number;
  citadel: boolean;
  walls: boolean;
  plaza: boolean;
  temple: boolean;
  shanty: boolean;
  feature?: number;
  /** The burg's own seed (`burg.MFCG`), when set. */
  mfcg?: string;
  /** The user's own link (`burg.link`). */
  link?: string;
  /** The group's `preview`: watabou-city, watabou-village, watabou-dwelling or none. */
  preview: string | null | undefined;
  /** The burg's group exists in the map's settings. */
  groupKnown: boolean;
}

const CITY = 'https://watabou.github.io/city-generator/';
const VILLAGE = VILLAGE_URL;
const DWELLINGS = 'https://watabou.github.io/dwellings/';

const rn = (value: number, digits = 0): number => {
  const m = 10 ** digits;
  return Math.round(value * m) / m;
};
const minmax = (value: number, min: number, max: number): number =>
  Math.min(Math.max(value, min), max);
const normalize = (value: number, min: number, max: number): number =>
  minmax((value - min) / (max - min), 0, 1);
const each = (n: number) => (i: number) => i % n === 0;

/** The seed of a burg's watabou maps: the map seed and the burg id as four digits. */
export function burgSeed(mapSeed: string, id: number, mfcg?: string): string {
  return mfcg !== undefined && mfcg !== '' ? mfcg : mapSeed + String(id).padStart(4, '0');
}

function search(base: string, params: Record<string, string>): URL {
  const url = new URL(base);
  url.search = new URLSearchParams(params).toString();
  return url;
}

/** More than 3 connections, or more than 2 roads (`Routes.isCrossroad`). */
function isCrossroad(cells: LinkCells, cell: number): boolean {
  const connections = cells.routes(cell);
  if (connections === undefined) return false;
  if (Object.keys(connections).length > 3) return true;
  const roads = Object.values(connections).filter((id) => cells.routeGroup(id) === 'roads');
  return roads.length > 2;
}

/** `Routes.getConnectivityRate`: 0.8 plus 0.2 a road or sea route, 0.1 any other. */
function connectivityRate(cells: LinkCells, cell: number): number {
  const connections = cells.routes(cell);
  if (connections === undefined) return 0;
  const rates: Record<string, number> = { roads: 0.2, trails: 0.1, searoutes: 0.2 };
  return Object.values(connections).reduce((sum, id) => {
    const group = cells.routeGroup(id);
    if (group === undefined) return sum;
    return sum + (rates[group] || 0.1);
  }, 0.8);
}

function sizeOf(burg: LinkBurg, settings: WorldSettings): number {
  const raw = 2.13 * ((burg.population * settings.populationRate) / settings.urbanDensity) ** 0.385;
  return minmax(Math.ceil(raw), 6, 100);
}

function peopleOf(burg: LinkBurg, settings: WorldSettings): number {
  return rn(burg.population * settings.populationRate * settings.urbanization);
}

/** Whether a link can be made from the cells: their geometry, or the map's grid. */
const hasGeometry = (cells: LinkCells): boolean => cells.hasGeometry || cells.approximate === true;

/** Rings of grid cells searched for the water of a port (the 8 neighbours are ring 1); a safe cap. */
const PORT_REACH = 8;

/** The grid at the burg, for approximate links. */
function spotOf(burg: LinkBurg, cells: LinkCells): GridSpot | undefined {
  if (!cells.approximate || burg.x === undefined || burg.y === undefined) return undefined;
  // the grid is coarser than the cells of the map, so the water of a port may be some cells away;
  // `burg.port` is the feature of that water, so the grid water of that feature comes first
  return cells.gridAt?.(burg.x, burg.y, burg.port ? PORT_REACH : 1, burg.portFeature);
}

/** Water next to the burg: where it is, as `[from, to]` positions, or `null` when there is none. */
function seaside(
  burg: LinkBurg,
  cells: LinkCells,
  spot: GridSpot | undefined
): { from: [number, number]; to: [number, number] } | null | undefined {
  if (cells.approximate) {
    if (spot === undefined || burg.x === undefined || burg.y === undefined) return undefined;
    return spot.water === undefined ? null : { from: [burg.x, burg.y], to: spot.water };
  }
  const haven = cells.haven(burg.cell);
  if (!haven) return null;
  const from = cells.point(burg.cell);
  const to = cells.point(haven);
  return from === undefined || to === undefined ? undefined : { from, to };
}

/** The link with a reason it is not exact, and the older reason after it. */
function inexact(link: BurgLink, reason: string): BurgLink {
  if (link.url === undefined) return link;
  return { ...link, exact: false, reason: link.reason ? `${reason}; ${link.reason}` : reason };
}

function missing(kind: LinkKind, reason: string): BurgLink {
  return { kind, origin: 'generated', exact: false, reason };
}

/** The direction of the water from the burg, as the City Generator's `sea` parameter. */
function seaAngle({ from, to }: { from: [number, number]; to: [number, number] }): number {
  const deg = (Math.atan2(to[1] - from[1], to[0] - from[0]) * 180) / Math.PI;
  return deg <= 0 ? rn(normalize(Math.abs(deg), 0, 180), 2) : rn(2 - normalize(deg, 0, 180), 2);
}

const NO_CELLS_REASON = 'the file has no cell data (river, biome and routes of the cell)';

/** Why a city link cannot be made from these cells, or `undefined` when it can. */
function cityLacking(burg: LinkBurg, cells: LinkCells): string | undefined {
  if (!cells.hasCells) return NO_CELLS_REASON;
  if (cells.biome(burg.cell) === undefined) return 'the burg has no cell in the file';
  if (burg.port && !hasGeometry(cells)) {
    return 'a port needs the neighbouring water of its cell (coast and sea), which this file does not store; use the Full JSON';
  }
  return undefined;
}

function cityLink(
  burg: LinkBurg,
  mapSeed: string,
  settings: WorldSettings,
  cells: LinkCells | undefined
): BurgLink {
  if (cells === undefined) return missing('city', NO_CELLS_REASON);
  const lacking = cityLacking(burg, cells);
  if (lacking !== undefined) return missing('city', lacking);
  const biome = cells.biome(burg.cell) as number;
  const spot = spotOf(burg, cells);

  const river = Number(Boolean(cells.river(burg.cell)));
  const water = burg.port ? seaside(burg, cells, spot) : null;
  if (water === undefined) {
    return missing('city', 'the water next to the burg has no position in the file');
  }
  const coast = Number(water !== null);
  const sea = water === null ? null : seaAngle(water);
  const arable = cells.river(burg.cell) ? [1, 2, 3, 4, 5, 6, 7, 8] : [5, 6, 7, 8];
  const citadel = Number(burg.citadel);
  const plaza = Number(burg.plaza);

  const url = search(CITY, {
    name: burg.name || '',
    population: peopleOf(burg, settings).toString(),
    size: sizeOf(burg, settings).toString(),
    seed: burgSeed(mapSeed, burg.id, burg.mfcg),
    river: river.toString(),
    coast: coast.toString(),
    farms: Number(arable.includes(biome)).toString(),
    citadel: citadel.toString(),
    urban_castle: Number(citadel && each(2)(burg.id)).toString(),
    hub: Number(isCrossroad(cells, burg.cell)).toString(),
    plaza: plaza.toString(),
    greens: plaza ? '1' : '0',
    temple: Number(burg.temple).toString(),
    walls: Number(burg.walls).toString(),
    shantytown: Number(burg.shanty).toString(),
    style: 'natural',
  });
  if (sea) url.searchParams.append('sea', sea.toString());
  if (cells.approximate && burg.port) {
    return {
      kind: 'city',
      url: url.toString(),
      origin: 'generated',
      exact: false,
      reason: APPROXIMATE_REASON,
    };
  }
  return { kind: 'city', url: url.toString(), origin: 'generated', exact: true };
}

/** What the tags of a village read of its cell. */
interface VillageFacts {
  biome: number;
  temp: number;
  pop: number;
  river: number;
  /** There is water next to the burg. */
  haven: boolean;
}

/** The tag of the place of the village: the first that fits (estuary, island, coast...). */
function placeTag(burg: LinkBurg, cells: LinkCells, f: VillageFacts): string[] {
  const cell = burg.cell;
  if (f.river && f.haven) return ['estuary'];
  if (f.haven && burg.feature !== undefined && cells.featureCells(burg.feature) === 1) {
    return ['island', 'district'];
  }
  if (burg.port && f.haven) return ['coast'];
  if (cells.confluence(cell)) return ['confluence'];
  if (f.river) return ['river'];
  if (f.pop < 200 && each(4)(cell)) return ['pond'];
  return [];
}

/** The tags of the land of the village: fields and orchards. */
function landTags(cell: number, f: VillageFacts): string[] {
  const tags: string[] = [];
  const arable = f.river ? [1, 2, 3, 4, 5, 6, 7, 8] : [5, 6, 7, 8];
  if (!arable.includes(f.biome)) tags.push('uncultivated');
  else if (each(6)(cell)) tags.push('farmland');
  if (f.temp <= 0 || f.temp > 28 || (f.temp > 25 && each(3)(cell))) tags.push('no orchards');
  return tags;
}

/** The tags of a village (`createWatabouVillageLinks`), in the order Azgaar writes them. */
function villageTags(burg: LinkBurg, cells: LinkCells, f: VillageFacts): string[] {
  const rate = connectivityRate(cells, burg.cell);
  const tags = placeTag(burg, cells, f);
  tags.push(rate > 1 ? 'highway' : rate === 1 ? 'dead end' : 'isolated');
  tags.push(...landTags(burg.cell, f));
  if (!burg.plaza) tags.push('no square');
  if (burg.walls) tags.push('palisade');
  if (f.pop < 100) tags.push('sparse');
  else if (f.pop > 300) tags.push('dense');
  return tags;
}

/** The width of the map of a village: from 400 up to 1600 as its people grow. */
const WIDTHS: [number, number][] = [
  [1500, 1600],
  [1000, 1400],
  [500, 1000],
  [200, 800],
  [100, 600],
];

const villageWidth = (pop: number): number => WIDTHS.find(([over]) => pop > over)?.[1] ?? 400;

// Azgaar writes 'snow', a preset the Village Generator does not have: its cold preset is 'cold'
function villageStyle(biome: number, temp: number): string {
  if ([1, 2].includes(biome)) return 'sand';
  return temp <= 5 || [9, 10, 11].includes(biome) ? 'cold' : 'default';
}

function villageLink(
  burg: LinkBurg,
  mapSeed: string,
  settings: WorldSettings,
  cells: LinkCells | undefined
): BurgLink {
  if (cells === undefined || !hasGeometry(cells)) {
    return missing(
      'village',
      'a village link needs the neighbouring water and the temperature of its cell, which this file does not have; use the Full JSON'
    );
  }
  const cell = burg.cell;
  const biome = cells.biome(cell);
  const spot = spotOf(burg, cells);
  const temp = cells.approximate ? spot?.temperature : cells.temperature(cell);
  if (biome === undefined || temp === undefined) {
    return missing('village', 'the burg has no cell in the file');
  }
  const pop = peopleOf(burg, settings);
  const river = cells.river(cell);
  const water = seaside(burg, cells, spot);
  if (water === undefined) {
    return missing('village', 'the water next to the burg has no position in the file');
  }
  const tags = villageTags(burg, cells, { biome, temp, pop, river, haven: water !== null });
  const width = villageWidth(pop);
  const style = villageStyle(biome, temp);

  const url = villageUrl({
    pop,
    name: burg.name || '',
    seed: burgSeed(mapSeed, burg.id),
    width,
    height: rn(width / 2.05),
    style,
    tags,
  });
  if (cells.approximate) {
    return { kind: 'village', url, origin: 'generated', exact: false, reason: APPROXIMATE_REASON };
  }
  return { kind: 'village', url, origin: 'generated', exact: true };
}

function dwellingLink(burg: LinkBurg, mapSeed: string, settings: WorldSettings): BurgLink {
  const pop = peopleOf(burg, settings);
  const tags =
    pop > 200
      ? ['large', 'tall']
      : pop > 100
        ? ['large']
        : pop > 50
          ? ['tall']
          : pop > 20
            ? ['low']
            : ['small'];
  const url = search(DWELLINGS, {
    pop: pop.toString(),
    name: '',
    seed: mapSeed + String(burg.id).padStart(4, '0'),
    tags: tags.join(','),
  });
  return { kind: 'dwelling', url: url.toString(), origin: 'generated', exact: true };
}

/** The kind of a link the user set: city (we can read it), village, dwellings or another. */
function userKind(text: string): LinkKind {
  try {
    parseWatabouUrl(text);
    return 'city';
  } catch (error) {
    if (!(error instanceof WatabouUrlError)) throw error;
  }
  if (text.startsWith(VILLAGE)) return 'village';
  if (text.startsWith(DWELLINGS)) return 'dwelling';
  return 'custom';
}

/** Most people a burg can have and still get a village map when its group does not settle it. */
export const VILLAGE_MAX_PEOPLE = 1000;

const normalGroup = (group: string | undefined): string =>
  (group ?? '').toLowerCase().replace(/[\s_-]+/g, '');
const VILLAGE_GROUPS = new Set(['village', 'hamlet']);
const CITY_GROUPS = new Set(['capital', 'city', 'town']);

/**
 * Whether a burg gets a village map (docs/VILLAGE_MAPS_STUDY.md, section 5).
 *
 * The group speaks first: `village` and `hamlet` always do, `capital`, `city` and `town` never.
 * For any other group (one the user made) the group's own preview speaks: a village preview does,
 * a city preview does when the burg has at most `VILLAGE_MAX_PEOPLE` people (the line between a
 * village and a villa of `type_for_population`, in the lore). A group with no preview (a fort, a
 * monastery, a trading post) is decided the same way, by its people: Azgaar gives it no map, so
 * the link is ours and never exact. Only a dwelling preview keeps its own generator.
 */
export function wantsVillageMap(burg: LinkBurg, settings: WorldSettings): boolean {
  const group = normalGroup(burg.group);
  if (VILLAGE_GROUPS.has(group)) return true;
  if (CITY_GROUPS.has(group)) return false;
  if (burg.preview === 'watabou-village') return true;
  if (burg.preview === 'watabou-dwelling') return false;
  return peopleOf(burg, settings) <= VILLAGE_MAX_PEOPLE;
}

/** Whether the group has no preview that settles the map. */
const hasNoPreview = (burg: LinkBurg): boolean =>
  burg.preview !== 'watabou-city' &&
  burg.preview !== 'watabou-village' &&
  burg.preview !== 'watabou-dwelling';

/** The link of a burg: the user's own, or the one Azgaar's app writes for its group. */
export function buildLink(
  burg: LinkBurg,
  mapSeed: string,
  settings: WorldSettings,
  cells: LinkCells | undefined
): BurgLink {
  const own = burg.link?.trim();
  if (own !== undefined && /^https?:\/\//i.test(own)) {
    return { kind: userKind(own), url: own, origin: 'burg.link', exact: true };
  }
  if (!burg.groupKnown) {
    return {
      kind: 'none',
      origin: 'none',
      exact: false,
      reason: "the burg's group is not in the map settings",
    };
  }
  if (wantsVillageMap(burg, settings)) {
    const link = villageLink(burg, mapSeed, settings, cells);
    if (burg.preview === 'watabou-village' || link.url === undefined) return link;
    if (hasNoPreview(burg) && !VILLAGE_GROUPS.has(normalGroup(burg.group))) {
      return inexact(link, `${NO_PREVIEW_REASON}: a village map by its population`);
    }
    return inexact(link, 'a village map by the rule of small burgs');
  }
  if (hasNoPreview(burg) && !CITY_GROUPS.has(normalGroup(burg.group))) {
    return inexact(
      cityLink(burg, mapSeed, settings, cells),
      `${NO_PREVIEW_REASON}: a city map by its population`
    );
  }
  switch (burg.preview) {
    case 'watabou-city':
      return cityLink(burg, mapSeed, settings, cells);
    case 'watabou-village':
      return villageLink(burg, mapSeed, settings, cells);
    case 'watabou-dwelling':
      return dwellingLink(burg, mapSeed, settings);
    default:
      return inexact(cityLink(burg, mapSeed, settings, cells), NO_PREVIEW_REASON);
  }
}
