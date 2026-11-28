// ASTRAL HARVEST — synthesized sound. Every effect is built from oscillators
// and filtered noise in WebAudio: no audio files, no network. The ambient loop
// is a slow pentatonic arpeggio over a soft pad. Everything is a no-op until
// the player gestures (the browser's autoplay rule) and while muted.

const PENTA = [220.0, 261.63, 293.66, 329.63, 392.0, 440.0, 523.25];

export function createAudio() {
  return {
    ctx: null,
    master: null,
    musicGain: null,
    muted: false,
    musicTimer: null,
    musicStep: 0,
    started: false,
  };
}

function ensureCtx(audio) {
  if (audio.ctx) return audio.ctx;
  const Ctor = window.AudioContext ?? window.webkitAudioContext;
  if (!Ctor) return null;
  let ctx;
  try {
    ctx = new Ctor();
  } catch {
    return null;
  }
  audio.ctx = ctx;
  audio.master = ctx.createGain();
  audio.master.gain.value = audio.muted ? 0 : 0.5;
  audio.master.connect(ctx.destination);
  audio.musicGain = ctx.createGain();
  audio.musicGain.gain.value = 0.16;
  audio.musicGain.connect(audio.master);
  return ctx;
}

/** Call from a user gesture (start, key press, click). Safe to call often. */
export function unlockAudio(audio) {
  const ctx = ensureCtx(audio);
  if (!ctx) return;
  if (ctx.state === 'suspended') void ctx.resume();
  if (!audio.started) {
    audio.started = true;
    startAmbient(audio);
  }
}

export function setMuted(audio, muted) {
  audio.muted = muted;
  if (audio.master && audio.ctx) {
    audio.master.gain.setTargetAtTime(muted ? 0 : 0.5, audio.ctx.currentTime, 0.05);
  }
}

function blip(audio, freq, dur, type, vol, slideTo) {
  const ctx = audio.ctx;
  if (!ctx || audio.muted) return;
  const now = ctx.currentTime;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freq, now);
  if (slideTo) osc.frequency.exponentialRampToValueAtTime(slideTo, now + dur);
  gain.gain.setValueAtTime(vol, now);
  gain.gain.exponentialRampToValueAtTime(0.0001, now + dur);
  osc.connect(gain);
  gain.connect(audio.master);
  osc.start(now);
  osc.stop(now + dur + 0.02);
}

function thud(audio) {
  const ctx = audio.ctx;
  if (!ctx || audio.muted) return;
  const now = ctx.currentTime;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = 'sine';
  osc.frequency.setValueAtTime(160, now);
  osc.frequency.exponentialRampToValueAtTime(38, now + 0.35);
  gain.gain.setValueAtTime(0.9, now);
  gain.gain.exponentialRampToValueAtTime(0.0001, now + 0.4);
  osc.connect(gain);
  gain.connect(audio.master);
  osc.start(now);
  osc.stop(now + 0.42);
  // A burst of noise on top.
  const len = Math.floor(ctx.sampleRate * 0.18);
  const buf = ctx.createBuffer(1, len, ctx.sampleRate);
  const data = buf.getChannelData(0);
  for (let i = 0; i < len; i += 1) data[i] = (Math.random() * 2 - 1) * (1 - i / len);
  const src = ctx.createBufferSource();
  src.buffer = buf;
  const noiseGain = ctx.createGain();
  noiseGain.gain.value = 0.35;
  const filter = ctx.createBiquadFilter();
  filter.type = 'lowpass';
  filter.frequency.value = 900;
  src.connect(filter);
  filter.connect(noiseGain);
  noiseGain.connect(audio.master);
  src.start(now);
}

/** One event name from game.js's events list. */
export function playEvent(audio, name, combo) {
  if (!audio.ctx) return;
  if (name === 'collect') {
    // The blip climbs with the combo, so a hot streak sounds higher.
    const step = Math.min(combo, 24);
    const base = 520 * Math.pow(2, step / 24);
    blip(audio, base, 0.12, 'sine', 0.5, base * 1.6);
    blip(audio, base * 2, 0.08, 'triangle', 0.18);
  } else if (name === 'hit') {
    thud(audio);
  } else if (name === 'shield') {
    blip(audio, 740, 0.1, 'square', 0.2, 740);
    blip(audio, 988, 0.16, 'sine', 0.3, 988);
  } else if (name === 'power') {
    blip(audio, 660, 0.1, 'sine', 0.4);
    setTimeout(() => blip(audio, 880, 0.1, 'sine', 0.4), 70);
    setTimeout(() => blip(audio, 1320, 0.18, 'sine', 0.35), 140);
  } else if (name === 'wave') {
    const notes = [523.25, 659.25, 783.99, 1046.5];
    notes.forEach((f, i) => setTimeout(() => blip(audio, f, 0.16, 'triangle', 0.35), i * 90));
  } else if (name === 'win') {
    const notes = [523.25, 659.25, 783.99, 1046.5, 1318.5, 1568];
    notes.forEach((f, i) => setTimeout(() => blip(audio, f, 0.22, 'triangle', 0.35), i * 110));
  } else if (name === 'over') {
    const notes = [392, 311.13, 233.08, 174.61];
    notes.forEach((f, i) => setTimeout(() => blip(audio, f, 0.3, 'sawtooth', 0.22), i * 160));
  }
}

function startAmbient(audio) {
  // One soft note every 340 ms, walking the pentatonic scale, plus a slow pad
  // chord that swells underneath. Quiet on purpose.
  audio.musicTimer = setInterval(() => {
    if (!audio.ctx || audio.muted) return;
    const ctx = audio.ctx;
    const step = audio.musicStep;
    audio.musicStep += 1;
    const scale = PENTA;
    const idx = [0, 2, 4, 3, 5, 4, 2, 1][step % 8];
    const freq = scale[idx % scale.length] / 2;
    const now = ctx.currentTime;
    const osc = ctx.createOscillator();
    const gain = ctx.createGain();
    osc.type = 'sine';
    osc.frequency.value = freq;
    gain.gain.setValueAtTime(0.0001, now);
    gain.gain.exponentialRampToValueAtTime(0.5, now + 0.08);
    gain.gain.exponentialRampToValueAtTime(0.0001, now + 1.1);
    osc.connect(gain);
    gain.connect(audio.musicGain);
    osc.start(now);
    osc.stop(now + 1.2);
    // A pad chord every 8 steps.
    if (step % 8 === 0) {
      for (const f of [110, 164.81, 220]) {
        const pad = ctx.createOscillator();
        const pg = ctx.createGain();
        pad.type = 'triangle';
        pad.frequency.value = f;
        pg.gain.setValueAtTime(0.0001, now);
        pg.gain.exponentialRampToValueAtTime(0.12, now + 1.2);
        pg.gain.exponentialRampToValueAtTime(0.0001, now + 3.2);
        pad.connect(pg);
        pg.connect(audio.musicGain);
        pad.start(now);
        pad.stop(now + 3.4);
      }
    }
  }, 340);
}
