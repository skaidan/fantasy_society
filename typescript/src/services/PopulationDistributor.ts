/**
 * Population Distributor Service
 *
 * Phase 4c: Distributes city population across classified buildings
 * in a realistic and deterministic manner using seeded randomization.
 *
 * Key responsibilities:
 * - Distribute population across building types
 * - Respect building capacity constraints
 * - Create household/occupancy records
 * - Track family relationships and social structures
 */

import type { Building, BuildingType } from '../types/city-config.types';
import type { BuildingCapacity, BuildingOccupancy } from '../types/population.types';
import {
  BUILDING_CAPACITIES,
  createHouseholds,
  createPublicBuildingOccupants,
  isPublicBuilding,
} from './population/households';
import { resolveRng } from '../utils/random';
import type { Rng, RngOptions } from '../utils/random';

// ==================== POPULATION DISTRIBUTOR ====================

/**
 * Distributes city population across classified buildings
 * in a realistic and deterministic manner
 */
export class PopulationDistributor {
  private totalPopulation: number;
  private random: Rng;

  constructor(totalPopulation: number, options: RngOptions = {}) {
    this.totalPopulation = totalPopulation;
    // 'lcg-fractional' preserves the historical output of this service.
    this.random = resolveRng(options, 'lcg-fractional');
  }

  /**
   * Distribute population across all classified buildings
   */
  distributePopulation(classifiedBuildings: Building[]): BuildingOccupancy[] {
    const occupancies: BuildingOccupancy[] = [];

    // Group buildings by district for more realistic distribution
    const buildingsByDistrict = this.groupByDistrict(classifiedBuildings);
    const districtIds = Object.keys(buildingsByDistrict);

    // Calculate population per district proportionally
    const populationPerDistrict: Record<string, number> = {};
    for (const districtId of districtIds) {
      const buildings = buildingsByDistrict[districtId];
      const totalCapacity = buildings.reduce((sum, b) => {
        return sum + BUILDING_CAPACITIES[b.type].defaultOccupants;
      }, 0);
      populationPerDistrict[districtId] = totalCapacity;
    }

    const totalCapacityAllDistricts = Object.values(populationPerDistrict).reduce(
      (a, b) => a + b,
      0
    );

    // Distribute population per district
    for (const districtId of districtIds) {
      const buildings = buildingsByDistrict[districtId];
      const districtCapacityRatio = populationPerDistrict[districtId] / totalCapacityAllDistricts;
      const districtPopulation = Math.round(this.totalPopulation * districtCapacityRatio);
      let districtRemaining = districtPopulation;

      // Sort buildings by type for strategic placement
      const sortedBuildings = this.sortBuildingsByType(buildings);

      for (const building of sortedBuildings) {
        if (districtRemaining <= 0) break;

        const occupancy = this.createBuildingOccupancy(building, districtId, districtRemaining);
        occupancies.push(occupancy);
        districtRemaining -= occupancy.totalOccupants;
      }
    }

    return occupancies;
  }

  /**
   * Create occupancy record for a single building
   */
  private createBuildingOccupancy(
    building: Building,
    districtId: string,
    remainingPopulation: number
  ): BuildingOccupancy {
    const capacity = BUILDING_CAPACITIES[building.type];
    const occupants = this.calculateBuildingOccupants(building.type, remainingPopulation, capacity);

    const isPublic = isPublicBuilding(building.type);
    const households = isPublic
      ? createPublicBuildingOccupants(building, occupants)
      : createHouseholds(building, occupants, this.random);

    return {
      buildingId: building.id,
      buildingType: building.type,
      districtId,
      totalOccupants: occupants,
      households,
      occupancyRate: occupants / capacity.maxCapacity,
      isPublicBuilding: isPublic,
    };
  }

  /**
   * Calculate occupants for a building based on type and population pressure
   */
  private calculateBuildingOccupants(
    _buildingType: BuildingType,
    remainingPopulation: number,
    capacity: BuildingCapacity
  ): number {
    // Base occupants with some randomness
    const baseOccupants = capacity.defaultOccupants;
    const variance = this.random.range(-2, 2);
    const targetOccupants = Math.max(1, baseOccupants + variance);

    // If running out of population, reduce occupants
    if (remainingPopulation < capacity.minCapacity) {
      return Math.min(remainingPopulation, targetOccupants);
    }

    // Otherwise use standard occupancy
    return Math.min(targetOccupants, remainingPopulation);
  }

  /**
   * Group buildings by district
   */
  private groupByDistrict(buildings: Building[]): Record<string, Building[]> {
    const grouped: Record<string, Building[]> = {};

    for (const building of buildings) {
      const districtId = building.districtId;
      if (!grouped[districtId]) {
        grouped[districtId] = [];
      }
      grouped[districtId].push(building);
    }

    return grouped;
  }

  /**
   * Sort buildings strategically by type
   * Noble estates first, then public buildings, then residential
   */
  private sortBuildingsByType(buildings: Building[]): Building[] {
    const typeOrder: Record<BuildingType, number> = {
      noble_estate: 0,
      market: 1,
      guardhouse: 1,
      temple: 1,
      administrative: 1,
      merchant_house: 2,
      craftsman_workshop: 3,
      common_house: 4,
      tenement: 5,
      tavern: 2,
      inn: 2,
      warehouse: 3,
      mill: 3,
      forge: 3,
      other: 4,
    };

    return [...buildings].sort((a, b) => {
      const orderA = (typeOrder[a.type] as number) ?? 999;
      const orderB = (typeOrder[b.type] as number) ?? 999;
      return orderA - orderB;
    });
  }

  /**
   * Generate statistics for the distribution
   */
}
