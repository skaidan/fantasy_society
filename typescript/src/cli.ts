#!/usr/bin/env node
/**
 * `fantasy-city` command line.
 *
 *   fantasy-city profile <export.json> --name N --population N --seed N [--output FILE]
 *   fantasy-city profile --url <watabou URL> [--name N] [--population N] [--seed N] [--output FILE]
 *   fantasy-city fetch <watabou URL> [--output FILE]
 *
 * Exit codes: 0 ok, 1 runtime error (file, JSON, city, write), 2 usage error.
 * `main` does the work and returns the exit code; only the bottom of this file
 * touches `process`. The library entry (`index.ts`) does not import this file.
 */

import fs from 'fs';
import { parseArgs } from 'util';
import { City } from './models/City';
import { CityJsonParser } from './parsers/CityJsonParser';
import {
  buildCityProfile,
  InvalidProfileOptionsError,
  serializeCityProfile,
} from './services/CityProfile';
import {
  DEFAULT_TIMEOUT_MS,
  fetchWatabouMap,
  WatabouFetchError,
  type BrowserLauncher,
} from './watabou/fetch';
import { profileSeed, WatabouUrlError } from './watabou/url';

export interface CliIo {
  stdout: (text: string) => void;
  stderr: (text: string) => void;
}

export const USAGE = `Usage: fantasy-city profile <export.json> --name NAME --population N --seed N [--output FILE]
       fantasy-city profile --url URL [--name NAME] [--population N] [--seed N] [--output FILE]
       fantasy-city fetch URL [--output FILE]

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

function errorMessage(error: unknown): string {
  return error instanceof Error ? error.message : String(error);
}

function runProfile(args: string[], io: CliIo): number {
  let parsed;
  try {
    parsed = parseArgs({
      args,
      allowPositionals: true,
      options: {
        name: { type: 'string' },
        population: { type: 'string' },
        seed: { type: 'string' },
        output: { type: 'string' },
        help: { type: 'boolean', short: 'h' },
      },
    });
  } catch (error) {
    throw new UsageError(errorMessage(error));
  }
  const { values, positionals } = parsed;

  if (values.help) {
    io.stdout(USAGE);
    return 0;
  }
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

  let output: string;
  try {
    const city = new City(new CityJsonParser().parse(raw));
    output = serializeCityProfile(
      buildCityProfile(city, { name: values.name as string, population, seed })
    );
  } catch (error) {
    if (error instanceof InvalidProfileOptionsError) throw new UsageError(error.message);
    io.stderr(`Error: ${errorMessage(error)}\n`);
    return 1;
  }

  return emit(output, values.output, io);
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

export interface CliDeps {
  /** The browser used to fetch a URL (tests give a fake one). */
  launcher?: BrowserLauncher;
}

function timeoutMs(value: string | undefined): number {
  if (value === undefined) return DEFAULT_TIMEOUT_MS;
  const seconds = parseInteger('timeout', value);
  if (seconds <= 0) throw new UsageError('--timeout must be a positive number of seconds');
  return seconds * 1000;
}

function parseOptions<T extends Record<string, { type: 'string' | 'boolean'; short?: string }>>(
  args: string[],
  options: T
) {
  try {
    return parseArgs({ args, allowPositionals: true, options });
  } catch (error) {
    throw new UsageError(errorMessage(error));
  }
}

async function runFetch(args: string[], io: CliIo, deps: CliDeps): Promise<number> {
  const { values, positionals } = parseOptions(args, {
    output: { type: 'string' },
    timeout: { type: 'string' },
    help: { type: 'boolean', short: 'h' },
  });
  if (values.help) {
    io.stdout(USAGE);
    return 0;
  }
  if (positionals.length !== 1) throw new UsageError('expected exactly one URL');
  const { json } = await fetchWatabouMap(positionals[0], {
    launcher: deps.launcher,
    timeoutMs: timeoutMs(values.timeout),
  });
  return emit(json, values.output, io);
}

async function runProfileUrl(args: string[], io: CliIo, deps: CliDeps): Promise<number> {
  const { values, positionals } = parseOptions(args, {
    url: { type: 'string' },
    name: { type: 'string' },
    population: { type: 'string' },
    seed: { type: 'string' },
    output: { type: 'string' },
    timeout: { type: 'string' },
    help: { type: 'boolean', short: 'h' },
  });
  if (values.help) {
    io.stdout(USAGE);
    return 0;
  }
  if (positionals.length > 0) throw new UsageError('give a file or --url, not both');
  const { json, parsed, source } = await fetchWatabouMap(values.url as string, {
    launcher: deps.launcher,
    timeoutMs: timeoutMs(values.timeout),
  });
  const { params } = parsed;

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
    seed = profileSeed(parsed);
    if (params.seed === undefined) {
      io.stderr(
        params.seedText === undefined
          ? `Note: the URL has no seed; using ${seed} (a fixed number made from the URL).\n`
          : `Note: the URL's seed "${params.seedText}" is not a safe integer; using ${seed} (a fixed number made from it).\n`
      );
    }
  }

  let output: string;
  try {
    const city = new City(new CityJsonParser().parse(json));
    output = serializeCityProfile(buildCityProfile(city, { name, population, seed, source }));
  } catch (error) {
    if (error instanceof InvalidProfileOptionsError) throw new UsageError(error.message);
    io.stderr(`Error: ${errorMessage(error)}\n`);
    return 1;
  }
  return emit(output, values.output, io);
}

/** Run the CLI. Returns the exit code. */
export function main(argv: string[], io: CliIo): number {
  try {
    const [command, ...rest] = argv;
    if (command === undefined || command === '--help' || command === '-h') {
      if (command === undefined) {
        io.stderr(USAGE);
        return 2;
      }
      io.stdout(USAGE);
      return 0;
    }
    if (command !== 'profile') {
      throw new UsageError(`unknown command "${command}"`);
    }
    return runProfile(rest, io);
  } catch (error) {
    if (error instanceof UsageError) {
      io.stderr(`Error: ${error.message}\n\n${USAGE}`);
      return 2;
    }
    io.stderr(`Error: ${errorMessage(error)}\n`);
    return 1;
  }
}

/**
 * Run the CLI, including the commands that need a browser (`fetch`, `profile --url`).
 * Returns the exit code; every other command is `main`.
 */
export async function runCli(argv: string[], io: CliIo, deps: CliDeps = {}): Promise<number> {
  const [command, ...rest] = argv;
  const isUrlProfile =
    command === 'profile' && rest.some((arg) => arg === '--url' || arg.startsWith('--url='));
  if (command !== 'fetch' && !isUrlProfile) return main(argv, io);
  try {
    return command === 'fetch'
      ? await runFetch(rest, io, deps)
      : await runProfileUrl(rest, io, deps);
  } catch (error) {
    if (error instanceof UsageError) {
      io.stderr(`Error: ${error.message}\n\n${USAGE}`);
      return 2;
    }
    if (error instanceof WatabouUrlError) {
      io.stderr(`Error: ${error.message}\n`);
      return 2;
    }
    if (error instanceof WatabouFetchError) {
      io.stderr(`Error: ${error.message}\n`);
      return 1;
    }
    io.stderr(`Error: ${errorMessage(error)}\n`);
    return 1;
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
