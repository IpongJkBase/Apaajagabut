// ASTRAL HARVEST — entity factories and movement. Pure functions over the state;
// nothing here touches the DOM or the canvas.
import { WORLD_W, WORLD_H } from './game.js';

function rand(state, min, max) {
  return min + state.rng() * (max - min);
}

function edgeSpawn(state) {
  // Pick a point just outside one of the four edges, so things drift in.
  const side = Math.floor(state.rng() * 4);
  if (side === 0) return { x: rand(state, 0, WORLD_W), y: -30 };
  if (side === 1) return { x: WORLD_W + 30, y: rand(state, 0, WORLD_H) };
  if (side === 2) return { x: rand(state, 0, WORLD_W), y: WORLD_H + 30 };
  return { x: -30, y: rand(state, 0, WORLD_H) };
}

function innerSpawn(state) {
  return { x: rand(state, 60, WORLD_W - 60), y: rand(state, 60, WORLD_H - 60) };
}

export function spawnShard(state, anywhere) {
  const pos = anywhere ? innerSpawn(state) : edgeSpawn(state);
  // Drift across the field, slowly, so the player chases moving targets.
  const angle = state.rng() * Math.PI * 2;
  const speed = rand(state, 12, 34);
  state.shards.push({
    x: pos.x,
    y: pos.y,
    vx: Math.cos(angle) * speed,
    vy: Math.sin(angle) * speed,
    rot: state.rng() * Math.PI * 2,
    spin: rand(state, -1.2, 1.2),
    pulse: state.rng() * Math.PI * 2,
    size: 11 + state.rng() * 3,
  });
}

export function spawnMine(state) {
  const pos = edgeSpawn(state);
  const angle = Math.atan2(WORLD_H / 2 - pos.y, WORLD_W / 2 - pos.x)
    + rand(state, -0.5, 0.5);
  const speed = rand(state, 34, 62);
  state.mines.push({
    x: pos.x,
    y: pos.y,
    vx: Math.cos(angle) * speed,
    vy: Math.sin(angle) * speed,
    rot: state.rng() * Math.PI * 2,
    spin: rand(state, -0.9, 0.9),
    pulse: state.rng() * Math.PI * 2,
    radius: 17 + state.rng() * 3,
  });
}

export function spawnRock(state) {
  const pos = edgeSpawn(state);
  const angle = Math.atan2(WORLD_H / 2 - pos.y, WORLD_W / 2 - pos.x)
    + rand(state, -0.7, 0.7);
  const speed = rand(state, 26, 55);
  const points = [];
  const n = 7 + Math.floor(state.rng() * 3);
  for (let i = 0; i < n; i += 1) {
    points.push(0.72 + state.rng() * 0.38);
  }
  state.rocks.push({
    x: pos.x,
    y: pos.y,
    vx: Math.cos(angle) * speed,
    vy: Math.sin(angle) * speed,
    rot: state.rng() * Math.PI * 2,
    spin: rand(state, -1.4, 1.4),
    radius: 18 + state.rng() * 10,
    points,
  });
}

const POWERUP_COLORS = {
  shield: '#35f0ff',
  magnet: '#ff4fd8',
  slow: '#4f7dff',
};

export function spawnPowerup(state, x, y, kind) {
  const pos = x === null || x === undefined
    ? innerSpawn(state)
    : { x, y };
  const chosen = kind ?? ['shield', 'magnet', 'slow'][Math.floor(state.rng() * 3)];
  state.powerups.push({
    x: pos.x,
    y: pos.y,
    vx: rand(state, -14, 14),
    vy: rand(state, -14, 14),
    kind: chosen,
    color: POWERUP_COLORS[chosen],
    rot: 0,
    pulse: state.rng() * Math.PI * 2,
    life: 12,
  });
}

export function spawnBurst(state, x, y, color, count) {
  for (let i = 0; i < count; i += 1) {
    const angle = state.rng() * Math.PI * 2;
    const speed = 40 + state.rng() * 240;
    state.particles.push({
      x,
      y,
      vx: Math.cos(angle) * speed,
      vy: Math.sin(angle) * speed,
      life: 0.4 + state.rng() * 0.5,
      maxLife: 0.9,
      size: 1.5 + state.rng() * 3,
      color,
    });
  }
}

function wrap(v, max) {
  if (v < -40) return max + 30;
  if (v > max + 40) return -30;
  return v;
}

export function updateShards(state, dt, magnet) {
  const p = state.player;
  for (let i = state.shards.length - 1; i >= 0; i -= 1) {
    const s = state.shards[i];
    if (magnet) {
      const dx = p.x - s.x;
      const dy = p.y - s.y;
      const d = Math.hypot(dx, dy);
      if (d < 260 && d > 1) {
        const pull = 900 * (1 - d / 260);
        s.vx += (dx / d) * pull * dt;
        s.vy += (dy / d) * pull * dt;
      }
    }
    s.x += s.vx * dt;
    s.y += s.vy * dt;
    s.x = wrap(s.x, WORLD_W);
    s.y = wrap(s.y, WORLD_H);
    s.rot += s.spin * dt;
    s.pulse += dt * 3;
  }
}

export function updateHazards(state, dt, baseSpeed) {
  // Hazards keep their own velocity but drift toward the middle of the field
  // very gently, so they cross the play area instead of hugging the edges.
  for (const list of [state.mines, state.rocks]) {
    for (let i = list.length - 1; i >= 0; i -= 1) {
      const h = list[i];
      h.x += h.vx * dt;
      h.y += h.vy * dt;
      h.rot += h.spin * dt;
      h.pulse = (h.pulse ?? 0) + dt * 2.4;
      // Despawn far outside; the spawner replaces them.
      if (h.x < -120 || h.x > WORLD_W + 120 || h.y < -120 || h.y > WORLD_H + 120) {
        list.splice(i, 1);
      }
    }
  }
  void baseSpeed;
}

export function updatePowerups(state, dt) {
  for (let i = state.powerups.length - 1; i >= 0; i -= 1) {
    const pw = state.powerups[i];
    pw.x += pw.vx * dt;
    pw.y += pw.vy * dt;
    pw.x = wrap(pw.x, WORLD_W);
    pw.y = wrap(pw.y, WORLD_H);
    pw.pulse += dt * 3;
    pw.life -= dt;
    if (pw.life <= 0) state.powerups.splice(i, 1);
  }
}

export function updateParticles(state, dt) {
  for (let i = state.particles.length - 1; i >= 0; i -= 1) {
    const pt = state.particles[i];
    pt.x += pt.vx * dt;
    pt.y += pt.vy * dt;
    pt.vx *= 0.96;
    pt.vy *= 0.96;
    pt.life -= dt;
    if (pt.life <= 0) state.particles.splice(i, 1);
  }
}
