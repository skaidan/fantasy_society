/**
 * The map as plain data: a watabou export in, paths and labels out.
 *
 * No DOM here, so it can be tested in Node. `main.ts` turns the model into SVG elements.
 * The input is whatever the file held (already parsed as JSON), so every read is defensive:
 * a feature that is missing or odd is skipped, never a crash.
 */

import { isPointInPolygon, isPosition, type Position } from './lib';

/** What the page knows about a district besides its outline (from the city profile). */
export interface DistrictInfo {
  name?: string;
  population?: number;
  type?: string;
  wealth?: string;
}

export interface MapPath {
  d: string;
  /** Stroke width in map units, for lines. */
  width?: number;
}

/** A group of paths drawn the same way (the CSS class is `layer-<id>`). */
export interface MapLayer {
  id:
    | 'earth'
    | 'fields'
    | 'greens'
    | 'water'
    | 'rivers'
    | 'roads'
    | 'squares'
    | 'buildings'
    | 'walls';
  paths: MapPath[];
}

export interface MapLabel {
  x: number;
  y: number;
  fontSize: number;
}

export interface MapDistrict {
  /** Index in the export, which is also the number of the profile's `district_N`. */
  index: number;
  name: string;
  d: string;
  /** 0 to PALETTE_SIZE - 1: the CSS class `tone-<n>` gives the fill. */
  tone: number;
  /** Null when the name would not fit inside the district. */
  label: MapLabel | null;
  info: DistrictInfo;
}

/** The outline of one building to click: `index` is its place in the sidecar's building list. */
export interface MapBuildingHit {
  index: number;
  d: string;
}

export interface MapModel {
  /** `minX minY width height`, as the SVG `viewBox` attribute. */
  viewBox: string;
  /** The `viewBox` of the settlement itself (districts and walls), where the view starts. */
  focus: string;
  width: number;
  height: number;
  layers: MapLayer[];
  districts: MapDistrict[];
  /** One outline per classified building, to click; empty when no buildings were given. */
  buildingHits: MapBuildingHit[];
  /** True when the export had nothing to draw. */
  empty: boolean;
}

export const PALETTE_SIZE = 6;
const PADDING = 0.04;
/** Average width of a letter, in em, to guess whether a name fits. */
const LETTER_EM = 0.58;
/** Label size limits, as a share of the map's longest side. */
const MIN_FONT = 0.01;
const MAX_FONT = 0.03;
const DEFAULT_SPAN = 1000;

interface Bounds {
  minX: number;
  minY: number;
  maxX: number;
  maxY: number;
}

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === 'object' && value !== null && !Array.isArray(value);
}

function isRing(value: unknown): value is Position[] {
  return Array.isArray(value) && value.length >= 3 && value.every(isPosition);
}

function isLine(value: unknown): value is Position[] {
  return Array.isArray(value) && value.length >= 2 && value.every(isPosition);
}

/** A finite number, or the fallback. */
function finite(value: unknown, fallback: number): number {
  return typeof value === 'number' && Number.isFinite(value) ? value : fallback;
}

function allFinite(points: Position[]): boolean {
  return points.every(([x, y]) => Number.isFinite(x) && Number.isFinite(y));
}

function num(value: number): string {
  return String(Math.round(value * 10) / 10);
}

export function ringPath(ring: Position[], close: boolean): string {
  const [first, ...rest] = ring;
  const parts = [`M${num(first[0])} ${num(first[1])}`];
  for (const [x, y] of rest) parts.push(`L${num(x)} ${num(y)}`);
  if (close) parts.push('Z');
  return parts.join('');
}

/** The feature with this id, or undefined. */
function findFeature(raw: unknown, id: string): Record<string, unknown> | undefined {
  if (!isRecord(raw) || !Array.isArray(raw.features)) return undefined;
  return raw.features.find((f): f is Record<string, unknown> => isRecord(f) && f.id === id);
}

/** The geometries of a feature: its `geometries`, or the feature itself when it is one geometry. */
function geometriesOf(feature: Record<string, unknown> | undefined): Record<string, unknown>[] {
  if (feature === undefined) return [];
  if (Array.isArray(feature.geometries)) return feature.geometries.filter(isRecord);
  return [feature];
}

/**
 * A point of the export as a point of the drawing. In the export `y` grows to the north; in SVG
 * it grows downwards, so without this the south would be at the top.
 */
function toScreen([x, y]: Position): Position {
  return [x, 0 - y];
}

/** The outer rings of every polygon in a Polygon or MultiPolygon geometry, as drawn. */
function outerRings(geometry: Record<string, unknown>): Position[][] {
  const coordinates = geometry.coordinates;
  if (!Array.isArray(coordinates)) return [];
  const polygons = geometry.type === 'MultiPolygon' ? coordinates : [coordinates];
  const rings: Position[][] = [];
  for (const polygon of polygons) {
    const outer: unknown = Array.isArray(polygon) ? polygon[0] : undefined;
    if (isRing(outer) && allFinite(outer)) rings.push(outer.map(toScreen));
  }
  return rings;
}

/** The lines of a LineString or MultiLineString geometry, as drawn. */
function linesOf(geometry: Record<string, unknown>): Position[][] {
  const coordinates = geometry.coordinates;
  if (!Array.isArray(coordinates)) return [];
  const lines: unknown[] = geometry.type === 'MultiLineString' ? coordinates : [coordinates];
  return lines
    .filter((line): line is Position[] => isLine(line) && allFinite(line))
    .map((line) => line.map(toScreen));
}

function boundsOf(points: Position[]): Bounds | null {
  if (points.length === 0) return null;
  let minX = Infinity;
  let minY = Infinity;
  let maxX = -Infinity;
  let maxY = -Infinity;
  for (const [x, y] of points) {
    minX = Math.min(minX, x);
    minY = Math.min(minY, y);
    maxX = Math.max(maxX, x);
    maxY = Math.max(maxY, y);
  }
  return { minX, minY, maxX, maxY };
}

/** Area-weighted centre of a ring; the average of the points when the ring is flat. */
export function ringCentroid(ring: Position[]): Position {
  let area = 0;
  let cx = 0;
  let cy = 0;
  for (let i = 0; i < ring.length; i++) {
    const [x0, y0] = ring[i];
    const [x1, y1] = ring[(i + 1) % ring.length];
    const cross = x0 * y1 - x1 * y0;
    area += cross;
    cx += (x0 + x1) * cross;
    cy += (y0 + y1) * cross;
  }
  if (Math.abs(area) < 1e-9) {
    const n = ring.length;
    return [ring.reduce((s, p) => s + p[0], 0) / n, ring.reduce((s, p) => s + p[1], 0) / n];
  }
  return [cx / (3 * area), cy / (3 * area)];
}

/** Area of a ring (always positive). */
export function ringArea(ring: Position[]): number {
  let area = 0;
  for (let i = 0; i < ring.length; i++) {
    const [x0, y0] = ring[i];
    const [x1, y1] = ring[(i + 1) % ring.length];
    area += x0 * y1 - x1 * y0;
  }
  return Math.abs(area) / 2;
}

function distanceToSegment(point: Position, a: Position, b: Position): number {
  const [px, py] = point;
  const [ax, ay] = a;
  const [bx, by] = b;
  const dx = bx - ax;
  const dy = by - ay;
  const length2 = dx * dx + dy * dy;
  const t =
    length2 === 0 ? 0 : Math.max(0, Math.min(1, ((px - ax) * dx + (py - ay) * dy) / length2));
  return Math.hypot(px - (ax + t * dx), py - (ay + t * dy));
}

/** How far a point is from the nearest edge of any of the rings. */
function clearance(point: Position, rings: Position[][]): number {
  let best = Infinity;
  for (const ring of rings) {
    for (let i = 0; i < ring.length; i++) {
      best = Math.min(best, distanceToSegment(point, ring[i], ring[(i + 1) % ring.length]));
    }
  }
  return best;
}

/** Steps per side of the grid searched when the middle of a district is not free. */
const SEARCH_STEPS = 24;

/**
 * Where to write a name inside a district, or null when it would not fit.
 *
 * `others` are the districts drawn inside this one (a castle inside an old town): the name
 * goes where none of them is, so two names never sit on top of each other.
 */
export function placeLabel(
  ring: Position[],
  name: string,
  span = DEFAULT_SPAN,
  others: Position[][] = []
): MapLabel | null {
  const bounds = boundsOf(ring);
  if (bounds === null || name.trim() === '') return null;
  const width = bounds.maxX - bounds.minX;
  const height = bounds.maxY - bounds.minY;
  const letters = Math.max(name.length, 1);
  const free = (p: Position): boolean =>
    isPointInPolygon(p, ring) && !others.some((other) => isPointInPolygon(p, other));
  // as large as the box allows, within a range that reads at the size of the whole map
  let fontSize = Math.min(width / (letters * LETTER_EM), height / 3, span * MAX_FONT);

  let point = ringCentroid(ring);
  if (!free(point)) {
    // a bent district: the middle of its box, when that is free
    point = [(bounds.minX + bounds.maxX) / 2, (bounds.minY + bounds.maxY) / 2];
  }
  if (!free(point)) {
    // else the free point with the most room around it, and a size that fits that room
    let room = 0;
    for (let i = 1; i < SEARCH_STEPS; i++) {
      for (let j = 1; j < SEARCH_STEPS; j++) {
        const candidate: Position = [
          bounds.minX + (width * i) / SEARCH_STEPS,
          bounds.minY + (height * j) / SEARCH_STEPS,
        ];
        if (!free(candidate)) continue;
        const space = clearance(candidate, [ring, ...others]);
        if (space > room) {
          room = space;
          point = candidate;
        }
      }
    }
    if (room === 0) return null;
    fontSize = Math.min(fontSize, (2 * room) / (letters * LETTER_EM), room);
  }
  if (!(fontSize >= span * MIN_FONT)) return null;
  return { x: point[0], y: point[1], fontSize };
}

/** The box a label covers, roughly (the letters are about LETTER_EM wide). */
function labelBox(label: MapLabel, name: string): Bounds {
  const half = (label.fontSize * Math.max(name.length, 1) * LETTER_EM) / 2;
  return {
    minX: label.x - half,
    maxX: label.x + half,
    minY: label.y - label.fontSize / 2,
    maxY: label.y + label.fontSize / 2,
  };
}

function overlap(a: Bounds, b: Bounds): boolean {
  return a.minX < b.maxX && b.minX < a.maxX && a.minY < b.maxY && b.minY < a.maxY;
}

/**
 * Drop the labels that would still cover another one, keeping the larger names first; a
 * district without a label still shows its name on hover.
 */
function withoutCollisions(districts: MapDistrict[]): MapDistrict[] {
  const order = districts
    .filter((d) => d.label !== null)
    .sort((a, b) => (b.label?.fontSize ?? 0) - (a.label?.fontSize ?? 0) || a.index - b.index);
  const kept: Bounds[] = [];
  const dropped = new Set<number>();
  for (const district of order) {
    const box = labelBox(district.label as MapLabel, district.name);
    if (kept.some((other) => overlap(box, other))) dropped.add(district.index);
    else kept.push(box);
  }
  return districts.map((d) => (dropped.has(d.index) ? { ...d, label: null } : d));
}

function pathsOf(feature: Record<string, unknown> | undefined, kind: 'ring' | 'line'): MapPath[] {
  const paths: MapPath[] = [];
  for (const geometry of geometriesOf(feature)) {
    if (kind === 'ring') {
      for (const ring of outerRings(geometry)) paths.push({ d: ringPath(ring, true) });
    } else {
      const width = finite(geometry.width, finite(feature?.width, 0));
      for (const line of linesOf(geometry)) {
        paths.push({ d: ringPath(line, false), ...(width > 0 ? { width } : {}) });
      }
    }
  }
  return paths;
}

/** Wall geometries are polygons with a width: draw them as closed lines. */
function wallPaths(feature: Record<string, unknown> | undefined): MapPath[] {
  const paths: MapPath[] = [];
  for (const geometry of geometriesOf(feature)) {
    const width = finite(geometry.width, 0);
    const extra = width > 0 ? { width } : {};
    for (const ring of outerRings(geometry)) paths.push({ d: ringPath(ring, true), ...extra });
    for (const line of linesOf(geometry)) paths.push({ d: ringPath(line, false), ...extra });
  }
  return paths;
}

function pointsOf(feature: Record<string, unknown> | undefined): Position[] {
  const points: Position[] = [];
  for (const geometry of geometriesOf(feature)) {
    for (const ring of outerRings(geometry)) points.push(...ring);
    for (const line of linesOf(geometry)) points.push(...line);
  }
  return points;
}

/** The profile's district for the export's `index`-th district (`district_N`), by id then order. */
function infoFor(index: number, infos: Array<DistrictInfo & { id?: string }>): DistrictInfo {
  return infos.find((info) => info.id === `district_${index}`) ?? {};
}

const EMPTY: MapModel = {
  viewBox: '0 0 100 100',
  focus: '0 0 100 100',
  width: 100,
  height: 100,
  layers: [],
  districts: [],
  buildingHits: [],
  empty: true,
};

/**
 * Build the drawing of a watabou export.
 *
 * `infos` are the profile's districts (with their `id`), used for the hover text.
 * The view box fits the districts, buildings and walls; a map with none of them falls back to
 * the roads and then to the ground.
 */
export function buildMapModel(
  raw: unknown,
  infos: Array<DistrictInfo & { id?: string }> = [],
  buildings: ReadonlyArray<{ coordinates: ReadonlyArray<readonly [number, number]> }> = []
): MapModel {
  const feature = (id: string): Record<string, unknown> | undefined => findFeature(raw, id);

  const layers: MapLayer[] = [
    { id: 'earth', paths: pathsOf(feature('earth'), 'ring') },
    { id: 'fields', paths: pathsOf(feature('fields'), 'ring') },
    { id: 'greens', paths: pathsOf(feature('greens'), 'ring') },
    { id: 'water', paths: pathsOf(feature('water'), 'ring') },
    { id: 'rivers', paths: pathsOf(feature('rivers'), 'line') },
    { id: 'roads', paths: pathsOf(feature('roads'), 'line') },
    { id: 'squares', paths: pathsOf(feature('squares'), 'ring') },
    { id: 'buildings', paths: pathsOf(feature('buildings'), 'ring') },
    { id: 'walls', paths: wallPaths(feature('walls')) },
  ];

  const fit =
    boundsOf([
      ...pointsOf(feature('districts')),
      ...pointsOf(feature('buildings')),
      ...pointsOf(feature('walls')),
    ]) ??
    boundsOf(pointsOf(feature('roads'))) ??
    boundsOf(pointsOf(feature('earth')));
  const span = fit === null ? DEFAULT_SPAN : Math.max(fit.maxX - fit.minX, fit.maxY - fit.minY, 1);

  const rings = geometriesOf(feature('districts')).map((geometry) => outerRings(geometry)[0]);
  /** The districts drawn inside the `index`-th one: smaller, and with their middle in it. */
  const inside = (index: number): Position[][] => {
    const ring = rings[index];
    if (ring === undefined) return [];
    const area = ringArea(ring);
    return rings.filter(
      (other, j): other is Position[] =>
        j !== index &&
        other !== undefined &&
        ringArea(other) < area &&
        isPointInPolygon(ringCentroid(other), ring)
    );
  };

  const placed: MapDistrict[] = [];
  geometriesOf(feature('districts')).forEach((geometry, index) => {
    const ring = rings[index];
    if (ring === undefined) return;
    const info = infoFor(index, infos);
    const name =
      (typeof geometry.name === 'string' && geometry.name.trim() !== ''
        ? geometry.name
        : info.name) ?? `District ${index + 1}`;
    placed.push({
      index,
      name,
      d: ringPath(ring, true),
      tone: index % PALETTE_SIZE,
      label: placeLabel(ring, name, span, inside(index)),
      info: { ...info, name },
    });
  });
  const districts = withoutCollisions(placed);

  const buildingHits: MapBuildingHit[] = [];
  buildings.forEach((building, index) => {
    const ring = building.coordinates.map(([x, y]) => toScreen([x, y]));
    if (isRing(ring) && allFinite(ring)) buildingHits.push({ index, d: ringPath(ring, true) });
  });

  const drawn = layers.some((layer) => layer.paths.length > 0) || districts.length > 0;
  if (fit === null || !drawn) return { ...EMPTY, layers: [], districts: [], buildingHits: [] };

  const pad = span * PADDING;
  const width = fit.maxX - fit.minX + 2 * pad;
  const height = fit.maxY - fit.minY + 2 * pad;
  // where the view starts: the settlement (districts and walls), not the farmland around it
  const town = boundsOf([...pointsOf(feature('districts')), ...pointsOf(feature('walls'))]) ?? fit;
  const townSpan = Math.max(town.maxX - town.minX, town.maxY - town.minY, 1);
  const townPad = townSpan * PADDING;
  return {
    viewBox: `${num(fit.minX - pad)} ${num(fit.minY - pad)} ${num(width)} ${num(height)}`,
    focus: `${num(town.minX - townPad)} ${num(town.minY - townPad)} ${num(
      town.maxX - town.minX + 2 * townPad
    )} ${num(town.maxY - town.minY + 2 * townPad)}`,
    width,
    height,
    layers: layers.filter((layer) => layer.paths.length > 0),
    districts,
    buildingHits,
    empty: false,
  };
}
