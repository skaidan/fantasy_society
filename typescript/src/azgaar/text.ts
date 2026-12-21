/**
 * The cleaning of every short text of a profile that comes from an Azgaar file: no control
 * characters, one space between words, at most 120 characters, and nothing when nothing is left.
 */

/** The longest text of the block (the schema says the same). */
const MAX_TEXT = 120;

/** A text for the profile: no control characters, one space between words, 120 characters. */
export function cleanText(text: string | undefined): string | undefined {
  if (text === undefined) return undefined;
  const clean = text
    // eslint-disable-next-line no-control-regex
    .replace(/[\u0000-\u001f\u007f]+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
  if (clean === '') return undefined;
  return Array.from(clean).slice(0, MAX_TEXT).join('').trim();
}
