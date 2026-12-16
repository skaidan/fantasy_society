/**
 * Get a watabou map from its URL (command line side; not needed by library users).
 *
 * watabou's page is an app. With `export=json` it downloads its JSON export by itself, so a
 * browser has to open the page. This module drives an installed Edge or Chrome with
 * `playwright-core` (an optional dependency: no browser is bundled) and returns the JSON.
 *
 * Only `https://watabou.github.io` is ever loaded: every other request the page makes is
 * blocked. The browser part sits behind `BrowserLauncher`, so the flow is tested with a fake.
 */

import fs from 'fs';
import os from 'os';
import path from 'path';
import type { ProfileSource } from '../services/CityProfile';
import { exportUrl, parseWatabouUrl, WATABOU_ORIGIN, type ParsedWatabouUrl } from './url';

export const DEFAULT_TIMEOUT_MS = 60_000;

/** The map could not be fetched; the message says what to do. */
export class WatabouFetchError extends Error {
  constructor(message: string) {
    super(message);
    this.name = 'WatabouFetchError';
  }
}

/** An open browser that can download one file from a URL. */
export interface BrowserSession {
  /** Open `url` and return the text of the file the page downloads. */
  download(url: string, timeoutMs: number): Promise<string>;
  /** Close everything; always called. */
  close(): Promise<void>;
}

export interface BrowserLauncher {
  /** Start a headless browser (throws `WatabouFetchError` when there is none). */
  launch(): Promise<BrowserSession>;
}

export interface FetchedMap {
  /** The text of watabou's JSON export. */
  json: string;
  parsed: ParsedWatabouUrl;
  /** What a profile built from this map records about where it came from. */
  source: ProfileSource;
}

export interface FetchOptions {
  launcher?: BrowserLauncher;
  timeoutMs?: number;
}

/** Whether a request may go out: only `https://watabou.github.io`. */
export function isWatabouRequest(url: string): boolean {
  try {
    return new URL(url).origin === WATABOU_ORIGIN;
  } catch {
    return false;
  }
}

/** Check the downloaded text is a watabou export; return its generator version. */
export function checkExport(text: string): string {
  let data: unknown;
  try {
    data = JSON.parse(text);
  } catch {
    throw new WatabouFetchError('the page did not download a JSON file');
  }
  const features =
    typeof data === 'object' &&
    data !== null &&
    Array.isArray((data as { features?: unknown }).features)
      ? ((data as { features: unknown[] }).features as Array<Record<string, unknown>>)
      : [];
  const values = features.find((f) => typeof f === 'object' && f !== null && f.id === 'values');
  if (values === undefined || values.generator !== 'mfcg') {
    throw new WatabouFetchError(
      'the downloaded file is not a watabou city export (generator "mfcg")'
    );
  }
  return typeof values.version === 'string' && values.version !== '' ? values.version : 'unknown';
}

/**
 * Fetch the JSON export of the map at a watabou URL.
 *
 * @throws WatabouUrlError for a URL that is not a watabou city-generator one
 * @throws WatabouFetchError when there is no browser, the download fails or is not a map
 */
export async function fetchWatabouMap(
  urlText: string,
  options: FetchOptions = {}
): Promise<FetchedMap> {
  const parsed = parseWatabouUrl(urlText);
  const launcher = options.launcher ?? playwrightLauncher();
  const session = await launcher.launch();
  try {
    const json = await session.download(exportUrl(parsed), options.timeoutMs ?? DEFAULT_TIMEOUT_MS);
    const version = checkExport(json);
    return { json, parsed, source: { url: parsed.url, generator: 'mfcg', version } };
  } finally {
    await session.close();
  }
}

// -- playwright-core ---------------------------------------------------------------------------

/** The little of playwright-core that is used (the real module is loaded only when needed). */
export interface PlaywrightRequest {
  url(): string;
}
export interface PlaywrightRoute {
  request(): PlaywrightRequest;
  continue(): Promise<void>;
  abort(): Promise<void>;
}
export interface PlaywrightDownload {
  saveAs(file: string): Promise<void>;
}
export interface PlaywrightPage {
  goto(url: string, options?: { timeout?: number; waitUntil?: string }): Promise<unknown>;
  waitForEvent(event: 'download', options?: { timeout?: number }): Promise<PlaywrightDownload>;
}
export interface PlaywrightContext {
  route(pattern: string, handler: (route: PlaywrightRoute) => Promise<void> | void): Promise<void>;
  newPage(): Promise<PlaywrightPage>;
  close(): Promise<void>;
}
export interface PlaywrightBrowser {
  newContext(options: { acceptDownloads: boolean }): Promise<PlaywrightContext>;
  close(): Promise<void>;
}
export interface PlaywrightModule {
  chromium: {
    launch(options: {
      channel?: string;
      executablePath?: string;
      headless: boolean;
    }): Promise<PlaywrightBrowser>;
  };
}

export interface PlaywrightLauncherOptions {
  /** Load playwright-core; the default imports the installed package. */
  load?: () => Promise<PlaywrightModule>;
  env?: Record<string, string | undefined>;
}

const NO_BROWSER =
  'No Chromium browser found. Install Microsoft Edge or Google Chrome, or set ' +
  'FANTASY_CITY_BROWSER to the path of a Chromium-based browser executable.';

async function loadPlaywright(): Promise<PlaywrightModule> {
  try {
    // a variable, so the compiler does not need the optional package
    const name = 'playwright-core';
    return (await import(name)) as PlaywrightModule;
  } catch {
    throw new WatabouFetchError(
      'playwright-core is not installed (it is an optional dependency). ' +
        'Run `npm install playwright-core` next to fantasy-society.'
    );
  }
}

/** The launcher that drives Edge or Chrome (or `FANTASY_CITY_BROWSER`) with playwright-core. */
export function playwrightLauncher(options: PlaywrightLauncherOptions = {}): BrowserLauncher {
  const load = options.load ?? loadPlaywright;
  const env = options.env ?? process.env;
  return {
    async launch(): Promise<BrowserSession> {
      const playwright = await load();
      const custom = env.FANTASY_CITY_BROWSER;
      const attempts = custom
        ? [{ executablePath: custom, headless: true }]
        : [
            { channel: 'msedge', headless: true },
            { channel: 'chrome', headless: true },
          ];
      let browser: PlaywrightBrowser | undefined;
      for (const attempt of attempts) {
        try {
          browser = await playwright.chromium.launch(attempt);
          break;
        } catch {
          // try the next one
        }
      }
      if (browser === undefined) {
        throw new WatabouFetchError(
          custom
            ? `Cannot start the browser FANTASY_CITY_BROWSER=${custom}. ${NO_BROWSER}`
            : NO_BROWSER
        );
      }
      return playwrightSession(browser);
    },
  };
}

function playwrightSession(browser: PlaywrightBrowser): BrowserSession {
  let context: PlaywrightContext | undefined;
  return {
    async download(url: string, timeoutMs: number): Promise<string> {
      // a fresh context: no cookies, no cache, and only watabou's own origin may be reached
      context = await browser.newContext({ acceptDownloads: true });
      await context.route('**/*', async (route) => {
        if (isWatabouRequest(route.request().url())) await route.continue();
        else await route.abort();
      });
      const page = await context.newPage();
      const folder = fs.mkdtempSync(path.join(os.tmpdir(), 'fantasy-city-'));
      try {
        const waiting = page.waitForEvent('download', { timeout: timeoutMs });
        waiting.catch(() => undefined); // reported below, not as an unhandled rejection
        // the navigation ends in a download, which the browser reports as an aborted load
        page.goto(url, { timeout: timeoutMs, waitUntil: 'commit' }).catch(() => undefined);
        let download: PlaywrightDownload;
        try {
          download = await waiting;
        } catch {
          throw new WatabouFetchError(
            `watabou did not download its export within ${Math.round(timeoutMs / 1000)} s ` +
              '(is there a network connection to watabou.github.io? A URL without a size parameter ' +
              'does not export: copy it from the generator, which writes size=N)'
          );
        }
        const file = path.join(folder, 'city.json');
        await download.saveAs(file);
        return fs.readFileSync(file, 'utf-8');
      } finally {
        fs.rmSync(folder, { recursive: true, force: true });
      }
    },
    async close(): Promise<void> {
      try {
        await context?.close();
      } finally {
        await browser.close();
      }
    },
  };
}
