import type { CityExport } from '../types/city.types';

/**
 * City model - wraps CityExport type and provides utility methods
 */
export class City {
  constructor(private readonly data: CityExport) {}

  /**
   * Get the raw city export data
   */
  getRawData(): CityExport {
    return this.data;
  }

  /**
   * Get features array
   */
  getFeatures(): CityExport['features'] {
    return this.data.features;
  }

  /**
   * Get feature by ID
   */
  getFeatureById(id: string): CityExport['features'][number] | undefined {
    return this.data.features.find(
      (feature: CityExport['features'][number]) =>
        typeof feature === 'object' &&
        feature !== null &&
        'id' in feature &&
        (feature as Record<string, unknown>).id === id
    );
  }

  /**
   * Get metadata feature
   */
  getMetadata(): CityExport['features'][number] | null {
    return this.getFeatureById('values') || null;
  }

  /**
   * Get buildings feature
   */
  getBuildingsFeature(): CityExport['features'][number] | null {
    return this.getFeatureById('buildings') || null;
  }

  /**
   * Get roads feature
   */
  getRoadsFeature(): CityExport['features'][number] | null {
    return this.getFeatureById('roads') || null;
  }

  /**
   * Get districts feature
   */
  getDistrictsFeature(): CityExport['features'][number] | null {
    return this.getFeatureById('districts') || null;
  }

  /**
   * Get water feature
   */
  getWaterFeature(): CityExport['features'][number] | null {
    return this.getFeatureById('water') || null;
  }

  /**
   * Get rivers feature
   */
  getRiversFeature(): CityExport['features'][number] | null {
    return this.getFeatureById('rivers') || null;
  }

  /**
   * Get walls feature
   */
  getWallsFeature(): CityExport['features'][number] | null {
    return this.getFeatureById('walls') || null;
  }

  /**
   * Get green spaces feature
   */
  getGreensFeature(): CityExport['features'][number] | null {
    return this.getFeatureById('greens') || null;
  }

  /**
   * Count total features
   */
  getFeatureCount(): number {
    return this.data.features.length;
  }

  /**
   * Get all feature IDs
   */
  getFeatureIds(): string[] {
    return this.data.features
      .filter(
        (feature: CityExport['features'][number]) =>
          typeof feature === 'object' && feature !== null && 'id' in feature
      )
      .map(
        (feature: CityExport['features'][number]) =>
          (feature as Record<string, unknown>).id as string
      );
  }
}
