import fs from 'fs';
import os from 'os';
import path from 'path';
import {
  checkExport,
  fetchWatabouMap,
  isWatabouRequest,
  playwrightLauncher,
  WatabouFetchError,
  type BrowserLauncher,
  type PlaywrightBrowser,
  type PlaywrightContext,
  type PlaywrightModule,
  type PlaywrightRoute,
} from '../../src/watabou/fetch';
import { WatabouUrlError } from '../../src/watabou/url';

const SAMPLE = fs.readFileSync(
  path.join(__dirname, '..', '..', '..', 'data', 'samples', 'moonlight.json'),
  'utf-8'
);
const URL_OK = 'https://watabou.github.io/city-generator/?seed=7&name=Moon&population=2000';

/** A browser that never touches the network. */
function fakeLauncher(download: (url: string) => Promise<string> | string) {
  const log = { launched: 0, closed: 0, urls: [] as string[] };
  const launcher: BrowserLauncher = {
    async launch() {
      log.launched++;
      return {
        async download(url) {
          log.urls.push(url);
          return download(url);
        },
        async close() {
          log.closed++;
        },
      };
    },
  };
  return { launcher, log };
}

describe('isWatabouRequest', () => {
  it('lets only watabou.github.io through', () => {
    expect(isWatabouRequest('https://watabou.github.io/city-generator/mfcg.js')).toBe(true);
    expect(isWatabouRequest('https://www.google-analytics.com/collect')).toBe(false);
    expect(isWatabouRequest('http://watabou.github.io/city-generator/')).toBe(false);
    expect(isWatabouRequest('https://watabou.github.io.evil.com/')).toBe(false);
    expect(isWatabouRequest('https://watabou.github.io:8443/')).toBe(false);
    expect(isWatabouRequest('not a url')).toBe(false);
  });
});

describe('checkExport', () => {
  it('returns the generator version of a watabou export', () => {
    expect(checkExport(SAMPLE)).toBe('0.11.5');
  });

  it.each([
    ['not JSON', '<html>the app</html>'],
    ['JSON without features', '{"a":1}'],
    ['another generator', '{"features":[{"id":"values","generator":"other"}]}'],
    ['no values feature', '{"features":[]}'],
  ])('refuses %s', (_label, text) => {
    expect(() => checkExport(text)).toThrow(WatabouFetchError);
  });

  it('says unknown when the version is missing', () => {
    expect(checkExport('{"features":[{"id":"values","generator":"mfcg"}]}')).toBe('unknown');
  });
});

describe('fetchWatabouMap', () => {
  it('opens the export URL, returns the JSON and the source, and closes the browser', async () => {
    const { launcher, log } = fakeLauncher(() => SAMPLE);
    const fetched = await fetchWatabouMap(URL_OK, { launcher });
    expect(fetched.json).toBe(SAMPLE);
    expect(fetched.source).toEqual({ url: URL_OK, generator: 'mfcg', version: '0.11.5' });
    expect(log.urls).toEqual([`${URL_OK}&export=json`]);
    expect(log.launched).toBe(1);
    expect(log.closed).toBe(1);
  });

  it('never starts a browser for a URL that is not watabou', async () => {
    const { launcher, log } = fakeLauncher(() => SAMPLE);
    await expect(
      fetchWatabouMap('https://evil.example/city-generator/', { launcher })
    ).rejects.toThrow(WatabouUrlError);
    expect(log.launched).toBe(0);
  });

  it('closes the browser when the download fails or is not a map', async () => {
    const failing = fakeLauncher(() => {
      throw new WatabouFetchError('no download');
    });
    await expect(fetchWatabouMap(URL_OK, { launcher: failing.launcher })).rejects.toThrow(
      'no download'
    );
    expect(failing.log.closed).toBe(1);
    const html = fakeLauncher(() => '<html></html>');
    await expect(fetchWatabouMap(URL_OK, { launcher: html.launcher })).rejects.toThrow(
      'did not download a JSON file'
    );
    expect(html.log.closed).toBe(1);
  });

  it('passes the timeout on', async () => {
    let seen = 0;
    const launcher: BrowserLauncher = {
      async launch() {
        return {
          async download(_url, timeoutMs) {
            seen = timeoutMs;
            return SAMPLE;
          },
          async close() {},
        };
      },
    };
    await fetchWatabouMap(URL_OK, { launcher, timeoutMs: 5000 });
    expect(seen).toBe(5000);
  });
});

/** A fake playwright-core that records what the launcher does. */
function fakePlaywright(options: {
  failChannels?: string[];
  failAll?: boolean;
  download?: string | null;
}) {
  const events: string[] = [];
  const routed: Array<{ url: string; allowed: boolean }> = [];
  const module: PlaywrightModule = {
    chromium: {
      async launch(opts) {
        const label = opts.channel ?? opts.executablePath ?? '?';
        events.push(`launch ${label}`);
        if (options.failAll || (opts.channel && options.failChannels?.includes(opts.channel))) {
          throw new Error('no such browser');
        }
        const browser: PlaywrightBrowser = {
          async newContext(contextOptions) {
            events.push(`context acceptDownloads=${contextOptions.acceptDownloads}`);
            let handler: ((route: PlaywrightRoute) => Promise<void> | void) | undefined;
            const context: PlaywrightContext = {
              async route(_pattern, h) {
                handler = h;
              },
              async newPage() {
                return {
                  async goto(url) {
                    events.push(`goto ${url}`);
                    // the page asks for its app, an analytics script and a font
                    for (const asked of [
                      'https://watabou.github.io/city-generator/mfcg.js',
                      'https://www.google-analytics.com/analytics.js',
                      'https://fonts.googleapis.com/css',
                    ]) {
                      let allowed = false;
                      await handler?.({
                        request: () => ({ url: () => asked }),
                        continue: async () => {
                          allowed = true;
                        },
                        abort: async () => {},
                      });
                      routed.push({ url: asked, allowed });
                    }
                    throw new Error('net::ERR_ABORTED'); // a download aborts the navigation
                  },
                  async waitForEvent() {
                    if (options.download === null) throw new Error('Timeout');
                    return {
                      async saveAs(file: string) {
                        fs.writeFileSync(file, options.download ?? SAMPLE);
                      },
                    };
                  },
                };
              },
              async close() {
                events.push('context closed');
              },
            };
            return context;
          },
          async close() {
            events.push('browser closed');
          },
        };
        return browser;
      },
    },
  };
  return { module, events, routed };
}

describe('playwrightLauncher', () => {
  it('downloads the file, blocks every request outside watabou and cleans up', async () => {
    const before = fs.readdirSync(os.tmpdir()).filter((n) => n.startsWith('fantasy-city-'));
    const fake = fakePlaywright({});
    const launcher = playwrightLauncher({ load: async () => fake.module, env: {} });
    const fetched = await fetchWatabouMap(URL_OK, { launcher, timeoutMs: 1000 });
    expect(fetched.json).toBe(SAMPLE);
    expect(fake.routed).toEqual([
      { url: 'https://watabou.github.io/city-generator/mfcg.js', allowed: true },
      { url: 'https://www.google-analytics.com/analytics.js', allowed: false },
      { url: 'https://fonts.googleapis.com/css', allowed: false },
    ]);
    expect(fake.events).toEqual([
      'launch msedge',
      'context acceptDownloads=true',
      `goto ${URL_OK}&export=json`,
      'context closed',
      'browser closed',
    ]);
    const after = fs.readdirSync(os.tmpdir()).filter((n) => n.startsWith('fantasy-city-'));
    expect(after).toEqual(before);
  });

  it('tries Edge, then Chrome', async () => {
    const fake = fakePlaywright({ failChannels: ['msedge'] });
    const launcher = playwrightLauncher({ load: async () => fake.module, env: {} });
    await fetchWatabouMap(URL_OK, { launcher, timeoutMs: 1000 });
    expect(fake.events.slice(0, 2)).toEqual(['launch msedge', 'launch chrome']);
  });

  it('uses FANTASY_CITY_BROWSER alone when it is set', async () => {
    const fake = fakePlaywright({});
    const launcher = playwrightLauncher({
      load: async () => fake.module,
      env: { FANTASY_CITY_BROWSER: '/opt/chromium/chrome' },
    });
    await fetchWatabouMap(URL_OK, { launcher, timeoutMs: 1000 });
    expect(fake.events[0]).toBe('launch /opt/chromium/chrome');
  });

  it('says what to install when there is no browser', async () => {
    const fake = fakePlaywright({ failAll: true });
    const launcher = playwrightLauncher({ load: async () => fake.module, env: {} });
    await expect(fetchWatabouMap(URL_OK, { launcher })).rejects.toThrow(
      /Install Microsoft Edge or Google Chrome, or set FANTASY_CITY_BROWSER/
    );
    const custom = playwrightLauncher({
      load: async () => fake.module,
      env: { FANTASY_CITY_BROWSER: 'C:/nope/chrome.exe' },
    });
    await expect(fetchWatabouMap(URL_OK, { launcher: custom })).rejects.toThrow(
      /FANTASY_CITY_BROWSER=C:\/nope\/chrome.exe/
    );
  });

  it('says so when playwright-core is missing', async () => {
    const launcher = playwrightLauncher({
      load: async () => {
        throw new WatabouFetchError('playwright-core is not installed');
      },
    });
    await expect(fetchWatabouMap(URL_OK, { launcher })).rejects.toThrow(/playwright-core/);
  });

  it('reports a download that never comes, and still closes everything', async () => {
    const fake = fakePlaywright({ download: null });
    const launcher = playwrightLauncher({ load: async () => fake.module, env: {} });
    await expect(fetchWatabouMap(URL_OK, { launcher, timeoutMs: 2000 })).rejects.toThrow(
      'did not download its export within 2 s'
    );
    expect(fake.events.slice(-2)).toEqual(['context closed', 'browser closed']);
  });

  it('refuses a download that is not a watabou export', async () => {
    const fake = fakePlaywright({ download: '{"features":[]}' });
    const launcher = playwrightLauncher({ load: async () => fake.module, env: {} });
    await expect(fetchWatabouMap(URL_OK, { launcher })).rejects.toThrow(
      'not a watabou city export'
    );
    expect(fake.events.at(-1)).toBe('browser closed');
  });
});

// A real browser and the network: only on request (never in CI).
const live = process.env.FANTASY_CITY_LIVE === '1' ? describe : describe.skip;
live('live: the real watabou page', () => {
  const EXAMPLE =
    'https://watabou.github.io/city-generator/?size=26&seed=9596342540477&name=T%C3%A2rg%C8%99oru%20Varului&population=6283&citadel=0&urban_castle=0&plaza=0&temple=0&walls=0&shantytown=0&coast=0&river=0&greens=0&gates=-1';

  it('downloads the same export twice', async () => {
    const first = await fetchWatabouMap(EXAMPLE);
    const second = await fetchWatabouMap(EXAMPLE);
    expect(first.source.generator).toBe('mfcg');
    expect(first.json).toBe(second.json);
    expect(first.json.length).toBeGreaterThan(1000);
  }, 180_000);
});
