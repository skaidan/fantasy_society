// Build the page into dist/: index.html, style.css, main.js, fantasy_lore.zip and the samples.
import { build } from 'esbuild';
import { zipSync } from 'fflate';
import {
  cpSync,
  existsSync,
  mkdirSync,
  readdirSync,
  readFileSync,
  rmSync,
  writeFileSync,
} from 'node:fs';
import { dirname, join, relative, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, '..');
const dist = join(here, 'dist');
const SAMPLES = ['underhill', 'moonlight', 'greenway_wharf'];

/** Every .py file of the package (sources only: no tests, no data), by path inside the zip. */
function packageFiles(dir, base = dir) {
  const files = {};
  for (const entry of readdirSync(dir, { withFileTypes: true }).sort((a, b) =>
    a.name.localeCompare(b.name)
  )) {
    const path = join(dir, entry.name);
    if (entry.isDirectory()) {
      if (entry.name !== '__pycache__') Object.assign(files, packageFiles(path, base));
    } else if (entry.name.endsWith('.py')) {
      // the zip always has / and the package folder as its root
      files[`fantasy_lore/${relative(base, path).split(sep).join('/')}`] = readFileSync(path);
    }
  }
  return files;
}

rmSync(dist, { recursive: true, force: true });
mkdirSync(join(dist, 'samples'), { recursive: true });

await build({
  entryPoints: [join(here, 'src', 'main.ts')],
  outfile: join(dist, 'main.js'),
  bundle: true,
  format: 'esm',
  target: 'es2020',
  platform: 'browser',
  legalComments: 'none',
});

cpSync(join(here, 'index.html'), join(dist, 'index.html'));
cpSync(join(here, 'style.css'), join(dist, 'style.css'));
for (const name of SAMPLES) {
  cpSync(join(root, 'data', 'samples', `${name}.json`), join(dist, 'samples', `${name}.json`));
}

const files = packageFiles(join(root, 'python', 'fantasy_lore'));
if (!existsSync(join(root, 'python', 'fantasy_lore', 'web.py')))
  throw new Error('web.py is missing');
// a fixed date, so the same sources give the same zip
writeFileSync(
  join(dist, 'fantasy_lore.zip'),
  zipSync(files, { level: 9, mtime: new Date(2020, 0, 1) })
);

console.log(`built ${dist} (${Object.keys(files).length} Python files)`);
