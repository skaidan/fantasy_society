import fs from 'fs';
import os from 'os';
import path from 'path';
import { runCli, USAGE } from '../src/cli';

const DATA = path.join(__dirname, '..', '..', 'data');
const SAMPLE = path.join(DATA, 'samples', 'moonlight.json');
const COMMITTED = fs.readFileSync(path.join(DATA, 'city_profiles', 'moonlight.json'), 'utf-8');

async function run(argv: string[]) {
  let out = '';
  let err = '';
  const code = await runCli(argv, {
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

  it('prints the profile to stdout with a trailing newline', async () => {
    const { code, out, err } = await run(['profile', SAMPLE, ...OPTIONS]);
    expect(code).toBe(0);
    expect(err).toBe('');
    expect(out).toBe(COMMITTED);
    expect(out.endsWith('}\n')).toBe(true);
  });

  it('writes to --output and prints nothing', async () => {
    const file = path.join(dir, 'out.json');
    const { code, out } = await run(['profile', SAMPLE, ...OPTIONS, '--output', file]);
    expect(code).toBe(0);
    expect(out).toBe('');
    expect(fs.readFileSync(file, 'utf-8')).toBe(COMMITTED);
  });

  it('prints help with exit 0', async () => {
    expect(await run(['--help'])).toEqual({ code: 0, out: USAGE, err: '' });
    expect((await run(['profile', '--help'])).code).toBe(0);
  });

  it('fails with exit 1 on a missing file', async () => {
    const { code, out, err } = await run(['profile', path.join(dir, 'nope.json'), ...OPTIONS]);
    expect(code).toBe(1);
    expect(out).toBe('');
    expect(err).toMatch(/^Error: cannot read /);
  });

  it('fails with exit 1 on invalid JSON', async () => {
    const file = path.join(dir, 'bad.json');
    fs.writeFileSync(file, '{ not json');
    const { code, err } = await run(['profile', file, ...OPTIONS]);
    expect(code).toBe(1);
    expect(err).toMatch(/^Error: /);
  });

  it('fails with exit 1 on JSON that is not a city', async () => {
    const file = path.join(dir, 'empty.json');
    fs.writeFileSync(file, '{}');
    expect((await run(['profile', file, ...OPTIONS])).code).toBe(1);
  });

  it('fails with exit 1 when the output cannot be written', async () => {
    const { code, err } = await run(['profile', SAMPLE, ...OPTIONS, '--output', dir]);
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
  ])('usage error (exit 2): %s', async (_label, argv) => {
    const { code, out, err } = await run(argv);
    expect(code).toBe(2);
    expect(out).toBe('');
    expect(err).toMatch(/^Error: |^Usage: /);
  });
});

// -- URLs: `fetch` and `profile --url`, with a fake browser (no network) --------------------------

import type { BrowserLauncher } from '../src/watabou/fetch';

const RAW = fs.readFileSync(SAMPLE, 'utf-8');
const URL_FULL =
  'https://watabou.github.io/city-generator/?size=26&seed=9596342540477&name=Moon%20Light&population=2000';

function fake(download: string | Error): { launcher: BrowserLauncher; urls: string[] } {
  const urls: string[] = [];
  return {
    urls,
    launcher: {
      async launch() {
        return {
          async download(url) {
            urls.push(url);
            if (download instanceof Error) throw download;
            return download;
          },
          async close() {},
        };
      },
    },
  };
}

async function runUrl(argv: string[], launcher: BrowserLauncher) {
  let out = '';
  let err = '';
  const code = await runCli(
    argv,
    { stdout: (t) => (out += t), stderr: (t) => (err += t) },
    { launcher }
  );
  return { code, out, err };
}

describe('fantasy-city fetch', () => {
  it('prints the JSON export of a URL', async () => {
    const { launcher, urls } = fake(RAW);
    const { code, out, err } = await runUrl(['fetch', URL_FULL], launcher);
    expect(code).toBe(0);
    expect(out).toBe(RAW);
    expect(err).toBe('');
    expect(urls).toEqual([`${URL_FULL}&export=json`]);
  });

  it('writes to --output', async () => {
    const file = path.join(os.tmpdir(), `fantasy-city-fetch-${process.pid}.json`);
    const { code, out } = await runUrl(['fetch', URL_FULL, '--output', file], fake(RAW).launcher);
    expect(code).toBe(0);
    expect(out).toBe('');
    expect(fs.readFileSync(file, 'utf-8')).toBe(RAW);
    fs.rmSync(file);
  });

  it('refuses a URL that is not watabou with exit 2, without a browser', async () => {
    const { launcher, urls } = fake(RAW);
    const { code, err } = await runUrl(['fetch', 'https://evil.example/city-generator/'], launcher);
    expect(code).toBe(2);
    expect(err).toMatch(/^Error: only https:\/\/watabou.github.io\/city-generator\/ is accepted/);
    expect(urls).toEqual([]);
  });

  it('exits 1 when the browser fails and 2 on usage errors', async () => {
    const { launcher } = fake(new Error('boom'));
    expect((await runUrl(['fetch', URL_FULL], launcher)).code).toBe(1);
    expect((await runUrl(['fetch'], launcher)).code).toBe(2);
    expect((await runUrl(['fetch', URL_FULL, '--timeout', '0'], launcher)).code).toBe(2);
    expect((await runUrl(['fetch', URL_FULL, '--timeout', 'x'], launcher)).code).toBe(2);
  });
});

describe('fantasy-city profile --url', () => {
  it('builds the profile from the URL, with its defaults and a source', async () => {
    const { code, out, err } = await runUrl(['profile', '--url', URL_FULL], fake(RAW).launcher);
    expect(code).toBe(0);
    expect(err).toBe('');
    const profile = JSON.parse(out);
    expect(profile.name).toBe('Moon Light');
    expect(profile.population).toBe(2000);
    expect(profile.seed).toBe(9596342540477);
    expect(profile.source).toEqual({ url: URL_FULL, generator: 'mfcg', version: '0.11.5' });
    // everything but the name, seed and source is the profile of the file
    const fromFile = JSON.parse(
      (
        await run([
          'profile',
          SAMPLE,
          '--name',
          'Moon Light',
          '--population',
          '2000',
          '--seed',
          '9596342540477',
        ])
      ).out
    );
    delete profile.source;
    expect(profile).toEqual(fromFile);
  });

  it('lets the options beat the URL', async () => {
    const { out } = await runUrl(
      [
        'profile',
        '--url',
        URL_FULL,
        '--name',
        'Moonlight',
        '--population',
        '2000',
        '--seed',
        '12345',
      ],
      fake(RAW).launcher
    );
    const profile = JSON.parse(out);
    expect([profile.name, profile.seed]).toEqual(['Moonlight', 12345]);
  });

  it('maps a seed that is not a safe integer and says so', async () => {
    const url =
      'https://watabou.github.io/city-generator/?size=20&seed=hello&name=A&population=900';
    const { code, out, err } = await runUrl(['profile', '--url', url], fake(RAW).launcher);
    expect(code).toBe(0);
    expect(JSON.parse(out).seed).toBe(0x4f9f2cab);
    expect(err).toMatch(/^Note: the URL's seed "hello" is not a safe integer; using 1335831723/);
  });

  it('asks for what the URL lacks', async () => {
    const { launcher } = fake(RAW);
    const bare = 'https://watabou.github.io/city-generator/?size=20&seed=5';
    const a = await runUrl(['profile', '--url', bare], launcher);
    expect(a.code).toBe(2);
    expect(a.err).toContain('the URL has no name: give --name');
    const b = await runUrl(['profile', '--url', bare, '--name', 'X'], launcher);
    expect(b.err).toContain('the URL has no population: give --population');
    const c = await runUrl(
      ['profile', '--url', bare, '--name', 'X', '--population', '100'],
      launcher
    );
    expect(c.code).toBe(0);
  });

  it('refuses a file together with --url, and a URL that is not watabou', async () => {
    const { launcher } = fake(RAW);
    expect((await runUrl(['profile', SAMPLE, '--url', URL_FULL], launcher)).code).toBe(2);
    expect(
      (await runUrl(['profile', '--url', 'http://watabou.github.io/city-generator/'], launcher))
        .code
    ).toBe(2);
  });

  it('still reads a file without --url, exactly as before', async () => {
    const { code, out } = await runUrl(['profile', SAMPLE, ...OPTIONS], fake(RAW).launcher);
    expect(code).toBe(0);
    expect(out).toBe(COMMITTED);
  });
});
