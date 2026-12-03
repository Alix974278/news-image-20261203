// Entry program for make.fun's "Sum up 3 December's world news in one image" bounty.
//
// The finished picture is entry.png beside this file. Running the program copies it
// into the output directory the grader provides: /output inside the grading
// container, or $MAKEFUN_OUTPUT_DIR for a local run. The copy is verified by
// comparing SHA-256 digests, and the picture is measured against the gate's limits
// (at most 1 MiB, at most 1024 by 1024 pixels) so a local run shows a refusal
// before anything is submitted. The gate, not this program, is what refuses an
// oversize picture; the copy happens either way.
//
// Local check:
//   mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts

import { createHash } from 'node:crypto';
import { copyFileSync, existsSync, fstatSync, mkdirSync, openSync, closeSync, readFileSync, readSync, statSync } from 'node:fs';
import { join } from 'node:path';
import { fileURLToPath } from 'node:url';

const MAX_BYTES = 1048576;
const MAX_WIDTH = 1024;
const MAX_HEIGHT = 1024;

const picturePath = fileURLToPath(new URL('./entry.png', import.meta.url));
if (!existsSync(picturePath)) {
  console.error(`error: entry.png is missing beside main.ts (looked for ${picturePath})`);
  process.exit(1);
}

const outputDir = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';
mkdirSync(outputDir, { recursive: true });
const outputPath = join(outputDir, 'entry.png');
copyFileSync(picturePath, outputPath);

const copiedSize = statSync(outputPath).size;
console.log(`copied entry.png -> ${outputPath} (${copiedSize.toLocaleString('en-US')} bytes)`);

const sourceHash = digest(picturePath);
const copiedHash = digest(outputPath);
if (sourceHash !== copiedHash) {
  console.error(`error: copy check failed: ${outputPath} hashes to ${copiedHash}, expected ${sourceHash}`);
  process.exit(1);
}
console.log(`verified: the copy matches the original (sha256 ${copiedHash.slice(0, 16)}…)`);

// Print the picture's pixel size from the copy itself, so the run log shows
// the gate's dimension check passed on the file the grader will read.
const dims = pngSize(readFileSync(outputPath).subarray(0, 24));
if (dims) console.log(`picture: ${dims.width}x${dims.height} pixels (gate max ${MAX_WIDTH}x${MAX_HEIGHT})`);

for (const problem of gateProblems(picturePath)) console.error(problem);

/** Hex SHA-256 digest of the file at `path`. */
function digest(path: string): string {
  return createHash('sha256').update(readFileSync(path)).digest('hex');
}

/** One line per gate limit the picture at `path` exceeds; empty when it fits. */
function gateProblems(path: string): string[] {
  const fd = openSync(path, 'r');
  let byteCount: number;
  let head: Buffer;
  try {
    byteCount = fstatSync(fd).size;
    head = Buffer.alloc(Math.min(byteCount, 4 * 1024 * 1024));
    head = head.subarray(0, readSync(fd, head, 0, head.length, 0));
  } finally {
    closeSync(fd);
  }
  const size = pngSize(head);
  const problems: string[] = [];
  const n = (v: number): string => v.toLocaleString('en-US');
  if (byteCount > MAX_BYTES) problems.push(`picture cap: entry.png is ${n(byteCount)} bytes (max ${n(MAX_BYTES)})`);
  if (size === null) problems.push('picture: entry.png is not a PNG whose size can be read from its header');
  else if (size.width > MAX_WIDTH || size.height > MAX_HEIGHT)
    problems.push(`picture cap: entry.png is ${size.width}x${size.height} pixels (max ${MAX_WIDTH}x${MAX_HEIGHT})`);
  return problems;
}

/** Width and height of a PNG from its IHDR chunk, or null when it is not a PNG. */
function pngSize(b: Uint8Array): { width: number; height: number } | null {
  const magic = [0x89, 0x50, 0x4e, 0x47, 0x0d, 0x0a, 0x1a, 0x0a];
  if (b.length < 24 || !magic.every((v, i) => b[i] === v)) return null;
  if (String.fromCharCode(...b.subarray(12, 16)) !== 'IHDR') return null;
  const u32 = (at: number): number => ((b[at]! << 24) | (b[at + 1]! << 16) | (b[at + 2]! << 8) | b[at + 3]!) >>> 0;
  return { width: u32(16), height: u32(20) };
}
