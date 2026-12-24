// Loads dist/fantasy_lore.zip in Pyodide (Node) and checks the bridge prints what the real
// command line prints. Run `npm run build` first. PYTHON picks the interpreter (default python3/python).
import { spawnSync } from 'node:child_process';
import { mkdtempSync, readdirSync, readFileSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join, relative, sep } from 'node:path';
import { fileURLToPath } from 'node:url';
import { loadPyodide } from 'pyodide';

const here = dirname(fileURLToPath(import.meta.url));
const web = join(here, '..');
const root = join(web, '..');
const DIR = '/home/pyodide/lib';

// the version in src/config.ts must be the one this test runs
const config = readFileSync(join(web, 'src', 'config.ts'), 'utf-8');
const version = /PYODIDE_VERSION = '([^']+)'/.exec(config)?.[1];
const installed = JSON.parse(
  readFileSync(join(web, 'node_modules', 'pyodide', 'package.json'), 'utf-8')
).version;
if (version !== installed) {
  throw new Error(`src/config.ts says Pyodide ${version} but node_modules has ${installed}`);
}

const python =
  process.env.PYTHON ?? (spawnSync('python3', ['--version']).status === 0 ? 'python3' : 'python');
const profile = readFileSync(join(root, 'data', 'city_profiles', 'underhill.json'), 'utf-8');

function cli(format, lang, players, coherent = false, input = profile, content = undefined) {
  const args = [
    '-m',
    'fantasy_lore',
    'generate',
    '--profile',
    '-',
    '--format',
    format,
    '--lang',
    lang,
  ];
  if (players) args.push('--players');
  if (coherent) args.push('--coherent');
  if (content !== undefined) args.push('--content', String(content));
  const run = spawnSync(python, args, {
    cwd: join(root, 'python'),
    input,
    encoding: 'utf-8',
    env: { ...process.env, PYTHONIOENCODING: 'utf-8', PYTHONUTF8: '1' },
    maxBuffer: 64 * 1024 * 1024,
  });
  if (run.status !== 0) {
    const failure = new Error(`the command line failed (${run.status}): ${run.stderr}`);
    failure.stderr = run.stderr;
    throw failure;
  }
  // Windows consoles turn \n into \r\n in a pipe; the bytes the command writes to a file are \n
  return run.stdout.replace(/\r\n/g, '\n');
}

const pyodide = await loadPyodide();
// a plain Uint8Array: Pyodide does not know Node's Buffer subclass
const zip = new Uint8Array(readFileSync(join(web, 'dist', 'fantasy_lore.zip')));
pyodide.unpackArchive(zip, 'zip', { extractDir: DIR });
pyodide.runPython(`import sys\nsys.path.insert(0, ${JSON.stringify(DIR)})`);
const bridge = pyodide.pyimport('fantasy_lore.web');

// the same profile with the watabou URL it came from (the optional `source`)
const withSource = JSON.stringify({
  ...JSON.parse(profile),
  source: {
    url: 'https://watabou.github.io/city-generator/?name=Underhill&population=5000&size=26&seed=7',
    generator: 'mfcg',
    version: '0.11.5',
  },
});

let failures = 0;
for (const [format, lang, players, coherent = false] of [
  ['html', 'en', false],
  ['html', 'es', true],
  ['markdown', 'es', false],
  ['markdown', 'en', true],
  ['json', 'en', false],
  ['json', 'en', false, true],
  ['html', 'es', false, true],
]) {
  const got = bridge.render(profile, format, lang, players, coherent);
  const want = cli(format, lang, players, coherent);
  const same = got === want && (format !== 'json' || got.includes('"coherent": true') === coherent);
  console.log(
    `${same ? 'ok  ' : 'FAIL'} ${format} ${lang}${players ? ' players' : ''}${coherent ? ' coherent' : ''} (${got.length} chars)`
  );
  if (!same) failures++;
}

for (const [format, lang] of [
  ['html', 'en'],
  ['markdown', 'es'],
  ['json', 'en'],
]) {
  const got = bridge.render(withSource, format, lang, false, false);
  const want = cli(format, lang, false, false, withSource);
  const same = got === want && got.includes('watabou.github.io/city-generator/');
  console.log(`${same ? 'ok  ' : 'FAIL'} ${format} ${lang} with source (${got.length} chars)`);
  if (!same) failures++;
}

// the content version: the bridge gives what `--content N` gives (version 1, one in the middle, the latest)
const listed = JSON.parse(bridge.content_versions());
const latest = listed.latest;
const listOk =
  latest >= 16 &&
  listed.versions.length === latest &&
  listed.versions.every((v, i) => v.version === i + 1 && v.en && v.es);
console.log(`${listOk ? 'ok  ' : 'FAIL'} the versions listed are 1 to ${latest}, with labels`);
if (!listOk) failures++;
for (const content of [1, Math.ceil(latest / 2), latest]) {
  for (const [format, lang, players] of [
    ['html', 'en', false],
    ['markdown', 'es', true],
    ['json', 'en', false],
  ]) {
    const got = bridge.render(profile, format, lang, players, false, content);
    const want = cli(format, lang, players, false, profile, content);
    const same = got === want && (format !== 'json' || got.includes(`"content": ${content}`));
    console.log(
      `${same ? 'ok  ' : 'FAIL'} content ${content} ${format} ${lang}${players ? ' players' : ''}`
    );
    if (!same) failures++;
  }
}
// no content is the latest
{
  const same = bridge.render(profile, 'json', 'en', false, false) === cli('json', 'en', false);
  console.log(`${same ? 'ok  ' : 'FAIL'} no content is the latest (${latest})`);
  if (!same) failures++;
}
// a version that does not exist: the command line's message
for (const bad of [0, latest + 1]) {
  let refused = '';
  try {
    bridge.render(profile, 'json', 'en', false, false, bad);
  } catch (error) {
    refused = String(error.message).trim().split('\n').pop();
  }
  let want = '';
  try {
    cli('json', 'en', false, false, profile, bad);
  } catch (error) {
    want = error.stderr.trim().split('\n').pop().split('error: ').pop();
  }
  const ok = refused.endsWith(want) && /does not exist: choose a number from 1 to/.test(want);
  console.log(`${ok ? 'ok  ' : 'FAIL'} content ${bad} is refused like the command line`);
  if (!ok) failures++;
}

// an Azgaar world: the page of one burg is the file `fantasy-lore world` writes for it
// (the profiles are the ones `fantasy-city world --profiles` wrote for the small fixture world)
const WORLD_DIR = join(root, 'python', 'tests', 'data', 'whole');
const worldFiles = readdirSync(WORLD_DIR)
  .filter((name) => name.endsWith('.json'))
  .sort()
  .map((name) => ({
    name,
    profile: JSON.parse(readFileSync(join(WORLD_DIR, name), 'utf-8')),
  }));
const loaded = bridge.load_world(JSON.stringify(worldFiles));
console.log(`${loaded === 8 ? 'ok  ' : 'FAIL'} the world has ${loaded} burgs loaded`);
if (loaded !== 8) failures++;

/** The files `fantasy-lore world` writes, by burg id. */
function cliWorld(format, lang, { players = false, coherent = false, content, state } = {}) {
  const out = mkdtempSync(join(tmpdir(), 'fantasy-world-'));
  try {
    const args = ['-m', 'fantasy_lore', 'world', WORLD_DIR, '--output', join(out, 'run')];
    args.push('--format', format, '--lang', lang);
    if (players) args.push('--players');
    if (coherent) args.push('--coherent');
    if (content !== undefined) args.push('--content', String(content));
    if (state !== undefined) args.push('--state', state);
    const run = spawnSync(python, args, {
      cwd: join(root, 'python'),
      encoding: 'utf-8',
      env: { ...process.env, PYTHONIOENCODING: 'utf-8', PYTHONUTF8: '1' },
      maxBuffer: 64 * 1024 * 1024,
    });
    if (run.status !== 0)
      throw new Error(`fantasy-lore world failed (${run.status}): ${run.stderr}`);
    const pages = {};
    for (const name of readdirSync(join(out, 'run'))) {
      const id = /^(\d+)-/.exec(name)?.[1];
      if (id !== undefined) pages[Number(id)] = readFileSync(join(out, 'run', name), 'utf-8');
    }
    return pages;
  } finally {
    rmSync(out, { recursive: true, force: true });
  }
}

// a city (3, Millminster) and a village (20, Hamon's Tor), two formats, both languages
for (const [format, lang, options] of [
  ['html', 'en', {}],
  ['html', 'es', { players: true }],
  ['markdown', 'es', {}],
  ['markdown', 'en', { coherent: true }],
  ['json', 'en', {}],
  ['json', 'es', { content: 1 }],
  ['html', 'en', { state: 'Launland' }],
]) {
  const pages = cliWorld(format, lang, options);
  for (const id of [3, 20]) {
    const got = bridge.render_world(
      id,
      format,
      lang,
      options.players ?? false,
      options.coherent ?? false,
      options.content,
      options.state
    );
    const same = got === pages[id] && got.length > 500;
    const label = Object.entries(options)
      .map(([key, value]) => (value === true ? key : `${key} ${value}`))
      .join(' ');
    console.log(
      `${same ? 'ok  ' : 'FAIL'} world burg ${id} ${format} ${lang} ${label} (${got.length} chars)`
    );
    if (!same) failures++;
  }
}
// the city has ties and nearby burgs, as the whole run gives
{
  const got = bridge.render_world(3, 'json', 'en');
  const ok =
    JSON.parse(got).ties?.length > 0 &&
    bridge.render_world(3, 'html', 'en').includes('class="nearby"');
  console.log(`${ok ? 'ok  ' : 'FAIL'} a burg of a world has ties and nearby burgs`);
  if (!ok) failures++;
}
// a burg that is not in the world, and a state that has none: the command's messages
for (const [id, state, pattern] of [
  [999, undefined, /no burg 999 in the world/],
  [3, 'Nowhere', /no burg of a state named 'Nowhere'/],
]) {
  let message = '';
  try {
    bridge.render_world(id, 'html', 'en', false, false, undefined, state);
  } catch (error) {
    message = String(error.message);
  }
  const ok = pattern.test(message);
  console.log(`${ok ? 'ok  ' : 'FAIL'} world refusal: ${message.trim().split('\n').pop()}`);
  if (!ok) failures++;
}
// a profile that is not valid is not loaded
try {
  bridge.load_world(JSON.stringify([{ name: '1-x.json', profile: {} }]));
  console.log('FAIL an invalid world profile was accepted');
  failures++;
} catch (error) {
  const ok = /1-x.json: profileVersion: missing/.test(String(error.message));
  console.log(`${ok ? 'ok  ' : 'FAIL'} an invalid world profile is refused`);
  if (!ok) failures++;
}

// the Obsidian and Foundry downloads: the files the command writes into a folder, by path
function cliTree(format, lang, players) {
  const out = mkdtempSync(join(tmpdir(), 'fantasy-tree-'));
  try {
    const args = ['-m', 'fantasy_lore', 'generate', '--profile', '-', '--format', format];
    args.push('--lang', lang, '--output', join(out, 'tree'));
    if (players) args.push('--players');
    const run = spawnSync(python, args, {
      cwd: join(root, 'python'),
      input: profile,
      encoding: 'utf-8',
      env: { ...process.env, PYTHONIOENCODING: 'utf-8', PYTHONUTF8: '1' },
      maxBuffer: 64 * 1024 * 1024,
    });
    if (run.status !== 0) throw new Error(`the command line failed (${run.status}): ${run.stderr}`);
    const files = {};
    const walk = (dir) => {
      for (const entry of readdirSync(dir, { withFileTypes: true })) {
        const path = join(dir, entry.name);
        if (entry.isDirectory()) walk(path);
        else
          files[relative(join(out, 'tree'), path).split(sep).join('/')] = readFileSync(
            path,
            'utf-8'
          );
      }
    };
    walk(join(out, 'tree'));
    return files;
  } finally {
    rmSync(out, { recursive: true, force: true });
  }
}
for (const [format, lang, players] of [
  ['obsidian', 'es', false],
  ['obsidian', 'both', true],
  ['foundry', 'en', false],
  ['foundry', 'both', false],
]) {
  const got = JSON.parse(bridge.export_files(profile, format, lang, players, false));
  const want = cliTree(format, lang, players);
  const names = Object.keys(want).sort();
  const same =
    JSON.stringify(Object.keys(got).sort()) === JSON.stringify(names) &&
    names.every((name) => got[name] === want[name]) &&
    names.length > 3;
  console.log(
    `${same ? 'ok  ' : 'FAIL'} ${format} ${lang}${players ? ' players' : ''} export: ${names.length} files, bytes equal`
  );
  if (!same) failures++;
}
// the world: one burg as a settlement export
for (const format of ['obsidian', 'foundry']) {
  const got = JSON.parse(bridge.export_world_files(3, format, 'en', false, false));
  const ok = Object.keys(got).length > 3 && Object.values(got).every((text) => text.length > 0);
  console.log(
    `${ok ? 'ok  ' : 'FAIL'} world burg 3 ${format} export (${Object.keys(got).length} files)`
  );
  if (!ok) failures++;
}

// an invalid profile gives the command line's message
try {
  bridge.render('{}', 'html', 'en', false);
  console.log('FAIL invalid profile was accepted');
  failures++;
} catch (error) {
  const ok = /invalid city profile/.test(String(error.message));
  console.log(`${ok ? 'ok  ' : 'FAIL'} invalid profile is refused`);
  if (!ok) failures++;
}

if (failures > 0) {
  console.error(`${failures} check(s) failed`);
  process.exit(1);
}
console.log(`Pyodide ${installed}: the bridge matches the command line`);
