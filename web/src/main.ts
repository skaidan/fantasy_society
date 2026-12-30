/** The page: choose a map, generate, read the settlement next to its map. */

import { DEFAULT_POPULATION, DEFAULT_SEED, SAMPLES } from './config';
import { contentArgument, contentChoices, type ContentVersions } from './contentVersion';
import { errorMessage, nameSlug, type World } from './lib';
import { errorText } from './errorText';
import { groupWord, LANGS, noticeText, t, type Lang, type MessageKey } from './i18n';
import { buildMapModel } from './mapModel';
import { burgMap, looksLikeCityExport, replaceProfile } from './burgMap';
import { MAX_BYTES, startBridge, type BridgeMessage } from './bridge';
import { createMapPane } from './mapPane';
import { placesOfLore, planIndexOf, type PlanIndex } from './planCard';
import {
  buildProfile,
  readWatabouUrl,
  sourceOf,
  type BuiltProfile,
  type UrlReading,
} from './pipeline';
import { loadRenderer, pythonMessage, type Renderer, type TreeFormat } from './python';
import { styleReport, worldReportView } from './reportStyle';
import { buildPrintSheet, removePrintSheet } from './printSheet';
import {
  clearStored,
  copyText,
  decodeSettings,
  encodeSettings,
  hasSettings,
  loadStored,
  saveStored,
  type ShareSettings,
} from './share';
import { zipFiles } from './zip';
import { exportWholeWorld, type WorldStep as ExportStep } from './worldExport';
import { loadWorldBytes, WorldFileError, type WorldFileProblem, type WorldStep } from './worldFile';
import {
  burgItems,
  filterBurgs,
  groupByState,
  mapLinkOf,
  NO_STATE,
  stateItems,
  type BurgItem,
  type StateItem,
} from './worldList';
import { burgDots, imageSvg, mapSize, nearestBurg, type BurgDot, type MapSize } from './worldMap';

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
  bridge: byId<HTMLElement>('bridge'),
  fetchWatabou: byId<HTMLButtonElement>('fetch-watabou'),
  bridgeStatus: byId<HTMLElement>('bridge-status'),
  lang: byId<HTMLSelectElement>('lang'),
  players: byId<HTMLInputElement>('players'),
  coherent: byId<HTMLInputElement>('coherent'),
  content: byId<HTMLSelectElement>('content'),
  modes: document.querySelectorAll<HTMLInputElement>('input[name="mode"]'),
  citySource: byId<HTMLElement>('city-source'),
  worldSource: byId<HTMLElement>('world-source'),
  worldFile: byId<HTMLInputElement>('world-file'),
  worldStatus: byId<HTMLElement>('world-status'),
  worldNotes: byId<HTMLElement>('world-notes'),
  worldPicker: byId<HTMLElement>('world-picker'),
  worldState: byId<HTMLSelectElement>('world-state'),
  worldSearch: byId<HTMLInputElement>('world-search'),
  worldBurg: byId<HTMLSelectElement>('world-burg'),
  worldCount: byId<HTMLElement>('world-count'),
  worldScopeRow: byId<HTMLElement>('world-scope-row'),
  worldScope: byId<HTMLInputElement>('world-scope'),
  worldExportScope: byId<HTMLElement>('world-export-scope'),
  worldExportStatus: byId<HTMLElement>('world-export-status'),
  worldDl: {
    obsidian: byId<HTMLButtonElement>('world-dl-obsidian'),
    foundry: byId<HTMLButtonElement>('world-dl-foundry'),
    cancel: byId<HTMLButtonElement>('world-dl-cancel'),
  },
  worldLinkRow: byId<HTMLElement>('world-link-row'),
  worldMapLink: byId<HTMLAnchorElement>('world-map-link'),
  worldLinkNote: byId<HTMLElement>('world-link-note'),
  burgMapFile: byId<HTMLInputElement>('burg-map-file'),
  burgMapStatus: byId<HTMLElement>('burg-map-status'),
  mapView: byId<HTMLElement>('map-view'),
  viewWorld: byId<HTMLButtonElement>('view-world'),
  viewCity: byId<HTMLButtonElement>('view-city'),
  form: byId<HTMLFormElement>('form'),
  copyLink: byId<HTMLButtonElement>('copy-link'),
  print: byId<HTMLButtonElement>('print'),
  resetLink: byId<HTMLButtonElement>('reset-link'),
  shareLink: byId<HTMLInputElement>('share-link'),
  shareStatus: byId<HTMLElement>('share-status'),
  shareNote: byId<HTMLElement>('share-note'),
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
    obsidian: byId<HTMLButtonElement>('dl-obsidian'),
    foundry: byId<HTMLButtonElement>('dl-foundry'),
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
/** A city map that can be drawn; its plans are worked out the first time. */
interface CityDrawing {
  profile: BuiltProfile;
  plans?: PlanIndex;
}
/** What is drawn on the map (a preview of the chosen map, or the generated one). */
let shown: CityDrawing | undefined;
/** The numbers the last report was made with, for the summary line (`group` and `extra`: a burg's). */
let lastRun:
  { name: string; population: number; seed?: number; group?: string; extra?: string[] } | undefined;
let renderer: Renderer | undefined;
/** The content versions Python knows, once it has started. */
let versions: ContentVersions | undefined;
/** The lore version a link asked for, until the versions are known. */
let pendingContent: string | undefined;
/** Bumped by every action so a slow one cannot overwrite a newer one. */
let ticket = 0;

/** What the page reads: a watabou city map, or a burg of an Azgaar world. */
let mode: 'city' | 'world' = 'city';
/** The world of the chosen file, its burgs and states, and whether Python has its profiles. */
let loadedWorld:
  | {
      world: World;
      filesJson: string;
      burgs: BurgItem[];
      states: StateItem[];
      inPython: boolean;
      /** The world map: its size, its burgs and, of a `.map`, the address of its image. */
      size: MapSize;
      dots: BurgDot[];
      image?: string;
      /** The city maps the user loaded in this visit, by burg id. */
      maps: Map<number, CityDrawing>;
    }
  | undefined;
/** Which map the pane shows for a burg that has its city map. */
let worldView: 'world' | 'city' = 'world';
/** What the line under "Load its map" says. */
let burgMapLine:
  | { kind: 'loaded'; file?: string; burg?: string }
  | { kind: 'problem'; detail: string }
  | undefined;
/** The report of a burg chosen in the list waits a moment: the arrow keys pass many. */
let reportTimer: number | undefined;
/** What the world line says (a step, the summary or a refusal), so it can be said again in another language. */
type WorldLine =
  | { kind: 'step'; step: WorldStep }
  | { kind: 'loaded' }
  | { kind: 'problem'; problem: WorldFileProblem; detail: string };
let worldLine: WorldLine | undefined;
/** The burg of the last world report. */
let worldRun: { burgId: number; stem: string } | undefined;
/** The most burgs the list shows at once; a search narrows it. */
const MAX_LISTED = 400;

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

/** The lines the page has written, so that another language can write them again. */
const lines = new Map<HTMLElement, (current: Lang) => string>();

/** Write a line, or empty it. */
function setLine(node: HTMLElement, text: ((current: Lang) => string) | null): void {
  if (text === null) lines.delete(node);
  else lines.set(node, text);
  node.textContent = text === null ? '' : text(lang());
}

/** Write a line that is one of the page's messages, or empty it. */
function sayLine(
  node: HTMLElement,
  key: MessageKey | null,
  values: Record<string, string> = {}
): void {
  setLine(node, key === null ? null : (current) => t(current, key, values));
}

function say(key: MessageKey | null): void {
  sayLine(els.status, key);
}

/**
 * Show an error: the library's or Python's message, with one of the page's before it if given
 * (an empty message leaves only the page's).
 */
function fail(message: string, key?: MessageKey): void {
  els.error.hidden = false;
  setLine(els.error, (current) => {
    const detail = errorText(current, message);
    const text =
      key === undefined
        ? detail
        : detail === ''
          ? t(current, key)
          : `${t(current, key)}: ${detail}`;
    return `${t(current, 'errorPrefix')}: ${text}`;
  });
  say(null);
}

function clearError(): void {
  els.error.hidden = true;
  setLine(els.error, null);
}

/** The name, population, seed and language of the last report, on one line. */
function updateSummary(): void {
  els.summaryText.replaceChildren();
  if (lastRun === undefined) return;
  const current = lang();
  const name = document.createElement('strong');
  name.textContent = lastRun.name;
  const facts = [
    ...[groupWord(current, lastRun.group ?? ''), ...(lastRun.extra ?? [])].filter(
      (text) => text !== ''
    ),
    `${t(current, 'population')} ${lastRun.population}`,
    ...(lastRun.seed === undefined ? [] : [`${t(current, 'seed')} ${lastRun.seed}`]),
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
  fillWorldPicker();
  for (const [node, text] of lines) node.textContent = text(current);
  showWorldNotes();
  sayWorld(worldLine);
  sayBurgMap(burgMapLine);
  if (worldRun !== undefined && mode === 'world') showWorldLink();
  updateSummary();
}

/** The versions in the control, in the page language; the choice stays when the list is rebuilt. */
function fillContent(): void {
  // a lore version from a link waits here until Python has said which versions exist
  const chosen = pendingContent ?? els.content.value;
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
  if (versions !== undefined) pendingContent = undefined;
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
  syncShare();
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
  els.urlStatus.textContent = reading.ok ? t(lang(), 'urlOk') : urlProblem(reading.message);
}

/** Why the text of the URL field is not a watabou URL, in the page language. */
function urlProblem(message: string): string {
  return `${t(lang(), 'errorPrefix')}: ${errorText(lang(), message)}`;
}

function readUrlField(): void {
  const text = els.url.value.trim();
  urlReading = undefined;
  els.open.hidden = true;
  els.bridge.hidden = true;
  stopBridge();
  els.open.removeAttribute('href');
  els.open.setAttribute('aria-disabled', 'true');
  if (text === '') {
    els.urlStatus.textContent = '';
    return;
  }
  const reading = readWatabouUrl(text);
  if (!reading.ok) {
    els.urlStatus.textContent = urlProblem(reading.message);
    return;
  }
  urlReading = reading;
  els.urlStatus.textContent = t(lang(), 'urlOk');
  els.open.href = reading.exportUrl;
  els.open.hidden = false;
  els.bridge.hidden = false;
  els.open.setAttribute('aria-disabled', 'false');
  fillFromUrl(reading);
  if (document.body.dataset.state === 'start') previewMap();
}

/** The text of a watabou export, from a file or from the bridge: the one way into the page. */
function useMapText(text: string, fileName: string): void {
  checkSample('');
  els.file.value = '';
  setSource(text, baseName(fileName), DEFAULT_POPULATION, true);
}

async function readFile(file: File): Promise<void> {
  checkSample('');
  try {
    setSource(await file.text(), baseName(file.name), DEFAULT_POPULATION, true);
  } catch (error) {
    fail(errorMessage(error), 'readFailed');
  }
}

let stopWaiting: (() => void) | undefined;

function stopBridge(): void {
  stopWaiting?.();
  stopWaiting = undefined;
  setLine(els.bridgeStatus, null);
}

/** Open the export URL in a tab the userscript recognises and wait for the JSON it sends. */
function fetchFromWatabou(): void {
  if (urlReading === undefined) return;
  stopBridge();
  sayLine(els.bridgeStatus, 'bridgeWaiting');
  stopWaiting = startBridge(
    urlReading.exportUrl,
    {
      origin: window.location.origin,
      open: (url, name) => window.open(url, name),
      addListener: (listener) => window.addEventListener('message', listener),
      removeListener: (listener) => window.removeEventListener('message', listener),
      setTimer: (callback, ms) => window.setTimeout(callback, ms),
      clearTimer: (timer) => window.clearTimeout(timer as number),
    },
    {
      onMessage: (message: BridgeMessage) => {
        stopWaiting = undefined;
        sayLine(els.bridgeStatus, 'bridgeReceived');
        useMapText(message.text, message.name === '' ? els.name.value : message.name);
      },
      onTimeout: () => {
        stopWaiting = undefined;
        sayLine(els.bridgeStatus, 'bridgeTimeout');
      },
    }
  );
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
    fail(errorMessage(error), 'sampleFailed');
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

function drawCity(drawing: CityDrawing): void {
  const { raw, profile } = drawing.profile;
  // the buildings are classified once per profile, with the profile's own seed
  if (drawing.plans === undefined) {
    try {
      drawing.plans = planIndexOf(raw, profile);
    } catch {
      // a map whose buildings cannot be read still draws; it just has no cards
    }
  }
  const model = buildMapModel(raw, profile.districts, drawing.plans?.buildings);
  if (model.empty) mapPane.message(t(lang(), 'noMap'), 'noMap');
  else mapPane.show(model, lang(), profile.name, drawing.plans);
}

function drawShown(): void {
  if (shown !== undefined) drawCity(shown);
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
    throw new Error(`Could not start Python: ${errorMessage(error)}`);
  }
}

function render(format: Format): string {
  if (mode === 'world') return renderWorld(format);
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
    fail('', 'noFile');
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
  if (mode === 'world') {
    showWorldPane();
    if (worldRun === undefined || renderer === undefined) return;
    ticket++;
    clearError();
    try {
      showWorldReport();
    } catch (error) {
      fail(pythonMessage(error));
    }
    return;
  }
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

/** The name a download is saved under, without its ending (a burg of a world: its file's name). */
function downloadStem(): string {
  if (mode === 'world' && worldRun !== undefined) return worldRun.stem;
  const slug = (built?.profile.name ?? 'settlement').replace(/[^\p{L}\p{N}]+/gu, '-');
  return slug.replace(/^-|-$/g, '') || 'settlement';
}

/** The files of an Obsidian vault or a Foundry journal for what the page shows, as a zip. */
function treeZip(format: TreeFormat): Uint8Array<ArrayBuffer> {
  if (renderer === undefined) throw new Error('nothing generated yet');
  const content = contentArgument(els.content.value, versions?.latest ?? 1);
  if (mode === 'world') {
    if (worldRun === undefined) throw new Error('nothing generated yet');
    const state = els.worldScope.checked ? chosenState() : undefined;
    return zipFiles(
      renderer.exportWorldFiles(
        worldRun.burgId,
        format,
        lang(),
        els.players.checked,
        els.coherent.checked,
        content,
        state?.name
      )
    );
  }
  if (built === undefined) throw new Error('nothing generated yet');
  return zipFiles(
    renderer.exportFiles(
      built.profileJson,
      format,
      lang(),
      els.players.checked,
      els.coherent.checked,
      content
    )
  );
}

/** Offer a file to be saved. */
function saveBlob(blob: Blob, name: string): void {
  const url = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href = url;
  link.download = name;
  document.body.append(link);
  link.click();
  link.remove();
  setTimeout(() => URL.revokeObjectURL(url), 10_000);
}

function download(format: Format | TreeFormat): void {
  clearError();
  try {
    const isTree = format === 'obsidian' || format === 'foundry';
    const blob = isTree
      ? new Blob([treeZip(format)], { type: 'application/zip' })
      : new Blob([render(format)], { type: MIME[format] });
    saveBlob(
      blob,
      isTree ? `${downloadStem()}-${format}.zip` : `${downloadStem()}.${EXTENSIONS[format]}`
    );
  } catch (error) {
    fail(pythonMessage(error));
  }
}

// ---- an Azgaar world ----

const PROBLEM_KEY: Record<WorldFileProblem, MessageKey> = {
  tooBig: 'worldTooBig',
  notAzgaar: 'worldNotAzgaar',
  noBurgs: 'worldNoBurgs',
  unreadable: 'worldUnreadable',
};

/** Say the world line (what the file reading is doing, what it found, or why it was refused). */
function sayWorld(line: WorldLine | undefined): void {
  worldLine = line;
  const current = lang();
  els.worldStatus.classList.toggle('error', line?.kind === 'problem');
  if (line === undefined) {
    els.worldStatus.textContent = '';
  } else if (line.kind === 'problem') {
    const detail = line.problem === 'unreadable' ? `: ${errorText(current, line.detail)}` : '';
    els.worldStatus.textContent = `${t(current, 'errorPrefix')}: ${t(current, PROBLEM_KEY[line.problem])}${detail}`;
  } else if (line.kind === 'loaded' && loadedWorld !== undefined) {
    els.worldStatus.textContent = t(current, 'worldLoaded', {
      name: loadedWorld.world.mapName || t(current, 'modeWorld'),
      burgs: String(loadedWorld.burgs.length),
      states: String(loadedWorld.states.length),
    });
  } else if (line.kind === 'step') {
    const { step } = line;
    els.worldStatus.textContent =
      step.step === 'reading'
        ? t(current, 'worldReading')
        : step.step === 'parsing'
          ? t(current, 'worldParsing')
          : t(current, 'worldPreparing', { done: String(step.done), total: String(step.total) });
  }
}

/** A frame is painted: the page can show a message before the work that blocks it starts. */
function frame(): Promise<void> {
  return new Promise((resolve) => {
    requestAnimationFrame(() => setTimeout(resolve, 0));
  });
}

function stateLabel(state: StateItem | undefined): string {
  return state === undefined ? t(lang(), 'worldAllStates') : `${state.name} (${state.burgs})`;
}

/** The chosen state of the filter: its id, or `undefined` for every state. */
function chosenStateId(): number | undefined {
  const value = els.worldState.value;
  return value === '' ? undefined : Number(value);
}

function chosenState(): StateItem | undefined {
  const id = chosenStateId();
  return id === undefined ? undefined : loadedWorld?.states.find((state) => state.id === id);
}

function chosenBurgId(): number | undefined {
  const value = els.worldBurg.value;
  return value === '' ? undefined : Number(value);
}

/** The states in the filter, in the page language; the choice stays when the list is rebuilt. */
function fillWorldStates(): void {
  if (loadedWorld === undefined) return;
  const chosen = els.worldState.value;
  const options = [{ value: '', text: stateLabel(undefined) }];
  for (const state of loadedWorld.states) {
    options.push({ value: String(state.id), text: stateLabel(state) });
  }
  if (loadedWorld.burgs.some((burg) => burg.stateId === NO_STATE)) {
    options.push({ value: String(NO_STATE), text: t(lang(), 'worldNoState') });
  }
  els.worldState.replaceChildren(
    ...options.map((entry) => {
      const option = document.createElement('option');
      option.value = entry.value;
      option.textContent = entry.text;
      return option;
    })
  );
  els.worldState.value = options.some((entry) => entry.value === chosen) ? chosen : '';
}

/** The list of burgs under their states, for the filter and the search; the choice stays if it can. */
function fillWorldBurgs(): void {
  if (loadedWorld === undefined) return;
  const chosen = els.worldBurg.value;
  const found = filterBurgs(loadedWorld.burgs, {
    ...(chosenStateId() !== undefined ? { stateId: chosenStateId() as number } : {}),
    query: els.worldSearch.value,
  });
  let room = MAX_LISTED;
  const groups: HTMLElement[] = [];
  for (const group of groupByState(found)) {
    if (room <= 0) break;
    const node = document.createElement('optgroup');
    node.label = group.stateName ?? t(lang(), 'worldNoState');
    for (const burg of group.burgs.slice(0, room)) {
      const option = document.createElement('option');
      option.value = String(burg.id);
      const kind = groupWord(lang(), burg.group);
      const label = kind === '' ? burg.name : `${burg.name} (${kind})`;
      option.textContent = loadedWorld.maps.has(burg.id)
        ? `${label} · ${t(lang(), 'worldHasMap')}`
        : label;
      node.append(option);
    }
    room -= group.burgs.length;
    groups.push(node);
  }
  els.worldBurg.replaceChildren(...groups);
  els.worldBurg.value = chosen;
  const shown = Math.min(found.length, MAX_LISTED);
  els.worldCount.textContent = t(lang(), found.length > shown ? 'worldCountCapped' : 'worldCount', {
    shown: String(shown),
    total: String(found.length),
  });
  // the scope of the run can be one state's world only when a state is chosen
  els.worldScopeRow.hidden = chosenState() === undefined;
  showWorldExport();
}

/** The world download in progress: `cancelled` is set by the Cancel button. */
let worldExporting: { cancelled: boolean } | undefined;

/** What the whole-world downloads will hold (the chosen state or every burg), and their buttons. */
function showWorldExport(): void {
  if (loadedWorld === undefined) return;
  const current = lang();
  const state = chosenState();
  const noState = chosenStateId() === NO_STATE;
  els.worldDl.obsidian.textContent = t(current, 'worldExportObsidian');
  els.worldDl.foundry.textContent = t(current, 'worldExportFoundry');
  els.worldExportScope.textContent = noState
    ? t(current, 'worldExportNoState')
    : state === undefined
      ? t(current, 'worldExportAll', { burgs: String(loadedWorld.burgs.length) })
      : t(current, 'worldExportState', { state: state.name, burgs: String(state.burgs) });
  const idle = worldExporting === undefined;
  els.worldDl.obsidian.disabled = !idle || noState;
  els.worldDl.foundry.disabled = !idle || noState;
  els.worldDl.cancel.hidden = idle;
}

function sayWorldExport(step: ExportStep): void {
  if (step.phase === 'index') {
    sayLine(els.worldExportStatus, 'worldExportIndex');
    return;
  }
  const key = step.phase === 'generating' ? 'worldExportGenerating' : 'worldExportWriting';
  sayLine(els.worldExportStatus, key, { done: String(step.number), total: String(step.total) });
}

/** Download the whole world (or the chosen state) as a vault or a journal, in steps. */
async function downloadWholeWorld(format: TreeFormat): Promise<void> {
  if (loadedWorld === undefined || worldExporting !== undefined) return;
  const world = loadedWorld;
  const run = { cancelled: false };
  worldExporting = run;
  clearError();
  setLine(els.worldExportStatus, null);
  showWorldExport();
  try {
    const python = await ensureRenderer();
    if (!world.inPython) {
      python.loadWorld(world.filesJson);
      world.inPython = true;
    }
    const state = chosenState();
    const result = await exportWholeWorld(
      python.worldExport,
      {
        format,
        lang: lang(),
        players: els.players.checked,
        coherent: els.coherent.checked,
        content: contentArgument(els.content.value, versions?.latest ?? 1),
        state: state?.name,
      },
      {
        onProgress: sayWorldExport,
        yieldNow: () => new Promise((resolve) => setTimeout(resolve, 0)),
        now: () => performance.now(),
        cancelled: () => run.cancelled,
      }
    );
    if (result.status === 'cancelled') {
      sayLine(els.worldExportStatus, 'worldExportCancelled');
      return;
    }
    const stem = nameSlug(world.world.mapName || 'world');
    const scope = state === undefined ? '' : `-${nameSlug(state.name)}`;
    saveBlob(
      new Blob(result.zip.parts(), { type: 'application/zip' }),
      `${stem}${scope}-${format}.zip`
    );
    sayLine(els.worldExportStatus, result.skipped > 0 ? 'worldExportSkipped' : 'worldExportDone', {
      files: String(result.zip.count),
      skipped: String(result.skipped),
    });
  } catch (error) {
    setLine(els.worldExportStatus, null);
    fail(pythonMessage(error));
  } finally {
    worldExporting = undefined;
    showWorldExport();
  }
}

function fillWorldPicker(): void {
  fillWorldStates();
  fillWorldBurgs();
}

/** The burg the map pane is about: the one chosen in the list, else the report's. */
function paneBurgId(): number | undefined {
  return chosenBurgId() ?? worldRun?.burgId;
}

/** The map pane of a world: the burg's city map when it has one and it is asked, else the world. */
function showWorldPane(): void {
  const world = loadedWorld;
  const id = paneBurgId();
  const city = id === undefined ? undefined : world?.maps.get(id);
  const showCity = city !== undefined && worldView === 'city';
  els.mapView.hidden = city === undefined;
  els.viewWorld.setAttribute('aria-pressed', String(!showCity));
  els.viewCity.setAttribute('aria-pressed', String(showCity));
  if (world === undefined) {
    mapPane.message(t(lang(), 'worldMapNote'), 'worldMapNote');
  } else if (showCity) {
    drawCity(city);
  } else {
    const dot = world.dots.find((entry) => entry.id === id);
    const item = world.burgs.find((entry) => entry.id === id);
    mapPane.showWorld(
      {
        ...world.size,
        dots: world.dots,
        ...(world.image === undefined ? {} : { image: world.image }),
        ...(dot === undefined || item === undefined
          ? {}
          : { marker: { x: dot.x, y: dot.y, name: item.name } }),
      },
      lang()
    );
  }
}

/** Bring the burg of the pane to the middle of the world map (nothing on a city map). */
function centerBurg(): void {
  const id = paneBurgId();
  const dot = loadedWorld?.dots.find((entry) => entry.id === id);
  if (dot !== undefined) mapPane.centerOn(dot.x, dot.y);
}

/** A burg was chosen (in the list or on the world map): show it; the world stays as it is. */
function chooseBurg(): void {
  const id = chosenBurgId();
  if (loadedWorld === undefined || id === undefined) return;
  sayBurgMap(undefined);
  mapPane.setPlaces(new Map());
  worldView = loadedWorld.maps.has(id) ? 'city' : 'world';
  showWorldPane();
  centerBurg();
  window.clearTimeout(reportTimer);
  // once there is a report, it follows the burg
  if (worldRun !== undefined) reportTimer = window.setTimeout(() => showBurgReport(id), 200);
}

/** A click on the world map chooses the nearest burg the state filter shows. */
function pickBurg(x: number, y: number, unitsPerPixel: number): void {
  if (mode !== 'world' || loadedWorld === undefined) return;
  const stateId = chosenStateId();
  const allowed = filterBurgs(loadedWorld.burgs, stateId === undefined ? {} : { stateId });
  const id = nearestBurg(
    loadedWorld.dots,
    x,
    y,
    18 * unitsPerPixel,
    new Set(allowed.map((burg) => burg.id))
  );
  if (id === undefined) return;
  // the list must hold it: a search that leaves it out is cleared, and so is its cap
  const found = filterBurgs(loadedWorld.burgs, { query: els.worldSearch.value });
  if (!found.some((burg) => burg.id === id)) els.worldSearch.value = '';
  fillWorldBurgs();
  if (!Array.from(els.worldBurg.options).some((option) => option.value === String(id))) {
    els.worldSearch.value = String(id);
    fillWorldBurgs();
  }
  els.worldBurg.value = String(id);
  chooseBurg();
  syncShare();
}

/** The report of another burg of the loaded world, in place of the one shown. */
function showBurgReport(burgId: number): void {
  const item = loadedWorld?.burgs.find((entry) => entry.id === burgId);
  if (item === undefined || renderer === undefined || mode !== 'world') return;
  ticket++;
  clearError();
  worldRun = { burgId, stem: `${burgId}-${nameSlug(item.name)}` };
  lastRun = {
    name: item.name,
    population: item.people,
    group: item.group,
    extra: [item.stateName ?? ''],
  };
  updateSummary();
  try {
    showWorldReport();
  } catch (error) {
    fail(pythonMessage(error));
  }
}

/** Say what became of the city map the user loaded. */
function sayBurgMap(line: typeof burgMapLine): void {
  burgMapLine = line;
  const current = lang();
  els.burgMapStatus.classList.toggle('error', line?.kind === 'problem');
  els.burgMapStatus.textContent =
    line === undefined
      ? ''
      : line.kind === 'problem'
        ? `${t(current, 'burgMapFailed')}: ${errorText(current, line.detail)}`
        : line.file === undefined
          ? t(current, 'burgMapLoaded')
          : t(current, 'burgMapOtherName', { file: line.file, burg: line.burg ?? '' });
}

/** Read the watabou export of the report's burg: its map, its profile and a new report. */
async function loadBurgMap(file: File): Promise<void> {
  const world = loadedWorld;
  const burgId = worldRun?.burgId;
  const burg = world?.world.burgs.find((entry) => entry.id === burgId);
  if (world === undefined || burg === undefined) return;
  clearError();
  sayBurgMap(undefined);
  try {
    if (file.size > MAX_BYTES) throw new Error(`> ${MAX_BYTES / 1024 / 1024} MB`);
    const map = burgMap(world.world, burg, await file.text(), file.name);
    const filesJson = replaceProfile(world.filesJson, map.fileName, map.built.profileJson);
    const python = await ensureRenderer();
    if (loadedWorld !== world) return;
    if (!world.inPython) {
      python.loadWorld(world.filesJson);
      world.inPython = true;
    }
    python.setWorldProfile(map.fileName, map.built.profileJson);
    world.filesJson = filesJson;
    world.maps.set(burg.id, { profile: map.built });
    fillWorldBurgs();
    // the user may have gone on to another burg while this one was read
    if (worldRun?.burgId !== burg.id) return;
    worldView = 'city';
    showBurgReport(burg.id);
    sayBurgMap(
      map.otherName === undefined
        ? { kind: 'loaded' }
        : { kind: 'loaded', file: map.otherName, burg: map.built.profile.name }
    );
  } catch (error) {
    sayBurgMap({ kind: 'problem', detail: pythonMessage(error) });
  }
}

/** A file dropped on a world: a watabou export is the map of the report's burg. */
async function dropOnWorld(file: File): Promise<void> {
  if (worldRun !== undefined && /\.json$/i.test(file.name)) {
    if (looksLikeCityExport(await file.slice(0, 300).text())) {
      await loadBurgMap(file);
      return;
    }
  }
  await readWorldFile(file);
}

/** The warnings of the world's reader, in the page language. */
function showWorldNotes(): void {
  const notices = loadedWorld?.world.notices ?? [];
  els.worldNotes.replaceChildren(
    ...notices.map((entry) => {
      const item = document.createElement('li');
      item.textContent = noticeText(lang(), entry);
      return item;
    })
  );
  els.worldNotes.hidden = notices.length === 0;
}

/** Forget the loaded world and free its image. */
function dropWorld(): void {
  if (loadedWorld?.image !== undefined) URL.revokeObjectURL(loadedWorld.image);
  loadedWorld = undefined;
  worldRun = undefined;
  worldView = 'world';
  window.clearTimeout(reportTimer);
  sayBurgMap(undefined);
  mapPane.setPlaces(new Map());
}

function setMode(next: 'city' | 'world'): void {
  mode = next;
  document.body.dataset.mode = next;
  els.citySource.hidden = next !== 'city';
  els.worldSource.hidden = next !== 'world';
  for (const input of els.modes) input.checked = input.value === next;
  // the city fields are hidden in world mode; if they were empty (a kept choice or a link opened
  // straight in world mode) their `required` would stop the browser from submitting the form.
  // A disabled control is not validated, and its value stays.
  for (const input of [els.name, els.population, els.seed]) input.disabled = next === 'world';
  ticket++;
  clearError();
  say(null);
  setState('start');
  for (const button of Object.values(els.downloads)) button.disabled = true;
  els.worldLinkRow.hidden = true;
  // the other mode's report is gone with the pane
  built = undefined;
  worldRun = undefined;
  lastRun = undefined;
  window.clearTimeout(reportTimer);
  sayBurgMap(undefined);
  mapPane.setPlaces(new Map());
  els.mapView.hidden = true;
  if (next === 'world') {
    showWorldPane();
    centerBurg();
  } else if (shown !== undefined) {
    drawShown();
  } else {
    mapPane.message(t(lang(), 'placeholderMap'), 'placeholderMap');
  }
}

async function readWorldFile(file: File): Promise<void> {
  const mine = ++ticket;
  clearError();
  if (worldExporting !== undefined) worldExporting.cancelled = true; // it was the old world's
  dropWorld();
  showWorldPane();
  els.worldPicker.hidden = true;
  els.worldNotes.hidden = true;
  setState('start');
  sayWorld({ kind: 'step', step: { step: 'reading' } });
  await frame();
  try {
    const bytes = new Uint8Array(await file.arrayBuffer());
    if (mine !== ticket) return;
    const { world, filesJson, svg } = await loadWorldBytes(bytes, async (step) => {
      if (mine !== ticket) return;
      sayWorld({ kind: 'step', step });
      await frame();
    });
    if (mine !== ticket) return;
    const burgs = burgItems(world);
    const size = mapSize(world);
    const drawing = svg === undefined ? undefined : imageSvg(svg, size);
    loadedWorld = {
      world,
      filesJson,
      burgs,
      states: stateItems(burgs),
      inPython: false,
      size,
      dots: burgDots(world),
      maps: new Map(),
      ...(drawing === undefined
        ? {}
        : { image: URL.createObjectURL(new Blob([drawing], { type: 'image/svg+xml' })) }),
    };
    showWorldNotes();
    els.worldState.value = '';
    els.worldSearch.value = '';
    els.worldBurg.replaceChildren();
    fillWorldPicker();
    applyPendingBurg();
    els.worldPicker.hidden = false;
    showWorldPane();
    centerBurg();
    sayWorld({ kind: 'loaded' });
    // Python can start now, while the person looks for a burg
    void ensureRenderer().then(
      () => say(null),
      () => undefined
    );
  } catch (error) {
    if (mine !== ticket) return;
    if (error instanceof WorldFileError)
      sayWorld({ kind: 'problem', problem: error.problem, detail: error.detail });
    else sayWorld({ kind: 'problem', problem: 'unreadable', detail: errorMessage(error) });
  }
}

/** The page of the chosen burg, as `fantasy-lore world` writes it (the state when the scope asks). */
function renderWorld(format: Format): string {
  if (renderer === undefined || worldRun === undefined) throw new Error('nothing generated yet');
  const state = els.worldScope.checked ? chosenState() : undefined;
  return renderer.renderWorld(
    worldRun.burgId,
    format,
    lang(),
    els.players.checked,
    els.coherent.checked,
    contentArgument(els.content.value, versions?.latest ?? 1),
    state?.name
  );
}

/** The link of the burg's map beside its lore: a new tab, nothing fetched. */
function showWorldLink(): void {
  const burg = loadedWorld?.world.burgs.find((entry) => entry.id === worldRun?.burgId);
  const link = burg === undefined ? undefined : mapLinkOf(burg);
  els.worldLinkRow.hidden = false;
  if (link === undefined) {
    els.worldMapLink.hidden = true;
    els.worldMapLink.removeAttribute('href');
    els.worldLinkNote.textContent = t(lang(), 'worldNoLink');
    return;
  }
  const key = {
    city: 'worldOpenCity',
    village: 'worldOpenVillage',
    dwelling: 'worldOpenDwelling',
    custom: 'worldOpenCustom',
  } as const;
  els.worldMapLink.href = link.url;
  els.worldMapLink.textContent = t(lang(), key[link.kind]);
  els.worldMapLink.hidden = false;
  els.worldLinkNote.textContent = t(lang(), 'worldLinkHint');
}

function showWorldReport(): void {
  els.report.srcdoc = styleReport(worldReportView(renderWorld('html')));
  els.report.hidden = false;
  showWorldPane();
  mapPane.setPlaces(
    worldRun !== undefined && loadedWorld?.maps.has(worldRun.burgId) === true
      ? placesOfLore(renderWorld('json'))
      : new Map()
  );
  showWorldLink();
  for (const button of Object.values(els.downloads)) button.disabled = false;
}

async function generateWorld(): Promise<void> {
  const mine = ++ticket;
  clearError();
  if (loadedWorld === undefined) {
    fail('', 'worldNoWorld');
    return;
  }
  const burgId = chosenBurgId();
  const item = loadedWorld.burgs.find((entry) => entry.id === burgId);
  if (burgId === undefined || item === undefined) {
    fail('', 'worldNoBurgChosen');
    return;
  }
  const wasDone = document.body.dataset.state === 'done';
  els.generate.disabled = true;
  document.body.classList.add('busy');
  try {
    say('working');
    lastRun = {
      name: item.name,
      population: item.people,
      group: item.group,
      extra: [item.stateName ?? ''],
    };
    setEditing(false);
    setState(wasDone ? 'done' : 'busy');
    updateSummary();
    const python = await ensureRenderer();
    if (mine !== ticket) return;
    if (!loadedWorld.inPython) {
      python.loadWorld(loadedWorld.filesJson);
      loadedWorld.inPython = true;
    }
    window.clearTimeout(reportTimer);
    worldRun = { burgId, stem: `${burgId}-${nameSlug(item.name)}` };
    worldView = loadedWorld.maps.has(burgId) ? 'city' : 'world';
    showWorldReport();
    centerBurg();
    setState('done');
    say('ready');
  } catch (error) {
    if (mine !== ticket) return;
    setState(wasDone ? 'done' : 'start');
    if (wasDone) setEditing(true);
    fail(pythonMessage(error));
  } finally {
    els.generate.disabled = false;
    document.body.classList.remove('busy');
  }
}

// ---- the shareable link, the kept choice, printing ----

const SAMPLE_IDS: readonly string[] = SAMPLES.map((sample) => sample.id);
const shareContext = { samples: SAMPLE_IDS };

/** True while the page restores a link or the kept choice: nothing is written meanwhile. */
let restoring = true;
/** The burg and state of a world link, until the person has chosen the world file. */
let pendingBurg: { burg?: number; state?: string } | undefined;

function checkedSample(): string | undefined {
  return els.samples.querySelector<HTMLInputElement>('input:checked')?.value;
}

/** What the page shows now, as the settings a link carries (never a map or a world file). */
function currentSettings(): ShareSettings {
  const out: ShareSettings = { lang: lang() };
  if (els.players.checked) out.players = true;
  if (els.coherent.checked) out.coherent = true;
  const lore = pendingContent ?? els.content.value;
  if (/^\d+$/.test(lore)) out.lore = Number(lore);
  if (mode === 'world') {
    out.mode = 'world';
    const burg = chosenBurgId();
    if (burg !== undefined) out.burg = burg;
    const state = chosenState();
    if (state !== undefined) out.state = state.name;
    return out;
  }
  const sample = SAMPLES.find((entry) => entry.id === checkedSample());
  if (sample !== undefined) out.sample = sample.id;
  const seed = integerOf(els.seed);
  if (Number.isSafeInteger(seed)) out.seed = seed;
  const name = els.name.value.trim();
  if (name !== '' && name !== sample?.label) out.name = name;
  const population = integerOf(els.population);
  if (Number.isSafeInteger(population) && population >= 1 && population !== sample?.population) {
    out.population = population;
  }
  if (urlReading !== undefined) out.url = urlReading.parsed.url;
  return out;
}

/** Write the choice into the hash (replacing the history entry) and keep it in the browser. */
function syncShare(): void {
  if (restoring) return;
  const settings = currentSettings();
  const text = encodeSettings(settings);
  history.replaceState(
    null,
    '',
    `${location.pathname}${location.search}${text === '' ? '' : `#${text}`}`
  );
  saveStored(storage(), settings);
}

function storage(): Storage | undefined {
  try {
    return window.localStorage;
  } catch {
    return undefined;
  }
}

function saidShare(key: MessageKey | null): void {
  sayLine(els.shareStatus, key);
}

/** Show the link in a field, selected, so that Ctrl+C copies it. */
function selectLink(text: string): boolean {
  els.shareLink.hidden = false;
  els.shareLink.value = text;
  els.shareLink.focus();
  els.shareLink.select();
  try {
    document.execCommand('copy');
  } catch {
    // the selection is what counts
  }
  return true;
}

async function copyLink(): Promise<void> {
  syncShare();
  const writeText = navigator.clipboard?.writeText.bind(navigator.clipboard);
  const result = await copyText(location.href, {
    ...(writeText === undefined ? {} : { writeText }),
    select: selectLink,
  });
  if (result === 'copied') els.shareLink.hidden = true;
  saidShare(
    result === 'copied' ? 'shareCopied' : result === 'selected' ? 'shareSelected' : 'shareFailed'
  );
}

function resetChoices(): void {
  clearStored(storage());
  history.replaceState(null, '', `${location.pathname}${location.search}`);
  location.reload();
}

/** A world link names a burg and a state; the world file is the person's, so they wait for it. */
function applyPendingBurg(): void {
  const wanted = pendingBurg;
  pendingBurg = undefined;
  if (wanted === undefined || loadedWorld === undefined) return;
  const state = loadedWorld.states.find((entry) => entry.name === wanted.state);
  if (state !== undefined) els.worldState.value = String(state.id);
  fillWorldBurgs();
  if (wanted.burg !== undefined && loadedWorld.burgs.some((burg) => burg.id === wanted.burg)) {
    els.worldBurg.value = String(wanted.burg);
  }
  syncShare();
}

/** Put the settings of a link (or the kept choice) into the form. The map-dependent ones come later. */
function applySettings(settings: ShareSettings): void {
  if (settings.lang !== undefined) els.lang.value = settings.lang;
  els.players.checked = settings.players === true;
  els.coherent.checked = settings.coherent === true;
  if (settings.lore !== undefined) pendingContent = String(settings.lore);
  applyLanguage();
}

/** The city part of a link, once the map it names is loaded: the numbers, the name, the URL. */
function applyCitySettings(settings: ShareSettings): void {
  if (settings.url !== undefined) {
    els.url.value = settings.url;
    readUrlField();
  }
  if (settings.name !== undefined) els.name.value = settings.name;
  if (settings.population !== undefined) els.population.value = String(settings.population);
  if (settings.seed !== undefined) els.seed.value = String(settings.seed);
  previewMap(true);
}

function shareNote(key: MessageKey | null): void {
  els.shareNote.hidden = key === null;
  sayLine(els.shareNote, key);
}

/** Open the page the way the link (or, with none, the last choice) says. */
async function restoreChoices(): Promise<void> {
  const fromLink = decodeSettings(location.hash, shareContext);
  const linked = hasSettings(fromLink);
  const settings = linked ? fromLink : loadStored(storage(), shareContext);
  if (hasSettings(settings)) applySettings(settings);
  if (settings.mode === 'world') {
    pendingBurg = {
      ...(settings.burg !== undefined ? { burg: settings.burg } : {}),
      ...(settings.state !== undefined ? { state: settings.state } : {}),
    };
    setMode('world');
    shareNote('shareNeedWorld');
    return;
  }
  // a sample is already drawn: the first view is a city, not an empty box
  const first = settings.sample ?? SAMPLES[0]?.id;
  if (first !== undefined) await loadSample(first);
  if (!hasSettings(settings)) return;
  applyCitySettings(settings);
  // a link to a bundled map makes the same settlement at once; any other link has no map
  if (linked && settings.sample !== undefined) {
    restoring = false;
    await generate();
  } else if (settings.sample === undefined) {
    shareNote('shareNeedMap');
  }
}

/** Print: the report is put on the sheet just before the browser prints (see printSheet.ts). */
function listenToPrint(): void {
  window.addEventListener('beforeprint', () => {
    const done = document.body.dataset.state === 'done';
    // the sheet has the map the pane shows
    buildPrintSheet(els.map, done ? els.report.srcdoc : '', true);
  });
  window.addEventListener('afterprint', removePrintSheet);
  els.print.addEventListener('click', () => window.print());
}

function start(): void {
  fillSamples();
  els.lang.value = (navigator.language || 'en').toLowerCase().startsWith('es') ? 'es' : 'en';
  if (!LANGS.includes(lang())) els.lang.value = 'en';
  applyLanguage();
  setState('start');
  setMode('city');

  els.form.addEventListener('submit', (event) => {
    event.preventDefault();
    void (mode === 'world' ? generateWorld() : generate());
  });
  for (const input of els.modes) {
    input.addEventListener('change', () => {
      if (input.checked) setMode(input.value === 'world' ? 'world' : 'city');
    });
  }
  els.worldFile.addEventListener('change', () => {
    const file = els.worldFile.files?.[0];
    if (file !== undefined) void readWorldFile(file);
  });
  els.worldState.addEventListener('change', fillWorldBurgs);
  els.worldSearch.addEventListener('input', fillWorldBurgs);
  els.worldBurg.addEventListener('change', chooseBurg);
  mapPane.onPick(pickBurg);
  els.burgMapFile.addEventListener('change', () => {
    const file = els.burgMapFile.files?.[0];
    // so that the same file can be chosen again
    if (file !== undefined) void loadBurgMap(file).then(() => (els.burgMapFile.value = ''));
  });
  for (const [button, view] of [
    [els.viewWorld, 'world'],
    [els.viewCity, 'city'],
  ] as const) {
    button.addEventListener('click', () => {
      worldView = view;
      showWorldPane();
    });
  }
  els.edit.addEventListener('click', () => {
    setEditing(!isEditing());
    if (isEditing()) els.name.focus();
  });
  els.file.addEventListener('change', () => {
    const file = els.file.files?.[0];
    if (file !== undefined) void readFile(file);
  });
  els.url.addEventListener('input', readUrlField);
  els.fetchWatabou.addEventListener('click', fetchFromWatabou);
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
  for (const format of ['obsidian', 'foundry'] as const) {
    els.downloads[format].addEventListener('click', () => download(format));
    els.worldDl[format].addEventListener('click', () => void downloadWholeWorld(format));
  }
  els.worldDl.cancel.addEventListener('click', () => {
    if (worldExporting !== undefined) worldExporting.cancelled = true;
  });

  // drag and drop anywhere on the page
  window.addEventListener('dragover', (event) => event.preventDefault());
  window.addEventListener('drop', (event) => {
    event.preventDefault();
    const file = event.dataTransfer?.files[0];
    if (file === undefined) return;
    void (mode === 'world' ? dropOnWorld(file) : readFile(file));
  });

  // the list of versions comes from Python: start it now, Generate waits for the same promise
  loadRenderer().then(adopt, () => undefined);

  // the link and the kept choice: write them once the page has read them
  els.form.addEventListener('input', syncShare);
  els.form.addEventListener('change', syncShare);
  els.copyLink.addEventListener('click', () => void copyLink());
  els.resetLink.addEventListener('click', resetChoices);
  listenToPrint();
  void restoreChoices().finally(() => {
    restoring = false;
  });
}

start();
