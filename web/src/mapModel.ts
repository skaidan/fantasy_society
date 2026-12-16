/**
 * The map as plain data: a watabou export in, paths and labels out.
 *
 * No DOM here, so it can be tested in Node. `main.ts` turns the model into SVG elements.
 * The input is whatever the file held (already parsed as JSON), so every read is defensive:
 * a feature that is missing or odd is skipped, never a crash.
 */

import { isPosition, type Position } from '../../typescript/src/utils/geometry';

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

export interface MapModel {
  /** `minX minY width height`, as the SVG `viewBox` attribute. */
  viewBox: string;
  width: number;
  height: number;
  layers: MapLayer[];
  districts: MapDistrict[];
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

/** The outer rings of every polygon in a Polygon or MultiPolygon geometry. */
function outerRings(geometry: Record<string, unknown>): Position[][] {
  const coordinates = geometry.coordinates;
  if (!Array.isArray(coordinates)) return [];
  const polygons = geometry.type === 'MultiPolygon' ? coordinates : [coordinates];
  const rings: Position[][] = [];
  for (const polygon of polygons) {
    const outer: unknown = Array.isArray(polygon) ? polygon[0] : undefined;
    if (isRing(outer) && allFinite(outer)) rings.push(outer);
  }
  return rings;
}

/** The lines of a LineString or MultiLineString geometry. */
function linesOf(geometry: Record<string, unknown>): Position[][] {
  const coordinates = geometry.coordinates;
  if (!Array.isArray(coordinates)) return [];
  const lines: unknown[] = geometry.type === 'MultiLineString' ? coordinates : [coordinates];
  return lines.filter((line): line is Position[] => isLine(line) && allFinite(line));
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

export function pointInRing(point: Position, ring: Position[]): boolean {
  const [px, py] = point;
  let inside = false;
  for (let i = 0, j = ring.length - 1; i < ring.length; j = i++) {
    const [xi, yi] = ring[i];
    const [xj, yj] = ring[j];
    if (yi > py !== yj > py && px < ((xj - xi) * (py - yi)) / (yj - yi) + xi) inside = !inside;
  }
  return inside;
}

/** Where to write a name inside a district, or null when it would not fit. */
export function placeLabel(ring: Position[], name: string, span = DEFAULT_SPAN): MapLabel | null {
  const bounds = boundsOf(ring);
  if (bounds === null || name.trim() === '') return null;
  const width = bounds.maxX - bounds.minX;
  const height = bounds.maxY - bounds.minY;
  let point = ringCentroid(ring);
  if (!pointInRing(point, ring)) {
    // a bent district: the middle of its box, when that is inside, else no label
    point = [(bounds.minX + bounds.maxX) / 2, (bounds.minY + bounds.maxY) / 2];
    if (!pointInRing(point, ring)) return null;
  }
  const letters = Math.max(name.length, 1);
  // as large as the box allows, within a range that reads at the size of the whole map
  const fontSize = Math.min(width / (letters * LETTER_EM), height / 3, span * MAX_FONT);
  if (!(fontSize >= span * MIN_FONT)) return null;
  return { x: point[0], y: point[1], fontSize };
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
  width: 100,
  height: 100,
  layers: [],
  districts: [],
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
  infos: Array<DistrictInfo & { id?: string }> = []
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

  const districts: MapDistrict[] = [];
  geometriesOf(feature('districts')).forEach((geometry, index) => {
    const ring = outerRings(geometry)[0];
    if (ring === undefined) return;
    const info = infoFor(index, infos);
    const name =
      (typeof geometry.name === 'string' && geometry.name.trim() !== ''
        ? geometry.name
        : info.name) ?? `District ${index + 1}`;
    districts.push({
      index,
      name,
      d: ringPath(ring, true),
      tone: index % PALETTE_SIZE,
      label: placeLabel(ring, name, span),
      info: { ...info, name },
    });
  });

  const drawn = layers.some((layer) => layer.paths.length > 0) || districts.length > 0;
  if (fit === null || !drawn) return { ...EMPTY, layers: [], districts: [] };

  const pad = span * PADDING;
  const width = fit.maxX - fit.minX + 2 * pad;
  const height = fit.maxY - fit.minY + 2 * pad;
  return {
    viewBox: `${num(fit.minX - pad)} ${num(fit.minY - pad)} ${num(width)} ${num(height)}`,
    width,
    height,
    layers: layers.filter((layer) => layer.paths.length > 0),
    districts,
    empty: false,
  };
}
