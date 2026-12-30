/** Python in the page: Pyodide runs the `fantasy_lore` package, which is read from a zip. */

import { parseContentVersions, type ContentVersions } from './contentVersion';
import { errorMessage } from './lib';
import type { WorldExportEngine, WorldStep } from './worldExport';
import { PACKAGE_DIR, PACKAGE_ZIP, PYODIDE_BASE_URL } from './config';

/** The part of Pyodide that the page uses. */
interface PyodideApi {
  unpackArchive(data: ArrayBuffer, format: string, options?: { extractDir?: string }): void;
  runPython(code: string): unknown;
  pyimport(name: string): {
    render(...args: unknown[]): string;
    content_versions(): string;
    load_world(filesJson: string): number;
    set_world_profile(name: string, profileJson: string): void;
    render_world(...args: unknown[]): string;
    export_files(...args: unknown[]): string;
    export_world_files(...args: unknown[]): string;
    start_world_export(...args: unknown[]): void;
    step_world_export(count: number): string;
    cancel_world_export(): void;
  };
}

interface PyodideModule {
  loadPyodide(options: { indexURL: string }): Promise<PyodideApi>;
}

export interface Renderer {
  /** What `fantasy-lore generate --profile - --format F --lang L [--players] [--coherent]` prints. */
  render(
    profileJson: string,
    format: string,
    lang: string,
    players: boolean,
    coherent: boolean,
    /** `--content N`; `undefined` is the command's default, the latest version. */
    content?: number
  ): string;
  /** The content versions and what each added (`fantasy_lore.web.content_versions`). */
  contentVersions(): ContentVersions;
  /** Keep the profile files of a world (`fantasy_lore.web.load_world`); how many were read. */
  loadWorld(filesJson: string): number;
  /** Replace the profile of one burg of the loaded world (`fantasy_lore.web.set_world_profile`). */
  setWorldProfile(name: string, profileJson: string): void;
  /**
   * The page that `fantasy-lore world DIR --output OUT [--state S]` writes for a burg of the
   * loaded world, with its ties and its nearby burgs.
   */
  renderWorld(
    burgId: number,
    format: string,
    lang: string,
    players: boolean,
    coherent: boolean,
    content?: number,
    state?: string
  ): string;
  /**
   * The files `fantasy-lore generate --profile - --format obsidian|foundry --output DIR` writes
   * (`fantasy_lore.web.export_files`), as `{path: text}`; `lang` may be `both`.
   */
  exportFiles(
    profileJson: string,
    format: TreeFormat,
    lang: string,
    players: boolean,
    coherent: boolean,
    content?: number
  ): Record<string, string>;
  /**
   * The notes of a burg of the loaded world as one settlement (`export_world_files`): its ties
   * with other towns are text, not links.
   */
  exportWorldFiles(
    burgId: number,
    format: TreeFormat,
    lang: string,
    players: boolean,
    coherent: boolean,
    content?: number,
    state?: string
  ): Record<string, string>;
  /**
   * A whole world, or one state, as a vault or a journal, in steps
   * (`fantasy_lore.web.start_world_export` and its steps; the world must be loaded).
   */
  worldExport: WorldExportEngine;
}

/** The two folder formats: an Obsidian vault and a Foundry VTT journal. */
export type TreeFormat = 'obsidian' | 'foundry';

/** Python's error text reduced to the message the command line would print. */
export function pythonMessage(error: unknown): string {
  const text = errorMessage(error);
  const lines = text.split('\n').filter((line) => line.trim() !== '');
  const last = lines[lines.length - 1] ?? text;
  return last.replace(/^[\w.]*(Error|Exception):\s*/, '');
}

function parseFiles(json: string): Record<string, string> {
  return JSON.parse(json) as Record<string, string>;
}

let loading: Promise<Renderer> | undefined;

/** Start Python once; later calls get the same promise. A failure can be tried again. */
export function loadRenderer(): Promise<Renderer> {
  loading ??= start().catch((error: unknown) => {
    loading = undefined;
    throw error;
  });
  return loading;
}

async function start(): Promise<Renderer> {
  // The URL is a variable on purpose: the bundler leaves this import to the browser.
  const url = `${PYODIDE_BASE_URL}pyodide.mjs`;
  const pyodideModule = (await import(/* webpackIgnore: true */ url)) as PyodideModule;
  const [pyodide, zip] = await Promise.all([
    pyodideModule.loadPyodide({ indexURL: PYODIDE_BASE_URL }),
    fetch(PACKAGE_ZIP).then((response) => {
      if (!response.ok) throw new Error(`${PACKAGE_ZIP}: HTTP ${response.status}`);
      return response.arrayBuffer();
    }),
  ]);
  pyodide.unpackArchive(zip, 'zip', { extractDir: PACKAGE_DIR });
  pyodide.runPython(
    `import sys\nif ${JSON.stringify(PACKAGE_DIR)} not in sys.path:\n    sys.path.insert(0, ${JSON.stringify(PACKAGE_DIR)})`
  );
  const bridge = pyodide.pyimport('fantasy_lore.web');
  return {
    render: (profileJson, format, lang, players, coherent, content) =>
      bridge.render(profileJson, format, lang, players, coherent, content),
    contentVersions: () => parseContentVersions(bridge.content_versions()),
    loadWorld: (filesJson) => bridge.load_world(filesJson),
    setWorldProfile: (name, profileJson) => bridge.set_world_profile(name, profileJson),
    renderWorld: (burgId, format, lang, players, coherent, content, state) =>
      bridge.render_world(burgId, format, lang, players, coherent, content, state),
    exportFiles: (profileJson, format, lang, players, coherent, content) =>
      parseFiles(bridge.export_files(profileJson, format, lang, players, coherent, content)),
    exportWorldFiles: (burgId, format, lang, players, coherent, content, state) =>
      parseFiles(
        bridge.export_world_files(burgId, format, lang, players, coherent, content, state)
      ),
    worldExport: {
      start: (format, lang, players, coherent, content, state) =>
        bridge.start_world_export(format, lang, players, coherent, content, state),
      step: (count) => JSON.parse(bridge.step_world_export(count)) as WorldStep,
      cancel: () => bridge.cancel_world_export(),
    },
  };
}
