/**
 * Type definitions for Medieval Fantasy City Generator JSON export
 * 
 * Format: GeoJSON FeatureCollection (RFC 7946)
 * Version: 0.11.5
 * Generator: watabou's Medieval Fantasy City Generator
 * 
 * @see https://watabou.itch.io/medieval-fantasy-city-generator
 * @see https://geojson.org/
 */

// ============================================================================
// COORDINATE TYPES
// ============================================================================

/**
 * Coordinate pair [longitude, latitude] in GeoJSON format
 * Note: These are Cartesian coordinates, not actual geographic coordinates
 */
export type Coordinate = [number, number];

/**
 * LineString coordinates - array of coordinate pairs
 */
export type LineStringCoordinates = Coordinate[];

/**
 * LinearRing - closed LineString (first and last coordinates are the same)
 */
export type LinearRing = Coordinate[];

/**
 * Polygon coordinates - array of LinearRings (exterior + holes)
 */
export type PolygonCoordinates = LinearRing[];

/**
 * MultiPolygon coordinates - array of Polygon coordinate arrays
 */
export type MultiPolygonCoordinates = PolygonCoordinates[];

/**
 * MultiLineString coordinates - array of LineString coordinate arrays
 */
export type MultiLineStringCoordinates = LineStringCoordinates[];

/**
 * MultiPoint coordinates - array of coordinate pairs
 */
export type MultiPointCoordinates = Coordinate[];

// ============================================================================
// GEOMETRY TYPES
// ============================================================================

/**
 * Base geometry interface
 */
export interface BaseGeometry {
  type: string;
}

/**
 * Point geometry
 */
export interface Point extends BaseGeometry {
  type: 'Point';
  coordinates: Coordinate;
}

/**
 * MultiPoint geometry - multiple individual points
 */
export interface MultiPoint extends BaseGeometry {
  type: 'MultiPoint';
  coordinates: MultiPointCoordinates;
}

/**
 * LineString geometry - connected line of coordinates
 */
export interface LineString extends BaseGeometry {
  type: 'LineString';
  coordinates: LineStringCoordinates;
}

/**
 * MultiLineString geometry - multiple separate line strings
 */
export interface MultiLineString extends BaseGeometry {
  type: 'MultiLineString';
  coordinates: MultiLineStringCoordinates;
}

/**
 * Polygon geometry - closed areas with optional holes
 */
export interface Polygon extends BaseGeometry {
  type: 'Polygon';
  coordinates: PolygonCoordinates;
}

/**
 * MultiPolygon geometry - multiple separate polygons
 */
export interface MultiPolygon extends BaseGeometry {
  type: 'MultiPolygon';
  coordinates: MultiPolygonCoordinates;
}

/**
 * Any GeoJSON geometry type
 */
export type Geometry = 
  | Point 
  | MultiPoint 
  | LineString 
  | MultiLineString 
  | Polygon 
  | MultiPolygon;

// ============================================================================
// FEATURE TYPES
// ============================================================================

/**
 * City metadata and generation parameters
 */
export interface CityMetadata {
  id: 'values';
  type: 'FeatureCollection' | string;   // Metadata marker
  generator: 'mfcg';                    // Generator identifier
  version: string;                      // Format version (e.g., "0.11.5")
  roadWidth: number;                    // Street/road width
  wallThickness: number;                // Defensive wall thickness
  towerRadius: number;                  // Tower radius for walls
  riverWidth: number;                   // Width of river features
  [key: string]: unknown;               // Additional fields
}

/**
 * Individual feature in the city
 */
export interface Feature {
  type: string;
  id: string;                           // Feature identifier
  [key: string]: unknown;               // Allow additional properties
}

/**
 * Earth/boundary feature - outer perimeter of the city
 */
export interface EarthFeature extends Polygon {
  id: 'earth';
}

/**
 * Buildings feature - all building footprints
 */
export interface BuildingsFeature extends MultiPolygon {
  id: 'buildings';
}

/**
 * Roads feature - street and path network
 */
export interface RoadsFeature extends MultiLineString {
  id: 'roads';
}

/**
 * Water feature - lakes, ponds, water bodies
 */
export interface WaterFeature extends MultiPolygon {
  id: 'water';
}

/**
 * Rivers feature - flowing water and streams
 */
export interface RiversFeature extends MultiLineString {
  id: 'rivers';
}

/**
 * Walls feature - defensive walls and fortifications
 */
export interface WallsFeature extends MultiLineString {
  id: 'walls';
}

/**
 * Districts feature - neighborhoods and zones
 */
export interface DistrictsFeature extends MultiPolygon {
  id: 'districts';
}

/**
 * Greens feature - parks and green spaces
 */
export interface GreensFeature extends MultiPolygon {
  id: 'greens';
}

/**
 * Squares feature - public plazas and open areas
 */
export interface SquaresFeature extends MultiPolygon {
  id: 'squares';
}

/**
 * Trees feature - vegetation and tree locations
 */
export interface TreesFeature extends MultiPoint {
  id: 'trees';
}

/**
 * Fields feature - agricultural areas outside city
 */
export interface FieldsFeature extends MultiPolygon {
  id: 'fields';
}

/**
 * Prisms feature - 3D building models (optional)
 */
export interface PrismsFeature extends Feature {
  id: 'prisms';
}

/**
 * Planks feature - docks and platforms (optional)
 */
export interface PlanksFeature extends MultiPolygon {
  id: 'planks';
}

// ============================================================================
// FEATURECOLLECTION
// ============================================================================

/**
 * Complete city export - GeoJSON FeatureCollection
 */
export interface CityExport {
  type: 'FeatureCollection';
  features: Array<
    | CityMetadata
    | EarthFeature
    | BuildingsFeature
    | RoadsFeature
    | WaterFeature
    | RiversFeature
    | WallsFeature
    | DistrictsFeature
    | GreensFeature
    | SquaresFeature
    | TreesFeature
    | FieldsFeature
    | PrismsFeature
    | PlanksFeature
    | Feature  // Catch-all for unknown features
  >;
}

// ============================================================================
// UTILITY TYPES
// ============================================================================

/**
 * Validation result for parsed city JSON
 */
export interface ValidationResult {
  valid: boolean;
  errors: string[];
  warnings: string[];
  metadata?: CityMetadata;
}

/**
 * Parser options
 */
export interface ParseOptions {
  strict?: boolean;              // If true, reject unknown fields
  validateGeometry?: boolean;    // If true, validate GeoJSON geometry
  version?: string;              // Expected format version
}

/**
 * City summary statistics
 */
export interface CitySummary {
  buildingCount: number;
  roadSegmentCount: number;
  treeCount: number;
  districtCount: number;
  waterBodies: number;
  riverSegments: number;
  wallSegments: number;
  greenAreas: number;
  squares: number;
  fields: number;
  metadata: CityMetadata;
}

// ============================================================================
// HELPER TYPE GUARDS
// ============================================================================

/**
 * Type guard to check if feature is metadata
 */
export function isMetadataFeature(feature: unknown): feature is CityMetadata {
  return (
    typeof feature === 'object' &&
    feature !== null &&
    'id' in feature &&
    (feature as Record<string, unknown>).id === 'values'
  );
}

/**
 * Type guard to check if feature is buildings
 */
export function isBuildingsFeature(feature: unknown): feature is BuildingsFeature {
  return (
    typeof feature === 'object' &&
    feature !== null &&
    'id' in feature &&
    'type' in feature &&
    (feature as Record<string, unknown>).id === 'buildings' &&
    (feature as Record<string, unknown>).type === 'MultiPolygon'
  );
}

/**
 * Type guard to check if city export is valid
 */
export function isCityExport(data: unknown): data is CityExport {
  if (!data || typeof data !== 'object') return false;
  const obj = data as Record<string, unknown>;
  return obj.type === 'FeatureCollection' && Array.isArray(obj.features);
}
