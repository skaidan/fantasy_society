// Copy the city profile and city plans JSON Schemas next to the build, so the package can export it.
import { copyFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
mkdirSync(join(root, 'dist'), { recursive: true });
for (const name of ['city-profile.schema.json', 'city-plans.schema.json']) {
  copyFileSync(join(root, '..', 'data', 'city_profiles', name), join(root, 'dist', name));
}
