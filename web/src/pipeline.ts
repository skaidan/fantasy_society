/**
 * From a watabou export to a city profile: the same steps as `fantasy-city profile`.
 *
 * No DOM here. The city library is the TypeScript package of this repository, not a copy.
 */

import {
  buildCityProfile,
  City,
  CityJsonParser,
  exportUrl,
  parseWatabouUrl,
  profileSeed,
  serializeCityProfile,
  type CityProfile,
  type ParsedWatabouUrl,
  type ProfileSource,
} from '../../typescript/src';

export interface ProfileOptions {
  name: string;
  population: number;
  seed: number;
  /** Written to the profile as `source`; only for a map that came from a watabou URL. */
  source?: ProfileSource;
}

/** What the URL field says: the values it fills in and the link that downloads the JSON. */
export type UrlReading =
  | {
      ok: true;
      parsed: ParsedWatabouUrl;
      name?: string;
      population?: number;
      seed: number;
      exportUrl: string;
    }
  | { ok: false; message: string };

/** Read the text of the "watabou URL" field with the library's parser (same rules, same messages). */
export function readWatabouUrl(text: string): UrlReading {
  try {
    const parsed = parseWatabouUrl(text);
    const { name, population } = parsed.params;
    return {
      ok: true,
      parsed,
      ...(name !== undefined ? { name } : {}),
      ...(population !== undefined ? { population } : {}),
      seed: profileSeed(parsed),
      exportUrl: exportUrl(parsed),
    };
  } catch (error) {
    return { ok: false, message: error instanceof Error ? error.message : String(error) };
  }
}

/** The `values.version` of a watabou export, or 'unknown' (the same rule as `fantasy-city fetch`). */
export function exportVersion(text: string): string {
  try {
    const data = JSON.parse(text) as { features?: Array<Record<string, unknown>> };
    const values = data.features?.find((f) => f?.id === 'values');
    return typeof values?.version === 'string' && values.version !== ''
      ? values.version
      : 'unknown';
  } catch {
    return 'unknown';
  }
}

/** The profile's `source` for a map file that was exported from this URL. */
export function sourceOf(parsed: ParsedWatabouUrl, exportText: string): ProfileSource {
  return { url: parsed.url, generator: 'mfcg', version: exportVersion(exportText) };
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
