/**
 * Society Generator
 *
 * Main orchestrator for generating fantasy societies from city data.
 * Coordinates multiple specialized generators (factions, NPCs, economy, etc.)
 * to create a cohesive, interconnected society.
 */

import {
  Society,
  GenerationOptions,
  GenerationReport,
  Faction,
  NPC,
  Economy,
  SocialHierarchy,
  Culture,
  Conflict,
} from '../types/society.types';

export class SocietyGenerator {
  private readonly seed: number;
  private currentSeed: number;
  private options: Required<GenerationOptions>;

  constructor(options: GenerationOptions = {}) {
    this.seed = options.seed ?? Math.floor(Math.random() * 1000000);
    this.currentSeed = this.seed;
    this.options = {
      seed: this.seed,
      populationSize: options.populationSize ?? 100,
      conflictDensity: options.conflictDensity ?? 50,
      economicComplexity: options.economicComplexity ?? 50,
      hierarchyStrictness: options.hierarchyStrictness ?? 50,
      magicPresence: options.magicPresence ?? 50,
    };
  }

  /**
   * Generate a complete society from city data
   */
  generate(societyName?: string): Society {
    const startTime = performance.now();

    const societyId = this.generateId('society');
    const name = societyName ?? this.generateSocietyName();

    // Phase 1: Generate base factions
    const factions = this.generateFactions();

    // Phase 2: Generate NPCs
    const npcs = this.generateNPCs();

    // Phase 3: Generate economy
    const economy = this.generateEconomy();

    // Phase 4: Generate social hierarchy
    const hierarchy = this.generateHierarchy();

    // Phase 5: Generate culture
    const culture = this.generateCulture();

    // Phase 6: Generate conflicts
    const conflicts = this.generateConflicts();

    const society: Society = {
      id: societyId,
      name,
      cityId: societyId.replace('society', 'city'),
      factions,
      npcs,
      economy,
      hierarchy,
      culture,
      conflicts,
      generatedAt: new Date(),
      seed: this.seed,
      version: '1.0',
    };

    // Optional: Log generation time for debugging
    if (process.env.DEBUG) {
      const endTime = performance.now();
      const generationTime = endTime - startTime;
      // eslint-disable-next-line no-console
      console.log(`Generated society "${name}" in ${generationTime.toFixed(2)}ms`);
    }

    return society;
  }

  /**
   * Generate report statistics about the generated society
   */
  generateReport(society: Society): GenerationReport {
    return {
      societyId: society.id,
      generatedAt: society.generatedAt,
      statistics: {
        npcCount: society.npcs.length,
        factionCount: society.factions.length,
        conflictCount: society.conflicts.length,
        averageFactionSize: society.factions.length > 0
          ? society.npcs.length / society.factions.length
          : 0,
        economicStability: society.economy.economicStability,
      },
      warnings: this.getGenerationWarnings(society),
      metadata: {
        seed: society.seed,
        generationOptions: this.options,
      },
    };
  }

  // ==================== PRIVATE GENERATION METHODS ====================

  private generateFactions(): Faction[] {
    // TODO: Implement faction generation
    return [];
  }

  private generateNPCs(): NPC[] {
    // TODO: Implement NPC generation
    return [];
  }

  private generateEconomy(): Economy {
    // TODO: Implement economy generation
    return {
      gdp: 1000,
      primaryResources: [],
      secondaryResources: [],
      trades: [],
      wealth: {
        gini: 50,
        upperClass: 20,
        middleClass: 50,
        lowerClass: 25,
        poverty: 5,
      },
      majorMerchants: [],
      primaryArtisans: [],
      currencies: [],
      markets: [],
      economicStability: 50,
      gdpPerCapita: 100,
    };
  }

  private generateHierarchy(): SocialHierarchy {
    // TODO: Implement hierarchy generation
    return {
      classes: [],
      powerStructure: [],
      statusSystem: [],
      mobilityRate: 50,
    };
  }

  private generateCulture(): Culture {
    // TODO: Implement culture generation
    return {
      name: 'Unknown Culture',
      values: [],
      traditions: [],
      taboos: [],
      languages: ['Common'],
      arts: [],
      progressiveness: 50,
      materialism: 50,
      collectivism: 50,
      militarism: 50,
    };
  }

  private generateConflicts(): Conflict[] {
    // TODO: Implement conflict generation
    return [];
  }

  // ==================== UTILITY METHODS ====================

  private generateId(type: string): string {
    const timestamp = Date.now().toString(36);
    const randomStr = Math.random().toString(36).substring(2, 8);
    return `${type}_${timestamp}${randomStr}`;
  }

  private generateSocietyName(): string {
    const adjectives = ['Great', 'Ancient', 'Proud', 'Noble', 'Free', 'Wild'];
    const nouns = ['Kingdom', 'Empire', 'Republic', 'Realm', 'Domain', 'Dominion'];

    const adjIndex = Math.floor(this.seededRandom() * adjectives.length);
    const nounIndex = Math.floor(this.seededRandom() * nouns.length);

    return `${adjectives[adjIndex]} ${nouns[nounIndex]}`;
  }

  private seededRandom(): number {
    // Simple seeded random function that returns 0-1
    this.currentSeed = (this.currentSeed * 9301 + 49297) % 233280;
    return this.currentSeed / 233280;
  }

  private getGenerationWarnings(society: Society): string[] {
    const warnings: string[] = [];

    if (society.npcs.length === 0) {
      warnings.push('Generated society has no NPCs');
    }

    if (society.factions.length === 0) {
      warnings.push('Generated society has no factions');
    }

    if (society.economy.economicStability < 25) {
      warnings.push('Economic instability detected (< 25%)');
    }

    if (society.conflicts.length > society.factions.length * 2) {
      warnings.push('Conflict density is very high (potential for instability)');
    }

    return warnings;
  }
}
