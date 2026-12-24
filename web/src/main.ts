/** The page: choose a map, generate, read the settlement next to its map. */

import { DEFAULT_POPULATION, DEFAULT_SEED, SAMPLES } from './config';
import { contentArgument, contentChoices, type ContentVersions } from './contentVersion';
import { errorMessage } from './lib';
import { LANGS, t, type Lang, type MessageKey } from './i18n';
import { buildMapModel } from './mapModel';
import { createMapPane } from './mapPane';
import { placesOfLore, planIndexOf, type PlanIndex } from './planCard';
import {
  buildProfile,
  readWatabouUrl,
  sourceOf,
  type BuiltProfile,
  type UrlReading,
} from './pipeline';
import { loadRenderer, pythonMessage, type Renderer } from './python';
import { styleReport } from './reportStyle';

function byId<T extends HTMLElement>(id: string): T {
  const node = document.getElementById(id);
  if (node === null) throw new Error(`missing element #${id}`);
  return node as T;
}

const els = {
  file: byId<HTMLInputElement>('file'),
  samples: byId<HTMLElement>('samples'),
  name: byId<HTMLInputElement>('name'),
  population: byId<HTMLInputElement>('population'),
  seed: byId<HTMLInputElement>('seed'),
  url: byId<HTMLInputElement>('watabou-url'),
  urlStatus: byId<HTMLElement>('url-status'),
  open: byId<HTMLAnchorElement>('open-watabou'),
  lang: byId<HTMLSelectElement>('lang'),
  players: byId<HTMLInputElement>('players'),
  coherent: byId<HTMLInputElement>('coherent'),
  content: byId<HTMLSelectElement>('content'),
  form: byId<HTMLFormElement>('form'),
  generate: byId<HTMLButtonElement>('generate'),
  summary: byId<HTMLElement>('summary'),
  summaryText: byId<HTMLElement>('summary-text'),
  edit: byId<HTMLButtonElement>('edit'),
  status: byId<HTMLElement>('status'),
  error: byId<HTMLElement>('error'),
  map: byId<HTMLElement>('map'),
  report: byId<HTMLIFrameElement>('report'),
  reportPane: byId<HTMLElement>('report-pane'),
  downloads: {
    markdown: byId<HTMLButtonElement>('dl-markdown'),
    html: byId<HTMLButtonElement>('dl-html'),
    json: byId<HTMLButtonElement>('dl-json'),
  },
};

const mapPane = createMapPane(els.map);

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
/** What is drawn on the map (a preview of the chosen map, or the generated one). */
let shown: { profile: BuiltProfile; plans?: PlanIndex } | undefined;
/** The numbers the last report was made with, for the summary line. */
let lastRun: { name: string; population: number; seed: number } | undefined;
let renderer: Renderer | undefined;
/** The content versions Python knows, once it has started. */
let versions: ContentVersions | undefined;
/** Bumped by every action so a slow one cannot overwrite a newer one. */
let ticket = 0;

function lang(): Lang {
  return els.lang.value === 'es' ? 'es' : 'en';
}

/** `start`: nothing generated; `busy`: the first report is on its way; `done`: there is one. */
function setState(state: 'start' | 'busy' | 'done'): void {
  document.body.dataset.state = state;
  els.reportPane.hidden = state === 'start';
  els.summary.hidden = state === 'start';
  if (state === 'start') setEditing(false);
}

function setEditing(editing: boolean): void {
  document.body.classList.toggle('editing', editing);
  els.edit.setAttribute('aria-expanded', String(editing));
}

function isEditing(): boolean {
  return document.body.classList.contains('editing');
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

/** The name, population, seed and language of the last report, on one line. */
function updateSummary(): void {
  els.summaryText.replaceChildren();
  if (lastRun === undefined) return;
  const current = lang();
  const name = document.createElement('strong');
  name.textContent = lastRun.name;
  const facts = [
    `${t(current, 'population')} ${lastRun.population}`,
    `${t(current, 'seed')} ${lastRun.seed}`,
    els.lang.selectedOptions[0]?.textContent ?? current,
  ].map((text) => {
    const span = document.createElement('span');
    span.textContent = text;
    return span;
  });
  els.summaryText.append(name, ...facts);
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
  for (const node of document.querySelectorAll<HTMLElement>('[data-i18n-label]')) {
    const label = t(current, node.dataset.i18nLabel as MessageKey);
    node.setAttribute('aria-label', label);
    node.setAttribute('title', label);
  }
  fillContent();
  updateSummary();
}

/** The versions in the control, in the page language; the choice stays when the list is rebuilt. */
function fillContent(): void {
  const chosen = els.content.value;
  const latest = versions?.latest;
  const choices =
    versions === undefined
      ? [{ value: 'latest', text: t(lang(), 'contentLatest', { n: '...' }) }]
      : contentChoices(lang(), versions, t(lang(), 'contentLatest', { n: String(latest) }));
  els.content.replaceChildren(
    ...choices.map((choice) => {
      const option = document.createElement('option');
      option.value = choice.value;
      option.textContent = choice.text;
      return option;
    })
  );
  els.content.value = choices.some((c) => c.value === chosen) ? chosen : 'latest';
}

function fillSamples(): void {
  for (const sample of SAMPLES) {
    const label = document.createElement('label');
    label.className = 'chip';
    const input = document.createElement('input');
    input.type = 'radio';
    input.name = 'sample';
    input.value = sample.id;
    input.addEventListener('change', () => {
      if (input.checked) void loadSample(sample.id);
    });
    const text = document.createElement('span');
    text.textContent = sample.label;
    label.append(input, text);
    els.samples.append(label);
  }
}

function checkSample(id: string): void {
  for (const input of els.samples.querySelectorAll<HTMLInputElement>('input')) {
    input.checked = input.value === id;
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
  previewMap();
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
  if (document.body.dataset.state === 'start') previewMap();
}

async function readFile(file: File): Promise<void> {
  checkSample('');
  try {
    setSource(await file.text(), baseName(file.name), DEFAULT_POPULATION, true);
  } catch (error) {
    fail(`${t(lang(), 'readFailed')}: ${errorMessage(error)}`);
  }
}

async function loadSample(id: string): Promise<void> {
  const sample = SAMPLES.find((s) => s.id === id);
  if (sample === undefined) return;
  els.file.value = '';
  checkSample(id);
  try {
    const response = await fetch(`samples/${sample.id}.json`);
    if (!response.ok) throw new Error(`HTTP ${response.status}`);
    setSource(await response.text(), sample.label, sample.population, false);
  } catch (error) {
    fail(`${t(lang(), 'sampleFailed')}: ${errorMessage(error)}`);
  }
}

function integerOf(input: HTMLInputElement): number {
  const text = input.value.trim();
  return /^-?\d+$/.test(text) ? Number(text) : NaN;
}

function profileOptions(): Parameters<typeof buildProfile>[1] {
  return {
    name: els.name.value,
    population: integerOf(els.population),
    seed: integerOf(els.seed),
    // the profile names its watabou URL only for a map file that came with one
    ...(urlReading !== undefined && source?.fromFile
      ? { source: sourceOf(urlReading.parsed, source.text) }
      : {}),
  };
}

function drawShown(): void {
  if (shown === undefined) return;
  const { raw, profile } = shown.profile;
  // the buildings are classified once per profile, with the profile's own seed
  if (shown.plans === undefined) {
    try {
      shown.plans = planIndexOf(raw, profile);
    } catch {
      // a map whose buildings cannot be read still draws; it just has no cards
    }
  }
  const model = buildMapModel(raw, profile.districts, shown.plans?.buildings);
  if (model.empty) mapPane.message(t(lang(), 'noMap'), 'noMap');
  else mapPane.show(model, lang(), profile.name, shown.plans);
}

/** Draw the chosen map at once: drawing needs no Python, only the profile's district names. */
function previewMap(quiet = false): void {
  if (source === undefined) return;
  try {
    shown = { profile: buildProfile(source.text, profileOptions()) };
    drawShown();
  } catch (error) {
    if (quiet) return;
    shown = undefined;
    mapPane.message(t(lang(), 'placeholderMap'), 'placeholderMap');
    fail(pythonMessage(error));
  }
}

/** Python is ready: keep it and offer the content versions it knows. */
function adopt(loaded: Renderer): void {
  renderer = loaded;
  versions = loaded.contentVersions();
  fillContent();
}

async function ensureRenderer(): Promise<Renderer> {
  if (renderer !== undefined) return renderer;
  say('loadingPython');
  try {
    const loaded = await loadRenderer();
    adopt(loaded);
    return loaded;
  } catch (error) {
    throw new Error(`${t(lang(), 'pythonFailed')}: ${errorMessage(error)}`);
  }
}

function render(format: Format): string {
  if (renderer === undefined || built === undefined) throw new Error('nothing generated yet');
  return renderer.render(
    built.profileJson,
    format,
    lang(),
    els.players.checked,
    els.coherent.checked,
    contentArgument(els.content.value, versions?.latest ?? 1)
  );
}

/** Show the report of the current profile, in the current language. */
function showReport(): void {
  // the page's stylesheet goes into the copy shown here; the downloads stay as the command writes them
  els.report.srcdoc = styleReport(render('html'));
  els.report.hidden = false;
  mapPane.setPlaces(placesOfLore(render('json')));
  for (const button of Object.values(els.downloads)) button.disabled = false;
}

async function generate(): Promise<void> {
  const mine = ++ticket;
  clearError();
  if (source === undefined) {
    fail(t(lang(), 'noFile'));
    return;
  }
  const wasDone = document.body.dataset.state === 'done';
  els.generate.disabled = true;
  document.body.classList.add('busy');
  try {
    say('working');
    built = buildProfile(source.text, profileOptions());
    lastRun = {
      name: built.profile.name,
      population: integerOf(els.population),
      seed: integerOf(els.seed),
    };
    shown = { profile: built };
    drawShown();
    setEditing(false);
    setState(wasDone ? 'done' : 'busy');
    updateSummary();
    await ensureRenderer();
    if (mine !== ticket) return;
    showReport();
    setState('done');
    say('ready');
  } catch (error) {
    if (mine !== ticket) return;
    built = undefined;
    // a first failure goes back to the form; a later one leaves the last report in place
    setState(wasDone ? 'done' : 'start');
    if (wasDone) setEditing(true);
    fail(pythonMessage(error));
  } finally {
    els.generate.disabled = false;
    document.body.classList.remove('busy');
  }
}

/** The language or the players' copy changed: same profile, same seed, new text. */
function refresh(): void {
  applyLanguage();
  readUrlFieldMessage();
  drawShown();
  if (built === undefined || renderer === undefined) return;
  ticket++;
  clearError();
  try {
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
  setState('start');

  els.form.addEventListener('submit', (event) => {
    event.preventDefault();
    void generate();
  });
  els.edit.addEventListener('click', () => {
    setEditing(!isEditing());
    if (isEditing()) els.name.focus();
  });
  els.file.addEventListener('change', () => {
    const file = els.file.files?.[0];
    if (file !== undefined) void readFile(file);
  });
  els.url.addEventListener('input', readUrlField);
  els.lang.addEventListener('change', refresh);
  els.players.addEventListener('change', refresh);
  els.coherent.addEventListener('change', refresh);
  els.content.addEventListener('change', refresh);
  // before the first report, the map follows the numbers of the form (the cards show them)
  for (const input of [els.name, els.population, els.seed]) {
    input.addEventListener('change', () => {
      if (document.body.dataset.state === 'start') previewMap(true);
    });
  }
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

  // the list of versions comes from Python: start it now, Generate waits for the same promise
  loadRenderer().then(adopt, () => undefined);

  // a sample is already drawn: the first view is a city, not an empty box
  const first = SAMPLES[0];
  if (first !== undefined) void loadSample(first.id);
}

start();
