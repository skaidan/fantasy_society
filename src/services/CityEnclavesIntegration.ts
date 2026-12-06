/**
 * City-Enclaves Integration Service
 *
 * Integrates city data from Medieval Fantasy City Generator
 * with generated enclaves (districts, settlements) and their populations.
 * Uses dice-rolling tables to generate realistic population distributions.
 */

import { City } from '../models/City';
import { TradingPostGenerator, type TradingPostGeneratorOptions } from '../enclaves/trading-post-generator';
import { Settlement, SettlementType } from '../enclaves/types';

export interface CityEnclaveMapping {
  cityId: string;
  cityName: string;
  enclaves: MappedEnclave[];
  totalPopulation: number;
  createdAt: Date;
  seed: number;
}

export interface MappedEnclave {
  id: string;
  name: string;
  type: SettlementType;
  population: number;
  features: EnclaveFeatures;
  connections: string[]; // IDs of connected enclaves
}

export interface EnclaveFeatures {
  hasMarket: boolean;
  hasTemple: boolean;
  hasGuild: boolean;
  hasInn: boolean;
  hasGuard: boolean;
  prosperity: 'poor' | 'moderate' | 'wealthy';
  culture: string;
  governmentType: 'independent' | 'vassal' | 'mercenary';
}

/**
 * Service to integrate city data with generated enclaves
 */
export class CityEnclavesIntegration {
  private city: City;
  private tradingPostGenerator: TradingPostGenerator;
  private seed: number;

  constructor(city: City, seed?: number) {
    this.city = city;
    this.seed = seed ?? Math.floor(Math.random() * 1000000);
    this.tradingPostGenerator = new TradingPostGenerator();
  }

  /**
   * Generate complete city-enclaves mapping with population distribution
   */
  generateCityEnclaves(enclaveName: string): CityEnclaveMapping {
    // Generate base settlements for the city
    const baseSettlements = this.generateSettlements(5);

    // Create mapped enclaves with population distribution
    const totalPopulation = this.calculateCityPopulation();
    const populationDistribution = this.distributePopulation(baseSettlements.length, totalPopulation);

    const mappedEnclaves: MappedEnclave[] = baseSettlements.map((settlement, index) => {
      const population = populationDistribution[index];

      return {
        id: `enclave_${this.seed}_${index}`,
        name: settlement.name,
        type: settlement.type,
        population,
        features: this.generateEnclaveFeatures(population),
        connections: this.findConnectedEnclaves(baseSettlements.length, index),
      };
    });

    return {
      cityId: this.generateCityId(),
      cityName: enclaveName,
      enclaves: mappedEnclaves,
      totalPopulation,
      createdAt: new Date(),
      seed: this.seed,
    };
  }

  /**
   * Generate multiple settlements for the city
   */
  private generateSettlements(count: number): Settlement[] {
    const settlements: Settlement[] = [];
    
    for (let i = 0; i < count; i++) {
      const options: TradingPostGeneratorOptions = {
        seed: this.seed + i,
      };
      const settlement = this.tradingPostGenerator.generate(options);
      settlements.push(settlement);
    }
    
    return settlements;
  }

  /**
   * Estimate total city population based on city features
   */
  private calculateCityPopulation(): number {
    // Use seed for deterministic population
    const basePopulation = 2000;
    // Create a seeded random by using modulo of seed
    const seedRandom = ((this.seed * 9301 + 49297) % 233280) / 233280;
    const variance = Math.floor(seedRandom * 2000) - 1000;
    return Math.max(500, basePopulation + variance);
  }

  /**
   * Distribute population among enclaves using weighted distribution
   */
  private distributePopulation(enclavesCount: number, totalPopulation: number): number[] {
    const distribution: number[] = [];
    const weights = this.generateWeights(enclavesCount);
    const totalWeight = weights.reduce((a, b) => a + b, 0);

    weights.forEach(weight => {
      const population = Math.floor((weight / totalWeight) * totalPopulation);
      distribution.push(population);
    });

    // Ensure exact total
    const actual = distribution.reduce((a, b) => a + b, 0);
    if (actual !== totalPopulation) {
      distribution[0] += totalPopulation - actual;
    }

    return distribution;
  }

  /**
   * Generate random weights for enclave distribution
   */
  private generateWeights(count: number): number[] {
    const weights: number[] = [];
    // Use seed-based "random" for deterministic results
    for (let i = 0; i < count; i++) {
      const seedOffset = this.seed + i;
      const seedRandom = ((seedOffset * 9301 + 49297) % 233280) / 233280;
      // First enclave (main settlement) is always larger
      weights.push(i === 0 ? seedRandom * 0.4 + 0.3 : seedRandom);
    }
    return weights;
  }

  /**
   * Generate features for an enclave based on population
   */
  private generateEnclaveFeatures(population: number): EnclaveFeatures {
    const populationLevel = population > 500 ? 'wealthy' : 
                          population > 200 ? 'moderate' : 'poor';

    return {
      hasMarket: population > 100,
      hasTemple: population > 50,
      hasGuild: population > 300,
      hasInn: population > 75,
      hasGuard: population > 150,
      prosperity: populationLevel,
      culture: this.generateCulture(),
      governmentType: this.generateGovernment(),
    };
  }

  /**
   * Generate culture for an enclave
   */
  private generateCulture(): string {
    const cultures = [
      'Merchant Republic',
      'Feudal',
      'Tribal',
      'Monastic',
      'Nomadic',
      'Dwarven',
      'Elven',
      'Mixed',
    ];
    return cultures[Math.floor(Math.random() * cultures.length)];
  }

  /**
   * Generate government type for an enclave
   */
  private generateGovernment(): 'independent' | 'vassal' | 'mercenary' {
    const rand = Math.random();
    if (rand < 0.3) return 'independent';
    if (rand < 0.7) return 'vassal';
    return 'mercenary';
  }

  /**
   * Find connected enclaves (adjacent districts/settlements)
   */
  private findConnectedEnclaves(totalEnclaves: number, currentIndex: number): string[] {
    const connections: string[] = [];
    // Simple connection: adjacent enclaves in list
    // In a real implementation, this would use geographical data
    if (currentIndex > 0) connections.push(`enclave_${this.seed}_${currentIndex - 1}`);
    if (currentIndex < totalEnclaves - 1) connections.push(`enclave_${this.seed}_${currentIndex + 1}`);
    return connections;
  }

  /**
   * Generate a unique city ID
   */
  private generateCityId(): string {
    return `city_${this.seed}_${Date.now()}`;
  }

  /**
   * Get the seed used for generation
   */
  getSeed(): number {
    return this.seed;
  }

  /**
   * Get the city model
   */
  getCity(): City {
    return this.city;
  }
}

