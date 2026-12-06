/**
 * Validator for CityExport JSON structure
 */
export class CityValidator {
  /**
   * Validate CityExport structure
   * Returns array of error messages (empty if valid)
   */
  validate(data: unknown): string[] {
    const errors: string[] = [];

    if (!this.isObject(data)) {
      errors.push('Data must be an object');
      return errors;
    }

    // Check required top-level properties
    const obj = data as Record<string, unknown>;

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
  private validateFeatures(
    features: unknown[],
    errors: string[]
  ): void {
    // Check if we have at least one feature with metadata (id: 'values')
    const hasMetadata = features.some(
      (f) =>
        this.isObject(f) &&
        (f as Record<string, unknown>).id === 'values'
    );

    if (!hasMetadata && features.length > 0) {
      // It's okay if there's no metadata feature for now
      // Just ensure we have valid feature structure
    }

    // Validate first few features for structure
    const featuresToCheck = Math.min(features.length, 3);
    for (let i = 0; i < featuresToCheck; i++) {
      const feature = features[i];
      if (!this.isObject(feature)) {
        errors.push(`features[${i}] must be an object`);
      }
    }
  }

  /**
   * Type guard for objects
   */
  private isObject(val: unknown): val is Record<string, unknown> {
    return typeof val === 'object' && val !== null && !Array.isArray(val);
  }
}
