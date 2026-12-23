/**
 * The card of a building: its type, its district, what the lore puts there, and the link to its
 * plan. No DOM here, so it can be tested in Node.
 *
 * The link is made by `recipeOf`, the one function the `fantasy-city plans` sidecar and the
 * profile's `publicBuildings` also use, so a building has the same URL in all three. Nothing is
 * fetched: the link is a string, and it opens only when a person clicks it.
 */

import { buildingWord, t, type Lang } from './i18n';
import {
  BuildingClassifier,
  City,
  planContext,
  recipeOf,
  type Building,
  type CityProfile,
  type PlanContext,
} from './lib';

/** The classified buildings of a map, in the order of the sidecar and the profile. */
export interface PlanIndex {
  buildings: readonly Building[];
  context: PlanContext;
}

/**
 * Classify the buildings of the map the way the profile did (same seed, same code), so the
 * index of a building is the one `fantasy-city plans` and the lore use. `raw` is the parsed export.
 */
export function planIndexOf(raw: unknown, profile: CityProfile): PlanIndex {
  const buildings = new BuildingClassifier(new City(raw as ConstructorParameters<typeof City>[0]), {
    seed: profile.seed,
  }).classifyAllBuildings();
  return { buildings, context: planContext(buildings, profile.seed, profile.source?.url) };
}

/** What the lore puts in a building: the name of a notable place, by language. */
export type PlacesByBuilding = ReadonlyMap<number, { en: string; es: string }>;

/** The notable places of a lore JSON that stand in a building of the map (a defensive read). */
export function placesOfLore(jsonText: string): Map<number, { en: string; es: string }> {
  const found = new Map<number, { en: string; es: string }>();
  let data: unknown;
  try {
    data = JSON.parse(jsonText);
  } catch {
    return found;
  }
  const places = (data as { notable_places?: unknown } | null)?.notable_places;
  if (!Array.isArray(places)) return found;
  for (const place of places as Array<Record<string, unknown>>) {
    const building = place?.building;
    const name = place?.name as { en?: unknown; es?: unknown } | undefined;
    if (typeof building !== 'number' || !Number.isInteger(building)) continue;
    if (typeof name?.en !== 'string' || name.en === '') continue;
    found.set(building, {
      en: name.en,
      es: typeof name.es === 'string' && name.es ? name.es : name.en,
    });
  }
  return found;
}

export interface PlanCard {
  index: number;
  title: string;
  /** Label and value pairs: the type, the district, the place of the lore. */
  facts: Array<[string, string]>;
  /** A link, or the reason there is none. */
  plan:
    { kind: 'link'; url: string; text: string; credit: string } | { kind: 'none'; reason: string };
}

const REASONS: Record<string, [string, string]> = {
  market: [
    'A market is open ground, not a building: no watabou tool draws a plan for it.',
    'Un mercado es terreno abierto, no un edificio: ninguna herramienta de watabou dibuja su plano.',
  ],
  warehouse: [
    'No watabou tool draws a warehouse (Dwellings has no big hall).',
    'Ninguna herramienta de watabou dibuja un almacén (Dwellings no tiene salón grande).',
  ],
  mill: ['No watabou tool draws a mill.', 'Ninguna herramienta de watabou dibuja un molino.'],
  forge: ['No watabou tool draws a forge.', 'Ninguna herramienta de watabou dibuja una forja.'],
};

const OTHER_REASON: [string, string] = [
  'No watabou tool draws this kind of building.',
  'Ninguna herramienta de watabou dibuja este tipo de edificio.',
];

/** Why a type has no plan, in the page language. */
export function noPlanReason(lang: Lang, type: string): string {
  return (REASONS[type] ?? OTHER_REASON)[lang === 'en' ? 0 : 1];
}

/** The card of the building at `index`, or undefined when there is none. */
export function buildPlanCard(
  lang: Lang,
  plans: PlanIndex,
  index: number,
  districtName: string | undefined,
  places: PlacesByBuilding = new Map()
): PlanCard | undefined {
  const building = plans.buildings[index];
  if (building === undefined) return undefined;
  const recipe = recipeOf(building, index, plans.context);
  const facts: Array<[string, string]> = [
    [t(lang, 'buildingKind'), buildingWord(lang, building.type)],
    [t(lang, 'buildingDistrict'), districtName ?? t(lang, 'noDistrict')],
  ];
  const place = places.get(index);
  if (place !== undefined) facts.push([t(lang, 'buildingPlaces'), place[lang]]);
  const title = place?.[lang] ?? buildingWord(lang, building.type);
  if (recipe.url === undefined) {
    return {
      index,
      title,
      facts,
      plan: { kind: 'none', reason: noPlanReason(lang, building.type) },
    };
  }
  return {
    index,
    title,
    facts,
    plan: {
      kind: 'link',
      url: recipe.url,
      text: t(lang, 'seePlan'),
      credit: t(lang, 'planCredit'),
    },
  };
}

/** What Escape does: the card of a building first, then the selected district. */
export function escapeAction(open: {
  building: boolean;
  district: boolean;
}): 'close-building' | 'close-district' | null {
  if (open.building) return 'close-building';
  return open.district ? 'close-district' : null;
}
