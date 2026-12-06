/**
 * City Configuration Types
 *
 * Type definitions for modeling the internal structure of cities:
 * - Buildings and their characteristics
 * - Districts and their properties
 * - Inhabitants and occupancy
 * - Building-to-NPC mapping
 * - Profession distribution
 * - Infrastructure and services
 */

// ==================== DISTRICT ====================

export type DistrictWealth = 'poor' | 'moderate' | 'wealthy' | 'mixed';
export type DistrictType = 'noble' | 'merchant' | 'craftsman' | 'residential' | 'mixed' | 'industrial' | 'temple' | 'administrative';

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
  nobleSeries: number;      // Noble estates
  merchantHouses: number;   // Merchant residences
  craftsmans: number;       // Workshops
  commonHouses: number;     // Common residences
  publicBuildings: number;  // Temples, inns, markets, etc.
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
  capacity: number;    // Maximum inhabitants
  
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

// ==================== OCCUPANCY & INHABITANTS ====================

export interface BuildingOccupancy {
  buildingId: string;
  buildingType: BuildingType;
  districtName: string;
  inhabitants: number;
  capacity: number;
  
  // People in building
  owner: NpcOccupant | null;         // Primary resident (noble, merchant, master)
  family: NpcOccupant[];             // Family members
  servants: NpcOccupant[];           // Servants, slaves, retainers
  apprentices: NpcOccupant[];        // Apprentices, trainees
  guests: NpcOccupant[];             // Temporary residents (inn/tavern)
  
  // Associated features
  profession: string | null;
  businesses: BusinessReference[];
}

export interface NpcOccupant {
  npcId: string;
  relationship: 'owner' | 'family' | 'servant' | 'apprentice' | 'guest' | 'employee';
  role: string; // "Master Blacksmith", "Servant", "Apprentice", etc.
}

export interface BusinessReference {
  businessId: string;
  businessName: string;
  type: BusinessType;
}

// ==================== PROFESSION & SKILLS ====================

export type ProfessionCategory = 
  | 'noble'
  | 'merchant'
  | 'craftsman'
  | 'laborer'
  | 'military'
  | 'clergy'
  | 'service'
  | 'scholar'
  | 'artist'
  | 'criminal'
  | 'other';

export interface ProfessionTemplate {
  id: string;
  name: string;
  category: ProfessionCategory;
  wealth: number; // Expected wealth level 0-100
  influence: number; // Expected influence level 0-100
  skills: string[];
  
  // Distribution
  targetDistribution: number; // Percentage of population
  buildingTypes: BuildingType[]; // Where these professions are found
  
  // Description
  description: string;
  typicalTitle?: string;
}

export interface Profession {
  id: string;
  npcId: string;
  templateId: string; // Reference to ProfessionTemplate
  name: string;
  category: ProfessionCategory;
  title?: string;
  skills: string[];
  experience: number; // 0-100
  reputation: number; // -100 to 100
  wealth: number; // 0-100
}

// ==================== BUSINESS ====================

export type BusinessType = 
  | 'blacksmith'
  | 'tailor'
  | 'carpenter'
  | 'mason'
  | 'alchemist'
  | 'bakery'
  | 'butchery'
  | 'brewing'
  | 'milling'
  | 'tanning'
  | 'merchant_house'
  | 'money_lender'
  | 'inn'
  | 'tavern'
  | 'brothel'
  | 'gambling_hall'
  | 'stable'
  | 'warehouse'
  | 'guild'
  | 'temple'
  | 'other';

export interface Business {
  id: string;
  name: string;
  type: BusinessType;
  
  // Location and ownership
  buildingId: string;
  owner: string; // NPC ID
  employees: string[]; // NPC IDs
  
  // Operation
  profitability: number; // -100 to 100
  reputation: number; // -100 to 100
  established: number; // Year
  
  // Supply and demand
  producedGoods: string[]; // Resource IDs
  neededGoods: string[]; // Resource IDs
  
  // Description
  description: string;
  specialtySkills: string[];
}

// ==================== POPULATION DISTRIBUTION ====================

export interface PopulationDistribution {
  totalPopulation: number;
  
  // By building type
  byBuildingType: {
    nobleSeries: number;
    merchantHouses: number;
    craftsmans: number;
    commonHouses: number;
    publicBuildings: number;
  };
  
  // By class
  byClass: {
    nobility: number;
    merchants: number;
    craftsmen: number;
    laborers: number;
    poor: number;
  };
  
  // By profession
  byProfession: {
    [profession: string]: number;
  };
  
  // Statistics
  averageHouseholdSize: number;
  averageBusinessEmployees: number;
  unhoused: number; // Homeless population
}

// ==================== CITY CONFIGURATION ====================

export interface CityConfiguration {
  cityId: string;
  name: string;
  
  // Geographic analysis
  size: 'small' | 'medium' | 'large';
  boundaryComplexity: number; // Vertex count
  
  // Population
  population: number;
  populationDensity: number;
  distribution: PopulationDistribution;
  
  // Districts
  districts: District[];
  
  // Buildings
  buildings: Building[];
  
  // Occupancy records
  occupancy: BuildingOccupancy[];
  
  // Businesses
  businesses: Business[];
  
  // Profession system
  professions: Profession[];
  professionTemplates: ProfessionTemplate[];
  
  // Infrastructure
  infrastructure: {
    totalGuards: number;
    totalMarkets: number;
    totalTemples: number;
    totalTaverns: number;
    guards: GuardStation[];
  };
  
  // Metadata
  generatedAt: Date;
  seed: number;
  version: string;
}

export interface GuardStation {
  id: string;
  buildingId: string;
  districtName: string;
  personnel: number;
  captain: string | null; // NPC ID
}

// ==================== CONFIGURATION GENERATION ====================

export interface CityConfigurationOptions {
  seed?: number;
  
  // Size classification
  forceSize?: 'small' | 'medium' | 'large';
  
  // Population overrides
  overridePopulation?: number;
  
  // Distribution preferences
  nobilityPercentage?: number;
  merchantPercentage?: number;
  craftsmanPercentage?: number;
  
  // Wealth distribution
  giniCoefficient?: number; // 0-100 inequality
  
  // Infrastructure
  guardDensity?: number; // Per capita
  marketSize?: number; // 0-100
  templeInfluence?: number; // 0-100
  
  // NPC generation
  generateNPCsForBuildings?: boolean;
  npcDensity?: number; // Per population
}

// ==================== CONFIGURATION REPORT ====================

export interface CityConfigurationReport {
  cityId: string;
  generatedAt: Date;
  
  statistics: {
    totalPopulation: number;
    totalBuildings: number;
    totalDistricts: number;
    totalBusinesses: number;
    totalGuards: number;
    averageHouseholdSize: number;
    averageBuildingOccupancy: number;
  };
  
  distribution: {
    noblePctg: number;
    merchantPctg: number;
    craftsmanPctg: number;
    laborerPctg: number;
    poorPctg: number;
  };
  
  warnings: string[];
  metadata: Record<string, unknown>;
}
