import { readFileSync } from 'fs';
import { join } from 'path';

// the userscript exports its pure parts when it is loaded as a module (a browser has no `module`)
const script = join(__dirname, '..', 'userscript', 'fantasy-society-bridge.user.js');
// eslint-disable-next-line @typescript-eslint/no-require-imports
const { allowedOriginOf, PREFIX } = require(script) as {
  allowedOriginOf(name: unknown): string | null;
  PREFIX: string;
};
const name = (origin: string): string => `${PREFIX}${origin}`;

describe('userscript window name', () => {
  it('takes the allowed origins', () => {
    expect(allowedOriginOf(name('https://skaidan.github.io'))).toBe('https://skaidan.github.io');
    expect(allowedOriginOf(name('http://localhost:8000'))).toBe('http://localhost:8000');
    expect(allowedOriginOf(name('http://127.0.0.1:5173'))).toBe('http://127.0.0.1:5173');
  });

  it('refuses everything else', () => {
    for (const origin of [
      'https://evil.example',
      'https://skaidan.github.io.evil.example',
      'https://skaidan.github.io/',
      'https://skaidan.github.io/path',
      'http://skaidan.github.io',
      'http://localhost',
      'http://localhost:80/x',
      'http://localhost:8000@evil.example',
      'https://localhost:8000',
      'http://127.0.0.1',
      'http://localhost.evil.example:8000',
      '',
    ]) {
      expect(allowedOriginOf(name(origin))).toBeNull();
    }
    for (const other of ['', 'watabou', 'other|http://localhost:8000', undefined, 5]) {
      expect(allowedOriginOf(other)).toBeNull();
    }
  });

  it('keeps the same prefix as the page and the same header rules', () => {
    // eslint-disable-next-line @typescript-eslint/no-require-imports
    expect(name('x')).toBe(require('../src/bridge').bridgeWindowName('x'));
    const text = readFileSync(script, 'utf-8');
    expect(text).toContain('// @match        https://watabou.github.io/city-generator/*');
    expect(text).toContain('// @run-at       document-start');
    expect(text).toContain('// @grant        none');
    expect(text).not.toMatch(/@require|XMLHttpRequest|fetch\(|postMessage\([^)]*'\*'/);
  });
});
