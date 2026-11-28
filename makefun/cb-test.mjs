// Crescent Bay — headless play-test + screenshots.
// Serves game/ on localhost, loads each ?shot= scene, screenshots it, then
// plays the real game with keyboard input and checks systems via __game.
import { createServer } from 'node:http';
import { readFile, mkdir, stat } from 'node:fs/promises';
import { extname, join } from 'node:path';
import { chromium } from 'playwright';

const REPO = '/home/hatch/workspace/makefun/gta6-01';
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
await mkdir(SHOTS, { recursive: true });

const browser = await chromium.launch({
  args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'],
});
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = [];
const requests = [];
page.on('console', (msg) => {
  if (msg.type() === 'error') errors.push(msg.text());
});
page.on('pageerror', (err) => errors.push(String(err)));
page.on('request', (req) => requests.push(req.url()));
page.on('requestfailed', (req) => errors.push(`REQ FAIL: ${req.url()} ${req.failure()?.errorText}`));

async function shotState() {
  return page.evaluate(() => {
    const g = window.__game;
    if (!g) return { noGame: true };
    return {
      screen: g.state.screen,
      wanted: g.state.wanted,
      cash: g.state.cash,
      health: g.state.health,
      inCar: g.state.inCar,
      carSpeed: g.state.car ? g.state.car.speed : null,
      cars: g.cars.length,
      peds: g.peds.length,
      cops: g.cops.length,
      mission: g.state.mission.activeId,
      player: [Math.round(g.player.x), Math.round(g.player.z)],
    };
  });
}

// --- Screenshots ---
for (const [shot, file] of [
  ['start', '1-start.jpg'],
  ['drive', '2-drive.jpg'],
  ['chase', '3-chase.jpg'],
  ['mission', '4-mission.jpg'],
]) {
  await page.goto(`${base}/index.html?shot=${shot}&seed=1`, { waitUntil: 'load' });
  try {
    await page.waitForFunction(() => window.__shotReady === true, null, { timeout: 30000 });
  } catch {
    console.log(`shot ${shot}: __shotReady TIMEOUT`);
  }
  await page.waitForTimeout(400);
  await page.screenshot({ path: join(SHOTS, file), type: 'jpeg', quality: 80 });
  const st = await shotState();
  const size = (await stat(join(SHOTS, file))).size;
  console.log(`shot ${shot} -> ${file} (${size} bytes) state:`, JSON.stringify(st));
}

// --- Play test: title -> New Game -> walk -> steal car -> drive -> wanted -> mission ---
await page.goto(`${base}/index.html`, { waitUntil: 'load' });
await page.waitForTimeout(1200);
console.log('title state:', JSON.stringify(await shotState()));
await page.click('#btn-new');
await page.waitForTimeout(500);
console.log('after New Game:', JSON.stringify(await shotState()));

// Walk forward for 2s.
await page.keyboard.down('KeyW');
await page.waitForTimeout(2000);
await page.keyboard.up('KeyW');
const walked = await shotState();
console.log('after walking:', JSON.stringify(walked));

// Teleport-free steal test: use __game to find nearest car, then press E near it.
await page.evaluate(() => {
  const g = window.__game;
  let best = null;
  let bestD = 1e9;
  for (const c of g.cars) {
    const d = Math.hypot(c.x - g.player.x, c.z - g.player.z);
    if (d < bestD) { best = c; bestD = d; }
  }
  g.player.x = best.x + 2;
  g.player.z = best.z;
});
await page.keyboard.press('KeyE');
await page.waitForTimeout(400);
console.log('after E (steal/enter):', JSON.stringify(await shotState()));

// Drive forward 4s.
await page.keyboard.down('KeyW');
await page.waitForTimeout(4000);
await page.keyboard.up('KeyW');
console.log('after driving:', JSON.stringify(await shotState()));

// Shoot the pistol (on foot: exit car first).
await page.keyboard.press('KeyE');
await page.waitForTimeout(300);
await page.mouse.click(640, 360);
await page.waitForTimeout(300);
console.log('after exit + click (shoot/punch):', JSON.stringify(await shotState()));

// Wanted + police: add heat via __game and wait.
await page.evaluate(() => window.__game.addWanted(2, 'test'));
await page.waitForTimeout(3000);
console.log('wanted 2, police response:', JSON.stringify(await shotState()));

// Mission start: teleport to marker and press E.
await page.evaluate(() => {
  const g = window.__game;
  g.player.x = 232;
  g.player.z = 58;
});
await page.keyboard.press('KeyE');
await page.waitForTimeout(500);
console.log('after mission start:', JSON.stringify(await shotState()));

// Pause via Escape key (pointer lock is off in headless, so keydown works).
await page.keyboard.press('Escape');
await page.waitForTimeout(400);
const paused = await page.evaluate(() => ({
  screen: window.__game.state.screen,
  pauseVisible: !document.getElementById('pause-menu').classList.contains('hidden'),
}));
console.log('after Escape:', JSON.stringify(paused));
await page.click('#btn-resume');
await page.waitForTimeout(300);
console.log('after resume:', JSON.stringify(await shotState()));

// Save via localStorage path.
await page.evaluate(() => window.__game.save());
const saved = await page.evaluate(() => window.localStorage.getItem('crescent-bay.save.v1'));
console.log('save exists:', !!saved, saved ? saved.slice(0, 120) : '');

console.log(`console errors: ${errors.length}`);
for (const e of errors) console.log('  ERR:', String(e).slice(0, 300));
const external = requests.filter((u) => !u.startsWith(base));
console.log(`total requests: ${requests.length}, external: ${external.length}`);
for (const u of external) console.log('  EXT:', u);

await browser.close();
server.close();
