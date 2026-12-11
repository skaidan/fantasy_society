import { createRng, resolveRng } from '../../src/utils/random';

describe('createRng', () => {
  it('is deterministic for a given seed', () => {
    const a = createRng(42);
    const b = createRng(42);
    expect([a.next(), a.next(), a.next()]).toEqual([b.next(), b.next(), b.next()]);
  });

  it('keeps int, range and pick within bounds', () => {
    const rng = createRng(7);
    for (let i = 0; i < 200; i++) {
      const n = rng.int(5);
      expect(n).toBeGreaterThanOrEqual(0);
      expect(n).toBeLessThan(5);
      const r = rng.range(-2, 2);
      expect(r).toBeGreaterThanOrEqual(-2);
      expect(r).toBeLessThanOrEqual(2);
      expect(['a', 'b', 'c']).toContain(rng.pick(['a', 'b', 'c']));
    }
    expect(createRng(1).bool(1)).toBe(true);
    expect(createRng(1).bool(0)).toBe(false);
  });

  it('resolveRng prefers rng, then seed', () => {
    const rng = createRng(3);
    expect(resolveRng({ rng })).toBe(rng);
    expect(resolveRng({ seed: 3 }).next()).toBe(createRng(3).next());
    expect(typeof resolveRng().next()).toBe('number');
  });
});
