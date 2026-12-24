/**
 * City profiles for the burgs of a world.
 *
 * A burg with a city link can go through a watabou fetch (the `fetchMap` option; this file does no IO), as `fantasy-city profile --url` does
 * (the profile then has the map's buildings and districts and `source` = the watabou link). Every
 * other burg (no `--fetch`, a village, no link, a link the file cannot give exactly, a failed
 * fetch) gets a map-less profile made from the burg's sheet alone (`mapless: true`). Every
 * profile, fetched or not, carries the `world` block (state, province, culture, religion, biome,
 * neighbours: see `worldBlock`) that the Python side puts in the lore.
 */

import {
  CITY_PROFILE_VERSION,
  profileFromJson,
  type CityProfile,
  type ProfileSource,
} from '../services/CityProfile';
import { errorMessage } from '../utils/errors';
import { fnv1a } from '../watabou/url';
import type { World, WorldBurg } from './types';
import { worldBlock } from './worldBlock';

type ProfileMode = 'fetched' | 'mapless';

export interface BurgProfile {
  burg: WorldBurg;
  profile: CityProfile;
  mode: ProfileMode;
  /** Why the profile is map-less although a map was asked for. */
  note?: string;
}

/** Gets the watabou export of a city link: its text, and the `source` of the profile. */
export type MapFetcher = (url: string) => Promise<{ json: string; source: ProfileSource }>;

export interface WorldProfileOptions {
  /**
   * Fetch the watabou map of every burg that has an exact city link with this (the CLI gives the
   * browser fetch). Without it no map is fetched and every profile is map-less.
   */
  fetchMap?: MapFetcher;
  /** Only the burgs this accepts. */
  select?: (burg: WorldBurg) => boolean;
  /** Called with each profile as soon as it is made. */
  onProfile?: (result: BurgProfile, index: number, total: number) => void | Promise<void>;
  /** Called with a line of progress. */
  onProgress?: (line: string) => void;
}

/** After this many fetches fail in a row, the rest are not tried. */
const MAX_FAILURES_IN_A_ROW = 3;

/** The seed of a burg's profile: the 13-digit seed of its link, or a fixed number made from it. */
export function burgProfileSeed(burg: WorldBurg): number {
  if (/^\d{1,15}$/.test(burg.seed)) {
    const number = Number(burg.seed);
    if (Number.isSafeInteger(number)) return number;
  }
  return fnv1a(burg.seed);
}

/** An ASCII slug of a name, at most 40 characters; `burg` when nothing is left. */
export function nameSlug(name: string): string {
  const text = name
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 40);
  return text === '' ? 'burg' : text;
}

/**
 * The file name (without `.json`) of a burg's profile in `world --profiles DIR`: its id and the
 * slug of its name. `fantasy-lore world` uses it for the links between the pages.
 */
export function profileStem(burg: WorldBurg, profile: CityProfile): string {
  return `${burg.id}-${nameSlug(profile.name)}`;
}

function profileName(burg: WorldBurg): string {
  const name = burg.name.trim();
  return name === '' ? `Burg ${burg.id}` : name;
}

function profilePopulation(burg: WorldBurg): number {
  return Math.max(1, burg.people);
}

/**
 * The profile of a burg from its sheet alone: name, seed, people, the features its flags and its
 * cell give, and the buildings its flags name (a temple, a market centre). There are no
 * districts and no `source`: no map was read, so there is no map to point at. It says so with
 * `mapless: true`, and carries the `world` block when the world is given.
 */
export function maplessProfile(burg: WorldBurg, world?: World): CityProfile {
  const buildings: CityProfile['buildings'] = {};
  if (burg.temple) buildings.temple = 1;
  if (burg.plaza) buildings.market = 1;
  const profile: CityProfile = {
    profileVersion: CITY_PROFILE_VERSION,
    name: profileName(burg),
    seed: burgProfileSeed(burg),
    population: profilePopulation(burg),
    features: {
      walls: burg.walls,
      river: burg.river !== undefined,
      water: burg.port || burg.coast === true,
    },
    buildings,
    districts: [],
    mapless: true,
  };
  if (world !== undefined) profile.world = worldBlock(world, burg);
  return profile;
}

/** Profiles of the burgs of a world, one at a time. Never throws for a fetch that fails. */
export async function worldProfiles(
  world: World,
  options: WorldProfileOptions = {}
): Promise<BurgProfile[]> {
  const burgs = world.burgs.filter((burg) => options.select?.(burg) ?? true);
  const results: BurgProfile[] = [];
  const { fetchMap } = options;
  let failures = 0;
  let giveUp = false;

  for (const [index, burg] of burgs.entries()) {
    const label = `${index + 1}/${burgs.length} ${burg.id} ${profileName(burg)}`;
    let result: BurgProfile | undefined;
    const { link } = burg;
    const fetchable = link.kind === 'city' && link.url !== undefined && link.exact;

    if (fetchMap !== undefined && fetchable && !giveUp) {
      options.onProgress?.(`${label}: fetching ${link.url}`);
      try {
        const { json, source } = await fetchMap(link.url as string);
        const { profile } = profileFromJson(json, {
          name: profileName(burg),
          population: profilePopulation(burg),
          seed: burgProfileSeed(burg),
          source,
          world: worldBlock(world, burg),
        });
        result = { burg, profile, mode: 'fetched' };
        failures = 0;
      } catch (error) {
        const message = errorMessage(error);
        failures++;
        if (failures >= MAX_FAILURES_IN_A_ROW) {
          giveUp = true;
          options.onProgress?.(
            `${MAX_FAILURES_IN_A_ROW} fetches failed in a row; the rest are map-less`
          );
        }
        result = {
          burg,
          profile: maplessProfile(burg, world),
          mode: 'mapless',
          note: `the watabou map could not be fetched (${message})`,
        };
      }
    } else if (fetchMap !== undefined && !fetchable) {
      options.onProgress?.(`${label}: no exact city link, map-less`);
      result = {
        burg,
        profile: maplessProfile(burg, world),
        mode: 'mapless',
        note: link.reason ?? `no city map (${link.kind})`,
      };
    } else if (fetchMap !== undefined && giveUp) {
      result = {
        burg,
        profile: maplessProfile(burg, world),
        mode: 'mapless',
        note: 'the watabou fetch was given up after repeated failures',
      };
    } else {
      options.onProgress?.(`${label}: map-less`);
      result = { burg, profile: maplessProfile(burg, world), mode: 'mapless' };
    }
    results.push(result);
    await options.onProfile?.(result, index, burgs.length);
  }
  return results;
}
