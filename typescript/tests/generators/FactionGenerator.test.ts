/**
 * Faction Generator Tests
 */

import { FactionGenerator } from '../../src/generators/FactionGenerator';

describe('FactionGenerator', () => {
  let generator: FactionGenerator;

  beforeEach(() => {
    generator = new FactionGenerator(42);
  });

  describe('initialization', () => {
    it('should create a generator with seed', () => {
      const gen = new FactionGenerator(12345);
      expect(gen).toBeDefined();
    });

    it('should create a generator with default seed', () => {
      const gen = new FactionGenerator();
      expect(gen).toBeDefined();
    });
  });

  describe('faction generation', () => {
    it('should generate factions', () => {
      const factions = generator.generateFactions(100, 3);
      expect(factions.length).toBe(3);
    });

    it('should generate valid faction structure', () => {
      const factions = generator.generateFactions(100, 1);
      const faction = factions[0];

      expect(faction.id).toBeDefined();
      expect(faction.name).toBeDefined();
      expect(faction.type).toBeDefined();
      expect(faction.description).toBeDefined();
      expect(faction.leader).toBeDefined();
      expect(faction.members).toBeDefined();
      expect(faction.influence).toBeGreaterThanOrEqual(0);
      expect(faction.influence).toBeLessThanOrEqual(100);
    });

    it('should determine faction count based on city size', () => {
      const small = generator.generateFactions(30);
      const medium = generator.generateFactions(150);
      const large = generator.generateFactions(600);

      expect(small.length).toBeLessThan(medium.length);
      expect(medium.length).toBeLessThan(large.length);
    });

    it('should include government faction as first', () => {
      const factions = generator.generateFactions(100, 5);
      expect(factions[0].type).toBe('government');
    });

    it('should have diverse faction types', () => {
      const factions = generator.generateFactions(100, 8);
      const types = new Set(factions.map((f) => f.type));

      expect(types.size).toBeGreaterThan(2);
    });
  });

  describe('faction properties', () => {
    it('should generate realistic names', () => {
      const factions = generator.generateFactions(100, 10);

      factions.forEach((faction) => {
        expect(faction.name).toBeTruthy();
        expect(faction.name.split(' ').length).toBeGreaterThanOrEqual(2);
      });
    });

    it('should generate descriptions', () => {
      const factions = generator.generateFactions(100, 5);

      factions.forEach((faction) => {
        expect(faction.description).toBeTruthy();
        expect(faction.description.length).toBeGreaterThan(10);
      });
    });

    it('should generate primary goals', () => {
      const factions = generator.generateFactions(100, 3);

      factions.forEach((faction) => {
        expect(faction.primaryGoal).toBeDefined();
        expect(faction.primaryGoal.id).toBeDefined();
        expect(faction.primaryGoal.description).toBeDefined();
        expect(faction.primaryGoal.importance).toBeDefined();
        expect(faction.primaryGoal.status).toBe('active');
      });
    });

    it('should generate beliefs', () => {
      const factions = generator.generateFactions(100, 3);

      factions.forEach((faction) => {
        expect(faction.beliefs).toBeDefined();
        expect(Array.isArray(faction.beliefs)).toBe(true);
      });
    });

    it('should generate valid wealth', () => {
      const factions = generator.generateFactions(100, 5);

      factions.forEach((faction) => {
        expect(faction.wealth).toBeGreaterThan(0);
        expect(typeof faction.wealth).toBe('number');
      });
    });

    it('should assign territories', () => {
      const factions = generator.generateFactions(100, 5);

      factions.forEach((faction) => {
        expect(faction.territories).toBeDefined();
        expect(Array.isArray(faction.territories)).toBe(true);
        expect(faction.territories.length).toBeGreaterThan(0);
      });
    });

    it('should mark factions as active', () => {
      const factions = generator.generateFactions(100, 3);

      factions.forEach((faction) => {
        expect(faction.isActive).toBe(true);
      });
    });

    it('should have founding years', () => {
      const factions = generator.generateFactions(100, 3);

      factions.forEach((faction) => {
        expect(faction.foundedYear).toBeDefined();
        expect(faction.foundedYear).toBeGreaterThan(1800);
        expect(faction.foundedYear).toBeLessThanOrEqual(new Date().getFullYear());
      });
    });
  });

  describe('reputation generation', () => {
    it('government should have positive reputation', () => {
      const factions = generator.generateFactions(100, 1);
      expect(factions[0].type).toBe('government');
      expect(factions[0].reputation).toBeGreaterThan(30);
    });

    it('criminals should have negative reputation', () => {
      const gen = new FactionGenerator(99);
      const factions = gen.generateFactions(100, 8);
      const criminal = factions.find((f) => f.type === 'criminal');

      if (criminal) {
        expect(criminal.reputation).toBeLessThan(0);
      }
    });
  });

  describe('wealth generation', () => {
    it('should generate more wealth for merchants', () => {
      const gen1 = new FactionGenerator(100);
      const gen2 = new FactionGenerator(101);

      const factions1 = gen1.generateFactions(100, 8);
      const factions2 = gen2.generateFactions(100, 8);

      const merchant1 = factions1.find((f) => f.type === 'merchant');
      const merchant2 = factions2.find((f) => f.type === 'merchant');

      if (merchant1 && merchant2) {
        expect(merchant1.wealth).toBeGreaterThan(10000);
        expect(merchant2.wealth).toBeGreaterThan(10000);
      }
    });
  });

  describe('seeded reproducibility', () => {
    it('should generate same factions with same seed', () => {
      const gen1 = new FactionGenerator(42);
      const gen2 = new FactionGenerator(42);

      const factions1 = gen1.generateFactions(100, 3);
      const factions2 = gen2.generateFactions(100, 3);

      expect(factions1[0].name).toBe(factions2[0].name);
      expect(factions1[1].name).toBe(factions2[1].name);
      expect(factions1[2].name).toBe(factions2[2].name);
    });

    it('should generate different factions with different seeds', () => {
      const gen1 = new FactionGenerator(42);
      const gen2 = new FactionGenerator(43);

      const factions1 = gen1.generateFactions(100, 1);
      const factions2 = gen2.generateFactions(100, 1);

      // Names might still be the same (government), but other properties differ
      expect(factions1[0].wealth).not.toBe(factions2[0].wealth);
    });
  });
});
