/**
 * The page's side of the watabou bridge: a userscript running in watabou's tab posts the JSON
 * export to this page (see docs/WATABOU_BRIDGE_STUDY.md). The page trusts a message only from
 * watabou's origin, only from the tab it opened, and only with the shape below.
 */

export const WATABOU_ORIGIN = 'https://watabou.github.io';
export const MESSAGE_TYPE = 'fantasy-society/watabou-json';
export const MESSAGE_VERSION = 1;
/** The largest text accepted: 20 MB (the same cap as the userscript). */
export const MAX_BYTES = 20 * 1024 * 1024;
export const TIMEOUT_MS = 60_000;

/** The name of the tab (`window.open`): it tells the userscript to act and where to answer. */
export function bridgeWindowName(origin: string): string {
  return `fantasy-society-bridge|${origin}`;
}

export interface BridgeMessage {
  /** The text of the export. */
  text: string;
  /** The file name watabou gave the download (may be empty). */
  name: string;
}

export interface MessageLike {
  origin: string;
  source: unknown;
  data: unknown;
}

/** The export a message carries, or undefined when the message is not a valid one from `opened`. */
export function acceptMessage(event: MessageLike, opened: unknown): BridgeMessage | undefined {
  if (event.origin !== WATABOU_ORIGIN) return undefined;
  if (opened === null || opened === undefined || event.source !== opened) return undefined;
  const data = event.data;
  if (typeof data !== 'object' || data === null) return undefined;
  const { type, version, text, name } = data as Record<string, unknown>;
  if (type !== MESSAGE_TYPE || version !== MESSAGE_VERSION) return undefined;
  if (typeof text !== 'string' || text.length === 0 || text.length > MAX_BYTES) return undefined;
  return { text, name: typeof name === 'string' ? name : '' };
}

/** What the bridge needs from the browser, so a test can give it fakes. */
export interface BridgeEnv {
  origin: string;
  open(url: string, name: string): unknown;
  addListener(listener: (event: MessageLike) => void): void;
  removeListener(listener: (event: MessageLike) => void): void;
  setTimer(callback: () => void, ms: number): unknown;
  clearTimer(timer: unknown): void;
}

export interface BridgeHandlers {
  onMessage(message: BridgeMessage): void;
  /** No valid answer in `TIMEOUT_MS`, or the tab could not be opened. */
  onTimeout(): void;
}

/** Open `url` for the userscript and wait for its answer; returns a function that stops waiting. */
export function startBridge(url: string, env: BridgeEnv, handlers: BridgeHandlers): () => void {
  const opened = env.open(url, bridgeWindowName(env.origin));
  if (opened === null || opened === undefined) {
    // a blocked pop-up: nothing to wait for
    handlers.onTimeout();
    return () => undefined;
  }
  const stop = (): void => {
    env.removeListener(listener);
    env.clearTimer(timer);
  };
  const listener = (event: MessageLike): void => {
    const message = acceptMessage(event, opened);
    if (message === undefined) return;
    stop();
    handlers.onMessage(message);
  };
  env.addListener(listener);
  const timer = env.setTimer(() => {
    stop();
    handlers.onTimeout();
  }, TIMEOUT_MS);
  return stop;
}
