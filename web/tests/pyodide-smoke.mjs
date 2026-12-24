// Loads dist/fantasy_lore.zip in Pyodide (Node) and checks the bridge prints what the real
// command line prints. Run `npm run build` first. PYTHON picks the interpreter (default python3/python).
import { spawnSync } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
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
