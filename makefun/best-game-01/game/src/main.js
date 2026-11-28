// ASTRAL HARVEST — bootstrap and game loop. Wires the pure logic in game.js
// to the canvas, the HUD, the input and the sound. A `?shot=title|play|win|over`
// parameter stages a screenshot scene instead of the title screen.
import {
  SCREEN_TITLE,
  SCREEN_PLAY,
  SCREEN_PAUSE,
  SCREEN_OVER,
  SCREEN_WIN,
  WORLD_W,
  WORLD_H,
  createState,
  resetRun,
  startRun,
  step,
  noteBest,
  comboMultiplier,
  waveQuota,
} from './game.js';
import { render } from './render.js';
import { createInput, attachInput, takePress, clearPresses } from './input.js';
import { createAudio, unlockAudio, setMuted, playEvent } from './audio.js';
import { stageShot } from './shots.js';

const BEST_KEY = 'astral-harvest-best';

const canvas = document.getElementById('game');
const ctx = canvas.getContext('2d');
const hud = {
  score: document.getElementById('hud-score'),
  wave: document.getElementById('hud-wave'),
  lives: document.getElementById('hud-lives'),
  combo: document.getElementById('hud-combo'),
  hint: document.getElementById('hud-hint'),
};
const statusEl = document.getElementById('status');

const audio = createAudio();
const input = createInput();

let best = 0;
try {
  best = Number(localStorage.getItem(BEST_KEY) ?? 0) || 0;
} catch {
  best = 0;
}

const state = createState(Math.random);
state.best = best;

function saveBest() {
  try {
    localStorage.setItem(BEST_KEY, String(best));
  } catch {
    // Storage may be unavailable; the best score is a nicety, not a rule.
  }
}

function resize() {
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  canvas.width = Math.floor(window.innerWidth * dpr);
  canvas.height = Math.floor(window.innerHeight * dpr);
  canvas.style.width = `${window.innerWidth}px`;
  canvas.style.height = `${window.innerHeight}px`;
}

function toWorld(clientX, clientY) {
  const rect = canvas.getBoundingClientRect();
  return {
    x: ((clientX - rect.left) / rect.width) * WORLD_W,
    y: ((clientY - rect.top) / rect.height) * WORLD_H,
  };
}

attachInput(input, canvas, toWorld);
window.addEventListener('resize', resize);
resize();

function updateHud() {
  hud.score.textContent = `SCORE ${state.score}`;
  hud.wave.textContent = `WAVE ${state.wave}/10`;
  hud.lives.textContent = `♥`.repeat(Math.max(0, state.lives)) + `♡`.repeat(Math.max(0, 3 - state.lives));
  const mult = comboMultiplier(state.combo);
  hud.combo.textContent = state.combo > 1 ? `COMBO x${mult} · ${state.combo}` : '';
  hud.hint.textContent = state.screen === SCREEN_PLAY
    ? `quota ${state.collected}/${waveQuota(state.wave)} · P pause · M mute`
    : '';
  const showHud = state.screen === SCREEN_PLAY || state.screen === SCREEN_PAUSE;
  for (const el of Object.values(hud)) el.style.display = showHud ? '' : 'none';
  if (statusEl) {
    statusEl.textContent = `Score ${state.score}, wave ${state.wave} of 10, ${state.lives} lives, combo ${state.combo}.`;
  }
}

function finishRun() {
  best = noteBest(state, best);
  saveBest();
}

function handlePresses() {
  const shot = new URLSearchParams(window.location.search).get('shot');
  if (shot) return; // Screenshot mode: no keys, the scene is staged.
  if (takePress(input, 'Enter') || takePress(input, 'NumpadEnter')) {
    unlockAudio(audio);
    if (state.screen === SCREEN_TITLE || state.screen === SCREEN_OVER || state.screen === SCREEN_WIN) {
      startRun(state);
    }
  }
  if (takePress(input, 'KeyP')) {
    if (state.screen === SCREEN_PLAY) state.screen = SCREEN_PAUSE;
    else if (state.screen === SCREEN_PAUSE) state.screen = SCREEN_PLAY;
  }
  if (takePress(input, 'KeyR')) {
    unlockAudio(audio);
    if (state.screen !== SCREEN_TITLE) startRun(state);
  }
  if (takePress(input, 'KeyM')) {
    setMuted(audio, !audio.muted);
  }
  if (takePress(input, 'Space')) {
    unlockAudio(audio);
    if (state.screen === SCREEN_TITLE) startRun(state);
  }
}

canvas.addEventListener('click', () => {
  unlockAudio(audio);
  const shot = new URLSearchParams(window.location.search).get('shot');
  if (shot) return;
  if (state.screen === SCREEN_TITLE || state.screen === SCREEN_OVER || state.screen === SCREEN_WIN) {
    startRun(state);
  }
});

// A screenshot scene: stage it once, then keep rendering the live frame.
const shotParam = new URLSearchParams(window.location.search).get('shot');
if (shotParam) {
  const seed = { title: 11, play: 22, win: 33, over: 44 }[shotParam] ?? 11;
  stageShot(shotParam, state, seed, best);
  // The shot scenes are stills of the real game; let the backdrop breathe.
  if (state.screen === SCREEN_TITLE) state.screen = SCREEN_TITLE;
}

let last = performance.now();
let fpsAccum = 0;
let fpsFrames = 0;

function frame(now) {
  const dt = Math.min((now - last) / 1000, 0.05);
  last = now;
  fpsAccum += dt;
  fpsFrames += 1;
  if (fpsAccum >= 1) {
    document.title = `Astral Harvest — ${Math.round(fpsFrames / fpsAccum)} fps`;
    fpsAccum = 0;
    fpsFrames = 0;
  }
  handlePresses();
  const wasScreen = state.screen;
  const events = step(state, input, dt);
  if (state.screen !== wasScreen && (state.screen === SCREEN_OVER || state.screen === SCREEN_WIN)) {
    finishRun();
  }
  for (const e of events) playEvent(audio, e, state.combo);
  clearPresses(input);
  updateHud();

  const scale = Math.min(canvas.width / WORLD_W, canvas.height / WORLD_H);
  const ox = (canvas.width - WORLD_W * scale) / 2;
  const oy = (canvas.height - WORLD_H * scale) / 2;
  ctx.setTransform(1, 0, 0, 1, 0, 0);
  ctx.fillStyle = '#04040f';
  ctx.fillRect(0, 0, canvas.width, canvas.height);
  ctx.setTransform(scale, 0, 0, scale, ox, oy);
  render(ctx, state, best);
  requestAnimationFrame(frame);
}

updateHud();
requestAnimationFrame(frame);
