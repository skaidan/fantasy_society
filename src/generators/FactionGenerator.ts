/**
 * Faction Generator
 *
 * Generates factions based on city structure and size.
 * Creates diverse faction types, hierarchies, and relationships.
 */

import { Faction, FactionType, Goal, Belief } from '../types/society.types';

export class FactionGenerator {
  private currentSeed: number;

  constructor(seed: number = Date.now()) {
    this.currentSeed = seed;
  }

  /**
   * Generate multiple factions for a society
   * @param citySize Population or size indicator
   * @param count Number of factions to generate (default: 3-7)
   */
  generateFactions(citySize: number = 100, count?: number): Faction[] {
    const factionCount = count ?? this.determineFactionCount(citySize);
    const factions: Faction[] = [];

    for (let i = 0; i < factionCount; i++) {
      const faction = this.generateSingleFaction(i, factionCount);
      factions.push(faction);
    }

    return factions;
  }

  /**
   * Generate a single faction with all its properties
   */
  private generateSingleFaction(index: number, totalFactions: number): Faction {
    const id = `faction_${this.generateId()}`;
    const type = this.selectFactionType(index, totalFactions);
    const name = this.generateFactionName(type);
    const basePower = Math.floor(this.seededRandom() * 100);

    return {
      id,
      name,
      type,
      description: this.generateDescription(type, name),
      leader: `npc_faction_leader_${index}`, // Will be replaced by NPC generator
      members: [],
      influence: basePower,
      reputation: this.generateInitialReputation(type),
      primaryGoal: this.generatePrimaryGoal(type),
      secondaryGoals: this.generateSecondaryGoals(type),
      beliefs: this.generateBeliefs(type),
      rivals: [],
      allies: [],
      enemies: [],
      wealth: this.generateInitialWealth(type),
      territories: this.generateTerritories(type),
      isActive: true,
      foundedYear: this.generateFoundedYear(),
    };
  }

  private determineFactionCount(citySize: number): number {
    // More factions in larger cities
    if (citySize < 50) return 2 + Math.floor(this.seededRandom() * 2);
    if (citySize < 200) return 3 + Math.floor(this.seededRandom() * 3);
    if (citySize < 500) return 4 + Math.floor(this.seededRandom() * 3);
    return 5 + Math.floor(this.seededRandom() * 4);
  }

  private selectFactionType(index: number, total: number): FactionType {
    const types: FactionType[] = [
      'government',
      'guild',
      'military',
      'merchant',
      'noble',
      'cult',
      'criminal',
      'rebel',
    ];

    // Ensure variety: government usually first, military often second
    if (index === 0) return 'government';
    if (index === 1 && total > 2) return 'military';

    return types[Math.floor(this.seededRandom() * types.length)];
  }

  private generateFactionName(type: FactionType): string {
    const nameData: Record<FactionType, { prefixes: string[]; suffixes: string[] }> = {
      government: {
        prefixes: ['Royal', 'Imperial', 'City', 'Council', 'State'],
        suffixes: ['Administration', 'Authority', 'Court', 'Assembly', 'Ministry'],
      },
      military: {
        prefixes: ['The', 'Royal', 'City', 'Elite', 'Iron'],
        suffixes: ['Guard', 'Legion', 'Order', 'Company', 'Battalion'],
      },
      guild: {
        prefixes: ['Craftsmen', 'Merchants', 'Artisans', 'Builders', 'Scholars'],
        suffixes: ['Guild', 'Society', 'Fellowship', 'Union', 'Association'],
      },
      merchant: {
        prefixes: ['The', 'Grand', 'Free', 'Eastern', 'Western'],
        suffixes: ['Trading Company', 'Merchants', 'Caravan', 'Exchange', 'House'],
      },
      noble: {
        prefixes: ['House', 'Dynasty', 'The', 'Ancient', 'Noble'],
        suffixes: ['Family', 'Lineage', 'Estate', 'Seat', 'Court'],
      },
      cult: {
        prefixes: ['The', 'Hidden', 'Eternal', 'Dark', 'Sacred'],
        suffixes: ['Order', 'Circle', 'Cult', 'Sect', 'Brotherhood'],
      },
      criminal: {
        prefixes: ['The', 'Shadow', 'Black', 'Dark', 'Underground'],
        suffixes: ['Ring', 'Syndicate', 'Cartel', 'Crew', 'Network'],
      },
      rebel: {
        prefixes: ['The', 'Free', 'Rising', 'New', 'Liberated'],
        suffixes: ['Movement', 'Resistance', 'Front', 'Alliance', 'Uprising'],
      },
    };

    const data = nameData[type];
    const prefix = data.prefixes[Math.floor(this.seededRandom() * data.prefixes.length)];
    const suffix = data.suffixes[Math.floor(this.seededRandom() * data.suffixes.length)];

    return `${prefix} ${suffix}`;
  }

  private generateDescription(type: FactionType, name: string): string {
    const descriptions: Record<FactionType, string[]> = {
      government: [
        `The official governing body of the city, responsible for law and order`,
        `Authority that maintains control and administration of the city`,
        `Administrative institution managing public affairs`,
      ],
      military: [
        `Professional soldiers dedicated to protection and defense`,
        `Armed force maintaining security and military readiness`,
        `Elite warriors sworn to protect the realm`,
      ],
      guild: [
        `Professional association of craftsmen and artisans`,
        `Organization promoting trade and skill`,
        `Collective body of skilled workers`,
      ],
      merchant: [
        `Trading organization controlling commerce and goods`,
        `Merchants and traders facilitating commerce`,
        `Commercial enterprise managing trade routes`,
      ],
      noble: [
        `Aristocratic family of considerable wealth and power`,
        `Noble lineage with hereditary authority`,
        `Ancient house with deep roots in the region`,
      ],
      cult: [
        `Secretive group bound by unusual beliefs`,
        `Hidden society with mystical or religious focus`,
        `Underground organization with devoted followers`,
      ],
      criminal: [
        `Underground network engaged in illegal activities`,
        `Criminal organization operating in shadows`,
        `Black market enterprise avoiding authorities`,
      ],
      rebel: [
        `Resistance movement challenging the status quo`,
        `Liberation force seeking change`,
        `Revolutionary group opposing current power`,
      ],
    };

    const opts = descriptions[type];
    return opts[Math.floor(this.seededRandom() * opts.length)];
  }

  private generateInitialReputation(type: FactionType): number {
    // Government and military generally well-regarded
    if (type === 'government') return 50 + Math.floor(this.seededRandom() * 40);
    if (type === 'military') return 40 + Math.floor(this.seededRandom() * 50);
    
    // Merchants and guilds neutral to positive
    if (type === 'merchant' || type === 'guild') return 20 + Math.floor(this.seededRandom() * 50);
    
    // Nobles variable
    if (type === 'noble') return this.seededRandom() > 0.5 ? 30 : -30;
    
    // Cults and rebels suspicious to negative
    if (type === 'cult' || type === 'rebel') return -20 + Math.floor(this.seededRandom() * 40);
    
    // Criminals decidedly negative
    return -80 + Math.floor(this.seededRandom() * 30);
  }

  private generatePrimaryGoal(type: FactionType): Goal {
    const goals: Record<FactionType, Goal> = {
      government: {
        id: `goal_${this.generateId()}`,
        description: 'Maintain order and prosperity in the city',
        importance: 'critical',
        status: 'active',
      },
      military: {
        id: `goal_${this.generateId()}`,
        description: 'Protect the city from external threats',
        importance: 'critical',
        status: 'active',
      },
      guild: {
        id: `goal_${this.generateId()}`,
        description: 'Advance the interests of their profession',
        importance: 'major',
        status: 'active',
      },
      merchant: {
        id: `goal_${this.generateId()}`,
        description: 'Maximize profits and expand trade',
        importance: 'major',
        status: 'active',
      },
      noble: {
        id: `goal_${this.generateId()}`,
        description: 'Preserve family power and wealth',
        importance: 'major',
        status: 'active',
      },
      cult: {
        id: `goal_${this.generateId()}`,
        description: 'Convert others to their beliefs',
        importance: 'critical',
        status: 'active',
      },
      criminal: {
        id: `goal_${this.generateId()}`,
        description: 'Accumulate wealth through any means',
        importance: 'critical',
        status: 'active',
      },
      rebel: {
        id: `goal_${this.generateId()}`,
        description: 'Overthrow the current order',
        importance: 'critical',
        status: 'active',
      },
    };

    return goals[type];
  }

  private generateSecondaryGoals(type: FactionType): Goal[] {
    const goalLists: Record<FactionType, Goal[]> = {
      government: [
        {
          id: `goal_${this.generateId()}`,
          description: 'Collect taxes and manage revenue',
          importance: 'major',
          status: 'active',
        },
      ],
      military: [
        {
          id: `goal_${this.generateId()}`,
          description: 'Recruit and train soldiers',
          importance: 'major',
          status: 'active',
        },
      ],
      guild: [
        {
          id: `goal_${this.generateId()}`,
          description: 'Enforce quality standards',
          importance: 'minor',
          status: 'active',
        },
      ],
      merchant: [
        {
          id: `goal_${this.generateId()}`,
          description: 'Establish new trade routes',
          importance: 'major',
          status: 'active',
        },
      ],
      noble: [
        {
          id: `goal_${this.generateId()}`,
          description: 'Secure advantageous marriages and alliances',
          importance: 'major',
          status: 'active',
        },
      ],
      cult: [
        {
          id: `goal_${this.generateId()}`,
          description: 'Acquire artifacts of power',
          importance: 'major',
          status: 'active',
        },
      ],
      criminal: [
        {
          id: `goal_${this.generateId()}`,
          description: 'Eliminate competition',
          importance: 'major',
          status: 'active',
        },
      ],
      rebel: [
        {
          id: `goal_${this.generateId()}`,
          description: 'Recruit supporters',
          importance: 'major',
          status: 'active',
        },
      ],
    };

    return goalLists[type];
  }

  private generateBeliefs(type: FactionType): Belief[] {
    const beliefLists: Record<FactionType, Belief[]> = {
      government: [
        {
          id: `belief_${this.generateId()}`,
          statement: 'Order and law are essential to civilization',
          priority: 'core',
        },
      ],
      military: [
        {
          id: `belief_${this.generateId()}`,
          statement: 'Strength and discipline are virtues',
          priority: 'core',
        },
      ],
      guild: [
        {
          id: `belief_${this.generateId()}`,
          statement: 'Skill and craftsmanship are worthy pursuits',
          priority: 'core',
        },
      ],
      merchant: [
        {
          id: `belief_${this.generateId()}`,
          statement: 'Profit is the ultimate good',
          priority: 'core',
        },
      ],
      noble: [
        {
          id: `belief_${this.generateId()}`,
          statement: 'Nobility confers inherent superiority',
          priority: 'core',
        },
      ],
      cult: [
        {
          id: `belief_${this.generateId()}`,
          statement: 'Their belief system is ultimate truth',
          priority: 'core',
        },
      ],
      criminal: [
        {
          id: `belief_${this.generateId()}`,
          statement: 'The law is a tool of the oppressor',
          priority: 'core',
        },
      ],
      rebel: [
        {
          id: `belief_${this.generateId()}`,
          statement: 'The current system must be destroyed',
          priority: 'core',
        },
      ],
    };

    return beliefLists[type];
  }

  private generateInitialWealth(type: FactionType): number {
    // Government and military have resources
    if (type === 'government') return 50000 + Math.floor(this.seededRandom() * 50000);
    if (type === 'military') return 30000 + Math.floor(this.seededRandom() * 30000);
    
    // Merchants very wealthy
    if (type === 'merchant') return 40000 + Math.floor(this.seededRandom() * 60000);
    
    // Nobles wealthy
    if (type === 'noble') return 30000 + Math.floor(this.seededRandom() * 40000);
    
    // Guilds moderate
    if (type === 'guild') return 10000 + Math.floor(this.seededRandom() * 20000);
    
    // Cults and rebels less so
    if (type === 'cult' || type === 'rebel') return 1000 + Math.floor(this.seededRandom() * 5000);
    
    // Criminals
    return 5000 + Math.floor(this.seededRandom() * 15000);
  }

  private generateTerritories(type: FactionType): string[] {
    const templates: Record<FactionType, string[]> = {
      government: ['city center', 'administrative quarter', 'courthouse'],
      military: ['barracks', 'garrison', 'training grounds', 'armory'],
      guild: ['guild hall', 'workshop district'],
      merchant: ['market square', 'merchant quarter', 'harbor'],
      noble: ['noble estate', 'family manor', 'ancestral lands'],
      cult: ['hidden shrine', 'secret sanctuary'],
      criminal: ['hideout', 'underground network'],
      rebel: ['safe house', 'hideaway', 'meeting place'],
    };

    return templates[type].slice(0, Math.max(1, Math.floor(this.seededRandom() * 3)));
  }

  private generateFoundedYear(): number {
    // Most factions founded 20-200 years ago
    const yearsAgo = 20 + Math.floor(this.seededRandom() * 180);
    return new Date().getFullYear() - yearsAgo;
  }

  private generateId(): string {
    return Math.random().toString(36).substring(2, 8);
  }

  private seededRandom(): number {
    this.currentSeed = (this.currentSeed * 9301 + 49297) % 233280;
    return this.currentSeed / 233280;
  }
}
