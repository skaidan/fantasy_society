#!/usr/bin/env node
/**
 * `fantasy-city` command line.
 *
 *   fantasy-city profile <export.json> --name N --population N --seed N [--output FILE]
 *   fantasy-city profile --url <watabou URL> [--name N] [--population N] [--seed N] [--output FILE]
 *   fantasy-city fetch <watabou URL> [--output FILE]
 *   fantasy-city plans <map> [--profile P | --seed N] [--only-public] [--building N ...] [--output FILE]
 *   fantasy-city world <azgaar export> [--profiles DIR [--fetch]] [--burg ID|NAME] [--state ID|NAME]
 *
 * Exit codes: 0 ok, 1 runtime error (file, JSON, city, write), 2 usage error.
 * `runCli` does the work and returns the exit code; only the bottom of this file
 * touches `process`. The library entry (`index.ts`) does not import this file.
 */

import fs from 'fs';
import { parseArgs } from 'util';
import {
  InvalidProfileOptionsError,
  profileFromJson,
  serializeCityProfile,
  type CityProfileOptions,
} from './services/CityProfile';
import { errorMessage } from './utils/errors';
import { DEFAULT_TIMEOUT_MS, fetchWatabouMap, type BrowserLauncher } from './watabou/fetch';
import { profileSeed, WatabouUrlError } from './watabou/url';
import {
  AzgaarFormatError,
  MAX_WORLD_BYTES,
  readWorld,
  type World,
  type WorldBurg,
} from './azgaar';
import { worldProfiles, type MapFetcher } from './azgaar/profiles';
import path from 'path';
import { plansFromJson, PlansOptionsError, serializePlans } from './plans';

export interface CliIo {
  stdout: (text: string) => void;
  stderr: (text: string) => void;
}

export const USAGE = `Usage: fantasy-city profile <export.json> --name NAME --population N --seed N [--output FILE]
       fantasy-city profile --url URL [--name NAME] [--population N] [--seed N] [--output FILE]
       fantasy-city fetch URL [--output FILE]
       fantasy-city plans FILE [--profile P | --seed N] [--only-public] [--building N ...] [--output FILE]
       fantasy-city world FILE [--burg ID|NAME] [--state ID|NAME] [--profiles DIR [--fetch]]

Build a city profile (JSON) from a city exported by watabou's generator, or from its URL.

profile options:
  --name NAME        City name (required; with --url, the URL's name by default)
  --population N     Requested total population, positive integer (required; with --url, the URL's)
  --seed N           Seed for classification and distribution, integer (required; with --url, the
                     URL's seed, or a fixed number made from it when it is not a safe integer)
  --url URL          A https://watabou.github.io/city-generator/ URL instead of a file
  --output FILE      Write the profile to FILE instead of stdout
  -h, --help         Show this help

fetch writes the watabou JSON export of a URL. A URL needs Microsoft Edge or Google Chrome and
the optional package playwright-core: the page is opened in a headless browser, which downloads
the export itself. Set FANTASY_CITY_BROWSER to the path of another Chromium-based browser.
  --timeout SECONDS  How long to wait for the download (default 60)

plans writes the plan links of a city map as a sidecar JSON (<city>.plans.json): a recipe (tool, seed,
tags, floors, footprint bit map, URL) for each public building (temple, tavern, inn, market,
guardhouse, administrative; a type with no good tool is listed with plan null and a reason). It only
builds links: no network, nothing is fetched, and the plan tool's version is left null.
  --profile P        The profile of the city (its seed draws the types; its source URL's seed
                     names the buildings). Without it, give --seed
  --seed N           The seed, integer, when there is no profile
  --building N       Also the building with this index (repeat for more)
  --only-public      Only the public buildings (the default); not with --building
  --output FILE      Write to FILE instead of stdout

world reads an export of Azgaar's Fantasy Map Generator (the Full or Minimal JSON export, or the
.map save, plain, base64 or gzip) and prints the burgs with the world around them as JSON.
  --burg ID|NAME     Only this burg (its id, or its name)
  --state ID|NAME    Only the burgs of this state (its id, or its name or full name); with --burg,
                     only that burg if it belongs to the state. Each profile still lists the
                     nearest burgs of the whole world.
  --profiles DIR     Write one profile per burg to DIR/<id>-<name>.json instead of printing
  --fetch            With --profiles: fetch the watabou map of each burg that has a city link
                     (one at a time; needs a browser as for fetch). The others, and the ones that
                     fail, get a profile made from the burg's sheet alone, with no map.

Exit codes: 0 ok, 1 error, 2 usage error.
`;

class UsageError extends Error {}

const INTEGER = /^-?\d+$/;

function parseInteger(option: string, value: string): number {
  if (!INTEGER.test(value)) {
    throw new UsageError(`--${option} must be an integer, got "${value}"`);
  }
  return Number(value);
}

export interface CliDeps {
  /** The browser used to fetch a URL (tests give a fake one). */
  launcher?: BrowserLauncher;
}

type OptionSet = Record<string, { type: 'string' | 'boolean'; short?: string; multiple?: boolean }>;

/**
 * Parse the arguments of a command. Returns undefined when it asked for help (printed here):
 * the one help check of every command.
 */
function parseCommand<T extends OptionSet>(args: string[], options: T, io: CliIo) {
  let parsed;
  try {
    parsed = parseArgs({
      args,
      allowPositionals: true,
      options: { ...options, help: { type: 'boolean', short: 'h' } },
    });
  } catch (error) {
    throw new UsageError(errorMessage(error));
  }
  if ((parsed.values as { help?: boolean }).help) {
    io.stdout(USAGE);
    return undefined;
  }
  return parsed;
}

/** Print the text, or write it to a file. */
function emit(output: string, file: string | undefined, io: CliIo): number {
  if (file === undefined) {
    io.stdout(output);
    return 0;
  }
  try {
    fs.writeFileSync(file, output, 'utf-8');
  } catch (error) {
    io.stderr(`Error: cannot write ${file}: ${errorMessage(error)}\n`);
    return 1;
  }
  return 0;
}

function timeoutMs(value: string | undefined): number {
  if (value === undefined) return DEFAULT_TIMEOUT_MS;
  const seconds = parseInteger('timeout', value);
  if (seconds <= 0) throw new UsageError('--timeout must be a positive number of seconds');
  return seconds * 1000;
}

/** The profile of the export `text`, printed or written; the one pipeline of both profile modes. */
function emitProfile(
  text: string,
  options: CityProfileOptions,
  file: string | undefined,
  io: CliIo
): number {
  let output: string;
  try {
    output = serializeCityProfile(profileFromJson(text, options).profile);
  } catch (error) {
    if (error instanceof InvalidProfileOptionsError) throw new UsageError(error.message);
    io.stderr(`Error: ${errorMessage(error)}\n`);
    return 1;
  }
  return emit(output, file, io);
}

const PROFILE_OPTIONS = {
  name: { type: 'string' },
  population: { type: 'string' },
  seed: { type: 'string' },
  output: { type: 'string' },
} as const;

function runProfile(args: string[], io: CliIo): number {
  const parsed = parseCommand(args, PROFILE_OPTIONS, io);
  if (parsed === undefined) return 0;
  const { values, positionals } = parsed;

  if (positionals.length !== 1) {
    throw new UsageError('expected exactly one input file');
  }
  for (const required of ['name', 'population', 'seed'] as const) {
    if (values[required] === undefined) throw new UsageError(`missing --${required}`);
  }
  const population = parseInteger('population', values.population as string);
  const seed = parseInteger('seed', values.seed as string);

  let raw: string;
  try {
    raw = fs.readFileSync(positionals[0], 'utf-8');
  } catch (error) {
    io.stderr(`Error: cannot read ${positionals[0]}: ${errorMessage(error)}\n`);
    return 1;
  }
  return emitProfile(raw, { name: values.name as string, population, seed }, values.output, io);
}

/** The seed and the URL of a profile file; undefined (the error printed) when it is unusable. */
function readProfileSeed(
  file: string,
  io: CliIo
): { seed: number; sourceUrl?: string } | undefined {
  try {
    const profile = JSON.parse(fs.readFileSync(file, 'utf-8')) as {
      seed?: unknown;
      source?: { url?: unknown };
    };
    if (typeof profile !== 'object' || profile === null || !Number.isSafeInteger(profile.seed)) {
      throw new Error('it has no integer "seed"');
    }
    const url = profile.source?.url;
    return {
      seed: profile.seed as number,
      ...(typeof url === 'string' && { sourceUrl: url }),
    };
  } catch (error) {
    io.stderr(`Error: cannot read profile ${file}: ${errorMessage(error)}\n`);
    return undefined;
  }
}

/** `plans`: the sidecar of plan links of a city map. */
function runPlans(args: string[], io: CliIo): number {
  const parsed = parseCommand(
    args,
    {
      profile: { type: 'string' },
      seed: { type: 'string' },
      building: { type: 'string', multiple: true },
      'only-public': { type: 'boolean' },
      output: { type: 'string' },
    },
    io
  );
  if (parsed === undefined) return 0;
  const { values, positionals } = parsed;
  if (positionals.length !== 1) throw new UsageError('expected exactly one map file');
  if (values.profile !== undefined && values.seed !== undefined) {
    throw new UsageError('give --profile or --seed, not both');
  }
  if (values.profile === undefined && values.seed === undefined) {
    throw new UsageError('give --profile or --seed: the building types are drawn from a seed');
  }
  const buildings = (values.building ?? []).map((value) => parseInteger('building', value));
  if (buildings.some((index) => index < 0)) throw new UsageError('--building must not be negative');
  let source: { seed: number; sourceUrl?: string } | undefined;
  if (values.profile !== undefined) {
    source = readProfileSeed(values.profile, io);
    if (source === undefined) return 1;
  } else {
    source = { seed: parseInteger('seed', values.seed as string) };
  }
  let raw: string;
  try {
    raw = fs.readFileSync(positionals[0], 'utf-8');
  } catch (error) {
    io.stderr(`Error: cannot read ${positionals[0]}: ${errorMessage(error)}\n`);
    return 1;
  }
  let output: string;
  try {
    output = serializePlans(
      plansFromJson(raw, { ...source, buildings, onlyPublic: values['only-public'] })
    );
  } catch (error) {
    if (error instanceof PlansOptionsError) throw new UsageError(error.message);
    io.stderr(`Error: ${errorMessage(error)}\n`);
    return 1;
  }
  return emit(output, values.output, io);
}

async function runFetch(args: string[], io: CliIo, deps: CliDeps): Promise<number> {
  const parsed = parseCommand(
    args,
    { output: { type: 'string' }, timeout: { type: 'string' } },
    io
  );
  if (parsed === undefined) return 0;
  const { values, positionals } = parsed;
  if (positionals.length !== 1) throw new UsageError('expected exactly one URL');
  const { json } = await fetchWatabouMap(positionals[0], {
    launcher: deps.launcher,
    timeoutMs: timeoutMs(values.timeout),
  });
  return emit(json, values.output, io);
}

async function runProfileUrl(args: string[], io: CliIo, deps: CliDeps): Promise<number> {
  const parsed = parseCommand(
    args,
    { ...PROFILE_OPTIONS, url: { type: 'string' }, timeout: { type: 'string' } },
    io
  );
  if (parsed === undefined) return 0;
  const { values, positionals } = parsed;
  if (positionals.length > 0) throw new UsageError('give a file or --url, not both');
  const {
    json,
    parsed: url,
    source,
  } = await fetchWatabouMap(values.url as string, {
    launcher: deps.launcher,
    timeoutMs: timeoutMs(values.timeout),
  });
  const { params } = url;

  const name = values.name ?? params.name;
  if (name === undefined) throw new UsageError('the URL has no name: give --name');
  const population =
    values.population !== undefined
      ? parseInteger('population', values.population)
      : params.population;
  if (population === undefined)
    throw new UsageError('the URL has no population: give --population');
  let seed: number;
  if (values.seed !== undefined) {
    seed = parseInteger('seed', values.seed);
  } else {
    seed = profileSeed(url);
    if (params.seed === undefined) {
      io.stderr(
        params.seedText === undefined
          ? `Note: the URL has no seed; using ${seed} (a fixed number made from the URL).\n`
          : `Note: the URL's seed "${params.seedText}" is not a safe integer; using ${seed} (a fixed number made from it).\n`
      );
    }
  }
  return emitProfile(json, { name, population, seed, source }, values.output, io);
}

/** `profile`: a file, or `--url` for a watabou URL (which needs the browser). */
function profileCommand(args: string[], io: CliIo, deps: CliDeps): number | Promise<number> {
  const isUrl = args.some((arg) => arg === '--url' || arg.startsWith('--url='));
  return isUrl ? runProfileUrl(args, io, deps) : runProfile(args, io);
}

function slug(name: string): string {
  const text = name
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/^-+|-+$/g, '')
    .slice(0, 40);
  return text === '' ? 'burg' : text;
}

function selectBurg(world: World, wanted: string): (burg: WorldBurg) => boolean {
  const isId = /^\d+$/.test(wanted);
  const matches = (burg: WorldBurg): boolean =>
    isId ? burg.id === Number(wanted) : burg.name.toLowerCase() === wanted.toLowerCase();
  if (!world.burgs.some(matches)) throw new UsageError(`no burg "${wanted}" in the world`);
  return matches;
}

/** The burgs of a state, by its id or its name (or full name; case does not matter). */
function selectState(world: World, wanted: string): (burg: WorldBurg) => boolean {
  const isId = /^\d+$/.test(wanted);
  const lower = wanted.toLowerCase();
  const states = world.states.filter((state) =>
    isId
      ? state.id === Number(wanted)
      : state.name.toLowerCase() === lower || state.fullName?.toLowerCase() === lower
  );
  if (states.length === 0) throw new UsageError(`no state "${wanted}" in the world`);
  const ids = new Set(states.map((state) => state.id));
  return (burg) => ids.has(burg.state?.id ?? 0);
}

/** Both filters of `world` in one: a burg must pass each of those that were given. */
function both(
  first: ((burg: WorldBurg) => boolean) | undefined,
  second: ((burg: WorldBurg) => boolean) | undefined
): ((burg: WorldBurg) => boolean) | undefined {
  if (first === undefined) return second;
  if (second === undefined) return first;
  return (burg) => first(burg) && second(burg);
}

/** Read the Azgaar export at `file`; undefined (the error printed) when it cannot be read. */
function readWorldFile(file: string, io: CliIo): World | undefined {
  try {
    if (fs.statSync(file).size > MAX_WORLD_BYTES) {
      throw new AzgaarFormatError(`the file is larger than ${MAX_WORLD_BYTES / 1024 / 1024} MiB`);
    }
    return readWorld(fs.readFileSync(file));
  } catch (error) {
    if (error instanceof AzgaarFormatError) {
      io.stderr(`Error: ${error.message}\n`);
    } else {
      io.stderr(`Error: cannot read ${file}: ${errorMessage(error)}\n`);
    }
    return undefined;
  }
}

/** `world` without `--profiles`: the burgs with the world around them, as JSON. */
function printWorld(world: World, select: ((burg: WorldBurg) => boolean) | undefined, io: CliIo) {
  const burgs = select === undefined ? world.burgs : world.burgs.filter(select);
  const kinds: Record<string, number> = {};
  for (const burg of burgs) kinds[burg.link.kind] = (kinds[burg.link.kind] ?? 0) + 1;
  // the routes are for the nearby lists of the profiles: they would only make this listing huge
  const rest = Object.fromEntries(Object.entries(world).filter(([key]) => key !== 'routes'));
  const summary = { ...rest, burgs, counts: { burgs: burgs.length, links: kinds } };
  return emit(`${JSON.stringify(summary, null, 2)}\n`, undefined, io);
}

/** `world --profiles DIR`: one profile file per burg. */
async function writeWorldProfiles(
  world: World,
  dir: string,
  mapFetcher: MapFetcher | undefined,
  select: ((burg: WorldBurg) => boolean) | undefined,
  io: CliIo
): Promise<number> {
  try {
    fs.mkdirSync(dir, { recursive: true });
  } catch (error) {
    io.stderr(`Error: cannot create ${dir}: ${errorMessage(error)}\n`);
    return 1;
  }
  let written = 0;
  let mapless = 0;
  let writeError: string | undefined;
  await worldProfiles(world, {
    fetchMap: mapFetcher,
    select,
    onProgress: (line) => io.stderr(`${line}\n`),
    onProfile: (result) => {
      if (writeError !== undefined) return;
      const file = path.join(dir, `${result.burg.id}-${slug(result.profile.name)}.json`);
      try {
        fs.writeFileSync(file, serializeCityProfile(result.profile), 'utf-8');
      } catch (error) {
        writeError = `cannot write ${file}: ${errorMessage(error)}`;
        return;
      }
      written++;
      if (result.mode === 'mapless') mapless++;
      if (result.note !== undefined) io.stderr(`Note: ${result.burg.id}: ${result.note}\n`);
    },
  });
  if (writeError !== undefined) {
    io.stderr(`Error: ${writeError}\n`);
    return 1;
  }
  io.stderr(
    `${written} profiles written to ${dir} (${written - mapless} with a map, ${mapless} map-less)\n`
  );
  return 0;
}

async function runWorld(args: string[], io: CliIo, deps: CliDeps): Promise<number> {
  const parsed = parseCommand(
    args,
    {
      burg: { type: 'string' },
      state: { type: 'string' },
      profiles: { type: 'string' },
      fetch: { type: 'boolean' },
      timeout: { type: 'string' },
    },
    io
  );
  if (parsed === undefined) return 0;
  const { values, positionals } = parsed;
  if (positionals.length !== 1) throw new UsageError('expected exactly one Azgaar export file');
  if (values.fetch && values.profiles === undefined)
    throw new UsageError('--fetch needs --profiles');
  const timeout = timeoutMs(values.timeout);

  const world = readWorldFile(positionals[0], io);
  if (world === undefined) return 1;
  for (const warning of world.warnings) io.stderr(`Warning: ${warning}\n`);
  const select = both(
    values.burg === undefined ? undefined : selectBurg(world, values.burg),
    values.state === undefined ? undefined : selectState(world, values.state)
  );

  if (values.profiles === undefined) return printWorld(world, select, io);
  const mapFetcher: MapFetcher | undefined = values.fetch
    ? (url) => fetchWatabouMap(url, { launcher: deps.launcher, timeoutMs: timeout })
    : undefined;
  return writeWorldProfiles(world, values.profiles, mapFetcher, select, io);
}

const COMMANDS: Record<
  string,
  (args: string[], io: CliIo, deps: CliDeps) => number | Promise<number>
> = {
  profile: profileCommand,
  fetch: runFetch,
  plans: runPlans,
  world: runWorld,
};

/**
 * Run the CLI: the one dispatcher. Returns the exit code: 0 ok, 1 runtime error, 2 usage error
 * (a `UsageError`, or a `WatabouUrlError`: the URL is not one we accept).
 */
export async function runCli(argv: string[], io: CliIo, deps: CliDeps = {}): Promise<number> {
  const [command, ...rest] = argv;
  if (command === undefined) {
    io.stderr(USAGE);
    return 2;
  }
  if (command === '--help' || command === '-h') {
    io.stdout(USAGE);
    return 0;
  }
  try {
    const run = Object.prototype.hasOwnProperty.call(COMMANDS, command)
      ? COMMANDS[command]
      : undefined;
    if (run === undefined) throw new UsageError(`unknown command "${command}"`);
    return await run(rest, io, deps);
  } catch (error) {
    if (error instanceof UsageError) {
      io.stderr(`Error: ${error.message}\n\n${USAGE}`);
      return 2;
    }
    io.stderr(`Error: ${errorMessage(error)}\n`);
    return error instanceof WatabouUrlError ? 2 : 1;
  }
}

if (require.main === module) {
  void runCli(process.argv.slice(2), {
    stdout: (text) => {
      process.stdout.write(text);
    },
    stderr: (text) => {
      process.stderr.write(text);
    },
  }).then((code) => {
    process.exitCode = code;
  });
}
