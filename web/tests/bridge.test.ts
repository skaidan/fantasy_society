import {
  acceptMessage,
  bridgeWindowName,
  MAX_BYTES,
  MESSAGE_TYPE,
  startBridge,
  TIMEOUT_MS,
  WATABOU_ORIGIN,
  type BridgeEnv,
  type MessageLike,
} from '../src/bridge';

const OPENED = { tab: 1 };
const good = (extra: Record<string, unknown> = {}): MessageLike => ({
  origin: WATABOU_ORIGIN,
  source: OPENED,
  data: { type: MESSAGE_TYPE, version: 1, url: 'u', name: 'x.json', text: '{"a":1}', ...extra },
});

describe('acceptMessage', () => {
  it('accepts a well-formed message from the opened tab', () => {
    expect(acceptMessage(good(), OPENED)).toEqual({ text: '{"a":1}', name: 'x.json' });
  });

  it('refuses another origin, another source or no opened tab', () => {
    expect(acceptMessage({ ...good(), origin: 'https://evil.example' }, OPENED)).toBeUndefined();
    expect(
      acceptMessage({ ...good(), origin: 'http://watabou.github.io' }, OPENED)
    ).toBeUndefined();
    expect(acceptMessage({ ...good(), source: {} }, OPENED)).toBeUndefined();
    expect(acceptMessage(good(), null)).toBeUndefined();
    expect(acceptMessage({ ...good(), source: null }, null)).toBeUndefined();
  });

  it('refuses a wrong type, version, text or data', () => {
    expect(acceptMessage(good({ type: 'other' }), OPENED)).toBeUndefined();
    expect(acceptMessage(good({ version: 2 }), OPENED)).toBeUndefined();
    expect(acceptMessage(good({ text: 5 }), OPENED)).toBeUndefined();
    expect(acceptMessage(good({ text: '' }), OPENED)).toBeUndefined();
    expect(acceptMessage({ ...good(), data: 'text' }, OPENED)).toBeUndefined();
    expect(acceptMessage({ ...good(), data: null }, OPENED)).toBeUndefined();
  });

  it('refuses a text over the cap and takes one at the cap', () => {
    expect(acceptMessage(good({ text: 'x'.repeat(MAX_BYTES + 1) }), OPENED)).toBeUndefined();
    expect(acceptMessage(good({ text: 'x'.repeat(MAX_BYTES) }), OPENED)?.text).toHaveLength(
      MAX_BYTES
    );
  });

  it('gives an empty name when the name is not a string', () => {
    expect(acceptMessage(good({ name: 3 }), OPENED)?.name).toBe('');
  });
});

function fakeEnv(opened: unknown = OPENED) {
  const listeners = new Set<(event: MessageLike) => void>();
  const timers: Array<{ callback: () => void; ms: number; cleared: boolean }> = [];
  const opens: Array<[string, string]> = [];
  const env: BridgeEnv = {
    origin: 'http://localhost:8000',
    open: (url, name) => {
      opens.push([url, name]);
      return opened;
    },
    addListener: (l) => listeners.add(l),
    removeListener: (l) => listeners.delete(l),
    setTimer: (callback, ms) => {
      const timer = { callback, ms, cleared: false };
      timers.push(timer);
      return timer;
    },
    clearTimer: (timer) => {
      (timer as { cleared: boolean }).cleared = true;
    },
  };
  const send = (event: MessageLike): void => listeners.forEach((l) => l(event));
  return { env, listeners, timers, opens, send };
}

describe('startBridge', () => {
  it('opens the url with the window name that carries the origin', () => {
    const fake = fakeEnv();
    startBridge('https://watabou.github.io/city-generator/?export=json', fake.env, {
      onMessage: jest.fn(),
      onTimeout: jest.fn(),
    });
    expect(fake.opens).toEqual([
      [
        'https://watabou.github.io/city-generator/?export=json',
        'fantasy-society-bridge|http://localhost:8000',
      ],
    ]);
    expect(bridgeWindowName('http://localhost:8000')).toBe(fake.opens[0]?.[1]);
  });

  it('hands an accepted text on and stops listening and waiting', () => {
    const fake = fakeEnv();
    const onMessage = jest.fn();
    const onTimeout = jest.fn();
    startBridge('u', fake.env, { onMessage, onTimeout });
    fake.send({ ...good(), origin: 'https://evil.example' });
    expect(onMessage).not.toHaveBeenCalled();
    fake.send(good());
    expect(onMessage).toHaveBeenCalledWith({ text: '{"a":1}', name: 'x.json' });
    expect(fake.listeners.size).toBe(0);
    expect(fake.timers[0]?.cleared).toBe(true);
    fake.send(good());
    expect(onMessage).toHaveBeenCalledTimes(1);
    expect(onTimeout).not.toHaveBeenCalled();
  });

  it('times out after 60 s without a valid answer', () => {
    const fake = fakeEnv();
    const onMessage = jest.fn();
    const onTimeout = jest.fn();
    startBridge('u', fake.env, { onMessage, onTimeout });
    expect(fake.timers[0]?.ms).toBe(TIMEOUT_MS);
    expect(TIMEOUT_MS).toBe(60_000);
    fake.timers[0]?.callback();
    expect(onTimeout).toHaveBeenCalledTimes(1);
    expect(fake.listeners.size).toBe(0);
  });

  it('reports at once when the tab could not be opened', () => {
    const fake = fakeEnv(null);
    const onTimeout = jest.fn();
    startBridge('u', fake.env, { onMessage: jest.fn(), onTimeout });
    expect(onTimeout).toHaveBeenCalledTimes(1);
    expect(fake.listeners.size).toBe(0);
    expect(fake.timers).toHaveLength(0);
  });

  it('can be stopped by the caller', () => {
    const fake = fakeEnv();
    const stop = startBridge('u', fake.env, { onMessage: jest.fn(), onTimeout: jest.fn() });
    stop();
    expect(fake.listeners.size).toBe(0);
    expect(fake.timers[0]?.cleared).toBe(true);
  });
});
