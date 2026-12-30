/**
 * The messages of the library, of Python and of the browser that reach the page, in the page's
 * language. They are written in English (the command prints them too), so the page knows them by
 * their shape; one it does not know stays as it is. No DOM here.
 */

import type { Lang } from './i18n';

type Rule = [RegExp, (found: RegExpExecArray) => string];

/** Each English message the page can get, and how to say it in Spanish. */
const SPANISH: Rule[] = [
  // the watabou URL
  [/^the URL is empty$/, () => 'la URL está vacía'],
  [/^not a URL: ([\s\S]*)$/, (m) => `no es una URL: ${m[1]}`],
  [
    /^the URL must start with (\S+) \(https only\)$/,
    (m) => `la URL debe empezar por ${m[1]} (solo https)`,
  ],
  [
    /^the URL must not contain a user name or a password$/,
    () => 'la URL no puede llevar usuario ni contraseña',
  ],
  [
    /^only (\S+) is accepted, not the path (.*)$/,
    (m) => `solo se acepta ${m[1]}, no la ruta ${m[2]}`,
  ],
  [/^only (\S+) is accepted, not (.*)$/, (m) => `solo se acepta ${m[1]}, no ${m[2]}`],
  [/^the parameter "(.*)" appears twice$/, (m) => `el parámetro "${m[1]}" aparece dos veces`],
  [/^"(.*)" must be a number, got "(.*)"$/, (m) => `"${m[1]}" debe ser un número, no "${m[2]}"`],
  // a watabou export
  // the reason after the colon is the browser's own, in English: it is left out
  [/^Invalid JSON: [\s\S]*$/, () => 'el archivo no es un JSON válido'],
  [
    /^Validation failed: ([\s\S]*)$/,
    (m) => `el archivo no es un mapa válido: ${parts(m[1] as string)}`,
  ],
  [/^Data is not a valid city export$/, () => 'no es una exportación de una ciudad'],
  [/^Data must be an object$/, () => 'los datos deben ser un objeto'],
  [/^type must be "FeatureCollection"$/, () => 'type debe ser "FeatureCollection"'],
  [/^features must be an array$/, () => 'features debe ser una lista'],
  [/^features array must not be empty$/, () => 'la lista features no puede estar vacía'],
  [/^(features\[\d+\]) must be an object$/, (m) => `${m[1]} debe ser un objeto`],
  [/^(features\[\d+\]\.type) must be a string$/, (m) => `${m[1]} debe ser un texto`],
  [
    /^(features\[\d+\]) \(buildings\) must have a coordinates array$/,
    (m) => `${m[1]} (buildings) debe tener una lista coordinates`,
  ],
  [
    /^(features\[\d+\]) \(districts\) must have a geometries array$/,
    (m) => `${m[1]} (districts) debe tener una lista geometries`,
  ],
  // the settlement's numbers
  [/^name must be a non-empty string$/, () => 'falta el nombre'],
  [
    /^population must be a positive integer$/,
    () => 'la población debe ser un número entero mayor que cero',
  ],
  [/^seed must be an integer$/, () => 'la semilla debe ser un número entero'],
  // the page itself
  [/^> (\d+) MB$/, (m) => `el archivo pasa de ${m[1]} MB`],
  [/^Could not start Python: ([\s\S]*)$/, (m) => `no se pudo iniciar Python: ${m[1]}`],
  [
    /^the file is larger than (\d+) MiB( unpacked)?$/,
    (m) => `el archivo pasa de ${m[1]} MiB${m[2] === undefined ? '' : ' al descomprimirlo'}`,
  ],
  [/^nothing generated yet$/, () => 'todavía no se ha generado nada'],
];

/** The errors of a validation, `a; b`, each in Spanish. */
function parts(text: string): string {
  return text
    .split('; ')
    .map((part) => errorText('es', part))
    .join('; ');
}

/** A message in the page language: English stays as written. */
export function errorText(lang: Lang, message: string): string {
  if (lang === 'en') return message;
  for (const [pattern, say] of SPANISH) {
    const found = pattern.exec(message);
    if (found !== null) return say(found);
  }
  return message;
}
