/**
 * NPC Generator Tests
 */

import { NPCGenerator } from '../../src/generators/NPCGenerator';

describe('NPCGenerator', () => {
  let generator: NPCGenerator;

  beforeEach(() => {
    generator = new NPCGenerator(42);
  });

  describe('initialization', () => {
    it('should create a generator with seed', () => {
      const gen = new NPCGenerator(12345);
      expect(gen).toBeDefined();
    });

    it('should create a generator with default seed', () => {
      const gen = new NPCGenerator();
      expect(gen).toBeDefined();
    });
  });

  describe('NPC generation', () => {
    it('should generate NPCs', () => {
      const npcs = generator.generateNPCs(5, ['faction_1']);
      expect(npcs.length).toBe(5);
    });

    it('should generate valid NPC structure', () => {
      const npcs = generator.generateNPCs(1, ['faction_1']);
      const npc = npcs[0];

      expect(npc.id).toBeDefined();
      expect(npc.name).toBeDefined();
      expect(npc.age).toBeGreaterThan(0);
      expect(npc.gender).toBeDefined();
      expect(npc.profession).toBeDefined();
      expect(npc.archetype).toBeDefined();
      expect(npc.traits).toBeDefined();
      expect(npc.motivations).toBeDefined();
      expect(npc.fears).toBeDefined();
      expect(npc.desires).toBeDefined();
      expect(typeof npc.isAlive).toBe('boolean');
      expect(npc.wealth).toBeGreaterThanOrEqual(0);
    });

    it('should generate diverse NPCs', () => {
      const npcs = generator.generateNPCs(20, ['faction_1', 'faction_2']);
      const archetypes = new Set(npcs.map((n) => n.archetype));

      expect(archetypes.size).toBeGreaterThan(1);
    });
  });

  describe('NPC properties', () => {
    it('should generate realistic names', () => {
      const npcs = generator.generateNPCs(10, ['faction_1']);

      npcs.forEach((npc) => {
        expect(npc.name).toBeTruthy();
        expect(npc.name.split(' ').length).toBe(2); // First and last name
      });
    });

    it('should generate various genders', () => {
      const npcs = generator.generateNPCs(100, []);
      const genders = new Set(npcs.map((n) => n.gender));

      expect(genders.size).toBeGreaterThan(1);
    });

    it('should generate age appropriate to archetype', () => {
      const npcs = generator.generateNPCs(50, []);

      const sages = npcs.filter((n) => n.archetype === 'sage');
      const innocents = npcs.filter((n) => n.archetype === 'innocent');

      if (sages.length > 0) {
        const sageAvgAge = sages.reduce((sum, n) => sum + n.age, 0) / sages.length;
        expect(sageAvgAge).toBeGreaterThan(40);
      }

      if (innocents.length > 0) {
        const innocentAvgAge = innocents.reduce((sum, n) => sum + n.age, 0) / innocents.length;
        expect(innocentAvgAge).toBeLessThan(50);
      }
    });

    it('should assign factions or independence', () => {
      const npcs = generator.generateNPCs(20, ['faction_1', 'faction_2']);

      npcs.forEach((npc) => {
        expect(['faction_1', 'faction_2', 'independent']).toContain(npc.faction);
      });
    });

    it('should generate traits', () => {
      const npcs = generator.generateNPCs(10, ['faction_1']);

      npcs.forEach((npc) => {
        expect(npc.traits).toBeDefined();
        expect(npc.traits.length).toBeGreaterThan(0);
        expect(npc.traits.length).toBeLessThanOrEqual(5);
      });
    });

    it('should generate motivations', () => {
      const npcs = generator.generateNPCs(10, ['faction_1']);

      npcs.forEach((npc) => {
        expect(npc.motivations).toBeDefined();
        expect(npc.motivations.length).toBeGreaterThan(0);

        npc.motivations.forEach((mot) => {
          expect(mot.id).toBeDefined();
          expect(mot.type).toBeDefined();
          expect(mot.description).toBeDefined();
          expect(mot.strength).toBeGreaterThan(0);
          expect(mot.strength).toBeLessThanOrEqual(100);
        });
      });
    });

    it('should generate fears', () => {
      const npcs = generator.generateNPCs(10, ['faction_1']);

      npcs.forEach((npc) => {
        expect(npc.fears).toBeDefined();
        expect(Array.isArray(npc.fears)).toBe(true);
        expect(npc.fears.length).toBeGreaterThan(0);
      });
    });

    it('should generate desires', () => {
      const npcs = generator.generateNPCs(10, ['faction_1']);

      npcs.forEach((npc) => {
        expect(npc.desires).toBeDefined();
        expect(Array.isArray(npc.desires)).toBe(true);
        expect(npc.desires.length).toBeGreaterThan(0);
      });
    });

    it('should mark most NPCs as alive', () => {
      const npcs = generator.generateNPCs(100, ['faction_1']);
      const alive = npcs.filter((n) => n.isAlive);

      expect(alive.length).toBeGreaterThan(80); // 90% alive
    });
  });

  describe('reputation generation', () => {
    it('heroes should have positive reputation', () => {
      const npcs = generator.generateNPCs(50, ['faction_1']);
      const heroes = npcs.filter((n) => n.archetype === 'hero');

      heroes.forEach((hero) => {
        expect(hero.reputation).toBeGreaterThan(30);
      });
    });

    it('villains should have negative reputation', () => {
      const npcs = generator.generateNPCs(50, ['faction_1']);
      const villains = npcs.filter((n) => n.archetype === 'villain');

      villains.forEach((villain) => {
        expect(villain.reputation).toBeLessThan(0);
      });
    });
  });

  describe('influence generation', () => {
    it('should generate influence 0-100', () => {
      const npcs = generator.generateNPCs(50, ['faction_1']);

      npcs.forEach((npc) => {
        expect(npc.influence).toBeGreaterThanOrEqual(0);
        expect(npc.influence).toBeLessThanOrEqual(100);
      });
    });

    it('heroes and sages should have higher influence', () => {
      const npcs = generator.generateNPCs(100, ['faction_1']);

      const heroes = npcs.filter((n) => n.archetype === 'hero');
      const innocents = npcs.filter((n) => n.archetype === 'innocent');

      if (heroes.length > 0 && innocents.length > 0) {
        const heroAvgInfluence = heroes.reduce((sum, n) => sum + n.influence, 0) / heroes.length;
        const innocentAvgInfluence =
          innocents.reduce((sum, n) => sum + n.influence, 0) / innocents.length;

        expect(heroAvgInfluence).toBeGreaterThan(innocentAvgInfluence);
      }
    });
  });

  describe('wealth generation', () => {
    it('merchants should have higher wealth', () => {
      const npcs = generator.generateNPCs(100, ['faction_1']);

      const merchants = npcs.filter(
        (n) => n.profession === 'Merchant' || n.profession === 'Trader'
      );
      const peasants = npcs.filter((n) => n.profession === 'Peasant');

      if (merchants.length > 0 && peasants.length > 0) {
        const merchantAvgWealth =
          merchants.reduce((sum, n) => sum + n.wealth, 0) / merchants.length;
        const peasantAvgWealth = peasants.reduce((sum, n) => sum + n.wealth, 0) / peasants.length;

        expect(merchantAvgWealth).toBeGreaterThan(peasantAvgWealth);
      }
    });
  });

  describe('archetype correlation', () => {
    it('mentors should be older', () => {
      const npcs = generator.generateNPCs(100, ['faction_1']);

      const mentors = npcs.filter((n) => n.archetype === 'mentor');
      if (mentors.length > 0) {
        const mentorAvgAge = mentors.reduce((sum, n) => sum + n.age, 0) / mentors.length;
        expect(mentorAvgAge).toBeGreaterThan(40);
      }
    });

    it('archetype should influence profession', () => {
      const npcs = generator.generateNPCs(50, ['faction_1']);

      const heroes = npcs.filter((n) => n.archetype === 'hero');
      const merchants = npcs.filter((n) => n.archetype === 'merchant');

      heroes.forEach((hero) => {
        expect(['Knight', 'Captain', 'Hero', 'Champion', 'Warrior']).toContain(hero.profession);
      });

      merchants.forEach((merc) => {
        expect(['Merchant', 'Trader', 'Broker', 'Shopkeeper', 'Peddler']).toContain(
          merc.profession
        );
      });
    });
  });

  describe('seeded reproducibility', () => {
    it('should generate same NPCs with same seed', () => {
      const gen1 = new NPCGenerator(42);
      const gen2 = new NPCGenerator(42);

      const npcs1 = gen1.generateNPCs(5, ['faction_1']);
      const npcs2 = gen2.generateNPCs(5, ['faction_1']);

      expect(npcs1[0].name).toBe(npcs2[0].name);
      expect(npcs1[1].name).toBe(npcs2[1].name);
      expect(npcs1[0].archetype).toBe(npcs2[0].archetype);
    });

    it('should generate different NPCs with different seeds', () => {
      const gen1 = new NPCGenerator(42);
      const gen2 = new NPCGenerator(43);

      const npcs1 = gen1.generateNPCs(1, ['faction_1']);
      const npcs2 = gen2.generateNPCs(1, ['faction_1']);

      // Should be different
      expect(npcs1[0].name).not.toBe(npcs2[0].name);
    });
  });

  describe('no faction case', () => {
    it('should allow empty faction list', () => {
      const npcs = generator.generateNPCs(5, []);

      npcs.forEach((npc) => {
        expect(npc.faction).toBe('independent');
      });
    });
  });
});
