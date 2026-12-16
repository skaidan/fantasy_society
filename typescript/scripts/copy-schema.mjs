// Copy the city profile JSON Schema next to the build, so the package can export it.
import { copyFileSync, mkdirSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = join(dirname(fileURLToPath(import.meta.url)), '..');
mkdirSync(join(root, 'dist'), { recursive: true });
copyFileSync(
  join(root, '..', 'data', 'city_profiles', 'city-profile.schema.json'),
  join(root, 'dist', 'city-profile.schema.json')
);
