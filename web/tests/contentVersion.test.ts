import { readFileSync } from 'fs';
import { join } from 'path';
import {
  contentArgument,
  contentChoices,
  contentRefusal,
  parseContentVersions,
  type ContentVersions,
} from '../src/contentVersion';
import { MESSAGES } from '../src/i18n';

const all: ContentVersions = {
  latest: 3,
  versions: [1, 2, 3].map((n) => ({ version: n, en: `en ${n}`, es: `es ${n}` })),
};

describe('content version control', () => {
  it('lists the latest first, then 1 to the latest, in the page language', () => {
    const en = contentChoices('en', all, 'Latest (3)');
    expect(en.map((c) => c.value)).toEqual(['latest', '1', '2', '3']);
    expect(en[0]?.text).toBe('Latest (3)');
    expect(en[1]?.text).toBe('1: en 1');
    expect(contentChoices('es', all, 'La última (3)')[3]?.text).toBe('3: es 3');
  });

  it('sends nothing for the latest (the default) and the number for a version', () => {
    expect(contentArgument('latest', 3)).toBeUndefined();
    expect(contentArgument('1', 3)).toBe(1);
    expect(contentArgument('3', 3)).toBe(3);
  });

  it('refuses a value that is not a version with the command line message', () => {
    expect(() => contentArgument('4', 3)).toThrow(
      'content version 4 does not exist: choose a number from 1 to 3'
    );
    expect(() => contentArgument('0', 3)).toThrow('content version 0 does not exist');
    expect(() => contentArgument('x', 3)).toThrow(
      "content version must be a whole number, not 'x'"
    );
    expect(contentRefusal('', 3)).toContain('whole number');
  });

  it('reads the list from Python and refuses a list that does not fit', () => {
    expect(parseContentVersions(JSON.stringify(all)).latest).toBe(3);
    expect(() => parseContentVersions('{"latest":3,"versions":[]}')).toThrow();
    expect(() => parseContentVersions('{}')).toThrow();
  });

  it('has the words and the select in the page, with the latest as the default', () => {
    const html = readFileSync(join(__dirname, '..', 'index.html'), 'utf-8');
    expect(html).toMatch(/<select id="content"[\s\S]*?<option value="latest" selected>/);
    expect(MESSAGES.es.contentLatest).toContain('{n}');
    expect(MESSAGES.en.contentLatest).toContain('{n}');
  });
});
