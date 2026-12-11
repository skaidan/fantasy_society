/**
 * NPC Generator
 *
 * Generates diverse NPCs with personalities, motivations, and relationships.
 */

import { NPC, NPCArchetype, Motivation } from '../types/society.types';

export class NPCGenerator {
  private currentSeed: number;
  private firstNames: string[];
  private lastNames: string[];

  constructor(seed: number = Date.now()) {
    this.currentSeed = seed;
    this.firstNames = this.getFirstNames();
    this.lastNames = this.getLastNames();
  }

  /**
   * Generate multiple NPCs
   */
  generateNPCs(count: number, factionIds: string[]): NPC[] {
    const npcs: NPC[] = [];

    for (let i = 0; i < count; i++) {
      const npc = this.generateSingleNPC(i, factionIds);
      npcs.push(npc);
    }

    return npcs;
  }

  /**
   * Generate a single NPC with full profile
   */
  private generateSingleNPC(index: number, factionIds: string[]): NPC {
    const archetype = this.selectArchetype();
    const gender = this.selectGender();
    const name = this.generateName(gender);
    const age = this.generateAge(archetype);
    const profession = this.generateProfession(archetype);
    const faction = this.selectFaction(factionIds, age, archetype);

    return {
      id: `npc_${this.generateId()}`,
      name,
      age,
      gender,
      profession,
      title: this.generateTitle(profession, archetype),
      faction,
      role: this.determineRole(index, factionIds.length),
      archetype,
      traits: this.generateTraits(archetype),
      motivations: this.generateMotivations(archetype),
      fears: this.generateFears(archetype),
      desires: this.generateDesires(archetype),
      relationships: [],
      reputation: this.generateReputation(archetype),
      influence: this.generateInfluence(archetype),
      isAlive: this.seededRandom() > 0.1, // 90% alive
      wealth: this.generateWealth(profession),
      knownSecrets: [],
    };
  }

  private selectArchetype(): NPCArchetype {
    const archetypes: NPCArchetype[] = [
      'hero',
      'villain',
      'mentor',
      'trickster',
      'lover',
      'sage',
      'rebel',
      'caretaker',
      'innocent',
      'explorer',
      'magician',
      'merchant',
    ];

    return archetypes[Math.floor(this.seededRandom() * archetypes.length)];
  }

  private selectGender(): NPC['gender'] {
    const rand = this.seededRandom();
    if (rand < 0.33) return 'male';
    if (rand < 0.66) return 'female';
    return 'other';
  }

  private generateName(gender: NPC['gender']): string {
    let firstName: string;
    if (gender === 'male') {
      firstName = this.firstNames[Math.floor(this.seededRandom() * this.firstNames.length)];
    } else if (gender === 'female') {
      // Use alternative female names (simple approach: add suffix or use different set)
      const femaleNames = this.firstNames.map((n) => this.feminize(n));
      firstName = femaleNames[Math.floor(this.seededRandom() * femaleNames.length)];
    } else {
      // Non-binary names
      const ambiguousNames = ['River', 'Sky', 'Storm', 'Wave', 'Stone', 'Ash', 'Vale'];
      firstName = ambiguousNames[Math.floor(this.seededRandom() * ambiguousNames.length)];
    }

    const lastName = this.lastNames[Math.floor(this.seededRandom() * this.lastNames.length)];
    return `${firstName} ${lastName}`;
  }

  private feminize(name: string): string {
    // Simple feminization (add 'a' or 'ia')
    if (name.endsWith('us')) return name.slice(0, -2) + 'a';
    if (name.endsWith('or')) return name.slice(0, -1) + 'a';
    if (name.endsWith('ar')) return name.slice(0, -1) + 'ia';
    return name + 'a';
  }

  private generateAge(archetype: NPCArchetype): number {
    // Different archetypes have different age distributions
    if (archetype === 'sage' || archetype === 'mentor')
      return 50 + Math.floor(this.seededRandom() * 30);
    if (archetype === 'innocent' || archetype === 'explorer')
      return 18 + Math.floor(this.seededRandom() * 20);
    if (archetype === 'magician') return 40 + Math.floor(this.seededRandom() * 40);

    // Most others: 25-60
    return 25 + Math.floor(this.seededRandom() * 35);
  }

  private generateProfession(archetype: NPCArchetype): string {
    const professions: Record<NPCArchetype, string[]> = {
      hero: ['Knight', 'Captain', 'Hero', 'Champion', 'Warrior'],
      villain: ['Crime Boss', 'Sorcerer', 'Despot', 'Tyrant', 'Assassin'],
      mentor: ['Scholar', 'Master', 'Teacher', 'Sage', 'Advisor'],
      trickster: ['Thief', 'Gambler', 'Con Artist', 'Jester', 'Spy'],
      lover: ['Bard', 'Artist', 'Poet', 'Performer', 'Noble'],
      sage: ['Wizard', 'Philosopher', 'Priest', 'Alchemist', 'Healer'],
      rebel: ['Rebel Leader', 'Activist', 'Revolutionary', 'Outlaw', 'Pirate'],
      caretaker: ['Healer', 'Nurse', 'Caretaker', 'Innkeeper', 'Mother'],
      innocent: ['Peasant', 'Apprentice', 'Servant', 'Guard', 'Laborer'],
      explorer: ['Scout', 'Merchant', 'Adventurer', 'Explorer', 'Ranger'],
      magician: ['Wizard', 'Sorcerer', 'Enchanter', 'Mage', 'Magic User'],
      merchant: ['Merchant', 'Trader', 'Broker', 'Shopkeeper', 'Peddler'],
    };

    const opts = professions[archetype];
    return opts[Math.floor(this.seededRandom() * opts.length)];
  }

  private generateTitle(profession: string, archetype: NPCArchetype): string | undefined {
    if (this.seededRandom() > 0.6) return undefined; // 40% have titles

    if (archetype === 'hero') return 'The Brave';
    if (archetype === 'villain') return 'The Cruel';
    if (archetype === 'mentor') return 'The Wise';
    if (archetype === 'sage') return 'The Learned';
    if (archetype === 'merchant') return 'Master ' + profession;

    return undefined;
  }

  private selectFaction(
    factionIds: string[],
    age: number,
    archetype: NPCArchetype
  ): string | 'independent' {
    // Younger people more likely to be independent
    if (age < 25 && this.seededRandom() > 0.3) return 'independent';

    // Some archetypes often independent
    if ((archetype === 'explorer' || archetype === 'trickster') && this.seededRandom() > 0.4) {
      return 'independent';
    }

    if (factionIds.length === 0) return 'independent';
    return factionIds[Math.floor(this.seededRandom() * factionIds.length)];
  }

  private determineRole(index: number, factionCount: number): NPC['role'] {
    // First few NPCs per faction are leaders/members
    if (index < factionCount) return 'leader';
    if (index < factionCount * 3) return 'member';
    if (this.seededRandom() > 0.7) return 'associate';
    return 'rival';
  }

  private generateTraits(archetype: NPCArchetype): string[] {
    const traitSets: Record<NPCArchetype, string[]> = {
      hero: ['courageous', 'honorable', 'just', 'strong', 'decisive'],
      villain: ['ruthless', 'cunning', 'cruel', 'ambitious', 'intelligent'],
      mentor: ['wise', 'patient', 'experienced', 'knowledgeable', 'kind'],
      trickster: ['clever', 'quick-witted', 'deceptive', 'nimble', 'charming'],
      lover: ['charismatic', 'beautiful', 'passionate', 'sensitive', 'artistic'],
      sage: ['scholarly', 'contemplative', 'peaceful', 'understanding', 'mystical'],
      rebel: ['daring', 'passionate', 'rebellious', 'idealistic', 'bold'],
      caretaker: ['caring', 'compassionate', 'nurturing', 'patient', 'loyal'],
      innocent: ['naive', 'trusting', 'optimistic', 'kind', 'genuine'],
      explorer: ['curious', 'adventurous', 'resourceful', 'independent', 'fearless'],
      magician: ['mysterious', 'intelligent', 'powerful', 'secretive', 'ambitious'],
      merchant: ['shrewd', 'ambitious', 'pragmatic', 'calculating', 'wealthy'],
    };

    const traits = traitSets[archetype];
    const count = 2 + Math.floor(this.seededRandom() * 4);
    const selected: string[] = [];

    for (let i = 0; i < count; i++) {
      const trait = traits[Math.floor(this.seededRandom() * traits.length)];
      if (!selected.includes(trait)) {
        selected.push(trait);
      }
    }

    return selected;
  }

  private generateMotivations(archetype: NPCArchetype): Motivation[] {
    const motivationSets: Record<NPCArchetype, Array<Motivation['type']>> = {
      hero: ['power', 'redemption', 'freedom'],
      villain: ['power', 'wealth', 'revenge'],
      mentor: ['knowledge', 'redemption', 'family'],
      trickster: ['wealth', 'freedom', 'love'],
      lover: ['love', 'freedom', 'knowledge'],
      sage: ['knowledge', 'redemption', 'power'],
      rebel: ['freedom', 'revenge', 'redemption'],
      caretaker: ['family', 'love', 'redemption'],
      innocent: ['family', 'love', 'freedom'],
      explorer: ['knowledge', 'freedom', 'power'],
      magician: ['power', 'knowledge', 'wealth'],
      merchant: ['wealth', 'power', 'freedom'],
    };

    const motivationTypes = motivationSets[archetype];
    const motivations: Motivation[] = [];

    for (const type of motivationTypes) {
      motivations.push({
        id: `mot_${this.generateId()}`,
        type,
        description: this.describeMotivation(type),
        strength: 50 + Math.floor(this.seededRandom() * 50),
      });
    }

    return motivations;
  }

  private describeMotivation(type: Motivation['type']): string {
    const descriptions: Record<Motivation['type'], string> = {
      power: 'Desire to gain control and influence',
      wealth: 'Drive to accumulate riches',
      love: 'Seeking emotional connection',
      knowledge: 'Pursuit of learning and understanding',
      revenge: 'Need to settle old scores',
      redemption: 'Wish to make amends or improve',
      freedom: 'Desire to break free from constraints',
      family: 'Duty to family and kin',
    };

    return descriptions[type];
  }

  private generateFears(archetype: NPCArchetype): string[] {
    const fearSets: Record<NPCArchetype, string[]> = {
      hero: ['betrayal', 'cowardice', 'failure'],
      villain: ['exposure', 'weakness', 'betrayal'],
      mentor: ['obsolescence', 'loss', 'being wrong'],
      trickster: ['capture', 'betrayal', 'exposure'],
      lover: ['rejection', 'loneliness', 'loss'],
      sage: ['ignorance', 'chaos', 'foolishness'],
      rebel: ['compromise', 'defeat', 'being forgotten'],
      caretaker: ['abandonment', 'harm to loved ones', 'failure'],
      innocent: ['violence', 'loss', 'betrayal'],
      explorer: ['stagnation', 'captivity', 'unknown'],
      magician: ['powerlessness', 'binding', 'nullification'],
      merchant: ['poverty', 'ruin', 'theft'],
    };

    const fears = fearSets[archetype];
    const count = 1 + Math.floor(this.seededRandom() * 2);
    const selected: string[] = [];

    for (let i = 0; i < count; i++) {
      const fear = fears[Math.floor(this.seededRandom() * fears.length)];
      if (!selected.includes(fear)) {
        selected.push(fear);
      }
    }

    return selected;
  }

  private generateDesires(archetype: NPCArchetype): string[] {
    const desireSets: Record<NPCArchetype, string[]> = {
      hero: ['honor', 'legacy', 'justice'],
      villain: ['dominion', 'immortality', 'chaos'],
      mentor: ['understanding', 'wisdom', 'legacy'],
      trickster: ['excitement', 'freedom', 'riches'],
      lover: ['love', 'beauty', 'connection'],
      sage: ['enlightenment', 'truth', 'peace'],
      rebel: ['change', 'justice', 'freedom'],
      caretaker: ['family', 'safety', 'happiness'],
      innocent: ['peace', 'love', 'safety'],
      explorer: ['adventure', 'discovery', 'understanding'],
      magician: ['mastery', 'power', 'secrets'],
      merchant: ['wealth', 'power', 'influence'],
    };

    const desires = desireSets[archetype];
    const count = 1 + Math.floor(this.seededRandom() * 2);
    const selected: string[] = [];

    for (let i = 0; i < count; i++) {
      const desire = desires[Math.floor(this.seededRandom() * desires.length)];
      if (!selected.includes(desire)) {
        selected.push(desire);
      }
    }

    return selected;
  }

  private generateReputation(archetype: NPCArchetype): number {
    // Heroes have good reputation, villains bad, etc.
    if (archetype === 'hero') return 50 + Math.floor(this.seededRandom() * 50);
    if (archetype === 'villain') return -80 + Math.floor(this.seededRandom() * 30);
    if (archetype === 'mentor' || archetype === 'sage')
      return 30 + Math.floor(this.seededRandom() * 50);
    if (archetype === 'trickster') return -30 + Math.floor(this.seededRandom() * 50);

    // Neutral to positive for others
    return -20 + Math.floor(this.seededRandom() * 70);
  }

  private generateInfluence(archetype: NPCArchetype): number {
    // Some archetypes naturally more influential
    if (archetype === 'hero' || archetype === 'mentor' || archetype === 'sage') {
      return 50 + Math.floor(this.seededRandom() * 50);
    }
    if (archetype === 'villain' || archetype === 'merchant' || archetype === 'magician') {
      return 30 + Math.floor(this.seededRandom() * 60);
    }

    return Math.floor(this.seededRandom() * 100);
  }

  private generateWealth(profession: string): number {
    // Wealthy professions
    if (profession === 'Merchant' || profession === 'Trader' || profession === 'Noble') {
      return 5000 + Math.floor(this.seededRandom() * 50000);
    }

    // Moderate professions
    if (['Knight', 'Captain', 'Master', 'Scholar', 'Wizard'].includes(profession)) {
      return 500 + Math.floor(this.seededRandom() * 5000);
    }

    // Poor to moderate
    return Math.floor(this.seededRandom() * 1000);
  }

  private generateId(): string {
    return Math.random().toString(36).substring(2, 8);
  }

  private seededRandom(): number {
    this.currentSeed = (this.currentSeed * 9301 + 49297) % 233280;
    return this.currentSeed / 233280;
  }

  private getFirstNames(): string[] {
    return [
      'Arthur',
      'Beatrice',
      'Charles',
      'Diana',
      'Edward',
      'Felicity',
      'Gregory',
      'Helena',
      'Ivan',
      'Jane',
      'Kenneth',
      'Laura',
      'Marcus',
      'Nora',
      'Oliver',
      'Patricia',
      'Quentin',
      'Rachel',
      'Samuel',
      'Theresa',
      'Ulysses',
      'Violet',
      'Walter',
      'Xenia',
      'Yancy',
      'Zachary',
      'Adrian',
      'Brenda',
      'Curtis',
      'Dorothy',
      'Eugene',
      'Fiona',
      'Gregory',
      'Harriet',
      'Icarus',
      'Julianna',
      'Klaus',
      'Leah',
      'Matthias',
      'Neville',
    ];
  }

  private getLastNames(): string[] {
    return [
      'Smith',
      'Johnson',
      'Williams',
      'Brown',
      'Jones',
      'Garcia',
      'Miller',
      'Davis',
      'Rodriguez',
      'Martinez',
      'Hernandez',
      'Lopez',
      'Gonzalez',
      'Wilson',
      'Anderson',
      'Thomas',
      'Taylor',
      'Moore',
      'Jackson',
      'Martin',
      'Lee',
      'Walker',
      'Hall',
      'Allen',
      'Young',
      'King',
      'Wright',
      'Scott',
      'Torres',
      'Peterson',
      'Phillips',
      'Campbell',
      'Parker',
      'Evans',
      'Edwards',
      'Collins',
      'Reeves',
      'Stewart',
      'Moreau',
      'Devereux',
      'Thornberry',
      'Ashford',
      'Blackwood',
      'Ravenswood',
    ];
  }
}
