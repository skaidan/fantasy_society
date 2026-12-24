/**
 * The plain text of a note.
 *
 * An Azgaar note is HTML that a person wrote in the Notes editor (`p div br ul ol li h1-h6 a img
 * table ...`). The profile carries only text, so the markup is read here as text and never as a
 * page: nothing is parsed into a document, nothing is evaluated, no link is followed, an image is
 * dropped. The rules, in order:
 *
 * - the input is cut to `MAX_INPUT` characters first, so a huge note costs a bounded amount;
 * - comments, `<script>` and `<style>` (with what is inside them) are dropped; a `<script>` that
 *   never closes drops the rest of the note;
 * - a `<` that does not start a tag (`a < b`) is text; a tag that never closes drops the rest;
 * - block tags (`p div br hr li tr h1-h6 blockquote ul ol table pre`) end a line; a table cell
 *   ends a word; every other tag only disappears and its text stays;
 * - entities are decoded once, in the text only, so `&lt;b&gt;` ends as the text `<b>`;
 * - control characters and the invisible characters that move or hide text (bidirectional
 *   controls, zero-width characters) are removed; white space is collapsed per line, empty lines
 *   are dropped, and the text is cut at `max` characters at a word end, with an ellipsis.
 */

/** The most characters of a note that are looked at. */
const MAX_INPUT = 200_000;

const BLOCK_TAGS = new Set([
  'p',
  'div',
  'br',
  'hr',
  'li',
  'tr',
  'ul',
  'ol',
  'table',
  'tbody',
  'blockquote',
  'pre',
  'h1',
  'h2',
  'h3',
  'h4',
  'h5',
  'h6',
]);
const CELL_TAGS = new Set(['td', 'th']);
/** Tags whose content is not text at all. */
const RAW_TAGS = new Set(['script', 'style']);

const NAMED_ENTITIES: Record<string, string> = {
  amp: '&',
  lt: '<',
  gt: '>',
  quot: '"',
  apos: "'",
  nbsp: ' ',
  hellip: '…',
  mdash: '—',
  ndash: '–',
  lsquo: '‘',
  rsquo: '’',
  ldquo: '“',
  rdquo: '”',
  laquo: '«',
  raquo: '»',
  copy: '©',
  middot: '·',
  bull: '•',
  eacute: 'é',
  egrave: 'è',
  aacute: 'á',
  agrave: 'à',
  iacute: 'í',
  oacute: 'ó',
  uacute: 'ú',
  ntilde: 'ñ',
  uuml: 'ü',
  ouml: 'ö',
  auml: 'ä',
};

/** Characters that never belong in a note: controls (but white space), bidi, zero-width. */
const UNWANTED =
  // eslint-disable-next-line no-control-regex
  /[\u0000-\u0008\u000e-\u001f\u007f-\u009f\u200b-\u200f\u202a-\u202e\u2060-\u2069\ufeff\ufffe\uffff]/g;

function decodeEntities(text: string): string {
  return text.replace(/&(#x[0-9a-f]{1,6}|#\d{1,10}|[a-z]{2,8});/gi, (whole, body: string) => {
    if (body.startsWith('#')) {
      const code =
        body[1] === 'x' || body[1] === 'X'
          ? parseInt(body.slice(2), 16)
          : parseInt(body.slice(1), 10);
      const valid =
        Number.isInteger(code) &&
        code > 0 &&
        code <= 0x10ffff &&
        !(code >= 0xd800 && code <= 0xdfff);
      return valid ? String.fromCodePoint(code) : ' ';
    }
    return NAMED_ENTITIES[body.toLowerCase()] ?? whole;
  });
}

/** The tag name of `<tag ...>` or `</tag>` at `at` (after the `<`), lower case, or undefined. */
function tagName(html: string, at: number): { name: string; closing: boolean } | undefined {
  let i = at + 1;
  const closing = html[i] === '/';
  if (closing) i++;
  const match = /^[a-zA-Z][a-zA-Z0-9-]*/.exec(html.slice(i, i + 40));
  return match ? { name: match[0].toLowerCase(), closing } : undefined;
}

/** The most characters a tag may have; a longer one is taken as never ending. */
const MAX_TAG = 4096;

/** The index of the `>` that ends the tag at `lt`; a `>` inside a quoted value does not. */
function tagEnd(html: string, lt: number): number {
  let quote = '';
  const limit = Math.min(html.length, lt + MAX_TAG);
  for (let i = lt + 1; i < limit; i++) {
    const c = html[i];
    if (quote !== '') {
      if (c === quote) quote = '';
    } else if (c === '"' || c === "'") {
      quote = c;
    } else if (c === '>') {
      return i;
    }
  }
  return -1;
}

/** What the markup at `lt` (a `<`) adds to the text and where reading goes on; `undefined` when the rest of the note is dropped. */
function readMarkup(input: string, lt: number): { add: string; next: number } | undefined {
  if (input.startsWith('<!--', lt)) {
    const end = input.indexOf('-->', lt + 4);
    return end < 0 ? undefined : { add: '', next: end + 3 };
  }
  const tag = tagName(input, lt);
  if (tag === undefined) {
    if (/^<[!?]/.test(input.slice(lt, lt + 2))) {
      // a doctype, a CDATA or an instruction: up to the next `>`
      const end = input.indexOf('>', lt);
      return end < 0 ? undefined : { add: '', next: end + 1 };
    }
    return { add: '<', next: lt + 1 }; // `a < b`: a plain character
  }
  const close = tagEnd(input, lt);
  if (close < 0) return undefined; // a tag that never ends: the rest is part of it
  if (RAW_TAGS.has(tag.name) && !tag.closing) {
    const ender = new RegExp(`</${tag.name}\\s*>`, 'gi');
    ender.lastIndex = close + 1;
    const end = ender.exec(input);
    return end === null ? undefined : { add: '', next: end.index + end[0].length };
  }
  const add = BLOCK_TAGS.has(tag.name) ? '\n' : CELL_TAGS.has(tag.name) ? ' ' : '';
  return { add, next: close + 1 };
}

/** The text of the markup, before white space and length are dealt with. */
function rawText(input: string): string {
  let out = '';
  let i = 0;
  while (i < input.length) {
    const lt = input.indexOf('<', i);
    if (lt < 0) {
      out += decodeEntities(input.slice(i));
      break;
    }
    out += decodeEntities(input.slice(i, lt));
    const markup = readMarkup(input, lt);
    if (markup === undefined) break;
    out += markup.add;
    i = markup.next;
  }
  return out;
}

/** `text` cut at `max` characters at a word end, with an ellipsis. */
function cutText(text: string, max: number): string {
  const chars = Array.from(text);
  if (chars.length <= max) return text;
  const cut = chars.slice(0, max - 1).join('');
  const lastSpace = Math.max(cut.lastIndexOf(' '), cut.lastIndexOf('\n'));
  const kept = lastSpace > max * 0.6 ? cut.slice(0, lastSpace) : cut;
  return `${kept.trimEnd()}…`;
}

/**
 * The plain text of an Azgaar note, at most `max` characters (see the top of this file), or
 * `undefined` when nothing readable is left.
 */
export function htmlToText(html: string | undefined, max: number): string | undefined {
  if (typeof html !== 'string' || html === '') return undefined;
  const input = html.length > MAX_INPUT ? html.slice(0, MAX_INPUT) : html;
  const lines = rawText(input)
    .replace(UNWANTED, '')
    .split('\n')
    .map((line) => line.replace(/\s+/g, ' ').trim())
    .filter((line) => line !== '');
  const text = lines.join('\n');
  return text === '' ? undefined : cutText(text, max);
}
