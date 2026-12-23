import { readFileSync } from 'fs';
import { join } from 'path';
import { plansFromJson } from '../../typescript/src';
import { buildingWord, MESSAGES } from '../src/i18n';
import { buildMapModel } from '../src/mapModel';
import {
  buildPlanCard,
  escapeAction,
  noPlanReason,
  placesOfLore,
  planIndexOf,
  type PlanCard,
} from '../src/planCard';
import { buildProfile } from '../src/pipeline';

const DATA = join(__dirname, '..', '..', 'data');
const text = readFileSync(join(DATA, 'samples', 'underhill.json'), 'utf-8');
const OPTIONS = { name: 'Underhill', population: 5000, seed: 12345 };
const built = buildProfile(text, OPTIONS);
const plans = planIndexOf(built.raw, built.profile);

const publicList = built.profile.districts.flatMap((d) =>
  (d.publicBuildings ?? []).map((b) => ({ ...b, district: d.name }))
);
const first = (type: string) => {
  const found = publicList.find((b) => b.type === type);
  if (found === undefined) throw new Error(`no ${type} in the sample`);
  return found;
};

function link(card: PlanCard | undefined): { url: string; text: string; credit: string } {
  if (card?.plan.kind !== 'link') throw new Error('expected a link');
  return card.plan;
}

describe('the card of a building', () => {
  it('classifies the buildings as the profile did', () => {
    expect(plans.buildings.length).toBeGreaterThan(1000);
    for (const item of publicList) expect(plans.buildings[item.index].type).toBe(item.type);
  });

  it('gives a temple a One Page Dungeon link, with type, district and credit', () => {
    const temple = first('temple');
    const card = buildPlanCard('en', plans, temple.index, temple.district);
    expect(card?.facts).toEqual([
      ['Building', 'temple'],
      ['District', temple.district],
    ]);
    const plan = link(card);
    expect(plan.text).toBe('See the plan');
    expect(plan.url).toContain('https://watabou.github.io/one-page-dungeon/');
    expect(plan.credit).toContain('watabou');
  });

  it('gives a tavern a Dwellings link, in Spanish too', () => {
    const tavern = first('tavern');
    const en = buildPlanCard('en', plans, tavern.index, tavern.district);
    const es = buildPlanCard('es', plans, tavern.index, tavern.district);
    expect(link(en).url).toContain('https://watabou.github.io/dwellings/');
    expect(link(en).url).toBe(link(es).url);
    expect(link(es).text).toBe('Ver el plano');
    expect(es?.facts[0]).toEqual(['Edificio', 'taberna']);
    expect(es?.facts[1][0]).toBe('Distrito');
  });

  it('says why a market has no plan, and has no link', () => {
    const market = first('market');
    const en = buildPlanCard('en', plans, market.index, market.district);
    const es = buildPlanCard('es', plans, market.index, market.district);
    expect(en?.plan).toEqual({ kind: 'none', reason: noPlanReason('en', 'market') });
    expect(en?.plan.kind === 'none' && en.plan.reason).toMatch(/open ground/);
    expect(es?.plan.kind === 'none' && es.plan.reason).toMatch(/terreno abierto/);
    expect(market.plan).toBeNull();
  });

  it('has the same URL as the profile and as the plans sidecar', () => {
    const sidecar = plansFromJson(text, { seed: 12345 });
    expect(sidecar.recipes.length).toBe(publicList.length);
    for (const recipe of sidecar.recipes) {
      const item = publicList.find((b) => b.index === recipe.index);
      const card = buildPlanCard('en', plans, recipe.index, undefined);
      if (recipe.url === undefined) expect(card?.plan.kind).toBe('none');
      else expect(link(card).url).toBe(recipe.url);
      expect(item?.plan ?? undefined).toBe(recipe.url);
    }
  });

  it('works for a house, which no list names, with the sidecar URL for that building', () => {
    const house = plans.buildings.findIndex((b) => b.type === 'common_house');
    const sidecar = plansFromJson(text, { seed: 12345, buildings: [house] });
    const recipe = sidecar.recipes.find((r) => r.index === house);
    expect(link(buildPlanCard('en', plans, house, 'Anywhere')).url).toBe(recipe?.url);
  });

  it('names the place of the lore and falls back for no district', () => {
    const tavern = first('tavern');
    const places = new Map([[tavern.index, { en: 'The Dusty Horseshoe', es: 'La Herradura' }]]);
    const card = buildPlanCard('es', plans, tavern.index, undefined, places);
    expect(card?.title).toBe('La Herradura');
    expect(card?.facts).toContainEqual(['En el relato', 'La Herradura']);
    expect(card?.facts).toContainEqual(['Distrito', 'Fuera de los distritos']);
  });

  it('gives no card for an index that is not a building', () => {
    expect(buildPlanCard('en', plans, -1, undefined)).toBeUndefined();
    expect(buildPlanCard('en', plans, plans.buildings.length, undefined)).toBeUndefined();
  });

  it('has a word for every building type in both languages', () => {
    for (const type of ['temple', 'market', 'common_house', 'inn', 'forge']) {
      expect(buildingWord('en', type)).not.toBe('');
      expect(buildingWord('es', type)).not.toBe('');
    }
    for (const type of ['temple', 'common_house', 'inn', 'forge']) {
      expect(buildingWord('es', type)).not.toBe(buildingWord('en', type));
    }
    expect(buildingWord('en', 'castle')).toBe('castle');
    expect(MESSAGES.es.seePlan).not.toBe(MESSAGES.en.seePlan);
  });
});

describe('Escape', () => {
  it('closes the building card first, then the district, else nothing', () => {
    expect(escapeAction({ building: true, district: true })).toBe('close-building');
    expect(escapeAction({ building: false, district: true })).toBe('close-district');
    expect(escapeAction({ building: false, district: false })).toBeNull();
  });
});

describe('the places of the lore', () => {
  it('reads the building of each notable place', () => {
    const json = JSON.stringify({
      notable_places: [
        { name: { en: 'A', es: 'B' }, building: 7 },
        { name: { en: 'C', es: 'D' } },
        { name: { en: 'E', es: 'F' }, building: null },
      ],
    });
    expect([...placesOfLore(json)]).toEqual([[7, { en: 'A', es: 'B' }]]);
    expect(placesOfLore('nope').size).toBe(0);
    expect(placesOfLore('{}').size).toBe(0);
  });
});

describe('the buildings of the map to click', () => {
  it('draws one outline per classified building, numbered as the sidecar', () => {
    const model = buildMapModel(built.raw, built.profile.districts, plans.buildings);
    expect(model.buildingHits.length).toBe(plans.buildings.length);
    expect(model.buildingHits[5].index).toBe(5);
    expect(buildMapModel(built.raw, built.profile.districts).buildingHits).toEqual([]);
  });
});
