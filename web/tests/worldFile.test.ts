import { readFileSync, readdirSync } from 'fs';
import { join } from 'path';
import { gzipSync } from 'zlib';
import {
  gunzip,
  loadWorldBytes,
  readWorldBytes,
  WorldFileError,
  worldFilesJson,
  type WorldStep,
} from '../src/worldFile';

const ROOT = join(__dirname, '..', '..');
const FIXTURES = join(ROOT, 'typescript', 'tests', 'azgaar', 'fixtures');
const WHOLE = join(ROOT, 'python', 'tests', 'data', 'whole');
const bytes = (name: string): Uint8Array => new Uint8Array(readFileSync(join(FIXTURES, name)));

async function refusal(data: Uint8Array): Promise<WorldFileError> {
  try {
    await readWorldBytes(data);
  } catch (error) {
    expect(error).toBeInstanceOf(WorldFileError);
    return error as WorldFileError;
  }
  throw new Error('the file was accepted');
}

describe('reading a world file', () => {
  it.each(['world-full.json', 'world-minimal.json', 'world.map'])(
    'reads %s, the file types the command line reads',
    async (name) => {
      const world = await readWorldBytes(bytes(name));
      expect(world.burgs).toHaveLength(8);
      expect(world.seed).toBe('123456789');
    }
  );

  it('reads a gzip of a world, which the library alone cannot read in a browser', async () => {
    const world = await readWorldBytes(new Uint8Array(gzipSync(bytes('world.map'))));
    expect(world.burgs).toHaveLength(8);
    expect(await gunzip(new Uint8Array(gzipSync(Buffer.from('abc'))))).toEqual(
      new Uint8Array([97, 98, 99])
    );
  });

  it('reads a .map saved as base64', async () => {
    const plain = readFileSync(join(FIXTURES, 'world.map'), 'utf-8');
    const encoded = Buffer.from(encodeURIComponent(plain)).toString('base64');
    const world = await readWorldBytes(new TextEncoder().encode(encoded));
    expect(world.burgs).toHaveLength(8);
  });
});

describe('a file that is not an Azgaar export is refused', () => {
  it.each([
    ['text', 'hello world'],
    ['json that is not a world', '{"hello": 1}'],
    ['a watabou city', readFileSync(join(ROOT, 'data', 'samples', 'moonlight.json'), 'utf-8')],
    ['json that does not parse', '{"info": '],
  ])('%s', async (_name, text) => {
    const error = await refusal(new TextEncoder().encode(text));
    expect(error.problem).toBe('notAzgaar');
    expect(error.detail).not.toBe('');
  });

  it('an empty file, a gzip of nothing useful and a file with no burgs', async () => {
    expect((await refusal(new Uint8Array())).problem).toBe('notAzgaar');
    expect((await refusal(new Uint8Array(gzipSync(Buffer.from('nope'))))).problem).toBe(
      'notAzgaar'
    );
    expect((await refusal(new Uint8Array([0x1f, 0x8b, 8, 0, 0]))).problem).toBe('notAzgaar');
  });
});

describe('the profiles of a world', () => {
  it('are the files `fantasy-city world --profiles` writes, byte for byte', async () => {
    const { world, filesJson } = await loadWorldBytes(bytes('world-full.json'));
    const files = JSON.parse(filesJson) as Array<{ name: string; profile: unknown }>;
    expect(world.burgs).toHaveLength(files.length);
    const committed = readdirSync(WHOLE).sort();
    expect(files.map((file) => file.name).sort()).toEqual(committed);
    for (const file of files) {
      const want = JSON.parse(readFileSync(join(WHOLE, file.name), 'utf-8'));
      expect(file.profile).toEqual(want);
    }
  });

  it('report their progress', async () => {
    const world = await readWorldBytes(bytes('world-full.json'));
    const steps: WorldStep[] = [];
    await worldFilesJson(world, (step) => void steps.push(step));
    expect(steps).toEqual([{ step: 'profiles', done: 8, total: 8 }]);
    const loading: string[] = [];
    await loadWorldBytes(bytes('world.map'), (step) => void loading.push(step.step));
    expect(loading).toEqual(['parsing', 'profiles']);
  });
});
