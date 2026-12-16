/**
 * City Configuration Types
 *
 * Type definitions for modeling the internal structure of cities:
 * - Buildings and their characteristics
 * - Districts and their properties
 */

// ==================== DISTRICT ====================

export type DistrictWealth = 'poor' | 'moderate' | 'wealthy' | 'mixed';
export type DistrictType =
  | 'noble'
  | 'merchant'
  | 'craftsman'
  | 'residential'
  | 'mixed'
  | 'industrial'
  | 'temple'
  | 'administrative';

export interface District {
  id: string;
  name: string;
  wealth: DistrictWealth;
  type: DistrictType;
  population: number;

  // Geographic
  centerLon: number;
  centerLat: number;
  boundaries: Array<[number, number]>; // Polygon coordinates

  // Characteristics
  buildings: string[]; // Building IDs
  guards: number;
  majorNPCs: string[]; // NPC IDs of significant residents
  businesses: string[]; // Business IDs

  // Infrastructure
  hasMarket: boolean;
  hasTemple: boolean;
  hasTavern: boolean;
  hasGuardHouse: boolean;

  // Statistics
  buildingCount: number;
  nobleSeries: number; // Noble estates
  merchantHouses: number; // Merchant residences
  craftsmans: number; // Workshops
  commonHouses: number; // Common residences
  publicBuildings: number; // Temples, inns, markets, etc.
}

// ==================== BUILDING ====================

export type BuildingType =
  | 'noble_estate'
  | 'merchant_house'
  | 'craftsman_workshop'
  | 'common_house'
  | 'tenement'
  | 'temple'
  | 'tavern'
  | 'inn'
  | 'market'
  | 'guardhouse'
  | 'administrative'
  | 'warehouse'
  | 'mill'
  | 'forge'
  | 'other';

export type BuildingCondition = 'poor' | 'fair' | 'good' | 'excellent';

export interface Building {
  id: string;
  coordinates: Array<[number, number]>; // Polygon

  // Classification
  type: BuildingType;
  districtId: string;
  wealth: DistrictWealth;
  condition: BuildingCondition;

  // Physical characteristics
  floors: number;
  area: number; // Approximate square units

  // Occupancy
  inhabitants: number; // Current population
  capacity: number; // Maximum inhabitants

  // Ownership and operation
  owner: string | null; // NPC ID
  occupants: string[]; // NPC IDs living/working here
  profession: string | null; // Primary profession/purpose

  // Commerce
  businesses: string[]; // Business IDs

  // Amenities/Features
  features: BuildingFeature[];

  // Flags
  isAbandonded: boolean;
  isCrisis: boolean; // Fire, plague, etc.
}

export type BuildingFeature =
  | 'library'
  | 'forge'
  | 'workshop'
  | 'garden'
  | 'well'
  | 'storage'
  | 'shrine'
  | 'barracks'
  | 'kitchen'
  | 'stable'
  | 'cellar'
  | 'tower'
  | 'courtyard'
  | 'sewers';
