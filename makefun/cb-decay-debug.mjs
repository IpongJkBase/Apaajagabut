// Focused wanted-decay debug: sample internals every 2 s.
import { createServer } from 'node:http';
import { readFile } from 'node:fs/promises';
import { extname, join } from 'node:path';
import { chromium } from 'playwright';

const GAME = '/home/hatch/workspace/makefun/gta6-01/game';
const MIME = { '.html': 'text/html', '.js': 'text/javascript' };
const server = createServer(async (req, res) => {
  const path = decodeURIComponent(new URL(req.url, 'http://x').pathname);
  const file = join(GAME, path === '/' ? 'index.html' : path);
  try {
    const data = await readFile(file);
    res.writeHead(200, { 'content-type': MIME[extname(file)] ?? 'application/octet-stream' });
    res.end(data);
  } catch { res.writeHead(404); res.end(); }
});
await new Promise((r) => server.listen(0, '127.0.0.1', r));
const base = `http://127.0.0.1:${server.address().port}`;
const browser = await chromium.launch();
const page = await browser.newPage({ viewport: { width: 1280, height: 720 } });
page.on('pageerror', (e) => console.log('PAGEERR', String(e).slice(0, 200)));
await page.goto(`${base}/index.html?seed=7`, { waitUntil: 'networkidle' });
await page.waitForTimeout(500);
await page.click('#btn-start');
await page.waitForTimeout(500);
const probe = () => page.evaluate(() => {
  const G = window.__game.G;
  const p = G.player;
  let nearest = 1e9;
  let who = '-';
  for (const c of G.cops) { const d = Math.hypot(c.x - p.x, c.z - p.z); if (d < nearest) { nearest = d; who = 'cop'; } }
  for (const c of G.cruisers) { const d = Math.hypot(c.x - p.x, c.z - p.z); if (d < nearest) { nearest = d; who = 'cruiser'; } }
  return {
    screen: G.screen, wanted: p.wanted, timer: +p.wantedTimer.toFixed(2),
    cops: G.cops.length, cruisers: G.cruisers.length, heli: !!G.heli, heliWatching: G.heliWatching,
    nearest: nearest === 1e9 ? null : +nearest.toFixed(1), who,
    elapsed: +G.elapsed.toFixed(1), lastWantedAt: +G.lastWantedAt.toFixed(1),
    cruiserCd: +G.cruiserCooldown.toFixed(1), px: +p.x.toFixed(0), pz: +p.z.toFixed(0),
  };
});
await page.evaluate(() => { window.__game.setWanted(0); window.__game.addWanted(2); });
console.log('t=0', JSON.stringify(await probe()));
await page.evaluate(() => window.__game.teleport(280, 280));
for (let t = 2; t <= 26; t += 2) {
  await page.waitForTimeout(2000);
  console.log(`t=${t}`, JSON.stringify(await probe()));
  if (t === 8) await page.evaluate(() => window.__game.teleport(-280, -280));
}
await browser.close();
server.close();
