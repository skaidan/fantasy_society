/**
 * Population distribution types.
 *
 * Not re-exported from `types/index.ts`: `BuildingOccupancy` here is the
 * population-distribution record and would clash with the one in
 * `city-config.types.ts`. Import from this file or the package root.
 */

import type { BuildingType } from './city-config.types';

export type WealthClass = 'noble' | 'merchant' | 'craftsman' | 'laborer' | 'poor';

export interface BuildingCapacity {
  buildingType: BuildingType;
  minCapacity: number;
  maxCapacity: number;
  defaultOccupants: number;
}

export interface Household {
  id: string;
  buildingId: string;
  occupants: number;
  roles: HouseholdRole[];
  wealthClass: WealthClass;
  profession?: string;
  businessEmployees?: number; // For merchant/craftsman houses
}

export interface HouseholdRole {
  id: string;
  name: string;
  type: 'owner' | 'family' | 'servant' | 'apprentice' | 'laborer' | 'guest';
  profession?: string;
}

export interface BuildingOccupancy {
  buildingId: string;
  buildingType: BuildingType;
  districtId: string;
  totalOccupants: number;
  households: Household[];
  occupancyRate: number; // Actual / Max capacity
  isPublicBuilding: boolean;
}

export interface PopulationDistributionStats {
  totalPopulation: number;
  totalBuildings: number;
  occupiedBuildings: number;
  emptyBuildings: number;

  byType: {
    [key in BuildingType]?: {
      buildings: number;
      population: number;
      averagePerBuilding: number;
    };
  };

  byDistrict: {
    [districtId: string]: {
      population: number;
      buildings: number;
      averagePerBuilding: number;
    };
  };

  householdStats: {
    totalHouseholds: number;
    averageHouseholdSize: number;
    occupancyDistribution: {
      range: string;
      count: number;
    }[];
  };

  wealthDistribution: {
    noble: number;
    merchant: number;
    craftsman: number;
    laborer: number;
    poor: number;
  };

  /** Requested population that did not fit into any building. */
  unhoused: number;
  averageOccupancyRate: number;
}
