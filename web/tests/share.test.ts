import { readFileSync } from 'fs';
import { join } from 'path';
import {
  STORAGE_KEY,
  clearStored,
  copyText,
  decodeSettings,
  encodeSettings,
  hasSettings,
  loadStored,
  saveStored,
  type SettingsStore,
  type ShareContext,
  type ShareSettings,
} from '../src/share';

const context: ShareContext = {
  samples: ['underhill', 'moonlight'],
  acceptUrl: (text) => text.startsWith('https://watabou.github.io/city-generator/?'),
};

function memoryStore(initial: Record<string, string> = {}): SettingsStore & {
  data: Record<string, string>;
} {
  const data = { ...initial };
  return {
    data,
    getItem: (key) => (key in data ? (data[key] as string) : null),
    setItem: (key, value) => {
      data[key] = value;
    },
    removeItem: (key) => {
      delete data[key];
    },
  };
}

describe('the hash of a link', () => {
  it('is short and readable', () => {
    const text = encodeSettings({ sample: 'underhill', seed: 1234, lang: 'es' });
    expect(text).toBe('sample=underhill&seed=1234&lang=es');
  });

  it('round trips every setting', () => {
    const settings: ShareSettings = {
      sample: 'moonlight',
      seed: -42,
      name: 'Puerto & Niebla = 100%',
      population: 2500,
      lang: 'en',
      players: true,
      coherent: true,
      url: 'https://watabou.github.io/city-generator/?size=30&seed=5&name=A%20B',
    };
    expect(decodeSettings(`#${encodeSettings(settings)}`, context)).toEqual(settings);
  });

  it('round trips a world', () => {
    const settings: ShareSettings = {
      mode: 'world',
      burg: 12,
      state: 'Reino de Ñandú',
      lang: 'es',
    };
    expect(decodeSettings(encodeSettings(settings), context)).toEqual(settings);
  });

  it('opens a link made when the lore had versions, ignoring the parameter', () => {
    expect(decodeSettings('#seed=5&lore=18&lang=es', context)).toEqual({ seed: 5, lang: 'es' });
  });

  it('writes nothing for nothing and leaves false options out', () => {
    expect(encodeSettings({})).toBe('');
    expect(encodeSettings({ players: false, coherent: false })).toBe('');
    expect(hasSettings(decodeSettings('', context))).toBe(false);
    expect(hasSettings(decodeSettings('#', context))).toBe(false);
  });

  it('ignores unknown keys, repeated keys and broken pairs', () => {
    const got = decodeSettings(
      '#x=1&seed=5&seed=6&&=3&lang&__proto__=1&constructor=2&lang=es',
      context
    );
    expect(got).toEqual({ seed: 5, lang: 'es' });
    expect(Object.getPrototypeOf(got)).toBe(Object.prototype);
  });

  it('ignores values that are not valid, key by key', () => {
    const bad = [
      'seed=12.5',
      'seed=1e3',
      'seed=+4',
      'seed=99999999999999999999',
      'seed=abc',
      'pop=0',
      'pop=-3',
      'pop=2000000000',
      'lang=fr',
      'lang=ES',
      'players=yes',
      'coherent=true',
      'mode=city',
      'sample=nowhere',
      'sample=../../x',
      'burg=1.5',
      'burg=-1',
      'name=',
      `name=${'a'.repeat(81)}`,
      'name=line%0Abreak',
      'state=%00',
      'url=https%3A%2F%2Fexample.com%2F',
      'url=javascript%3Aalert(1)',
      'seed=%E0%A4%A',
    ];
    for (const pair of bad) expect(decodeSettings(pair, context)).toEqual({});
  });

  it('keeps the good pairs when a neighbour is bad', () => {
    expect(decodeSettings('seed=oops&lang=es&pop=300', context)).toEqual({
      lang: 'es',
      population: 300,
    });
  });

  it('takes a watabou URL only when the parser accepts it', () => {
    const real = decodeSettings(
      `url=${encodeURIComponent('https://watabou.github.io/city-generator/?size=20&seed=3')}`,
      { samples: [] }
    );
    // the library's own parser (no custom check) accepts a real address and refuses others
    expect(real.url).toBe('https://watabou.github.io/city-generator/?size=20&seed=3');
    expect(
      decodeSettings('url=https%3A%2F%2Fevil.example%2F%3Fsize%3D20', { samples: [] }).url
    ).toBeUndefined();
  });

  it('keeps a hostile value as plain text, never as markup or code', () => {
    const hostile = '<img src=x onerror=alert(1)>"\'`${1+1}';
    const text = encodeSettings({ name: hostile, state: hostile });
    expect(text).not.toMatch(/[<>"`]/);
    const got = decodeSettings(text, context);
    // the value is a string a field will show as text; the decoder never evaluates or splits it
    expect(got.name).toBe(hostile);
    expect(typeof got.name).toBe('string');
    expect(Object.keys(got).sort()).toEqual(['name', 'state']);
  });

  it('survives an extreme hash without throwing', () => {
    const long = `seed=1&${'a=b&'.repeat(50_000)}%`;
    expect(decodeSettings(long, context)).toEqual({ seed: 1 });
    expect(() => decodeSettings('%%%&=&=&=', context)).not.toThrow();
  });
});

describe('the kept choice', () => {
  it('restores what was saved', () => {
    const store = memoryStore();
    saveStored(store, { sample: 'underhill', lang: 'es', players: true });
    expect(store.data[STORAGE_KEY]).toBe('sample=underhill&lang=es&players=1');
    expect(loadStored(store, context)).toEqual({ sample: 'underhill', lang: 'es', players: true });
  });

  it('reads a kept value as strictly as a hash', () => {
    const store = memoryStore({ [STORAGE_KEY]: 'seed=zzz&lang=fr&sample=underhill&x=1' });
    expect(loadStored(store, context)).toEqual({ sample: 'underhill' });
  });

  it('gives nothing without a store, with an empty one or with one that throws', () => {
    expect(loadStored(undefined, context)).toEqual({});
    expect(loadStored(memoryStore(), context)).toEqual({});
    const broken: SettingsStore = {
      getItem: () => {
        throw new Error('blocked');
      },
      setItem: () => {
        throw new Error('full');
      },
      removeItem: () => {
        throw new Error('blocked');
      },
    };
    expect(loadStored(broken, context)).toEqual({});
    expect(() => saveStored(broken, { lang: 'en' })).not.toThrow();
    expect(() => clearStored(broken)).not.toThrow();
  });

  it('clears on reset, and saving nothing removes the entry', () => {
    const store = memoryStore();
    saveStored(store, { lang: 'en' });
    clearStored(store);
    expect(store.data).toEqual({});
    saveStored(store, { lang: 'en' });
    saveStored(store, {});
    expect(store.data).toEqual({});
  });

  it('keeps settings only: no key of the saved text is a map or a world', () => {
    const store = memoryStore();
    saveStored(store, {
      sample: 'moonlight',
      seed: 1,
      name: 'A',
      population: 5,
      lang: 'en',
      url: 'https://watabou.github.io/city-generator/?size=1',
    });
    const keys = (store.data[STORAGE_KEY] ?? '').split('&').map((pair) => pair.split('=')[0]);
    expect(keys).toEqual(['sample', 'seed', 'name', 'pop', 'lang', 'url']);
    expect((store.data[STORAGE_KEY] ?? '').length).toBeLessThan(300);
  });
});

describe('copying the link', () => {
  it('copies with the Clipboard API', async () => {
    const written: string[] = [];
    const select = jest.fn(() => true);
    const result = await copyText('https://x/#a=1', {
      writeText: async (text) => {
        written.push(text);
      },
      select,
    });
    expect(result).toBe('copied');
    expect(written).toEqual(['https://x/#a=1']);
    expect(select).not.toHaveBeenCalled();
  });

  it('selects the text when the API is missing', async () => {
    const select = jest.fn(() => true);
    expect(await copyText('link', { select })).toBe('selected');
    expect(select).toHaveBeenCalledWith('link');
  });

  it('selects the text when the API refuses', async () => {
    const select = jest.fn(() => true);
    const result = await copyText('link', {
      writeText: () => Promise.reject(new Error('NotAllowedError')),
      select,
    });
    expect(result).toBe('selected');
    expect(select).toHaveBeenCalledTimes(1);
  });

  it('says it failed when nothing can be selected', async () => {
    expect(await copyText('link', { select: () => false })).toBe('failed');
    expect(
      await copyText('link', {
        select: () => {
          throw new Error('no document');
        },
      })
    ).toBe('failed');
  });
});

describe('where a link value can go', () => {
  it('is never written as markup or evaluated by the code that reads the link', () => {
    for (const file of ['main.ts', 'share.ts', 'printSheet.ts']) {
      const code = readFileSync(join(__dirname, '..', 'src', file), 'utf8');
      expect(code).not.toMatch(
        /innerHTML|outerHTML|insertAdjacentHTML|document\.write|eval\(|new Function/
      );
    }
  });
});
