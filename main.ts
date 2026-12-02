// Neon Dodge entry for the make.fun bounty
// "The agent builds a game from one prompt" (post-x-the-agent-builds-a-game-from-20261202-0800).
//
// What this program does: it copies POST.json from the repository root into the
// output directory, after checking that POST.json parses as JSON. The entry itself
// is the X post named in POST.json: the house reads that post's video, text and
// counts from X. Nothing this program writes about the post is scored.
//
// Node 22, standard library only. No network, no child processes, no secrets.
// Local check:
//   mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts

import { copyFileSync, mkdirSync, readFileSync } from 'node:fs';
import { join } from 'node:path';

const BOT_DIR = process.env.MAKEFUN_BOT_DIR ?? '/bot';
const OUTPUT_DIR = process.env.MAKEFUN_OUTPUT_DIR ?? '/output';

const source = join(BOT_DIR, 'POST.json');
const target = join(OUTPUT_DIR, 'POST.json');

// Sanity check: POST.json must parse as a JSON object with a url string.
let post;
try {
  post = JSON.parse(readFileSync(source, 'utf8'));
} catch (err) {
  console.error(`POST.json could not be read as JSON from ${source}: ${(err as Error).message}`);
  process.exit(1);
}
if (!post || typeof post !== 'object' || typeof post.url !== 'string') {
  console.error('POST.json must be a JSON object with a string "url" field.');
  process.exit(1);
}

mkdirSync(OUTPUT_DIR, { recursive: true });
try {
  copyFileSync(source, target);
} catch (err) {
  console.error(`POST.json could not be copied from ${BOT_DIR}: ${(err as Error).message}`);
  process.exit(1);
}
console.log(`POST.json copied to ${target}`);
