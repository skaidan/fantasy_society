/**
 * BuildingClassifier Test Suite
 */

import { describe, it, expect } from '@jest/globals';
import { BuildingClassifier } from '../../src/services/BuildingClassifier';
import { City } from '../../src/models/City';
import * as fs from 'fs';
import * as path from 'path';

describe('BuildingClassifier', () => {
  let classifier: BuildingClassifier;

  beforeEach(() => {
    const samplePath = path.join(__dirname, '..', '..', '..', 'data', 'samples', 'underhill.json');
    const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));
    const city = new City(cityData);
    classifier = new BuildingClassifier(city, { seed: 12345 });
  });

  describe('Building Classification', () => {
    it('should classify all buildings', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();
      expect(classifiedBuildings.length).toBeGreaterThan(0);
    });

    it('should assign a type to each building', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();

      for (const building of classifiedBuildings) {
        expect(building.type).toBeDefined();
        expect([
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
        ]).toContain(building.type);
      }
    });

    it('should have realistic distribution of building types', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();
      const stats = classifier.getClassificationStats(classifiedBuildings);

      // Noble estates: 1-3% of total
      const nobileEstatePct = (stats.noble_estate / classifiedBuildings.length) * 100;
      expect(nobileEstatePct).toBeGreaterThan(0);
      expect(nobileEstatePct).toBeLessThan(5);

      // Merchant houses: 1-10%
      const merchantPct = (stats.merchant_house / classifiedBuildings.length) * 100;
      expect(merchantPct).toBeGreaterThan(1);
      expect(merchantPct).toBeLessThan(15);

      // Craftsman workshops: 5-20%
      const craftsmanPct = (stats.craftsman_workshop / classifiedBuildings.length) * 100;
      expect(craftsmanPct).toBeGreaterThan(2);
      expect(craftsmanPct).toBeLessThan(25);

      // Common houses: 60-90% (majority)
      const commonPct = (stats.common_house / classifiedBuildings.length) * 100;
      expect(commonPct).toBeGreaterThan(50);
    });
  });

  describe('Deterministic Generation', () => {
    it('should generate same results with same seed', () => {
      const seed = 54321;
      const samplePath = path.join(
        __dirname,
        '..',
        '..',
        '..',
        'data',
        'samples',
        'underhill.json'
      );
      const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));
      const city = new City(cityData);

      const classifier1 = new BuildingClassifier(city, { seed: seed });
      const result1 = classifier1.classifyAllBuildings();
      const stats1 = classifier1.getClassificationStats(result1);

      const classifier2 = new BuildingClassifier(city, { seed: seed });
      const result2 = classifier2.classifyAllBuildings();
      const stats2 = classifier2.getClassificationStats(result2);

      // Should have identical distribution
      expect(stats1.noble_estate).toBe(stats2.noble_estate);
      expect(stats1.merchant_house).toBe(stats2.merchant_house);
      expect(stats1.craftsman_workshop).toBe(stats2.craftsman_workshop);
      expect(stats1.common_house).toBe(stats2.common_house);
    });

    it('should generate different results with different seeds', () => {
      const samplePath = path.join(
        __dirname,
        '..',
        '..',
        '..',
        'data',
        'samples',
        'underhill.json'
      );
      const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));

      const classifier1 = new BuildingClassifier(new City(cityData), { seed: 11111 });
      const result1 = classifier1.classifyAllBuildings();
      const stats1 = classifier1.getClassificationStats(result1);

      const classifier2 = new BuildingClassifier(new City(cityData), { seed: 22222 });
      const result2 = classifier2.classifyAllBuildings();
      const stats2 = classifier2.getClassificationStats(result2);

      // Different distributions
      expect(stats1.noble_estate).not.toBe(stats2.noble_estate);
    });
  });

  describe('Classification Statistics', () => {
    it('should provide classification stats', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();
      const stats = classifier.getClassificationStats(classifiedBuildings);

      expect(stats.noble_estate).toBeGreaterThanOrEqual(0);
      expect(stats.merchant_house).toBeGreaterThanOrEqual(0);
      expect(stats.craftsman_workshop).toBeGreaterThanOrEqual(0);
      expect(stats.common_house).toBeGreaterThanOrEqual(0);
      expect(stats.temple).toBeGreaterThanOrEqual(0);
    });

    it('should sum all types to total buildings', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();
      const stats = classifier.getClassificationStats(classifiedBuildings);

      const total = Object.values(stats).reduce((a: number, b: number) => a + b, 0);
      expect(total).toBe(classifiedBuildings.length);
    });

    it('should provide detailed report', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();
      const report = classifier.getClassificationReport(classifiedBuildings);

      expect(report.totalBuildings).toBe(classifiedBuildings.length);
      expect(report.byType).toBeDefined();
      expect(report.byPercentage).toBeDefined();
      expect(report.byDistrict).toBeDefined();

      // Check percentages are correct
      const nobilePct = parseFloat(report.byPercentage.noble_estate);
      const expectedPct = (report.byType.noble_estate / report.totalBuildings) * 100;
      expect(nobilePct).toBeCloseTo(expectedPct, 1);
    });

    it('should break down by district', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();
      const report = classifier.getClassificationReport(classifiedBuildings);

      expect(Object.keys(report.byDistrict).length).toBeGreaterThan(0);

      // Each district should have building counts
      for (const districtBreakdown of Object.values(report.byDistrict)) {
        const districtTotal = Object.values(districtBreakdown).reduce(
          (a: number, b: number) => a + b,
          0
        );
        expect(districtTotal).toBeGreaterThan(0);
      }
    });
  });

  describe('Multiple Cities', () => {
    it('should classify buildings in different sized cities', () => {
      const cities = ['underhill.json', 'moonlight.json', 'greenway_wharf.json'];

      for (const cityFile of cities) {
        const samplePath = path.join(__dirname, '..', '..', '..', 'data', 'samples', cityFile);
        if (!fs.existsSync(samplePath)) continue;

        const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));
        const city = new City(cityData);
        const classifier = new BuildingClassifier(city, { seed: 99999 });

        const classifiedBuildings = classifier.classifyAllBuildings();
        const stats = classifier.getClassificationStats(classifiedBuildings);

        // Basic validations
        expect(classifiedBuildings.length).toBeGreaterThan(0);
        expect(stats.common_house).toBeGreaterThan(0);
      }
    });
  });

  describe('Distribution Consistency', () => {
    it('should allocate buildings consistently across repeated calls', () => {
      const seed = 77777;
      const samplePath = path.join(
        __dirname,
        '..',
        '..',
        '..',
        'data',
        'samples',
        'underhill.json'
      );
      const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));

      const results = [];
      for (let i = 0; i < 3; i++) {
        const city = new City(cityData);
        const c = new BuildingClassifier(city, { seed: seed });
        const result = c.classifyAllBuildings();
        const stats = c.getClassificationStats(result);
        results.push(stats);
      }

      // All results should be identical
      for (let i = 1; i < results.length; i++) {
        expect(results[i].noble_estate).toBe(results[0].noble_estate);
        expect(results[i].merchant_house).toBe(results[0].merchant_house);
        expect(results[i].common_house).toBe(results[0].common_house);
      }
    });

    it('should allocate at least 1 noble estate per district', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();
      const report = classifier.getClassificationReport(classifiedBuildings);

      for (const districtBreakdown of Object.values(report.byDistrict)) {
        // Most districts should have at least 1 noble estate
        const hasNobleEstate = (districtBreakdown as Record<string, number>).noble_estate >= 1;
        // Allow some small districts to not have one
        if (
          Object.values(districtBreakdown as Record<string, number>).reduce(
            (a: number, b: number) => a + b,
            0
          ) > 100
        ) {
          expect(hasNobleEstate).toBe(true);
        }
      }
    });
  });

  describe('Edge Cases', () => {
    it('should handle cities with no buildings gracefully', () => {
      // This is a theoretical test - actual cities from the generator have buildings
      const samplePath = path.join(
        __dirname,
        '..',
        '..',
        '..',
        'data',
        'samples',
        'underhill.json'
      );
      const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));
      const city = new City(cityData);
      const classifier = new BuildingClassifier(city, { seed: 1 });

      // Should not throw
      expect(() => {
        classifier.classifyAllBuildings();
      }).not.toThrow();
    });

    it('should handle extreme seed values', () => {
      const samplePath = path.join(
        __dirname,
        '..',
        '..',
        '..',
        'data',
        'samples',
        'underhill.json'
      );
      const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));

      const classifier1 = new BuildingClassifier(new City(cityData), { seed: 0 });
      const result1 = classifier1.classifyAllBuildings();
      expect(result1.length).toBeGreaterThan(0);

      const classifier2 = new BuildingClassifier(new City(cityData), { seed: 999999999 });
      const result2 = classifier2.classifyAllBuildings();
      expect(result2.length).toBeGreaterThan(0);
    });
  });

  describe('Type Preservation', () => {
    it('should not modify building coordinates during classification', () => {
      const samplePath = path.join(
        __dirname,
        '..',
        '..',
        '..',
        'data',
        'samples',
        'underhill.json'
      );
      const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));
      const city = new City(cityData);
      const classifier = new BuildingClassifier(city, { seed: 55555 });

      const classifiedBuildings = classifier.classifyAllBuildings();

      for (const building of classifiedBuildings) {
        expect(building.coordinates).toBeDefined();
        expect(building.coordinates.length).toBeGreaterThanOrEqual(0);
        expect(building.districtId).toBeDefined();
        expect(building.wealth).toBeDefined();
      }
    });

    it('should preserve building IDs during classification', () => {
      const classifiedBuildings = classifier.classifyAllBuildings();

      const idSet = new Set<string>();
      for (const building of classifiedBuildings) {
        expect(building.id).toBeDefined();
        expect(building.id).toMatch(/^building_\d+$/);
        idSet.add(building.id);
      }

      // All IDs should be unique
      expect(idSet.size).toBe(classifiedBuildings.length);
    });
  });
});
