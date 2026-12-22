/**
 * Plan rules per building type (docs/BUILDING_PLANS_STUDY.md, section 6.2), as data.
 *
 * Dwellings takes houses, workshops, inns and taverns, big houses and the plain public buildings;
 * the temple is the one One Page Dungeon case. Types with no good tool return no plan, on purpose:
 * a house with a mill's name is worse than none. Floors follow decision 6 of the study (poor
 * houses one floor, common two, merchants and nobles three). `low` and `tall` are left out of the
 * tags because `floors` is always sent. Every Dwellings rule takes the footprint when one is given.
 */

import type { BuildingType } from '../types/city-config.types';
import { planSeed } from './identity';
import { footprintToPlan, type FootprintPlan, type PlanPoint } from './footprint';
import {
  dwellingsUrl,
  onePageDungeonUrl,
  type DwellingsRecipe,
  type DwellingsRooms,
  type OnePageDungeonRecipe,
} from './urls';

/** Building types of the profile plus the castle of the study, which has no tool. */
export type PlanBuildingType = BuildingType | 'castle';

export type PlanRule =
  | {
      tool: 'dwellings';
      tags: readonly string[];
      rooms?: DwellingsRooms;
      floors: number;
      /** Floors when the building is in poor condition. */
      poorFloors?: number;
    }
  | { tool: 'one-page-dungeon'; tags: readonly string[] }
  | { tool: null; reason: string };

const NO_TOOL = 'no watabou tool draws this kind of building';

export const PLAN_RULES: Readonly<Record<PlanBuildingType, PlanRule>> = {
  common_house: { tool: 'dwellings', tags: ['small'], floors: 2, poorFloors: 1 },
  tenement: { tool: 'dwellings', tags: ['medium', 'slab', 'stairwell'], floors: 3 },
  craftsman_workshop: { tool: 'dwellings', tags: ['medium'], floors: 2, poorFloors: 1 },
  merchant_house: { tool: 'dwellings', tags: ['medium', 'basement'], floors: 3 },
  noble_estate: { tool: 'dwellings', tags: ['large'], rooms: 'gothic', floors: 3 },
  tavern: { tool: 'dwellings', tags: ['medium', 'basement'], rooms: 'tavern', floors: 2 },
  inn: { tool: 'dwellings', tags: ['large', 'basement'], rooms: 'tavern', floors: 3 },
  guardhouse: { tool: 'dwellings', tags: ['medium', 'generic'], floors: 2 },
  administrative: { tool: 'dwellings', tags: ['medium', 'generic'], floors: 2 },
  temple: { tool: 'one-page-dungeon', tags: ['small', 'temple', 'compact', 'single-level'] },
  warehouse: { tool: null, reason: `${NO_TOOL}: Dwellings has no big hall` },
  mill: { tool: null, reason: `${NO_TOOL}: no mill wheel` },
  forge: { tool: null, reason: `${NO_TOOL}: no forge` },
  market: { tool: null, reason: `${NO_TOOL}: a market is open ground, not a plan` },
  castle: { tool: null, reason: `${NO_TOOL}: the castle tool has no parameters` },
  other: { tool: null, reason: NO_TOOL },
};

export interface BuildingPlanInput {
  type: PlanBuildingType;
  /** The map's seed text (or the profile's seed). */
  mapSeed: string | number;
  /** Index of the building in the map's `buildings` list. */
  index: number;
  /** One ring of the building; with `cellSize` it gives the footprint (Dwellings only). */
  polygon?: readonly PlanPoint[];
  /** One cell size for the whole city (`cellSizeFromAreas`). */
  cellSize?: number;
  poor?: boolean;
  name?: string;
}

export type BuildingPlan =
  | {
      tool: 'dwellings';
      recipe: DwellingsRecipe;
      url: string;
      /** The footprint and its overlap measure, when one was made. */
      footprint?: FootprintPlan;
    }
  | { tool: 'one-page-dungeon'; recipe: OnePageDungeonRecipe; url: string }
  | { tool: null; reason: string };

/** The plan link for a building, or `{ tool: null, reason }` for a type with no good tool. */
export function buildingPlan(input: BuildingPlanInput): BuildingPlan {
  const rule = PLAN_RULES[input.type];
  if (!rule) return { tool: null, reason: `unknown building type "${String(input.type)}"` };
  if (rule.tool === null) return { tool: null, reason: rule.reason };
  const seed = planSeed(input.mapSeed, input.index);
  if (rule.tool === 'one-page-dungeon') {
    const recipe: OnePageDungeonRecipe = { seed, tags: rule.tags };
    if (input.name) recipe.name = input.name;
    return { tool: 'one-page-dungeon', recipe, url: onePageDungeonUrl(recipe) };
  }
  const recipe: DwellingsRecipe = {
    seed,
    tags: rule.tags,
    floors: input.poor && rule.poorFloors !== undefined ? rule.poorFloors : rule.floors,
  };
  if (rule.rooms) recipe.rooms = rule.rooms;
  let footprint: FootprintPlan | undefined;
  if (input.polygon && input.cellSize !== undefined) {
    footprint = footprintToPlan(input.polygon, input.cellSize);
    if (footprint) recipe.footprint = { plan: footprint.plan, w: footprint.w, h: footprint.h };
  }
  if (input.name) recipe.name = input.name;
  return { tool: 'dwellings', recipe, url: dwellingsUrl(recipe), ...(footprint && { footprint }) };
}
