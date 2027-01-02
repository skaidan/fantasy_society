/**
 * The world of an Azgaar's Fantasy Map Generator export, as plain data.
 *
 * Read from the JSON exports (Full, Minimal) or the `.map` save by `readWorld`. Everything that
 * comes from a cell of the map is optional: the Minimal JSON has no cells, and a `.map` stores
 * only some of them. Nothing is invented: a value that the file does not give is absent.
 * See docs/AZGAAR_STUDY.md.
 */

/** The only version of Azgaar's app these readers were checked against. */
export const TESTED_AZGAAR_VERSION = '1.163.2';

/** Where the data was read from. */
export type WorldFormat = 'json-full' | 'json-minimal' | 'map';

export interface WorldSettings {
  /** People per population point (`populationRate`, 1000 by default). */
  populationRate: number;
  /** People factor (`urbanization`, 1 by default). */
  urbanization: number;
  /** Used for the `size` of a watabou link (`urbanDensity`, 10 by default). */
  urbanDensity: number;
  /**
   * The unit of distance of the map (`distanceUnit`, `distanceScale`): one map pixel is `scale`
   * `unit`s. Absent when the file does not say; no distance is then given.
   */
  distance?: { unit: string; scale: number };
  /**
   * The name of the map's money (`moneyUnit`, `uncia` by default in the app): one unit is a gold
   * coin of a troy ounce. Absent when the file does not say (the app only writes it from a later
   * version than the one the fixtures were made with).
   */
  money?: string;
  /** The current year and the era of the map, when the file says. */
  calendar?: WorldCalendar;
}

/** A road, a trail or a sea route, as the cells it passes through (`pack.routes`). */
export interface WorldRoute {
  id: number;
  /** `roads`, `trails`, `searoutes`, or a group the user made. */
  group: string;
  /** The cell of each point of the route, in order. */
  cells: number[];
  /** The map position of each point, when the file has it (travel distances need it). */
  points?: [number, number][];
  /** The kind of land of the cell of each point, when the file says and it is not open land. */
  ground?: (RouteGround | undefined)[];
}

/** The land a route crosses, where it changes the pace or the look of the road. */
export type RouteGround = 'forest' | 'mountain' | 'swamp' | 'desert' | 'cold';

export interface WorldState {
  id: number;
  name: string;
  fullName?: string;
  /** The type of government: Monarchy, Republic, Union, Theocracy, Anarchy. */
  form?: string;
  /** The title: Kingdom, Duchy, Empire... */
  formName?: string;
  type?: string;
  capital?: number;
  culture?: number;
  neighbors: number[];
  /** Relation of this state to each other state, by state id ("x" for itself). */
  diplomacy: string[];
  provinces: number[];
  /** The sales tax the state levies (`economy.salesTax`, 0-1), when the file has the economy. */
  salesTax?: number;
  /** The user's note: HTML, raw and untouched. Nothing here renders it. */
  note?: string;
}

export interface WorldProvince {
  id: number;
  name: string;
  fullName?: string;
  /** The title of the province: County, Duchy, March... */
  formName?: string;
  state?: number;
  /** The burg that is the seat of the province. */
  burg?: number;
  /** The user's note: HTML, raw and untouched. Nothing here renders it. */
  note?: string;
}

export interface WorldCulture {
  id: number;
  name: string;
  /** The id of its name base, such as `serpents` or `english`. */
  base?: string;
  type?: string;
  ancestry?: string;
  /** The user's note: HTML, raw and untouched. Nothing here renders it. */
  note?: string;
}

export interface WorldReligion {
  id: number;
  name: string;
  type?: string;
  form?: string;
  deity?: string;
  culture?: number;
  /** The user's note: HTML, raw and untouched. Nothing here renders it. */
  note?: string;
}

/** A marker of the map (a point of interest with a name and a generated or written note). */
export interface WorldMarker {
  id: number;
  name: string;
  /** The kind: `inns`, `guild-halls`, `ruins`... */
  type?: string;
  /** The cell the marker stands on. */
  cell: number;
  /** Its point on the map. */
  x?: number;
  y?: number;
  /** HTML, raw and untouched. */
  note?: string;
}

/** An event of the Chronicle (`pack.events`): a war, a battle, an alliance, a vassalage... */
export interface WorldEvent {
  id: number;
  /** `war`, `battle`, `alliance`, `vassalage` or `custom`. */
  type: string;
  name: string;
  /** The year of its start. */
  year: number;
  /** The year of its end; absent while it goes on (and for what happens at one time). */
  end?: number;
  /** The event this one is part of, as a battle of its war. */
  parent?: number;
  /** The place of a battle: its cell and its point on the map. */
  cell?: number;
  x?: number;
  y?: number;
  /** The state ids of a war or a battle, the leader of each side first. */
  attackers: number[];
  defenders: number[];
  /** The state ids of an alliance or a custom event. */
  states: number[];
  /** The two states of a vassalage. */
  suzerain?: number;
  vassal?: number;
  /** The side that won a battle, when it says one. */
  winner?: 'attackers' | 'defenders';
  /** The tags: a custom event of the app has one (`independence`, `cession`, `capital`...). */
  tags: string[];
}

/** The calendar of the map (`options.map.lore.calendar`): its current year and its era. */
export interface WorldCalendar {
  year: number;
  era?: string;
  eraShort?: string;
}

export interface WorldBiome {
  id: number;
  name: string;
}

/** What kind of watabou map the burg's link opens. */
export type LinkKind = 'city' | 'village' | 'dwelling' | 'custom' | 'none';

export interface BurgLink {
  kind: LinkKind;
  /**
   * The link, when it can be given. Only `city` links are accepted by `parseWatabouUrl`; the
   * others are text. Absent when the file lacks what the link needs (see `reason`).
   */
  url?: string;
  /** `generated` by the rules of Azgaar's app, or the user's own `burg.link`. */
  origin: 'generated' | 'burg.link' | 'none';
  /** True when `url` is what Azgaar's app would write for this burg. */
  exact: boolean;
  /** Why there is no kind, no `url` or the link is not exact. */
  reason?: string;
}

/** A good a burg produced in the last economy run (`burg.production`). */
export interface WorldGood {
  name: string;
  tags: string[];
  /** Units made in the last run. */
  amount: number;
}

/** The market a burg belongs to. */
export interface WorldMarket {
  /** The burg the market is centred on. */
  center: { id: number; name: string };
  isCenter: boolean;
  /** Goods priced above their catalogue value there, the dearest first. */
  dear: string[];
  /** Goods priced below their catalogue value there, the cheapest first. */
  cheap: string[];
}

/** What a burg sold to, or bought from, one market in the last economy run. */
export interface WorldTradeFlow {
  good: string;
  /** The market, by the burg it is centred on. */
  market: { id: number; name: string };
  /** Units of the good. */
  amount: number;
}

export interface WorldTrade {
  exports: WorldTradeFlow[];
  imports: WorldTradeFlow[];
}

export interface WorldBurg {
  id: number;
  name: string;
  cell: number;
  x: number;
  y: number;
  /** The burg group: capital, city, town, village, fort... (the user can add more). */
  group?: string;
  /** The culture type of the burg: Generic, Naval, Nomadic... */
  type?: string;
  /** `population * populationRate * urbanization`, rounded. */
  people: number;
  /** The population in Azgaar's own points. */
  population: number;
  capital: boolean;
  /** The burg is a port. */
  port: boolean;
  citadel: boolean;
  walls: boolean;
  /** The burg is a market centre. */
  plaza: boolean;
  shanty: boolean;
  temple: boolean;
  /** Gross product of the burg's last economy run (`product`), when the file has the economy. */
  product?: number;
  /** Cash of the burg (`treasury`), when the file has the economy. */
  treasury?: number;
  /** What the burg produces, the largest first, when the file has the economy. */
  goods?: WorldGood[];
  /** The market it belongs to, when the file has markets. */
  market?: WorldMarket;
  /** What it trades with markets, when the file has the deals. */
  trade?: WorldTrade;
  /** The seed of its watabou maps: the map seed and the burg id as 4 digits. */
  seed: string;
  state?: WorldState;
  province?: WorldProvince;
  culture?: WorldCulture;
  /** The religion of the burg's cell. */
  religion?: WorldReligion;
  biome?: string;
  /** The river of the burg's cell. */
  river?: { id: number; name?: string };
  /** The burg's cell touches water. */
  coast?: boolean;
  /** The water cell a port was shifted towards (only the Full JSON has it): a sea route starts there. */
  haven?: number;
  /** The burg is on an island (not the continent); only when the file has the map's features. */
  island?: boolean;
  /** Height of the cell, 0-100 (land from 20). */
  height?: number;
  /** Mean yearly temperature in degrees Celsius. */
  temperature?: number;
  /** Yearly precipitation as Azgaar keeps it (hundreds of millimetres). */
  precipitation?: number;
  /** The coat of arms, as it is in the file. */
  coa?: unknown;
  /** The user's note: HTML, raw and untouched. Nothing here renders it. */
  note?: string;
  /** What the name says (`{pattern, tokens, origin}`), as it is in the file. */
  meaning?: unknown;
  tags: string[];
  link: BurgLink;
}

/** What a warning about a file is about, for a caller that says it in its own words. */
export type WorldNoticeCode =
  | 'version'
  | 'mapNoCells'
  | 'minimalNoCells'
  | 'approximateCells'
  | 'noGridPoints'
  | 'burgsLeftOut';

/** A warning as data: its code, its values and the English text (the one in `warnings`). */
export interface WorldNotice {
  code: WorldNoticeCode;
  /** `version`: `version`, `tested`; `burgsLeftOut`: `limit`, `skipped`; the others have none. */
  params: Record<string, string | number>;
  text: string;
}

export interface World {
  format: WorldFormat;
  /** The version of Azgaar's app that wrote the file. */
  version: string;
  seed: string;
  mapName: string;
  width?: number;
  height?: number;
  settings: WorldSettings;
  burgs: WorldBurg[];
  states: WorldState[];
  cultures: WorldCulture[];
  religions: WorldReligion[];
  provinces: WorldProvince[];
  biomes: WorldBiome[];
  /** The markers of the map (Full and Minimal JSON and `.map` all carry them). */
  markers: WorldMarker[];
  /** The events of the Chronicle that have a type and a start year. */
  events: WorldEvent[];
  /** The roads, trails and sea routes (every format has them). */
  routes: WorldRoute[];
  /** The file has the cell data (religion, biome, river of each burg's cell). */
  hasCells: boolean;
  /** The file has the geometry of the cells (height, temperature, coast, exact links). */
  hasGeometry: boolean;
  /** Things to know about the file: another version, no cell data, burgs left out. */
  warnings: string[];
  /** The same warnings as data, one for each, in the same order. */
  notices: WorldNotice[];
}

/** An error for a file that cannot be read as an Azgaar export. */
export class AzgaarFormatError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'AzgaarFormatError';
  }
}
