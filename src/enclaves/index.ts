/**
 * Enclave Generation System Index
 * Complete system for procedurally generating fantasy settlements
 */

export {
  TRADING_POST_TABLES,
  TRADING_POST_ORIGIN,
  TRADING_POST_AGE,
  TRADING_POST_SPECIALTY,
  TRADING_POST_VISITOR_FLOW,
  TRADING_POST_CONDITION,
  TRADING_POST_SIZE,
  TRADING_POST_POPULATION_DENSITY,
  TRADING_POST_LEADERSHIP,
  TRADING_POST_LAW_ENFORCEMENT,
  TRADING_POST_WEALTH,
  TRADING_POST_CRIME_RATE,
  TRADING_POST_SHOPS,
  TRADING_POST_SERVICES,
} from './tables-trading-post';

export {
  TradingPostGenerator,
  generateTradingPost,
  generateTradingPosts,
  type TradingPostGeneratorOptions,
} from './trading-post-generator';

export {
  DiceRoller,
  ModifierStack,
  EnclaveLookupTable,
  processTableLookup,
  type TableRow,
  type TableLookupResult,
} from './dice';

export {
  SettlementType,
  Origin,
  Age,
  VisitorFlow,
  Condition,
  SettlementSize,
  PopulationDensity,
  Leadership,
  LawEnforcement,
  CrimeRate,
  Wealth,
  Specialty,
  type Settlement,
  type EnclaveSeed,
  type Modifier,
  type DiceTable,
} from './types';
