import { readFileSync } from 'fs';
import { join } from 'path';
import { readWorld } from '../src/lib';
import {
  burgItems,
  filterBurgs,
  fold,
  groupByState,
  mapLinkOf,
  NO_STATE,
  stateItems,
} from '../src/worldList';

const FIXTURES = join(__dirname, '..', '..', 'typescript', 'tests', 'azgaar', 'fixtures');
const world = readWorld(readFileSync(join(FIXTURES, 'world-full.json')));
const burgs = burgItems(world);

describe('the burg list', () => {
  it('has every burg, with its state and kind', () => {
    expect(burgs.map((b) => b.id).sort((a, b) => a - b)).toEqual([1, 2, 3, 16, 20, 30, 69, 94]);
    const hamon = burgs.find((b) => b.id === 20);
    expect(hamon).toMatchObject({ name: "Hamon's Tor", group: 'village', stateName: 'Launland' });
  });

  it('lists the states that have burgs, by name, with their count', () => {
    const states = stateItems(burgs);
    expect(states.map((s) => s.name)).toEqual([...states.map((s) => s.name)].sort());
    expect(states.reduce((sum, s) => sum + s.burgs, 0)).toBe(8);
    expect(states.find((s) => s.name === 'Launland')?.burgs).toBe(2);
  });

  it('filters by state, by words and by both', () => {
    const launland = stateItems(burgs).find((s) => s.name === 'Launland');
    const inState = filterBurgs(burgs, { stateId: launland?.id });
    expect(inState.map((b) => b.id).sort((a, b) => a - b)).toEqual([3, 20]);
    expect(filterBurgs(burgs, { query: 'village' }).map((b) => b.id)).toEqual([20, 30]);
    expect(filterBurgs(burgs, { query: 'HAMON' }).map((b) => b.id)).toEqual([20]);
    expect(filterBurgs(burgs, { query: 'vil launland' }).map((b) => b.id)).toEqual([20]);
    expect(filterBurgs(burgs, { query: '94' }).map((b) => b.name)).toEqual(['Castrum Decimum']);
    expect(filterBurgs(burgs, { query: 'zzz' })).toEqual([]);
    expect(filterBurgs(burgs, { stateId: launland?.id, query: 'zassen' })).toEqual([]);
    expect(filterBurgs(burgs, {})).toHaveLength(8);
  });

  it('finds a name without its accents and in any case', () => {
    expect(fold('Ñandú Ça')).toBe('nandu ca');
    const list = [{ ...burgs[0]!, name: 'Ñandú' }];
    expect(filterBurgs(list, { query: 'nandu' })).toHaveLength(1);
  });

  it('groups burgs under their states, the burgs of no state last', () => {
    const odd = [
      ...burgs,
      { ...burgs[0]!, id: 500, name: 'Wild', stateId: NO_STATE, stateName: undefined },
    ];
    const groups = groupByState(odd);
    expect(groups.at(-1)).toMatchObject({ stateId: NO_STATE });
    const names = groups.slice(0, -1).map((g) => g.stateName ?? '');
    expect(names).toEqual([...names].sort());
    for (const group of groups) {
      const sorted = group.burgs.map((b) => b.name);
      expect(sorted).toEqual([...sorted].sort((a, b) => a.localeCompare(b)));
    }
    expect(groups.flatMap((g) => g.burgs)).toHaveLength(9);
  });
});

describe('the map link of a burg', () => {
  const burg = (id: number) => world.burgs.find((b) => b.id === id)!;

  it('is a city link for a city and a village link for a village, on watabou', () => {
    const city = mapLinkOf(burg(2));
    expect(city?.kind).toBe('city');
    expect(city?.url).toMatch(/^https:\/\/watabou\.github\.io\/city-generator\//);
    const village = mapLinkOf(burg(20));
    expect(village?.kind).toBe('village');
    expect(village?.url).toMatch(/^https:\/\/watabou\.github\.io\/village-generator\//);
  });

  it('is a village link for a fort, a group Azgaar gives no map, by its people', () => {
    expect(mapLinkOf(burg(94))?.kind).toBe('village');
  });

  it('refuses an address that is not https, or not watabou for the links the library writes', () => {
    const base = burg(2);
    const withLink = (kind: 'city' | 'custom', url: string) => ({
      ...base,
      link: { ...base.link, kind, url },
    });
    expect(
      mapLinkOf(withLink('city', 'http://watabou.github.io/city-generator/?seed=1'))
    ).toBeUndefined();
    expect(mapLinkOf(withLink('city', 'https://example.com/x'))).toBeUndefined();
    expect(mapLinkOf(withLink('custom', 'javascript:alert(1)'))).toBeUndefined();
    expect(mapLinkOf(withLink('custom', 'https://user:pw@example.com/x'))).toBeUndefined();
    expect(mapLinkOf(withLink('custom', 'not a url'))).toBeUndefined();
    expect(mapLinkOf(withLink('custom', 'https://example.com/my-map'))?.host).toBe('example.com');
  });
});

describe('the search by group', () => {
  const burgs = [
    { id: 1, name: 'A', group: 'hamlet', stateId: 0, stateName: undefined, people: 1 },
  ];

  it('finds a burg by its group in either language', () => {
    for (const query of ['hamlet', 'caserio', 'Caserío']) {
      expect(filterBurgs(burgs, { query })).toHaveLength(1);
    }
    expect(filterBurgs(burgs, { query: 'ciudad' })).toHaveLength(0);
  });
});
