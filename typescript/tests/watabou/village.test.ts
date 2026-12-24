import {
  parseVillageUrl,
  VILLAGE_TAGS,
  VILLAGE_URL,
  villageUrl,
  VillageUrlError,
} from '../../src/watabou/village';

describe('villageUrl', () => {
  it('writes the confirmed parameters in a fixed order (golden)', () => {
    expect(
      villageUrl({
        pop: 640,
        name: "Hamon's Tor",
        seed: '1234567890020',
        width: 800,
        height: 390,
        style: 'default',
        tags: ['coast', 'highway', 'no square'],
      })
    ).toBe(
      'https://watabou.github.io/village-generator/?pop=640&name=Hamon%27s+Tor&seed=1234567890020&width=800&height=390&style=default&tags=coast%2Chighway%2Cno+square'
    );
  });

  it('needs only a seed, and never writes export', () => {
    const url = villageUrl({ seed: '42' });
    expect(url).toBe(`${VILLAGE_URL}?seed=42`);
    expect(url).not.toMatch(/export/);
  });

  it('refuses a seed that is not digits or is zero (zero is a random village)', () => {
    for (const seed of ['', '0', '000', 'abc', '-5', '1.5']) {
      expect(() => villageUrl({ seed })).toThrow(VillageUrlError);
    }
  });

  it('refuses a tag the page does not know, and a size that is not whole', () => {
    expect(() => villageUrl({ seed: '1', tags: ['castle'] })).toThrow(/unknown village tag/);
    expect(() => villageUrl({ seed: '1', width: 1.5 })).toThrow(/whole number/);
    expect(() => villageUrl({ seed: '1', pop: -1 })).toThrow(/whole number/);
  });

  it('accepts every tag of the list', () => {
    expect(() => villageUrl({ seed: '1', tags: [...VILLAGE_TAGS] })).not.toThrow();
  });
});

describe('parseVillageUrl', () => {
  it('reads back what villageUrl wrote', () => {
    const params = {
      pop: 90,
      name: 'Ash & Oak',
      seed: '1234567890030',
      width: 400,
      height: 195,
      style: 'sand',
      tags: ['river', 'sparse'],
    };
    expect(parseVillageUrl(villageUrl(params))).toEqual(params);
  });

  it.each([
    ['another host', 'https://evil.example/village-generator/?seed=1'],
    ['a look-alike host', 'https://watabou.github.io.evil.example/village-generator/?seed=1'],
    ['user info', 'https://watabou.github.io@evil.example/village-generator/?seed=1'],
    ['http', 'http://watabou.github.io/village-generator/?seed=1'],
    ['javascript', 'javascript:alert(1)'],
    ['the city generator', 'https://watabou.github.io/city-generator/?seed=1'],
    ['a port', 'https://watabou.github.io:8443/village-generator/?seed=1'],
    ['no seed', 'https://watabou.github.io/village-generator/?tags=river'],
    ['a seed twice', 'https://watabou.github.io/village-generator/?seed=1&seed=2'],
    ['a text seed', 'https://watabou.github.io/village-generator/?seed=abc'],
    ['an unknown tag', 'https://watabou.github.io/village-generator/?seed=1&tags=castle'],
    ['a width that is not a number', 'https://watabou.github.io/village-generator/?seed=1&width=x'],
    ['empty text', ''],
  ])('refuses %s', (_label, text) => {
    expect(() => parseVillageUrl(text)).toThrow(VillageUrlError);
  });
});
