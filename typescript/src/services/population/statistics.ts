/**
 * Pure statistics over population distribution results.
 */

import type {
  BuildingOccupancy,
  Household,
  PopulationDistributionStats,
} from '../../types/population.types';

/**
 * Summarise a population distribution.
 *
 * @param requestedPopulation Population the distribution was asked to place.
 *   `unhoused` is the part of it that did not end up in any building; when
 *   omitted, everyone is considered housed (`unhoused` is 0).
 */
export function generateStatistics(
  occupancies: BuildingOccupancy[],
  requestedPopulation?: number
): PopulationDistributionStats {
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

  const occupancyDistribution = calculateOccupancyDistribution(households);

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
    unhoused: Math.max(0, (requestedPopulation ?? totalPopulation) - totalPopulation),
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
function calculateOccupancyDistribution(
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
