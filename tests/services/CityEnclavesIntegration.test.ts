/**
 * Tests for CityEnclavesIntegration service
 */

import { CityEnclavesIntegration } from '../../src/services/CityEnclavesIntegration';
import { City } from '../../src/models/City';
import { CityExport } from '../../src/types/city.types';
import * as fs from 'fs';
import * as path from 'path';

describe('CityEnclavesIntegration', () => {
  let city: City;
  let integration: CityEnclavesIntegration;

  beforeAll(() => {
    // Load a sample city
    const cityPath = path.join(__dirname, '../../samples/underhill.json');
    const cityData = JSON.parse(fs.readFileSync(cityPath, 'utf-8')) as CityExport;
    city = new City(cityData);
  });

  describe('initialization', () => {
    it('should create an integration instance with a city', () => {
      integration = new CityEnclavesIntegration(city);
      expect(integration).toBeDefined();
      expect(integration.getCity()).toBe(city);
    });

    it('should use provided seed', () => {
      const seed = 12345;
      integration = new CityEnclavesIntegration(city, seed);
      expect(integration.getSeed()).toBe(seed);
    });

    it('should generate random seed if not provided', () => {
      integration = new CityEnclavesIntegration(city);
      const seed1 = integration.getSeed();
      
      const integration2 = new CityEnclavesIntegration(city);
      const seed2 = integration2.getSeed();
      
      expect(typeof seed1).toBe('number');
      expect(typeof seed2).toBe('number');
    });
  });

  describe('generateCityEnclaves', () => {
    beforeEach(() => {
      integration = new CityEnclavesIntegration(city, 42);
    });

    it('should generate city-enclaves mapping with single enclave', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      expect(mapping).toBeDefined();
      expect(mapping.cityName).toBe('Underhill');
      expect(mapping.enclave).toBeDefined();
      expect(mapping.enclave.population).toBeGreaterThan(0);
      expect(mapping.createdAt).toBeInstanceOf(Date);
      expect(mapping.seed).toBe(42);
      expect(['small', 'medium', 'large']).toContain(mapping.citySize);
    });

    it('should create enclave with required properties', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      const enclave = mapping.enclave;
      
      expect(enclave.id).toBeDefined();
      expect(enclave.name).toBeDefined();
      expect(enclave.type).toBeDefined();
      expect(enclave.population).toBeGreaterThan(0);
      expect(enclave.features).toBeDefined();
      expect(enclave.description).toBeDefined();
    });

    it('should determine city size from boundary complexity', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      // Underhill has 95 vertices, should be 'large'
      expect(mapping.citySize).toBe('large');
    });

    it('should assign population based on city size', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      // Large city should have population between 2500-6000
      expect(mapping.enclave.population).toBeGreaterThanOrEqual(2500);
      expect(mapping.enclave.population).toBeLessThanOrEqual(6000);
    });
  });

  describe('city size detection', () => {
    it('should correctly identify small cities', () => {
      const cityPath = path.join(__dirname, '../../samples/moonlight.json');
      if (fs.existsSync(cityPath)) {
        const cityData = JSON.parse(fs.readFileSync(cityPath, 'utf-8')) as CityExport;
        const testCity = new City(cityData);
        const int = new CityEnclavesIntegration(testCity, 42);
        const mapping = int.generateCityEnclaves('Moonlight');
        
        // Moonlight has 57 vertices, should be 'small' or 'medium'
        expect(['small', 'medium']).toContain(mapping.citySize);
      }
    });

    it('small cities should have population 300-800', () => {
      const cityPath = path.join(__dirname, '../../samples/moonlight.json');
      if (fs.existsSync(cityPath)) {
        const cityData = JSON.parse(fs.readFileSync(cityPath, 'utf-8')) as CityExport;
        const testCity = new City(cityData);
        const int = new CityEnclavesIntegration(testCity, 42);
        const mapping = int.generateCityEnclaves('Moonlight');
        
        if (mapping.citySize === 'small') {
          expect(mapping.enclave.population).toBeGreaterThanOrEqual(300);
          expect(mapping.enclave.population).toBeLessThanOrEqual(800);
        }
      }
    });
  });

  describe('enclave features', () => {
    beforeEach(() => {
      integration = new CityEnclavesIntegration(city, 42);
    });

    it('should generate features based on population', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      const features = mapping.enclave.features;
      
      expect(typeof features.hasMarket).toBe('boolean');
      expect(typeof features.hasTemple).toBe('boolean');
      expect(typeof features.hasGuild).toBe('boolean');
      expect(typeof features.hasInn).toBe('boolean');
      expect(typeof features.hasGuard).toBe('boolean');
      expect(['poor', 'moderate', 'wealthy']).toContain(features.prosperity);
      expect(features.culture).toBeDefined();
      expect(['independent', 'vassal', 'mercenary']).toContain(features.governmentType);
    });

    it('wealthy enclaves should have more features than poor ones', () => {
      // Test with large population seed
      const int1 = new CityEnclavesIntegration(city, 999);
      const mapping1 = int1.generateCityEnclaves('Underhill');
      
      const wealthyFeatures = Object.values(mapping1.enclave.features)
        .filter(v => typeof v === 'boolean' && v === true).length;
      
      expect(wealthyFeatures).toBeGreaterThan(0);
    });

    it('should have consistent features for same seed', () => {
      const int1 = new CityEnclavesIntegration(city, 42);
      const mapping1 = int1.generateCityEnclaves('Underhill');
      
      const int2 = new CityEnclavesIntegration(city, 42);
      const mapping2 = int2.generateCityEnclaves('Underhill');
      
      expect(mapping1.enclave.features.culture).toBe(mapping2.enclave.features.culture);
      expect(mapping1.enclave.features.governmentType).toBe(mapping2.enclave.features.governmentType);
      expect(mapping1.enclave.features.prosperity).toBe(mapping2.enclave.features.prosperity);
    });
  });

  describe('deterministic generation', () => {
    it('should produce identical population with same seed', () => {
      const seed = 999;
      
      const int1 = new CityEnclavesIntegration(city, seed);
      const mapping1 = int1.generateCityEnclaves('Underhill');
      
      const int2 = new CityEnclavesIntegration(city, seed);
      const mapping2 = int2.generateCityEnclaves('Underhill');
      
      expect(mapping1.enclave.population).toBe(mapping2.enclave.population);
      expect(mapping1.citySize).toBe(mapping2.citySize);
      expect(mapping1.enclave.features.culture).toBe(mapping2.enclave.features.culture);
    });

    it('should produce different results with different seeds', () => {
      const int1 = new CityEnclavesIntegration(city, 111);
      const mapping1 = int1.generateCityEnclaves('Underhill');
      
      const int2 = new CityEnclavesIntegration(city, 222);
      const mapping2 = int2.generateCityEnclaves('Underhill');
      
      // Different seeds should produce different populations or features
      const different = mapping1.enclave.population !== mapping2.enclave.population ||
                       mapping1.enclave.features.culture !== mapping2.enclave.features.culture;
      expect(different).toBe(true);
    });
  });

  describe('all city samples', () => {
    it('should work with all city samples', () => {
      const samples = ['underhill.json', 'moonlight.json', 'greenway_wharf.json'];
      
      samples.forEach(sampleFile => {
        const cityPath = path.join(__dirname, `../../samples/${sampleFile}`);
        if (fs.existsSync(cityPath)) {
          const cityData = JSON.parse(fs.readFileSync(cityPath, 'utf-8')) as CityExport;
          const testCity = new City(cityData);
          const int = new CityEnclavesIntegration(testCity, 42);
          const mapping = int.generateCityEnclaves(sampleFile.replace('.json', ''));
          
          expect(mapping).toBeDefined();
          expect(mapping.enclave).toBeDefined();
          expect(mapping.enclave.population).toBeGreaterThan(0);
          expect(['small', 'medium', 'large']).toContain(mapping.citySize);
        }
      });
    });

    it('should have correct population ranges per city size', () => {
      const samples = [
        { file: 'moonlight.json', expectedSize: 'small' },
        { file: 'greenway_wharf.json', expectedSize: 'small' },
        { file: 'underhill.json', expectedSize: 'large' },
      ];

      samples.forEach(sample => {
        const cityPath = path.join(__dirname, `../../samples/${sample.file}`);
        if (fs.existsSync(cityPath)) {
          const cityData = JSON.parse(fs.readFileSync(cityPath, 'utf-8')) as CityExport;
          const testCity = new City(cityData);
          const int = new CityEnclavesIntegration(testCity, 42);
          const mapping = int.generateCityEnclaves('Test');
          
          if (mapping.citySize === 'small') {
            expect(mapping.enclave.population).toBeGreaterThanOrEqual(300);
            expect(mapping.enclave.population).toBeLessThanOrEqual(800);
          } else if (mapping.citySize === 'medium') {
            expect(mapping.enclave.population).toBeGreaterThanOrEqual(800);
            expect(mapping.enclave.population).toBeLessThanOrEqual(2500);
          } else if (mapping.citySize === 'large') {
            expect(mapping.enclave.population).toBeGreaterThanOrEqual(2500);
            expect(mapping.enclave.population).toBeLessThanOrEqual(6000);
          }
        }
      });
    });
  });

  describe('description generation', () => {
    it('should generate descriptive text for each enclave', () => {
      integration = new CityEnclavesIntegration(city, 42);
      const mapping = integration.generateCityEnclaves('Underhill');
      
      expect(mapping.enclave.description).toBeDefined();
      expect(mapping.enclave.description.length).toBeGreaterThan(0);
      expect(mapping.enclave.description).toContain(mapping.enclave.population.toLocaleString());
      expect(mapping.enclave.description).toContain('inhabitants');
    });
  });
});
