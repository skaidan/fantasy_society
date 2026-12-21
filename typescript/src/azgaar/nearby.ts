/**
 * The burgs near a burg: the `world.nearby` list of a city profile.
 *
 * The nearest burgs by straight line on the map, each with the compass point where it lies, the
 * distance in the map's own unit (only when the file gives the unit and the scale) and the route
 * that really joins the two (a road, a trail or a sea route), when there is one. Azgaar's map has
 * y growing downwards, so a burg with a larger y lies to the south. Nothing is invented: no travel
 * times, and a link only when a route passes through both burgs with no other burg between them.
 * See docs/AZGAAR_MAPPINGS.md.
 */

import type { CityProfileNearby } from '../services/CityProfile';
import { cleanText } from './text';
import type { World, WorldBurg } from './types';

/** The most neighbours of the list (the schema says the same). */
export const MAX_NEARBY = 5;

export type Direction = 'N' | 'NE' | 'E' | 'SE' | 'S' | 'SW' | 'W' | 'NW';
export type RouteBy = 'road' | 'trail' | 'sea';

/** Counter-clockwise from east, in steps of 45 degrees (the map's y is flipped first). */
const COMPASS: readonly Direction[] = ['E', 'NE', 'N', 'NW', 'W', 'SW', 'S', 'SE'];

const BY_GROUP: Record<string, RouteBy> = { roads: 'road', trails: 'trail', searoutes: 'sea' };
/** When two kinds of route join the same pair, the first of these is told. */
const BY_ORDER: readonly RouteBy[] = ['road', 'trail', 'sea'];

/**
 * The compass point where `to` lies, seen from `from`. The map's y grows downwards, so a larger y
 * is south. Two burgs at the same spot give `E` (there is no direction to tell).
 */
export function compassDirection(
  from: { x: number; y: number },
  to: { x: number; y: number }
): Direction {
  const east = to.x - from.x;
  const north = from.y - to.y;
  const angle = Math.atan2(north, east);
  const step = Math.round(angle / (Math.PI / 4));
  return COMPASS[((step % 8) + 8) % 8];
}

const pairKey = (a: number, b: number): string => (a < b ? `${a}-${b}` : `${b}-${a}`);

/**
 * The burg pairs that a route joins directly, with what joins them. A burg is on a route through
 * its own cell, or (a port, Full JSON only) through its haven, where a sea route starts. Two
 * burgs are joined when they follow one another along the route.
 */
function routeLinks(world: World): Map<string, Set<RouteBy>> {
  const burgAt = new Map<number, number>();
  const havenAt = new Map<number, number>();
  for (const burg of world.burgs) {
    burgAt.set(burg.cell, burg.id);
    if (burg.haven !== undefined) havenAt.set(burg.haven, burg.id);
  }
  const links = new Map<string, Set<RouteBy>>();
  for (const route of world.routes) {
    const by = BY_GROUP[route.group];
    if (by === undefined) continue;
    let previous: number | undefined;
    for (const cell of route.cells) {
      const id = burgAt.get(cell) ?? (by === 'sea' ? havenAt.get(cell) : undefined);
      if (id === undefined || id === previous) continue;
      if (previous !== undefined) {
        const key = pairKey(previous, id);
        const found = links.get(key) ?? new Set<RouteBy>();
        found.add(by);
        links.set(key, found);
      }
      previous = id;
    }
  }
  return links;
}

const cache = new WeakMap<World, Map<string, Set<RouteBy>>>();

function linksOf(world: World): Map<string, Set<RouteBy>> {
  let found = cache.get(world);
  if (found === undefined) {
    found = routeLinks(world);
    cache.set(world, found);
  }
  return found;
}

/** The route that joins two burgs: a road, else a trail, else a sea route. */
export function routeBetween(world: World, a: number, b: number): RouteBy | undefined {
  const found = linksOf(world).get(pairKey(a, b));
  return found === undefined ? undefined : BY_ORDER.find((by) => found.has(by));
}

function burgName(burg: WorldBurg): string {
  return cleanText(burg.name) ?? `Burg ${burg.id}`;
}

/**
 * The up to five burgs nearest to `burg`, nearest first (a tie goes to the lower id). A burg is
 * never its own neighbour.
 */
export function nearbyBurgs(world: World, burg: WorldBurg): CityProfileNearby[] {
  const best: { burg: WorldBurg; squared: number }[] = [];
  for (const other of world.burgs) {
    if (other.id === burg.id) continue;
    const dx = other.x - burg.x;
    const dy = other.y - burg.y;
    const squared = dx * dx + dy * dy;
    if (!Number.isFinite(squared)) continue;
    let at = best.length;
    while (
      at > 0 &&
      (best[at - 1].squared > squared ||
        (best[at - 1].squared === squared && best[at - 1].burg.id > other.id))
    ) {
      at--;
    }
    if (at >= MAX_NEARBY) continue;
    best.splice(at, 0, { burg: other, squared });
    if (best.length > MAX_NEARBY) best.pop();
  }

  const { distance } = world.settings;
  const unit = cleanText(distance?.unit);
  return best.map(({ burg: other, squared }) => {
    const group = cleanText(other.group);
    const state =
      other.state !== undefined && other.state.id > 0 ? cleanText(other.state.name) : undefined;
    const length =
      distance !== undefined && unit !== undefined
        ? Math.round(Math.sqrt(squared) * distance.scale * 10) / 10
        : 0;
    const by = routeBetween(world, burg.id, other.id);
    return {
      id: other.id,
      name: burgName(other),
      ...(group !== undefined && { group }),
      ...(state !== undefined && { state }),
      direction: compassDirection(burg, other),
      ...(length > 0 && { distance: length, unit }),
      ...(by !== undefined && { by }),
    };
  });
}
