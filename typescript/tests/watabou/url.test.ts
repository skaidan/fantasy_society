import { exportUrl, parseWatabouUrl, profileSeed, WatabouUrlError } from '../../src/watabou/url';

const EXAMPLE =
  'https://watabou.github.io/city-generator/?size=26&seed=9596342540477&name=T%C3%A2rg%C8%99oru%20Varului&population=6283&citadel=0&urban_castle=0&plaza=0&temple=0&walls=0&shantytown=0&coast=0&river=0&greens=0&gates=-1';

describe('parseWatabouUrl', () => {
  it('reads the example URL', () => {
    const parsed = parseWatabouUrl(EXAMPLE);
    expect(parsed.params.name).toBe('Târgșoru Varului');
    expect(parsed.params.population).toBe(6283);
    expect(parsed.params.size).toBe(26);
    expect(parsed.params.seed).toBe(9596342540477);
    expect(parsed.params.seedText).toBe('9596342540477');
    expect(parsed.params.others).toEqual({
      citadel: 0,
      urban_castle: 0,
      plaza: 0,
      temple: 0,
      walls: 0,
      shantytown: 0,
      coast: 0,
      river: 0,
      greens: 0,
      gates: -1,
    });
    // the clean URL keeps the order and writes the name encoded
    expect(parsed.url).toBe(EXAMPLE);
  });

  it('accepts the path with or without a slash and index.html, and trims', () => {
    for (const path of ['city-generator/', 'city-generator', 'city-generator/index.html']) {
      expect(parseWatabouUrl(`  https://watabou.github.io/${path}?seed=1 `).params.seed).toBe(1);
    }
    expect(parseWatabouUrl('https://watabou.github.io/city-generator/').url).toBe(
      'https://watabou.github.io/city-generator/'
    );
  });

  it('copes with missing parameters', () => {
    const parsed = parseWatabouUrl('https://watabou.github.io/city-generator/?size=10');
    expect(parsed.params.name).toBeUndefined();
    expect(parsed.params.population).toBeUndefined();
    expect(parsed.params.seed).toBeUndefined();
  });

  it('decodes names with plus signs and accents the same way the page does', () => {
    const parsed = parseWatabouUrl(
      'https://watabou.github.io/city-generator/?name=Fort+Blanc&seed=7'
    );
    expect(parsed.params.name).toBe('Fort Blanc');
    expect(parsed.url).toContain('name=Fort%20Blanc');
  });

  it('drops export and the fragment from the clean URL', () => {
    const parsed = parseWatabouUrl(
      'https://watabou.github.io/city-generator/?seed=5&export=svg#top'
    );
    expect(parsed.url).toBe('https://watabou.github.io/city-generator/?seed=5');
  });

  it.each([
    ['another host', 'https://example.com/city-generator/?seed=1'],
    ['a subdomain trick', 'https://watabou.github.io.evil.com/city-generator/?seed=1'],
    ['a look-alike host', 'https://watabou-github.io/city-generator/'],
    ['http', 'http://watabou.github.io/city-generator/?seed=1'],
    ['javascript:', 'javascript:alert(1)'],
    ['data:', 'data:text/html,<script>1</script>'],
    ['file:', 'file:///etc/passwd'],
    ['userinfo as host', 'https://watabou.github.io@evil.com/city-generator/'],
    ['userinfo in front', 'https://evil.com@watabou.github.io/city-generator/'],
    ['a password', 'https://user:pw@watabou.github.io/city-generator/'],
    ['a port', 'https://watabou.github.io:8443/city-generator/'],
    ['another path', 'https://watabou.github.io/village-generator/'],
    ['a deeper path', 'https://watabou.github.io/city-generator/../evil'],
    ['the root', 'https://watabou.github.io/'],
    ['not a URL', 'watabou city'],
    ['empty', '   '],
  ])('refuses %s', (_label, text) => {
    expect(() => parseWatabouUrl(text)).toThrow(WatabouUrlError);
  });

  it('refuses a parameter that appears twice', () => {
    expect(() =>
      parseWatabouUrl('https://watabou.github.io/city-generator/?seed=1&seed=2')
    ).toThrow('the parameter "seed" appears twice');
  });

  it('refuses a population that is not a number', () => {
    expect(() =>
      parseWatabouUrl('https://watabou.github.io/city-generator/?population=many')
    ).toThrow('"population" must be a number');
  });

  it('refuses a non-string input without crashing', () => {
    expect(() => parseWatabouUrl(undefined as unknown as string)).toThrow(WatabouUrlError);
  });
});

describe('exportUrl', () => {
  it('adds export=json after the other parameters', () => {
    const url = exportUrl(parseWatabouUrl(EXAMPLE));
    expect(url).toBe(`${EXAMPLE}&export=json`);
    expect(parseWatabouUrl(url).url).toBe(EXAMPLE);
  });

  it('replaces any export and works without parameters', () => {
    const parsed = parseWatabouUrl('https://watabou.github.io/city-generator/?export=svg&seed=3');
    expect(exportUrl(parsed)).toBe('https://watabou.github.io/city-generator/?seed=3&export=json');
    expect(exportUrl(parseWatabouUrl('https://watabou.github.io/city-generator/'))).toBe(
      'https://watabou.github.io/city-generator/?export=json'
    );
  });
});

describe('profileSeed', () => {
  it('uses the URL seed when it is a safe integer', () => {
    expect(profileSeed(parseWatabouUrl(EXAMPLE))).toBe(9596342540477);
    expect(profileSeed(parseWatabouUrl('https://watabou.github.io/city-generator/?seed=-5'))).toBe(
      -5
    );
  });

  it('maps any other seed to a fixed number', () => {
    const big = parseWatabouUrl(
      'https://watabou.github.io/city-generator/?seed=99999999999999999999'
    );
    const word = parseWatabouUrl('https://watabou.github.io/city-generator/?seed=hello');
    for (const parsed of [big, word]) {
      const seed = profileSeed(parsed);
      expect(Number.isSafeInteger(seed)).toBe(true);
      expect(seed).toBeGreaterThanOrEqual(0);
      expect(seed).toBeLessThan(2 ** 32);
      expect(profileSeed(parsed)).toBe(seed);
    }
    expect(profileSeed(big)).not.toBe(profileSeed(word));
    expect(profileSeed(word)).toBe(0x4f9f2cab); // FNV-1a of "hello"
  });

  it('hashes the clean URL when there is no seed', () => {
    const a = parseWatabouUrl('https://watabou.github.io/city-generator/?size=10');
    const b = parseWatabouUrl('https://watabou.github.io/city-generator/?size=11');
    expect(profileSeed(a)).not.toBe(profileSeed(b));
    expect(profileSeed(a)).toBe(profileSeed(parseWatabouUrl(a.url)));
  });
});
