/**
 * An Azgaar world in the page: read the file with the city library's `readWorld` (the code of
 * `fantasy-city world`), make the profile of every burg as `fantasy-city world --profiles` does,
 * and hand them to Python. No DOM here, and nothing leaves the browser.
 *
 * The files it reads are the ones the command line reads: the `.map` save (plain text or base64),
 * the Full JSON and the Minimal JSON export, and any of them gzipped (a gzip is opened here with
 * the browser's own `DecompressionStream`, because the library gunzips with Node's zlib).
 * Every burg gets a map-less profile: the page fetches no watabou map.
 */

import {
  AzgaarFormatError,
  errorMessage,
  mapSvgOf,
  MAX_WORLD_BYTES,
  profileStem,
  readWorld,
  serializeCityProfile,
  worldProfiles,
  type World,
} from './lib';

/** What went wrong with a file, for the page to say in its language (`detail` is the library's text). */
export type WorldFileProblem = 'tooBig' | 'notAzgaar' | 'noBurgs' | 'unreadable';

export class WorldFileError extends Error {
  constructor(
    readonly problem: WorldFileProblem,
    readonly detail: string
  ) {
    super(detail);
    this.name = 'WorldFileError';
  }
}

/** The steps of a load, for a progress line. `profiles` carries how many of how many are done. */
export type WorldStep =
  { step: 'reading' } | { step: 'parsing' } | { step: 'profiles'; done: number; total: number };

export interface LoadedWorld {
  world: World;
  /** `[{name, profile}]` as JSON: what `fantasy_lore.web.load_world` takes. */
  filesJson: string;
  /** Azgaar's drawing of the map, of a `.map` only. Untrusted: show it only as an image. */
  svg?: string;
}

const isGzip = (bytes: Uint8Array): boolean =>
  bytes.length > 2 && bytes[0] === 0x1f && bytes[1] === 0x8b;

/** The bytes of a gzip file, unpacked, never more than `MAX_WORLD_BYTES` (a gzip bomb stops). */
export async function gunzip(bytes: Uint8Array): Promise<Uint8Array> {
  const stream = new Blob([bytes as BlobPart])
    .stream()
    .pipeThrough(new DecompressionStream('gzip'));
  const reader = stream.getReader();
  const parts: Uint8Array[] = [];
  let size = 0;
  for (;;) {
    const { done, value } = await reader.read();
    if (done) break;
    size += value.length;
    if (size > MAX_WORLD_BYTES) {
      await reader.cancel();
      throw new WorldFileError(
        'tooBig',
        `the file is larger than ${MAX_WORLD_BYTES / 1024 / 1024} MiB unpacked`
      );
    }
    parts.push(value);
  }
  const out = new Uint8Array(size);
  let at = 0;
  for (const part of parts) {
    out.set(part, at);
    at += part.length;
  }
  return out;
}

/** The bytes of the file, unpacked when it is a gzip; refuses what is too large. */
async function unpack(bytes: Uint8Array): Promise<Uint8Array> {
  if (bytes.length > MAX_WORLD_BYTES) {
    throw new WorldFileError(
      'tooBig',
      `the file is larger than ${MAX_WORLD_BYTES / 1024 / 1024} MiB`
    );
  }
  let data = bytes;
  if (isGzip(data)) {
    try {
      data = await gunzip(data);
    } catch (error) {
      if (error instanceof WorldFileError) throw error;
      throw new WorldFileError('notAzgaar', 'the gzip file cannot be read');
    }
  }
  return data;
}

/** The world of unpacked bytes. */
function worldOf(data: Uint8Array): World {
  let world: World;
  try {
    world = readWorld(data);
  } catch (error) {
    if (error instanceof AzgaarFormatError) throw new WorldFileError('notAzgaar', error.message);
    throw new WorldFileError('unreadable', errorMessage(error));
  }
  if (world.burgs.length === 0) {
    throw new WorldFileError('noBurgs', 'the file has no burgs');
  }
  return world;
}

/** The world of the bytes of a file; refuses what is not an Azgaar export. */
export async function readWorldBytes(bytes: Uint8Array): Promise<World> {
  return worldOf(await unpack(bytes));
}

/** The profile files of every burg of a world, as the JSON of `fantasy_lore.web.load_world`. */
export async function worldFilesJson(
  world: World,
  onStep: (step: WorldStep) => void | Promise<void> = () => undefined
): Promise<string> {
  const items: string[] = [];
  await worldProfiles(world, {
    onProfile: async ({ burg, profile }, index, total) => {
      // the profile as the command writes it to its file, and the file's name
      items.push(
        `{"name":${JSON.stringify(`${profileStem(burg, profile)}.json`)},"profile":${serializeCityProfile(profile)}}`
      );
      if ((index + 1) % 100 === 0 || index + 1 === total) {
        await onStep({ step: 'profiles', done: index + 1, total });
      }
    },
  });
  return `[${items.join(',')}]`;
}

/** Read a file's bytes into a world and the profile files, reporting each step. */
export async function loadWorldBytes(
  bytes: Uint8Array,
  onStep: (step: WorldStep) => void | Promise<void> = () => undefined
): Promise<LoadedWorld> {
  await onStep({ step: 'parsing' });
  const data = await unpack(bytes);
  const world = worldOf(data);
  const svg = mapSvgOf(data);
  return {
    world,
    filesJson: await worldFilesJson(world, onStep),
    ...(svg === undefined ? {} : { svg }),
  };
}
