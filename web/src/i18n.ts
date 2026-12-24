/** The page's own words, in the two languages of the lore. */

export type Lang = 'en' | 'es';

export const LANGS: readonly Lang[] = ['en', 'es'];

const EN = {
  title: 'Map to lore',
  privacy: 'Nothing leaves your browser.',
  intro: 'Choose a watabou city and read its settlement beside its map.',
  sourceLegend: 'The map',
  file: 'Map file (watabou JSON export)',
  dropHint: 'or drop it on this page',
  samples: 'or try a sample',
  urlLabel: 'watabou URL (optional)',
  urlHint:
    'Paste the address of a map from watabou.github.io/city-generator: its name, population and seed fill the form. Then open it in watabou, download the JSON and choose that file above. Nothing is sent from this page.',
  urlOk: 'Valid URL: name, population and seed taken from it.',
  openWatabou: 'Open in watabou and download the JSON',
  settingsLegend: 'The settlement',
  name: 'Name',
  population: 'Population',
  seed: 'Seed',
  language: 'Language',
  players: "Players' copy (no secrets)",
  coherent: 'Coherent settlement',
  content: 'Lore version',
  contentLatest: 'Latest ({n})',
  contentHint: 'The same seed and version always give the same settlement.',
  generate: 'Generate the lore',
  edit: 'Edit',
  downloads: 'Download',
  markdown: 'Markdown',
  html: 'HTML',
  json: 'JSON',
  printHint: 'To print the report, download the HTML and print it from your browser.',
  mapHeading: 'Map',
  mapHelp:
    'Drag to move the map, use the wheel or pinch to zoom. With the keyboard: arrow keys to move, plus and minus to zoom, 0 to fit. Click a building to see its type and a link to its plan; Escape closes the card.',
  zoomIn: 'Zoom in',
  zoomOut: 'Zoom out',
  zoomFit: 'Fit the whole map',
  compass: 'North is at the top of the map',
  closeCard: 'Close',
  districtType: 'Type',
  districtWealth: 'Wealth',
  buildingKind: 'Building',
  buildingDistrict: 'District',
  buildingPlaces: 'In the lore',
  seePlan: 'See the plan',
  noPlan: 'No plan',
  noDistrict: 'Outside the districts',
  planCredit:
    "Plans are drawn by watabou's generators. The link opens watabou's site in a new tab; nothing is sent from this page.",
  reportHeading: 'Settlement',
  mapTitle: 'Map of {name} with its districts',
  reportTitle: 'Report of the settlement',
  noMap: 'The map has nothing to draw.',
  character: 'Character',
  wealth: 'wealth',
  loadingPython: 'Loading Python (the first time takes a few seconds)...',
  working: 'Generating...',
  ready: 'Done.',
  errorPrefix: 'Error',
  noFile: 'Choose a map file or a sample first.',
  readFailed: 'Could not read the file',
  sampleFailed: 'Could not load the sample',
  pythonFailed: 'Could not start Python',
  placeholderMap: 'The map will appear here.',
} as const;

export type MessageKey = keyof typeof EN;

const ES: Record<MessageKey, string> = {
  title: 'Del mapa al relato',
  privacy: 'Nada sale de tu navegador.',
  intro: 'Elige una ciudad de watabou y lee su asentamiento junto al mapa.',
  sourceLegend: 'El mapa',
  file: 'Archivo del mapa (exportación JSON de watabou)',
  dropHint: 'o suéltalo en esta página',
  samples: 'o prueba un ejemplo',
  urlLabel: 'URL de watabou (opcional)',
  urlHint:
    'Pega la dirección de un mapa de watabou.github.io/city-generator: su nombre, población y semilla rellenan el formulario. Luego ábrela en watabou, descarga el JSON y elige ese archivo arriba. Esta página no envía nada.',
  urlOk: 'URL válida: nombre, población y semilla tomados de ella.',
  openWatabou: 'Abrir en watabou y descargar el JSON',
  settingsLegend: 'El asentamiento',
  name: 'Nombre',
  population: 'Población',
  seed: 'Semilla',
  language: 'Idioma',
  players: 'Copia para los jugadores (sin secretos)',
  coherent: 'Asentamiento coherente',
  content: 'Versión del relato',
  contentLatest: 'La última ({n})',
  contentHint: 'La misma semilla y la misma versión dan siempre el mismo asentamiento.',
  generate: 'Generar el relato',
  edit: 'Editar',
  downloads: 'Descargar',
  markdown: 'Markdown',
  html: 'HTML',
  json: 'JSON',
  printHint: 'Para imprimir el informe, descarga el HTML e imprímelo desde tu navegador.',
  mapHeading: 'Mapa',
  mapHelp:
    'Arrastra para mover el mapa; usa la rueda o pellizca para acercar. Con el teclado: flechas para mover, más y menos para acercar, 0 para ver todo. Pulsa un edificio para ver su tipo y un enlace a su plano; Escape cierra la ficha.',
  zoomIn: 'Acercar',
  zoomOut: 'Alejar',
  zoomFit: 'Ver todo el mapa',
  compass: 'El norte está arriba en el mapa',
  closeCard: 'Cerrar',
  districtType: 'Tipo',
  districtWealth: 'Riqueza',
  buildingKind: 'Edificio',
  buildingDistrict: 'Distrito',
  buildingPlaces: 'En el relato',
  seePlan: 'Ver el plano',
  noPlan: 'Sin plano',
  noDistrict: 'Fuera de los distritos',
  planCredit:
    'Los planos los dibujan los generadores de watabou. El enlace abre su sitio en una pestaña nueva; esta página no envía nada.',
  reportHeading: 'Asentamiento',
  mapTitle: 'Mapa de {name} con sus distritos',
  reportTitle: 'Informe del asentamiento',
  noMap: 'El mapa no tiene nada que dibujar.',
  character: 'Carácter',
  wealth: 'riqueza',
  loadingPython: 'Cargando Python (la primera vez tarda unos segundos)...',
  working: 'Generando...',
  ready: 'Listo.',
  errorPrefix: 'Error',
  noFile: 'Elige primero un archivo de mapa o un ejemplo.',
  readFailed: 'No se pudo leer el archivo',
  sampleFailed: 'No se pudo cargar el ejemplo',
  pythonFailed: 'No se pudo iniciar Python',
  placeholderMap: 'Aquí aparecerá el mapa.',
};

export const MESSAGES: Record<Lang, Record<MessageKey, string>> = { en: EN, es: ES };

/** A page label in a language; `{name}` style placeholders are filled from `values`. */
export function t(lang: Lang, key: MessageKey, values: Record<string, string> = {}): string {
  return MESSAGES[lang][key].replace(/\{(\w+)\}/g, (match, name: string) => values[name] ?? match);
}

/** Building types of the map, in the two languages. */
const BUILDING_WORDS: Record<string, [string, string]> = {
  noble_estate: ['noble estate', 'casa noble'],
  merchant_house: ["merchant's house", 'casa de mercader'],
  craftsman_workshop: ['craftsman workshop', 'taller de artesano'],
  common_house: ['common house', 'casa corriente'],
  tenement: ['tenement', 'casa de vecindad'],
  temple: ['temple', 'templo'],
  tavern: ['tavern', 'taberna'],
  inn: ['inn', 'posada'],
  market: ['market', 'mercado'],
  guardhouse: ['guardhouse', 'puesto de guardia'],
  administrative: ['administrative building', 'edificio administrativo'],
  warehouse: ['warehouse', 'almacén'],
  mill: ['mill', 'molino'],
  forge: ['forge', 'forja'],
  other: ['other building', 'otro edificio'],
};

/** A building type in the page language; an unknown type stays as it is. */
export function buildingWord(lang: Lang, type: string): string {
  const pair = BUILDING_WORDS[type];
  return pair === undefined ? type : pair[lang === 'en' ? 0 : 1];
}

/** Wealth and type words for the hover text, the two languages. */
const WORDS: Record<string, [string, string]> = {
  poor: ['poor', 'pobre'],
  moderate: ['moderate', 'moderada'],
  wealthy: ['wealthy', 'rica'],
  noble: ['noble', 'noble'],
  merchant: ['merchant', 'mercantil'],
  craftsman: ['craftsmen', 'artesano'],
  residential: ['residential', 'residencial'],
  mixed: ['mixed', 'mixto'],
  industrial: ['industrial', 'industrial'],
  temple: ['temple', 'de templos'],
  administrative: ['administrative', 'administrativo'],
};

/** A profile word (district type or wealth) in the page language; unknown words stay as they are. */
export function word(lang: Lang, value: string): string {
  const pair = WORDS[value];
  return pair === undefined ? value : pair[lang === 'en' ? 0 : 1];
}
