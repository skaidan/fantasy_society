/**
 * Trading Post Generator
 * Procedurally generates complete trading posts using the dice and table system
 */

import { DiceRoller, ModifierStack, processTableLookup } from './dice';
import { TRADING_POST_TABLES } from './tables-trading-post';
import {
  Settlement,
  SettlementType,
  Origin,
  Age,
  Specialty,
  VisitorFlow,
  Condition,
  SettlementSize,
  PopulationDensity,
  Leadership,
  LawEnforcement,
  CrimeRate,
  Wealth,
} from './types';

export interface TradingPostGeneratorOptions {
  seed?: number;
  name?: string;
  overrides?: Partial<Settlement>;
}

export class TradingPostGenerator {
  private roller: DiceRoller;
  private modifiers: ModifierStack = new ModifierStack();

  constructor(seed?: number) {
    this.roller = new DiceRoller(seed);
  }

  /**
   * Generate a complete trading post
   */
  generate(options: TradingPostGeneratorOptions = {}): Settlement {
    this.modifiers.clear();
    const rolls: Record<string, number> = {};

    // STEP 1: BASIC INFORMATION
    // ========================

    // Origin
    const originRoll = this.roller.rollD8();
    rolls['origin'] = originRoll;
    const originResult = TRADING_POST_TABLES.origin.lookup(originRoll);

    // Age (can modify Visitor Flow)
    const ageRoll = this.roller.rollD20();
    rolls['age'] = ageRoll;
    const ageResult = processTableLookup(ageRoll, TRADING_POST_TABLES.age, this.modifiers, 'age');

    // Specialty
    const specialtyRoll = this.roller.rollD6();
    rolls['specialty'] = specialtyRoll;
    const specialtyResult = TRADING_POST_TABLES.specialty.lookup(specialtyRoll);

    // Visitor Flow (modified by Age)
    const visitorFlowRollRaw = this.roller.rollD20();
    rolls['visitor_flow_raw'] = visitorFlowRollRaw;
    const visitorFlowResult = processTableLookup(
      visitorFlowRollRaw,
      TRADING_POST_TABLES.visitorFlow,
      this.modifiers,
      'visitor_flow'
    );

    // Condition (can modify Wealth)
    const conditionRoll = this.roller.rollD20();
    rolls['condition'] = conditionRoll;
    const conditionResult = processTableLookup(
      conditionRoll,
      TRADING_POST_TABLES.condition,
      this.modifiers,
      'condition'
    );

    // Size (modified by Visitor Flow and Condition)
    const sizeRollRaw = this.roller.rollD20();
    rolls['size_raw'] = sizeRollRaw;
    const sizeResult = processTableLookup(
      sizeRollRaw,
      TRADING_POST_TABLES.size,
      this.modifiers,
      'size'
    );

    // STEP 2: COMMUNITY
    // ================

    // Population Density
    const popDensityRoll = this.roller.rollD20();
    rolls['population_density'] = popDensityRoll;
    const popDensityResult = processTableLookup(
      popDensityRoll,
      TRADING_POST_TABLES.populationDensity,
      this.modifiers,
      'population_density'
    );

    // Leadership
    const leadershipRoll = this.roller.rollD20();
    rolls['leadership'] = leadershipRoll;
    const leadershipResult = TRADING_POST_TABLES.leadership.lookup(leadershipRoll);

    // Law Enforcement (can modify Crime)
    const lawEnforcementRoll = this.roller.rollD20();
    rolls['law_enforcement'] = lawEnforcementRoll;
    const lawEnforcementResult = processTableLookup(
      lawEnforcementRoll,
      TRADING_POST_TABLES.lawEnforcement,
      this.modifiers,
      'law_enforcement'
    );

    // Wealth (can modify Crime and Quality)
    const wealthRoll = this.roller.rollD20();
    rolls['wealth'] = wealthRoll;
    const wealthResult = processTableLookup(
      wealthRoll,
      TRADING_POST_TABLES.wealth,
      this.modifiers,
      'wealth'
    );

    // Crime Rate (modified by all previous characteristics)
    const crimeRateRoll = this.roller.rollD20();
    rolls['crime_rate_raw'] = crimeRateRoll;
    const crimeRateResult = processTableLookup(
      crimeRateRoll,
      TRADING_POST_TABLES.crimeRate,
      this.modifiers,
      'crime'
    );

    // STEP 3: PLACES OF INTEREST
    // ==========================

    // Shops quantity based on size
    const shopsPerSize: Record<string, string> = {
      Tiny: '1d8+2',
      Minute: '1d8+4',
      Small: '1d8+6',
      Medium: '1d8+8',
      Large: '1d8+10',
      Huge: '1d8+12',
    };

    const shopsNotation = shopsPerSize[sizeResult.result.value] || '1d8+6';
    const shopCount = this.roller.rollDiceNotation(shopsNotation);
    rolls['shop_count'] = shopCount;

    const shops: string[] = [];
    const usedShopIndices = new Set<number>();

    for (let i = 0; i < shopCount; i++) {
      let shopRoll = this.roller.rollD100();
      let attempts = 0;

      // Avoid duplicates
      while (usedShopIndices.has(shopRoll) && attempts < 10) {
        shopRoll = this.roller.rollD100();
        attempts++;
      }

      usedShopIndices.add(shopRoll);
      const shopResult = TRADING_POST_TABLES.shops.lookup(shopRoll);
      shops.push(shopResult.value);
    }

    // Services (1d4+1)
    const serviceCount = this.roller.rollDiceNotation('1d4+1');
    rolls['service_count'] = serviceCount;

    const services: string[] = [];
    for (let i = 0; i < serviceCount; i++) {
      const serviceRoll = this.roller.rollD20();
      const serviceResult = TRADING_POST_TABLES.services.lookup(serviceRoll);
      services.push(serviceResult.value);
    }

    // Always include Inn and Bazaar (default places)
    if (!shops.some((s) => s.includes('Bazaar'))) {
      shops.unshift('General Store/Bazaar (Basic)');
    }
    if (!services.some((s) => s.includes('Inn'))) {
      services.unshift('Inn/Lodging');
    }

    // Calculate population estimate based on density and size
    const populationEstimate = this.estimatePopulation(
      sizeResult.result.value,
      popDensityResult.result.value
    );

    // Create settlement object
    const settlement: Settlement = {
      type: SettlementType.TRADING_POST,
      name: options.name || this.generateName(),
      origin: originResult.value as Origin,
      age: ageResult.result.value as Age,
      ageRoll: ageResult.roll,
      specialty: specialtyResult.value as Specialty,
      visitorsFlow: visitorFlowResult.result.value as VisitorFlow,
      visitorsFlowRoll: visitorFlowResult.roll,
      condition: conditionResult.result.value as Condition,
      conditionRoll: conditionResult.roll,
      size: sizeResult.result.value as SettlementSize,
      sizeRoll: sizeResult.roll,
      populationDensity: popDensityResult.result.value as PopulationDensity,
      populationDensityRoll: popDensityResult.roll,
      estimatedPopulation: populationEstimate,
      leadership: leadershipResult.value as Leadership,
      leadershipRoll,
      lawEnforcement: lawEnforcementResult.result.value as LawEnforcement,
      lawEnforcementRoll,
      crimeRate: crimeRateResult.result.value as CrimeRate,
      crimeRateRoll: crimeRateResult.roll,
      wealthLevel: wealthResult.result.value as Wealth,
      wealthRoll,
      shops,
      services,
      placesOfWorship: [],
      createdAt: new Date(),
      seed: this.roller as unknown as number,
      rolls,
    };

    return settlement;
  }

  /**
   * Estimate population based on size and density
   */
  private estimatePopulation(size: string, density: string): number {
    const sizeMultipliers: Record<string, number> = {
      Tiny: 10,
      Minute: 20,
      Small: 50,
      Medium: 150,
      Large: 400,
      Huge: 1000,
    };

    const densityMultipliers: Record<string, number> = {
      Deserted: 0.2,
      Solitary: 0.4,
      Balanced: 0.7,
      Crowded: 1.0,
      Overwhelming: 1.3,
    };

    const basePopulation = sizeMultipliers[size] || 100;
    const densityFactor = densityMultipliers[density] || 0.7;

    return Math.round(basePopulation * densityFactor);
  }

  /**
   * Generate a random trading post name
   */
  private generateName(): string {
    const prefixes = [
      'The',
      'Old',
      'New',
      "Traveler's",
      'Golden',
      'Silver',
      'Red',
      'Blue',
      'Green',
    ];
    const suffixes = [
      'Inn',
      'Post',
      'Waystation',
      'Crossroads',
      'Haven',
      'Rest',
      'Stop',
      'Hall',
      'Lodge',
      'Tavern',
      'Market',
    ];

    const prefix = prefixes[Math.floor(Math.random() * prefixes.length)];
    const suffix = suffixes[Math.floor(Math.random() * suffixes.length)];

    return `${prefix} ${suffix}`;
  }

  /**
   * Generate multiple trading posts
   */
  generateMultiple(count: number, options?: TradingPostGeneratorOptions): Settlement[] {
    return Array.from({ length: count }, (_, i) =>
      this.generate({
        ...options,
        name: options?.name ? `${options.name} ${i + 1}` : undefined,
      })
    );
  }
}

/**
 * Quick generation helper
 */
export function generateTradingPost(seed?: number): Settlement {
  const generator = new TradingPostGenerator(seed);
  return generator.generate();
}

/**
 * Generate multiple trading posts
 */
export function generateTradingPosts(count: number, baseSeed?: number): Settlement[] {
  const results: Settlement[] = [];
  for (let i = 0; i < count; i++) {
    const seed = baseSeed ? baseSeed + i : undefined;
    results.push(generateTradingPost(seed));
  }
  return results;
}
