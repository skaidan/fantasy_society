/**
 * City Analyzer Service
 *
 * Analyzes the GeoJSON city export to extract:
 * - District information
 * - Building data and location
 * - Infrastructure mapping
 * - Geographic characteristics
 */

import type { City } from '../models/City';
import type { District, Building, BuildingType } from '../types/city-config.types';

interface BuildingCoordinates {
  coordinates: Array<[number, number]>;
}

interface DistrictsFeature {
  id: string;
  geometries: Array<{
    type: 'Polygon';
    name?: string;
    coordinates: Array<Array<[number, number]>>;
  }>;
}

export class CityAnalyzer {
  constructor(private city: City) {}

  /**
   * Extract all districts from city
   */
  getDistricts(): District[] {
    const districtsFeature = this.city.getDistrictsFeature() as DistrictsFeature | null;
    if (!districtsFeature?.geometries) {
      return [];
    }

    return districtsFeature.geometries.map((geom, index) => {
      const name = geom.name || `District ${index + 1}`;
      const coordinates = geom.coordinates[0] || []; // First ring (outer boundary)

      // Calculate center
      const center = this.calculatePolygonCenter(coordinates);

      return {
        id: `district_${index}`,
        name,
        wealth: 'moderate' as const,
        type: 'mixed' as const,
        population: 0, // Will be calculated later
        centerLon: center[0],
        centerLat: center[1],
        boundaries: coordinates,
        buildings: [], // Will be populated
        guards: 0,
        majorNPCs: [],
        businesses: [],
        hasMarket: false,
        hasTemple: false,
        hasTavern: false,
        hasGuardHouse: false,
        buildingCount: 0,
        nobleSeries: 0,
        merchantHouses: 0,
        craftsmans: 0,
        commonHouses: 0,
        publicBuildings: 0,
      };
    });
  }

  /**
   * Extract all buildings from city
   */
  getBuildings(): Building[] {
    const buildingsFeature = this.city.getBuildingsFeature() as BuildingCoordinates | null;
    if (!buildingsFeature?.coordinates) {
      return [];
    }

    const districts = this.getDistricts();

    return buildingsFeature.coordinates.map((coords, index) => {
      // Handle nested array structure: buildings[index][0] is the actual polygon
      let polygonCoords: Array<[number, number]>;

      if (Array.isArray(coords) && coords.length > 0 && Array.isArray(coords[0])) {
        if (Array.isArray(coords[0][0]) && typeof coords[0][0][0] === 'number') {
          // coords is [[[lon, lat], ...]]
          polygonCoords = coords[0] as unknown as Array<[number, number]>;
        } else {
          // coords is [[lon, lat], ...]
          polygonCoords = coords as unknown as Array<[number, number]>;
        }
      } else {
        // Fallback
        polygonCoords = [];
      }

      if (polygonCoords.length === 0) {
        return {
          id: `building_${index}`,
          coordinates: [],
          type: 'common_house' as const,
          districtId: '',
          wealth: 'moderate' as const,
          condition: 'good' as const,
          floors: 1,
          area: 0,
          inhabitants: 0,
          capacity: 0,
          owner: null,
          occupants: [],
          profession: null,
          businesses: [],
          features: [],
          isAbandonded: false,
          isCrisis: false,
        };
      }

      // Find which district contains this building
      const district = this.findBuildingDistrict(polygonCoords, districts);
      const districtId = district?.id || '';

      return {
        id: `building_${index}`,
        coordinates: polygonCoords,
        type: 'common_house' as const,
        districtId,
        wealth: district?.wealth || ('moderate' as const),
        condition: 'good' as const,
        floors: 1,
        area: this.calculatePolygonArea(polygonCoords),
        inhabitants: 0, // Will be calculated
        capacity: 0, // Will be calculated
        owner: null,
        occupants: [],
        profession: null,
        businesses: [],
        features: [],
        isAbandonded: false,
        isCrisis: false,
      };
    });
  }

  /**
   * Analyze building distribution by type across city
   */
  analyzeBuildingDistribution(): {
    totalBuildings: number;
    buildingsByType: Record<BuildingType, number>;
    buildingsByDistrict: Record<string, number>;
    averageBuildingArea: number;
  } {
    const buildings = this.getBuildings();
    const buildingsByType: Record<string, number> = {
      noble_estate: 0,
      merchant_house: 0,
      craftsman_workshop: 0,
      common_house: 0,
      tenement: 0,
      temple: 0,
      tavern: 0,
      inn: 0,
      market: 0,
      guardhouse: 0,
      administrative: 0,
      warehouse: 0,
      mill: 0,
      forge: 0,
      other: 0,
    };

    const buildingsByDistrict: Record<string, number> = {};
    let totalArea = 0;

    for (const building of buildings) {
      buildingsByType[building.type as unknown as string]++;
      buildingsByDistrict[building.districtId] =
        (buildingsByDistrict[building.districtId] || 0) + 1;
      totalArea += building.area;
    }

    return {
      totalBuildings: buildings.length,
      buildingsByType: buildingsByType as Record<BuildingType, number>,
      buildingsByDistrict,
      averageBuildingArea: buildings.length > 0 ? totalArea / buildings.length : 0,
    };
  }

  /**
   * Calculate geographic center of a polygon
   */
  private calculatePolygonCenter(coordinates: Array<[number, number]>): [number, number] {
    if (coordinates.length === 0) {
      return [0, 0];
    }

    let sumLon = 0;
    let sumLat = 0;

    for (const [lon, lat] of coordinates) {
      sumLon += lon;
      sumLat += lat;
    }

    return [sumLon / coordinates.length, sumLat / coordinates.length];
  }

  /**
   * Calculate area of polygon (simplified)
   */
  private calculatePolygonArea(coordinates: Array<[number, number]>): number {
    if (coordinates.length < 3) {
      return 0;
    }

    let area = 0;
    for (let i = 0; i < coordinates.length; i++) {
      const [x1, y1] = coordinates[i];
      const [x2, y2] = coordinates[(i + 1) % coordinates.length];
      area += (x1 * y2 - x2 * y1) / 2;
    }

    return Math.abs(area);
  }

  /**
   * Check if a point is inside a polygon (simplified check)
   */
  private pointInPolygon(point: [number, number], polygon: Array<[number, number]>): boolean {
    const [x, y] = point;
    let inside = false;

    for (let i = 0, j = polygon.length - 1; i < polygon.length; j = i++) {
      const [xi, yi] = polygon[i];
      const [xj, yj] = polygon[j];

      const intersect = yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi;
      if (intersect) {
        inside = !inside;
      }
    }

    return inside;
  }

  /**
   * Find which district contains a building
   */
  private findBuildingDistrict(
    buildingCoords: Array<[number, number]>,
    districts: District[]
  ): District | null {
    // Use the center of the building polygon
    const buildingCenter = this.calculatePolygonCenter(buildingCoords);

    for (const district of districts) {
      if (this.pointInPolygon(buildingCenter, district.boundaries)) {
        return district;
      }
    }

    return null;
  }

  /**
   * Get metadata about the city
   */
  getCityMetadata(): Record<string, unknown> {
    const metadata = this.city.getMetadata() as Record<string, unknown> | null;
    if (!metadata) {
      return {};
    }

    return metadata;
  }

  /**
   * Analyze city structure
   */
  analyzeCityStructure() {
    const districts = this.getDistricts();
    const buildings = this.getBuildings();
    const distribution = this.analyzeBuildingDistribution();

    return {
      districtCount: districts.length,
      buildingCount: buildings.length,
      averageBuildingsPerDistrict: districts.length > 0 ? buildings.length / districts.length : 0,
      distribution,
      metadata: this.getCityMetadata(),
    };
  }
}
