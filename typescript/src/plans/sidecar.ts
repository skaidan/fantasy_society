/**
 * The plans sidecar `<city>.plans.json` (docs/BUILDING_PLANS_STUDY.md, sections 6.4 and 6.6 step 5).
 *
 * Recipes of the public buildings of a city map (and any index asked for), keyed by building
 * index. Links only: nothing is fetched, so the version of the plan tool is unknown (null).
 * Pure and deterministic: the same map and options give the same text, byte for byte.
 */

import { City } from '../models/City';
import { CityJsonParser } from '../parsers/CityJsonParser';
import { BuildingClassifier } from '../services/BuildingClassifier';
import type { Building, BuildingType } from '../types/city-config.types';
import { parseWatabouUrl } from '../watabou/url';
import { cellSizeFromAreas, polygonArea, type PlanPoint } from './footprint';
import { buildingId } from './identity';
import { buildingPlan } from './types';

export const PLAN_FORMAT = 1;

/** Types that get a recipe by default, in the order of the profile. */
export const PUBLIC_BUILDING_TYPES: readonly BuildingType[] = [
  'temple',
  'tavern',
  'inn',
  'market',
  'guardhouse',
  'administrative',
];

export interface PlansRecipe {
  /** Index in the map's `buildings` list. */
  index: number;
  /** `building:<mapSeed>:<index>`. */
  id: string;
  type: BuildingType;
  tool: 'dwellings' | 'one-page-dungeon' | null;
  /** Why there is no plan; only when `tool` is null. */
  reason?: string;
  seed?: number;
  tags?: string[];
  floors?: number;
  rooms?: string;
  /** Dwellings bit map in hexadecimal; null when there is none. Left out for other tools. */
  plan?: string | null;
  w?: number | null;
  h?: number | null;
  url?: string;
  /** Version of the plan tool; unknown (null) because nothing is fetched. */
  toolVersion?: null;
}

export interface PlansSidecar {
  planFormat: 1;
  /** The seed text the identities are made from. */
  mapSeed: string;
  /** The seed the building types were drawn with (the profile's). */
  typeSeed: number;
  generator: string;
  version: string;
  /** Side of one Dwellings cell in map units; null when no building has an area. */
  cellSize: number | null;
  recipes: PlansRecipe[];
}

export interface PlansOptions {
  /** The seed of the profile: it draws the types, and is the map seed when there is no URL. */
  seed: number;
  /** The `source.url` of the profile; its `seed` text is the map seed. */
  sourceUrl?: string;
  /** Extra building indexes, besides the public ones. */
  buildings?: readonly number[];
  /** Only the public buildings (the default): `buildings` must then be empty. */
  onlyPublic?: boolean;
}

/** The options are not valid (a bad index, a bad URL). */
export class PlansOptionsError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'PlansOptionsError';
  }
}

/** Seed text of the identities: the URL's `seed` when the profile has a URL, else the profile seed. */
export function mapSeedOf(seed: number, sourceUrl?: string): string {
  if (sourceUrl === undefined) return String(seed);
  let text: string | undefined;
  try {
    text = parseWatabouUrl(sourceUrl).params.seedText;
  } catch (error) {
    throw new PlansOptionsError(`source.url: ${(error as Error).message}`);
  }
  return text ?? String(seed);
}

function round(value: number): number {
  return Math.round(value * 1e6) / 1e6;
}

/** What the recipes of one map share: the seed text of the identities and the cell size. */
export interface PlanContext {
  mapSeed: string;
  /** Rounded, so the recipes can be rebuilt from the file; undefined when no building has an area. */
  cellSize: number | undefined;
}

/** The shared context of the classified `buildings` of a map. */
export function planContext(
  buildings: readonly Building[],
  seed: number,
  sourceUrl?: string
): PlanContext {
  const mapSeed = mapSeedOf(seed, sourceUrl);
  // the rounded size is the one recorded, so the recipes can be rebuilt from the file
  const exact = cellSizeFromAreas(buildings.map((b) => polygonArea(b.coordinates as PlanPoint[])));
  return { mapSeed, cellSize: exact === undefined ? undefined : round(exact) };
}

/** The recipe of the building at `index`. The one place that builds it: sidecar and profile agree. */
export function recipeOf(building: Building, index: number, context: PlanContext): PlansRecipe {
  const { mapSeed, cellSize } = context;
  const id = buildingId(mapSeed, index);
  const plan = buildingPlan({
    type: building.type,
    mapSeed,
    index,
    polygon: building.coordinates as PlanPoint[],
    cellSize,
    poor: building.condition === 'poor',
  });
  if (plan.tool === null) {
    return { index, id, type: building.type, tool: null, reason: plan.reason, plan: null };
  }
  if (plan.tool === 'one-page-dungeon') {
    return {
      index,
      id,
      type: building.type,
      tool: plan.tool,
      seed: plan.recipe.seed,
      tags: [...(plan.recipe.tags ?? [])],
      url: plan.url,
      toolVersion: null,
    };
  }
  const { recipe } = plan;
  const entry: PlansRecipe = {
    index,
    id,
    type: building.type,
    tool: plan.tool,
    seed: recipe.seed,
    tags: [...(recipe.tags ?? [])],
    floors: recipe.floors,
  };
  if (recipe.rooms) entry.rooms = recipe.rooms;
  entry.plan = recipe.footprint?.plan ?? null;
  entry.w = recipe.footprint?.w ?? null;
  entry.h = recipe.footprint?.h ?? null;
  entry.url = plan.url;
  entry.toolVersion = null;
  return entry;
}

/** Build the sidecar of the map `text` (a watabou export). Throws ParsingError for a bad map. */
export function plansFromJson(text: string, options: PlansOptions): PlansSidecar {
  const extra = options.buildings ?? [];
  if (options.onlyPublic && extra.length > 0) {
    throw new PlansOptionsError('--only-public and --building cannot be used together');
  }
  const city = new City(new CityJsonParser().parse(text));
  const buildings = new BuildingClassifier(city, { seed: options.seed }).classifyAllBuildings();
  for (const index of extra) {
    if (!Number.isInteger(index) || index < 0 || index >= buildings.length) {
      throw new PlansOptionsError(
        `no building ${index}: the map has ${buildings.length} (0 to ${buildings.length - 1})`
      );
    }
  }
  const context = planContext(buildings, options.seed, options.sourceUrl);
  const { mapSeed, cellSize } = context;
  const wanted = new Set(extra);
  const recipes: PlansRecipe[] = [];
  buildings.forEach((building, index) => {
    if (!PUBLIC_BUILDING_TYPES.includes(building.type) && !wanted.has(index)) return;
    recipes.push(recipeOf(building, index, context));
  });
  const metadata = city.getMetadata() as { generator?: unknown; version?: unknown } | null;
  return {
    planFormat: PLAN_FORMAT,
    mapSeed,
    typeSeed: options.seed,
    generator: typeof metadata?.generator === 'string' ? metadata.generator : 'mfcg',
    version: typeof metadata?.version === 'string' ? metadata.version : 'unknown',
    cellSize: cellSize ?? null,
    recipes,
  };
}

/** Serialise as the committed files are: 2-space JSON, trailing newline. */
export function serializePlans(sidecar: PlansSidecar): string {
  return `${JSON.stringify(sidecar, null, 2)}\n`;
}
