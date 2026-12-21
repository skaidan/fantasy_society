import { readFileSync } from 'fs';
import { join } from 'path';
import { LANGS, MESSAGES, t, word } from '../src/i18n';

describe('page labels', () => {
  it('has the same keys in both languages and none empty', () => {
    expect(Object.keys(MESSAGES.es).sort()).toEqual(Object.keys(MESSAGES.en).sort());
    for (const lang of LANGS) {
      for (const text of Object.values(MESSAGES[lang])) expect(text.trim()).not.toBe('');
    }
  });

  it('has Spanish that is not the English', () => {
    const same = Object.keys(MESSAGES.en).filter(
      (key) =>
        MESSAGES.en[key as keyof typeof MESSAGES.en] ===
        MESSAGES.es[key as keyof typeof MESSAGES.es]
    );
    // words that are the same in both languages
    expect(same.sort()).toEqual(['errorPrefix', 'html', 'json', 'markdown']);
  });

  it('fills placeholders', () => {
    expect(t('en', 'mapTitle', { name: 'Underhill' })).toBe('Map of Underhill with its districts');
    expect(t('es', 'mapTitle', { name: 'Underhill' })).toContain('Underhill');
    expect(t('en', 'mapTitle')).toContain('{name}');
  });

  it('translates profile words and leaves unknown ones', () => {
    expect(word('es', 'wealthy')).toBe('rica');
    expect(word('en', 'wealthy')).toBe('wealthy');
    expect(word('es', 'strange')).toBe('strange');
  });

  it('has every word the page asks for in index.html', () => {
    const html = readFileSync(join(__dirname, '..', 'index.html'), 'utf-8');
    const keys = [...html.matchAll(/data-i18n(?:-label)?="(\w+)"/g)].map((m) => m[1]);
    expect(keys.length).toBeGreaterThan(20);
    for (const key of keys) expect(Object.keys(MESSAGES.en)).toContain(key);
  });
});
