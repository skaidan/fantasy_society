import { errorText } from '../src/errorText';
import { groupWord, MESSAGES, noticeText } from '../src/i18n';
import {
  parseWatabouUrl,
  profileFromJson,
  type WorldNotice,
  type WorldNoticeCode,
} from '../src/lib';
import { errorMessage } from '../src/lib';

/** Every code of the reader: the type check fails here when one is added. */
const PARAMS: Record<WorldNoticeCode, WorldNotice['params']> = {
  version: { version: '1.0.0', tested: '1.163.2' },
  mapNoCells: {},
  minimalNoCells: {},
  approximateCells: {},
  noGridPoints: {},
  burgsLeftOut: { limit: 20000, skipped: 5 },
};

describe('the warnings of a world', () => {
  it('has an English and a Spanish text for every code, with its values', () => {
    for (const [code, params] of Object.entries(PARAMS)) {
      const notice = { code: code as WorldNoticeCode, params, text: 'english of the reader' };
      const en = noticeText('en', notice);
      const es = noticeText('es', notice);
      expect(en).not.toBe(es);
      for (const text of [en, es]) {
        expect(text).not.toBe(notice.text);
        expect(text).not.toMatch(/[{}]/);
        for (const value of Object.values(params)) expect(text).toContain(String(value));
      }
    }
    expect(Object.keys(MESSAGES.en).filter((key) => key.startsWith('notice'))).toHaveLength(
      Object.keys(PARAMS).length
    );
  });

  it('keeps the English text of a code it does not know', () => {
    const notice = { code: 'later' as WorldNoticeCode, params: {}, text: 'something new' };
    expect(noticeText('es', notice)).toBe('something new');
  });
});

describe('burg groups', () => {
  it('translates the groups Azgaar has by default, however they are spelled', () => {
    const groups = [
      'capital',
      'city',
      'town',
      'fort',
      'monastery',
      'caravanserai',
      'trading_post',
      'village',
      'hamlet',
    ];
    expect(groups.map((group) => groupWord('es', group))).toEqual([
      'capital',
      'ciudad',
      'pueblo',
      'fuerte',
      'monasterio',
      'caravasar',
      'puesto comercial',
      'aldea',
      'caserío',
    ]);
    expect(groupWord('en', 'trading_post')).toBe('trading post');
    expect(groupWord('es', 'Trading Post')).toBe('puesto comercial');
  });

  it('keeps a group the user made', () => {
    for (const group of ['Sky Harbour', 'constructor', '']) {
      expect(groupWord('es', group)).toBe(group);
      expect(groupWord('en', group)).toBe(group);
    }
  });
});

describe('messages of the library', () => {
  const thrown = (act: () => unknown): string => {
    try {
      act();
    } catch (error) {
      return errorMessage(error);
    }
    throw new Error('nothing was thrown');
  };
  const options = { name: 'A', population: 1, seed: 1 };

  it('says the real ones in Spanish and leaves English as written', () => {
    const messages = [
      thrown(() => parseWatabouUrl('')),
      thrown(() => parseWatabouUrl('nothing')),
      thrown(() => parseWatabouUrl('http://watabou.github.io/city-generator/')),
      thrown(() => parseWatabouUrl('https://example.com/')),
      thrown(() => parseWatabouUrl('https://watabou.github.io/other/')),
      thrown(() => parseWatabouUrl('https://u:p@watabou.github.io/city-generator/')),
      thrown(() => parseWatabouUrl('https://watabou.github.io/city-generator/?a=1&a=2')),
      thrown(() => parseWatabouUrl('https://watabou.github.io/city-generator/?size=big')),
      thrown(() => profileFromJson('nothing', options)),
      thrown(() => profileFromJson('{}', options)),
      thrown(() => profileFromJson('[]', options)),
      thrown(() => profileFromJson('{"type":"FeatureCollection","features":[1]}', options)),
    ];
    for (const message of messages) {
      expect(errorText('es', message)).not.toBe(message);
      expect(errorText('es', message)).not.toMatch(/\b(the|must|not a|only)\b/);
      expect(errorText('en', message)).toBe(message);
    }
  });

  it('leaves a message it does not know', () => {
    expect(errorText('es', 'something new')).toBe('something new');
  });
});
