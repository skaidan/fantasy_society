/**
 * Society Type Definitions
 *
 * Complete TypeScript interfaces for all society generation components:
 * - Factions and their hierarchies
 * - NPCs with traits and relationships
 * - Economic systems and resources
 * - Social hierarchies and class structures
 * - Conflicts and alliances
 * - Overall Society container
 */

// ==================== SOCIETY ROOT ====================

export interface Society {
  id: string;
  name: string;
  cityId: string;

  // Core components
  factions: Faction[];
  npcs: NPC[];
  economy: Economy;
  hierarchy: SocialHierarchy;
  culture: Culture;
  conflicts: Conflict[];

  // Metadata
  generatedAt: Date;
  seed: number; // For reproducibility
  version: string;
}

// ==================== FACTIONS ====================

export type FactionType =
  'guild' | 'cult' | 'government' | 'rebel' | 'merchant' | 'noble' | 'criminal' | 'military';

export interface Faction {
  id: string;
  name: string;
  type: FactionType;
  description: string;

  // Hierarchy
  leader: string; // NPC ID
  members: string[]; // NPC IDs
  influence: number; // 0-100
  reputation: number; // -100 to 100 (negative = notorious)

  // Goals and beliefs
  primaryGoal: Goal;
  secondaryGoals: Goal[];
  beliefs: Belief[];

  // Relationships
  rivals: FactionRelation[];
  allies: FactionRelation[];
  enemies: FactionRelation[];

  // Resources
  wealth: number;
  territories: string[];
  baseLocation?: string;

  // Status
  isActive: boolean;
  foundedYear?: number;
}

export interface Goal {
  id: string;
  description: string;
  importance: 'critical' | 'major' | 'minor';
  status: 'active' | 'achieved' | 'abandoned';
}

export interface Belief {
  id: string;
  statement: string;
  priority: 'core' | 'important' | 'peripheral';
}

export interface FactionRelation {
  factionId: string;
  intensity: number; // 0-100 (strength of relationship)
  history: RelationshipEvent[];
  status: 'stable' | 'escalating' | 'resolving';
}

export interface RelationshipEvent {
  year: number;
  description: string;
  impact: number; // -100 to 100 impact on relationship
}

// ==================== NPCs ====================

export interface NPC {
  id: string;
  name: string;
  age: number;
  gender: 'male' | 'female' | 'other' | 'unknown';

  // Role and faction
  profession: string;
  title?: string;
  faction: string | 'independent'; // Faction ID or 'independent'
  role: 'leader' | 'member' | 'associate' | 'rival';

  // Personality
  archetype: NPCArchetype;
  traits: string[];
  motivations: Motivation[];
  fears: string[];
  desires: string[];

  // Social
  relationships: NPCRelationship[];
  reputation: number; // -100 to 100
  influence: number; // 0-100

  // Status
  isAlive: boolean;
  wealth: number; // Estimated personal wealth
  knownSecrets: string[];
}

export type NPCArchetype =
  | 'hero'
  | 'villain'
  | 'mentor'
  | 'trickster'
  | 'lover'
  | 'sage'
  | 'rebel'
  | 'caretaker'
  | 'innocent'
  | 'explorer'
  | 'magician'
  | 'merchant';

export interface Motivation {
  id: string;
  type: 'power' | 'wealth' | 'love' | 'knowledge' | 'revenge' | 'redemption' | 'freedom' | 'family';
  description: string;
  strength: number; // 0-100
}

export interface NPCRelationship {
  targetId: string; // Other NPC ID
  type:
    | 'ally'
    | 'enemy'
    | 'friend'
    | 'rival'
    | 'mentor'
    | 'student'
    | 'family'
    | 'love'
    | 'professional';
  affinity: number; // -100 to 100
  history: string[];
}

// ==================== ECONOMY ====================

export interface Economy {
  gdp: number; // Relative wealth
  primaryResources: Resource[];
  secondaryResources: Resource[];
  trades: Trade[];
  wealth: WealthDistribution;

  // Key figures
  majorMerchants: string[]; // NPC IDs
  primaryArtisans: string[]; // NPC IDs

  // Economic systems
  currencies: Currency[];
  markets: Market[];

  economicStability: number; // 0-100
  gdpPerCapita: number;
}

export interface Resource {
  id: string;
  name: string;
  type: 'raw' | 'refined' | 'luxury' | 'agricultural';
  abundance: number; // 0-100
  source: string; // Where it comes from
  producingFactions: string[]; // Faction IDs
}

export interface Trade {
  id: string;
  exporter: string; // Faction ID
  importer: string; // Faction ID
  resource: string; // Resource ID
  quantity: number;
  profitability: number; // -100 to 100
}

export interface WealthDistribution {
  gini: number; // 0-100 (inequality coefficient)
  upperClass: number; // 0-100 percentage
  middleClass: number;
  lowerClass: number;
  poverty: number;
}

export interface Currency {
  id: string;
  name: string;
  symbol: string;
  minter: string; // Faction ID that controls it
  stability: number; // 0-100
}

export interface Market {
  id: string;
  name: string;
  primaryGoods: string[]; // Resource IDs
  dominantFaction: string; // Faction ID
  prosperity: number; // 0-100
  safety: number; // 0-100
}

// ==================== SOCIAL HIERARCHY ====================

export interface SocialHierarchy {
  classes: SocialClass[];
  powerStructure: PowerRelation[];
  statusSystem: StatusLevel[];
  mobilityRate: number; // 0-100 (how easy to move between classes)
}

export interface SocialClass {
  id: string;
  name: string;
  rank: number;
  members: string[]; // NPC IDs
  typical_professions: string[];
  wealth_range: [number, number];
  political_power: number; // 0-100
  population_percentage: number;
}

export interface PowerRelation {
  superior: string; // NPC or Faction ID
  subordinate: string; // NPC or Faction ID
  type: 'feudal' | 'hierarchical' | 'contractual' | 'coercive';
  stability: number; // 0-100
}

export interface StatusLevel {
  id: string;
  name: string;
  rank: number;
  requirements: string[];
  perks: string[];
  members: string[]; // NPC IDs
}

// ==================== CULTURE ====================

export interface Culture {
  name: string;
  values: CulturalValue[];
  traditions: Tradition[];
  taboos: string[];
  languages: string[];
  arts: ArtForm[];

  // Characteristics
  progressiveness: number; // 0-100 (traditional vs modern)
  materialism: number; // 0-100
  collectivism: number; // 0-100 (communal vs individualistic)
  militarism: number; // 0-100
}

export interface CulturalValue {
  id: string;
  value: string;
  importance: number; // 0-100
  supported_by_factions: string[]; // Faction IDs
  opposed_by_factions: string[];
}

export interface Tradition {
  id: string;
  name: string;
  type: 'religious' | 'secular' | 'martial' | 'artistic' | 'ceremonial';
  frequency: 'daily' | 'weekly' | 'seasonal' | 'annual' | 'rare';
  participants: string[]; // NPC IDs or Faction IDs
}

export interface ArtForm {
  id: string;
  name: string;
  practitioners: string[]; // NPC IDs
  style: string;
  popularity: number; // 0-100
}

// ==================== CONFLICTS ====================

export interface Conflict {
  id: string;
  name: string;
  type: 'rivalry' | 'feud' | 'war' | 'cold_war' | 'ideological';

  // Parties involved
  parties: ConflictParty[];

  // Conflict details
  cause: string;
  intensity: number; // 0-100
  duration: number; // in years

  // History
  history: ConflictEvent[];

  // Status
  status: 'active' | 'dormant' | 'resolved' | 'escalating';
  resolution_path?: string;
}

export interface ConflictParty {
  id: string; // NPC or Faction ID
  role: 'primary' | 'secondary' | 'supporter' | 'neutral';
  commitment: number; // 0-100
}

export interface ConflictEvent {
  year: number;
  description: string;
  significance: number; // 0-100
  outcome: 'victory' | 'defeat' | 'stalemate' | 'negotiation';
}

// ==================== UTILITY TYPES ====================

export interface GenerationOptions {
  seed?: number;
  populationSize?: number;
  conflictDensity?: number; // 0-100
  economicComplexity?: number; // 0-100
  hierarchyStrictness?: number; // 0-100
  magicPresence?: number; // 0-100
}

export interface GenerationReport {
  societyId: string;
  generatedAt: Date;
  statistics: {
    npcCount: number;
    factionCount: number;
    conflictCount: number;
    averageFactionSize: number;
    economicStability: number;
  };
  warnings: string[];
  metadata: Record<string, unknown>;
}
