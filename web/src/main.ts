/** The page: choose a map, generate, read the settlement next to its map. */

import { DEFAULT_POPULATION, DEFAULT_SEED, SAMPLES } from './config';
import { LANGS, t, type Lang, type MessageKey } from './i18n';
import { buildMapModel } from './mapModel';
import {
  buildProfile,
  readWatabouUrl,
  sourceOf,
  type BuiltProfile,
  type UrlReading,
} from './pipeline';
import { loadRenderer, pythonMessage, type Renderer } from './python';
import { drawMap } from './svgView';

function byId<T extends HTMLElement>(id: string): T {
  const node = document.getElementById(id);
  if (node === null) throw new Error(`missing element #${id}`);
  return node as T;
}

const els = {
  file: byId<HTMLInputElement>('file'),
  sample: byId<HTMLSelectElement>('sample'),
  name: byId<HTMLInputElement>('name'),
  population: byId<HTMLInputElement>('population'),
  seed: byId<HTMLInputElement>('seed'),
  url: byId<HTMLInputElement>('watabou-url'),
  urlStatus: byId<HTMLElement>('url-status'),
  open: byId<HTMLAnchorElement>('open-watabou'),
  lang: byId<HTMLSelectElement>('lang'),
  players: byId<HTMLInputElement>('players'),
  coherent: byId<HTMLInputElement>('coherent'),
  form: byId<HTMLFormElement>('form'),
  generate: byId<HTMLButtonElement>('generate'),
  status: byId<HTMLElement>('status'),
  error: byId<HTMLElement>('error'),
  map: byId<HTMLElement>('map'),
  report: byId<HTMLIFrameElement>('report'),
  reportPlaceholder: byId<HTMLElement>('report-placeholder'),
  downloads: {
    markdown: byId<HTMLButtonElement>('dl-markdown'),
    html: byId<HTMLButtonElement>('dl-html'),
    json: byId<HTMLButtonElement>('dl-json'),
  },
};

const EXTENSIONS = { markdown: 'md', html: 'html', json: 'json' } as const;
type Format = keyof typeof EXTENSIONS;
const MIME: Record<Format, string> = {
  markdown: 'text/markdown;charset=utf-8',
  html: 'text/html;charset=utf-8',
  json: 'application/json;charset=utf-8',
};

/** The map text the user chose, and where it came from. */
let source: { text: string; label: string; fromFile: boolean } | undefined;
/** The last profile, kept so a change of language or players does not rebuild it. */
let built: BuiltProfile | undefined;
let renderer: Renderer | undefined;
/** Bumped by every action so a slow one cannot overwrite a newer one. */
let ticket = 0;

function lang(): Lang {
  return els.lang.value === 'es' ? 'es' : 'en';
}

function say(key: MessageKey | null): void {
  els.status.textContent = key === null ? '' : t(lang(), key);
}

function fail(message: string): void {
  els.error.hidden = false;
  els.error.textContent = `${t(lang(), 'errorPrefix')}: ${message}`;
  say(null);
}

function clearError(): void {
  els.error.hidden = true;
  els.error.textContent = '';
}

/** Put the page's words in the chosen language. */
function applyLanguage(): void {
  const current = lang();
  document.documentElement.lang = current;
  document.title = t(current, 'title');
  els.report.title = t(current, 'reportTitle');
  for (const node of document.querySelectorAll<HTMLElement>('[data-i18n]')) {
    node.textContent = t(current, node.dataset.i18n as MessageKey);
  }
  const none = els.sample.options[0];
  if (none !== undefined) none.textContent = t(current, 'sampleNone');
}

function fillSamples(): void {
  const none = document.createElement('option');
  none.value = '';
  els.sample.append(none);
  for (const sample of SAMPLES) {
    const option = document.createElement('option');
    option.value = sample.id;
    option.textContent = sample.label;
    els.sample.append(option);
  }
}

function baseName(fileName: string): string {
  return fileName
    .replace(/\.[^.]*$/, '')
    .replace(/[_-]+/g, ' ')
    .trim();
}

function setSource(text: string, label: string, population: number, fromFile: boolean): void {
  source = { text, label, fromFile };
  els.name.value = label;
  els.population.value = String(population);
  els.seed.value = String(DEFAULT_SEED);
  built = undefined;
  clearError();
  say(null);
  if (fromFile) fillFromUrl(readWatabouUrl(els.url.value));
}

/** The last valid reading of the URL field, if the field holds a valid URL. */
let urlReading: Extract<UrlReading, { ok: true }> | undefined;

/** A valid URL fills name, population and seed; the button opens its JSON export in a new tab. */
function fillFromUrl(reading: UrlReading): void {
  if (!reading.ok) return;
  if (reading.name !== undefined) els.name.value = reading.name;
  if (reading.population !== undefined) els.population.value = String(reading.population);
  els.seed.value = String(reading.seed);
}

/** Say again, in the page language, what the field holds (no refill of the form). */
function readUrlFieldMessage(): void {
  const text = els.url.value.trim();
  if (text === '') return;
  const reading = readWatabouUrl(text);
  els.urlStatus.textContent = reading.ok
    ? t(lang(), 'urlOk')
    : `${t(lang(), 'errorPrefix')}: ${reading.message}`;
}

function readUrlField(): void {
  const text = els.url.value.trim();
  urlReading = undefined;
  els.open.hidden = true;
  els.open.removeAttribute('href');
  els.open.setAttribute('aria-disabled', 'true');
  if (text === '') {
    els.urlStatus.textContent = '';
    return;
  }
  const reading = readWatabouUrl(text);
  if (!reading.ok) {
    els.urlStatus.textContent = `${t(lang(), 'errorPrefix')}: ${reading.message}`;
    return;
  }
  urlReading = reading;
  els.urlStatus.textContent = t(lang(), 'urlOk');
  els.open.href = reading.exportUrl;
  els.open.hidden = false;
  els.open.setAttribute('aria-disabled', 'false');
  fillFromUrl(reading);
}

async function readFile(file: File): Promise<void> {
  els.sample.value = '';
  try {
    setSource(await file.text(), baseName(file.name), DEFAULT_POPULATION, true);
  } catch (error) {
    fail(`${t(lang(), 'readFailed')}: ${error instanceof Error ? error.message : String(error)}`);
  }
}

async function loadSample(id: string): Promise<void> {
  const sample = SAMPLES.find((s) => s.id === id);
  if (sample === undefined) return;
  els.file.value = '';
  try {
    const response = await fetch(`samples/${sample.id}.json`);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    setSource(await response.text(), sample.label, sample.population, false);
  } catch (error) {
    fail(`${t(lang(), 'sampleFailed')}: ${error instanceof Error ? error.message : String(error)}`);
  }
}

function integerOf(input: HTMLInputElement): number {
  const text = input.value.trim();
  return /^-?\d+$/.test(text) ? Number(text) : NaN;
}

function drawCurrentMap(): void {
  if (built === undefined) return;
  const model = buildMapModel(built.raw, built.profile.districts);
  els.map.classList.remove('placeholder');
  els.map.removeAttribute('data-i18n');
  els.map.replaceChildren();
  if (model.empty) {
    els.map.classList.add('placeholder');
    els.map.dataset.i18n = 'noMap';
    els.map.textContent = t(lang(), 'noMap');
    return;
  }
  els.map.append(drawMap(model, lang(), built.profile.name));
}

async function ensureRenderer(): Promise<Renderer> {
  if (renderer !== undefined) return renderer;
  say('loadingPython');
  try {
    renderer = await loadRenderer();
  } catch (error) {
    throw new Error(
      `${t(lang(), 'pythonFailed')}: ${error instanceof Error ? error.message : String(error)}`
    );
  }
  return renderer;
}

function render(format: Format): string {
  if (renderer === undefined || built === undefined) throw new Error('nothing generated yet');
  return renderer.render(
    built.profileJson,
    format,
    lang(),
    els.players.checked,
    els.coherent.checked
  );
}

/** Show the report of the current profile, in the current language. */
function showReport(): void {
  els.report.srcdoc = render('html');
  els.report.hidden = false;
  els.reportPlaceholder.hidden = true;
  for (const button of Object.values(els.downloads)) button.disabled = false;
}

async function generate(): Promise<void> {
  const mine = ++ticket;
  clearError();
  if (source === undefined) {
    fail(t(lang(), 'noFile'));
    return;
  }
  els.generate.disabled = true;
  try {
    say('working');
    built = buildProfile(source.text, {
      name: els.name.value,
      population: integerOf(els.population),
      seed: integerOf(els.seed),
      // the profile names its watabou URL only for a map file that came with one
      ...(urlReading !== undefined && source.fromFile
        ? { source: sourceOf(urlReading.parsed, source.text) }
        : {}),
    });
    drawCurrentMap();
    await ensureRenderer();
    if (mine !== ticket) return;
    showReport();
    say('ready');
  } catch (error) {
    if (mine !== ticket) return;
    built = undefined;
    fail(pythonMessage(error));
  } finally {
    els.generate.disabled = false;
  }
}

/** The language or the players' copy changed: same profile, same seed, new text. */
function refresh(): void {
  applyLanguage();
  readUrlFieldMessage();
  if (built === undefined || renderer === undefined) return;
  ticket++;
  clearError();
  try {
    drawCurrentMap();
    showReport();
  } catch (error) {
    fail(pythonMessage(error));
  }
}

function download(format: Format): void {
  clearError();
  try {
    const text = render(format);
    const url = URL.createObjectURL(new Blob([text], { type: MIME[format] }));
    const link = document.createElement('a');
    link.href = url;
    const slug = (built?.profile.name ?? 'settlement').replace(/[^\p{L}\p{N}]+/gu, '-');
    link.download = `${slug.replace(/^-|-$/g, '') || 'settlement'}.${EXTENSIONS[format]}`;
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 10_000);
  } catch (error) {
    fail(pythonMessage(error));
  }
}

function start(): void {
  fillSamples();
  els.lang.value = (navigator.language || 'en').toLowerCase().startsWith('es') ? 'es' : 'en';
  if (!LANGS.includes(lang())) els.lang.value = 'en';
  applyLanguage();

  els.form.addEventListener('submit', (event) => {
    event.preventDefault();
    void generate();
  });
  els.file.addEventListener('change', () => {
    const file = els.file.files?.[0];
    if (file !== undefined) void readFile(file);
  });
  els.sample.addEventListener('change', () => void loadSample(els.sample.value));
  els.url.addEventListener('input', readUrlField);
  els.lang.addEventListener('change', refresh);
  els.players.addEventListener('change', refresh);
  els.coherent.addEventListener('change', refresh);
  for (const format of Object.keys(EXTENSIONS) as Format[]) {
    els.downloads[format].addEventListener('click', () => download(format));
  }

  // drag and drop anywhere on the page
  window.addEventListener('dragover', (event) => event.preventDefault());
  window.addEventListener('drop', (event) => {
    event.preventDefault();
    const file = event.dataTransfer?.files[0];
    if (file !== undefined) void readFile(file);
  });
}

start();
