/**
 * The city map of a burg of a world, from a watabou export the user loaded. No DOM here.
 *
 * The profile is made as `fantasy-city world --fetch` makes one for a fetched map: the burg's
 * name, people and seed, and the world block. Nothing is fetched.
 */

import {
  burgProfileSeed,
  nameSlug,
  profileStem,
  worldBlock,
  type ProfileSource,
  type World,
  type WorldBurg,
} from './lib';
import { buildProfile, readWatabouUrl, sourceOf, type BuiltProfile } from './pipeline';

export interface BurgMap {
  /** The file name of the burg's profile, as in the world's profile files. */
  fileName: string;
  built: BuiltProfile;
  /** The name the loaded file has when it is not the burg's, else `undefined`. */
  otherName?: string;
}

/** The name a downloaded file gives its city: no ending, no "(1)" of a repeated download. */
function fileCity(fileName: string): string {
  return fileName
    .replace(/\.[^.]*$/, '')
    .replace(/\s*\(\d+\)$/, '')
    .replace(/[_-]+/g, ' ')
    .trim();
}

/** watabou's export names no city: only the file's name can say it is another one. */
function otherNameOf(fileName: string, burgName: string): string | undefined {
  const city = fileCity(fileName);
  const plain = (name: string): string => nameSlug(name).replace(/-/g, '');
  return city === '' || plain(city) === plain(burgName) ? undefined : city;
}

/** The `source` of the profile: the burg's own city link, when the file seems to be its map. */
function sourceFor(burg: WorldBurg, text: string): ProfileSource | undefined {
  if (burg.link.kind !== 'city' || burg.link.url === undefined) return undefined;
  const reading = readWatabouUrl(burg.link.url);
  return reading.ok ? sourceOf(reading.parsed, text) : undefined;
}

/** The profile of a burg with the map of a watabou export. Throws `ProfileFailure`. */
export function burgMap(world: World, burg: WorldBurg, text: string, fileName: string): BurgMap {
  const name = burg.name.trim() === '' ? `Burg ${burg.id}` : burg.name.trim();
  const otherName = otherNameOf(fileName, name);
  const source = otherName === undefined ? sourceFor(burg, text) : undefined;
  const built = buildProfile(text, {
    name,
    population: Math.max(1, burg.people),
    seed: burgProfileSeed(burg),
    ...(source === undefined ? {} : { source }),
    world: worldBlock(world, burg),
  });
  return {
    fileName: `${profileStem(burg, built.profile)}.json`,
    built,
    ...(otherName === undefined ? {} : { otherName }),
  };
}

/** The world's profile files with one burg's profile replaced (`[{name, profile}]` as JSON). */
export function replaceProfile(filesJson: string, fileName: string, profileJson: string): string {
  const files = JSON.parse(filesJson) as Array<{ name: string; profile: unknown }>;
  if (!files.some((file) => file.name === fileName)) {
    throw new Error(`the world has no profile ${fileName}`);
  }
  return JSON.stringify(
    files.map((file) =>
      file.name === fileName
        ? { name: fileName, profile: JSON.parse(profileJson) as unknown }
        : file
    )
  );
}

/** True when the text is a GeoJSON like a watabou export (an Azgaar export is never one). */
export function looksLikeCityExport(text: string): boolean {
  return /^\s*\{[\s\S]{0,200}?"type"\s*:\s*"FeatureCollection"/.test(text);
}
