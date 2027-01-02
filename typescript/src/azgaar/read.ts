/**
 * Read an Azgaar's Fantasy Map Generator export into a `World`.
 *
 * Three file formats are read, as Azgaar's own loader detects them: the JSON exports (Full has
 * the cells; Minimal does not) and the `.map` save (plain text, base64 text or gzip).
 * Layouts and field meanings: docs/AZGAAR_STUDY.md, sections 1, 2 and 5.
 *
 * The file is untrusted data: the size is capped before and after gunzip, no code is run, keys
 * are read by name, and the number of burgs is capped. Reading is defensive: a missing key is
 * normal and an unknown key is ignored. A version other than the tested one is a warning, not an
 * error. A file that is not an Azgaar export is refused with a clear message.
 */

import { economyReader, jsonEconomy, type RawEconomy } from './economy';
import { buildLink, type GridSpot, type LinkBurg, type LinkCells } from './links';
import { burgSeed } from './links';
import { clean, flag, isObject, list, num, numbers, own, parseJson, str, strings } from './safe';
import {
  AzgaarFormatError,
  TESTED_AZGAAR_VERSION,
  type World,
  type WorldBiome,
  type WorldBurg,
  type WorldCulture,
  type WorldEvent,
  type WorldFormat,
  type WorldMarker,
  type WorldNotice,
  type WorldNoticeCode,
  type RouteGround,
  type WorldProvince,
  type WorldReligion,
  type WorldRoute,
  type WorldSettings,
  type WorldState,
} from './types';

/** The most bytes read, before and after gunzip. */
export const MAX_WORLD_BYTES = 64 * 1024 * 1024;
/** The most burgs read; the rest are left out with a warning. */
export const MAX_BURGS = 20_000;

/** The subtypes of an Azgaar land feature that are not the continent. */
const ISLAND_SUBTYPES = ['island', 'isle', 'lake_island'];

/** The cells of a map as the readers see them, whatever the file. */
interface RawCells extends LinkCells {
  religion(cell: number): number | undefined;
  province(cell: number): number | undefined;
  /** The cell touches water. */
  isCoast(cell: number): boolean | undefined;
  /** The cell is on an island, an isle or a lake island (not on the continent). */
  isIsland(cell: number): boolean | undefined;
  height(cell: number): number | undefined;
  /** Yearly precipitation of the grid cell under a pack cell. */
  precipitation(cell: number): number | undefined;
  /** The market of the cell (0 for none), when the file says. */
  market(cell: number): number | undefined;
  /** Facts read at a point of the map, for a file whose cells have none (a `.map`). */
  at?(x: number, y: number): CellFacts;
  /** `isIsland` by the id of a feature of the map, for a file that does not say the cell's. */
  isIslandFeature?(feature: number): boolean | undefined;
}

/** What the grid of a `.map` says about the place of a burg. */
interface CellFacts {
  height?: number;
  temperature?: number;
  precipitation?: number;
  coast?: boolean;
}

interface Raw {
  economy: Omit<RawEconomy, 'burgs'>;
  format: WorldFormat;
  version: string;
  seed: string;
  mapName: string;
  width?: number;
  height?: number;
  settings: WorldSettings;
  /** `options.map` of the file. */
  optionsMap: unknown;
  burgs: unknown[];
  states: unknown[];
  cultures: unknown[];
  religions: unknown[];
  provinces: unknown[];
  biomes: unknown[];
  rivers: unknown[];
  markers: unknown[];
  events: unknown[];
  routes: unknown[];
  /** The flat notes of a file older than Azgaar 1.152.0: `[{id: "burg5", name, legend}]`. */
  legacyNotes: unknown[];
  cells?: RawCells;
}

// ---------------------------------------------------------------------------------------------
// bytes to text

function nodeZlib(): {
  gunzipSync: (data: Uint8Array, options: { maxOutputLength: number }) => Uint8Array;
} {
  // the module name is built, so a bundler for a browser does not look for it
  const name = ['zl', 'ib'].join('');
  const load = typeof require === 'function' ? require : undefined;
  if (load === undefined) throw new AzgaarFormatError('a gzip file can only be read with Node');
  return load(name) as ReturnType<typeof nodeZlib>;
}

function decodeUtf8(bytes: Uint8Array): string {
  return new TextDecoder('utf-8').decode(bytes);
}

function toBytes(input: string | Uint8Array): Uint8Array {
  return typeof input === 'string' ? new TextEncoder().encode(input) : input;
}

/** The text of a file: gunzip if it is gzip. Azgaar's loader tries gzip last; the magic bytes say it first. */
function fileText(input: string | Uint8Array): string {
  let bytes = toBytes(input);
  if (bytes.length > MAX_WORLD_BYTES) {
    throw new AzgaarFormatError(`the file is larger than ${MAX_WORLD_BYTES / 1024 / 1024} MiB`);
  }
  if (bytes.length > 2 && bytes[0] === 0x1f && bytes[1] === 0x8b) {
    try {
      bytes = nodeZlib().gunzipSync(bytes, { maxOutputLength: MAX_WORLD_BYTES });
    } catch (error) {
      if (error instanceof AzgaarFormatError) throw error;
      throw new AzgaarFormatError(
        `the gzip file cannot be read or is larger than ${MAX_WORLD_BYTES / 1024 / 1024} MiB unpacked`
      );
    }
  }
  return decodeUtf8(bytes);
}

/** `.map` text: plain (the first 10 characters hold a `|`), or base64 of URI-encoded text. */
function mapRecords(text: string): string[] {
  let content = text.replace(/^\uFEFF/, '');
  if (!content.slice(0, 10).includes('|')) {
    try {
      content = decodeURIComponent(atob(content.trim()));
    } catch {
      throw new AzgaarFormatError('the file is not an Azgaar map (.map) or JSON export');
    }
  }
  // CRLF inside the svg record would split it (Azgaar's loader does the same repair)
  const svg = /<svg[^>]*id="map"[\s\S]*?<\/svg>/.exec(content)?.[0];
  if (svg?.includes('\r\n')) content = content.replace(svg, svg.replace(/\r\n/g, '\n'));
  return content.split('\r\n');
}

/**
 * The `<svg id="map">` record of a `.map` save: Azgaar's own drawing of the map, as text; or
 * `undefined` for a JSON export and a `.map` without one. The text is as untrusted as the rest of
 * the file: show it only as an image.
 */
export function mapSvgOf(input: string | Uint8Array): string | undefined {
  const text = fileText(input);
  if (text.trimStart().startsWith('{')) return undefined;
  const record = mapRecords(text)[5]?.trim();
  return record !== undefined && record.startsWith('<svg') ? record : undefined;
}

// ---------------------------------------------------------------------------------------------
// versions

/** `1.162.0`; the old compact `1.732` becomes `1.73.2` and `0.7b` becomes `0.7.0`. */
function parseMapVersion(version: string): string {
  const parts = version.split('.');
  const major = parts[0];
  let [, minor, patch] = [parts[0], parts[1], parts[2]];
  if (patch === undefined) {
    const compact = minor ?? '';
    minor = compact.slice(0, 2);
    patch = compact.slice(2);
  }
  const n = (text: string | undefined): number => parseInt(text ?? '', 10) || 0;
  return `${n(major)}.${n(minor)}.${n(patch)}`;
}

function isValidVersion(version: string): boolean {
  const parts = version.split('.');
  return parts.length === 3 && parts.every((part) => /^\d+$/.test(part));
}

// ---------------------------------------------------------------------------------------------
// settings

const DEFAULT_SETTINGS: WorldSettings = { populationRate: 1000, urbanization: 1, urbanDensity: 10 };

function positive(value: unknown, fallback: number): number {
  return typeof value === 'number' && Number.isFinite(value) && value > 0 ? value : fallback;
}

/** The unit of distance: `settings.distanceUnit`/`distanceScale`, or `options.map.units.distance`. */
function readDistance(top: unknown, optionsMap: unknown): WorldSettings['distance'] {
  const distance = own(own(optionsMap, 'units'), 'distance');
  const unit = str(top, 'distanceUnit') ?? str(distance, 'unit');
  const scale = num(top, 'distanceScale') ?? num(distance, 'scale');
  if (unit === undefined || unit.trim() === '' || scale === undefined || scale <= 0) {
    return undefined;
  }
  return { unit, scale };
}

/** From the top-level settings of a JSON export, or `options.map.units.population`. */
/** The calendar of the map's lore: no calendar without a whole current year. */
function readCalendar(optionsMap: unknown): WorldSettings['calendar'] {
  const calendar = own(own(optionsMap, 'lore'), 'calendar');
  const year = num(calendar, 'year');
  if (year === undefined || !Number.isSafeInteger(year)) return undefined;
  const era = str(calendar, 'era');
  const eraShort = str(calendar, 'eraShort');
  return { year, ...(era !== undefined && { era }), ...(eraShort !== undefined && { eraShort }) };
}

function readSettings(top: unknown, optionsMap: unknown): WorldSettings {
  const population = own(own(optionsMap, 'units'), 'population');
  const urbanization = own(population, 'urbanization');
  const distance = readDistance(top, optionsMap);
  const money = (str(top, 'moneyUnit') ?? str(own(own(optionsMap, 'units'), 'money'), 'unit'))
    ?.replace(/\s+/g, ' ')
    .trim();
  const calendar = readCalendar(optionsMap);
  return {
    ...(calendar !== undefined && { calendar }),
    ...(distance !== undefined && { distance }),
    ...(money !== undefined && money !== '' && { money }),
    populationRate: positive(
      num(top, 'populationRate') ?? num(population, 'scale'),
      DEFAULT_SETTINGS.populationRate
    ),
    urbanization: positive(
      num(top, 'urbanization') ?? num(urbanization, 'rate'),
      DEFAULT_SETTINGS.urbanization
    ),
    urbanDensity: positive(
      num(top, 'urbanDensity') ?? num(urbanization, 'density'),
      DEFAULT_SETTINGS.urbanDensity
    ),
  };
}

// ---------------------------------------------------------------------------------------------
// cells

/** Records by their `i`, or their position when they have none. */
function byId(items: unknown[]): Map<number, unknown> {
  const map = new Map<number, unknown>();
  items.forEach((item, index) => {
    if (!isObject(item)) return;
    map.set(num(item, 'i') ?? index, item);
  });
  return map;
}

function routeGroups(routes: unknown[]): (id: number) => string | undefined {
  const map = byId(routes);
  return (id) => str(map.get(id), 'group');
}

function featureSizes(features: unknown[]): (id: number) => number | undefined {
  const map = byId(features);
  return (id) => num(map.get(id), 'cells');
}

/** Whether a feature of the map is an island, when it says its subtype. */
function islands(features: unknown[]): (id: number) => boolean | undefined {
  const map = byId(features);
  return (id) => {
    const subtype = str(map.get(id), 'subtype');
    return subtype === undefined ? undefined : ISLAND_SUBTYPES.includes(subtype);
  };
}

/** Cells of a Full JSON export: `pack.cells` and `grid.cells` (each with its own `i`). */
function jsonCells(pack: unknown, grid: unknown): RawCells | undefined {
  const packCells = list(pack, 'cells');
  if (packCells.length === 0) return undefined;
  const cells = byId(packCells);
  const gridCells = byId(list(grid, 'cells'));
  const groupOf = routeGroups(list(pack, 'routes'));
  const features = list(pack, 'features');
  const sizeOf = featureSizes(features);
  const islandOf = islands(features);
  const read = (cell: number, key: string): number | undefined => num(cells.get(cell), key);
  return {
    hasCells: true,
    hasGeometry: true,
    river: (cell) => read(cell, 'r') ?? 0,
    biome: (cell) => read(cell, 'biome'),
    routes: (cell) => {
      const found = own(cells.get(cell), 'routes');
      return isObject(found) ? (found as Record<string, number>) : undefined;
    },
    routeGroup: groupOf,
    confluence: (cell) => read(cell, 'conf') ?? 0,
    haven: (cell) => read(cell, 'haven') ?? 0,
    point: (cell) => {
      const p = own(cells.get(cell), 'p');
      return Array.isArray(p) && typeof p[0] === 'number' && typeof p[1] === 'number'
        ? [p[0], p[1]]
        : undefined;
    },
    temperature: (cell) => {
      const g = read(cell, 'g');
      return g === undefined ? undefined : num(gridCells.get(g), 'temp');
    },
    precipitation: (cell) => {
      const g = read(cell, 'g');
      return g === undefined ? undefined : num(gridCells.get(g), 'prec');
    },
    featureCells: sizeOf,
    religion: (cell) => read(cell, 'religion'),
    province: (cell) => read(cell, 'province'),
    isCoast: (cell) => {
      const t = read(cell, 't');
      return t === undefined ? undefined : t === 1;
    },
    isIsland: (cell) => {
      const feature = read(cell, 'f');
      return feature === undefined ? undefined : islandOf(feature);
    },
    height: (cell) => read(cell, 'h'),
    market: (cell) => read(cell, 'market'),
  };
}

function numberList(text: string | undefined): number[] | undefined {
  if (text === undefined || text === '') return undefined;
  return text.split(',').map(Number);
}

/** Grid cells lower than this are water. */
const WATER_BELOW = 20;

/** The grid of a `.map`: its points, heights and temperatures, checked to fit together. */
interface MapGrid {
  spacing: number;
  cellsX: number;
  cellsY: number;
  points: unknown[];
  heights: number[];
  temps: number[];
  /** Yearly precipitation of each grid cell (record 8), when the save has it and it fits. */
  precipitation?: number[];
  /** Feature id of each grid cell (record 9), when the save has it and it fits. */
  features?: number[];
  /** Distance of each grid cell to the coast (record 10): 1 is land next to water. */
  coasts?: number[];
}

function readMapGrid(records: string[]): MapGrid | undefined {
  const general = parseJson(records[6] ?? '');
  const heights = numberList(records[7]);
  const temps = numberList(records[11]);
  const spacing = num(general, 'spacing');
  const cellsX = num(general, 'cellsX');
  const cellsY = num(general, 'cellsY');
  const points = list(general, 'points');
  if (
    heights === undefined ||
    temps === undefined ||
    spacing === undefined ||
    cellsX === undefined ||
    cellsY === undefined ||
    spacing <= 0 ||
    cellsX < 1 ||
    cellsY < 1 ||
    points.length !== cellsX * cellsY ||
    heights.length !== points.length ||
    temps.length !== points.length
  ) {
    return undefined;
  }
  const precipitation = numberList(records[8]);
  const features = numberList(records[9]);
  const coasts = numberList(records[10]);
  return {
    spacing,
    cellsX,
    cellsY,
    points,
    heights,
    temps,
    ...(precipitation?.length === points.length && { precipitation }),
    ...(features?.length === points.length && { features }),
    ...(coasts?.length === points.length && { coasts }),
  };
}

/** The water cell (height under 20) of the square ring around `(row, col)` nearest to `(x, y)`. */
function waterInRing(
  grid: MapGrid,
  x: number,
  y: number,
  row: number,
  col: number,
  ring: number,
  feature?: number
): [number, number] | undefined {
  const { cellsX, cellsY, points, heights, features } = grid;
  let best = Infinity;
  let water: [number, number] | undefined;
  for (let r = row - ring; r <= row + ring; r++) {
    for (let c = col - ring; c <= col + ring; c++) {
      if (Math.max(Math.abs(r - row), Math.abs(c - col)) !== ring) continue;
      if (r < 0 || c < 0 || r >= cellsY || c >= cellsX) continue;
      const index = r * cellsX + c;
      const h = heights[index];
      const p = points[index];
      if (h === undefined || !(h < WATER_BELOW)) continue;
      if (feature !== undefined && features?.[index] !== feature) continue;
      if (!Array.isArray(p) || typeof p[0] !== 'number' || typeof p[1] !== 'number') continue;
      const d = (p[0] - x) ** 2 + (p[1] - y) ** 2;
      if (d < best) {
        best = d;
        water = [p[0], p[1]];
      }
    }
  }
  return water;
}

/**
 * The grid cell of the land at `(x, y)`: the nearest point that is land, of the square cell there
 * and the eight around it. A `.map` does not keep the cells of the burgs (Azgaar builds them from
 * the grid on load), and a burg's cell takes its height and temperature from such a grid cell.
 */
function landCell(grid: MapGrid, x: number, y: number): number | undefined {
  const { spacing, cellsX, cellsY, points, heights } = grid;
  const col = Math.floor(Math.min(x / spacing, cellsX - 1));
  const row = Math.floor(Math.min(y / spacing, cellsY - 1));
  if (!(col >= 0 && row >= 0)) return undefined;
  let best = Infinity;
  let found: number | undefined;
  for (let r = Math.max(row - 1, 0); r <= Math.min(row + 1, cellsY - 1); r++) {
    for (let c = Math.max(col - 1, 0); c <= Math.min(col + 1, cellsX - 1); c++) {
      const index = r * cellsX + c;
      const p = points[index];
      if (!((heights[index] ?? 0) >= WATER_BELOW) || !Array.isArray(p)) continue;
      const d = (Number(p[0]) - x) ** 2 + (Number(p[1]) - y) ** 2;
      if (d < best) {
        best = d;
        found = index;
      }
    }
  }
  return found;
}

/** The height, temperature, precipitation and coast of the land at a point of a `.map`. */
function factsAt(grid: MapGrid): (x: number, y: number) => CellFacts {
  return (x, y) => {
    const cell = landCell(grid, x, y);
    if (cell === undefined) return {};
    const height = grid.heights[cell];
    const temperature = grid.temps[cell];
    const precipitation = grid.precipitation?.[cell];
    const coast = grid.coasts?.[cell];
    return {
      ...(height !== undefined && Number.isFinite(height) && { height }),
      ...(temperature !== undefined && Number.isFinite(temperature) && { temperature }),
      ...(precipitation !== undefined && Number.isFinite(precipitation) && { precipitation }),
      ...(coast !== undefined && Number.isFinite(coast) && { coast: coast === 1 }),
    };
  };
}

/**
 * The grid of a `.map` (records 6, 7 and 11): its points, heights and temperatures. Absent in
 * older saves, which keep no points.
 */
function mapGrid(
  grid: MapGrid
): (x: number, y: number, reach: number, feature?: number) => GridSpot | undefined {
  const { spacing, cellsX, cellsY, temps } = grid;
  return (x, y, reach, feature) => {
    // Azgaar's `findGridCell`
    const col = Math.floor(Math.min(x / spacing, cellsX - 1));
    const row = Math.floor(Math.min(y / spacing, cellsY - 1));
    if (!(col >= 0 && row >= 0)) return undefined;
    const spot: GridSpot = {};
    const temperature = temps[row * cellsX + col];
    if (temperature !== undefined && Number.isFinite(temperature)) spot.temperature = temperature;
    // the nearest water of the first ring (square, around the cell) that has any, up to `reach`;
    // a port names the feature of its water, so that water first, then any water
    const wanted =
      feature !== undefined && grid.features !== undefined ? [feature, undefined] : [undefined];
    for (const water of wanted) {
      for (let ring = 1; ring <= reach && spot.water === undefined; ring++) {
        spot.water = waterInRing(grid, x, y, row, col, ring, water);
      }
    }
    return spot;
  };
}

function mapCells(records: string[], routes: unknown[], features: unknown[]): RawCells | undefined {
  const biome = numberList(records[16]);
  if (biome === undefined) return undefined;
  const conf = numberList(records[18]);
  const river = numberList(records[22]);
  const religion = numberList(records[26]);
  const province = numberList(records[27]);
  const cellRoutes = parseJson(records[36] ?? '');
  const groupOf = routeGroups(routes);
  const grid = readMapGrid(records);
  const market = numberList(records[44]);
  return {
    hasCells: true,
    hasGeometry: false,
    ...(grid !== undefined && { approximate: true, gridAt: mapGrid(grid), at: factsAt(grid) }),
    river: (cell) => river?.[cell] ?? 0,
    biome: (cell) => biome[cell],
    routes: (cell) => {
      const found = own(cellRoutes, String(cell));
      return isObject(found) ? (found as Record<string, number>) : undefined;
    },
    routeGroup: groupOf,
    confluence: (cell) => conf?.[cell] ?? 0,
    haven: () => 0,
    point: () => undefined,
    temperature: () => undefined,
    precipitation: () => undefined,
    featureCells: featureSizes(features),
    religion: (cell) => religion?.[cell],
    province: (cell) => province?.[cell],
    isCoast: () => undefined,
    isIsland: () => undefined,
    height: () => undefined,
    market: (cell) => market?.[cell],
    isIslandFeature: islands(features),
  };
}

// ---------------------------------------------------------------------------------------------
// the two layouts

function rawFromJson(data: unknown): Raw {
  const info = own(data, 'info');
  const pack = own(data, 'pack');
  const version = str(info, 'version');
  if (
    !isObject(info) ||
    !isObject(pack) ||
    version === undefined ||
    !Array.isArray(own(pack, 'burgs'))
  ) {
    throw new AzgaarFormatError(
      isObject(info) && Array.isArray(own(data, 'cells'))
        ? 'this JSON export has the cells only: export the Minimal or Full JSON, which hold the burgs'
        : 'the file is not an Azgaar JSON export (no info and pack.burgs)'
    );
  }
  const settingsTop = own(data, 'settings');
  const optionsMap = own(own(settingsTop, 'options'), 'map');
  const grid = own(data, 'grid');
  const cells = jsonCells(pack, grid);
  return {
    format: cells ? 'json-full' : 'json-minimal',
    version,
    seed: String(own(info, 'seed') ?? str(optionsMap, 'seed') ?? ''),
    mapName: str(info, 'mapName') ?? str(own(optionsMap, 'lore'), 'name') ?? '',
    width: num(info, 'width'),
    height: num(info, 'height'),
    settings: readSettings(settingsTop, optionsMap),
    optionsMap,
    burgs: list(pack, 'burgs'),
    states: list(pack, 'states'),
    cultures: list(pack, 'cultures'),
    religions: list(pack, 'religions'),
    provinces: list(pack, 'provinces'),
    biomes: list(pack, 'biomes'),
    rivers: list(pack, 'rivers'),
    markers: list(pack, 'markers'),
    events: list(pack, 'events'),
    routes: list(pack, 'routes'),
    legacyNotes: list(data, 'notes'),
    economy: jsonEconomy(pack),
    cells,
  };
}

function rawFromMap(records: string[]): Raw {
  const header = (records[0] ?? '').split('|');
  const version = parseMapVersion(header[0] ?? '');
  if (header.length < 7 || !isValidVersion(version) || records.length < 38) {
    throw new AzgaarFormatError('the file is not an Azgaar map (.map) or JSON export');
  }
  const optionsMap = parseJson(records[1] ?? '');
  if (!isObject(optionsMap))
    throw new AzgaarFormatError('the map settings of the .map file are missing or broken');
  const json = (index: number): unknown[] => {
    const parsed = parseJson(records[index] ?? '');
    return Array.isArray(parsed) ? parsed : [];
  };
  const routes = json(37);
  // Azgaar 1.163 moved the biome table from record 3 into the settings
  const biomeTable = list(optionsMap, 'biomes');
  return {
    format: 'map',
    version,
    seed: header[3] ?? str(optionsMap, 'seed') ?? '',
    mapName: str(own(optionsMap, 'lore'), 'name') ?? '',
    width: Number(header[4]) || undefined,
    height: Number(header[5]) || undefined,
    settings: readSettings(undefined, optionsMap),
    optionsMap,
    burgs: json(15),
    states: json(14),
    cultures: json(13),
    religions: json(29),
    provinces: json(30),
    biomes: biomeTable.length > 0 ? biomeTable : json(3),
    rivers: json(32),
    markers: json(35),
    events: json(56),
    routes,
    legacyNotes: json(4),
    economy: { goods: list(optionsMap, 'goods'), markets: json(42), deals: json(43) },
    cells: mapCells(records, routes, json(12)),
  };
}

// ---------------------------------------------------------------------------------------------
// the world

function states(items: unknown[]): WorldState[] {
  return items
    .filter(isObject)
    .filter((s) => !flag(s, 'removed'))
    .map((s, index) => ({
      id: num(s, 'i') ?? index,
      name: str(s, 'name') ?? '',
      ...(str(s, 'fullName') !== undefined && { fullName: str(s, 'fullName') }),
      ...(str(s, 'form') !== undefined && { form: str(s, 'form') }),
      ...(str(s, 'formName') !== undefined && { formName: str(s, 'formName') }),
      ...(str(s, 'type') !== undefined && { type: str(s, 'type') }),
      ...(num(s, 'capital') !== undefined && { capital: num(s, 'capital') }),
      ...(num(s, 'culture') !== undefined && { culture: num(s, 'culture') }),
      ...(num(own(s, 'economy'), 'salesTax') !== undefined && {
        salesTax: num(own(s, 'economy'), 'salesTax'),
      }),
      ...(str(s, 'note') !== undefined && { note: str(s, 'note') }),
      neighbors: numbers(s, 'neighbors'),
      diplomacy: strings(s, 'diplomacy'),
      provinces: numbers(s, 'provinces'),
    }));
}

function provinces(items: unknown[]): WorldProvince[] {
  return items
    .filter(isObject)
    .filter((p) => !flag(p, 'removed'))
    .map((p, index) => ({
      id: num(p, 'i') ?? index,
      name: str(p, 'name') ?? '',
      ...(str(p, 'fullName') !== undefined && { fullName: str(p, 'fullName') }),
      ...(str(p, 'formName') !== undefined && { formName: str(p, 'formName') }),
      ...(num(p, 'state') !== undefined && { state: num(p, 'state') }),
      ...(num(p, 'burg') !== undefined && { burg: num(p, 'burg') }),
      ...(str(p, 'note') !== undefined && { note: str(p, 'note') }),
    }));
}

function cultures(items: unknown[]): WorldCulture[] {
  return items
    .filter(isObject)
    .filter((c) => !flag(c, 'removed'))
    .map((c, index) => ({
      id: num(c, 'i') ?? index,
      name: str(c, 'name') ?? '',
      ...(str(c, 'base') !== undefined && { base: str(c, 'base') }),
      ...(str(c, 'type') !== undefined && { type: str(c, 'type') }),
      ...(str(c, 'ancestry') !== undefined && { ancestry: str(c, 'ancestry') }),
      ...(str(c, 'note') !== undefined && { note: str(c, 'note') }),
    }));
}

function religions(items: unknown[]): WorldReligion[] {
  return items
    .filter(isObject)
    .filter((r) => !flag(r, 'removed'))
    .map((r, index) => ({
      id: num(r, 'i') ?? index,
      name: str(r, 'name') ?? '',
      ...(str(r, 'type') !== undefined && { type: str(r, 'type') }),
      ...(str(r, 'form') !== undefined && { form: str(r, 'form') }),
      ...(str(r, 'deity') !== undefined && { deity: str(r, 'deity') }),
      ...(num(r, 'culture') !== undefined && { culture: num(r, 'culture') }),
      ...(str(r, 'note') !== undefined && { note: str(r, 'note') }),
    }));
}

function biomes(items: unknown[]): WorldBiome[] {
  return items
    .filter(isObject)
    .filter((b) => !flag(b, 'removed'))
    .map((b, index) => ({
      id: num(b, 'i') ?? index,
      name: str(b, 'name') ?? '',
    }));
}

function lookup<T extends { id: number }>(items: T[]): Map<number, T> {
  return new Map(items.map((item) => [item.id, item]));
}

/** The text of the old flat notes by their id (`burg5`, `state2`, `marker7`...). */
function legacyNoteTexts(items: unknown[]): Map<string, string> {
  const out = new Map<string, string>();
  for (const item of items) {
    const id = str(item, 'id');
    const legend = str(item, 'legend');
    if (id === undefined || legend === undefined || legend === '') continue;
    out.set(id, out.has(id) ? `${out.get(id)}${legend}` : legend);
  }
  return out;
}

/** The items, each with the old flat note that names it when it has no note of its own. */
function withLegacyNotes<T extends { id: number; note?: string }>(
  items: T[],
  prefix: string,
  legacy: Map<string, string>
): T[] {
  for (const item of items) {
    const old = legacy.get(`${prefix}${item.id}`);
    if (item.note === undefined && old !== undefined) item.note = old;
  }
  return items;
}

/** The tables of the world that a burg points at, with their notes. */
function tablesOf(raw: Raw, legacy: Map<string, string>) {
  return {
    states: withLegacyNotes(states(raw.states), 'state', legacy),
    provinces: withLegacyNotes(provinces(raw.provinces), 'province', legacy),
    cultures: withLegacyNotes(cultures(raw.cultures), 'culture', legacy),
    religions: withLegacyNotes(religions(raw.religions), 'religion', legacy),
    biomes: biomes(raw.biomes),
  };
}
type Tables = ReturnType<typeof tablesOf>;

/** The markers of the map, with the old flat note of a marker that has none of its own. */
function markers(items: unknown[], legacy: Map<string, string>): WorldMarker[] {
  const out: WorldMarker[] = [];
  items.forEach((item, index) => {
    if (!isObject(item)) return;
    const cell = num(item, 'cell');
    if (cell === undefined) return;
    const id = num(item, 'i') ?? index;
    const note = str(item, 'note') ?? legacy.get(`marker${id}`);
    const [x, y] = [num(item, 'x'), num(item, 'y')];
    out.push({
      id,
      name: str(item, 'name') ?? '',
      ...(str(item, 'type') !== undefined && { type: str(item, 'type') }),
      cell,
      ...(x !== undefined && y !== undefined && { x, y }),
      ...(note !== undefined && { note }),
    });
  });
  return out;
}

/** The year of an Azgaar date (`120`, `-5`, `120-03-14`, `120-03-14T10:00`). */
function yearOf(date: string | undefined): number | undefined {
  const match = /^(-?\d{1,9})(?:-\d{1,2}(?:-\d{1,2}(?:T[\d:]+)?)?)?$/.exec(date ?? '');
  return match === null ? undefined : Number(match[1]);
}

/**
 * The events of the Chronicle that have a type and a start year. Which of them touch a burg is
 * for `history.ts` and `sheet.ts`.
 */
function events(items: unknown[]): WorldEvent[] {
  const out: WorldEvent[] = [];
  items.forEach((item, index) => {
    if (!isObject(item)) return;
    const type = str(item, 'type');
    const year = yearOf(str(item, 'start'));
    if (type === undefined || year === undefined) return;
    const end = yearOf(str(item, 'end'));
    const [cell, x, y] = [num(item, 'cell'), num(item, 'x'), num(item, 'y')];
    const [suzerain, vassal] = [num(item, 'suzerain'), num(item, 'vassal')];
    const parent = num(item, 'parent');
    const winner = str(item, 'winner');
    out.push({
      id: num(item, 'i') ?? index,
      type,
      name: str(item, 'name') ?? '',
      year,
      ...(end !== undefined && { end }),
      ...(parent !== undefined && { parent }),
      ...(cell !== undefined && { cell }),
      ...(x !== undefined && y !== undefined && { x, y }),
      attackers: numbers(item, 'attackers'),
      defenders: numbers(item, 'defenders'),
      states: numbers(item, 'states'),
      ...(suzerain !== undefined && { suzerain }),
      ...(vassal !== undefined && { vassal }),
      ...((winner === 'attackers' || winner === 'defenders') && { winner }),
      tags: strings(item, 'tags'),
    });
  });
  return out;
}

/** Azgaar's heights run from 0 to 100; from here up a road is a mountain road. */
const MOUNTAIN_HEIGHT = 70;

/** The kind of land of a cell, for the travel along a route; undefined for open land. */
function groundOf(
  cells: RawCells,
  biomes: Map<number, WorldBiome>,
  cell: number,
  x: number,
  y: number
): RouteGround | undefined {
  const height = cells.height(cell) ?? cells.at?.(x, y).height;
  if (height !== undefined && height >= MOUNTAIN_HEIGHT) return 'mountain';
  const id = cells.biome(cell);
  const biome = id === undefined ? '' : (biomes.get(id)?.name.toLowerCase() ?? '');
  if (biome.includes('wetland')) return 'swamp';
  if (biome.includes('desert')) return 'desert';
  if (biome === 'tundra' || biome === 'glacier') return 'cold';
  if (biome.includes('forest') || biome === 'taiga') return 'forest';
  return undefined;
}

/**
 * The roads, trails and sea routes, each as the cells of its points (`[x, y, cell]`), with their
 * positions and the land under them. A route with no group or fewer than two points cannot link
 * anything and is left out.
 */
function routes(items: unknown[], raw: Raw, biomes: WorldBiome[]): WorldRoute[] {
  const out: WorldRoute[] = [];
  const biomeById = lookup(biomes);
  items.forEach((item, index) => {
    if (!isObject(item)) return;
    const group = str(item, 'group');
    const cells: number[] = [];
    const points: [number, number][] = [];
    for (const point of list(item, 'points')) {
      if (!Array.isArray(point)) continue;
      const [x, y, cell] = point as unknown[];
      if (typeof cell !== 'number' || !Number.isInteger(cell) || cell < 0) continue;
      cells.push(cell);
      points.push([typeof x === 'number' ? x : NaN, typeof y === 'number' ? y : NaN]);
    }
    if (group === undefined || cells.length < 2) return;
    const ground = cells.map((cell, i) =>
      raw.cells === undefined
        ? undefined
        : groundOf(raw.cells, biomeById, cell, points[i][0], points[i][1])
    );
    out.push({
      id: num(item, 'i') ?? index,
      group,
      cells,
      points,
      ...(ground.some((g) => g !== undefined) && { ground }),
    });
  });
  return out;
}

/** What a burg group says about its preview, by group name. */
function groupPreviews(optionsMap: unknown): Map<string, string | null> {
  const groups = list(own(optionsMap, 'burgs'), 'groups');
  const out = new Map<string, string | null>();
  for (const group of groups) {
    const name = str(group, 'name');
    if (name === undefined) continue;
    const preview = own(group, 'preview');
    out.set(name, typeof preview === 'string' ? preview : null);
  }
  return out;
}

/** The tables a burg looks its state, culture, religion... up in. */
function burgLookups(raw: Raw, tables: Tables, legacy: Map<string, string>) {
  return {
    stateById: lookup(tables.states),
    provinceById: lookup(tables.provinces),
    cultureById: lookup(tables.cultures),
    religionById: lookup(tables.religions),
    biomeById: lookup(tables.biomes),
    legacy,
    economyOf: economyReader({ ...raw.economy, burgs: raw.burgs }),
    riverById: byId(raw.rivers),
    previews: groupPreviews(raw.optionsMap),
  };
}
type BurgLookups = ReturnType<typeof burgLookups>;

/** The text of a burg's MFCG field (the watabou seed), when it has one. */
function mfcgTextOf(item: unknown): string | undefined {
  const mfcg = own(item, 'MFCG');
  return typeof mfcg === 'string' && mfcg !== ''
    ? mfcg
    : typeof mfcg === 'number' && mfcg !== 0
      ? String(mfcg)
      : undefined;
}

/** What the cell of a burg says: its province, religion, biome, river, coast, island, height. */
function addCellFacts(
  burg: WorldBurg,
  cell: number,
  cells: NonNullable<Raw['cells']>,
  lookups: BurgLookups
): void {
  addCellPlace(burg, cell, cells, lookups);
  const coast = cells.isCoast(cell);
  if (coast !== undefined) burg.coast = coast;
  const haven = cells.haven(cell);
  if (haven > 0) burg.haven = haven;
  const island = cells.isIsland(cell);
  if (island !== undefined) burg.island = island;
  const height = cells.height(cell);
  if (height !== undefined) burg.height = height;
  const temperature = cells.temperature(cell);
  if (temperature !== undefined) burg.temperature = temperature;
  const precipitation = cells.precipitation(cell);
  if (precipitation !== undefined) burg.precipitation = precipitation;
}

/** The facts a `.map` gives by the burg's place and feature, where its cells give none. */
function addMapFacts(burg: WorldBurg, item: unknown, cells: RawCells): void {
  const { height, temperature, precipitation, coast } = cells.at?.(burg.x, burg.y) ?? {};
  if (height !== undefined) burg.height ??= height;
  if (temperature !== undefined) burg.temperature ??= temperature;
  if (precipitation !== undefined) burg.precipitation ??= precipitation;
  if (coast !== undefined) burg.coast ??= coast;
  const feature = num(item, 'feature');
  const island = feature === undefined ? undefined : cells.isIslandFeature?.(feature);
  if (island !== undefined) burg.island ??= island;
}

/** The province, religion, biome and river of the cell of a burg. */
function addCellPlace(
  burg: WorldBurg,
  cell: number,
  cells: NonNullable<Raw['cells']>,
  lookups: BurgLookups
): void {
  const { provinceById, religionById, biomeById, riverById } = lookups;
  const provinceId = cells.province(cell);
  if (provinceId !== undefined && provinceId > 0 && provinceById.has(provinceId)) {
    burg.province = provinceById.get(provinceId);
  }
  const religionId = cells.religion(cell);
  if (religionId !== undefined && religionById.has(religionId))
    burg.religion = religionById.get(religionId);
  const biomeId = cells.biome(cell);
  if (biomeId !== undefined && biomeById.has(biomeId)) burg.biome = biomeById.get(biomeId)?.name;
  const riverId = cells.river(cell);
  if (riverId > 0) {
    const river = riverById.get(riverId);
    burg.river = {
      id: riverId,
      ...(str(river, 'name') !== undefined && { name: str(river, 'name') }),
    };
  }
}

/** The link of a burg to its watabou city map. */
function linkOfBurg(
  item: unknown,
  burg: WorldBurg,
  mfcgText: string | undefined,
  raw: Raw,
  previews: BurgLookups['previews']
): WorldBurg['link'] {
  const { group } = burg;
  const linkBurg: LinkBurg = {
    id: burg.id,
    name: burg.name,
    cell: burg.cell,
    x: burg.x,
    y: burg.y,
    ...(group !== undefined && { group }),
    population: burg.population,
    port: burg.port,
    ...(num(item, 'port') !== undefined &&
      num(item, 'port')! > 0 && { portFeature: num(item, 'port') }),
    citadel: burg.citadel,
    walls: burg.walls,
    plaza: burg.plaza,
    temple: burg.temple,
    shanty: burg.shanty,
    ...(num(item, 'feature') !== undefined && { feature: num(item, 'feature') }),
    ...(mfcgText !== undefined && { mfcg: mfcgText }),
    ...(str(item, 'link') !== undefined && { link: str(item, 'link') }),
    preview: group !== undefined ? previews.get(group) : undefined,
    groupKnown: group !== undefined && previews.has(group),
  };
  return buildLink(linkBurg, raw.seed, raw.settings, raw.cells);
}

/** The burg as its own fields give it, before the world around it is looked up. */
function burgOf(item: Record<string, unknown>, id: number, raw: Raw, mfcgText?: string): WorldBurg {
  const { settings } = raw;
  const population = Math.max(num(item, 'population') ?? 0, 0);
  const group = str(item, 'group');
  return {
    id,
    name: str(item, 'name') ?? '',
    cell: num(item, 'cell') ?? -1,
    x: num(item, 'x') ?? 0,
    y: num(item, 'y') ?? 0,
    ...(group !== undefined && { group }),
    ...(str(item, 'type') !== undefined && { type: str(item, 'type') }),
    people: Math.round(population * settings.populationRate * settings.urbanization),
    population,
    capital: flag(item, 'capital'),
    port: flag(item, 'port'),
    citadel: flag(item, 'citadel'),
    walls: flag(item, 'walls'),
    plaza: flag(item, 'plaza'),
    shanty: flag(item, 'shanty'),
    temple: flag(item, 'temple'),
    ...(num(item, 'product') !== undefined && { product: num(item, 'product') }),
    ...(num(item, 'treasury') !== undefined && { treasury: num(item, 'treasury') }),
    seed: burgSeed(raw.seed, id, mfcgText),
    tags: strings(item, 'tags'),
    link: { kind: 'none', origin: 'none', exact: false },
  };
}

/** One burg of the export, with the world around it. */
function readBurg(item: Record<string, unknown>, id: number, raw: Raw, lookups: BurgLookups) {
  const { stateById, cultureById } = lookups;
  const mfcgText = mfcgTextOf(item);
  const burg = burgOf(item, id, raw, mfcgText);

  const stateId = num(item, 'state');
  if (stateId !== undefined && stateById.has(stateId)) burg.state = stateById.get(stateId);
  const cultureId = num(item, 'culture');
  if (cultureId !== undefined && cultureById.has(cultureId))
    burg.culture = cultureById.get(cultureId);
  if (raw.cells !== undefined && burg.cell >= 0) {
    addCellFacts(burg, burg.cell, raw.cells, lookups);
    addMapFacts(burg, item, raw.cells);
  }
  const cellMarket = burg.cell >= 0 ? raw.cells?.market(burg.cell) : undefined;
  Object.assign(burg, lookups.economyOf(item, id, cellMarket));

  const coa = own(item, 'coa');
  if (coa !== undefined) burg.coa = clean(coa);
  const note = str(item, 'note') ?? lookups.legacy.get(`burg${id}`);
  if (note !== undefined) burg.note = note;
  const meaning = own(item, 'meaning');
  if (meaning !== undefined) burg.meaning = clean(meaning);

  burg.link = linkOfBurg(item, burg, mfcgText, raw, lookups.previews);
  return burg;
}

function notice(
  code: WorldNoticeCode,
  text: string,
  params: WorldNotice['params'] = {}
): WorldNotice {
  return { code, params, text };
}

function readBurgs(raw: Raw, lookups: BurgLookups, notices: WorldNotice[]) {
  const out: WorldBurg[] = [];
  let skipped = 0;
  raw.burgs.forEach((item, index) => {
    if (!isObject(item) || flag(item, 'removed')) return;
    const id = num(item, 'i') ?? index;
    if (id === 0) return; // index 0 is a placeholder
    if (out.length >= MAX_BURGS) {
      skipped++;
      return;
    }
    out.push(readBurg(item, id, raw, lookups));
  });
  if (skipped > 0) {
    const text = `only the first ${MAX_BURGS} burgs were read; ${skipped} were left out`;
    notices.push(notice('burgsLeftOut', text, { limit: MAX_BURGS, skipped }));
  }
  return out;
}

/** Build the `World` from the two layouts. */
function buildWorld(raw: Raw): World {
  const notices: WorldNotice[] = [];
  if (raw.version !== TESTED_AZGAAR_VERSION) {
    notices.push(
      notice(
        'version',
        `the file is from Azgaar ${raw.version}; these readers were checked against ${TESTED_AZGAAR_VERSION}, so some fields may differ`,
        { version: raw.version, tested: TESTED_AZGAAR_VERSION }
      )
    );
  }
  if (raw.cells === undefined) {
    notices.push(
      raw.format === 'map'
        ? notice(
            'mapNoCells',
            'the .map file has no cell data: no religion, biome, river or province of the burgs'
          )
        : notice(
            'minimalNoCells',
            'the Minimal JSON has no cell data: no religion, biome, province, river, height or temperature of the burgs, and no exact watabou links for them; export the Full JSON'
          )
    );
  } else if (!raw.cells.hasGeometry) {
    notices.push(
      raw.cells.approximate
        ? notice(
            'approximateCells',
            "a .map does not store the cells next to the burgs: the height, temperature and coast of the burgs come from the map's grid, and the watabou link of a port or a village is approximate (the sea side and the water come from the grid too); the Full JSON has them exact"
          )
        : notice(
            'noGridPoints',
            'this .map keeps no grid points: no height, temperature or coast of the burgs, and no watabou link for a port or a village; the Full JSON has them'
          )
    );
  }
  const legacy = legacyNoteTexts(raw.legacyNotes);
  const tables = tablesOf(raw, legacy);
  const burgs = readBurgs(raw, burgLookups(raw, tables, legacy), notices);
  return {
    format: raw.format,
    version: raw.version,
    seed: raw.seed,
    mapName: raw.mapName,
    ...(raw.width !== undefined && { width: raw.width }),
    ...(raw.height !== undefined && { height: raw.height }),
    settings: raw.settings,
    burgs,
    states: tables.states,
    cultures: tables.cultures,
    religions: tables.religions,
    provinces: tables.provinces,
    biomes: tables.biomes,
    markers: markers(raw.markers, legacy),
    events: events(raw.events),
    routes: routes(raw.routes, raw, tables.biomes),
    hasCells: raw.cells !== undefined,
    hasGeometry: raw.cells?.hasGeometry === true,
    warnings: notices.map((entry) => entry.text),
    notices,
  };
}

/**
 * Read a world from the bytes or the text of an Azgaar export: a Full or Minimal JSON export, or
 * a `.map` save (plain, base64 or gzip).
 *
 * @throws AzgaarFormatError when the file is too large or is not an Azgaar export.
 */
export function readWorld(input: string | Uint8Array): World {
  const text = fileText(input);
  const first = text.trimStart()[0];
  if (first === '{') {
    const data = parseJson(text);
    if (data === undefined)
      throw new AzgaarFormatError('the file looks like JSON but cannot be parsed');
    return buildWorld(rawFromJson(data));
  }
  if (text.trim() === '') throw new AzgaarFormatError('the file is empty');
  return buildWorld(rawFromMap(mapRecords(text)));
}
