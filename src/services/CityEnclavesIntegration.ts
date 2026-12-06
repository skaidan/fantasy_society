/**
 * City-Enclaves Integration Service
 *
 * Integrates city data from Medieval Fantasy City Generator
 * with a single generated enclave (settlement) sized according to city size.
 * Uses city boundary complexity to estimate city size and population.
 */

import { City } from '../models/City';
import { TradingPostGenerator, type TradingPostGeneratorOptions } from '../enclaves/trading-post-generator';
import { Settlement, SettlementType } from '../enclaves/types';

export interface CityEnclaveMapping {
  cityId: string;
  cityName: string;
  enclave: MappedEnclave;
  citySize: 'small' | 'medium' | 'large';
  createdAt: Date;
  seed: number;
}

export interface MappedEnclave {
  id: string;
  name: string;
  type: SettlementType;
  population: number;
  features: EnclaveFeatures;
  description: string;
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
 * Service to integrate city data with a single generated enclave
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
   * Generate city enclave mapping with single enclave sized by city complexity
   */
  generateCityEnclaves(enclaveName: string): CityEnclaveMapping {
    // Determine city size based on boundary complexity
    const citySize = this.determineCitySize();
    const population = this.calculatePopulationForSize(citySize);

    // Generate settlement for the enclave
    const settlement = this.generateSettlement();

    // Create mapped enclave
    const mappedEnclave: MappedEnclave = {
      id: `enclave_${this.seed}_0`,
      name: settlement.name,
      type: settlement.type,
      population,
      features: this.generateEnclaveFeatures(population),
      description: this.generateDescription(citySize, population),
    };

    return {
      cityId: this.generateCityId(),
      cityName: enclaveName,
      enclave: mappedEnclave,
      citySize,
      createdAt: new Date(),
      seed: this.seed,
    };
  }

  /**
   * Determine city size from boundary complexity (number of vertices in earth polygon)
   * Small: < 65 vertices
   * Medium: 65-85 vertices
   * Large: > 85 vertices
   */
  private determineCitySize(): 'small' | 'medium' | 'large' {
    const earthFeature = this.city.getFeatureById('earth');
    
    if (!earthFeature || typeof earthFeature !== 'object' || !('coordinates' in earthFeature)) {
      return 'medium'; // Default to medium
    }

    const coords = (earthFeature as Record<string, unknown>).coordinates as unknown;
    if (!Array.isArray(coords) || !Array.isArray(coords[0])) {
      return 'medium'; // Default to medium
    }

    const vertexCount = (coords[0] as unknown[]).length;

    if (vertexCount < 65) return 'small';
    if (vertexCount < 85) return 'medium';
    return 'large';
  }

  /**
   * Calculate population based on city size
   */
  private calculatePopulationForSize(citySize: 'small' | 'medium' | 'large'): number {
    // Use seed for deterministic variation within size category
    const seedRandom = ((this.seed * 9301 + 49297) % 233280) / 233280;

    switch (citySize) {
      case 'small':
        // Small cities: 300-800 inhabitants
        return Math.floor(300 + seedRandom * 500);
      case 'medium':
        // Medium cities: 800-2500 inhabitants
        return Math.floor(800 + seedRandom * 1700);
      case 'large':
        // Large cities: 2500-6000 inhabitants
        return Math.floor(2500 + seedRandom * 3500);
    }
  }

  /**
   * Generate settlement for the enclave
   */
  private generateSettlement(): Settlement {
    const options: TradingPostGeneratorOptions = {
      seed: this.seed,
    };
    return this.tradingPostGenerator.generate(options);
  }

  /**
   * Generate features for the enclave based on population
   */
  private generateEnclaveFeatures(population: number): EnclaveFeatures {
    // Prosperity levels based on population
    let prosperity: 'poor' | 'moderate' | 'wealthy';
    if (population < 500) {
      prosperity = 'poor';
    } else if (population < 2000) {
      prosperity = 'moderate';
    } else {
      prosperity = 'wealthy';
    }

    return {
      hasMarket: population > 400,
      hasTemple: population > 300,
      hasGuild: population > 1000,
      hasInn: population > 200,
      hasGuard: population > 500,
      prosperity,
      culture: this.generateCulture(),
      governmentType: this.generateGovernment(),
    };
  }

  /**
   * Generate culture for the enclave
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
    // Use seed to pick deterministically
    const index = Math.floor(((this.seed * 9301 + 49297) % 233280) / 233280 * cultures.length);
    return cultures[index];
  }

  /**
   * Generate government type for the enclave
   */
  private generateGovernment(): 'independent' | 'vassal' | 'mercenary' {
    const rand = ((this.seed * 9301 + 49297) % 233280) / 233280;
    if (rand < 0.4) return 'independent';
    if (rand < 0.7) return 'vassal';
    return 'mercenary';
  }

  /**
   * Generate a description of the enclave
   */
  private generateDescription(citySize: 'small' | 'medium' | 'large', population: number): string {
    const sizeDesc = {
      small: 'a small settlement',
      medium: 'a town of moderate size',
      large: 'a major city',
    };

    const popDesc = {
      poor: 'struggling with limited resources',
      moderate: 'managing with reasonable commerce',
      wealthy: 'thriving with active trade',
    };

    const prosperity = population < 500 ? 'poor' : population < 2000 ? 'moderate' : 'wealthy';
    return `${sizeDesc[citySize]} with approximately ${population.toLocaleString()} inhabitants, ${popDesc[prosperity as keyof typeof popDesc]}.`;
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


