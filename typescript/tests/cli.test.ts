import fs from 'fs';
import os from 'os';
import path from 'path';
import { main, USAGE } from '../src/cli';

const DATA = path.join(__dirname, '..', '..', 'data');
const SAMPLE = path.join(DATA, 'samples', 'moonlight.json');
const COMMITTED = fs.readFileSync(path.join(DATA, 'city_profiles', 'moonlight.json'), 'utf-8');

function run(argv: string[]) {
  let out = '';
  let err = '';
  const code = main(argv, {
    stdout: (t) => (out += t),
    stderr: (t) => (err += t),
  });
  return { code, out, err };
}

const OPTIONS = ['--name', 'Moonlight', '--population', '2000', '--seed', '12345'];

describe('fantasy-city profile', () => {
  let dir: string;
  beforeAll(() => {
    dir = fs.mkdtempSync(path.join(os.tmpdir(), 'fantasy-city-'));
  });
  afterAll(() => {
    fs.rmSync(dir, { recursive: true, force: true });
  });

  it('prints the profile to stdout with a trailing newline', () => {
    const { code, out, err } = run(['profile', SAMPLE, ...OPTIONS]);
    expect(code).toBe(0);
    expect(err).toBe('');
    expect(out).toBe(COMMITTED);
    expect(out.endsWith('}\n')).toBe(true);
  });

  it('writes to --output and prints nothing', () => {
    const file = path.join(dir, 'out.json');
    const { code, out } = run(['profile', SAMPLE, ...OPTIONS, '--output', file]);
    expect(code).toBe(0);
    expect(out).toBe('');
    expect(fs.readFileSync(file, 'utf-8')).toBe(COMMITTED);
  });

  it('prints help with exit 0', () => {
    expect(run(['--help'])).toEqual({ code: 0, out: USAGE, err: '' });
    expect(run(['profile', '--help']).code).toBe(0);
  });

  it('fails with exit 1 on a missing file', () => {
    const { code, out, err } = run(['profile', path.join(dir, 'nope.json'), ...OPTIONS]);
    expect(code).toBe(1);
    expect(out).toBe('');
    expect(err).toMatch(/^Error: cannot read /);
  });

  it('fails with exit 1 on invalid JSON', () => {
    const file = path.join(dir, 'bad.json');
    fs.writeFileSync(file, '{ not json');
    const { code, err } = run(['profile', file, ...OPTIONS]);
    expect(code).toBe(1);
    expect(err).toMatch(/^Error: /);
  });

  it('fails with exit 1 on JSON that is not a city', () => {
    const file = path.join(dir, 'empty.json');
    fs.writeFileSync(file, '{}');
    expect(run(['profile', file, ...OPTIONS]).code).toBe(1);
  });

  it('fails with exit 1 when the output cannot be written', () => {
    const { code, err } = run(['profile', SAMPLE, ...OPTIONS, '--output', dir]);
    expect(code).toBe(1);
    expect(err).toMatch(/^Error: cannot write /);
  });

  it.each([
    ['no arguments', []],
    ['unknown command', ['frobnicate']],
    ['no input file', ['profile', ...OPTIONS]],
    ['two input files', ['profile', SAMPLE, SAMPLE, ...OPTIONS]],
    ['unknown option', ['profile', SAMPLE, ...OPTIONS, '--bogus']],
    ['missing --name', ['profile', SAMPLE, '--population', '1', '--seed', '1']],
    ['missing --population', ['profile', SAMPLE, '--name', 'X', '--seed', '1']],
    ['missing --seed', ['profile', SAMPLE, '--name', 'X', '--population', '1']],
    [
      'non-numeric population',
      ['profile', SAMPLE, '--name', 'X', '--population', 'abc', '--seed', '1'],
    ],
    [
      'decimal population',
      ['profile', SAMPLE, '--name', 'X', '--population', '1.5', '--seed', '1'],
    ],
    ['zero population', ['profile', SAMPLE, '--name', 'X', '--population', '0', '--seed', '1']],
    [
      'negative population',
      ['profile', SAMPLE, '--name', 'X', '--population', '-3', '--seed', '1'],
    ],
    ['non-numeric seed', ['profile', SAMPLE, '--name', 'X', '--population', '5', '--seed', 'x']],
    ['empty name', ['profile', SAMPLE, '--name', '', '--population', '5', '--seed', '1']],
  ])('usage error (exit 2): %s', (_label, argv) => {
    const { code, out, err } = run(argv);
    expect(code).toBe(2);
    expect(out).toBe('');
    expect(err).toMatch(/^Error: |^Usage: /);
  });
});
