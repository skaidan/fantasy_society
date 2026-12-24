import { unzipSync } from 'fflate';
import { crc32, zipFiles } from '../src/zip';

const bytes = (text: string): Uint8Array => new TextEncoder().encode(text);

describe('crc32', () => {
  it('matches the known check values', () => {
    expect(crc32(bytes('123456789'))).toBe(0xcbf43926);
    expect(crc32(new Uint8Array(0))).toBe(0);
    expect(crc32(bytes('The quick brown fox jumps over the lazy dog'))).toBe(0x414fa339);
  });
});

describe('zipFiles', () => {
  const files = {
    'Index.md': '# Índice\nline\n',
    'People/Mara Holt.md': 'ñandú — "x"\n',
    'empty.txt': '',
  };

  it('is read back by an independent unzip with the same names and bytes', () => {
    const read = unzipSync(zipFiles(files));
    expect(Object.keys(read)).toEqual(Object.keys(files));
    for (const [name, text] of Object.entries(files)) {
      expect(new TextDecoder().decode(read[name])).toBe(text);
    }
  });

  it('has the structure of a zip: signatures, counts, offsets, stored, UTF-8 names', () => {
    const zip = zipFiles(files);
    const view = new DataView(zip.buffer, zip.byteOffset, zip.byteLength);
    const end = zip.length - 22;
    expect(view.getUint32(end, true)).toBe(0x06054b50);
    expect(view.getUint16(end + 8, true)).toBe(3);
    expect(view.getUint16(end + 10, true)).toBe(3);
    const centralSize = view.getUint32(end + 12, true);
    const centralStart = view.getUint32(end + 16, true);
    expect(centralStart + centralSize).toBe(end);
    let at = centralStart;
    let local = 0;
    for (const [name, text] of Object.entries(files)) {
      const nameBytes = bytes(name);
      const data = bytes(text);
      expect(view.getUint32(at, true)).toBe(0x02014b50);
      expect(view.getUint16(at + 8, true) & 0x0800).toBe(0x0800);
      expect(view.getUint16(at + 10, true)).toBe(0); // stored
      expect(view.getUint16(at + 14, true)).toBe(0x21); // 1980-01-01
      expect(view.getUint32(at + 16, true)).toBe(crc32(data));
      expect(view.getUint32(at + 20, true)).toBe(data.length);
      expect(view.getUint32(at + 24, true)).toBe(data.length);
      expect(view.getUint32(at + 42, true)).toBe(local);
      expect(view.getUint32(local, true)).toBe(0x04034b50);
      expect(view.getUint16(local + 26, true)).toBe(nameBytes.length);
      expect(zip.subarray(local + 30, local + 30 + nameBytes.length)).toEqual(nameBytes);
      expect(zip.subarray(at + 46, at + 46 + nameBytes.length)).toEqual(nameBytes);
      local += 30 + nameBytes.length + data.length;
      at += 46 + nameBytes.length;
    }
    expect(local).toBe(centralStart);
    expect(at).toBe(end);
  });

  it('gives the same bytes every time', () => {
    expect(zipFiles(files)).toEqual(zipFiles({ ...files }));
  });

  it('makes an empty zip of the end record alone', () => {
    const zip = zipFiles({});
    expect(zip.length).toBe(22);
    expect(Object.keys(unzipSync(zip))).toEqual([]);
  });
});
