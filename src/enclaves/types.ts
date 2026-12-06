/**
 * Type definitions for the Enclave generation system
 * Based on the Enclaves guide (Nord Games)
 */

export enum SettlementType {
  TRADING_POST = 'trading_post',
  VILLAGE = 'village',
  VILLA = 'villa',
  CITY = 'city',
  CAPITAL = 'capital',
}

export enum Origin {
  ACCIDENTAL = 'accidental',
  COMMERCIAL = 'commercial',
  CROSSROADS = 'crossroads',
  MILITARY = 'military',
  NEUTRAL_GROUND = 'neutral_ground',
  NATIVE = 'native',
  REST_STOP = 'rest_stop',
  NATURE_EXPERT = 'nature_expert',
}

export enum Age {
  RECENT = 'recent',
  ESTABLISHED = 'established',
  LONGEVAL = 'longeval',
  OLD = 'old',
  ANCIENT = 'ancient',
  UNKNOWN = 'unknown',
}

export enum VisitorFlow {
  DESERT = 'desert',
  GROUPS = 'groups',
  CLUSTERS = 'clusters',
  CROWDS = 'crowds',
  MASSES = 'masses',
}

export enum Condition {
  PRISTINE = 'pristine',
  GOOD = 'good',
  WORN = 'worn',
  POOR = 'poor',
  RUIN = 'ruin',
}

export enum SettlementSize {
  TINY = 'tiny',
  MINUTE = 'minute',
  SMALL = 'small',
  MEDIUM = 'medium',
  LARGE = 'large',
  HUGE = 'huge',
}

export enum PopulationDensity {
  DESERTED = 'deserted',
  SPARSE = 'sparse',
  BALANCED = 'balanced',
  CROWDED = 'crowded',
  OVERWHELMING = 'overwhelming',
}

export enum Leadership {
  NO_LEADER = 'no_leader',
  HEREDITARY = 'hereditary',
  MERCHANT_PRINCE = 'merchant_prince',
  CRIMINAL = 'criminal',
  OLIGARCHY = 'oligarchy',
  LOCAL_COUNCIL = 'local_council',
  ELECTED_LEADER = 'elected_leader',
  COMMUNE = 'commune',
}

export enum LawEnforcement {
  NONE = 'none',
  SHERIFF = 'sheriff',
  SMALL_GUARD = 'small_guard',
  WELL_EQUIPPED = 'well_equipped',
  OVERWHELMING = 'overwhelming',
}

export enum CrimeRate {
  CONSTANT = 'constant',
  HABITUAL = 'habitual',
  AVERAGE = 'average',
  INFREQUENT = 'infrequent',
  SCARCE = 'scarce',
}

export enum Wealth {
  NO_RESOURCES = 'no_resources',
  IMPOVERISHED = 'impoverished',
  AVERAGE = 'average',
  PROSPEROUS = 'prosperous',
  WEALTHY = 'wealthy',
  RICH = 'rich',
}

export enum Specialty {
  UNUSUAL_SHIPPING = 'unusual_shipping',
  FOOD_BEVERAGE = 'food_beverage',
  HOSPITALITY = 'hospitality',
  INFORMATION = 'information',
  CONNECTIONS = 'connections',
  UNSCRUPULOUS = 'unscrupulous',
}

export interface Modifier {
  field: string;
  value: number;
  description?: string;
}

export interface TableResult {
  value: string;
  description: string;
  modifiers?: Modifier[];
}

export interface DiceRoll {
  dice: string; // e.g., "d20", "d8", "d100"
  rolls: number[];
  total: number;
}

export interface EnclaveSeed {
  type: SettlementType;
  randomSeed?: number;
}

/**
 * Complete settlement data structure
 */
export interface Settlement {
  // Basic Information (Step 1)
  type: SettlementType;
  name: string;
  origin: Origin;
  age: Age;
  ageRoll: number;
  specialty?: Specialty;
  visitorsFlow: VisitorFlow;
  visitorsFlowRoll: number;
  condition: Condition;
  conditionRoll: number;
  size: SettlementSize;
  sizeRoll: number;

  // Community (Step 2)
  populationDensity: PopulationDensity;
  populationDensityRoll: number;
  estimatedPopulation?: number;
  leadership: Leadership;
  leadershipRoll: number;
  lawEnforcement: LawEnforcement;
  lawEnforcementRoll: number;
  crimeRate: CrimeRate;
  crimeRateRoll: number;
  wealthLevel: Wealth;
  wealthRoll: number;

  // Places of Interest (Step 3)
  shops: string[];
  services: string[];
  placesOfWorship: string[];

  // Metadata
  createdAt: Date;
  seed?: number;
  rolls: Record<string, number>; // Store all rolls for reproducibility
}

export interface TableRow {
  range: [number, number]; // [min, max]
  value: string;
  description: string;
  modifiers?: Record<string, number>;
}

export interface DiceTable {
  name: string;
  dice: string;
  rows: TableRow[];
}
