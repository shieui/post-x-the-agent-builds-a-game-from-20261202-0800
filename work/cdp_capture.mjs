// Capture real gameplay frames of Neon Dodge via CDP.
// Launches headless Chromium, loads the game with ?autoplay=1, and screenshots
// it at ~10 fps while the game actually runs. Frames land in work/frames/.
import { spawn } from 'node:child_process';
import { writeFileSync, mkdirSync } from 'node:fs';

const CHROME = process.env.HOME + '/.cache/ms-playwright/chromium-1255/chrome-linux64/chrome';
const GAME = 'file:///home/hatch/workspace/makefun/entries/post-x-the-agent-builds-a-game-from-20261202-0800/game/index.html?autoplay=1&seed=20261202';
const OUT = '/home/hatch/workspace/makefun/entries/post-x-the-agent-builds-a-game-from-20261202-0800/work/frames';
mkdirSync(OUT, { recursive: true });

const PORT = 9333;
const chrome = spawn(CHROME, [
  '--headless=new', '--disable-gpu', '--no-sandbox',
  `--remote-debugging-port=${PORT}`, '--window-size=540,960',
  '--user-data-dir=/tmp/chrome-profile-neondodge', 'about:blank',
], { stdio: 'ignore' });

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

async function getWsUrl() {
  for (let i = 0; i < 40; i++) {
    try {
      const res = await fetch(`http://127.0.0.1:${PORT}/json/new?${encodeURIComponent(GAME)}`, { method: 'PUT' });
      if (res.ok) {
        const t = await res.json();
        return t.webSocketDebuggerUrl;
      }
    } catch { /* not up yet */ }
    await sleep(250);
  }
  throw new Error('DevTools did not come up');
}

const wsUrl = await getWsUrl();
const ws = new WebSocket(wsUrl);
let id = 0;
const pending = new Map();
const send = (method, params = {}) => new Promise((resolve, reject) => {
  const mid = ++id;
  pending.set(mid, { resolve, reject });
  ws.send(JSON.stringify({ id: mid, method, params }));
});
ws.onmessage = (ev) => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) {
    const { resolve, reject } = pending.get(msg.id);
    pending.delete(msg.id);
    msg.error ? reject(new Error(msg.error.message)) : resolve(msg.result);
  }
};
await new Promise((r) => ws.onopen = r);
await send('Page.enable');
await sleep(1500); // let the game boot and the first meteors fall

const FRAMES = 130; // ~13 s at 10 fps
let saved = 0;
for (let i = 0; i < FRAMES; i++) {
  const t0 = Date.now();
  const { data } = await send('Page.captureScreenshot', { format: 'png' });
  writeFileSync(`${OUT}/f${String(i).padStart(4, '0')}.png`, Buffer.from(data, 'base64'));
  saved++;
  const wait = 100 - (Date.now() - t0);
  if (wait > 0) await sleep(wait);
  if (i % 20 === 0) {
    const st = await send('Runtime.evaluate', { expression: `document.title + ' | score=' + (document.getElementById('scoreVal')||{}).textContent`, returnByValue: true });
    console.log(`frame ${i}: ${st.result?.value}`);
  }
}
const end = await send('Runtime.evaluate', { expression: `document.getElementById('scoreVal').textContent + ' shields=' + document.getElementById('shields').textContent`, returnByValue: true });
console.log(`saved ${saved} frames; final: ${end.result?.value}`);
ws.close();
chrome.kill();
process.exit(0);
