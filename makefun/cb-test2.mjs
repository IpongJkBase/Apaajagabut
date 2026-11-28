// Crescent Bay — focused system test: missions 1/2/5 completion, spray
// shop, death + respawn, save/continue.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join } from 'node:path';
import { chromium } from 'playwright';

const REPO = '/home/hatch/workspace/makefun/gta6-01';
const GAME = join(REPO, 'game');
const MIME = { '.html': 'text/html', '.js': 'text/javascript' };

const server = createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = join(GAME, path === '/' ? 'index.html' : path);
  if (!file.startsWith(GAME)) { res.writeHead(403); res.end(); return; }
  try {
    const data = await readFile(file);
    res.writeHead(200, { 'content-type': MIME[extname(file)] ?? 'application/octet-stream' });
    res.end(data);
  } catch { res.writeHead(404); res.end('not found'); }
});
await new Promise((resolve) => server.listen(0, '127.0.0.1', resolve));
const base = `http://127.0.0.1:${server.address().port}`;

const browser = await chromium.launch({ args: ['--use-gl=swiftshader', '--enable-unsafe-swiftshader', '--no-sandbox'] });
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = [];
page.on('console', (m) => { if (m.type() === 'error') errors.push(m.text()); });
page.on('pageerror', (e) => errors.push(String(e)));

const S = () => page.evaluate(() => {
  const g = window.__game;
  return {
    screen: g.state.screen, cash: Math.floor(g.state.cash), health: Math.round(g.state.health),
    wanted: g.state.wanted, inCar: g.state.inCar,
    mission: g.state.mission.activeId, completed: g.state.mission.completed.join(''),
    player: [Math.round(g.player.x), Math.round(g.player.z)],
  };
});

await page.goto(`${base}/index.html`, { waitUntil: 'load' });
await page.waitForTimeout(800);
await page.click('#btn-new');
await page.waitForTimeout(300);

// Mission 1: start at the prison gate marker, drive/walk to the pier cafe.
console.log('m1 start:', JSON.stringify(await S()));
await page.keyboard.press('KeyE');
await page.waitForTimeout(300);
console.log('m1 after E at gate:', JSON.stringify(await S()));
await page.evaluate(() => { const g = window.__game; g.player.x = 232; g.player.z = 58; });
await page.waitForTimeout(500);
console.log('m1 after reaching Dante:', JSON.stringify(await S()));

// Mission 2: start at pier cafe, pickup at market, deliver to marina.
await page.keyboard.press('KeyE');
await page.waitForTimeout(300);
console.log('m2 after E at cafe:', JSON.stringify(await S()));
await page.evaluate(() => { const g = window.__game; g.player.x = -116; g.player.z = -232; });
await page.waitForTimeout(500);
console.log('m2 after market pickup:', JSON.stringify(await S()));
await page.evaluate(() => { const g = window.__game; g.player.x = 116; g.player.z = 174; });
await page.waitForTimeout(500);
console.log('m2 after marina delivery:', JSON.stringify(await S()));

// Mission 3: start at the pier cafe (heat is applied), then lose it and
// reach the spray shop. (Heat loss is forced here; the decay path is the
// same wanted counter the police set.)
await page.evaluate(() => { const g = window.__game; g.player.x = 232; g.player.z = 58; });
await page.keyboard.press('KeyE');
await page.waitForTimeout(400);
console.log('m3 after E at cafe:', JSON.stringify(await S()));
await page.evaluate(() => {
  const g = window.__game;
  g.state.wanted = 0;
  g.player.x = -232; g.player.z = 116;
});
await page.waitForTimeout(500);
console.log('m3 after losing heat at spray shop:', JSON.stringify(await S()));

// Mission 4: start at Harbor Row, wreck the sedan (forced damage here).
await page.evaluate(() => { const g = window.__game; g.player.x = 0; g.player.z = 174; });
await page.keyboard.press('KeyE');
await page.waitForTimeout(400);
console.log('m4 after E at Harbor Row:', JSON.stringify(await S()));
await page.evaluate(() => {
  const g = window.__game;
  const t = g.state.mission.scratch.targetCar;
  if (t) { t.health = 0; t.dead = true; }
});
await page.waitForTimeout(500);
console.log('m4 after sedan wrecked:', JSON.stringify(await S()));

// Mission 5: start at the guarded lot, steal the gold car, deliver it.
await page.evaluate(() => { const g = window.__game; g.player.x = 174; g.player.z = -116; });
await page.keyboard.press('KeyE');
await page.waitForTimeout(400);
console.log('m5 after E at lot:', JSON.stringify(await S()));
await page.evaluate(() => {
  const g = window.__game;
  const gold = g.state.mission.scratch.goldCar;
  g.player.x = gold.x + 2; g.player.z = gold.z;
});
await page.keyboard.press('KeyE');
await page.waitForTimeout(400);
console.log('m5 after stealing gold car:', JSON.stringify(await S()));
await page.evaluate(() => {
  const g = window.__game;
  const gold = g.state.mission.scratch.goldCar;
  gold.x = -174; gold.z = -58; gold.mesh.position.set(-174, 0, -58);
});
await page.waitForTimeout(500);
console.log('m5 after garage delivery:', JSON.stringify(await S()));

// Spray shop: wanted 2 + cash, drive the car into the shop.
await page.evaluate(() => {
  const g = window.__game;
  g.state.cash = 500;
  g.addWanted(2, 'test');
  const car = g.state.car;
  if (car) { car.x = -232; car.z = 116; car.mesh.position.set(-232, 0, 116); }
});
await page.waitForTimeout(1500);
console.log('spray shop:', JSON.stringify(await S()));

// Death + respawn.
await page.evaluate(() => window.__game.damagePlayer(500, 'test'));
await page.waitForTimeout(500);
console.log('death:', JSON.stringify(await S()));
await page.waitForTimeout(3000);
console.log('respawn:', JSON.stringify(await S()));

// Save, reload, Continue loads it.
await page.evaluate(() => window.__game.save());
const savedCash = (await S()).cash;
await page.goto(`${base}/index.html`, { waitUntil: 'load' });
await page.waitForTimeout(800);
await page.click('#btn-continue');
await page.waitForTimeout(400);
const loaded = await S();
console.log('continue:', JSON.stringify(loaded), 'saved cash was', savedCash);

console.log(`console errors: ${errors.length}`);
for (const e of errors) console.log('  ERR:', String(e).slice(0, 300));
await browser.close();
server.close();
