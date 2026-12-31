/**
 * The one place the page imports the city library from: the TypeScript package of this
 * repository, by its source (not a copy, not the published package).
 */
export {
  AzgaarFormatError,
  BuildingClassifier,
  burgProfileSeed,
  City,
  errorMessage,
  exportUrl,
  isPointInPolygon,
  isPosition,
  MAX_WORLD_BYTES,
  nameSlug,
  parseWatabouUrl,
  planContext,
  profileFromJson,
  profileSeed,
  profileStem,
  readWorld,
  recipeOf,
  serializeCityProfile,
  worldBlock,
  worldProfiles,
} from '../../typescript/src';
export { aroundSpots } from '../../typescript/src/azgaar/around';
export { mapSvgOf } from '../../typescript/src/azgaar/read';
// two helpers the library keeps to itself: the page reads them by their file
export { isRecord, ringArea } from '../../typescript/src/utils/shape';
export type {
  Building,
  CityProfile,
  ParsedWatabouUrl,
  PlanContext,
  PlansRecipe,
  Position,
  ProfileSource,
  World,
  WorldBurg,
  WorldNotice,
  WorldNoticeCode,
  WorldState,
} from '../../typescript/src';
