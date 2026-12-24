/**
 * Two small helpers that the city library and the web page share (the page imports them by
 * their file, see `web/src/lib.ts`); they are not part of the package's exports.
 */

/** An object that is not an array: the shape of a decoded JSON record. */
export function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

/** Shoelace area of a ring (always positive); 0 for fewer than 3 points. */
export function ringArea(ring: ReadonlyArray<readonly [number, number]>): number {
  if (ring.length < 3) return 0;
  let area = 0;
  for (let i = 0; i < ring.length; i++) {
    const [x1, y1] = ring[i];
    const [x2, y2] = ring[(i + 1) % ring.length];
    area += (x1 * y2 - x2 * y1) / 2;
  }
  return Math.abs(area);
}
