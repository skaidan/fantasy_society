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
 * - Generate statistics on distribution
 */

import { City } from '../models/City';
import { BuildingClassifier } from './BuildingClassifier';
import type { Building, BuildingType } from '../types/city-config.types';

// ==================== TYPES ====================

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
  wealthClass: 'noble' | 'merchant' | 'craftsman' | 'laborer' | 'poor';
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

  unhoused: number;
  averageOccupancyRate: number;
}

// ==================== CAPACITY DEFINITIONS ====================

const BUILDING_CAPACITIES: Record<BuildingType, BuildingCapacity> = {
  noble_estate: {
    buildingType: 'noble_estate',
    minCapacity: 20,
    maxCapacity: 40,
    defaultOccupants: 30,
  },
  merchant_house: {
    buildingType: 'merchant_house',
    minCapacity: 8,
    maxCapacity: 20,
    defaultOccupants: 14,
  },
  craftsman_workshop: {
    buildingType: 'craftsman_workshop',
    minCapacity: 4,
    maxCapacity: 12,
    defaultOccupants: 8,
  },
  common_house: {
    buildingType: 'common_house',
    minCapacity: 4,
    maxCapacity: 8,
    defaultOccupants: 6,
  },
  tenement: {
    buildingType: 'tenement',
    minCapacity: 10,
    maxCapacity: 20,
    defaultOccupants: 15,
  },
  temple: {
    buildingType: 'temple',
    minCapacity: 2,
    maxCapacity: 8,
    defaultOccupants: 4,
  },
  tavern: {
    buildingType: 'tavern',
    minCapacity: 2,
    maxCapacity: 6,
    defaultOccupants: 4,
  },
  inn: {
    buildingType: 'inn',
    minCapacity: 2,
    maxCapacity: 10,
    defaultOccupants: 6,
  },
  market: {
    buildingType: 'market',
    minCapacity: 20,
    maxCapacity: 50,
    defaultOccupants: 35,
  },
  guardhouse: {
    buildingType: 'guardhouse',
    minCapacity: 10,
    maxCapacity: 30,
    defaultOccupants: 20,
  },
  administrative: {
    buildingType: 'administrative',
    minCapacity: 5,
    maxCapacity: 15,
    defaultOccupants: 10,
  },
  warehouse: {
    buildingType: 'warehouse',
    minCapacity: 2,
    maxCapacity: 5,
    defaultOccupants: 3,
  },
  mill: {
    buildingType: 'mill',
    minCapacity: 2,
    maxCapacity: 6,
    defaultOccupants: 4,
  },
  forge: {
    buildingType: 'forge',
    minCapacity: 2,
    maxCapacity: 6,
    defaultOccupants: 4,
  },
  other: {
    buildingType: 'other',
    minCapacity: 4,
    maxCapacity: 8,
    defaultOccupants: 6,
  },
};

// ==================== SEEDED RANDOM ====================

class SeededRandom {
  private seed: number;

  constructor(seed: number) {
    this.seed = seed;
  }

  next(): number {
    this.seed = ((this.seed * 9301 + 49297) % 233280) / 233280;
    return this.seed;
  }

  nextInt(max: number): number {
    return Math.floor(this.next() * max);
  }

  nextBoolean(probability: number = 0.5): boolean {
    return this.next() < probability;
  }

  nextInRange(min: number, max: number): number {
    return min + Math.floor(this.next() * (max - min + 1));
  }
}

// ==================== POPULATION DISTRIBUTOR ====================

/**
 * Distributes city population across classified buildings
 * in a realistic and deterministic manner
 */
export class PopulationDistributor {
  private totalPopulation: number;
  private seed: number;
  private random: SeededRandom;

  constructor(
    _city: City,
    _classifier: BuildingClassifier,
    totalPopulation: number,
    seed?: number
  ) {
    this.totalPopulation = totalPopulation;
    this.seed = seed ?? Math.floor(Math.random() * 1000000);
    this.random = new SeededRandom(this.seed);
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

    const isPublic = this.isPublicBuilding(building.type);
    const households = isPublic
      ? this.createPublicBuildingOccupants(building, occupants)
      : this.createHouseholds(building, occupants);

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
    const variance = this.random.nextInRange(-2, 2);
    const targetOccupants = Math.max(1, baseOccupants + variance);

    // If running out of population, reduce occupants
    if (remainingPopulation < capacity.minCapacity) {
      return Math.min(remainingPopulation, targetOccupants);
    }

    // Otherwise use standard occupancy
    return Math.min(targetOccupants, remainingPopulation);
  }

  /**
   * Create household records for residential buildings
   */
  private createHouseholds(building: Building, totalOccupants: number): Household[] {
    const households: Household[] = [];
    const householdCount = this.calculateHouseholdCount(totalOccupants);
    const wealthClass = this.determineWealthClass(building.type);
    let remainingOccupants = totalOccupants;

    for (let i = 0; i < householdCount && remainingOccupants > 0; i++) {
      // For the last household, include all remaining occupants
      const isLastHousehold = i === householdCount - 1;
      const householdSize = isLastHousehold
        ? remainingOccupants
        : Math.min(this.random.nextInRange(2, 5), remainingOccupants);

      const household: Household = {
        id: `household_${building.id}_${i}`,
        buildingId: building.id,
        occupants: householdSize,
        roles: this.createHouseholdRoles(householdSize, wealthClass, building.type),
        wealthClass,
        profession: this.getProfessionForBuildingType(building.type),
      };

      households.push(household);
      remainingOccupants -= householdSize;
    }

    // If there are still remaining occupants, create an additional household
    if (remainingOccupants > 0) {
      const household: Household = {
        id: `household_${building.id}_extra`,
        buildingId: building.id,
        occupants: remainingOccupants,
        roles: this.createHouseholdRoles(remainingOccupants, wealthClass, building.type),
        wealthClass,
        profession: this.getProfessionForBuildingType(building.type),
      };
      households.push(household);
    }

    return households;
  }

  /**
   * Create occupant records for public buildings (tavern, temple, etc.)
   */
  private createPublicBuildingOccupants(building: Building, totalOccupants: number): Household[] {
    const household: Household = {
      id: `public_occupants_${building.id}`,
      buildingId: building.id,
      occupants: totalOccupants,
      roles: this.createPublicBuildingRoles(building.type, totalOccupants),
      wealthClass: 'laborer',
    };

    return [household];
  }

  /**
   * Create household member roles
   */
  private createHouseholdRoles(
    householdSize: number,
    wealthClass: string,
    buildingType: BuildingType
  ): HouseholdRole[] {
    const roles: HouseholdRole[] = [];

    // Owner/Head of household
    roles.push({
      id: `role_head_${this.random.nextInt(1000000)}`,
      name: 'Head of Household',
      type: 'owner',
      profession: this.getProfessionForBuildingType(buildingType),
    });

    // Family members
    const familyCount = Math.max(0, householdSize - (wealthClass === 'noble' ? 2 : 1));
    for (let i = 0; i < familyCount; i++) {
      roles.push({
        id: `role_family_${this.random.nextInt(1000000)}`,
        name: `Family Member ${i + 1}`,
        type: 'family',
      });
    }

    // Servants (for noble households)
    if (wealthClass === 'noble' && householdSize > 5) {
      const servantCount = this.random.nextInt(3) + 1;
      for (let i = 0; i < servantCount; i++) {
        roles.push({
          id: `role_servant_${this.random.nextInt(1000000)}`,
          name: `Servant ${i + 1}`,
          type: 'servant',
        });
      }
    }

    // Apprentices (for craftsman)
    if (buildingType === 'craftsman_workshop' && householdSize > 4) {
      roles.push({
        id: `role_apprentice_${this.random.nextInt(1000000)}`,
        name: 'Apprentice',
        type: 'apprentice',
        profession: this.getProfessionForBuildingType(buildingType),
      });
    }

    return roles.slice(0, householdSize);
  }

  /**
   * Create roles for public building staff
   */
  private createPublicBuildingRoles(
    buildingType: BuildingType,
    totalOccupants: number
  ): HouseholdRole[] {
    const roles: HouseholdRole[] = [];
    const baseRoles = this.getPublicBuildingRoles(buildingType);

    for (let i = 0; i < Math.min(baseRoles.length, totalOccupants); i++) {
      roles.push({
        id: `role_${buildingType}_${i}`,
        name: baseRoles[i],
        type: 'laborer',
        profession: baseRoles[i],
      });
    }

    return roles;
  }

  /**
   * Get role names for public building types
   */
  private getPublicBuildingRoles(buildingType: BuildingType): string[] {
    const roleMap: Record<BuildingType, string[]> = {
      temple: ['Priest', 'Acolyte', 'Cleaner'],
      tavern: ['Bartender', 'Server', 'Cook'],
      inn: ['Innkeeper', 'Chambermaid', 'Porter'],
      market: ['Merchant', 'Guard', 'Clerk', 'Porter'],
      guardhouse: ['Captain', 'Guard', 'Guard', 'Cook'],
      administrative: ['Clerk', 'Scribe', 'Official'],
      warehouse: ['Manager', 'Worker'],
      mill: ['Miller', 'Assistant'],
      forge: ['Blacksmith', 'Assistant'],
      noble_estate: ['Noble', 'Servant'],
      merchant_house: ['Merchant', 'Assistant'],
      craftsman_workshop: ['Craftsman', 'Apprentice'],
      common_house: ['Resident'],
      tenement: ['Resident'],
      other: ['Occupant'],
    };

    return roleMap[buildingType] || ['Occupant'];
  }

  /**
   * Determine wealth class based on building type
   */
  private determineWealthClass(
    buildingType: BuildingType
  ): 'noble' | 'merchant' | 'craftsman' | 'laborer' | 'poor' {
    const classMap: Record<BuildingType, 'noble' | 'merchant' | 'craftsman' | 'laborer' | 'poor'> =
      {
        noble_estate: 'noble',
        merchant_house: 'merchant',
        craftsman_workshop: 'craftsman',
        common_house: 'laborer',
        tenement: 'poor',
        temple: 'laborer',
        tavern: 'laborer',
        inn: 'laborer',
        market: 'merchant',
        guardhouse: 'laborer',
        administrative: 'laborer',
        warehouse: 'laborer',
        mill: 'laborer',
        forge: 'craftsman',
        other: 'laborer',
      };

    return classMap[buildingType];
  }

  /**
   * Get profession for building type
   */
  private getProfessionForBuildingType(buildingType: BuildingType): string | undefined {
    const professionMap: Record<BuildingType, string | undefined> = {
      noble_estate: 'Nobility',
      merchant_house: 'Merchant',
      craftsman_workshop: 'Craftsman',
      common_house: undefined,
      tenement: undefined,
      temple: 'Priest',
      tavern: 'Innkeeper',
      inn: 'Innkeeper',
      market: 'Merchant',
      guardhouse: 'Guard',
      administrative: 'Clerk',
      warehouse: undefined,
      mill: 'Miller',
      forge: 'Blacksmith',
      other: undefined,
    };

    return professionMap[buildingType];
  }

  /**
   * Calculate number of households in a building
   */
  private calculateHouseholdCount(totalOccupants: number): number {
    if (totalOccupants <= 2) return 1;
    if (totalOccupants <= 5) return this.random.nextInt(1) + 1; // 1-2
    if (totalOccupants <= 12) return this.random.nextInt(2) + 2; // 2-3
    return this.random.nextInt(3) + 3; // 3-5
  }

  /**
   * Check if building is public (service, government, etc.)
   */
  private isPublicBuilding(buildingType: BuildingType): boolean {
    return [
      'temple',
      'tavern',
      'inn',
      'market',
      'guardhouse',
      'administrative',
      'warehouse',
      'mill',
      'forge',
    ].includes(buildingType);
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
  generateStatistics(occupancies: BuildingOccupancy[]): PopulationDistributionStats {
    let totalPopulation = 0;
    let emptyBuildings = 0;
    const byType: Record<string, { buildings: number; population: number }> = {};
    const byDistrict: Record<string, { population: number; buildings: number }> = {};
    const occupancyRates: number[] = [];

    for (const occupancy of occupancies) {
      totalPopulation += occupancy.totalOccupants;

      if (occupancy.totalOccupants === 0) {
        emptyBuildings++;
      }

      occupancyRates.push(occupancy.occupancyRate);

      // By type
      if (!byType[occupancy.buildingType]) {
        byType[occupancy.buildingType] = { buildings: 0, population: 0 };
      }
      byType[occupancy.buildingType].buildings++;
      byType[occupancy.buildingType].population += occupancy.totalOccupants;

      // By district
      if (!byDistrict[occupancy.districtId]) {
        byDistrict[occupancy.districtId] = { population: 0, buildings: 0 };
      }
      byDistrict[occupancy.districtId].population += occupancy.totalOccupants;
      byDistrict[occupancy.districtId].buildings++;
    }

    // Calculate wealth distribution
    const wealthDistribution = {
      noble: 0,
      merchant: 0,
      craftsman: 0,
      laborer: 0,
      poor: 0,
    };

    // Household stats
    const households: Household[] = [];
    for (const occupancy of occupancies) {
      households.push(...occupancy.households);
      for (const household of occupancy.households) {
        wealthDistribution[household.wealthClass] += household.occupants;
      }
    }

    const occupancyDistribution = this.calculateOccupancyDistribution(households);

    return {
      totalPopulation,
      totalBuildings: occupancies.length,
      occupiedBuildings: occupancies.length - emptyBuildings,
      emptyBuildings,
      byType: Object.entries(byType).reduce(
        (acc, [type, data]) => ({
          ...acc,
          [type]: {
            buildings: data.buildings,
            population: data.population,
            averagePerBuilding: Math.round((data.population / data.buildings) * 100) / 100,
          },
        }),
        {} as PopulationDistributionStats['byType']
      ),
      byDistrict: Object.entries(byDistrict).reduce(
        (acc, [district, data]) => ({
          ...acc,
          [district]: {
            population: data.population,
            buildings: data.buildings,
            averagePerBuilding: Math.round((data.population / data.buildings) * 100) / 100,
          },
        }),
        {} as PopulationDistributionStats['byDistrict']
      ),
      householdStats: {
        totalHouseholds: households.length,
        averageHouseholdSize:
          households.length > 0 ? Math.round((totalPopulation / households.length) * 100) / 100 : 0,
        occupancyDistribution,
      },
      wealthDistribution,
      unhoused: 0,
      averageOccupancyRate:
        occupancyRates.length > 0
          ? Math.round((occupancyRates.reduce((a, b) => a + b, 0) / occupancyRates.length) * 100) /
            100
          : 0,
    };
  }

  /**
   * Calculate distribution of household sizes
   */
  private calculateOccupancyDistribution(
    households: Household[]
  ): Array<{ range: string; count: number }> {
    const distribution: Record<string, number> = {
      '1-2': 0,
      '3-4': 0,
      '5-6': 0,
      '7-10': 0,
      '10+': 0,
    };

    for (const household of households) {
      if (household.occupants <= 2) distribution['1-2']++;
      else if (household.occupants <= 4) distribution['3-4']++;
      else if (household.occupants <= 6) distribution['5-6']++;
      else if (household.occupants <= 10) distribution['7-10']++;
      else distribution['10+']++;
    }

    return Object.entries(distribution).map(([range, count]) => ({ range, count }));
  }
}
