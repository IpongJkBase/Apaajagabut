// HUD: DOM readouts (cash, health, wanted stars, ammo, speed, clock, objective),
// the 2D minimap canvas, toasts, briefing/pause/death overlays and the damage flash.
import { LANDMARKS } from './config.js';

export function createHud(G) {
  const $ = (id) => document.getElementById(id);
  const el = {
    cash: $('hud-cash'), health: $('hud-health-fill'), healthText: $('hud-health-text'),
    stars: $('hud-stars'), ammo: $('hud-ammo'), speed: $('hud-speed'),
    clock: $('hud-clock'), objective: $('hud-objective'), toast: $('toast'),
    minimap: $('minimap'), title: $('title-screen'), pause: $('pause-screen'),
    dead: $('dead-screen'), busted: $('busted-screen'), briefing: $('briefing'),
    briefTitle: $('brief-title'), briefSub: $('brief-sub'), briefBody: $('brief-body'),
    briefMeta: $('brief-meta'), damage: $('damage-flash'),
    deadCash: $('dead-cash'), bustedCash: $('busted-cash'),
    missionBtn: $('btn-mission'), spray: $('spray-banner'),
  };
  const mapCtx = el.minimap.getContext('2d');
  let toastTimer = null;
  let damageTimer = null;
  let briefTimer = null;

  function stars(n) {
    return '★'.repeat(n) + '☆'.repeat(5 - n);
  }

  function update() {
    const p = G.player;
    el.cash.textContent = `$${Math.floor(p.cash)}`;
    el.health.style.width = `${Math.max(0, p.health)}%`;
    el.healthText.textContent = `${Math.max(0, Math.ceil(p.health))}`;
    el.stars.textContent = stars(p.wanted);
    el.stars.style.color = p.wanted > 0 ? '#ff4444' : '#888888';
    el.ammo.textContent = `${p.ammo}`;
    const kmh = p.car ? Math.abs(p.car.speed) * 3.6 : 0;
    el.speed.textContent = p.car ? `${Math.round(kmh)} km/h` : '';
    const h = Math.floor(G.timeOfDay / 3600) % 24;
    const m = Math.floor((G.timeOfDay % 3600) / 60);
    el.clock.textContent = `${String(h).padStart(2, '0')}:${String(m).padStart(2, '0')}`;
    drawMinimap();
  }

  function drawMinimap() {
    const S = 200;
    const W = 640; // world -320..320
    const toMap = (x, z) => [(x + 320) / W * S, (z + 320) / W * S];
    mapCtx.clearRect(0, 0, S, S);
    mapCtx.fillStyle = '#0e1420';
    mapCtx.fillRect(0, 0, S, S);
    // Bay (east).
    mapCtx.fillStyle = '#1a4a6a';
    mapCtx.fillRect(S - 14, 0, 14, S);
    // Roads.
    mapCtx.strokeStyle = '#3a3f47';
    mapCtx.lineWidth = 5;
    for (let k = -4; k <= 4; k += 1) {
      const [x] = toMap(k * 64, 0);
      const [, z] = toMap(0, k * 64);
      mapCtx.beginPath(); mapCtx.moveTo(x, 0); mapCtx.lineTo(x, S); mapCtx.stroke();
      mapCtx.beginPath(); mapCtx.moveTo(0, z); mapCtx.lineTo(S, z); mapCtx.stroke();
    }
    const dot = (x, z, color, r = 3) => {
      const [mx, mz] = toMap(x, z);
      mapCtx.fillStyle = color;
      mapCtx.beginPath(); mapCtx.arc(mx, mz, r, 0, Math.PI * 2); mapCtx.fill();
    };
    // Spray shop.
    dot(LANDMARKS.sprayShop.x, LANDMARKS.sprayShop.z, '#ff4aa0', 4);
    // Hospital.
    dot(LANDMARKS.hospital.x, LANDMARKS.hospital.z, '#33cc66', 4);
    // Traffic.
    for (const c of G.cars) {
      if (c.isPlayer) continue;
      dot(c.x, c.z, c.isPolice ? '#ff3333' : '#ffcc33', c.isPolice ? 4 : 2.5);
    }
    // Foot cops.
    for (const cop of G.cops) dot(cop.x, cop.z, '#4488ff', 3);
    // Helicopter.
    if (G.heli) dot(G.heli.mesh.position.x, G.heli.mesh.position.z, '#ff3333', 5);
    // Mission marker (pulsing).
    const obj = G.missions.objective();
    if (obj) {
      const r = 6 + Math.sin(performance.now() / 250) * 2;
      dot(obj.x, obj.z, '#ffd23a', r);
      const [mx, mz] = toMap(obj.x, obj.z);
      mapCtx.strokeStyle = '#ffd23a';
      mapCtx.lineWidth = 2;
      mapCtx.beginPath(); mapCtx.arc(mx, mz, r + 4, 0, Math.PI * 2); mapCtx.stroke();
    }
    // Player arrow.
    const [px, pz] = toMap(G.player.x, G.player.z);
    mapCtx.save();
    mapCtx.translate(px, pz);
    mapCtx.rotate(-G.player.camYaw + Math.PI);
    mapCtx.fillStyle = '#ffffff';
    mapCtx.beginPath();
    mapCtx.moveTo(0, -7); mapCtx.lineTo(5, 6); mapCtx.lineTo(-5, 6); mapCtx.closePath();
    mapCtx.fill();
    mapCtx.restore();
  }

  function toast(msg) {
    el.toast.textContent = msg;
    el.toast.style.opacity = '1';
    if (toastTimer) clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { el.toast.style.opacity = '0'; }, 3200);
  }

  function setObjective(text) { el.objective.textContent = text; }

  function flashDamage() {
    el.damage.style.opacity = '0.55';
    if (damageTimer) clearTimeout(damageTimer);
    damageTimer = setTimeout(() => { el.damage.style.opacity = '0'; }, 180);
  }

  function show(el2) { el2.style.display = 'flex'; }
  function hide(el2) { el2.style.display = 'none'; }

  function showBriefing(title, sub, body, meta, autoMs = 0) {
    el.briefTitle.textContent = title;
    el.briefSub.textContent = sub;
    el.briefBody.textContent = body;
    el.briefMeta.textContent = meta || '';
    show(el.briefing);
    if (briefTimer) clearTimeout(briefTimer);
    // A briefing pauses the world until dismissed; auto-dismiss so it can
    // never trap the player (or the death / busted screens) behind it.
    if (autoMs > 0) briefTimer = setTimeout(() => hide(el.briefing), autoMs);
  }
  function hideBriefing() {
    if (briefTimer) clearTimeout(briefTimer);
    hide(el.briefing);
  }
  function briefingOpen() { return el.briefing.style.display === 'flex'; }

  return {
    update, toast, setObjective, flashDamage,
    showBriefing, hideBriefing, briefingOpen,
    showTitle: () => show(el.title),
    hideTitle: () => hide(el.title),
    showPause: () => show(el.pause),
    hidePause: () => hide(el.pause),
    showDead: (lost) => { el.deadCash.textContent = `You lost $${Math.floor(lost)} (25% of your cash).`; show(el.dead); },
    hideDead: () => hide(el.dead),
    showBusted: (fine) => { el.bustedCash.textContent = `Fine: $${fine}. Wanted cleared.`; show(el.busted); },
    hideBusted: () => hide(el.busted),
    missionButton: el.missionBtn,
    sprayBanner: el.spray,
    showSpray: (on) => { el.spray.style.display = on ? 'block' : 'none'; },
  };
}
