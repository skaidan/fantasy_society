/**
 * From a watabou export to a city profile: the same steps as `fantasy-city profile`.
 *
 * No DOM here. The city library is the TypeScript package of this repository, not a copy.
 */

import {
  buildCityProfile,
  City,
  CityJsonParser,
  serializeCityProfile,
  type CityProfile,
} from '../../typescript/src';

export interface ProfileOptions {
  name: string;
  population: number;
  seed: number;
}

export interface BuiltProfile {
  /** The export, parsed (for drawing the map). */
  raw: unknown;
  profile: CityProfile;
  /** The text `fantasy-city profile` prints, which `fantasy-lore generate --profile -` reads. */
  profileJson: string;
}

/** A refusal the page shows as it is: the CLI's own message. */
export class ProfileFailure extends Error {}

/** Parse the text of a watabou export and build its profile. Throws `ProfileFailure`. */
export function buildProfile(text: string, options: ProfileOptions): BuiltProfile {
  try {
    const raw = new CityJsonParser().parse(text);
    const profile = buildCityProfile(new City(raw), options);
    return { raw, profile, profileJson: serializeCityProfile(profile) };
  } catch (error) {
    throw new ProfileFailure(error instanceof Error ? error.message : String(error));
  }
}
