/**
 * Geometry utilities for coordinate operations and calculations
 */

export interface Coordinates {
  longitude: number;
  latitude: number;
}

/** A [longitude, latitude] pair. */
export type Position = [number, number];

/** Type guard for a [x, y] pair of numbers. */
export function isPosition(value: unknown): value is Position {
  return (
    Array.isArray(value) &&
    value.length >= 2 &&
    typeof value[0] === 'number' &&
    typeof value[1] === 'number'
  );
}

/** Type guard for a ring of positions (an outline of a polygon). */
export function isPolygonRing(value: unknown): value is Position[] {
  return Array.isArray(value) && value.every(isPosition);
}

export interface Bounds {
  minX: number;
  minY: number;
  maxX: number;
  maxY: number;
}

/**
 * Calculate bounds from a list of coordinate arrays [lng, lat]
 */
export function calculateBounds(coordinates: Array<[number, number]>): Bounds | null {
  if (coordinates.length === 0) {
    return null;
  }

  let minX = coordinates[0][0];
  let maxX = coordinates[0][0];
  let minY = coordinates[0][1];
  let maxY = coordinates[0][1];

  for (const [x, y] of coordinates) {
    minX = Math.min(minX, x);
    maxX = Math.max(maxX, x);
    minY = Math.min(minY, y);
    maxY = Math.max(maxY, y);
  }

  return { minX, minY, maxX, maxY };
}

/**
 * Calculate distance between two coordinates using Haversine formula (approximate)
 * Returns distance in meters (using rough conversion)
 */
export function calculateDistance(coord1: [number, number], coord2: [number, number]): number {
  const [lng1, lat1] = coord1;
  const [lng2, lat2] = coord2;

  const R = 6371000; // Earth's radius in meters
  const dLat = toRadians(lat2 - lat1);
  const dLng = toRadians(lng2 - lng1);

  const a =
    Math.sin(dLat / 2) * Math.sin(dLat / 2) +
    Math.cos(toRadians(lat1)) * Math.cos(toRadians(lat2)) * Math.sin(dLng / 2) * Math.sin(dLng / 2);

  const c = 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
  return R * c;
}

/**
 * Check if a point is inside a polygon using ray casting algorithm
 */
export function isPointInPolygon(
  point: [number, number],
  polygon: Array<[number, number]>
): boolean {
  const [x, y] = point;
  let isInside = false;

  for (let i = 0, j = polygon.length - 1; i < polygon.length; j = i++) {
    const [xi, yi] = polygon[i];
    const [xj, yj] = polygon[j];

    const intersect = yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi;

    if (intersect) {
      isInside = !isInside;
    }
  }

  return isInside;
}

/**
 * Convert degrees to radians
 */
function toRadians(degrees: number): number {
  return (degrees * Math.PI) / 180;
}

/**
 * Calculate center point of a polygon
 */
export function calculatePolygonCenter(polygon: Array<[number, number]>): [number, number] | null {
  if (polygon.length === 0) {
    return null;
  }

  const sum = polygon.reduce((acc, [x, y]) => [acc[0] + x, acc[1] + y], [0, 0]);

  return [sum[0] / polygon.length, sum[1] / polygon.length];
}

/**
 * Check if two bounds overlap
 */
export function boundsOverlap(bounds1: Bounds, bounds2: Bounds): boolean {
  return !(
    bounds1.maxX <= bounds2.minX ||
    bounds1.minX >= bounds2.maxX ||
    bounds1.maxY <= bounds2.minY ||
    bounds1.minY >= bounds2.maxY
  );
}
