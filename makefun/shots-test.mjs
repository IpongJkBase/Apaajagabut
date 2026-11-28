// Astral Harvest — play-test + screenshots, headless Chromium.
// Serves the repo's game/ on localhost, loads each ?shot= scene, screenshots
// it, then plays the real game with the keyboard and checks the score moves.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join } from 'node:path';
import { chromium } from 'playwright';

const REPO = '/home/hatch/workspace/makefun/best-game-01';
const GAME = join(REPO, 'game');
const SHOTS = join(REPO, 'screenshots');

const MIME = {
  '.html': 'text/html',
  '.js': 'text/javascript',
  '.css': 'text/css',
  '.json': 'application/json',
};

const server = createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = join(GAME, path === '/' ? 'index.html' : path);
  if (!file.startsWith(GAME)) {
    res.writeHead(403);
    res.end();
    return;
  }
  try {
    const data = await readFile(file);
    res.writeHead(200, { 'content-type': MIME[extname(file)] ?? 'application/octet-stream' });
    res.end(data);
  } catch {
    res.writeHead(404);
    res.end('not found');
  }
});
await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
const port = server.address().port;
const base = `http://127.0.0.1:${port}`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 800 } });
const errors = [];
page.on('console', (msg) => {
  if (msg.type() === 'error') errors.push(msg.text());
});
page.on('pageerror', (err) => errors.push(String(err)));

// --- Screenshots: one per scene, real renders of the game's own code.
for (const [shot, file] of [
  ['title', '1-title.jpg'],
  ['play', '2-play.jpg'],
  ['win', '3-win.jpg'],
  ['over', '4-over.jpg'],
]) {
  await page.goto(`${base}/index.html?shot=${shot}`, { waitUntil: 'networkidle' });
  await page.waitForTimeout(1800);
  await page.screenshot({ path: join(SHOTS, file), type: 'jpeg', quality: 80 });
  console.log(`shot ${shot} -> ${file}`);
}

// --- Play test: start with Enter, fly with keys, read the HUD.
await page.goto(`${base}/index.html`, { waitUntil: 'networkidle' });
await page.waitForTimeout(500);
const hud0 = await page.textContent('#hud-score');
await page.keyboard.press('Enter');
await page.waitForTimeout(300);
await page.keyboard.down('ArrowRight');
await page.mouse.move(900, 300);
await page.waitForTimeout(2500);
await page.keyboard.up('ArrowRight');
await page.keyboard.down('ArrowUp');
await page.mouse.move(400, 200);
await page.waitForTimeout(2500);
await page.keyboard.up('ArrowUp');
const hud1 = await page.textContent('#hud-score');
const hudWave = await page.textContent('#hud-wave');
const hudLives = await page.textContent('#hud-lives');
console.log(`HUD before start: ${hud0}`);
console.log(`HUD after ~5s of play: ${hud1} | ${hudWave} | lives: ${hudLives}`);

// Pause works?
await page.keyboard.press('KeyP');
await page.waitForTimeout(400);
const pausedTitle = await page.title();
await page.keyboard.press('KeyP');
await page.waitForTimeout(400);
// Restart works?
await page.keyboard.press('KeyR');
await page.waitForTimeout(600);
const hudAfterRestart = await page.textContent('#hud-score');
console.log(`after pause toggle + restart, HUD: ${hudAfterRestart} (title was: ${pausedTitle})`);

console.log(`console errors: ${errors.length}`);
for (const e of errors) console.log('  ERR:', e.slice(0, 300));

await browser.close();
server.close();
