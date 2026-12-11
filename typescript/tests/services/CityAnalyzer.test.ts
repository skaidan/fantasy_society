/**
 * CityAnalyzer Test Suite
 */

import { describe, it, expect } from '@jest/globals';
import { City } from '../../src/models/City';
import { CityAnalyzer } from '../../src/services/CityAnalyzer';
import { District, Building } from '../../src/types/city-config.types';
import * as fs from 'fs';
import * as path from 'path';

describe('CityAnalyzer', () => {
  let analyzer: CityAnalyzer;

  beforeEach(() => {
    // Load a sample city
    const samplePath = path.join(__dirname, '..', '..', '..', 'data', 'samples', 'underhill.json');
    const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));
    const city = new City(cityData);
    analyzer = new CityAnalyzer(city);
  });

  describe('District Extraction', () => {
    it('should extract all districts from city', () => {
      const districts = analyzer.getDistricts();
      expect(districts.length).toBeGreaterThan(0);
    });

    it('should include district metadata', () => {
      const districts = analyzer.getDistricts();
      const district = districts[0];

      expect(district.id).toBeDefined();
      expect(district.name).toBeDefined();
      expect(district.wealth).toBeDefined();
      expect(district.type).toBeDefined();
      expect(district.centerLon).toBeDefined();
      expect(district.centerLat).toBeDefined();
      expect(district.boundaries).toBeDefined();
      expect(Array.isArray(district.boundaries)).toBe(true);
    });

    it('should have valid polygon boundaries', () => {
      const districts = analyzer.getDistricts();
      for (const district of districts) {
        expect(Array.isArray(district.boundaries)).toBe(true);
        expect(district.boundaries.length).toBeGreaterThanOrEqual(3);

        // Check coordinate pairs
        for (const coord of district.boundaries) {
          expect(Array.isArray(coord)).toBe(true);
          expect(coord.length).toBe(2);
          expect(typeof coord[0]).toBe('number');
          expect(typeof coord[1]).toBe('number');
        }
      }
    });
  });

  describe('Building Extraction', () => {
    it('should extract all buildings from city', () => {
      const buildings = analyzer.getBuildings();
      expect(buildings.length).toBeGreaterThan(0);
    });

    it('should include building metadata', () => {
      const buildings = analyzer.getBuildings();
      const building = buildings[0];

      expect(building.id).toBeDefined();
      expect(building.coordinates).toBeDefined();
      expect(building.type).toBeDefined();
      expect(building.districtId).toBeDefined();
      expect(building.wealth).toBeDefined();
      expect(building.condition).toBeDefined();
      expect(building.area).toBeGreaterThanOrEqual(0);
    });

    it('should assign buildings to districts', () => {
      const buildings = analyzer.getBuildings();
      const districts = analyzer.getDistricts();

      let assignedCount = 0;
      for (const building of buildings) {
        if (building.districtId && districts.some((d: District) => d.id === building.districtId)) {
          assignedCount++;
        }
      }

      // Should assign most buildings to districts
      expect(assignedCount).toBeGreaterThan(buildings.length * 0.8);
    });

    it('should calculate building area', () => {
      const buildings = analyzer.getBuildings();
      const buildingsWithArea = buildings.filter((b: Building) => b.area > 0);

      expect(buildingsWithArea.length).toBeGreaterThan(0);
    });
  });

  describe('Building Distribution Analysis', () => {
    it('should analyze building distribution', () => {
      const distribution = analyzer.analyzeBuildingDistribution();

      expect(distribution.totalBuildings).toBeGreaterThan(0);
      expect(distribution.buildingsByType).toBeDefined();
      expect(distribution.buildingsByDistrict).toBeDefined();
      expect(distribution.averageBuildingArea).toBeGreaterThanOrEqual(0);
    });

    it('should count buildings by type', () => {
      const distribution = analyzer.analyzeBuildingDistribution();
      const totalByType = Object.values(distribution.buildingsByType).reduce(
        (a: number, b: number) => a + b,
        0
      );

      expect(totalByType).toBe(distribution.totalBuildings);
    });

    it('should count buildings by district', () => {
      const distribution = analyzer.analyzeBuildingDistribution();
      const totalByDistrict = Object.values(distribution.buildingsByDistrict).reduce(
        (a: number, b: number) => a + b,
        0
      );

      expect(totalByDistrict).toBeGreaterThanOrEqual(distribution.totalBuildings * 0.8);
    });
  });

  describe('City Structure Analysis', () => {
    it('should analyze overall city structure', () => {
      const structure = analyzer.analyzeCityStructure();

      expect(structure.districtCount).toBeGreaterThan(0);
      expect(structure.buildingCount).toBeGreaterThan(0);
      expect(structure.averageBuildingsPerDistrict).toBeGreaterThan(0);
      expect(structure.distribution).toBeDefined();
      expect(structure.metadata).toBeDefined();
    });

    it('should calculate average buildings per district correctly', () => {
      const structure = analyzer.analyzeCityStructure();
      const expected = structure.buildingCount / structure.districtCount;

      expect(structure.averageBuildingsPerDistrict).toBeCloseTo(expected, 1);
    });
  });

  describe('Multiple Cities', () => {
    it('should handle different city sizes', () => {
      const cities = ['underhill.json', 'moonlight.json', 'greenway_wharf.json'];

      for (const cityFile of cities) {
        const samplePath = path.join(__dirname, '..', '..', '..', 'data', 'samples', cityFile);
        if (!fs.existsSync(samplePath)) continue;

        const cityData = JSON.parse(fs.readFileSync(samplePath, 'utf-8'));
        const city = new City(cityData);
        const analyzer = new CityAnalyzer(city);

        const districts = analyzer.getDistricts();
        const buildings = analyzer.getBuildings();

        expect(districts.length).toBeGreaterThan(0);
        expect(buildings.length).toBeGreaterThan(0);
      }
    });
  });
});
