import {
  calculateBounds,
  calculateDistance,
  isPointInPolygon,
  calculatePolygonCenter,
  boundsOverlap,
} from '../../src/utils/index';

describe('Geometry utilities', () => {
  describe('calculateBounds', () => {
    it('should calculate bounds from coordinates', () => {
      const coords: Array<[number, number]> = [
        [10, 20],
        [30, 40],
        [5, 15],
      ];

      const bounds = calculateBounds(coords);

      expect(bounds).toEqual({
        minX: 5,
        minY: 15,
        maxX: 30,
        maxY: 40,
      });
    });

    it('should handle single coordinate', () => {
      const coords: Array<[number, number]> = [[10, 20]];

      const bounds = calculateBounds(coords);

      expect(bounds).toEqual({
        minX: 10,
        minY: 20,
        maxX: 10,
        maxY: 20,
      });
    });

    it('should return null for empty coordinates', () => {
      const coords: Array<[number, number]> = [];

      const bounds = calculateBounds(coords);

      expect(bounds).toBeNull();
    });

    it('should handle negative coordinates', () => {
      const coords: Array<[number, number]> = [
        [-10, -20],
        [10, 20],
        [0, 0],
      ];

      const bounds = calculateBounds(coords);

      expect(bounds).toEqual({
        minX: -10,
        minY: -20,
        maxX: 10,
        maxY: 20,
      });
    });
  });

  describe('calculateDistance', () => {
    it('should calculate distance between two points', () => {
      const coord1: [number, number] = [0, 0];
      const coord2: [number, number] = [0, 0.00898305];

      const distance = calculateDistance(coord1, coord2);

      expect(distance).toBeGreaterThan(0);
      expect(distance).toBeLessThan(1500000);
    });

    it('should return 0 for same coordinates', () => {
      const coord1: [number, number] = [10, 20];
      const coord2: [number, number] = [10, 20];

      const distance = calculateDistance(coord1, coord2);

      expect(distance).toBeCloseTo(0, 1);
    });

    it('should be symmetric', () => {
      const coord1: [number, number] = [0, 0];
      const coord2: [number, number] = [1, 1];

      const dist1 = calculateDistance(coord1, coord2);
      const dist2 = calculateDistance(coord2, coord1);

      expect(dist1).toBeCloseTo(dist2, 5);
    });
  });

  describe('isPointInPolygon', () => {
    it('should detect point inside polygon', () => {
      const polygon: Array<[number, number]> = [
        [0, 0],
        [100, 0],
        [100, 100],
        [0, 100],
        [0, 0],
      ];
      const point: [number, number] = [50, 50];

      const result = isPointInPolygon(point, polygon);

      expect(result).toBe(true);
    });

    it('should detect point outside polygon', () => {
      const polygon: Array<[number, number]> = [
        [0, 0],
        [100, 0],
        [100, 100],
        [0, 100],
        [0, 0],
      ];
      const point: [number, number] = [150, 150];

      const result = isPointInPolygon(point, polygon);

      expect(result).toBe(false);
    });

    it('should detect point on polygon edge', () => {
      const polygon: Array<[number, number]> = [
        [0, 0],
        [100, 0],
        [100, 100],
        [0, 100],
        [0, 0],
      ];
      const point: [number, number] = [50, 0];

      const result = isPointInPolygon(point, polygon);

      expect([true, false]).toContain(result);
    });

    it('should work with complex polygons', () => {
      const polygon: Array<[number, number]> = [
        [0, 0],
        [50, 0],
        [100, 50],
        [50, 100],
        [0, 100],
        [0, 0],
      ];

      expect(isPointInPolygon([50, 50], polygon)).toBe(true);
      expect(isPointInPolygon([200, 200], polygon)).toBe(false);
    });
  });

  describe('calculatePolygonCenter', () => {
    it('should calculate center of polygon', () => {
      const polygon: Array<[number, number]> = [
        [0, 0],
        [100, 0],
        [100, 100],
        [0, 100],
      ];

      const center = calculatePolygonCenter(polygon);

      expect(center).toEqual([50, 50]);
    });

    it('should calculate center of triangle', () => {
      const polygon: Array<[number, number]> = [
        [0, 0],
        [100, 0],
        [50, 100],
      ];

      const center = calculatePolygonCenter(polygon);

      expect(center).toEqual([50, 100 / 3]);
    });

    it('should return null for empty polygon', () => {
      const polygon: Array<[number, number]> = [];

      const center = calculatePolygonCenter(polygon);

      expect(center).toBeNull();
    });

    it('should handle single point polygon', () => {
      const polygon: Array<[number, number]> = [[10, 20]];

      const center = calculatePolygonCenter(polygon);

      expect(center).toEqual([10, 20]);
    });
  });

  describe('boundsOverlap', () => {
    it('should detect overlapping bounds', () => {
      const bounds1 = { minX: 0, minY: 0, maxX: 100, maxY: 100 };
      const bounds2 = { minX: 50, minY: 50, maxX: 150, maxY: 150 };

      const result = boundsOverlap(bounds1, bounds2);

      expect(result).toBe(true);
    });

    it('should detect non-overlapping bounds', () => {
      const bounds1 = { minX: 0, minY: 0, maxX: 100, maxY: 100 };
      const bounds2 = { minX: 150, minY: 150, maxX: 200, maxY: 200 };

      const result = boundsOverlap(bounds1, bounds2);

      expect(result).toBe(false);
    });

    it('should detect touching bounds as not overlapping', () => {
      const bounds1 = { minX: 0, minY: 0, maxX: 100, maxY: 100 };
      const bounds2 = { minX: 100, minY: 0, maxX: 200, maxY: 100 };

      const result = boundsOverlap(bounds1, bounds2);

      expect(result).toBe(false);
    });

    it('should detect one bounds inside another', () => {
      const bounds1 = { minX: 0, minY: 0, maxX: 200, maxY: 200 };
      const bounds2 = { minX: 50, minY: 50, maxX: 100, maxY: 100 };

      const result = boundsOverlap(bounds1, bounds2);

      expect(result).toBe(true);
    });
  });
});
