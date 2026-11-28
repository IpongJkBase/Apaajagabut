// ASTRAL HARVEST — all canvas drawing. The game state is drawn in a fixed
// 1280x720 world; the caller scales the context to the canvas size.
import {
  SCREEN_TITLE,
  SCREEN_PLAY,
  SCREEN_PAUSE,
  SCREEN_OVER,
  SCREEN_WIN,
  WORLD_W,
  WORLD_H,
  MAX_WAVE,
  waveQuota,
  comboMultiplier,
} from './game.js';

// A fixed starfield, generated once, so the sky never jumps between frames.
const STARS = [];
for (let i = 0; i < 220; i += 1) {
  STARS.push({
    x: Math.random() * WORLD_W,
    y: Math.random() * WORLD_H,
    z: 0.25 + Math.random() * 0.75, // depth: nearer stars are bigger and brighter
    r: 0.6 + Math.random() * 1.6,
    tw: Math.random() * Math.PI * 2,
  });
}

const NEBULAE = [
  { x: 220, y: 150, r: 340, c: 'rgba(64, 32, 128, 0.20)' },
  { x: 1060, y: 540, r: 380, c: 'rgba(16, 90, 120, 0.18)' },
  { x: 700, y: 90, r: 260, c: 'rgba(120, 28, 88, 0.14)' },
  { x: 120, y: 620, r: 280, c: 'rgba(20, 60, 110, 0.16)' },
];

function drawBackground(ctx, time, px, py) {
  ctx.fillStyle = '#04040f';
  ctx.fillRect(0, 0, WORLD_W, WORLD_H);
  for (const n of NEBULAE) {
    const g = ctx.createRadialGradient(n.x, n.y, 0, n.x, n.y, n.r);
    g.addColorStop(0, n.c);
    g.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = g;
    ctx.fillRect(n.x - n.r, n.y - n.r, n.r * 2, n.r * 2);
  }
  // Parallax: the sky drifts a little against the player's motion.
  for (const s of STARS) {
    const x = (s.x - px * 0.03 * s.z + WORLD_W) % WORLD_W;
    const y = (s.y - py * 0.02 * s.z + WORLD_H) % WORLD_H;
    const twinkle = 0.55 + 0.45 * Math.sin(time * 1.6 + s.tw);
    ctx.globalAlpha = twinkle * (0.35 + s.z * 0.65);
    ctx.fillStyle = '#cfe8ff';
    ctx.beginPath();
    ctx.arc(x, y, s.r * s.z, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.globalAlpha = 1;
}

function drawFourPointStar(ctx, x, y, size, rot, color) {
  ctx.save();
  ctx.translate(x, y);
  ctx.rotate(rot);
  ctx.fillStyle = color;
  ctx.beginPath();
  ctx.moveTo(0, -size);
  ctx.quadraticCurveTo(size * 0.22, -size * 0.22, size, 0);
  ctx.quadraticCurveTo(size * 0.22, size * 0.22, 0, size);
  ctx.quadraticCurveTo(-size * 0.22, size * 0.22, -size, 0);
  ctx.quadraticCurveTo(-size * 0.22, -size * 0.22, 0, -size);
  ctx.fill();
  ctx.restore();
}

function drawShard(ctx, s) {
  const pulse = 1 + 0.14 * Math.sin(s.pulse);
  ctx.save();
  ctx.shadowColor = '#ffb52e';
  ctx.shadowBlur = 16;
  drawFourPointStar(ctx, s.x, s.y, s.size * pulse, s.rot, '#ffd166');
  ctx.shadowBlur = 0;
  drawFourPointStar(ctx, s.x, s.y, s.size * 0.45 * pulse, s.rot, '#fff3c4');
  ctx.restore();
}

function drawMine(ctx, m, time) {
  const blink = 0.5 + 0.5 * Math.sin(m.pulse * 2);
  ctx.save();
  ctx.translate(m.x, m.y);
  ctx.rotate(m.rot);
  // Spikes.
  ctx.fillStyle = '#3d2b5e';
  for (let i = 0; i < 8; i += 1) {
    ctx.rotate(Math.PI / 4);
    ctx.beginPath();
    ctx.moveTo(-5, -m.radius);
    ctx.lineTo(0, -m.radius - 11);
    ctx.lineTo(5, -m.radius);
    ctx.closePath();
    ctx.fill();
  }
  ctx.rotate(-m.rot);
  ctx.shadowColor = '#a64dff';
  ctx.shadowBlur = 14;
  ctx.fillStyle = '#241534';
  ctx.beginPath();
  ctx.arc(0, 0, m.radius, 0, Math.PI * 2);
  ctx.fill();
  ctx.shadowBlur = 0;
  ctx.strokeStyle = '#7b4dff';
  ctx.lineWidth = 2;
  ctx.stroke();
  // The core blinks: a live mine is easy to read at a glance.
  ctx.fillStyle = `rgba(255, 64, 96, ${0.35 + 0.55 * blink})`;
  ctx.beginPath();
  ctx.arc(0, 0, m.radius * 0.42, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
  // A faint warning ring, drawn unrotated.
  ctx.save();
  ctx.globalAlpha = 0.25 + 0.2 * blink;
  ctx.strokeStyle = '#ff4060';
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  ctx.arc(m.x, m.y, m.radius + 9 + 3 * Math.sin(time * 3 + m.pulse), 0, Math.PI * 2);
  ctx.stroke();
  ctx.restore();
}

function drawRock(ctx, r) {
  ctx.save();
  ctx.translate(r.x, r.y);
  ctx.rotate(r.rot);
  ctx.fillStyle = '#6b6258';
  ctx.strokeStyle = '#9a8f80';
  ctx.lineWidth = 1.5;
  ctx.beginPath();
  for (let i = 0; i < r.points.length; i += 1) {
    const a = (i / r.points.length) * Math.PI * 2;
    const rad = r.radius * r.points[i];
    const x = Math.cos(a) * rad;
    const y = Math.sin(a) * rad;
    if (i === 0) ctx.moveTo(x, y);
    else ctx.lineTo(x, y);
  }
  ctx.closePath();
  ctx.fill();
  ctx.stroke();
  // Craters.
  ctx.fillStyle = 'rgba(0,0,0,0.28)';
  ctx.beginPath();
  ctx.arc(-r.radius * 0.3, -r.radius * 0.2, r.radius * 0.22, 0, Math.PI * 2);
  ctx.arc(r.radius * 0.35, r.radius * 0.3, r.radius * 0.16, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
}

function drawPowerup(ctx, pw) {
  const bob = Math.sin(pw.pulse) * 2;
  const y = pw.y + bob;
  ctx.save();
  ctx.translate(pw.x, y);
  ctx.shadowColor = pw.color;
  ctx.shadowBlur = 18;
  ctx.fillStyle = 'rgba(4, 8, 24, 0.85)';
  ctx.beginPath();
  ctx.arc(0, 0, 17, 0, Math.PI * 2);
  ctx.fill();
  ctx.shadowBlur = 0;
  ctx.strokeStyle = pw.color;
  ctx.lineWidth = 2.5;
  ctx.stroke();
  ctx.strokeStyle = pw.color;
  ctx.fillStyle = pw.color;
  ctx.lineWidth = 2.5;
  ctx.lineCap = 'round';
  if (pw.kind === 'shield') {
    // A shield outline.
    ctx.beginPath();
    ctx.moveTo(0, -10);
    ctx.lineTo(8, -6);
    ctx.lineTo(8, 2);
    ctx.quadraticCurveTo(8, 9, 0, 12);
    ctx.quadraticCurveTo(-8, 9, -8, 2);
    ctx.lineTo(-8, -6);
    ctx.closePath();
    ctx.stroke();
  } else if (pw.kind === 'magnet') {
    // A horseshoe magnet.
    ctx.beginPath();
    ctx.arc(0, -1, 9, Math.PI, 0);
    ctx.moveTo(9, -1);
    ctx.lineTo(9, 6);
    ctx.moveTo(-9, -1);
    ctx.lineTo(-9, 6);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(-9, 6);
    ctx.lineTo(-9, 10);
    ctx.moveTo(9, 6);
    ctx.lineTo(9, 10);
    ctx.stroke();
  } else {
    // A clock: slow time.
    ctx.beginPath();
    ctx.arc(0, 0, 10, 0, Math.PI * 2);
    ctx.stroke();
    ctx.beginPath();
    ctx.moveTo(0, 0);
    ctx.lineTo(0, -6);
    ctx.moveTo(0, 0);
    ctx.lineTo(5, 2);
    ctx.stroke();
  }
  ctx.restore();
}

function drawPlayer(ctx, state) {
  const p = state.player;
  // The comet trail: a fading ribbon through the last positions.
  const trail = p.trail;
  if (trail.length > 1) {
    ctx.save();
    ctx.globalCompositeOperation = 'lighter';
    for (let i = 1; i < trail.length; i += 1) {
      const t = trail[i];
      const a = Math.max(0, t.life) * 0.5;
      ctx.strokeStyle = `rgba(80, 200, 255, ${a})`;
      ctx.lineWidth = 2 + 10 * Math.max(0, t.life);
      ctx.lineCap = 'round';
      ctx.beginPath();
      ctx.moveTo(trail[i - 1].x, trail[i - 1].y);
      ctx.lineTo(t.x, t.y);
      ctx.stroke();
    }
    ctx.restore();
  }
  ctx.save();
  ctx.translate(p.x, p.y);
  // Invulnerability blinks the ship.
  if (state.time < state.invulnUntil && Math.floor(state.time * 12) % 2 === 0) {
    ctx.globalAlpha = 0.35;
  }
  ctx.rotate(p.angle);
  ctx.shadowColor = '#54d8ff';
  ctx.shadowBlur = 22;
  // The comet head: a swept dart with a bright core.
  const grad = ctx.createLinearGradient(-14, 0, 20, 0);
  grad.addColorStop(0, '#1b6fff');
  grad.addColorStop(0.6, '#54d8ff');
  grad.addColorStop(1, '#eafcff');
  ctx.fillStyle = grad;
  ctx.beginPath();
  ctx.moveTo(22, 0);
  ctx.lineTo(-10, -11);
  ctx.lineTo(-4, 0);
  ctx.lineTo(-10, 11);
  ctx.closePath();
  ctx.fill();
  ctx.shadowBlur = 0;
  ctx.fillStyle = '#ffffff';
  ctx.beginPath();
  ctx.arc(6, 0, 4.5, 0, Math.PI * 2);
  ctx.fill();
  ctx.restore();
  // The shield ring, when the player holds one.
  if (state.shield) {
    ctx.save();
    ctx.globalAlpha = 0.75;
    ctx.strokeStyle = '#35f0ff';
    ctx.lineWidth = 2.5;
    ctx.shadowColor = '#35f0ff';
    ctx.shadowBlur = 12;
    ctx.beginPath();
    ctx.arc(p.x, p.y, 30 + 2 * Math.sin(state.time * 4), 0, Math.PI * 2);
    ctx.stroke();
    ctx.restore();
  }
}

function drawParticles(ctx, state) {
  ctx.save();
  ctx.globalCompositeOperation = 'lighter';
  for (const pt of state.particles) {
    const a = Math.max(0, pt.life / pt.maxLife);
    ctx.globalAlpha = a;
    ctx.fillStyle = pt.color;
    ctx.beginPath();
    ctx.arc(pt.x, pt.y, pt.size * a + 0.5, 0, Math.PI * 2);
    ctx.fill();
  }
  ctx.restore();
  ctx.globalAlpha = 1;
}

function centerText(ctx, text, x, y, font, color, glow) {
  ctx.save();
  ctx.font = font;
  ctx.textAlign = 'center';
  ctx.textBaseline = 'middle';
  if (glow) {
    ctx.shadowColor = glow;
    ctx.shadowBlur = 24;
  }
  ctx.fillStyle = color;
  ctx.fillText(text, x, y);
  ctx.restore();
}

function drawTitle(ctx, state, best) {
  const cx = WORLD_W / 2;
  centerText(ctx, 'ASTRAL HARVEST', cx, 218, '700 92px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#eaf6ff', '#4fc3ff');
  centerText(ctx, 'pilot a comet · gather the star shards · dodge the void', cx, 292, '26px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#9fd8ef', null);
  const lines = [
    'WASD / ARROWS or MOUSE — fly',
    'Collect shards to fill the wave quota — 10 waves to win',
    'Mines and asteroids cost a life — 3 lives, shield absorbs one hit',
    'P — pause · R — restart · M — mute · ENTER — start',
  ];
  lines.forEach((line, i) => {
    centerText(ctx, line, cx, 348 + i * 34, '20px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#c8e6f5', null);
  });
  if (best > 0) {
    centerText(ctx, `BEST  ${best}`, cx, 506, '600 24px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffd166', '#ffb52e');
  }
  const pulse = 0.6 + 0.4 * Math.sin(state.time * 3);
  ctx.save();
  ctx.globalAlpha = pulse;
  centerText(ctx, '— PRESS ENTER OR CLICK TO FLY —', cx, 566, '600 26px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffffff', '#54d8ff');
  ctx.restore();
}

function drawPause(ctx) {
  ctx.save();
  ctx.fillStyle = 'rgba(2, 4, 16, 0.62)';
  ctx.fillRect(0, 0, WORLD_W, WORLD_H);
  centerText(ctx, 'PAUSED', WORLD_W / 2, 330, '700 72px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#eaf6ff', '#4fc3ff');
  centerText(ctx, 'P to resume · R to restart', WORLD_W / 2, 408, '22px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#9fd8ef', null);
  ctx.restore();
}

function drawOver(ctx, state) {
  ctx.save();
  ctx.fillStyle = 'rgba(16, 2, 10, 0.55)';
  ctx.fillRect(0, 0, WORLD_W, WORLD_H);
  centerText(ctx, 'SIGNAL LOST', WORLD_W / 2, 268, '700 80px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ff6b81', '#ff2e4d');
  centerText(ctx, `the comet broke apart on wave ${state.wave}`, WORLD_W / 2, 338, '24px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffc9d2', null);
  centerText(ctx, `SCORE  ${state.score}`, WORLD_W / 2, 402, '600 34px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffffff', null);
  centerText(ctx, `BEST  ${state.best}`, WORLD_W / 2, 448, '600 24px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffd166', '#ffb52e');
  centerText(ctx, 'R or ENTER — fly again', WORLD_W / 2, 516, '600 24px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#9fd8ef', null);
  ctx.restore();
}

function drawWin(ctx, state) {
  ctx.save();
  ctx.fillStyle = 'rgba(2, 12, 8, 0.5)';
  ctx.fillRect(0, 0, WORLD_W, WORLD_H);
  centerText(ctx, 'HARVEST COMPLETE', WORLD_W / 2, 258, '700 76px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffe9a8', '#ffb52e');
  centerText(ctx, `all ${MAX_WAVE} waves cleared — the sky is yours`, WORLD_W / 2, 330, '24px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#d9f7e8', null);
  centerText(ctx, `SCORE  ${state.score}`, WORLD_W / 2, 396, '600 34px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffffff', null);
  centerText(ctx, `BEST  ${state.best}`, WORLD_W / 2, 442, '600 24px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffd166', '#ffb52e');
  centerText(ctx, 'R or ENTER — harvest again', WORLD_W / 2, 512, '600 24px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#9fd8ef', null);
  ctx.restore();
}

function drawBanner(ctx, state) {
  if (!state.banner) return;
  const remain = state.banner.until - state.time;
  const alpha = Math.min(1, remain / 0.6);
  ctx.save();
  ctx.globalAlpha = alpha;
  centerText(ctx, state.banner.text, WORLD_W / 2, 300, '700 64px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#ffffff', '#4fc3ff');
  if (state.banner.sub) {
    centerText(ctx, state.banner.sub, WORLD_W / 2, 352, '22px "Avenir Next", "Segoe UI", system-ui, sans-serif', '#bfe9ff', null);
  }
  ctx.restore();
}

function drawPowerTimers(ctx, state) {
  let y = 64;
  ctx.save();
  ctx.textAlign = 'left';
  ctx.textBaseline = 'middle';
  ctx.font = '600 18px "Avenir Next", "Segoe UI", system-ui, sans-serif';
  if (state.shield) {
    ctx.fillStyle = '#35f0ff';
    ctx.fillText('SHIELD READY', 24, y);
    y += 26;
  }
  if (state.time < state.magnetUntil) {
    ctx.fillStyle = '#ff4fd8';
    ctx.fillText(`MAGNET ${Math.ceil(state.magnetUntil - state.time)}s`, 24, y);
    y += 26;
  }
  if (state.time < state.slowUntil) {
    ctx.fillStyle = '#4f7dff';
    ctx.fillText(`SLOW-TIME ${Math.ceil(state.slowUntil - state.time)}s`, 24, y);
  }
  ctx.restore();
}

function drawWaveProgress(ctx, state) {
  // A thin quota bar under the top edge: shards collected toward the wave quota.
  const w = 260;
  const x = WORLD_W / 2 - w / 2;
  const y = 18;
  const frac = Math.min(1, state.collected / waveQuota(state.wave));
  ctx.save();
  ctx.fillStyle = 'rgba(255,255,255,0.14)';
  ctx.fillRect(x, y, w, 6);
  ctx.fillStyle = '#ffd166';
  ctx.fillRect(x, y, w * frac, 6);
  ctx.restore();
}

/** Draw the whole frame. `best` is the stored best score for the title screen. */
export function render(ctx, state, best) {
  ctx.save();
  // Screen shake: a decaying random offset while the shake value lasts.
  if (state.shake > 0.5) {
    const s = state.shake;
    ctx.translate((Math.random() - 0.5) * s, (Math.random() - 0.5) * s);
  }
  const p = state.player;
  drawBackground(ctx, state.time, p.x, p.y);
  for (const s of state.shards) drawShard(ctx, s);
  for (const pw of state.powerups) drawPowerup(ctx, pw);
  for (const m of state.mines) drawMine(ctx, m, state.time);
  for (const r of state.rocks) drawRock(ctx, r);
  // No ship on the title screen: the instructions sit where it would spawn.
  if (state.screen !== SCREEN_TITLE) drawPlayer(ctx, state);
  drawParticles(ctx, state);
  if (state.screen === SCREEN_PLAY || state.screen === SCREEN_PAUSE) {
    drawWaveProgress(ctx, state);
    drawPowerTimers(ctx, state);
    drawBanner(ctx, state);
  }
  if (state.screen === SCREEN_TITLE) drawTitle(ctx, state, best);
  else if (state.screen === SCREEN_PAUSE) drawPause(ctx);
  else if (state.screen === SCREEN_OVER) drawOver(ctx, state);
  else if (state.screen === SCREEN_WIN) drawWin(ctx, state);
  ctx.restore();
}

export { comboMultiplier };
