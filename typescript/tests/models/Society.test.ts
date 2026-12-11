/**
 * Society Model Tests
 *
 * Tests for the Society object model and its accessor methods
 */

import { SocietyModel } from '../../src/models/Society';
import { Society } from '../../src/types/society.types';

describe('SocietyModel', () => {
  let mockSociety: Society;

  beforeEach(() => {
    mockSociety = {
      id: 'society_test123',
      name: 'Test Kingdom',
      cityId: 'city_test123',
      seed: 42,
      version: '1.0',
      generatedAt: new Date('2024-01-01'),
      factions: [
        {
          id: 'faction_1',
          name: 'Royal Guard',
          type: 'military',
          description: 'Elite guards of the kingdom',
          leader: 'npc_1',
          members: ['npc_1', 'npc_2', 'npc_3'],
          influence: 80,
          reputation: 70,
          primaryGoal: {
            id: 'goal_1',
            description: 'Protect the kingdom',
            importance: 'critical',
            status: 'active',
          },
          secondaryGoals: [],
          beliefs: [],
          rivals: [],
          allies: [
            {
              factionId: 'faction_2',
              intensity: 60,
              history: [],
              status: 'stable',
            },
          ],
          enemies: [],
          wealth: 5000,
          territories: ['castle', 'barracks'],
          isActive: true,
        },
        {
          id: 'faction_2',
          name: 'Merchant Guild',
          type: 'merchant',
          description: 'Traders and merchants',
          leader: 'npc_4',
          members: ['npc_4', 'npc_5'],
          influence: 60,
          reputation: 50,
          primaryGoal: {
            id: 'goal_2',
            description: 'Maximize profits',
            importance: 'major',
            status: 'active',
          },
          secondaryGoals: [],
          beliefs: [],
          rivals: [
            {
              factionId: 'faction_3',
              intensity: 40,
              history: [],
              status: 'escalating',
            },
          ],
          allies: [],
          enemies: [],
          wealth: 3000,
          territories: ['market'],
          isActive: true,
        },
        {
          id: 'faction_3',
          name: 'Underground Ring',
          type: 'criminal',
          description: 'Black market operators',
          leader: 'npc_6',
          members: ['npc_6', 'npc_7'],
          influence: 30,
          reputation: -50,
          primaryGoal: {
            id: 'goal_3',
            description: 'Control the underworld',
            importance: 'major',
            status: 'active',
          },
          secondaryGoals: [],
          beliefs: [],
          rivals: [],
          allies: [],
          enemies: [
            {
              factionId: 'faction_1',
              intensity: 70,
              history: [],
              status: 'stable',
            },
          ],
          wealth: 1000,
          territories: ['slums'],
          isActive: true,
        },
      ],
      npcs: [
        {
          id: 'npc_1',
          name: 'Sir Arthur',
          age: 45,
          gender: 'male',
          profession: 'Knight',
          faction: 'faction_1',
          role: 'leader',
          archetype: 'hero',
          traits: ['courageous', 'just', 'honorable'],
          motivations: [
            {
              id: 'mot_1',
              type: 'power',
              description: 'Lead and protect',
              strength: 90,
            },
          ],
          fears: ['betrayal', 'cowardice'],
          desires: ['honor', 'legacy'],
          relationships: [],
          reputation: 85,
          influence: 95,
          isAlive: true,
          wealth: 10000,
          knownSecrets: [],
        },
        {
          id: 'npc_2',
          name: 'Lady Elise',
          age: 32,
          gender: 'female',
          profession: 'Guard Captain',
          faction: 'faction_1',
          role: 'member',
          archetype: 'mentor',
          traits: ['disciplined', 'tactical'],
          motivations: [],
          fears: [],
          desires: [],
          relationships: [],
          reputation: 70,
          influence: 60,
          isAlive: true,
          wealth: 3000,
          knownSecrets: [],
        },
        {
          id: 'npc_3',
          name: 'Sir Roland',
          age: 50,
          gender: 'male',
          profession: 'Knight',
          faction: 'faction_1',
          role: 'member',
          archetype: 'mentor',
          traits: ['experienced', 'gruff'],
          motivations: [],
          fears: [],
          desires: [],
          relationships: [],
          reputation: 65,
          influence: 55,
          isAlive: false,
          wealth: 2000,
          knownSecrets: [],
        },
        {
          id: 'npc_4',
          name: 'Merchant Marcus',
          age: 55,
          gender: 'male',
          profession: 'Merchant',
          faction: 'faction_2',
          role: 'leader',
          archetype: 'trickster',
          traits: ['cunning', 'wealthy'],
          motivations: [],
          fears: [],
          desires: [],
          relationships: [],
          reputation: 60,
          influence: 70,
          isAlive: true,
          wealth: 50000,
          knownSecrets: [],
        },
        {
          id: 'npc_5',
          name: 'Trader Bella',
          age: 28,
          gender: 'female',
          profession: 'Trader',
          faction: 'faction_2',
          role: 'member',
          archetype: 'merchant',
          traits: ['sharp', 'greedy'],
          motivations: [],
          fears: [],
          desires: [],
          relationships: [],
          reputation: 40,
          influence: 35,
          isAlive: true,
          wealth: 8000,
          knownSecrets: [],
        },
        {
          id: 'npc_6',
          name: 'Shadow Master',
          age: 60,
          gender: 'other',
          profession: 'Criminal Boss',
          faction: 'faction_3',
          role: 'leader',
          archetype: 'villain',
          traits: ['ruthless', 'intelligent'],
          motivations: [],
          fears: [],
          desires: [],
          relationships: [],
          reputation: -80,
          influence: 50,
          isAlive: true,
          wealth: 15000,
          knownSecrets: [],
        },
        {
          id: 'npc_7',
          name: 'Thief Quinn',
          age: 25,
          gender: 'other',
          profession: 'Thief',
          faction: 'faction_3',
          role: 'member',
          archetype: 'trickster',
          traits: ['stealthy', 'quick'],
          motivations: [],
          fears: [],
          desires: [],
          relationships: [],
          reputation: -40,
          influence: 25,
          isAlive: true,
          wealth: 3000,
          knownSecrets: [],
        },
      ],
      economy: {
        gdp: 100000,
        primaryResources: [],
        secondaryResources: [],
        trades: [],
        wealth: {
          gini: 55,
          upperClass: 15,
          middleClass: 45,
          lowerClass: 35,
          poverty: 5,
        },
        majorMerchants: ['npc_4'],
        primaryArtisans: [],
        currencies: [],
        markets: [],
        economicStability: 70,
        gdpPerCapita: 1500,
      },
      hierarchy: {
        classes: [],
        powerStructure: [],
        statusSystem: [],
        mobilityRate: 40,
      },
      culture: {
        name: 'Kingdom Culture',
        values: [],
        traditions: [],
        taboos: [],
        languages: ['Common'],
        arts: [],
        progressiveness: 50,
        materialism: 45,
        collectivism: 60,
        militarism: 70,
      },
      conflicts: [
        {
          id: 'conflict_1',
          name: 'The Criminal Rebellion',
          type: 'feud',
          parties: [
            { id: 'faction_1', role: 'primary', commitment: 100 },
            { id: 'faction_3', role: 'primary', commitment: 80 },
          ],
          cause: 'Underground ring threatens kingdom stability',
          intensity: 70,
          duration: 5,
          history: [],
          status: 'active',
        },
      ],
    };
  });

  describe('initialization', () => {
    it('should create a model with valid society data', () => {
      const model = new SocietyModel(mockSociety);
      expect(model).toBeDefined();
    });
  });

  describe('basic accessors', () => {
    let model: SocietyModel;

    beforeEach(() => {
      model = new SocietyModel(mockSociety);
    });

    it('should get society ID', () => {
      expect(model.getId()).toBe('society_test123');
    });

    it('should get society name', () => {
      expect(model.getName()).toBe('Test Kingdom');
    });

    it('should get city ID', () => {
      expect(model.getCityId()).toBe('city_test123');
    });

    it('should get seed', () => {
      expect(model.getSeed()).toBe(42);
    });

    it('should get generated at date', () => {
      expect(model.getGeneratedAt()).toEqual(new Date('2024-01-01'));
    });

    it('should get raw data', () => {
      expect(model.getRawData()).toEqual(mockSociety);
    });
  });

  describe('faction accessors', () => {
    let model: SocietyModel;

    beforeEach(() => {
      model = new SocietyModel(mockSociety);
    });

    it('should get all factions', () => {
      expect(model.getFactions().length).toBe(3);
    });

    it('should get faction count', () => {
      expect(model.getFactionCount()).toBe(3);
    });

    it('should get faction by ID', () => {
      const faction = model.getFactionById('faction_1');
      expect(faction).toBeDefined();
      expect(faction?.name).toBe('Royal Guard');
    });

    it('should return undefined for non-existent faction', () => {
      const faction = model.getFactionById('faction_999');
      expect(faction).toBeUndefined();
    });

    it('should get factions by type', () => {
      const military = model.getFactionsByType('military');
      expect(military.length).toBe(1);
      expect(military[0].name).toBe('Royal Guard');

      const merchant = model.getFactionsByType('merchant');
      expect(merchant.length).toBe(1);
      expect(merchant[0].name).toBe('Merchant Guild');

      const criminal = model.getFactionsByType('criminal');
      expect(criminal.length).toBe(1);
      expect(criminal[0].name).toBe('Underground Ring');
    });

    it('should get most influential faction', () => {
      const faction = model.getMostInfluentialFaction();
      expect(faction).toBeDefined();
      expect(faction?.id).toBe('faction_1'); // Influence 80
    });

    it('should get active factions', () => {
      const active = model.getActiveFactions();
      expect(active.length).toBe(3);
      expect(active.every((f) => f.isActive)).toBe(true);
    });
  });

  describe('NPC accessors', () => {
    let model: SocietyModel;

    beforeEach(() => {
      model = new SocietyModel(mockSociety);
    });

    it('should get all NPCs', () => {
      expect(model.getNPCs().length).toBe(7);
    });

    it('should get NPC count', () => {
      expect(model.getNPCCount()).toBe(7);
    });

    it('should get NPC by ID', () => {
      const npc = model.getNPCById('npc_1');
      expect(npc).toBeDefined();
      expect(npc?.name).toBe('Sir Arthur');
    });

    it('should get NPCs by faction', () => {
      const guardNPCs = model.getNPCsByFaction('faction_1');
      expect(guardNPCs.length).toBe(3);

      const merchantNPCs = model.getNPCsByFaction('faction_2');
      expect(merchantNPCs.length).toBe(2);
    });

    it('should get NPCs by profession', () => {
      const knights = model.getNPCsByProfession('Knight');
      expect(knights.length).toBe(2);

      const merchants = model.getNPCsByProfession('Merchant');
      expect(merchants.length).toBe(1);
    });

    it('should get NPCs by archetype', () => {
      const heroes = model.getNPCsByArchetype('hero');
      expect(heroes.length).toBe(1);
      expect(heroes[0].name).toBe('Sir Arthur');

      const mentors = model.getNPCsByArchetype('mentor');
      expect(mentors.length).toBe(2);
    });

    it('should get most influential NPCs', () => {
      const top5 = model.getMostInfluentialNPCs(5);
      expect(top5[0].id).toBe('npc_1'); // Influence 95
      expect(top5[0].name).toBe('Sir Arthur');
    });

    it('should get NPCs by trait', () => {
      const courageous = model.getNPCsByTrait('courageous');
      expect(courageous.length).toBeGreaterThan(0);
    });

    it('should get alive NPCs', () => {
      const alive = model.getAliveNPCs();
      expect(alive.length).toBe(6); // All except Sir Roland
      expect(alive.every((n) => n.isAlive)).toBe(true);
    });
  });

  describe('economy accessors', () => {
    let model: SocietyModel;

    beforeEach(() => {
      model = new SocietyModel(mockSociety);
    });

    it('should get economy data', () => {
      const economy = model.getEconomy();
      expect(economy).toBeDefined();
      expect(economy.gdp).toBe(100000);
    });

    it('should get GDP', () => {
      expect(model.getGDP()).toBe(100000);
    });

    it('should get economic stability', () => {
      expect(model.getEconomicStability()).toBe(70);
    });

    it('should get wealth distribution', () => {
      const wealth = model.getWealthDistribution();
      expect(wealth.gini).toBe(55);
      expect(wealth.upperClass).toBe(15);
    });

    it('should get Gini coefficient', () => {
      expect(model.getGiniCoefficient()).toBe(55);
    });

    it('should get major merchants', () => {
      const merchants = model.getMajorMerchants();
      expect(merchants.length).toBe(1);
      expect(merchants[0].name).toBe('Merchant Marcus');
    });
  });

  describe('hierarchy accessors', () => {
    let model: SocietyModel;

    beforeEach(() => {
      model = new SocietyModel(mockSociety);
    });

    it('should get hierarchy data', () => {
      const hierarchy = model.getHierarchy();
      expect(hierarchy).toBeDefined();
      expect(hierarchy.mobilityRate).toBe(40);
    });

    it('should get mobility rate', () => {
      expect(model.getMobilityRate()).toBe(40);
    });
  });

  describe('culture accessors', () => {
    let model: SocietyModel;

    beforeEach(() => {
      model = new SocietyModel(mockSociety);
    });

    it('should get culture data', () => {
      const culture = model.getCulture();
      expect(culture.name).toBe('Kingdom Culture');
    });

    it('should get culture characteristics', () => {
      expect(model.getProgressiveness()).toBe(50);
      expect(model.getMaterialism()).toBe(45);
      expect(model.getCollectivism()).toBe(60);
      expect(model.getMilitarism()).toBe(70);
    });
  });

  describe('conflict accessors', () => {
    let model: SocietyModel;

    beforeEach(() => {
      model = new SocietyModel(mockSociety);
    });

    it('should get all conflicts', () => {
      expect(model.getConflicts().length).toBe(1);
    });

    it('should get conflict count', () => {
      expect(model.getConflictCount()).toBe(1);
    });

    it('should get conflict by ID', () => {
      const conflict = model.getConflictById('conflict_1');
      expect(conflict).toBeDefined();
      expect(conflict?.name).toBe('The Criminal Rebellion');
    });

    it('should get active conflicts', () => {
      const active = model.getActiveConflicts();
      expect(active.length).toBe(1);
    });

    it('should get highest intensity conflict', () => {
      const conflict = model.getHighestIntensityConflict();
      expect(conflict?.intensity).toBe(70);
    });
  });

  describe('statistics', () => {
    it('should generate valid statistics', () => {
      const model = new SocietyModel(mockSociety);
      const stats = model.getStatistics();

      expect(stats.npcCount).toBe(7);
      expect(stats.factionCount).toBe(3);
      expect(stats.conflictCount).toBe(1);
      expect(stats.aliveNPCCount).toBe(6);
      expect(stats.averageFactionSize).toBeCloseTo(2.33, 1);
      expect(stats.economicStability).toBe(70);
      expect(stats.gdp).toBe(100000);
      expect(stats.gini).toBe(55);
      expect(stats.activeConflictCount).toBe(1);
    });
  });

  describe('validation', () => {
    it('should validate a valid society', () => {
      const model = new SocietyModel(mockSociety);
      expect(model.isValid()).toBe(true);
      expect(model.getValidationErrors().length).toBe(0);
    });

    it('should detect missing ID', () => {
      const invalid = { ...mockSociety, id: '' };
      const model = new SocietyModel(invalid);
      expect(model.isValid()).toBe(false);
      expect(model.getValidationErrors()).toContain('Missing society ID');
    });

    it('should detect missing factions', () => {
      const invalid = { ...mockSociety, factions: [] };
      const model = new SocietyModel(invalid);
      expect(model.isValid()).toBe(false);
      expect(model.getValidationErrors()).toContain('No factions defined');
    });

    it('should detect orphaned faction references', () => {
      const invalid = {
        ...mockSociety,
        npcs: [
          ...mockSociety.npcs,
          {
            ...mockSociety.npcs[0],
            id: 'npc_orphan',
            faction: 'faction_999',
          },
        ],
      };
      const model = new SocietyModel(invalid);
      const errors = model.getValidationErrors();
      expect(errors.some((e) => e.includes('non-existent faction'))).toBe(true);
    });
  });

  describe('relationships', () => {
    it('should get NPC relationships', () => {
      const model = new SocietyModel(mockSociety);
      const relationships = model.getNPCRelationships('npc_1');
      expect(Array.isArray(relationships)).toBe(true);
    });

    it('should get faction relationships', () => {
      const model = new SocietyModel(mockSociety);
      const relationships = model.getFactionRelationships('faction_1');

      expect(relationships.rivals).toBeDefined();
      expect(relationships.allies).toBeDefined();
      expect(relationships.allies.length).toBe(1);
    });

    it('should get conflicting factions', () => {
      const model = new SocietyModel(mockSociety);
      const pairs = model.getConflictingFactions();

      expect(pairs.length).toBeGreaterThan(0);
      // Check that all pairs are factions
      pairs.forEach(([f1, f2]) => {
        expect(f1.id).toBeDefined();
        expect(f2.id).toBeDefined();
      });
    });
  });
});
