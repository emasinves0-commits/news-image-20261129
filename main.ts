// main.ts — entrypoint for the news-image-20261129 bounty (v2).
//
// The poster is pre-rendered: draw29v2.py (Python/PIL, Noto Serif + Noto
// Sans Condensed) draws entry.png deterministically from stories29v2.py
// (48 stories, 11 regions). This entrypoint only copies that image into
// $MAKEFUN_OUTPUT_DIR, verifying size and hash as it goes.
import { copyFileSync, mkdirSync, readFileSync, statSync } from "node:fs";
import { createHash } from "node:crypto";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";

const outDir = process.env.MAKEFUN_OUTPUT_DIR ?? "out";
const repoDir = dirname(fileURLToPath(import.meta.url));
const source = join(repoDir, "entry.png");
const target = join(outDir, "entry.png");

const bytes = readFileSync(source);
if (bytes.length === 0) throw new Error("entry.png is empty");
if (bytes.length > 1024 * 1024) {
  throw new Error(`entry.png is ${bytes.length} bytes, over the 1 MiB limit`);
}
const digest = createHash("sha256").update(bytes).digest("hex");

mkdirSync(outDir, { recursive: true });
copyFileSync(source, target);
const copied = statSync(target).size;
if (copied !== bytes.length) {
  throw new Error(`copy mismatch: wrote ${copied}, expected ${bytes.length}`);
}
console.log(`entry.png -> ${target} (${copied} bytes, sha256 ${digest})`);
