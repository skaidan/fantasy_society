/**
 * Building Classifier Service
 *
 * Assigns a type to each building in the city based on:
 * - District characteristics
 * - Building location and size
 * - Deterministic seeded randomization
 */

import type { Building, BuildingType, District } from '../types/city-config.types';
import { CityAnalyzer } from './CityAnalyzer';
import type { City } from '../models/City';

interface DistrictAllocation {
  district: District;
  nobleSeries: number;
  merchantHouses: number;
  craftsmanWorkshops: number;
  commonHouses: number;
  publicBuildings: number;
  totalAllocated: number;
}

/**
 * Deterministic pseudo-random generator with seed
 */
class SeededRandom {
  constructor(private seed: number) {}

  next(): number {
    this.seed = (this.seed * 9301 + 49297) % 233280;
    return this.seed / 233280;
  }

  nextInt(max: number): number {
    return Math.floor(this.next() * max);
  }

  nextBoolean(probability: number = 0.5): boolean {
    return this.next() < probability;
  }
}

export class BuildingClassifier {
  private analyzer: CityAnalyzer;
  private rng: SeededRandom;

  constructor(city: City, seed: number) {
    this.analyzer = new CityAnalyzer(city);
    this.rng = new SeededRandom(seed);
  }

  /**
   * Classify all buildings in a city
   */
  classifyAllBuildings(): Building[] {
    const buildings = this.analyzer.getBuildings();
    const districts = this.analyzer.getDistricts();

    // Calculate allocations per district
    const allocations = this.calculateDistrictAllocations(districts, buildings);

    // Classify each building
    const classifiedBuildings: Building[] = [];
    const districtBuildings = this.groupBuildingsByDistrict(buildings);

    for (const allocation of allocations) {
      const districtId = allocation.district.id;
      const buildingsInDistrict = districtBuildings.get(districtId) || [];

      // Shuffle buildings for random distribution
      const shuffled = this.shuffleArray(buildingsInDistrict);

      // Assign types based on allocation
      let index = 0;

      // Noble estates
      for (let i = 0; i < allocation.nobleSeries && index < shuffled.length; i++) {
        shuffled[index].type = 'noble_estate';
        index++;
      }

      // Merchant houses
      for (let i = 0; i < allocation.merchantHouses && index < shuffled.length; i++) {
        shuffled[index].type = 'merchant_house';
        index++;
      }

      // Craftsman workshops
      for (let i = 0; i < allocation.craftsmanWorkshops && index < shuffled.length; i++) {
        shuffled[index].type = 'craftsman_workshop';
        index++;
      }

      // Public buildings (interleaved throughout)
      const publicBuildingIndices = this.selectRandomIndices(
        shuffled.length - index,
        allocation.publicBuildings
      );
      for (const pubIndex of publicBuildingIndices) {
        shuffled[index + pubIndex].type = this.selectPublicBuildingType();
      }

      // Fill remaining with common houses
      for (let i = index; i < shuffled.length; i++) {
        if (shuffled[i].type === 'common_house') {
          continue; // Already classified
        }
        shuffled[i].type = 'common_house';
      }

      classifiedBuildings.push(...shuffled);
    }

    return classifiedBuildings;
  }

  /**
   * Calculate building allocations per district
   */
  private calculateDistrictAllocations(
    districts: District[],
    buildings: Building[]
  ): DistrictAllocation[] {
    const districtBuildings = this.groupBuildingsByDistrict(buildings);

    return districts.map((district) => {
      const buildingsInDistrict = districtBuildings.get(district.id) || [];
      const totalBuildings = buildingsInDistrict.length;

      // Calculate allocations
      const nobleSeries = Math.max(1, this.rng.nextInt(2) + 1); // 1-2 noble estates
      const merchantHouses = Math.round((totalBuildings * this.rng.nextInt(5)) / 100 + 0.05); // 5-10%
      const craftsmanWorkshops = Math.round((totalBuildings * (this.rng.nextInt(5) + 10)) / 100); // 10-15%
      const publicBuildings = Math.round((totalBuildings * this.rng.nextInt(5)) / 100 + 0.05); // 5-10%

      return {
        district,
        nobleSeries,
        merchantHouses,
        craftsmanWorkshops,
        publicBuildings,
        commonHouses:
          totalBuildings - nobleSeries - merchantHouses - craftsmanWorkshops - publicBuildings,
        totalAllocated: totalBuildings,
      };
    });
  }

  /**
   * Group buildings by district
   */
  private groupBuildingsByDistrict(buildings: Building[]): Map<string, Building[]> {
    const map = new Map<string, Building[]>();

    for (const building of buildings) {
      if (!map.has(building.districtId)) {
        map.set(building.districtId, []);
      }
      map.get(building.districtId)!.push(building);
    }

    return map;
  }

  /**
   * Shuffle array using Fisher-Yates with seeded RNG
   */
  private shuffleArray<T>(array: T[]): T[] {
    const shuffled = [...array];
    for (let i = shuffled.length - 1; i > 0; i--) {
      const j = this.rng.nextInt(i + 1);
      [shuffled[i], shuffled[j]] = [shuffled[j], shuffled[i]];
    }
    return shuffled;
  }

  /**
   * Select random indices from a range
   */
  private selectRandomIndices(total: number, count: number): number[] {
    const indices: number[] = [];
    const maxCount = Math.min(count, total);

    while (indices.length < maxCount) {
      const idx = this.rng.nextInt(total);
      if (!indices.includes(idx)) {
        indices.push(idx);
      }
    }

    return indices;
  }

  /**
   * Select a public building type randomly
   */
  private selectPublicBuildingType(): BuildingType {
    const publicTypes: BuildingType[] = [
      'temple',
      'tavern',
      'inn',
      'market',
      'guardhouse',
      'administrative',
    ];
    return publicTypes[this.rng.nextInt(publicTypes.length)];
  }

  /**
   * Get classification statistics
   */
  getClassificationStats(buildings: Building[]): Record<BuildingType, number> {
    const stats: Record<string, number> = {
      noble_estate: 0,
      merchant_house: 0,
      craftsman_workshop: 0,
      common_house: 0,
      tenement: 0,
      temple: 0,
      tavern: 0,
      inn: 0,
      market: 0,
      guardhouse: 0,
      administrative: 0,
      warehouse: 0,
      mill: 0,
      forge: 0,
      other: 0,
    };

    for (const building of buildings) {
      stats[building.type as string]++;
    }

    return stats as Record<BuildingType, number>;
  }

  /**
   * Get detailed classification report
   */
  getClassificationReport(buildings: Building[]): {
    totalBuildings: number;
    byType: Record<BuildingType, number>;
    byPercentage: Record<BuildingType, string>;
    byDistrict: Record<string, Record<BuildingType, number>>;
  } {
    const stats = this.getClassificationStats(buildings);
    const byPercentage: Record<string, string> = {};
    const byDistrict = this.getClassificationByDistrict(buildings);

    for (const [type, count] of Object.entries(stats)) {
      const pct = ((count / buildings.length) * 100).toFixed(2);
      byPercentage[type] = `${pct}%`;
    }

    return {
      totalBuildings: buildings.length,
      byType: stats,
      byPercentage: byPercentage as Record<BuildingType, string>,
      byDistrict,
    };
  }

  /**
   * Get classification breakdown by district
   */
  private getClassificationByDistrict(
    buildings: Building[]
  ): Record<string, Record<BuildingType, number>> {
    const result: Record<string, Record<BuildingType, number>> = {};

    for (const building of buildings) {
      if (!result[building.districtId]) {
        result[building.districtId] = {
          noble_estate: 0,
          merchant_house: 0,
          craftsman_workshop: 0,
          common_house: 0,
          tenement: 0,
          temple: 0,
          tavern: 0,
          inn: 0,
          market: 0,
          guardhouse: 0,
          administrative: 0,
          warehouse: 0,
          mill: 0,
          forge: 0,
          other: 0,
        };
      }

      result[building.districtId][building.type]++;
    }

    return result;
  }
}
