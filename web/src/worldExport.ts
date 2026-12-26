/**
 * A whole world (or one state of it) as an Obsidian vault or a Foundry journal, made in steps.
 *
 * Python makes the files a few steps at a time (`start_world_export` / `step_world_export`); this
 * module takes the steps, gives the page's event loop a turn between them (so the page stays alive,
 * shows its progress and can be cancelled) and puts the files of each step into a zip as they
 * arrive, so the text of the world is never all held at once.
 */

import { ZipBuilder } from './zip';

/** What one call of `step_world_export` says. */
export interface WorldStep {
  /** The files that these steps made, `{relative path: text}`. */
  files: Record<string, string>;
  phase: 'generating' | 'writing' | 'index';
  /** The town just done and how many there are in the phase. */
  number: number;
  total: number;
  finished: boolean;
  written: number;
  skipped: number;
  /** The burgs that could not be made (the command's `Error:` lines). */
  messages: string[];
}

/** The Python side of a whole-world export (a fake in the tests). */
export interface WorldExportEngine {
  /** Begin; throws with the command's message (a state with no burg, a content version...). */
  start(
    format: string,
    lang: string,
    players: boolean,
    coherent: boolean,
    content: number | undefined,
    state: string | undefined
  ): void;
  /** Take up to `count` steps. */
  step(count: number): WorldStep;
  /** Drop the export that is running. */
  cancel(): void;
}

export interface WorldExportOptions {
  format: 'obsidian' | 'foundry';
  lang: string;
  players: boolean;
  coherent: boolean;
  content?: number;
  /** The command's `--state`; `undefined` is the whole world. */
  state?: string;
}

export interface WorldExportHooks {
  /** Called after each turn of steps. */
  onProgress(step: WorldStep): void;
  /** Give the event loop a turn (a frame or a timer). */
  yieldNow(): Promise<void>;
  /** The time in milliseconds. */
  now(): number;
  /** True once the user cancelled; checked between turns. */
  cancelled(): boolean;
}

export type WorldExportResult =
  | { status: 'done'; zip: ZipBuilder; skipped: number; messages: string[] }
  | { status: 'cancelled' };

/** How long a turn of steps may take before the page gets the event loop back. */
export const TURN_MS = 40;

/**
 * Run the export. Steps are taken one at a time until a turn has used `TURN_MS`, then the page is
 * given a turn. The files go into the zip as they come. Cancelling (or an error) drops the export
 * on the Python side. Resolves with the zip, or with `cancelled`; rejects with Python's error.
 */
export async function exportWholeWorld(
  engine: WorldExportEngine,
  options: WorldExportOptions,
  hooks: WorldExportHooks
): Promise<WorldExportResult> {
  engine.start(
    options.format,
    options.lang,
    options.players,
    options.coherent,
    options.content,
    options.state
  );
  const zip = new ZipBuilder();
  const messages: string[] = [];
  try {
    for (;;) {
      if (hooks.cancelled()) {
        engine.cancel();
        return { status: 'cancelled' };
      }
      const turnStart = hooks.now();
      let step: WorldStep;
      do {
        step = engine.step(1);
        zip.add(step.files);
        messages.push(...step.messages);
        if (step.finished) {
          hooks.onProgress(step);
          return { status: 'done', zip, skipped: step.skipped, messages };
        }
      } while (hooks.now() - turnStart < TURN_MS);
      hooks.onProgress(step);
      await hooks.yieldNow();
    }
  } catch (error) {
    engine.cancel();
    throw error;
  }
}
