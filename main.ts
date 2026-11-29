// main.ts — entrypoint for news-image-20261128 REFRESH (20261128b).
// Node 22, standard library only. The graded program copies the
// pre-rendered broadsheet (entry.png, drawn in this session by
// draw.py from the validated story data in data.py) byte-for-byte
// to the output directory, after checking the file rules from
// RULES.txt: PNG signature, at most 1 MiB, at most 1024x1024,
// whole file through its IEND chunk. It never writes anything else
// and never touches the network, so two runs produce identical
// bytes.
import { copyFileSync, readFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const src = join(here, "entry.png");
const outDir = process.env.MAKEFUN_OUTPUT_DIR;
if (!outDir) {
  throw new Error("MAKEFUN_OUTPUT_DIR is not set");
}
const out = join(outDir, "entry.png");

const buf = readFileSync(src);
if (buf.length > 1048576) {
  throw new Error(`entry.png is ${buf.length} bytes, over the 1 MiB cap`);
}
const PNG_MAGIC = Buffer.from([0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a]);
if (!buf.subarray(0, 8).equals(PNG_MAGIC)) {
  throw new Error("entry.png is not a PNG");
}
const width = buf.readUInt32BE(16);
const height = buf.readUInt32BE(20);
if (width > 1024 || height > 1024) {
  throw new Error(`entry.png is ${width}x${height}, over the 1024x1024 cap`);
}
const IEND = Buffer.from([0x00, 0x00, 0x00, 0x00, 0x49, 0x45, 0x4e, 0x44,
  0xae, 0x42, 0x60, 0x82]);
if (!buf.subarray(buf.length - 12).equals(IEND)) {
  throw new Error("entry.png does not end with a whole IEND chunk");
}
copyFileSync(src, out);
const copied = readFileSync(out);
if (!copied.equals(buf)) {
  throw new Error("copied bytes differ from entry.png");
}
console.log(`entry.png ${width}x${height} ${buf.length} bytes`);
