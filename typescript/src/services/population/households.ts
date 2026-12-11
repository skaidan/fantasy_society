/**
 * Pure household and role creation for population distribution.
 * All randomness comes from the `Rng` passed in.
 */

import type { Building, BuildingType } from '../../types/city-config.types';
import type {
  BuildingCapacity,
  Household,
  HouseholdRole,
  WealthClass,
} from '../../types/population.types';
import type { Rng } from '../../utils/random';

export const BUILDING_CAPACITIES: Record<BuildingType, BuildingCapacity> = {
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

/**
 * Create household records for residential buildings
 */
export function createHouseholds(
  building: Building,
  totalOccupants: number,
  rng: Rng
): Household[] {
  const households: Household[] = [];
  const householdCount = calculateHouseholdCount(totalOccupants, rng);
  const wealthClass = determineWealthClass(building.type);
  let remainingOccupants = totalOccupants;

  for (let i = 0; i < householdCount && remainingOccupants > 0; i++) {
    // For the last household, include all remaining occupants
    const isLastHousehold = i === householdCount - 1;
    const householdSize = isLastHousehold
      ? remainingOccupants
      : Math.min(rng.range(2, 5), remainingOccupants);

    const household: Household = {
      id: `household_${building.id}_${i}`,
      buildingId: building.id,
      occupants: householdSize,
      roles: createHouseholdRoles(householdSize, wealthClass, building.type, rng),
      wealthClass,
      profession: getProfessionForBuildingType(building.type),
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
      roles: createHouseholdRoles(remainingOccupants, wealthClass, building.type, rng),
      wealthClass,
      profession: getProfessionForBuildingType(building.type),
    };
    households.push(household);
  }

  return households;
}

/**
 * Create occupant records for public buildings (tavern, temple, etc.)
 */
export function createPublicBuildingOccupants(
  building: Building,
  totalOccupants: number
): Household[] {
  const household: Household = {
    id: `public_occupants_${building.id}`,
    buildingId: building.id,
    occupants: totalOccupants,
    roles: createPublicBuildingRoles(building.type, totalOccupants),
    wealthClass: 'laborer',
  };

  return [household];
}

/**
 * Create household member roles
 */
export function createHouseholdRoles(
  householdSize: number,
  wealthClass: WealthClass,
  buildingType: BuildingType,
  rng: Rng
): HouseholdRole[] {
  const roles: HouseholdRole[] = [];

  // Owner/Head of household
  roles.push({
    id: `role_head_${rng.int(1000000)}`,
    name: 'Head of Household',
    type: 'owner',
    profession: getProfessionForBuildingType(buildingType),
  });

  // Family members
  const familyCount = Math.max(0, householdSize - (wealthClass === 'noble' ? 2 : 1));
  for (let i = 0; i < familyCount; i++) {
    roles.push({
      id: `role_family_${rng.int(1000000)}`,
      name: `Family Member ${i + 1}`,
      type: 'family',
    });
  }

  // Servants (for noble households)
  if (wealthClass === 'noble' && householdSize > 5) {
    const servantCount = rng.int(3) + 1;
    for (let i = 0; i < servantCount; i++) {
      roles.push({
        id: `role_servant_${rng.int(1000000)}`,
        name: `Servant ${i + 1}`,
        type: 'servant',
      });
    }
  }

  // Apprentices (for craftsman)
  if (buildingType === 'craftsman_workshop' && householdSize > 4) {
    roles.push({
      id: `role_apprentice_${rng.int(1000000)}`,
      name: 'Apprentice',
      type: 'apprentice',
      profession: getProfessionForBuildingType(buildingType),
    });
  }

  return roles.slice(0, householdSize);
}

/**
 * Create roles for public building staff
 */
export function createPublicBuildingRoles(
  buildingType: BuildingType,
  totalOccupants: number
): HouseholdRole[] {
  const roles: HouseholdRole[] = [];
  const baseRoles = getPublicBuildingRoles(buildingType);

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
export function getPublicBuildingRoles(buildingType: BuildingType): string[] {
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
export function determineWealthClass(buildingType: BuildingType): WealthClass {
  const classMap: Record<BuildingType, WealthClass> = {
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
export function getProfessionForBuildingType(buildingType: BuildingType): string | undefined {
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
export function calculateHouseholdCount(totalOccupants: number, rng: Rng): number {
  if (totalOccupants <= 2) return 1;
  if (totalOccupants <= 5) return rng.int(2) + 1; // 1-2
  if (totalOccupants <= 12) return rng.int(2) + 2; // 2-3
  return rng.int(3) + 3; // 3-5
}

/**
 * Check if building is public (service, government, etc.)
 */
export function isPublicBuilding(buildingType: BuildingType): boolean {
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
