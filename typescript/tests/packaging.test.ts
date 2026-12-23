import { existsSync, readFileSync } from 'fs';
import { join } from 'path';

const PACKAGE = join(__dirname, '..');
const ROOT = join(PACKAGE, '..');

describe('packaging', () => {
  it('ships a LICENSE that is the repository one, byte for byte', () => {
    expect(readFileSync(join(PACKAGE, 'LICENSE')).equals(readFileSync(join(ROOT, 'LICENSE')))).toBe(
      true
    );
  });

  it('lists the files and the exports the package needs', () => {
    const pkg = JSON.parse(readFileSync(join(PACKAGE, 'package.json'), 'utf-8'));
    expect(pkg.license).toBe('MIT');
    expect(pkg.files).toEqual(['dist', 'README.md', 'LICENSE']);
    expect(pkg.exports['./city-profile.schema.json']).toBe('./dist/city-profile.schema.json');
    expect(pkg.exports['./city-plans.schema.json']).toBe('./dist/city-plans.schema.json');
    expect(pkg.scripts.prepublishOnly).toContain('npm run build');
    expect(pkg.scripts.prepublishOnly).toContain('npm test');
    expect(existsSync(join(PACKAGE, 'README.md'))).toBe(true);
  });

  it('has a schema to copy into the build', () => {
    const schema = join(ROOT, 'data', 'city_profiles', 'city-profile.schema.json');
    expect(JSON.parse(readFileSync(schema, 'utf-8')).type).toBe('object');
  });
});
