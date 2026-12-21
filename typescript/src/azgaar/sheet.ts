/**
 * The burg's own sheet for the `world` block: coat of arms, meaning of the name, notes, markers
 * and events of the Chronicle. See `docs/AZGAAR_MAPPINGS.md`.
 *
 * Everything here is the user's file. Heraldic terms are kept only when they have the shape of a
 * plain term (letters, digits, `_` and `-`); the words for them are the Python side's, which
 * leaves out the ones it cannot say. Notes are HTML that a person wrote: they go through
 * `htmlToText` and are never rendered. A part the file does not give is left out.
 */

import type {
  CityProfileArms,
  CityProfileArmsPart,
  CityProfileSheet,
  SheetNoteAbout,
} from '../services/CityProfile';
import { htmlToText } from './htmlText';
import { isObject, list, own, str } from './safe';
import type { World, WorldBurg } from './types';
import { cleanText } from './text';

/** The longest note of the sheet, in characters (the schema says the same, plus the ellipsis). */
export const MAX_NOTE = 1500;
/** The longest note of a marker. */
export const MAX_MARKER_NOTE = 400;
const MAX_ORDINARIES = 3;
const MAX_CHARGES = 6;
const MAX_CHARGE_COUNT = 16;
const MAX_MARKERS = 3;
const MAX_EVENTS = 5;

/** A heraldic term as Azgaar writes it: `azure`, `perFess`, `chequy-or-purpure`, `semy_of_estoile-...`. */
const TERM = /^[A-Za-zÀ-ÿ][A-Za-z0-9_À-ÿ-]{0,79}$/;
const MARKER_TYPE = /^[a-z][a-z0-9-]{0,39}$/;
const MEANING_WORD = /^[a-z][a-z' -]{0,29}$/;
/** How many words each pattern of a name's meaning has; the others name a person or a place. */
const MEANING_PATTERNS = { 'modifier-generic': 2, compound: 3, feature: 1 } as const;

function term(value: unknown): string | undefined {
  return typeof value === 'string' && TERM.test(value) ? value : undefined;
}

function armsPart(item: unknown, kindKey: string): CityProfileArmsPart | undefined {
  const kind = term(own(item, kindKey));
  const tincture = term(own(item, 't'));
  if (kind === undefined || tincture === undefined) return undefined;
  const line = term(own(item, 'line'));
  return { kind, tincture, ...(line !== undefined && { line }) };
}

/** The coat of arms as plain terms; none when the field is not a readable term. */
export function armsOf(coa: unknown): CityProfileArms | undefined {
  const field = term(own(coa, 't1'));
  if (field === undefined) return undefined;
  const arms: CityProfileArms = { field };
  const division = armsPart(own(coa, 'division'), 'division');
  if (division !== undefined) arms.division = division;
  const ordinaries = list(coa, 'ordinaries')
    .map((item) => armsPart(item, 'ordinary'))
    .filter((part): part is CityProfileArmsPart => part !== undefined)
    .slice(0, MAX_ORDINARIES);
  if (ordinaries.length > 0) arms.ordinaries = ordinaries;
  const charges: NonNullable<CityProfileArms['charges']> = [];
  for (const item of list(coa, 'charges')) {
    const charge = term(own(item, 'charge'));
    const tincture = term(own(item, 't'));
    if (charge === undefined || tincture === undefined || charges.length >= MAX_CHARGES) continue;
    // each letter of `p` is one place on the shield: that many of the charge
    const places = str(item, 'p');
    const count = places === undefined ? 1 : Math.min(MAX_CHARGE_COUNT, Math.max(1, places.length));
    charges.push({ charge, tincture, count });
  }
  if (charges.length > 0) arms.charges = charges;
  return arms;
}

/** The words of a name's meaning, when the pattern has no proper name in it. */
export function meaningOf(meaning: unknown): CityProfileSheet['meaning'] {
  const pattern = str(meaning, 'pattern');
  if (pattern === undefined || !Object.prototype.hasOwnProperty.call(MEANING_PATTERNS, pattern))
    return undefined;
  const key = pattern as keyof typeof MEANING_PATTERNS;
  const tokens = list(meaning, 'tokens');
  if (
    tokens.length !== MEANING_PATTERNS[key] ||
    !tokens.every((token) => typeof token === 'string' && MEANING_WORD.test(token))
  ) {
    return undefined;
  }
  return { pattern: key, tokens: tokens as string[] };
}

function notesOf(burg: WorldBurg): NonNullable<CityProfileSheet['notes']> {
  const sources: [SheetNoteAbout, string | undefined][] = [
    ['burg', burg.note],
    ['province', burg.province?.note],
    ['state', burg.state?.id !== undefined && burg.state.id > 0 ? burg.state.note : undefined],
    [
      'culture',
      burg.culture?.id !== undefined && burg.culture.id > 0 ? burg.culture.note : undefined,
    ],
    [
      'religion',
      burg.religion?.id !== undefined && burg.religion.id > 0 ? burg.religion.note : undefined,
    ],
  ];
  const notes: NonNullable<CityProfileSheet['notes']> = [];
  for (const [about, html] of sources) {
    const text = htmlToText(html, MAX_NOTE);
    if (text !== undefined) notes.push({ about, text });
  }
  return notes;
}

function markersOf(world: World, burg: WorldBurg): NonNullable<CityProfileSheet['markers']> {
  const out: NonNullable<CityProfileSheet['markers']> = [];
  for (const marker of world.markers) {
    if (marker.cell !== burg.cell || out.length >= MAX_MARKERS) continue;
    const name = cleanText(marker.name);
    if (name === undefined) continue;
    const note = htmlToText(marker.note, MAX_MARKER_NOTE);
    out.push({
      name,
      ...(marker.type !== undefined && MARKER_TYPE.test(marker.type) && { type: marker.type }),
      ...(note !== undefined && { note }),
    });
  }
  return out;
}

function eventsOf(world: World, burg: WorldBurg): NonNullable<CityProfileSheet['events']> {
  return world.events
    .filter((event) => event.type === 'battle' && event.cell === burg.cell)
    .map((event) => ({ year: event.year, name: cleanText(event.name), id: event.id }))
    .filter(
      (event): event is { year: number; name: string; id: number } => event.name !== undefined
    )
    .sort((a, b) => a.year - b.year || a.id - b.id)
    .slice(0, MAX_EVENTS)
    .map(({ year, name }) => ({ year, name }));
}

/**
 * The sheet of a burg, or `undefined` when the world has nothing to say about it (so the block
 * has no `sheet` key).
 */
export function sheetOf(world: World, burg: WorldBurg): CityProfileSheet | undefined {
  const sheet: CityProfileSheet = {};
  const arms = isObject(burg.coa) ? armsOf(burg.coa) : undefined;
  if (arms !== undefined) sheet.arms = arms;
  const meaning = meaningOf(burg.meaning);
  if (meaning !== undefined) sheet.meaning = meaning;
  const notes = notesOf(burg);
  if (notes.length > 0) sheet.notes = notes;
  if (burg.cell >= 0) {
    const markers = markersOf(world, burg);
    if (markers.length > 0) sheet.markers = markers;
    const events = eventsOf(world, burg);
    if (events.length > 0) sheet.events = events;
  }
  return Object.keys(sheet).length > 0 ? sheet : undefined;
}
