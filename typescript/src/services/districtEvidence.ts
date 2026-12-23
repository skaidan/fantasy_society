/**
 * Reads the evidence for `wealthScores` (see `districtWealth.ts`) from a city: the footprints of
 * the buildings of each district, the district polygon, the distance to the city centre and the
 * walls.
 */

import type { City } from '../models/City';
import type { Building, District } from '../types/city-config.types';
import { calculatePolygonCenter, isPointInPolygon, isPolygonRing } from '../utils/geometry';
import type { BuildingCounts } from './districtCharacter';
import { median, type DistrictEvidence } from './districtWealth';

type Ring = Array<[number, number]>;

/** Shoelace area of a ring; 0 for fewer than 3 points. */
function ringArea(ring: Ring): number {
  if (ring.length < 3) return 0;
  let area = 0;
  for (let i = 0; i < ring.length; i++) {
    const [x1, y1] = ring[i];
    const [x2, y2] = ring[(i + 1) % ring.length];
    area += (x1 * y2 - x2 * y1) / 2;
  }
  return Math.abs(area);
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

/** The outer rings of the polygons in a feature (a GeometryCollection of polygons, or a MultiPolygon). */
function outerRings(feature: unknown): Ring[] {
  if (!isRecord(feature)) return [];
  const rings: Ring[] = [];
  if (Array.isArray(feature.geometries)) {
    for (const geometry of feature.geometries) {
      if (!isRecord(geometry) || !Array.isArray(geometry.coordinates)) continue;
      const outer: unknown = geometry.coordinates[0];
      if (isPolygonRing(outer)) rings.push(outer);
    }
  } else if (Array.isArray(feature.coordinates)) {
    for (const polygon of feature.coordinates) {
      const outer: unknown = Array.isArray(polygon) ? polygon[0] : undefined;
      if (isPolygonRing(outer)) rings.push(outer);
    }
  }
  return rings;
}

/**
 * The city centre: the middle of the plazas when the map has any, else the middle of the
 * buildings. Null when neither exists.
 */
function cityCentre(city: City, buildings: readonly Building[]): [number, number] | null {
  const plazas = outerRings(city.getFeatureById('squares'))
    .map((ring) => calculatePolygonCenter(ring))
    .filter((c): c is [number, number] => c !== null);
  const points =
    plazas.length > 0
      ? plazas
      : buildings
          .map((b) => calculatePolygonCenter(b.coordinates))
          .filter((c): c is [number, number] => c !== null);
  return calculatePolygonCenter(points);
}

/** The evidence of each district, in the order of `districts`. */
export function districtEvidence(
  city: City,
  districts: readonly District[],
  buildings: readonly Building[],
  districtCounts: ReadonlyMap<string, BuildingCounts>
): DistrictEvidence[] {
  const areas = new Map<string, number[]>();
  for (const building of buildings) {
    if (building.districtId === '' || building.area <= 0) continue;
    const list = areas.get(building.districtId) ?? [];
    list.push(building.area);
    areas.set(building.districtId, list);
  }
  const centre = cityCentre(city, buildings);
  const walls = outerRings(city.getWallsFeature()).filter((ring) => ring.length >= 3);

  return districts.map((district): DistrictEvidence => {
    const own = areas.get(district.id) ?? [];
    const here: [number, number] = [district.centerLon, district.centerLat];
    return {
      buildingCount: own.length,
      medianArea: median(own),
      area: ringArea(district.boundaries),
      centreDistance:
        centre === null || district.boundaries.length === 0
          ? null
          : Math.hypot(here[0] - centre[0], here[1] - centre[1]),
      insideWalls: walls.length === 0 ? null : walls.some((ring) => isPointInPolygon(here, ring)),
      counts: districtCounts.get(district.id) ?? {},
    };
  });
}
