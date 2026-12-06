/**
 * Type definitions for Medieval Fantasy City Generator JSON export
 * 
 * This file contains TypeScript interfaces for the JSON structure
 * exported by watabou's Medieval Fantasy City Generator.
 * 
 * @see https://watabou.itch.io/medieval-fantasy-city-generator
 */

/**
 * Coordinate pair (x, y)
 */
export interface Coordinate {
  x: number;
  y: number;
}

/**
 * Size dimensions (width, height)
 */
export interface Dimensions {
  width: number;
  height: number;
}

/**
 * Rectangular area with position and size
 */
export interface Bounds extends Coordinate, Dimensions {}

/**
 * Building in the city
 * 
 * Properties may vary - this is a preliminary structure
 * based on common patterns in city generators
 */
export interface Building extends Bounds {
  id?: number | string;
  type?: string;
  condition?: string;
  tags?: string[];
  [key: string]: unknown; // Allow additional fields
}

/**
 * Street or road segment
 */
export interface Street extends Bounds {
  id?: number | string;
  type?: string;
  [key: string]: unknown;
}

/**
 * District or zone in the city
 */
export interface District extends Bounds {
  id?: number | string;
  type?: string;
  name?: string;
  [key: string]: unknown;
}

/**
 * Landmark or point of interest
 */
export interface Landmark extends Coordinate {
  id?: number | string;
  type: string;
  name?: string;
  size?: "small" | "medium" | "large";
  width?: number;
  height?: number;
  [key: string]: unknown;
}

/**
 * Water feature or body of water
 */
export interface WaterFeature extends Bounds {
  id?: number | string;
  type?: string;
  [key: string]: unknown;
}

/**
 * City metadata and generation info
 */
export interface CityMetadata {
  seed?: number;
  size?: number;
  width?: number;
  height?: number;
  generated_at?: string;
  version?: string;
  [key: string]: unknown;
}

/**
 * Complete city export from the generator
 * 
 * NOTE: This is a preliminary structure based on common patterns.
 * The actual structure may differ - verify with actual JSON samples.
 */
export interface CityExport {
  // Metadata
  seed?: number;
  size?: number;
  width?: number;
  height?: number;
  metadata?: CityMetadata;
  
  // Main entities
  buildings?: Building[];
  streets?: Street[];
  districts?: District[];
  landmarks?: Landmark[];
  water?: WaterFeature[];
  
  // Allow additional fields for future compatibility
  [key: string]: unknown;
}

/**
 * Validation result for parsed city JSON
 */
export interface ValidationResult {
  valid: boolean;
  errors: string[];
  warnings: string[];
}

/**
 * Parser options
 */
export interface ParseOptions {
  strict?: boolean;        // If true, reject unknown fields
  validateRequired?: boolean; // If true, check for required fields
  version?: string;         // Expected format version
}
