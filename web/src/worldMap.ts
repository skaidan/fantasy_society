/**
 * The world map of the map pane, as plain data. No DOM here.
 *
 * A `.map` holds Azgaar's own SVG of the map. It is untrusted: the page shows it only as an
 * image (an image runs no script and loads nothing from elsewhere). A JSON export has no drawing,
 * so a simple one is made from the burgs.
 */

import { aroundSpots, type World } from './lib';

/** How many state colours there are (`tone-0`... in style.css). */
const TONES = 6;
/** The map's size when the file does not say it and no burg gives one. */
const DEFAULT_SIZE = 1000;

export interface MapSize {
  width: number;
  height: number;
}

export interface BurgDot {
  id: number;
  x: number;
  y: number;
  /** The colour of its state, `null` for a burg of no state. */
  tone: number | null;
  capital: boolean;
}

/** The size of the map in its own coordinates: the file's, else what holds every burg. */
export function mapSize(world: World): MapSize {
  const far = (key: 'x' | 'y'): number =>
    world.burgs.reduce((most, burg) => (burg[key] > most ? burg[key] : most), 0) * 1.05;
  const size = (given: number | undefined, key: 'x' | 'y'): number =>
    given !== undefined && Number.isFinite(given) && given > 0 ? given : far(key) || DEFAULT_SIZE;
  return { width: size(world.width, 'x'), height: size(world.height, 'y') };
}

/** The dots of the burgs that have a place; capitals last, so they are drawn on top. */
export function burgDots(world: World): BurgDot[] {
  return world.burgs
    .filter((burg) => Number.isFinite(burg.x) && Number.isFinite(burg.y))
    .map((burg) => ({
      id: burg.id,
      x: burg.x,
      y: burg.y,
      tone: burg.state === undefined || burg.state.id === 0 ? null : burg.state.id % TONES,
      capital: burg.capital,
    }))
    .sort((a, b) => Number(a.capital) - Number(b.capital));
}

/** A place within a day's travel of a burg, to mark on the world map. */
export interface PlaceDot {
  x: number;
  y: number;
  name: string;
}

/** The places around a burg (`world.around` of its profile), with their points. */
export function placeDots(world: World, id: number): PlaceDot[] {
  const burg = world.burgs.find((entry) => entry.id === id);
  if (burg === undefined) return [];
  return aroundSpots(world, burg).map(({ x, y, place }) => ({ x, y, name: place.name }));
}

/** The burg nearest to a point, no further than `radius` (map units); only the ids `allowed`. */
export function nearestBurg(
  dots: readonly BurgDot[],
  x: number,
  y: number,
  radius: number,
  allowed?: ReadonlySet<number>
): number | undefined {
  let best: number | undefined;
  let least = radius;
  for (const dot of dots) {
    if (allowed !== undefined && !allowed.has(dot.id)) continue;
    const distance = Math.hypot(dot.x - x, dot.y - y);
    if (distance <= least) {
      least = distance;
      best = dot.id;
    }
  }
  return best;
}

/** An attribute of a start tag, set to a value (added when the tag has none). */
function withAttribute(tag: string, name: string, value: string): string {
  const pattern = new RegExp(`(\\s${name}=)("[^"]*"|'[^']*')`);
  return pattern.test(tag)
    ? tag.replace(pattern, `$1"${value}"`)
    : tag.replace(/^<svg/, `<svg ${name}="${value}"`);
}

/**
 * The few rules of Azgaar's own stylesheet that the save does not carry and without which the
 * drawing is wrong: the coasts are lines, not black shapes; the land colour is only on the land;
 * names are centred on their place.
 */
const AZGAAR_RULES =
  '<style>#coastline{fill:none}#landmass{mask:url(#land)}' +
  '#labels text{text-anchor:middle;dominant-baseline:central}</style>';

/**
 * The SVG of a `.map` ready to be shown as an image of the whole map: the SVG namespace, the size
 * of the map as `width`, `height` and `viewBox` (the save may keep the window's), and no zoom left
 * on the `viewbox` group. Scripts are cut out as well, although an image runs none. Layers that
 * Azgaar hides keep their own style and stay hidden. `undefined` when the text is not an SVG.
 */
export function imageSvg(svg: string, size: MapSize): string | undefined {
  const root = /^\s*<svg\b[^>]*>/.exec(svg)?.[0];
  if (root === undefined) return undefined;
  let tag = root.trim();
  if (!/\sxmlns=/.test(tag)) tag = withAttribute(tag, 'xmlns', 'http://www.w3.org/2000/svg');
  if (!/\sxmlns:xlink=/.test(tag)) {
    tag = withAttribute(tag, 'xmlns:xlink', 'http://www.w3.org/1999/xlink');
  }
  tag = withAttribute(tag, 'width', String(size.width));
  tag = withAttribute(tag, 'height', String(size.height));
  tag = withAttribute(tag, 'viewBox', `0 0 ${size.width} ${size.height}`);
  const rest = svg
    .slice(root.length)
    .replace(/<script\b[\s\S]*?(<\/script\s*>|$)/gi, '')
    .replace(/<g\b[^>]*\sid="viewbox"[^>]*>/, (group) => group.replace(/\stransform="[^"]*"/, ''));
  return tag + AZGAAR_RULES + rest;
}
