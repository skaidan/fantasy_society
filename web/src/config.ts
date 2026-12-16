/** The one place that names the Pyodide release. Keep `package.json` (the Node smoke test) in step. */
export const PYODIDE_VERSION = '314.0.8';

export const PYODIDE_BASE_URL = `https://cdn.jsdelivr.net/pyodide/v${PYODIDE_VERSION}/full/`;

/** The zip of the `fantasy_lore` package, next to the page. */
export const PACKAGE_ZIP = 'fantasy_lore.zip';

/** Where the zip is unpacked inside Pyodide (added to `sys.path`). */
export const PACKAGE_DIR = '/home/pyodide/lib';

export const SAMPLES = [
  { id: 'underhill', label: 'Underhill', population: 5000 },
  { id: 'moonlight', label: 'Moonlight', population: 2000 },
  { id: 'greenway_wharf', label: 'Greenway Wharf', population: 1800 },
] as const;

export const DEFAULT_SEED = 12345;
export const DEFAULT_POPULATION = 2000;
