#!/usr/bin/env node
/**
 * `fantasy-city` command line.
 *
 *   fantasy-city profile <export.json> --name N --population N --seed N [--output FILE]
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

export interface CliIo {
  stdout: (text: string) => void;
  stderr: (text: string) => void;
}

export const USAGE = `Usage: fantasy-city profile <export.json> --name NAME --population N --seed N [--output FILE]

Build a city profile (JSON) from a city exported by watabou's generator.

Options:
  --name NAME        City name (required)
  --population N     Requested total population, positive integer (required)
  --seed N           Seed for classification and distribution, integer (required)
  --output FILE      Write the profile to FILE instead of stdout
  -h, --help         Show this help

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

  if (values.output === undefined) {
    io.stdout(output);
    return 0;
  }
  try {
    fs.writeFileSync(values.output, output, 'utf-8');
  } catch (error) {
    io.stderr(`Error: cannot write ${values.output}: ${errorMessage(error)}\n`);
    return 1;
  }
  return 0;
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

if (require.main === module) {
  process.exitCode = main(process.argv.slice(2), {
    stdout: (text) => {
      process.stdout.write(text);
    },
    stderr: (text) => {
      process.stderr.write(text);
    },
  });
}
