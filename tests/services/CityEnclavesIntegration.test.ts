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
      
      // Different seeds are likely but not guaranteed
      // Just verify they are numbers
      expect(typeof seed1).toBe('number');
      expect(typeof seed2).toBe('number');
    });
  });

  describe('generateCityEnclaves', () => {
    beforeEach(() => {
      integration = new CityEnclavesIntegration(city, 42);
    });

    it('should generate city-enclaves mapping', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      expect(mapping).toBeDefined();
      expect(mapping.cityName).toBe('Underhill');
      expect(mapping.enclaves).toHaveLength(5);
      expect(mapping.totalPopulation).toBeGreaterThan(0);
      expect(mapping.createdAt).toBeInstanceOf(Date);
      expect(mapping.seed).toBe(42);
    });

    it('should create enclaves with required properties', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      mapping.enclaves.forEach(enclave => {
        expect(enclave.id).toBeDefined();
        expect(enclave.name).toBeDefined();
        expect(enclave.type).toBeDefined();
        expect(enclave.population).toBeGreaterThan(0);
        expect(enclave.features).toBeDefined();
        expect(enclave.connections).toBeInstanceOf(Array);
      });
    });

    it('should distribute population correctly', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      const actualTotal = mapping.enclaves.reduce((sum, e) => sum + e.population, 0);
      expect(actualTotal).toBe(mapping.totalPopulation);
    });

    it('should populate first enclave as main settlement', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      // First enclave should typically be larger
      const firstPopulation = mapping.enclaves[0].population;
      const otherAverage = mapping.enclaves
        .slice(1)
        .reduce((sum, e) => sum + e.population, 0) / (mapping.enclaves.length - 1);
      
      expect(firstPopulation).toBeGreaterThanOrEqual(otherAverage * 0.5);
    });
  });

  describe('enclave features', () => {
    beforeEach(() => {
      integration = new CityEnclavesIntegration(city, 42);
    });

    it('should generate features based on population', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      mapping.enclaves.forEach(enclave => {
        const features = enclave.features;
        
        expect(typeof features.hasMarket).toBe('boolean');
        expect(typeof features.hasTemple).toBe('boolean');
        expect(typeof features.hasGuild).toBe('boolean');
        expect(typeof features.hasInn).toBe('boolean');
        expect(typeof features.hasGuard).toBe('boolean');
        expect(['poor', 'moderate', 'wealthy']).toContain(features.prosperity);
        expect(features.culture).toBeDefined();
        expect(['independent', 'vassal', 'mercenary']).toContain(features.governmentType);
      });
    });

    it('wealthy enclaves should have more features', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      const wealthyEnclave = mapping.enclaves.find(e => e.features.prosperity === 'wealthy');
      const poorEnclave = mapping.enclaves.find(e => e.features.prosperity === 'poor');
      
      if (wealthyEnclave && poorEnclave) {
        const wealthyFeatures = Object.values(wealthyEnclave.features)
          .filter(v => typeof v === 'boolean' && v === true).length;
        const poorFeatures = Object.values(poorEnclave.features)
          .filter(v => typeof v === 'boolean' && v === true).length;
        
        expect(wealthyFeatures).toBeGreaterThanOrEqual(poorFeatures);
      }
    });
  });

  describe('enclave connections', () => {
    beforeEach(() => {
      integration = new CityEnclavesIntegration(city, 42);
    });

    it('should create connections between adjacent enclaves', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      
      // First enclave should connect to second
      expect(mapping.enclaves[0].connections).toContain(mapping.enclaves[1].id);
      
      // Middle enclaves should connect to both neighbors
      if (mapping.enclaves.length > 2) {
        const middle = mapping.enclaves[1];
        expect(middle.connections).toContain(mapping.enclaves[0].id);
        expect(middle.connections).toContain(mapping.enclaves[2].id);
      }
    });

    it('should not have invalid connections', () => {
      const mapping = integration.generateCityEnclaves('Underhill');
      const enclaveIds = new Set(mapping.enclaves.map(e => e.id));
      
      mapping.enclaves.forEach(enclave => {
        enclave.connections.forEach(connectionId => {
          expect(enclaveIds.has(connectionId)).toBe(true);
        });
      });
    });
  });

  describe('deterministic generation', () => {
    it('should produce identical results with same seed', () => {
      const seed = 999;
      
      const int1 = new CityEnclavesIntegration(city, seed);
      const mapping1 = int1.generateCityEnclaves('Underhill');
      
      const int2 = new CityEnclavesIntegration(city, seed);
      const mapping2 = int2.generateCityEnclaves('Underhill');
      
      expect(mapping1.enclaves.length).toBe(mapping2.enclaves.length);
      expect(mapping1.totalPopulation).toBe(mapping2.totalPopulation);
      
      mapping1.enclaves.forEach((enclave, index) => {
        expect(enclave.population).toBe(mapping2.enclaves[index].population);
      });
    });

    it('should produce different results with different seeds', () => {
      const int1 = new CityEnclavesIntegration(city, 111);
      const mapping1 = int1.generateCityEnclaves('Underhill');
      
      const int2 = new CityEnclavesIntegration(city, 222);
      const mapping2 = int2.generateCityEnclaves('Underhill');
      
      // At least some enclaves should have different populations
      const different = mapping1.enclaves.some((e, i) => 
        e.population !== mapping2.enclaves[i].population
      );
      expect(different).toBe(true);
    });
  });

  describe('multiple city samples', () => {
    it('should work with different city samples', () => {
      const samples = ['underhill.json', 'moonlight.json', 'greenway_wharf.json'];
      
      samples.forEach(sampleFile => {
        const cityPath = path.join(__dirname, `../../samples/${sampleFile}`);
        if (fs.existsSync(cityPath)) {
          const cityData = JSON.parse(fs.readFileSync(cityPath, 'utf-8')) as CityExport;
          const testCity = new City(cityData);
          const int = new CityEnclavesIntegration(testCity, 42);
          const mapping = int.generateCityEnclaves(sampleFile.replace('.json', ''));
          
          expect(mapping).toBeDefined();
          expect(mapping.enclaves.length).toBe(5);
          expect(mapping.totalPopulation).toBeGreaterThan(0);
        }
      });
    });
  });
});
