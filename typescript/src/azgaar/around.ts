/**
 * The `world.around` of a city profile: the markers of the map, and the battles of the Chronicle,
 * within a day's travel of a burg. See `docs/AZGAAR_MAPPINGS.md`.
 *
 * Nothing is invented: it needs the unit and the scale of the map, a place needs a name and a
 * point, and a route is told only when it passes through the place's own cell. Every text is the
 * user's own file and is cleaned; a note is read as text (see `htmlToText`) and cut to its first
 * sentence.
 */

import type { CityProfileAround } from '../services/CityProfile';
import { htmlToText } from './htmlText';
import { compassDirection, type RouteBy } from './nearby';
import { cleanText } from './text';
import type { World, WorldBurg } from './types';

/** The most places of the list, and the longest note of one (the schema says the same). */
export const MAX_AROUND = 10;
export const MAX_AROUND_NOTE = 200;

/** The kilometres in one of each unit of distance of the app; other units cannot be measured. */
export const KM_PER_UNIT: Record<string, number> = {
  km: 1,
  mi: 1.609,
  lg: 4.828,
  league: 4.828,
  leagues: 4.828,
  vr: 1.067,
  nmi: 1.852,
  nlg: 5.556,
};

/** A day's travel: thirty miles. */
export const DAY_KM = 48;

const MARKER_TYPE = /^[a-z][a-z0-9-]{0,39}$/;
/** The marker of where the players are: not a place of the world. */
const NOT_PLACES = new Set(['party']);
const BY_ORDER: readonly [string, RouteBy][] = [
  ['roads', 'road'],
  ['trails', 'trail'],
  ['searoutes', 'sea'],
];

/** The first sentence of a note, as one line of at most `MAX_AROUND_NOTE` characters. */
function firstSentence(html: string | undefined): string | undefined {
  const text = htmlToText(html, MAX_AROUND_NOTE * 3);
  if (text === undefined) return undefined;
  const line = text.split('\n')[0];
  const sentence = /^.*?[.!?](?=\s|$)/.exec(line)?.[0] ?? line;
  const chars = Array.from(sentence);
  if (chars.length <= MAX_AROUND_NOTE) return sentence;
  const cut = chars.slice(0, MAX_AROUND_NOTE - 1).join('');
  const space = cut.lastIndexOf(' ');
  return `${(space > MAX_AROUND_NOTE * 0.6 ? cut.slice(0, space) : cut).trimEnd()}…`;
}

/** The kind of route that passes through a cell: a road, else a trail, else a sea route. */
function routeAt(world: World, cell: number): RouteBy | undefined {
  return BY_ORDER.find(([group]) =>
    world.routes.some((route) => route.group === group && route.cells.includes(cell))
  )?.[1];
}

interface Candidate {
  x: number;
  y: number;
  cell?: number;
  id: number;
  entry: Pick<CityProfileAround, 'type' | 'name' | 'note' | 'year' | 'war'>;
}

function markerCandidates(world: World): Candidate[] {
  return world.markers.flatMap(({ id, type, cell, x, y, ...marker }) => {
    const name = cleanText(marker.name);
    if (name === undefined || x === undefined || y === undefined) return [];
    if (type === undefined || !MARKER_TYPE.test(type) || NOT_PLACES.has(type)) return [];
    const note = firstSentence(marker.note);
    return [{ x, y, cell, id, entry: { type, name, ...(note !== undefined && { note }) } }];
  });
}

function battleCandidates(world: World): Candidate[] {
  const now = world.settings.calendar?.year;
  const wars = new Map(
    world.events.filter((e) => e.type === 'war').map((e) => [e.id, cleanText(e.name)])
  );
  return world.events.flatMap((event) => {
    const name = cleanText(event.name);
    const { x, y, cell, id, year, parent } = event;
    if (event.type !== 'battle' || name === undefined) return [];
    if (x === undefined || y === undefined || (now !== undefined && year > now)) return [];
    const war = parent === undefined ? undefined : wars.get(parent);
    const entry = { type: 'battle', name, year, ...(war !== undefined && { war }) };
    return [{ x, y, cell, id, entry }];
  });
}

/** A place around a burg and its point on the map. */
export interface AroundSpot {
  x: number;
  y: number;
  place: CityProfileAround;
}

/**
 * The at most ten places within a day's travel of the burg, nearest first (a tie goes by name),
 * each with its point, so a map can mark it. What stands on the burg's own cell is in the town,
 * not around it (the sheet tells it).
 */
export function aroundSpots(world: World, burg: WorldBurg): AroundSpot[] {
  const { distance } = world.settings;
  const unit = cleanText(distance?.unit);
  if (distance === undefined || unit === undefined) return [];
  const km = KM_PER_UNIT[unit.toLowerCase()];
  if (km === undefined || !(distance.scale > 0)) return [];

  return [...markerCandidates(world), ...battleCandidates(world)]
    .flatMap((place) => {
      if (burg.cell >= 0 && place.cell === burg.cell) return [];
      const length = Math.hypot(place.x - burg.x, place.y - burg.y) * distance.scale;
      if (!(length > 0) || length * km > DAY_KM) return [];
      return [{ place, length }];
    })
    .sort(
      (a, b) =>
        a.length - b.length ||
        a.place.entry.name.localeCompare(b.place.entry.name, 'en') ||
        a.place.id - b.place.id
    )
    .slice(0, MAX_AROUND)
    .map(({ place, length }) => {
      const by = place.cell === undefined ? undefined : routeAt(world, place.cell);
      const entry = {
        ...place.entry,
        direction: compassDirection(burg, place),
        distance: Math.max(0.1, Math.round(length * 10) / 10),
        unit,
        ...(by !== undefined && { by }),
      };
      return { x: place.x, y: place.y, place: entry };
    });
}

/** The `world.around` of a profile: the places of `aroundSpots` without their points. */
export function aroundOf(world: World, burg: WorldBurg): CityProfileAround[] {
  return aroundSpots(world, burg).map(({ place }) => place);
}
