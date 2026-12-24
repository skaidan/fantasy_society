/** The content version of the lore: the choices the page offers and the value it sends to Python. */

import type { Lang } from './i18n';

/** What `fantasy_lore.web.content_versions` returns (from `content_labels.py`). */
export interface ContentVersions {
  latest: number;
  versions: Array<{ version: number; en: string; es: string }>;
}

/** The value of the "latest" choice: no `--content`, which is the command's default. */
export const LATEST = 'latest';

/** Read the JSON that Python gives; any other shape is an error, not a guess. */
export function parseContentVersions(text: string): ContentVersions {
  const data = JSON.parse(text) as Partial<ContentVersions>;
  const { latest, versions } = data;
  if (!Number.isInteger(latest) || !Array.isArray(versions) || versions.length !== latest) {
    throw new Error('the list of content versions is not valid');
  }
  return { latest: latest as number, versions };
}

export interface ContentChoice {
  value: string;
  text: string;
}

/** The choices of the control: the latest first (the default), then versions 1 to the latest. */
export function contentChoices(
  lang: Lang,
  all: ContentVersions,
  latestText: string
): ContentChoice[] {
  return [
    { value: LATEST, text: latestText },
    ...all.versions.map((entry) => ({
      value: String(entry.version),
      text: `${entry.version}: ${entry[lang]}`,
    })),
  ];
}

/** The refusal of a version that does not exist: the command line's own message. */
export function contentRefusal(text: string, latest: number): string {
  const number = Number(text);
  if (!Number.isInteger(number) || text.trim() === '') {
    return `content version must be a whole number, not '${text}'`;
  }
  return `content version ${number} does not exist: choose a number from 1 to ${latest}`;
}

/**
 * The `content` argument of the bridge for a value of the control: `undefined` for the latest
 * (the command's default), else the number. A value that is not a version from 1 to the latest
 * is refused with the command's message.
 */
export function contentArgument(value: string, latest: number): number | undefined {
  if (value === LATEST) return undefined;
  const number = Number(value);
  if (!/^\d+$/.test(value.trim()) || number < 1 || number > latest) {
    throw new Error(contentRefusal(value, latest));
  }
  return number;
}
