// ASTRAL HARVEST — screenshot scenes. Each scene plays the real rules forward
// from a fresh world for a fixed stretch, steered by a simple autopilot, so the
// frame is what a real game looks like and the same seed always gives the same
// frame. Nothing here fakes a state: the title, play, win and over screens are
// all reached through the game's own step function.
import {
  SCREEN_TITLE,
  SCREEN_PLAY,
  SCREEN_OVER,
  SCREEN_WIN,
  WORLD_W,
  WORLD_H,
  createState,
  resetRun,
  step,
} from './game.js';

const STEP = 1 / 60;
const TITLE_SECONDS = 6;
const PLAY_SECONDS = 26;
const LIMIT_SECONDS = 900;

/** A small deterministic RNG so a scene renders the same way every time. */
function mulberry32(a) {
  return function () {
    a |= 0;
    a = (a + 0x6d2b79f5) | 0;
    let t = Math.imul(a ^ (a >>> 15), 1 | a);
    t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t;
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

/** The autopilot's target point for this step, or null to drift. */
function autopilotTarget(state, cautious) {
  const p = state.player;
  if (cautious) {
    // Flee the nearest hazard that is close enough to matter.
    let threat = null;
    let threatD = 170;
    for (const list of [state.mines, state.rocks]) {
      for (const h of list) {
        const d = Math.hypot(h.x - p.x, h.y - p.y);
        if (d < threatD) {
          threatD = d;
          threat = h;
        }
      }
    }
    if (threat) {
      const dx = p.x - threat.x;
      const dy = p.y - threat.y;
      const d = Math.hypot(dx, dy) || 1;
      const reach = 220;
      return {
        x: Math.min(WORLD_W - 40, Math.max(40, p.x + (dx / d) * reach)),
        y: Math.min(WORLD_H - 40, Math.max(40, p.y + (dy / d) * reach)),
      };
    }
  }
  // Chase the nearest shard.
  let shard = null;
  let shardD = Infinity;
  for (const s of state.shards) {
    const d = Math.hypot(s.x - p.x, s.y - p.y);
    if (d < shardD) {
      shardD = d;
      shard = s;
    }
  }
  if (shard) return { x: shard.x, y: shard.y };
  return { x: WORLD_W / 2, y: WORLD_H / 2 };
}

function runSim(state, seconds, cautious) {
  const input = { left: false, right: false, up: false, down: false, mouse: null };
  const steps = Math.floor(seconds / STEP);
  for (let i = 0; i < steps; i += 1) {
    if (state.screen !== SCREEN_PLAY) break;
    input.mouse = autopilotTarget(state, cautious);
    step(state, input, STEP);
  }
  return state.screen;
}

/**
 * Set `state` to the named scene (title, play, win or over; any other name is
 * title) and return the screen to draw and the best score to show.
 * `seed` makes the scene deterministic; `best` is the stored best score.
 */
export function stageShot(name, state, seed, best) {
  // A fresh run from the given seed, so every render of a scene matches.
  const seeded = createState(mulberry32(seed));
  seeded.best = best ?? 0;
  Object.assign(state, seeded);
  if (name === 'play') {
    resetRun(state);
    runSim(state, PLAY_SECONDS, true);
    if (state.screen !== SCREEN_PLAY) {
      // The pilot died early: start over once and take whatever play shows.
      resetRun(state);
      runSim(state, PLAY_SECONDS, true);
    }
    // End on a live combo so the frame shows the multiplier working: keep
    // playing a few more seconds until a shard is collected.
    if (state.screen === SCREEN_PLAY && state.combo === 0) {
      runSim(state, 6, true);
    }
    return { screen: state.screen === SCREEN_PLAY ? SCREEN_PLAY : SCREEN_OVER, best: state.best };
  }
  if (name === 'win') {
    // A careful pilot plays until the tenth wave clears. Retry from scratch a
    // few times: a single unlucky mine should not cost the scene.
    for (let attempt = 0; attempt < 4; attempt += 1) {
      resetRun(state);
      runSim(state, LIMIT_SECONDS, true);
      if (state.screen === SCREEN_WIN) break;
    }
    // The real game records the run's score as the best on winning; the
    // staged frame shows the same number.
    state.best = Math.max(state.best, state.score);
    return { screen: state.screen, best: state.best };
  }
  if (name === 'over') {
    // A greedy pilot chases shards and never dodges: the void catches it.
    resetRun(state);
    runSim(state, LIMIT_SECONDS, false);
    state.best = Math.max(state.best, state.score);
    return { screen: state.screen, best: state.best };
  }
  // Title: let the backdrop drift for a few seconds, never starting a run.
  for (let i = 0; i < TITLE_SECONDS / STEP; i += 1) {
    step(state, { left: false, right: false, up: false, down: false, mouse: null }, STEP);
  }
  return { screen: SCREEN_TITLE, best: state.best };
}
