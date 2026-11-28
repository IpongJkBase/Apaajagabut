// ASTRAL HARVEST — pure game logic: state, waves, scoring, collisions.
// No DOM, no canvas, no audio here, so the rules can run in a browser or in a
// headless test. Rendering lives in render.js, sound in audio.js.
import {
  spawnShard,
  spawnMine,
  spawnRock,
  spawnPowerup,
  spawnBurst,
  updateParticles,
  updateShards,
  updateHazards,
  updatePowerups,
} from './entities.js';

export const SCREEN_TITLE = 'title';
export const SCREEN_PLAY = 'play';
export const SCREEN_PAUSE = 'pause';
export const SCREEN_OVER = 'over';
export const SCREEN_WIN = 'win';

export const WORLD_W = 1280;
export const WORLD_H = 720;

export const MAX_WAVE = 10;
export const START_LIVES = 3;
export const COMBO_WINDOW = 4; // seconds without a collect before the combo fades
export const MAGNET_RADIUS = 260;
export const MAGNET_SECONDS = 6;
export const SLOW_SECONDS = 3;
export const INVULN_SECONDS = 2;

const PLAYER_RADIUS = 16;
const PLAYER_ACCEL = 1500;
const PLAYER_MAX_SPEED = 420;
const PLAYER_DRAG = 0.92;

/** Shards to collect before a wave clears. Wave 1 asks 10, wave 10 asks 28. */
export function waveQuota(wave) {
  return 8 + wave * 2;
}

/** Hazard pressure for a wave: spawn gaps shrink and speeds grow as waves rise. */
export function waveTuning(wave) {
  return {
    mineGap: Math.max(2.4 - wave * 0.16, 0.9),
    rockGap: Math.max(2.0 - wave * 0.13, 0.8),
    shardGap: 0.85,
    hazardSpeed: 46 + wave * 9,
    maxMines: 3 + wave,
    maxRocks: 2 + wave,
  };
}

/** Combo multiplier from the current combo count: +1 every 8 collects, capped at x5. */
export function comboMultiplier(combo) {
  return Math.min(1 + Math.floor(combo / 8), 5);
}

export function createState(rng) {
  return {
    rng,
    screen: SCREEN_TITLE,
    time: 0,
    score: 0,
    best: 0,
    wave: 1,
    collected: 0,
    lives: START_LIVES,
    combo: 0,
    comboTimer: 0,
    shield: false,
    magnetUntil: 0,
    slowUntil: 0,
    invulnUntil: 0,
    shake: 0,
    banner: null, // { text, sub, until }
    player: {
      x: WORLD_W / 2,
      y: WORLD_H / 2,
      vx: 0,
      vy: 0,
      angle: -Math.PI / 2,
      trail: [],
    },
    shards: [],
    mines: [],
    rocks: [],
    powerups: [],
    particles: [],
    spawn: { shard: 0, mine: 1.2, rock: 2.0, power: 9 },
    stats: { collectedTotal: 0, hits: 0, powerupsTaken: 0 },
    events: [], // one-frame notices for the sound layer: 'collect' | 'hit' | 'shield' | 'power' | 'wave' | 'win' | 'over'
  };
}

export function resetRun(state) {
  const fresh = createState(state.rng);
  fresh.best = state.best;
  Object.assign(state, fresh);
  state.screen = SCREEN_PLAY;
  for (let i = 0; i < 6; i += 1) spawnShard(state, true);
  spawnMine(state);
  spawnRock(state);
}

export function startRun(state) {
  resetRun(state);
}

function showBanner(state, text, sub, seconds) {
  state.banner = { text, sub, until: state.time + seconds };
}

function applyHit(state, hazard) {
  state.stats.hits += 1;
  state.combo = 0;
  state.comboTimer = 0;
  state.shake = 14;
  state.events.push('hit');
  spawnBurst(state, state.player.x, state.player.y, '#ff4f6d', 26);
  if (state.shield) {
    state.shield = false;
    state.invulnUntil = state.time + INVULN_SECONDS;
    state.events.push('shield');
    return;
  }
  state.lives -= 1;
  state.invulnUntil = state.time + INVULN_SECONDS;
  if (state.lives <= 0) {
    state.screen = SCREEN_OVER;
    state.events.push('over');
    spawnBurst(state, state.player.x, state.player.y, '#8ef6ff', 60);
    spawnBurst(state, state.player.x, state.player.y, '#ffd166', 40);
  }
}

function collectShard(state, shard) {
  state.collected += 1;
  state.stats.collectedTotal += 1;
  state.combo += 1;
  state.comboTimer = COMBO_WINDOW;
  const mult = comboMultiplier(state.combo);
  const gained = 10 * mult;
  state.score += gained;
  state.events.push('collect');
  spawnBurst(state, shard.x, shard.y, '#ffd166', 10);
  // A lucky shard hides a power-up.
  if (state.rng() < 0.1) spawnPowerup(state, shard.x, shard.y);
  if (state.collected >= waveQuota(state.wave)) clearWave(state);
}

function clearWave(state) {
  const bonus = 100 * state.wave;
  state.score += bonus;
  state.events.push('wave');
  if (state.wave >= MAX_WAVE) {
    state.score += 1000;
    state.screen = SCREEN_WIN;
    state.events.push('win');
    spawnBurst(state, state.player.x, state.player.y, '#ffd166', 80);
    return;
  }
  state.wave += 1;
  state.collected = 0;
  showBanner(
    state,
    `WAVE ${state.wave}`,
    `quota ${waveQuota(state.wave)} shards — hazards faster`,
    2.2,
  );
  // Clear the field of hazards so the new wave starts fair.
  state.mines.length = 0;
  state.rocks.length = 0;
  for (let i = 0; i < 4; i += 1) spawnShard(state, true);
}

function takePowerup(state, power) {
  state.stats.powerupsTaken += 1;
  state.events.push('power');
  spawnBurst(state, power.x, power.y, power.color, 16);
  if (power.kind === 'shield') {
    state.shield = true;
  } else if (power.kind === 'magnet') {
    state.magnetUntil = state.time + MAGNET_SECONDS;
  } else if (power.kind === 'slow') {
    state.slowUntil = state.time + SLOW_SECONDS;
  }
}

function dist2(ax, ay, bx, by) {
  const dx = ax - bx;
  const dy = ay - by;
  return dx * dx + dy * dy;
}

function stepPlayer(state, input, dt) {
  const p = state.player;
  let ax = 0;
  let ay = 0;
  if (input.left) ax -= 1;
  if (input.right) ax += 1;
  if (input.up) ay -= 1;
  if (input.down) ay += 1;
  if (ax !== 0 || ay !== 0) {
    const len = Math.hypot(ax, ay);
    ax /= len;
    ay /= len;
  } else if (input.mouse) {
    // The mouse steers: accelerate toward the pointer when it is far away.
    const dx = input.mouse.x - p.x;
    const dy = input.mouse.y - p.y;
    const d = Math.hypot(dx, dy);
    if (d > 24) {
      ax = dx / d;
      ay = dy / d;
    }
  }
  p.vx += ax * PLAYER_ACCEL * dt;
  p.vy += ay * PLAYER_ACCEL * dt;
  const drag = Math.pow(PLAYER_DRAG, dt * 60);
  p.vx *= drag;
  p.vy *= drag;
  const speed = Math.hypot(p.vx, p.vy);
  if (speed > PLAYER_MAX_SPEED) {
    p.vx = (p.vx / speed) * PLAYER_MAX_SPEED;
    p.vy = (p.vy / speed) * PLAYER_MAX_SPEED;
  }
  p.x += p.vx * dt;
  p.y += p.vy * dt;
  // Soft walls: bounce off the edges instead of leaving the field.
  if (p.x < 20) { p.x = 20; p.vx = Math.abs(p.vx) * 0.5; }
  if (p.x > WORLD_W - 20) { p.x = WORLD_W - 20; p.vx = -Math.abs(p.vx) * 0.5; }
  if (p.y < 20) { p.y = 20; p.vy = Math.abs(p.vy) * 0.5; }
  if (p.y > WORLD_H - 20) { p.y = WORLD_H - 20; p.vy = -Math.abs(p.vy) * 0.5; }
  if (speed > 30) p.angle = Math.atan2(p.vy, p.vx);
  p.trail.push({ x: p.x, y: p.y, life: 1 });
  if (p.trail.length > 26) p.trail.shift();
  for (const t of p.trail) t.life -= dt * 2.2;
  while (p.trail.length > 0 && p.trail[0].life <= 0) p.trail.shift();
  // A fast comet sheds sparks.
  if (speed > 260 && state.rng() < 0.5) {
    state.particles.push({
      x: p.x - Math.cos(p.angle) * 18,
      y: p.y - Math.sin(p.angle) * 18,
      vx: -p.vx * 0.1 + (state.rng() - 0.5) * 60,
      vy: -p.vy * 0.1 + (state.rng() - 0.5) * 60,
      life: 0.5,
      maxLife: 0.5,
      size: 2 + state.rng() * 2,
      color: '#7fe8ff',
    });
  }
}

function stepPlay(state, input, dt) {
  const tuning = waveTuning(state.wave);
  const slowed = state.time < state.slowUntil;
  const hazardDt = slowed ? dt * 0.4 : dt;

  stepPlayer(state, input, dt);

  // Combo fades when no shard is collected for a while.
  if (state.comboTimer > 0) {
    state.comboTimer -= dt;
    if (state.comboTimer <= 0) state.combo = 0;
  }

  // Spawning. Shards are capped so the field stays readable.
  state.spawn.shard -= dt;
  if (state.spawn.shard <= 0 && state.shards.length < 14) {
    spawnShard(state, false);
    state.spawn.shard = tuning.shardGap * (0.7 + state.rng() * 0.6);
  }
  state.spawn.mine -= dt;
  if (state.spawn.mine <= 0 && state.mines.length < tuning.maxMines) {
    spawnMine(state);
    state.spawn.mine = tuning.mineGap * (0.8 + state.rng() * 0.5);
  }
  state.spawn.rock -= dt;
  if (state.spawn.rock <= 0 && state.rocks.length < tuning.maxRocks) {
    spawnRock(state);
    state.spawn.rock = tuning.rockGap * (0.8 + state.rng() * 0.5);
  }
  state.spawn.power -= dt;
  if (state.spawn.power <= 0) {
    const kinds = ['shield', 'magnet', 'slow'];
    spawnPowerup(state, null, null, kinds[Math.floor(state.rng() * kinds.length)]);
    state.spawn.power = 13 + state.rng() * 6;
  }

  const magnet = state.time < state.magnetUntil;
  updateShards(state, dt, magnet);
  updateHazards(state, hazardDt, tuning.hazardSpeed);
  updatePowerups(state, dt);

  // Collisions with the player.
  const p = state.player;
  const invulnerable = state.time < state.invulnUntil;
  for (let i = state.shards.length - 1; i >= 0; i -= 1) {
    const s = state.shards[i];
    if (dist2(p.x, p.y, s.x, s.y) < (PLAYER_RADIUS + 12) ** 2) {
      state.shards.splice(i, 1);
      collectShard(state, s);
      if (state.screen !== SCREEN_PLAY) return;
    }
  }
  for (let i = state.powerups.length - 1; i >= 0; i -= 1) {
    const pw = state.powerups[i];
    if (dist2(p.x, p.y, pw.x, pw.y) < (PLAYER_RADIUS + 14) ** 2) {
      state.powerups.splice(i, 1);
      takePowerup(state, pw);
    }
  }
  if (!invulnerable) {
    for (let i = state.mines.length - 1; i >= 0; i -= 1) {
      const m = state.mines[i];
      if (dist2(p.x, p.y, m.x, m.y) < (PLAYER_RADIUS + 18) ** 2) {
        state.mines.splice(i, 1);
        applyHit(state, m);
        if (state.screen !== SCREEN_PLAY) return;
        break;
      }
    }
    if (state.screen === SCREEN_PLAY) {
      for (let i = state.rocks.length - 1; i >= 0; i -= 1) {
        const r = state.rocks[i];
        if (dist2(p.x, p.y, r.x, r.y) < (PLAYER_RADIUS + r.radius) ** 2) {
          state.rocks.splice(i, 1);
          applyHit(state, r);
          if (state.screen !== SCREEN_PLAY) return;
          break;
        }
      }
    }
  }

  if (state.shake > 0) state.shake = Math.max(0, state.shake - dt * 26);
  updateParticles(state, dt);
}

/** Advance the world by dt seconds. `input` is {left,right,up,down,mouse}. */
export function step(state, input, dt) {
  state.events.length = 0;
  state.time += dt;
  if (state.banner && state.time >= state.banner.until) state.banner = null;
  if (state.screen === SCREEN_PLAY) {
    stepPlay(state, input, dt);
  } else if (state.screen === SCREEN_TITLE) {
    // The title screen idles: a few shards drift by for the backdrop.
    if (state.shards.length < 5 && state.rng() < dt * 0.8) spawnShard(state, false);
    updateShards(state, dt, false);
    updateParticles(state, dt);
  } else {
    // Paused, won or lost: particles settle, nothing else moves.
    updateParticles(state, dt);
  }
  return state.events;
}

/** Best score lives outside the state so tests can pass one in. */
export function noteBest(state, best) {
  state.best = Math.max(best, state.score);
  return state.best;
}
