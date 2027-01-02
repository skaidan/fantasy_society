/**
 * Travel between burgs along the routes of the map: the `world.travel` list of a city profile (the
 * nearest burgs by route) and `world.hubs` (from a state capital to the other state capitals).
 *
 * The graph joins the cells of consecutive route points, with the length of the segment between the
 * two points. Roads and trails are one layer, sea routes another, and a traveller changes layer
 * only at a port burg (its own cell, or its haven). Nothing is invented: it needs the unit and the
 * scale of the map, and a route needs its points. See docs/TRAVEL.md.
 */

import type { CityProfileTravel, CityProfileTravelLeg } from '../services/CityProfile';
import { KM_PER_UNIT } from './around';
import { cleanText } from './text';
import type { RouteGround, World, WorldBurg } from './types';

/** The most destinations of `travel` and of `hubs` (the schema says the same). */
export const MAX_TRAVEL = 8;
export const MAX_HUBS = 60;
/** With fewer state capitals than this, the biggest burgs join them as hubs, up to `MIN_HUBS`. */
const FEW_CAPITALS = 4;
const MIN_HUBS = 6;

type By = CityProfileTravelLeg['by'];
const BY_GROUP: Record<string, By> = { roads: 'road', trails: 'trail', searoutes: 'sea' };
const KINDS: readonly By[] = ['road', 'trail', 'sea'];

interface Edge {
  to: number;
  by: By;
  /** In map pixels. */
  length: number;
  /** The kind of land of each end, for the speed of each half of the segment. */
  ground: [RouteGround | undefined, RouteGround | undefined];
}

interface Graph {
  /** Edges by node; a node is `cell * 2` on land and `cell * 2 + 1` at sea. */
  edges: Map<number, Edge[]>;
  /** The burgs that a traveller has reached at a node. */
  arrivals: Map<number, WorldBurg[]>;
  /** The burgs at a land cell (for the borders a path crosses). */
  burgsAt: Map<number, WorldBurg[]>;
  /** The name of an inn marker at a cell. */
  inns: Map<number, string>;
  hubs: WorldBurg[];
}

const push = <T>(map: Map<number, T[]>, key: number, value: T): void => {
  const found = map.get(key);
  if (found === undefined) map.set(key, [value]);
  else found.push(value);
};

/** An edge in both ways; when two routes join the same cells the better kind is kept. */
function join(graph: Graph, a: number, b: number, edge: Omit<Edge, 'to'>): void {
  const add = (from: number, to: number, ground: Edge['ground']): void => {
    const found = graph.edges.get(from)?.find((e) => e.to === to);
    if (found === undefined) push(graph.edges, from, { ...edge, to, ground });
    else if (KINDS.indexOf(edge.by) < KINDS.indexOf(found.by))
      Object.assign(found, edge, { to, ground });
  };
  add(a, b, edge.ground);
  add(b, a, [edge.ground[1], edge.ground[0]]);
}

function hubBurgs(world: World): WorldBurg[] {
  const biggest = (a: WorldBurg, b: WorldBurg): number => b.people - a.people || a.id - b.id;
  const capitals = world.burgs
    .filter((b) => b.capital && b.state !== undefined && b.state.id > 0)
    .sort(biggest);
  if (capitals.length >= FEW_CAPITALS) return capitals.slice(0, MAX_HUBS);
  const rest = world.burgs.filter((b) => !capitals.includes(b)).sort(biggest);
  return [...capitals, ...rest.slice(0, Math.max(0, MIN_HUBS - capitals.length))];
}

function buildGraph(world: World): Graph {
  const graph: Graph = {
    edges: new Map(),
    arrivals: new Map(),
    burgsAt: new Map(),
    inns: new Map(),
    hubs: hubBurgs(world),
  };
  for (const route of world.routes) {
    const by = BY_GROUP[route.group];
    const { points } = route;
    if (by === undefined || points === undefined) continue;
    const layer = by === 'sea' ? 1 : 0;
    for (let i = 1; i < route.cells.length; i++) {
      const [a, b] = [route.cells[i - 1], route.cells[i]];
      const length = Math.hypot(points[i][0] - points[i - 1][0], points[i][1] - points[i - 1][1]);
      if (a === b || !Number.isFinite(length)) continue;
      const ground: Edge['ground'] =
        by === 'sea' ? [undefined, undefined] : [route.ground?.[i - 1], route.ground?.[i]];
      join(graph, a * 2 + layer, b * 2 + layer, { by, length, ground });
    }
  }
  for (const burg of world.burgs) {
    if (burg.cell < 0) continue;
    push(graph.burgsAt, burg.cell, burg);
    push(graph.arrivals, burg.cell * 2, burg);
    if (!burg.port) continue;
    // a port is where land and sea meet: at its own cell and at its haven
    for (const cell of [burg.cell, burg.haven]) {
      if (cell === undefined || !graph.edges.has(cell * 2 + 1)) continue;
      push(graph.arrivals, cell * 2 + 1, burg);
      for (const [from, to] of [
        [burg.cell * 2, cell * 2 + 1],
        [cell * 2 + 1, burg.cell * 2],
      ]) {
        push(graph.edges, from, { to, by: 'sea', length: 0, ground: [undefined, undefined] });
      }
    }
  }
  for (const marker of world.markers) {
    const name = cleanText(marker.name);
    if (marker.type === 'inns' && name !== undefined) graph.inns.set(marker.cell, name);
  }
  return graph;
}

const cache = new WeakMap<World, Graph>();

function graphOf(world: World): Graph {
  let found = cache.get(world);
  if (found === undefined) {
    found = buildGraph(world);
    cache.set(world, found);
  }
  return found;
}

/** A binary heap of `[distance, node]`, the shortest first. */
class Queue {
  private readonly items: [number, number][] = [];

  push(distance: number, node: number): void {
    const items = this.items;
    let at = items.length;
    items.push([distance, node]);
    while (at > 0) {
      const parent = (at - 1) >> 1;
      if (items[parent][0] <= distance) break;
      items[at] = items[parent];
      at = parent;
    }
    items[at] = [distance, node];
  }

  pop(): [number, number] | undefined {
    const items = this.items;
    const top = items[0];
    const last = items.pop();
    if (last === undefined || items.length === 0) return top;
    let at = 0;
    for (;;) {
      let child = at * 2 + 1;
      if (child >= items.length) break;
      if (child + 1 < items.length && items[child + 1][0] < items[child][0]) child++;
      if (items[child][0] >= last[0]) break;
      items[at] = items[child];
      at = child;
    }
    items[at] = last;
    return top;
  }
}

type Came = Map<number, { from: number; edge: Edge }>;

/**
 * Dijkstra from a burg until `wanted` burgs that pass `accept` are reached (and every burg as
 * near as the last of them, so a tie goes by id).
 */
function shortest(
  graph: Graph,
  start: WorldBurg,
  wanted: number,
  accept: (burg: WorldBurg) => boolean
): { found: { burg: WorldBurg; node: number; length: number }[]; came: Came } {
  const source = start.cell * 2;
  const distance = new Map<number, number>([[source, 0]]);
  const came: Came = new Map();
  const found: { burg: WorldBurg; node: number; length: number }[] = [];
  const seen = new Set<number>([start.id]);
  const queue = new Queue();
  queue.push(0, source);
  for (let next = queue.pop(); next !== undefined; next = queue.pop()) {
    const [length, node] = next;
    if (length > (distance.get(node) ?? Infinity)) continue;
    if (found.length >= wanted && length > found[found.length - 1].length) break;
    for (const burg of graph.arrivals.get(node) ?? []) {
      if (seen.has(burg.id) || !accept(burg)) continue;
      seen.add(burg.id);
      if (length > 0) found.push({ burg, node, length });
    }
    for (const edge of graph.edges.get(node) ?? []) {
      const total = length + edge.length;
      if (total < (distance.get(edge.to) ?? Infinity)) {
        distance.set(edge.to, total);
        came.set(edge.to, { from: node, edge });
        queue.push(total, edge.to);
      }
    }
  }
  found.sort((a, b) => a.length - b.length || a.burg.id - b.burg.id);
  return { found: found.slice(0, wanted), came };
}

/** One destination: the path back to the start, its legs by kind and ground, border and inn. */
function entry(
  graph: Graph,
  from: WorldBurg,
  to: { burg: WorldBurg; node: number },
  came: Came,
  scale: number,
  unit: string
): CityProfileTravel | undefined {
  const pixels = new Map<string, { by: By; ground?: RouteGround; length: number }>();
  const passed = [to.burg];
  let inn: string | undefined;
  for (let node = to.node, step = came.get(node); step; node = step.from, step = came.get(node)) {
    const { edge } = step;
    if (edge.length === 0) continue;
    // walked from the destination: the edge goes from `step.from` to `node`
    for (const ground of edge.ground) {
      const key = `${edge.by}/${ground ?? ''}`;
      const leg = pixels.get(key) ?? { by: edge.by, ...(ground && { ground }), length: 0 };
      leg.length += edge.length / 2;
      pixels.set(key, leg);
    }
    const cell = Math.floor(step.from / 2);
    if (step.from % 2 === 0) passed.push(...(graph.burgsAt.get(cell) ?? []));
    // the inn nearest to the start is the one told; not one inside either town
    if (cell !== from.cell && cell !== to.burg.cell) inn = graph.inns.get(cell) ?? inn;
  }
  const round = (n: number): number => Math.round(n * scale * 10) / 10;
  const legs = [...pixels.values()]
    .sort(
      (a, b) =>
        KINDS.indexOf(a.by) - KINDS.indexOf(b.by) ||
        (a.ground ?? '').localeCompare(b.ground ?? '', 'en')
    )
    .flatMap(({ length, ...leg }) =>
      round(length) > 0 ? [{ ...leg, distance: round(length) }] : []
    );
  if (legs.length === 0) return undefined;
  const own = from.state?.id ?? 0;
  const border = own > 0 && passed.some((b) => (b.state?.id ?? 0) > 0 && b.state?.id !== own);
  const state =
    to.burg.state !== undefined && to.burg.state.id > 0 ? cleanText(to.burg.state.name) : undefined;
  return {
    id: to.burg.id,
    name: cleanText(to.burg.name) ?? `Burg ${to.burg.id}`,
    distance: Math.round(legs.reduce((sum, leg) => sum + leg.distance, 0) * 10) / 10,
    unit,
    legs,
    border,
    ...(state !== undefined && { state }),
    ...(to.burg.capital && state !== undefined && { capital: true }),
    ...(inn !== undefined && { inn }),
  };
}

function travelTo(
  world: World,
  burg: WorldBurg,
  wanted: number,
  accept: (graph: Graph) => (other: WorldBurg) => boolean
): CityProfileTravel[] {
  const { distance } = world.settings;
  const unit = cleanText(distance?.unit);
  if (distance === undefined || unit === undefined || burg.cell < 0) return [];
  if (KM_PER_UNIT[unit.toLowerCase()] === undefined || !(distance.scale > 0)) return [];
  if (world.routes.length === 0) return [];
  const graph = graphOf(world);
  if (wanted < 1) return [];
  const { found, came } = shortest(graph, burg, wanted, accept(graph));
  return found.flatMap((to) => entry(graph, burg, to, came, distance.scale, unit) ?? []);
}

/** The at most eight burgs nearest to `burg` by route, nearest first. */
export function travelOf(world: World, burg: WorldBurg): CityProfileTravel[] {
  return travelTo(world, burg, MAX_TRAVEL, () => () => true);
}

/** From a hub (a state capital, or a big burg when there are few) to the other hubs it reaches. */
export function hubsOf(world: World, burg: WorldBurg): CityProfileTravel[] {
  const hubs = graphOf(world).hubs;
  if (!hubs.includes(burg)) return [];
  const ids = new Set(hubs.map((h) => h.id));
  return travelTo(world, burg, hubs.length - 1, () => (other) => ids.has(other.id));
}
