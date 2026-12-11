/**
 * Society Generator Tests
 *
 * Tests for the main society generation orchestrator
 */

import { SocietyGenerator } from '../../src/generators/SocietyGenerator';

describe('SocietyGenerator', () => {
  let generator: SocietyGenerator;

  beforeEach(() => {
    generator = new SocietyGenerator({
      seed: 12345,
      populationSize: 100,
      conflictDensity: 50,
      economicComplexity: 50,
      hierarchyStrictness: 50,
      magicPresence: 50,
    });
  });

  describe('initialization', () => {
    it('should create a generator with default options', () => {
      const gen = new SocietyGenerator();
      expect(gen).toBeDefined();
    });

    it('should create a generator with custom options', () => {
      const gen = new SocietyGenerator({
        seed: 999,
        populationSize: 200,
        conflictDensity: 75,
      });
      expect(gen).toBeDefined();
    });

    it('should use seeded random for reproducibility', () => {
      const gen1 = new SocietyGenerator({ seed: 42 });
      const gen2 = new SocietyGenerator({ seed: 42 });

      const society1 = gen1.generate('Test Kingdom');
      const society2 = gen2.generate('Test Kingdom');

      // Same seed should produce same society name
      expect(society1.name).toBe(society2.name);
      expect(society1.seed).toBe(society2.seed);
    });
  });

  describe('society generation', () => {
    it('should generate a valid society', () => {
      const society = generator.generate('My Society');

      expect(society).toBeDefined();
      expect(society.id).toBeDefined();
      expect(society.name).toBe('My Society');
      expect(society.seed).toBe(12345);
      expect(society.version).toBe('1.0');
      expect(society.generatedAt).toBeInstanceOf(Date);
    });

    it('should generate a society with default name when not provided', () => {
      const society = generator.generate();

      expect(society.name).toBeDefined();
      expect(society.name.length).toBeGreaterThan(0);
    });

    it('should generate a society with all required components', () => {
      const society = generator.generate('Test Society');

      expect(society.factions).toBeDefined();
      expect(Array.isArray(society.factions)).toBe(true);

      expect(society.npcs).toBeDefined();
      expect(Array.isArray(society.npcs)).toBe(true);

      expect(society.economy).toBeDefined();
      expect(society.economy.gdp).toBeDefined();
      expect(society.economy.economicStability).toBeDefined();

      expect(society.hierarchy).toBeDefined();
      expect(society.hierarchy.classes).toBeDefined();
      expect(society.hierarchy.mobilityRate).toBeDefined();

      expect(society.culture).toBeDefined();
      expect(society.culture.name).toBeDefined();
      expect(society.culture.values).toBeDefined();

      expect(society.conflicts).toBeDefined();
      expect(Array.isArray(society.conflicts)).toBe(true);
    });

    it('should generate society with valid ID format', () => {
      const society = generator.generate();

      expect(society.id).toMatch(/^society_/);
      expect(society.cityId).toMatch(/^city_/);
    });
  });

  describe('report generation', () => {
    it('should generate a report for a society', () => {
      const society = generator.generate('Report Test');
      const report = generator.generateReport(society);

      expect(report).toBeDefined();
      expect(report.societyId).toBe(society.id);
      expect(report.generatedAt).toBeInstanceOf(Date);
      expect(report.statistics).toBeDefined();
      expect(report.warnings).toBeDefined();
      expect(report.metadata).toBeDefined();
    });

    it('report should contain basic statistics', () => {
      const society = generator.generate();
      const report = generator.generateReport(society);

      expect(report.statistics.npcCount).toBe(society.npcs.length);
      expect(report.statistics.factionCount).toBe(society.factions.length);
      expect(report.statistics.conflictCount).toBe(society.conflicts.length);
      expect(report.statistics.economicStability).toBe(society.economy.economicStability);
    });

    it('should include generation options in metadata', () => {
      const society = generator.generate();
      const report = generator.generateReport(society);

      expect(report.metadata.seed).toBe(12345);
      const metadata = report.metadata as Record<string, unknown>;
      expect(metadata.generationOptions).toBeDefined();
      const opts = metadata.generationOptions as Record<string, unknown>;
      expect(opts.populationSize).toBe(100);
      expect(opts.conflictDensity).toBe(50);
    });
  });

  describe('society naming', () => {
    it('should generate realistic fantasy names', () => {
      const names = new Set<string>();

      for (let i = 0; i < 20; i++) {
        const gen = new SocietyGenerator({ seed: 1000 + i });
        const society = gen.generate();
        names.add(society.name);
      }

      // Should have variety in names
      expect(names.size).toBeGreaterThan(1);

      // All names should be non-empty strings
      names.forEach((name) => {
        expect(typeof name).toBe('string');
        expect(name.length).toBeGreaterThan(0);
      });
    });
  });

  describe('economy generation', () => {
    it('should generate valid economy data', () => {
      const society = generator.generate();
      const economy = society.economy;

      expect(economy.gdp).toBeGreaterThan(0);
      expect(economy.economicStability).toBeGreaterThanOrEqual(0);
      expect(economy.economicStability).toBeLessThanOrEqual(100);
      expect(economy.gdpPerCapita).toBeGreaterThan(0);
    });

    it('should generate valid wealth distribution', () => {
      const society = generator.generate();
      const wealth = society.economy.wealth;

      expect(wealth.gini).toBeGreaterThanOrEqual(0);
      expect(wealth.gini).toBeLessThanOrEqual(100);

      // Percentages should sum to 100
      const total = wealth.upperClass + wealth.middleClass + wealth.lowerClass + wealth.poverty;
      expect(total).toBe(100);
    });
  });

  describe('hierarchy generation', () => {
    it('should generate valid hierarchy data', () => {
      const society = generator.generate();
      const hierarchy = society.hierarchy;

      expect(hierarchy.classes).toBeDefined();
      expect(hierarchy.powerStructure).toBeDefined();
      expect(hierarchy.statusSystem).toBeDefined();
      expect(hierarchy.mobilityRate).toBeGreaterThanOrEqual(0);
      expect(hierarchy.mobilityRate).toBeLessThanOrEqual(100);
    });
  });

  describe('culture generation', () => {
    it('should generate valid culture data', () => {
      const society = generator.generate();
      const culture = society.culture;

      expect(culture.name).toBeDefined();
      expect(culture.name.length).toBeGreaterThan(0);
      expect(culture.values).toBeDefined();
      expect(culture.traditions).toBeDefined();
      expect(culture.languages).toBeDefined();
      expect(culture.languages.length).toBeGreaterThan(0);

      expect(culture.progressiveness).toBeGreaterThanOrEqual(0);
      expect(culture.progressiveness).toBeLessThanOrEqual(100);
      expect(culture.materialism).toBeGreaterThanOrEqual(0);
      expect(culture.materialism).toBeLessThanOrEqual(100);
      expect(culture.collectivism).toBeGreaterThanOrEqual(0);
      expect(culture.collectivism).toBeLessThanOrEqual(100);
      expect(culture.militarism).toBeGreaterThanOrEqual(0);
      expect(culture.militarism).toBeLessThanOrEqual(100);
    });
  });

  describe('society model integration', () => {
    it('should generate a valid society model', () => {
      const society = generator.generate('Model Test');

      // Should have required fields
      expect(society.id).toBeDefined();
      expect(society.name).toBeDefined();
      expect(society.cityId).toBeDefined();
      expect(society.seed).toBeDefined();
      expect(society.version).toBeDefined();
      expect(society.generatedAt).toBeDefined();

      // Should have all components
      expect(society.factions).toBeDefined();
      expect(society.npcs).toBeDefined();
      expect(society.economy).toBeDefined();
      expect(society.hierarchy).toBeDefined();
      expect(society.culture).toBeDefined();
      expect(society.conflicts).toBeDefined();
    });
  });

  describe('error handling', () => {
    it('should handle edge cases gracefully', () => {
      const gen1 = new SocietyGenerator({ populationSize: 0 });
      const society1 = gen1.generate();
      expect(society1).toBeDefined();

      const gen2 = new SocietyGenerator({ conflictDensity: 100 });
      const society2 = gen2.generate();
      expect(society2).toBeDefined();

      const gen3 = new SocietyGenerator({ magicPresence: 0 });
      const society3 = gen3.generate();
      expect(society3).toBeDefined();
    });
  });
});
