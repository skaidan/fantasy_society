import { unzipSync } from 'fflate';
import {
  exportWholeWorld,
  TURN_MS,
  type WorldExportEngine,
  type WorldExportHooks,
  type WorldStep,
} from '../src/worldExport';
import { ZipBuilder, zipFiles } from '../src/zip';

/** A world of `towns` burgs: a step per town and pass, then the index, as Python makes them. */
function fakeEngine(towns: number, skipped = 0) {
  const steps: WorldStep[] = [];
  const all: Record<string, string> = {};
  const push = (files: Record<string, string>, step: Partial<WorldStep>): void => {
    Object.assign(all, files);
    steps.push({
      files,
      phase: 'writing',
      number: 0,
      total: towns,
      finished: false,
      written: 0,
      skipped,
      messages: [],
      ...step,
    });
  };
  for (let n = 1; n <= towns; n++) push({}, { phase: 'generating', number: n });
  for (let n = 1; n <= towns; n++)
    push({ [`Town ${n}/Town ${n}.md`]: `# Ñ ${n}\n` }, { number: n });
  push({ 'Index.md': '# Índice\n' }, { phase: 'index', number: 1, total: 1, finished: true });
  let taken = 0;
  const calls: string[] = [];
  const engine: WorldExportEngine = {
    start: (...args) => {
      calls.push(`start ${args.join(',')}`);
    },
    step: (count) => {
      expect(count).toBe(1);
      return steps[taken++]!;
    },
    cancel: () => {
      calls.push('cancel');
    },
  };
  return { engine, all, calls, taken: () => taken, steps };
}

const options = { format: 'obsidian', lang: 'en', players: false, coherent: false } as const;

function hooks(overrides: Partial<WorldExportHooks> = {}, clock = { at: 0, tick: 0 }) {
  const progress: WorldStep[] = [];
  let yields = 0;
  const value: WorldExportHooks = {
    onProgress: (step) => progress.push(step),
    yieldNow: () => {
      yields++;
      return Promise.resolve();
    },
    now: () => {
      clock.at += clock.tick;
      return clock.at;
    },
    cancelled: () => false,
    ...overrides,
  };
  return { value, progress, yields: () => yields };
}

describe('exportWholeWorld', () => {
  it('makes the zip of exactly the files of the steps, in order, as zipFiles does', async () => {
    const world = fakeEngine(5);
    const h = hooks({}, { at: 0, tick: TURN_MS }); // every step is a turn
    const result = await exportWholeWorld(world.engine, options, h.value);
    expect(result.status).toBe('done');
    if (result.status !== 'done') return;
    expect(result.zip.finish()).toEqual(zipFiles(world.all));
    expect(result.zip.count).toBe(6);
    const read = unzipSync(result.zip.finish());
    expect(new TextDecoder().decode(read['Town 3/Town 3.md'])).toBe('# Ñ 3\n');
    expect(world.calls[0]).toBe('start obsidian,en,false,false,,');
    expect(world.calls).not.toContain('cancel');
  });

  it('takes several steps in a turn and gives the page the event loop between turns', async () => {
    const world = fakeEngine(10); // 21 steps
    const h = hooks({}, { at: 0, tick: 10 }); // a turn is 4 steps (10 ms per clock read)
    await exportWholeWorld(world.engine, options, h.value);
    expect(h.yields()).toBeGreaterThan(2);
    expect(h.yields()).toBeLessThan(21);
    const numbers = h.progress.map((step) => `${step.phase}:${step.number}`);
    expect(numbers[0]).toMatch(/^generating:/);
    expect(numbers[numbers.length - 1]).toBe('index:1');
    // progress never goes back inside a phase
    let last = 0;
    let phase = '';
    for (const step of h.progress) {
      if (step.phase === phase) expect(step.number).toBeGreaterThanOrEqual(last);
      phase = step.phase;
      last = step.number;
    }
  });

  it('stops when cancelled, drops the export and says nothing was made', async () => {
    const world = fakeEngine(10);
    let turns = 0;
    const h = hooks({ cancelled: () => ++turns > 3 }, { at: 0, tick: TURN_MS });
    const result = await exportWholeWorld(world.engine, options, h.value);
    expect(result).toEqual({ status: 'cancelled' });
    expect(world.calls[world.calls.length - 1]).toBe('cancel');
    expect(world.taken()).toBe(3);
  });

  it('reports the burgs that were skipped and their messages', async () => {
    const world = fakeEngine(2, 1);
    world.steps[0]!.messages = ['Error: 7-x.json: boom'];
    const result = await exportWholeWorld(world.engine, options, hooks().value);
    expect(result.status === 'done' && result.skipped).toBe(1);
    expect(result.status === 'done' && result.messages).toEqual(['Error: 7-x.json: boom']);
  });

  it('drops the export and rejects with the error of Python', async () => {
    const world = fakeEngine(3);
    world.engine.step = () => {
      throw new Error('no export is running');
    };
    await expect(exportWholeWorld(world.engine, options, hooks().value)).rejects.toThrow(
      'no export is running'
    );
    expect(world.calls[world.calls.length - 1]).toBe('cancel');
  });

  it('does not start when Python refuses the options', async () => {
    const world = fakeEngine(1);
    world.engine.start = () => {
      throw new Error("no burg of a state named 'Nowhere'");
    };
    await expect(
      exportWholeWorld(world.engine, { ...options, state: 'Nowhere' }, hooks().value)
    ).rejects.toThrow('Nowhere');
  });
});

describe('ZipBuilder', () => {
  it('gives the same bytes added in pieces as all at once', () => {
    const files = { 'a.md': 'á\n', 'dir/b.md': 'b\n', 'c.json': '{}' };
    const zip = new ZipBuilder();
    zip.add({ 'a.md': files['a.md'] });
    zip.add({});
    zip.add({ 'dir/b.md': files['dir/b.md'], 'c.json': files['c.json'] });
    expect(zip.finish()).toEqual(zipFiles(files));
    const joined = new Uint8Array(zip.parts().flatMap((part) => [...part]));
    expect(joined).toEqual(zipFiles(files));
  });

  it('is a valid empty zip with no files', () => {
    expect(Object.keys(unzipSync(new ZipBuilder().finish()))).toEqual([]);
  });
});
