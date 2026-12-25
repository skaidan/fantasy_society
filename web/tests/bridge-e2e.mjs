/* global document, window */
// End-to-end check of the watabou bridge in a headless Edge or Chrome (not run by `npm test`).
// It loads watabou's city generator 3 times (one at a time): the bridge, a tab without our window
// name, and a tab whose name asks for an origin that is not allowed. Be gentle: do not loop it.
//
//   npm run build && node tests/bridge-e2e.mjs
//
// Needs playwright-core (`npm i --no-save playwright-core`), found like any package or at
// $PLAYWRIGHT_CORE (a path to its folder), and FANTASY_CITY_BROWSER for a browser that is not Edge/Chrome.
import { spawn } from 'node:child_process';
import { readFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { pathToFileURL, fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const web = join(here, '..');
const PORT = Number(process.env.PORT ?? 8123);
const PAGE = `http://127.0.0.1:${PORT}/`;
const CITY = 'https://watabou.github.io/city-generator/?size=15&seed=1234567';
const EXPORT = `${CITY}&export=json`;
const pause = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function loadPlaywright() {
  if (process.env.PLAYWRIGHT_CORE) {
    const folder = process.env.PLAYWRIGHT_CORE;
    return import(pathToFileURL(join(folder, 'index.mjs')).href);
  }
  return import('playwright-core');
}

const { chromium } = await loadPlaywright();
const server = spawn(process.execPath, [join(web, 'serve.mjs'), String(PORT)], { stdio: 'ignore' });
const failures = [];
const check = (ok, what) => {
  console.log(`${ok ? 'ok  ' : 'FAIL'} ${what}`);
  if (!ok) failures.push(what);
};

let browser;
try {
  await pause(1000);
  const custom = process.env.FANTASY_CITY_BROWSER;
  const attempts = custom
    ? [{ executablePath: custom }]
    : [{ channel: 'msedge' }, { channel: 'chrome' }];
  for (const attempt of attempts) {
    try {
      browser = await chromium.launch({ ...attempt, headless: true });
      break;
    } catch {
      /* next */
    }
  }
  if (!browser) throw new Error('no Chromium browser (Edge, Chrome or FANTASY_CITY_BROWSER)');
  const context = await browser.newContext({ acceptDownloads: true });
  // like a userscript manager: the script is injected before the page, and its own @match is the rule
  const script = readFileSync(join(web, 'userscript', 'fantasy-society-bridge.user.js'), 'utf-8');
  await context.addInitScript(
    `if (location.origin === 'https://watabou.github.io') {\n${script}\n}`
  );
  const requested = [];
  await context.route('**/*', async (route) => {
    const url = new URL(route.request().url());
    requested.push(url.origin);
    if (url.origin === PAGE.slice(0, -1) || url.origin === 'https://watabou.github.io') {
      await route.continue();
    } else {
      await route.abort();
    }
  });

  // 1. the bridge: click, the tab answers, the page shows the map
  const page = await context.newPage();
  await page.goto(PAGE);
  await page.fill('#watabou-url', CITY);
  check(await page.isVisible('#fetch-watabou'), 'the fetch button shows for a valid URL');
  const popup = context.waitForEvent('page');
  let downloaded1 = false;
  context.on('page', (p) => p.on('download', () => (downloaded1 = true)));
  await page.click('#fetch-watabou');
  const tab = await popup;
  const status = page.locator('#bridge-status');
  await page.waitForFunction(
    () => /Received|recibido/i.test(document.querySelector('#bridge-status')?.textContent ?? ''),
    null,
    { timeout: 60_000 }
  );
  check(true, `the page received the JSON (${await status.textContent()})`);
  check(!downloaded1, 'the tab did not save a file');
  const size = await page.evaluate(() => document.querySelector('#name')?.value);
  check(typeof size === 'string' && size.length > 0, `the form took the name "${size}"`);
  const drawn = await page.evaluate(
    () => document.querySelectorAll('svg path, svg polygon').length
  );
  check(drawn > 20, `the map is drawn (${drawn} shapes)`);
  await pause(2500);
  check(tab.isClosed(), 'the watabou tab closed itself after sending');
  await pause(5000);

  // 2. a tab opened without our window name: the normal download, no message
  const plain = await context.newPage();
  const messages = [];
  await page.exposeFunction('seen', (m) => messages.push(m));
  await page.evaluate(() => window.addEventListener('message', (e) => window.seen(e.origin)));
  const download2 = plain.waitForEvent('download', { timeout: 60_000 });
  plain.goto(EXPORT, { waitUntil: 'commit' }).catch(() => undefined);
  check((await download2).suggestedFilename().endsWith('.json'), 'no window name: normal download');
  await pause(1500);
  check(messages.length === 0, 'no window name: no message reached the page');
  await plain.close();
  await pause(5000);

  // 3. a name that asks for an origin that is not allowed: normal download, no message
  const download3 = context
    .waitForEvent('page')
    .then((p) => p.waitForEvent('download', { timeout: 60_000 }));
  await page.evaluate(
    (url) => window.open(url, 'fantasy-society-bridge|https://evil.example'),
    EXPORT
  );
  check((await download3).suggestedFilename().endsWith('.json'), 'bad origin: normal download');
  await pause(1500);
  check(messages.length === 0, 'bad origin: no message reached the page');

  const outside = [...new Set(requested)].filter(
    (o) => o !== PAGE.slice(0, -1) && o !== 'https://watabou.github.io'
  );
  check(
    true,
    `origins requested besides ours and watabou (all aborted): ${outside.join(', ') || 'none'}`
  );
} finally {
  await browser?.close();
  server.kill();
}
if (failures.length > 0) {
  console.log(`${failures.length} check(s) failed`);
  process.exitCode = 1;
}
