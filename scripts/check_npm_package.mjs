// Smoke test of the npm package: pack it, install the tarball in a fresh folder and use it.
//
// Usage (from the repository root, after `npm ci` in typescript/): node scripts/check_npm_package.mjs
//
// - `fantasy-city profile` on the Underhill sample gives data/city_profiles/underhill.json byte for byte;
// - require() and import() work, and the types compile (tsc on a small file);
// - the JSON Schema is exported;
// - LICENSE and README.md are in the tarball.
//
// Nothing is published: `npm pack` and `npm install` of a local file only.
import { execFileSync } from 'node:child_process';
import { mkdtempSync, readFileSync, rmSync, writeFileSync, existsSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
const pkgDir = join(root, 'typescript');
const isWindows = process.platform === 'win32';
const npm = isWindows ? 'npm.cmd' : 'npm';
const failures = [];

function run(command, args, options = {}) {
  return execFileSync(command, args, {
    encoding: 'buffer',
    shell: isWindows && command.endsWith('.cmd'),
    maxBuffer: 64 * 1024 * 1024,
    ...options,
  });
}

function check(ok, message) {
  console.log(`${ok ? 'ok  ' : 'FAIL'} ${message}`);
  if (!ok) failures.push(message);
}

const work = mkdtempSync(join(tmpdir(), 'fantasy-society-pack-'));
try {
  // pack (prepare scripts of the package are not run for a plain pack; build first)
  run(npm, ['run', 'build'], { cwd: pkgDir });
  const packed = run(npm, ['pack', '--json', '--pack-destination', work], { cwd: pkgDir }).toString(
    'utf-8'
  );
  const info = JSON.parse(packed)[0];
  const files = info.files.map((f) => f.path);
  check(
    files.includes('LICENSE') && files.includes('README.md'),
    'the tarball has LICENSE and README.md'
  );
  check(files.includes('dist/city-profile.schema.json'), 'the tarball has the profile schema');
  check(
    !files.some((f) => /(^|\/)(tests?|src|node_modules)\//.test(f) || f.endsWith('.test.js')),
    'the tarball has no tests or sources'
  );
  const tarball = join(work, info.filename);

  // a fresh project that installs the tarball
  const project = join(work, 'project');
  run(process.execPath, ['-e', `require('fs').mkdirSync(${JSON.stringify(project)})`]);
  writeFileSync(
    join(project, 'package.json'),
    '{"name":"smoke","version":"1.0.0","private":true}\n'
  );
  run(npm, ['install', '--no-audit', '--no-fund', '--silent', tarball], { cwd: project });

  // the command line against the committed profile
  const cli = join(project, 'node_modules', 'fantasy-society', 'dist', 'cli.js');
  const out = run(process.execPath, [
    cli,
    'profile',
    join(root, 'data', 'samples', 'underhill.json'),
    '--name',
    'Underhill',
    '--population',
    '5000',
    '--seed',
    '12345',
  ]);
  const expected = readFileSync(join(root, 'data', 'city_profiles', 'underhill.json'));
  check(
    out.equals(expected),
    'fantasy-city profile equals data/city_profiles/underhill.json, byte for byte'
  );

  const bin = join(
    project,
    'node_modules',
    '.bin',
    isWindows ? 'fantasy-city.cmd' : 'fantasy-city'
  );
  check(existsSync(bin), 'the fantasy-city command is linked');

  // require, import, schema
  const script = `
    const lib = require('fantasy-society');
    const schema = require('fantasy-society/city-profile.schema.json');
    if (typeof lib.buildCityProfile !== 'function' || typeof lib.City !== 'function') throw new Error('library exports missing');
    if (schema.type !== 'object') throw new Error('schema missing');
    import('fantasy-society').then((m) => { if (typeof m.CityJsonParser !== 'function') throw new Error('import failed'); console.log('exports ok'); });
  `;
  const used = run(process.execPath, ['-e', script], { cwd: project }).toString('utf-8');
  check(used.includes('exports ok'), 'require() and import() work and the schema is exported');

  // the types
  writeFileSync(
    join(project, 'check.ts'),
    `import { City, CityJsonParser, buildCityProfile, serializeCityProfile, type CityProfile } from 'fantasy-society';
const city: City = new City(new CityJsonParser().parse('{}'));
const profile: CityProfile = buildCityProfile(city, { name: 'X', population: 10, seed: 1 });
const text: string = serializeCityProfile(profile);
export { text };
`
  );
  writeFileSync(
    join(project, 'tsconfig.json'),
    JSON.stringify({
      compilerOptions: {
        strict: true,
        noEmit: true,
        module: 'node16',
        moduleResolution: 'node16',
        target: 'es2020',
        skipLibCheck: true,
      },
      include: ['check.ts'],
    })
  );
  const tsc = join(pkgDir, 'node_modules', 'typescript', 'bin', 'tsc');
  try {
    run(process.execPath, [tsc, '-p', project]);
    check(true, 'the types compile (tsc)');
  } catch (error) {
    check(false, `the types do not compile: ${error.stdout?.toString('utf-8')}`);
  }
} catch (error) {
  failures.push(String(error.stack ?? error));
  console.log(
    `FAIL ${error.message}\n${error.stdout?.toString('utf-8') ?? ''}${error.stderr?.toString('utf-8') ?? ''}`
  );
} finally {
  rmSync(work, { recursive: true, force: true });
}

if (failures.length > 0) {
  console.error(`${failures.length} check(s) failed`);
  process.exit(1);
}
console.log('the npm package works from its tarball');
