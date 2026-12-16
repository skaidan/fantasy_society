/**
 * City profiles for the burgs of a world.
 *
 * A burg with a city link can go through the watabou fetch, as `fantasy-city profile --url` does
 * (the profile then has the map's buildings and districts and `source` = the watabou link). Every
 * other burg (no `--fetch`, a village, no link, a link the file cannot give exactly, a failed
 * fetch) gets a map-less profile made from the burg's sheet alone (`mapless: true`). Every
 * profile, fetched or not, carries the `world` block (state, province, culture, religion, biome,
 * neighbours: see `worldBlock`) that the Python side puts in the lore.
 */

import { City } from '../models/City';
import { CityJsonParser } from '../parsers/CityJsonParser';
import { buildCityProfile, CITY_PROFILE_VERSION, type CityProfile } from '../services/CityProfile';
import { fetchWatabouMap, type BrowserLauncher } from '../watabou/fetch';
import { fnv1a } from '../watabou/url';
import type { World, WorldBurg } from './types';
import { worldBlock } from './worldBlock';

export type ProfileMode = 'fetched' | 'mapless';

export interface BurgProfile {
  burg: WorldBurg;
  profile: CityProfile;
  mode: ProfileMode;
  /** Why the profile is map-less although a map was asked for. */
  note?: string;
}

export interface WorldProfileOptions {
  /** Fetch the watabou map of every burg that has an exact city link. */
  fetch?: boolean;
  launcher?: BrowserLauncher;
  timeoutMs?: number;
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
  let failures = 0;
  let giveUp = false;

  for (const [index, burg] of burgs.entries()) {
    const label = `${index + 1}/${burgs.length} ${burg.id} ${profileName(burg)}`;
    let result: BurgProfile | undefined;
    const { link } = burg;
    const fetchable = link.kind === 'city' && link.url !== undefined && link.exact;

    if (options.fetch === true && fetchable && !giveUp) {
      options.onProgress?.(`${label}: fetching ${link.url}`);
      try {
        const { json, source } = await fetchWatabouMap(link.url as string, {
          launcher: options.launcher,
          timeoutMs: options.timeoutMs,
        });
        const city = new City(new CityJsonParser().parse(json));
        const profile = buildCityProfile(city, {
          name: profileName(burg),
          population: profilePopulation(burg),
          seed: burgProfileSeed(burg),
          source,
          world: worldBlock(world, burg),
        });
        result = { burg, profile, mode: 'fetched' };
        failures = 0;
      } catch (error) {
        const message = error instanceof Error ? error.message : String(error);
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
    } else if (options.fetch === true && !fetchable) {
      options.onProgress?.(`${label}: no exact city link, map-less`);
      result = {
        burg,
        profile: maplessProfile(burg, world),
        mode: 'mapless',
        note: link.reason ?? `no city map (${link.kind})`,
      };
    } else if (options.fetch === true && giveUp) {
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
