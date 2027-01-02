/**
 * City profile: the JSON contract between the TypeScript and Python packages.
 *
 * The schema is `data/city_profiles/city-profile.schema.json`. A profile
 * summarises a watabou city (features, building counts, districts) plus the
 * values the caller supplies (name, population, seed).
 */

import { City } from '../models/City';
import { CityJsonParser } from '../parsers/CityJsonParser';
import type { CityExport } from '../types/city.types';
import type { BuildingType, DistrictType } from '../types/city-config.types';
import { errorMessage } from '../utils/errors';
import { PUBLIC_BUILDING_TYPES, planContext, recipeOf } from '../plans/sidecar';
import { parseWatabouUrl } from '../watabou/url';
import { BuildingClassifier } from './BuildingClassifier';
import { CityAnalyzer } from './CityAnalyzer';
import { districtEvidence } from './districtEvidence';
import { wealthScores } from './districtWealth';
import { PopulationDistributor } from './PopulationDistributor';
import { generateStatistics } from './population/statistics';
import {
  deriveDistrictCharacter,
  type BuildingCounts,
  type DistrictCharacter,
} from './districtCharacter';

export const CITY_PROFILE_VERSION = 1;

/** Every building type, in the order they appear in a profile. */
export const BUILDING_TYPES: readonly BuildingType[] = [
  'noble_estate',
  'merchant_house',
  'craftsman_workshop',
  'common_house',
  'tenement',
  'temple',
  'tavern',
  'inn',
  'market',
  'guardhouse',
  'administrative',
  'warehouse',
  'mill',
  'forge',
  'other',
];

/**
 * A public building of a district (a type of `PUBLIC_BUILDING_TYPES`): its index in the map's
 * `buildings` list, its type and the URL of its plan, built by the code of `fantasy-city plans`
 * so the two agree (null when the type has no plan tool).
 */
export interface CityProfilePublicBuilding {
  index: number;
  type: BuildingType;
  plan: string | null;
}

export interface CityProfileDistrict {
  id: string;
  name: string;
  type: DistrictType;
  wealth: DistrictCharacter['wealth'];
  population: number;
  /**
   * Count per building type inside the district; only types present, so the object is left out
   * of a district with no buildings. The sum over the districts can be lower than the top-level
   * count: buildings outside every district are only counted there.
   */
  buildings?: Partial<Record<BuildingType, number>>;
  /**
   * The public buildings of the district, by index; left out when it has none. The lore picks the
   * building of a notable place from here (docs/BUILDING_PLANS_STUDY.md, section 6.3).
   */
  publicBuildings?: CityProfilePublicBuilding[];
}

/** Where a profile's map came from, when it came from a watabou URL. */
export interface ProfileSource {
  /** The watabou city-generator URL, without `export`. */
  url: string;
  /** The generator that wrote the map (`mfcg`). */
  generator: string;
  /** The generator version: the same URL gives the same map for the same version. */
  version: string;
}

/** What the neighbouring state is to the burg's state in Azgaar's diplomacy. */
export type WorldRelation =
  | 'Ally'
  | 'Friendly'
  | 'Neutral'
  | 'Suspicion'
  | 'Enemy'
  | 'Unknown'
  | 'Rival'
  | 'Vassal'
  | 'Suzerain';

/** A line of a division or an ordinary of a coat of arms: `wavy`, `engrailed`... */
export interface CityProfileArmsPart {
  /** Azgaar's name of the division or ordinary: `perFess`, `bend`, `chief`... */
  kind: string;
  /** A tincture (`azure`) or a pattern of two (`chequy-or-purpure`), as Azgaar writes it. */
  tincture: string;
  line?: string;
}

/**
 * The coat of arms of a burg as data that can be put into words (a blazon). Only plain terms of
 * Azgaar's heraldry are carried; the words for them are the Python side's.
 */
export interface CityProfileArms {
  /** The field: a tincture or a pattern, as Azgaar writes it (`t1`). */
  field: string;
  division?: CityProfileArmsPart;
  /** At most 3. */
  ordinaries?: CityProfileArmsPart[];
  /** At most 6: a charge (`drakkar`), its tincture and how many there are (1 to 16). */
  charges?: { charge: string; tincture: string; count: number }[];
}

/** A compass point, as the profile tells where a nearby burg lies. */
export type CompassPoint = 'N' | 'NE' | 'E' | 'SE' | 'S' | 'SW' | 'W' | 'NW';

/** A burg near this one: where it lies and, when a route really joins them, which kind. */
export interface CityProfileNearby {
  /** The burg's id in its world (ids are only unique inside one world). */
  id: number;
  name: string;
  /** The burg group: capital, city, town, village... */
  group?: string;
  /** The name of its state (left out in neutral lands). */
  state?: string;
  /** Where it lies seen from this burg; the map's y grows down, which is south. */
  direction: CompassPoint;
  /** The straight-line distance in `unit`; only when the export gives the unit of the map. */
  distance?: number;
  /** The distance unit of the map (`km`, `mi`, `leagues`...); present exactly when `distance` is. */
  unit?: string;
  /** A road, a trail or a sea route joins the two burgs directly; absent when none does. */
  by?: 'road' | 'trail' | 'sea';
}

/** A marker of the map, or a battle of the Chronicle, within a day's travel of the burg. */
export interface CityProfileAround {
  /** The marker's type (`ruins`, `volcanoes`...), or `battle` for a battle of the Chronicle. */
  type: string;
  name: string;
  /** The first sentence of the marker's note, as text (never translated). */
  note?: string;
  /** The year of a battle of the Chronicle, and its war when the file links them. */
  year?: number;
  war?: string;
  direction: CompassPoint;
  /** The straight-line distance in `unit`, at most a day's travel. */
  distance: number;
  unit: string;
  /** A road, a trail or a sea route passes through the place; absent when none does. */
  by?: 'road' | 'trail' | 'sea';
}

/** Which part of the world a note of the sheet is about. */
export type SheetNoteAbout = 'burg' | 'province' | 'state' | 'culture' | 'religion';

/**
 * The burg's own sheet in the world block: what the world's author wrote or the name says. Every
 * field is left out when the export has nothing. Notes are text that a person wrote: plain text
 * (the HTML is read as text, see `htmlToText`), possibly secret, never translated.
 */
export interface CityProfileSheet {
  arms?: CityProfileArms;
  /** The words of the name's meaning, only when every word is a plain word. */
  meaning?: { pattern: 'modifier-generic' | 'compound' | 'feature'; tokens: string[] };
  /** At most 5: the burg's, its province's, state's, culture's and religion's notes. */
  notes?: { about: SheetNoteAbout; text: string }[];
  /** At most 3: the named markers on the burg's own cell. */
  markers?: { name: string; type?: string; note?: string }[];
  /** At most 5: battles of the Chronicle fought on the burg's own cell. */
  events?: { year: number; name: string }[];
}

/** What the burg sold to (`to`) or bought from (`from`) a market, named by its centre burg. */
export type CityProfileFlow<K extends 'to' | 'from'> = { good: string; amount: number } & Record<
  K,
  { id: number; name: string }
>;

/** What the burg's state is in an event: a side of a war, an end of a vassalage... */
export type HistoryRole =
  'attacker' | 'defender' | 'suzerain' | 'vassal' | 'ally' | 'first' | 'other';

/** An event of the Chronicle that touches the burg. */
export interface CityProfileEvent {
  /** `war`, `battle`, `alliance`, `vassalage` or `custom`. */
  type: string;
  name: string;
  year: number;
  /** The year it ended; a war, alliance or vassalage with none is still going on. */
  end?: number;
  /**
   * The part of the burg's state; absent when only the place is touched (a battle near the
   * burg). `first` and `other` tell its place in the states of a `custom` event.
   */
  role?: HistoryRole;
  /** The other states: the other side of a war or battle, the other end of a vassalage. */
  states?: string[];
  /** The states on the burg's state's side. */
  allies?: string[];
  /** The tags, as `independence`, `cession`, `capital` or `annexation`. */
  tags?: string[];
}

/** An event of a state's chronicle: how it ended for the state and the burgs it happened by. */
export interface CityProfileChronicleEvent extends CityProfileEvent {
  result?: 'won' | 'lost';
  /** At most 3 ids of burgs of the state. */
  near?: number[];
}

/** The history of a state (`world.chronicle`). */
export interface CityProfileChronicle {
  /** The year of the independence that made the state, when the Chronicle has it. */
  founded?: number;
  /** At most 200 events that name the state, by year. */
  events: CityProfileChronicleEvent[];
}

/** A stretch of a journey of one kind of route over one kind of land, in the map's unit. */
export interface CityProfileTravelLeg {
  by: 'road' | 'trail' | 'sea';
  /** Absent for open land and at sea. */
  ground?: 'forest' | 'mountain' | 'swamp' | 'desert' | 'cold';
  distance: number;
}

/** A burg reached along the routes of the map, by the shortest way. */
export interface CityProfileTravel {
  id: number;
  name: string;
  /** Along the routes, in the map's unit: the sum of the legs. */
  distance: number;
  unit: string;
  legs: CityProfileTravelLeg[];
  /** The way ends in, or passes a burg of, another state. */
  border: boolean;
  /** The state of the destination. */
  state?: string;
  /** The destination is the capital of its state. */
  capital?: boolean;
  /** An inn of the map on the way. */
  inn?: string;
}

/**
 * The world around a burg, from an Azgaar export (`fantasy-city world`). A field the export does
 * not carry is left out. Every text is the user's own: at most 120 characters, no control
 * characters (`worldProfiles` cleans them). See `docs/AZGAAR_MAPPINGS.md`.
 */
export interface CityProfileWorld {
  generator: 'azgaar';
  /** The Azgaar version that wrote the export. */
  version: string;
  /** The burg's id in its world: what the `nearby` entries of other burgs point at. */
  id?: number;
  /** The burg group: capital, city, town, village, hamlet, fort... */
  group?: string;
  state?: { name: string; fullName?: string; form?: string; formName?: string };
  /** `formName`: County, Duchy...; `seat`: the id of the burg that heads the province. */
  province?: { name: string; fullName?: string; formName?: string; seat?: number };
  culture?: { name: string; type?: string };
  religion?: { name: string; type?: string; form?: string; deity?: string };
  biome?: string;
  /** Azgaar's height of the cell, 0-100 (land from 20). */
  height?: number;
  port: boolean;
  /** Only when the export has the geometry of the cells. */
  coast?: boolean;
  /** Only when the export has the cells. */
  river?: boolean;
  /** Only when the export has the features of the map. */
  island?: boolean;
  capitalOfState: boolean;
  /** The name of the map's money: one unit is a gold coin of a troy ounce. */
  currency?: string;
  /** The people of the burg (population points times the map's rate). */
  people?: number;
  /** The buildings the burg has: walls, a citadel, a market centre, a temple, a shanty town. */
  features?: ('walls' | 'citadel' | 'plaza' | 'temple' | 'shanty')[];
  /** Mean yearly temperature of the burg's cell in degrees Celsius, rounded. */
  temperature?: number;
  /** Yearly precipitation of the burg's cell as Azgaar keeps it (hundreds of millimetres). */
  precipitation?: number;
  /** The economy fields of Azgaar 1.163 and later, when the file has them. */
  economy?: { product?: number; treasury?: number; salesTax?: number };
  /** At most 8: what the burg produces, the largest first. */
  goods?: { name: string; tags: string[]; amount: number }[];
  /** The market the burg belongs to, with up to 5 goods dear and 5 cheap there. */
  market?: {
    center: { id: number; name: string };
    isCenter: boolean;
    dear: string[];
    cheap: string[];
  };
  /** At most 6 of each: what the burg sold to and bought from markets, the largest first. */
  trade?: { exports: CityProfileFlow<'to'>[]; imports: CityProfileFlow<'from'>[] };
  neighbours: { name: string; relation: WorldRelation }[];
  /** At most 5: the nearest burgs, nearest first. */
  nearby?: CityProfileNearby[];
  /** The burg's own sheet: coat of arms, meaning of the name, notes, markers, events. */
  sheet?: CityProfileSheet;
  /** The current year of the map and its era. */
  calendar?: { year: number; era?: string; eraShort?: string };
  /** At most 12 events that touch the burg, by year, the newest last. */
  history?: CityProfileEvent[];
  /** The chronicle of the burg's state; only the capital's profile (else the first) has it. */
  chronicle?: CityProfileChronicle;
  /** At most 10: the markers and battles within a day's travel, nearest first. */
  around?: CityProfileAround[];
  /** At most 8: the burgs nearest along the routes of the map, nearest first. */
  travel?: CityProfileTravel[];
  /** Only for a state capital (or a big burg when there are few states): the others it reaches. */
  hubs?: CityProfileTravel[];
}

export interface CityProfile {
  profileVersion: 1;
  name: string;
  seed: number;
  /** The requested total. The districts' populations can add up to less (see `buildCityProfile`). */
  population: number;
  features: { walls: boolean; river: boolean; water: boolean };
  /** Count per building type; only types present in the city. */
  buildings: Partial<Record<BuildingType, number>>;
  districts: CityProfileDistrict[];
  /** Only when the map came from a URL; profiles built from files have none. */
  source?: ProfileSource;
  /** True when no city map was read for the burg (the districts and counts are not facts). */
  mapless?: true;
  /** Only for a burg of an Azgaar world. */
  world?: CityProfileWorld;
}

export interface CityProfileOptions {
  name: string;
  population: number;
  seed: number;
  /** Written to the profile as `source`; leave it out for a map read from a file. */
  source?: ProfileSource;
  /** Written to the profile as `world`; leave it out for a map that is not from a world. */
  world?: CityProfileWorld;
}

/** The options given to `buildCityProfile` are invalid. */
export class InvalidProfileOptionsError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'InvalidProfileOptionsError';
  }
}

function validateOptions(options: CityProfileOptions): string {
  const { name, population, seed } = options ?? ({} as Partial<CityProfileOptions>);
  if (typeof name !== 'string' || name.trim() === '') {
    throw new InvalidProfileOptionsError('name must be a non-empty string');
  }
  if (!Number.isSafeInteger(population) || population <= 0) {
    throw new InvalidProfileOptionsError('population must be a positive integer');
  }
  if (!Number.isSafeInteger(seed)) {
    throw new InvalidProfileOptionsError('seed must be an integer');
  }
  const { source } = options;
  if (source !== undefined) {
    let clean: string;
    try {
      clean = parseWatabouUrl(source.url).url;
    } catch (error) {
      throw new InvalidProfileOptionsError(`source.url: ${errorMessage(error)}`);
    }
    // the clean form, as `parseWatabouUrl` writes it: no `export`, no fragment
    if (clean !== source.url) throw new InvalidProfileOptionsError('source.url: not the clean URL');
    for (const key of ['generator', 'version'] as const) {
      if (typeof source[key] !== 'string' || source[key].trim() === '') {
        throw new InvalidProfileOptionsError(`source.${key} must be a non-empty string`);
      }
    }
  }
  return name.trim();
}

/** True when a feature has a non-empty `geometries` or `coordinates` array. */
function hasContent(feature: unknown): boolean {
  if (typeof feature !== 'object' || feature === null) return false;
  const record = feature as Record<string, unknown>;
  const items = Array.isArray(record.geometries) ? record.geometries : record.coordinates;
  return Array.isArray(items) && items.length > 0;
}

/**
 * Build the profile of a city. Deterministic for a given city and seed.
 *
 * `population` is the requested total, not a measured one. Buildings have
 * limited capacity (the rest is unhoused) and buildings outside every district
 * (a few dozen at the edge of a map) belong to no entry of `districts`, so the
 * districts' populations can add up to less than `population`. A district
 * without buildings has population 0.
 *
 * Districts with the same name (two "North Docks" in Underhill) are kept; their
 * `id` tells them apart.
 *
 * @throws InvalidProfileOptionsError when `options` are invalid.
 */
export function buildCityProfile(city: City, options: CityProfileOptions): CityProfile {
  const name = validateOptions(options);
  const { population, seed } = options;

  const buildings = new BuildingClassifier(city, { seed }).classifyAllBuildings();
  const occupancies = new PopulationDistributor(population, { seed }).distributePopulation(
    buildings
  );
  const stats = generateStatistics(occupancies, population);

  const cityCounts: BuildingCounts = {};
  const districtCounts = new Map<string, BuildingCounts>();
  for (const building of buildings) {
    cityCounts[building.type] = (cityCounts[building.type] ?? 0) + 1;
    if (building.districtId === '') continue;
    const counts = districtCounts.get(building.districtId) ?? {};
    counts[building.type] = (counts[building.type] ?? 0) + 1;
    districtCounts.set(building.districtId, counts);
  }

  const buildingsOut: CityProfile['buildings'] = {};
  for (const type of BUILDING_TYPES) {
    const count = cityCounts[type];
    if (count) buildingsOut[type] = count;
  }

  const analyzedDistricts = new CityAnalyzer(city).getDistricts();
  const scores = wealthScores(
    districtEvidence(city, analyzedDistricts, buildings, districtCounts),
    cityCounts
  );
  const planCtx = planContext(buildings, seed, options.source?.url);
  const publicByDistrict = new Map<string, CityProfilePublicBuilding[]>();
  buildings.forEach((building, index) => {
    if (building.districtId === '' || !PUBLIC_BUILDING_TYPES.includes(building.type)) return;
    const list = publicByDistrict.get(building.districtId) ?? [];
    list.push({
      index,
      type: building.type,
      plan: recipeOf(building, index, planCtx).url ?? null,
    });
    publicByDistrict.set(building.districtId, list);
  });
  const districts = analyzedDistricts.map((district, index): CityProfileDistrict => {
    const character = deriveDistrictCharacter(
      district.name,
      districtCounts.get(district.id) ?? {},
      cityCounts,
      scores[index]
    );
    const entry: CityProfileDistrict = {
      id: district.id,
      name: district.name,
      type: character.type,
      wealth: character.wealth,
      population: stats.byDistrict[district.id]?.population ?? 0,
    };
    const counts = districtCounts.get(district.id);
    if (counts) {
      const own: NonNullable<CityProfileDistrict['buildings']> = {};
      for (const type of BUILDING_TYPES) {
        const count = counts[type];
        if (count) own[type] = count;
      }
      if (Object.keys(own).length > 0) entry.buildings = own;
    }
    const publicBuildings = publicByDistrict.get(district.id);
    if (publicBuildings) entry.publicBuildings = publicBuildings;
    return entry;
  });

  const profile: CityProfile = {
    profileVersion: CITY_PROFILE_VERSION,
    name,
    seed,
    population,
    features: {
      walls: hasContent(city.getWallsFeature()),
      river: hasContent(city.getRiversFeature()),
      water: hasContent(city.getWaterFeature()),
    },
    buildings: buildingsOut,
    districts,
  };
  if (options.source !== undefined) profile.source = { ...options.source };
  if (options.world !== undefined) profile.world = options.world;
  return profile;
}

/** Serialise a profile as the committed files are: 2-space JSON, trailing newline. */
export function serializeCityProfile(profile: CityProfile): string {
  return `${JSON.stringify(profile, null, 2)}\n`;
}

/**
 * The whole pipeline: the text of a watabou export to a profile (parse, build the city, build the
 * profile). Returns the parsed export too, for a caller that draws the map.
 *
 * @throws ParsingError when the text is not a valid export, InvalidProfileOptionsError when
 *   `options` are invalid.
 */
export function profileFromJson(
  text: string,
  options: CityProfileOptions
): { raw: CityExport; profile: CityProfile } {
  const raw = new CityJsonParser().parse(text);
  return { raw, profile: buildCityProfile(new City(raw), options) };
}
