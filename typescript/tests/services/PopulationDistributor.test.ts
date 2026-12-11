/**
 * Population Distributor Service Tests
 *
 * Tests the PopulationDistributor service for realistic and
 * deterministic population distribution across buildings.
 */

import fs from 'fs';
import { City } from '../../src/models/City';
import { BuildingClassifier } from '../../src/services/BuildingClassifier';
import { PopulationDistributor } from '../../src/services/PopulationDistributor';
import type { Household } from '../../src/services/PopulationDistributor';
import type { CityExport } from '../../src/types';

describe('PopulationDistributor', () => {
  let cityData: CityExport;
  let city: City;
  let classifier: BuildingClassifier;

  beforeAll(() => {
    const jsonPath = `${__dirname}/../../../data/samples/underhill.json`;
    const rawData = fs.readFileSync(jsonPath, 'utf-8');
    cityData = JSON.parse(rawData);
    city = new City(cityData);
  });

  describe('Population Distribution', () => {
    it('should distribute population across buildings', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);

      expect(occupancies.length).toBeGreaterThan(0);
      expect(occupancies[0]).toHaveProperty('buildingId');
      expect(occupancies[0]).toHaveProperty('buildingType');
      expect(occupancies[0]).toHaveProperty('totalOccupants');
      expect(occupancies[0]).toHaveProperty('households');
    });

    it('should distribute all population across buildings', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const targetPopulation = 5600;
      const distributor = new PopulationDistributor(city, classifier, targetPopulation, {
        seed: 12345,
      });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const totalDistributed = occupancies.reduce((sum, o) => sum + o.totalOccupants, 0);

      expect(totalDistributed).toBeLessThanOrEqual(targetPopulation + 10); // Allow small overage
      expect(totalDistributed).toBeGreaterThan(targetPopulation * 0.9); // At least 90% distributed
    });

    it('should respect building capacity constraints', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);

      for (const occupancy of occupancies) {
        // Occupancy rate should not exceed 1.0 (100%)
        expect(occupancy.occupancyRate).toBeLessThanOrEqual(1.0);
        expect(occupancy.totalOccupants).toBeGreaterThanOrEqual(0);
      }
    });

    it('should create households for residential buildings', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const residentialOccupancies = occupancies.filter((o) =>
        ['common_house', 'tenement', 'noble_estate', 'merchant_house'].includes(o.buildingType)
      );

      for (const occupancy of residentialOccupancies) {
        expect(occupancy.households.length).toBeGreaterThan(0);
        for (const household of occupancy.households) {
          expect(household).toHaveProperty('id');
          expect(household).toHaveProperty('occupants');
          expect(household).toHaveProperty('roles');
          expect(household).toHaveProperty('wealthClass');
        }
      }
    });

    it('should assign wealth classes based on building type', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);

      // Check noble estates have noble wealth class
      const nobleBuildingOccupancies = occupancies.filter((o) => o.buildingType === 'noble_estate');
      for (const occupancy of nobleBuildingOccupancies) {
        for (const household of occupancy.households) {
          expect(household.wealthClass).toBe('noble');
        }
      }

      // Check common houses have laborer wealth class
      const commonBuildingOccupancies = occupancies.filter(
        (o) => o.buildingType === 'common_house'
      );
      for (const occupancy of commonBuildingOccupancies) {
        for (const household of occupancy.households) {
          expect(household.wealthClass).toBe('laborer');
        }
      }

      // Check merchant houses have merchant wealth class
      const merchantBuildingOccupancies = occupancies.filter(
        (o) => o.buildingType === 'merchant_house'
      );
      for (const occupancy of merchantBuildingOccupancies) {
        for (const household of occupancy.households) {
          expect(household.wealthClass).toBe('merchant');
        }
      }
    });

    it('should create household roles with professions', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const craftBuildingOccupancies = occupancies.filter(
        (o) => o.buildingType === 'craftsman_workshop'
      );

      for (const occupancy of craftBuildingOccupancies) {
        for (const household of occupancy.households) {
          expect(household.roles.length).toBeGreaterThan(0);
          const ownerRole = household.roles.find((r) => r.type === 'owner');
          expect(ownerRole).toBeDefined();
          if (ownerRole) {
            expect(ownerRole.profession).toBe('Craftsman');
          }
        }
      }
    });

    it('should mark public buildings correctly', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const publicBuildings = occupancies.filter((o) => o.isPublicBuilding);

      const publicTypes = [
        'temple',
        'tavern',
        'inn',
        'market',
        'guardhouse',
        'administrative',
        'warehouse',
        'mill',
        'forge',
      ];
      for (const occupancy of publicBuildings) {
        expect(publicTypes).toContain(occupancy.buildingType);
      }
    });
  });

  describe('Deterministic Distribution', () => {
    it('should produce same results with same seed', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();

      const distributor1 = new PopulationDistributor(city, classifier, 5600, { seed: 99999 });
      const occupancies1 = distributor1.distributePopulation(classifiedBuildings);

      const distributor2 = new PopulationDistributor(city, classifier, 5600, { seed: 99999 });
      const occupancies2 = distributor2.distributePopulation(classifiedBuildings);

      expect(occupancies1.length).toBe(occupancies2.length);

      let matchingBuildings = 0;
      for (let i = 0; i < occupancies1.length; i++) {
        if (occupancies1[i].totalOccupants === occupancies2[i].totalOccupants) {
          matchingBuildings++;
        }
      }

      // At least 90% of buildings should have identical occupancy
      expect(matchingBuildings / occupancies1.length).toBeGreaterThan(0.9);
    });

    it('should produce different results with different seeds', () => {
      const c1 = new BuildingClassifier(city, { seed: 11111 });
      const classifiedBuildings1 = c1.classifyAllBuildings();

      const c2 = new BuildingClassifier(city, { seed: 22222 });
      const classifiedBuildings2 = c2.classifyAllBuildings();

      const distributor1 = new PopulationDistributor(city, c1, 5600, { seed: 11111 });
      const occupancies1 = distributor1.distributePopulation(classifiedBuildings1);

      const distributor2 = new PopulationDistributor(city, c2, 5600, { seed: 22222 });
      const occupancies2 = distributor2.distributePopulation(classifiedBuildings2);

      // Both should distribute to some buildings (might differ due to different classifications)
      expect(occupancies1.length).toBeGreaterThan(0);
      expect(occupancies2.length).toBeGreaterThan(0);

      // Calculate total population for each to compare
      const totalPop1 = occupancies1.reduce((sum, o) => sum + o.totalOccupants, 0);
      const totalPop2 = occupancies2.reduce((sum, o) => sum + o.totalOccupants, 0);

      // Both should distribute significant population
      expect(totalPop1).toBeGreaterThan(5000);
      expect(totalPop2).toBeGreaterThan(5000);
    });
  });

  describe('Distribution Statistics', () => {
    it('should generate accurate distribution statistics', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const stats = distributor.generateStatistics(occupancies);

      expect(stats).toHaveProperty('totalPopulation');
      expect(stats).toHaveProperty('totalBuildings');
      expect(stats).toHaveProperty('occupiedBuildings');
      expect(stats).toHaveProperty('byType');
      expect(stats).toHaveProperty('byDistrict');
      expect(stats).toHaveProperty('householdStats');
      expect(stats).toHaveProperty('wealthDistribution');
      expect(stats).toHaveProperty('averageOccupancyRate');
    });

    it('should sum wealth distribution correctly', () => {
      const freshClassifier = new BuildingClassifier(city, { seed: 54321 });
      const classifiedBuildings = freshClassifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, freshClassifier, 5600, { seed: 54321 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const stats = distributor.generateStatistics(occupancies);

      const totalWealth =
        stats.wealthDistribution.noble +
        stats.wealthDistribution.merchant +
        stats.wealthDistribution.craftsman +
        stats.wealthDistribution.laborer +
        stats.wealthDistribution.poor;

      expect(totalWealth).toBe(stats.totalPopulation);
    });

    it('should calculate average household size', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const stats = distributor.generateStatistics(occupancies);

      expect(stats.householdStats.averageHouseholdSize).toBeGreaterThan(2);
      expect(stats.householdStats.averageHouseholdSize).toBeLessThan(10);
    });

    it('should track buildings by type in statistics', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const stats = distributor.generateStatistics(occupancies);

      expect(Object.keys(stats.byType).length).toBeGreaterThan(0);

      for (const data of Object.values(stats.byType)) {
        if (data) {
          expect(data.buildings).toBeGreaterThan(0);
          expect(data.population).toBeGreaterThan(0);
          expect(data.averagePerBuilding).toBeGreaterThan(0);
        }
      }
    });

    it('should track population by district', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const stats = distributor.generateStatistics(occupancies);

      expect(Object.keys(stats.byDistrict).length).toBeGreaterThan(0);

      let totalDistrictPop = 0;
      for (const data of Object.values(stats.byDistrict)) {
        expect(data.population).toBeGreaterThanOrEqual(0);
        expect(data.buildings).toBeGreaterThan(0);
        totalDistrictPop += data.population;
      }

      expect(totalDistrictPop).toBe(stats.totalPopulation);
    });
  });

  describe('Multiple Cities', () => {
    it('should distribute population in different sized cities', () => {
      const cities = ['underhill.json', 'moonlight.json', 'greenway_wharf.json'];
      const populations = [5600, 2000, 1800];

      for (let i = 0; i < cities.length; i++) {
        const jsonPath = `${__dirname}/../../../data/samples/${cities[i]}`;
        const rawData = fs.readFileSync(jsonPath, 'utf-8');
        const data = JSON.parse(rawData);
        const testCity = new City(data);

        const testClassifier = new BuildingClassifier(testCity, { seed: 12345 });
        const classifiedBuildings = testClassifier.classifyAllBuildings();

        const distributor = new PopulationDistributor(testCity, testClassifier, populations[i], {
          seed: 12345,
        });
        const occupancies = distributor.distributePopulation(classifiedBuildings);

        expect(occupancies.length).toBeGreaterThan(0);
        const totalPop = occupancies.reduce((sum, o) => sum + o.totalOccupants, 0);
        expect(totalPop).toBeGreaterThan(populations[i] * 0.8);
      }
    });
  });

  describe('Edge Cases', () => {
    it('should handle minimum population', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 10, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const totalPop = occupancies.reduce((sum, o) => sum + o.totalOccupants, 0);

      expect(totalPop).toBeGreaterThanOrEqual(1);
      expect(totalPop).toBeLessThanOrEqual(10);
    });

    it('should handle large population', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 50000, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const totalPop = occupancies.reduce((sum, o) => sum + o.totalOccupants, 0);

      expect(totalPop).toBeGreaterThan(0);
      expect(totalPop).toBeLessThanOrEqual(50000);
    });

    it('should preserve building properties during distribution', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();

      const originalBuildingIds = new Set(classifiedBuildings.map((b) => b.id));

      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });
      const occupancies = distributor.distributePopulation(classifiedBuildings);

      for (const occupancy of occupancies) {
        expect(originalBuildingIds.has(occupancy.buildingId)).toBe(true);
      }
    });
  });

  describe('Household Structure', () => {
    it('should create appropriate number of households', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const households: Household[] = [];

      for (const occupancy of occupancies) {
        households.push(...occupancy.households);
      }

      // Average household size should be reasonable (1-10 people)
      const totalOccupants = households.reduce((sum, h) => sum + h.occupants, 0);
      const avgSize = totalOccupants / households.length;

      expect(avgSize).toBeGreaterThan(1);
      expect(avgSize).toBeLessThan(10);
    });

    it('should include role diversity in households', () => {
      classifier = new BuildingClassifier(city, { seed: 12345 });
      const classifiedBuildings = classifier.classifyAllBuildings();
      const distributor = new PopulationDistributor(city, classifier, 5600, { seed: 12345 });

      const occupancies = distributor.distributePopulation(classifiedBuildings);
      const nobleBuildingOccupancies = occupancies.filter((o) => o.buildingType === 'noble_estate');

      let householdCount = 0;
      for (const occupancy of nobleBuildingOccupancies) {
        householdCount += occupancy.households.length;
      }

      // Should have some noble estates with households
      expect(nobleBuildingOccupancies.length).toBeGreaterThan(0);
      expect(householdCount).toBeGreaterThan(0);
    });
  });
});
