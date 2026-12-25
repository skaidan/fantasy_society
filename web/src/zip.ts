/**
 * A tiny zip writer: every file is stored as it is (no compression), so the bytes depend only on
 * the files. File names are UTF-8 (flag bit 11) and the time of every file is 1980-01-01 00:00,
 * the earliest a zip can say, so the same files always give the same zip.
 */

const LOCAL_SIGNATURE = 0x04034b50;
const CENTRAL_SIGNATURE = 0x02014b50;
const END_SIGNATURE = 0x06054b50;
const VERSION = 20;
const UTF8_FLAG = 0x0800;
const DOS_TIME = 0;
const DOS_DATE = (0 << 9) | (1 << 5) | 1; // 1980-01-01 (year 0, month 1, day 1)
const MAX_ENTRIES = 0xffff;
const MAX_BYTES = 0xffffffff;

const CRC_TABLE = ((): Uint32Array => {
  const table = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = c & 1 ? 0xedb88320 ^ (c >>> 1) : c >>> 1;
    table[n] = c >>> 0;
  }
  return table;
})();

/** The CRC-32 (the one zip uses) of some bytes, as an unsigned number. */
export function crc32(bytes: Uint8Array): number {
  let crc = 0xffffffff;
  for (const byte of bytes) crc = CRC_TABLE[(crc ^ byte) & 0xff]! ^ (crc >>> 8);
  return (crc ^ 0xffffffff) >>> 0;
}

interface Entry {
  name: Uint8Array;
  crc: number;
  size: number;
  offset: number;
}

/**
 * A zip made of files added a few at a time (a whole world is made in steps): each file's bytes are
 * kept once, and `parts` hands them over without joining them, so a `Blob` can be made of them
 * without a second copy of the whole zip.
 */
export class ZipBuilder {
  private readonly encoder = new TextEncoder();
  private readonly chunks: Uint8Array[] = [];
  private readonly entries: Entry[] = [];
  private bytes = 0;

  /** How many files were added. */
  get count(): number {
    return this.entries.length;
  }

  /** Add the files `{path: text}` (UTF-8), in the order of the object, after those already added. */
  add(files: Record<string, string>): void {
    for (const [path, text] of Object.entries(files)) {
      if (this.entries.length >= MAX_ENTRIES) throw new RangeError('too many files for a zip');
      const name = this.encoder.encode(path);
      const data = this.encoder.encode(text);
      // a zip of 4 GB or more would need zip64, which this writer does not do
      if (this.bytes + 30 + name.length + data.length + 22 > MAX_BYTES) {
        throw new RangeError('the zip would be too big');
      }
      const head = new Uint8Array(30 + name.length);
      const view = new DataView(head.buffer);
      const crc = crc32(data);
      view.setUint32(0, LOCAL_SIGNATURE, true);
      view.setUint16(4, VERSION, true);
      view.setUint16(6, UTF8_FLAG, true);
      view.setUint16(8, 0, true); // method: stored
      view.setUint16(10, DOS_TIME, true);
      view.setUint16(12, DOS_DATE, true);
      view.setUint32(14, crc, true);
      view.setUint32(18, data.length, true);
      view.setUint32(22, data.length, true);
      view.setUint16(26, name.length, true);
      view.setUint16(28, 0, true);
      head.set(name, 30);
      this.entries.push({ name, crc, size: data.length, offset: this.bytes });
      this.chunks.push(head, data);
      this.bytes += head.length + data.length;
    }
  }

  /** The chunks of the whole zip, in order: what was added, then the directory and the end. */
  parts(): Uint8Array<ArrayBuffer>[] {
    let central = 22;
    for (const { name } of this.entries) central += 46 + name.length;
    if (this.bytes + central > MAX_BYTES) throw new RangeError('the zip would be too big');
    const tail = new Uint8Array(new ArrayBuffer(central));
    const view = new DataView(tail.buffer);
    let at = 0;
    for (const { name, crc, size, offset } of this.entries) {
      view.setUint32(at, CENTRAL_SIGNATURE, true);
      view.setUint16(at + 4, VERSION, true); // made by
      view.setUint16(at + 6, VERSION, true); // needed to extract
      view.setUint16(at + 8, UTF8_FLAG, true);
      view.setUint16(at + 10, 0, true);
      view.setUint16(at + 12, DOS_TIME, true);
      view.setUint16(at + 14, DOS_DATE, true);
      view.setUint32(at + 16, crc, true);
      view.setUint32(at + 20, size, true);
      view.setUint32(at + 24, size, true);
      view.setUint16(at + 28, name.length, true);
      // extra field, comment, disk number, internal and external attributes: all zero
      view.setUint32(at + 42, offset, true);
      tail.set(name, at + 46);
      at += 46 + name.length;
    }
    view.setUint32(at, END_SIGNATURE, true);
    view.setUint16(at + 8, this.entries.length, true);
    view.setUint16(at + 10, this.entries.length, true);
    view.setUint32(at + 12, at, true);
    view.setUint32(at + 16, this.bytes, true);
    return [...(this.chunks as Uint8Array<ArrayBuffer>[]), tail];
  }

  /** The zip as one array of bytes. */
  finish(): Uint8Array<ArrayBuffer> {
    const parts = this.parts();
    const out = new Uint8Array(new ArrayBuffer(parts.reduce((sum, part) => sum + part.length, 0)));
    let at = 0;
    for (const part of parts) {
      out.set(part, at);
      at += part.length;
    }
    return out;
  }
}

/** A zip of the files `{path: text}` (UTF-8), in the order of the object. */
export function zipFiles(files: Record<string, string>): Uint8Array<ArrayBuffer> {
  const zip = new ZipBuilder();
  zip.add(files);
  return zip.finish();
}
