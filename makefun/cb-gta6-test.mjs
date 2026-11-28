// Crescent Bay — headless verification: console errors, external requests,
// screenshots, full 5-mission playthrough, spray shop, death, wanted decay,
// ammo use, police spawn at wanted 2.
import { createServer } from 'node:http';
import { readFile, stat } from 'node:fs/promises';
import { extname, join } from 'node:path';
import { chromium } from 'playwright';

const REPO = '/home/hatch/workspace/makefun/gta6-01';
const GAME = join(REPO, 'game');
const SHOTS = join(REPO, 'screenshots');
const MODE = process.argv[2] || 'full';

const MIME = { '.html': 'text/html', '.js': 'text/javascript', '.css': 'text/css', '.json': 'application/json' };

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
const port = server.address().port;
const base = `http://127.0.0.1:${port}`;

const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
const errors = [];
const external = [];
page.on('console', (msg) => { if (msg.type() === 'error') errors.push(msg.text()); });
page.on('pageerror', (err) => errors.push(String(err)));
page.on('request', (req) => { if (!req.url().startsWith(base)) external.push(req.url()); });
page.on('requestfailed', (req) => errors.push(`REQFAIL ${req.url()} ${req.failure()?.errorText}`));

const sleep = (ms) => page.waitForTimeout(ms);
const state = () => page.evaluate(() => window.__game.state);
const log = (...a) => console.log(...a);
const dismissBriefing = () => page.evaluate(() => document.getElementById('btn-brief-ok').click());

async function shot(name, file) {
  await page.goto(`${base}/index.html?shot=${name}&seed=1`, { waitUntil: 'networkidle' });
  await page.waitForFunction(() => window.__shotReady === true, null, { timeout: 15000 }).catch(() => log(`  !! shot ${name} never flagged ready`));
  await sleep(300);
  await page.screenshot({ path: join(SHOTS, file), type: 'jpeg', quality: 80 });
  const sz = (await stat(join(SHOTS, file))).size;
  log(`shot ${name} -> ${file} (${(sz / 1024).toFixed(0)} KiB)`);
}

async function waitFor(fn, label, timeout = 20000) {
  const t0 = Date.now();
  while (Date.now() - t0 < timeout) {
    if (await page.evaluate(fn)) return true;
    await sleep(250);
  }
  log(`  !! TIMEOUT waiting for: ${label}`);
  return false;
}

if (MODE === 'shots' || MODE === 'full') {
  for (const [s, f] of [['start', '1-start.jpg'], ['drive', '2-drive.jpg'], ['chase', '3-chase.jpg'], ['mission', '4-mission.jpg']]) {
    await shot(s, f);
  }
}

if (MODE === 'full') {
  await page.goto(`${base}/index.html?seed=7`, { waitUntil: 'networkidle' });
  await sleep(800);
  await page.click('#btn-start');
  await sleep(500);
  let st = await state();
  log('after start:', JSON.stringify(st));

  // --- Mission 1: getaway driver
  await page.evaluate(() => window.__game.startMission());
  await dismissBriefing();
  await sleep(200);
  await sleep(400);
  await page.evaluate(() => window.__game.driveToObjective());
  await waitFor(() => window.__game.state.missionsCompleted >= 1, 'mission 1 complete');
  st = await state();
  log('after M1: cash', st.cash, 'completed', st.missionsCompleted, '(expect 250 / 1)');

  // --- Mission 2: package
  await page.evaluate(() => window.__game.startMission());
  await dismissBriefing();
  await sleep(200);
  await sleep(400);
  await page.evaluate(() => { window.__game.walkToObjective(); window.__game.interact(); });
  await sleep(400);
  await page.evaluate(() => window.__game.walkToObjective());
  await waitFor(() => window.__game.state.missionsCompleted >= 2, 'mission 2 complete');
  st = await state();
  log('after M2: cash', st.cash, 'completed', st.missionsCompleted, '(expect 700 / 2)');

  // --- Mission 3: hot delivery (wanted 3 on start)
  await page.evaluate(() => window.__game.startMission());
  await dismissBriefing();
  await sleep(200);
  await sleep(400);
  st = await state();
  log('M3 start: wanted', st.wanted, '(expect 3)');
  await page.evaluate(() => window.__game.driveToObjective());
  await waitFor(() => window.__game.state.missionsCompleted >= 3, 'mission 3 complete');
  st = await state();
  log('after M3: cash', st.cash, 'completed', st.missionsCompleted, '(expect 1100 / 3)');

  // --- Mission 4: steal the gold coupe
  await page.evaluate(() => window.__game.startMission());
  await dismissBriefing();
  await sleep(200);
  await sleep(400);
  await page.evaluate(() => window.__game.driveToObjective()); // to the hotel in a random car
  await sleep(400);
  await page.evaluate(() => window.__game.goToGoldCar()); // exit, step to the gold coupe, steal it
  await sleep(300);
  st = await state();
  log('M4 after entering gold car? inCar', st.inCar, 'carType', st.carType);
  await page.evaluate(() => window.__game.driveToObjective()); // to the garage in the gold coupe
  await waitFor(() => window.__game.state.missionsCompleted >= 4, 'mission 4 complete');
  st = await state();
  log('after M4: cash', st.cash, 'completed', st.missionsCompleted, '(expect 1800 / 4)');

  // --- Mission 5: harbor heist
  await page.evaluate(() => window.__game.startMission());
  await dismissBriefing();
  await sleep(200);
  await sleep(400);
  await page.evaluate(() => window.__game.walkToObjective()); // triggers gunmen
  await waitFor(() => window.__game.state.enemiesAlive >= 3, 'gunmen spawned', 10000);
  st = await state();
  log('M5 gunmen alive:', st.enemiesAlive);
  await page.evaluate(() => window.__game.setWanted(0));
  await sleep(600);
  for (let i = 0; i < 12; i += 1) {
    await page.evaluate(() => window.__game.shootNearestEnemy());
    await sleep(350);
    st = await state();
    if (st.enemiesAlive === 0) break;
  }
  st = await state();
  log('M5 after shooting: enemies alive', st.enemiesAlive, 'ammo', st.ammo, 'screen', st.screen);
  if (st.screen === 'busted') {
    await page.evaluate(() => document.getElementById('btn-release').click());
    await sleep(400);
    await page.evaluate(() => window.__game.walkToObjective());
    await sleep(600);
    for (let i = 0; i < 12; i += 1) {
      await page.evaluate(() => window.__game.shootNearestEnemy());
      await sleep(350);
      if ((await state()).enemiesAlive === 0) break;
    }
    log('M5 after busted-recovery shooting: enemies alive', (await state()).enemiesAlive);
  }
  await page.evaluate(() => window.__game.walkToObjective()); // escape boat
  await waitFor(() => window.__game.state.missionsCompleted >= 5, 'mission 5 complete');
  st = await state();
  log('after M5: cash', st.cash, 'completed', st.missionsCompleted, '(expect 3300 / 5)');
  await dismissBriefing();
  await sleep(300);

  // --- Shooting reduces ammo (fresh check)
  const ammoBefore = (await state()).ammo;
  await page.evaluate(() => window.__game.shootNearestEnemy());
  await sleep(200);
  log('ammo before/after a shot attempt:', ammoBefore, '->', (await state()).ammo);

  // --- Police spawn at wanted 2
  await page.evaluate(() => { window.__game.setWanted(0); window.__game.addWanted(2); });
  await sleep(4000);
  st = await state();
  log('wanted 2: cops', st.cops, 'cruisers', st.cruisers, '(expect cops>=1, cruisers>=1)');

  await dismissBriefing();
  await sleep(200);
  // --- Spray shop clears wanted for $150
  await page.evaluate(() => { window.__game.setCash(500); });
  await page.evaluate(() => window.__game.getCar());
  await sleep(300);
  await page.evaluate(() => window.__game.teleport(-32, 238));
  await sleep(1200);
  st = await state();
  log('after spray shop: wanted', st.wanted, 'cash', st.cash, '(expect 0 / 350)');

  await dismissBriefing();
  // --- Wanted decays when hidden: escape far away, wait out the 3 s
  // respawn window so no new cruiser is sent, then stay hidden.
  await page.evaluate(() => { window.__game.setWanted(0); window.__game.addWanted(2); });
  await sleep(500);
  await page.evaluate(() => window.__game.teleport(280, 280));
  await sleep(4000);
  await page.evaluate(() => window.__game.teleport(-280, -280));
  await sleep(4000);
  // Probe the decay phase with internals every 5 s (debug).
  let decayOk = false;
  for (let i = 0; i < 9; i += 1) {
    const pr = await page.evaluate(() => {
      const G = window.__game.G; const p = G.player;
      let nearest = 1e9; let who = '-';
      for (const c of G.cops) { const d = Math.hypot(c.x - p.x, c.z - p.z); if (d < nearest) { nearest = d; who = 'cop'; } }
      for (const c of G.cruisers) { const d = Math.hypot(c.x - p.x, c.z - p.z); if (d < nearest) { nearest = d; who = 'cruiser'; } }
      return { screen: G.screen, wanted: p.wanted, timer: +p.wantedTimer.toFixed(1), cops: G.cops.length, cruisers: G.cruisers.length, heli: !!G.heli, heliW: G.heliWatching, nearest: nearest === 1e9 ? null : +nearest.toFixed(0), who, elapsed: +G.elapsed.toFixed(1), inCar: !!p.car, px: +p.x.toFixed(0), pz: +p.z.toFixed(0) };
    });
    log('  decay probe', JSON.stringify(pr));
    if (pr.wanted === 0) { decayOk = true; break; }
    await sleep(5000);
  }
  st = await state();
  log('wanted decay:', decayOk ? 'OK' : 'FAIL', 'wanted now', st.wanted);

  await dismissBriefing();
  // --- Death -> hospital respawn, -25% cash
  await page.evaluate(() => window.__game.setCash(1000));
  await page.evaluate(() => window.__game.kill());
  await sleep(600);
  st = await state();
  log('after death: screen', st.screen, 'cash', st.cash, '(expect dead / 750)');
  await page.click('#btn-respawn');
  await sleep(400);
  st = await state();
  log('after respawn: screen', st.screen, 'cash', st.cash, 'health', st.health);

  // --- Rain toggle + save/load round trip
  await page.keyboard.press('KeyT');
  await sleep(300);
  st = await state();
  log('rain on:', st.rain);
  await page.keyboard.press('KeyT');
  await page.keyboard.press('Escape');
  await sleep(400);
  st = await state();
  log('pause screen:', st.screen);
  await page.click('#btn-resume');
  await sleep(300);
  log('resumed screen:', (await state()).screen);
}

log(`console errors: ${errors.length}`);
for (const e of errors) log('  ERR:', String(e).slice(0, 300));
log(`external requests: ${external.length}`);
for (const u of external) log('  EXT:', u);

await browser.close();
server.close();
