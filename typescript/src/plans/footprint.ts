/**
 * Footprint of a building polygon to a Dwellings bit map (docs/BUILDING_PLANS_STUDY.md, 2.3 and 5).
 *
 * Steps: the smallest bounding rectangle (oriented), a grid of square cells laid on it with its
 * long side along the grid's width, a cell is kept when at least half of it is inside the
 * polygon, the best of four grid offsets, the largest 4-connected group of kept cells, then the
 * hexadecimal encoding. A shape over 11 by 11 cells gets a larger cell so that it fits.
 * Pure and deterministic. Rows follow the polygon's own handedness (no mirroring is applied).
 *
 * TODO: the entrance edge toward the street (`entrance`) is untested in Dwellings, so it is not built.
 */

import { MAX_PLAN_CELLS, type PlanBitmap } from './urls';

export type PlanPoint = readonly [number, number];

export interface FootprintPlan extends PlanBitmap {
  /** Number of cells set. */
  cells: number;
  /** Intersection over union of the cells and the polygon, from 0 to 1. */
  overlap: number;
  /** Side of one cell, in map units; larger than asked when the shape was shrunk to fit. */
  cellSize: number;
  /** True when the cell had to grow so that the plan fits in 11 by 11. */
  shrunk: boolean;
}

/** Cells a median building should make: `cellSizeFromAreas` aims at this. */
export const MEDIAN_CELLS = 20;
const SAMPLES = 5;

function ringOf(polygon: readonly PlanPoint[]): PlanPoint[] {
  const ring = [...polygon];
  if (ring.some((p) => !Number.isFinite(p[0]) || !Number.isFinite(p[1]))) return [];
  if (ring.length > 1) {
    const first = ring[0];
    const last = ring[ring.length - 1];
    if (first[0] === last[0] && first[1] === last[1]) ring.pop();
  }
  return ring;
}

/** Absolute area of a polygon (shoelace). */
export function polygonArea(polygon: readonly PlanPoint[]): number {
  let sum = 0;
  for (let i = 0; i < polygon.length; i++) {
    const [x1, y1] = polygon[i];
    const [x2, y2] = polygon[(i + 1) % polygon.length];
    sum += x1 * y2 - x2 * y1;
  }
  return Math.abs(sum) / 2;
}

/**
 * One cell size for a whole city: the side whose square is a twentieth of the median building
 * area, so that a median building makes about 20 cells and relative sizes hold inside the city.
 * Returns undefined when there is no usable area.
 */
export function cellSizeFromAreas(areas: readonly number[]): number | undefined {
  const sorted = areas.filter((a) => Number.isFinite(a) && a > 0).sort((a, b) => a - b);
  if (sorted.length === 0) return undefined;
  const mid = sorted.length >> 1;
  const median = sorted.length % 2 ? sorted[mid] : (sorted[mid - 1] + sorted[mid]) / 2;
  return Math.sqrt(median / MEDIAN_CELLS);
}

function convexHull(points: PlanPoint[]): PlanPoint[] {
  const pts = [...points].sort((a, b) => a[0] - b[0] || a[1] - b[1]);
  if (pts.length < 3) return pts;
  const cross = (o: PlanPoint, a: PlanPoint, b: PlanPoint) =>
    (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
  const build = (input: PlanPoint[]) => {
    const out: PlanPoint[] = [];
    for (const p of input) {
      while (out.length >= 2 && cross(out[out.length - 2], out[out.length - 1], p) <= 0) out.pop();
      out.push(p);
    }
    out.pop();
    return out;
  };
  return [...build(pts), ...build([...pts].reverse())];
}

interface Frame {
  angle: number;
  minU: number;
  minV: number;
  extU: number;
  extV: number;
}

function frameAt(points: readonly PlanPoint[], angle: number): Frame {
  const c = Math.cos(angle);
  const s = Math.sin(angle);
  let minU = Infinity;
  let maxU = -Infinity;
  let minV = Infinity;
  let maxV = -Infinity;
  for (const [x, y] of points) {
    const u = x * c + y * s;
    const v = -x * s + y * c;
    minU = Math.min(minU, u);
    maxU = Math.max(maxU, u);
    minV = Math.min(minV, v);
    maxV = Math.max(maxV, v);
  }
  return { angle, minU, minV, extU: maxU - minU, extV: maxV - minV };
}

/** The oriented bounding rectangle of least area, turned so that its long side is `extU`. */
function orientedFrame(hull: PlanPoint[]): Frame | undefined {
  let best: Frame | undefined;
  for (let i = 0; i < hull.length; i++) {
    const [x1, y1] = hull[i];
    const [x2, y2] = hull[(i + 1) % hull.length];
    if (x1 === x2 && y1 === y2) continue;
    const frame = frameAt(hull, Math.atan2(y2 - y1, x2 - x1));
    if (!best || frame.extU * frame.extV < best.extU * best.extV - 1e-9) best = frame;
  }
  if (!best) return undefined;
  return best.extV > best.extU ? frameAt(hull, best.angle + Math.PI / 2) : best;
}

function inside(poly: readonly PlanPoint[], x: number, y: number): boolean {
  let result = false;
  for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) {
    const [xi, yi] = poly[i];
    const [xj, yj] = poly[j];
    if (yi > y !== yj > y && x < ((xj - xi) * (y - yi)) / (yj - yi) + xi) result = !result;
  }
  return result;
}

interface Candidate {
  grid: boolean[][];
  overlap: number;
}

function layGrid(
  poly: readonly PlanPoint[],
  area: number,
  frame: Frame,
  cell: number,
  offU: number,
  offV: number
): Candidate | undefined {
  const cols = Math.ceil((frame.extU + offU) / cell - 1e-9);
  const rows = Math.ceil((frame.extV + offV) / cell - 1e-9);
  const fraction: number[][] = [];
  let grid: boolean[][] = [];
  for (let r = 0; r < rows; r++) {
    const frow: number[] = [];
    const row: boolean[] = [];
    for (let c = 0; c < cols; c++) {
      let hits = 0;
      for (let a = 0; a < SAMPLES; a++) {
        for (let b = 0; b < SAMPLES; b++) {
          const u = -offU + (c + (a + 0.5) / SAMPLES) * cell;
          const v = -offV + (r + (b + 0.5) / SAMPLES) * cell;
          if (inside(poly, u, v)) hits++;
        }
      }
      const f = hits / (SAMPLES * SAMPLES);
      frow.push(f);
      row.push(f >= 0.5);
    }
    fraction.push(frow);
    grid.push(row);
  }
  if (!grid.some((row) => row.some(Boolean))) {
    // A sliver under half a cell everywhere: keep the fullest cell so that there is a plan.
    let bestF = 0;
    let br = 0;
    let bc = 0;
    fraction.forEach((row, r) =>
      row.forEach((f, c) => {
        if (f > bestF) [bestF, br, bc] = [f, r, c];
      })
    );
    if (bestF === 0) return undefined;
    grid = grid.map((row, r) => row.map((_, c) => r === br && c === bc));
  }
  grid = largestGroup(grid);
  let inter = 0;
  let count = 0;
  grid.forEach((row, r) =>
    row.forEach((on, c) => {
      if (on) {
        inter += fraction[r][c] * cell * cell;
        count++;
      }
    })
  );
  const union = area + count * cell * cell - inter;
  return { grid: trim(grid), overlap: union > 0 ? inter / union : 0 };
}

function largestGroup(grid: boolean[][]): boolean[][] {
  const seen = grid.map((row) => row.map(() => false));
  let best: Array<[number, number]> = [];
  grid.forEach((row, r0) =>
    row.forEach((on, c0) => {
      if (!on || seen[r0][c0]) return;
      const group: Array<[number, number]> = [];
      const stack: Array<[number, number]> = [[r0, c0]];
      seen[r0][c0] = true;
      while (stack.length > 0) {
        const [r, c] = stack.pop() as [number, number];
        group.push([r, c]);
        for (const [dr, dc] of [
          [1, 0],
          [-1, 0],
          [0, 1],
          [0, -1],
        ]) {
          if (grid[r + dr]?.[c + dc] && !seen[r + dr][c + dc]) {
            seen[r + dr][c + dc] = true;
            stack.push([r + dr, c + dc]);
          }
        }
      }
      if (group.length > best.length) best = group;
    })
  );
  const out = grid.map((row) => row.map(() => false));
  for (const [r, c] of best) out[r][c] = true;
  return out;
}

function trim(grid: boolean[][]): boolean[][] {
  const rows = grid.map((row, r) => (row.some(Boolean) ? r : -1)).filter((r) => r >= 0);
  const cols = grid[0].map((_, c) => (grid.some((row) => row[c]) ? c : -1)).filter((c) => c >= 0);
  const [r0, r1, c0, c1] = [rows[0], rows[rows.length - 1], cols[0], cols[cols.length - 1]];
  return grid.slice(r0, r1 + 1).map((row) => row.slice(c0, c1 + 1));
}

/**
 * Encode a grid (`true` = cell) as Dwellings' `plan`: row by row from the top, left to right,
 * four cells per hexadecimal digit, the first cell of each group in the lowest bit; the last
 * digit is padded with zeros. An L of 8 by 4 (two full rows, then two rows of the left half) is `FFFFF0F0`.
 */
export function encodePlan(grid: readonly (readonly boolean[])[]): PlanBitmap {
  const h = grid.length;
  const w = h > 0 ? grid[0].length : 0;
  if (w < 1 || h < 1 || grid.some((row) => row.length !== w)) {
    throw new RangeError('the grid must be a non-empty rectangle');
  }
  if (w > MAX_PLAN_CELLS || h > MAX_PLAN_CELLS) {
    throw new RangeError(`the grid is over ${MAX_PLAN_CELLS} by ${MAX_PLAN_CELLS}`);
  }
  const bits = grid.flat();
  let plan = '';
  for (let i = 0; i < bits.length; i += 4) {
    let digit = 0;
    for (let k = 0; k < 4; k++) if (bits[i + k]) digit |= 1 << k;
    plan += digit.toString(16).toUpperCase();
  }
  return { plan, w, h };
}

/** The reverse of `encodePlan`. */
export function decodePlan({ plan, w, h }: PlanBitmap): boolean[][] {
  if (plan.length !== Math.ceil((w * h) / 4) || !/^[0-9A-Fa-f]+$/.test(plan)) {
    throw new RangeError('"plan" does not match w and h');
  }
  const bits: boolean[] = [];
  for (const ch of plan) {
    const digit = parseInt(ch, 16);
    for (let k = 0; k < 4; k++) bits.push(((digit >> k) & 1) === 1);
  }
  return Array.from({ length: h }, (_, r) => bits.slice(r * w, (r + 1) * w));
}

/**
 * The footprint of one building as a Dwellings bit map, or undefined for a degenerate polygon
 * (under 3 distinct corners, no area, a non-finite coordinate) or a non-positive `cellSize`.
 * `polygon` is one ring, closed or not. A shape that would be over 11 by 11 cells gets a larger
 * cell (`shrunk`, `cellSize`). `overlap` is the intersection over union with the polygon.
 */
export function footprintToPlan(
  polygon: readonly PlanPoint[],
  cellSize: number
): FootprintPlan | undefined {
  if (!Number.isFinite(cellSize) || cellSize <= 0) return undefined;
  const ring = ringOf(polygon);
  if (ring.length < 3) return undefined;
  const area = polygonArea(ring);
  const hull = convexHull(ring);
  if (hull.length < 3 || area <= 1e-9) return undefined;
  const frame = orientedFrame(hull);
  if (!frame || frame.extV <= 1e-9) return undefined;

  // Work in the rectangle's own frame, with its corner at the origin.
  const c = Math.cos(frame.angle);
  const s = Math.sin(frame.angle);
  const local: PlanPoint[] = ring.map(([x, y]) => [
    x * c + y * s - frame.minU,
    -x * s + y * c - frame.minV,
  ]);

  // With a half-cell offset the grid needs (extU + cell / 2) / cell <= 11 columns.
  const cell = Math.max(cellSize, frame.extU / (MAX_PLAN_CELLS - 0.6));
  let best: Candidate | undefined;
  for (const offV of [0, cell / 2]) {
    for (const offU of [0, cell / 2]) {
      const candidate = layGrid(local, area, frame, cell, offU, offV);
      if (candidate && (!best || candidate.overlap > best.overlap + 1e-12)) best = candidate;
    }
  }
  if (!best) return undefined;
  return {
    ...encodePlan(best.grid),
    cells: best.grid.flat().filter(Boolean).length,
    overlap: best.overlap,
    cellSize: cell,
    shrunk: cell > cellSize,
  };
}
