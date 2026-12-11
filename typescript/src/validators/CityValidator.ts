import type { CityExport } from '../types/city.types';
import { isCityExport } from '../types/city.types';

/** Result of validating unknown data as a city export. */
export type CityValidationResult =
  { ok: true; value: CityExport } | { ok: false; errors: string[] };

/**
 * Validator for CityExport JSON structure
 */
export class CityValidator {
  /**
   * Validate CityExport structure.
   * Returns the typed value when valid, otherwise the list of error messages.
   */
  validate(data: unknown): CityValidationResult {
    const errors = this.collectErrors(data);
    if (errors.length > 0) {
      return { ok: false, errors };
    }
    if (!isCityExport(data)) {
      return { ok: false, errors: ['Data is not a valid city export'] };
    }
    return { ok: true, value: data };
  }

  private collectErrors(data: unknown): string[] {
    const errors: string[] = [];

    if (!this.isObject(data)) {
      errors.push('Data must be an object');
      return errors;
    }

    // Check required top-level properties
    const obj = data;

    // Validate that it has type FeatureCollection
    if (obj.type !== 'FeatureCollection') {
      errors.push('type must be "FeatureCollection"');
    }

    // Check features array exists
    if (!Array.isArray(obj.features)) {
      errors.push('features must be an array');
    } else if (obj.features.length === 0) {
      errors.push('features array must not be empty');
    } else {
      this.validateFeatures(obj.features, errors);
    }

    return errors;
  }

  /**
   * Validate features array
   */
  private validateFeatures(features: unknown[], errors: string[]): void {
    features.forEach((feature, i) => {
      if (!this.isObject(feature)) {
        errors.push(`features[${i}] must be an object`);
        return;
      }
      if (typeof feature.type !== 'string') {
        errors.push(`features[${i}].type must be a string`);
      }
      if (feature.id === 'buildings' && !Array.isArray(feature.coordinates)) {
        errors.push(`features[${i}] (buildings) must have a coordinates array`);
      }
      if (feature.id === 'districts' && !Array.isArray(feature.geometries)) {
        errors.push(`features[${i}] (districts) must have a geometries array`);
      }
    });
  }

  /**
   * Type guard for objects
   */
  private isObject(val: unknown): val is Record<string, unknown> {
    return typeof val === 'object' && val !== null && !Array.isArray(val);
  }
}
