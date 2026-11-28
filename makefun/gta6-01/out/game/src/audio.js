// Synthesized sound: every effect is built with WebAudio oscillators and filtered
// noise, so the game needs no audio files and makes no network requests. A small
// bassline + hat loop plays as music. Everything is guarded: no AudioContext
// exists until the first user gesture, and headless runs stay silent.
export function createAudio() {
  let ctx = null;
  let master = null;
  let musicGain = null;
  let engineOsc = null;
  let engineGain = null;
  let sirenOsc = null;
  let sirenGain = null;
  let muted = false;
  let musicTimer = null;
  let step = 0;

  function ensure() {
    if (ctx) return true;
    try {
      const AC = window.AudioContext || window.webkitAudioContext;
      if (!AC) return false;
      ctx = new AC();
      master = ctx.createGain();
      master.gain.value = muted ? 0 : 0.5;
      master.connect(ctx.destination);
      musicGain = ctx.createGain();
      musicGain.gain.value = 0.16;
      musicGain.connect(master);
      engineGain = ctx.createGain();
      engineGain.gain.value = 0;
      engineGain.connect(master);
      engineOsc = ctx.createOscillator();
      engineOsc.type = 'sawtooth';
      engineOsc.frequency.value = 55;
      const engineFilter = ctx.createBiquadFilter();
      engineFilter.type = 'lowpass';
      engineFilter.frequency.value = 420;
      engineOsc.connect(engineFilter);
      engineFilter.connect(engineGain);
      engineOsc.start();
      sirenGain = ctx.createGain();
      sirenGain.gain.value = 0;
      sirenGain.connect(master);
      sirenOsc = ctx.createOscillator();
      sirenOsc.type = 'triangle';
      sirenOsc.frequency.value = 700;
      sirenOsc.connect(sirenGain);
      sirenOsc.start();
      startMusic();
    } catch {
      return false;
    }
    return true;
  }

  function blip(freq, dur, type = 'square', vol = 0.25, slideTo = null) {
    if (!ensure() || muted) return;
    try {
      const t = ctx.currentTime;
      const o = ctx.createOscillator();
      const g = ctx.createGain();
      o.type = type;
      o.frequency.setValueAtTime(freq, t);
      if (slideTo) o.frequency.exponentialRampToValueAtTime(slideTo, t + dur);
      g.gain.setValueAtTime(vol, t);
      g.gain.exponentialRampToValueAtTime(0.001, t + dur);
      o.connect(g);
      g.connect(master);
      o.start(t);
      o.stop(t + dur + 0.02);
    } catch { /* audio is best-effort */ }
  }

  function noise(dur, vol = 0.4, filterFreq = 1800) {
    if (!ensure() || muted) return;
    try {
      const t = ctx.currentTime;
      const len = Math.max(1, Math.floor(ctx.sampleRate * dur));
      const buf = ctx.createBuffer(1, len, ctx.sampleRate);
      const data = buf.getChannelData(0);
      for (let i = 0; i < len; i += 1) data[i] = (Math.random() * 2 - 1) * (1 - i / len);
      const src = ctx.createBufferSource();
      src.buffer = buf;
      const f = ctx.createBiquadFilter();
      f.type = 'lowpass';
      f.frequency.value = filterFreq;
      const g = ctx.createGain();
      g.gain.value = vol;
      src.connect(f);
      f.connect(g);
      g.connect(master);
      src.start(t);
    } catch { /* audio is best-effort */ }
  }

  // 8-step loop: low bassline, 100 BPM feel, scheduled a bar ahead.
  const BASS = [55, 0, 55, 65.4, 55, 0, 82.4, 73.4];
  function startMusic() {
    if (musicTimer) return;
    musicTimer = setInterval(() => {
      if (!ctx || muted) return;
      try {
        const t = ctx.currentTime + 0.05;
        const freq = BASS[step % BASS.length];
        if (freq) {
          const o = ctx.createOscillator();
          const g = ctx.createGain();
          o.type = 'triangle';
          o.frequency.value = freq;
          g.gain.setValueAtTime(0.5, t);
          g.gain.exponentialRampToValueAtTime(0.001, t + 0.28);
          o.connect(g);
          g.connect(musicGain);
          o.start(t);
          o.stop(t + 0.3);
        }
        // Hat tick on off-beats.
        if (step % 2 === 1) {
          const len = Math.floor(ctx.sampleRate * 0.03);
          const buf = ctx.createBuffer(1, len, ctx.sampleRate);
          const d = buf.getChannelData(0);
          for (let i = 0; i < len; i += 1) d[i] = (Math.random() * 2 - 1) * (1 - i / len) * 0.4;
          const src = ctx.createBufferSource();
          src.buffer = buf;
          const f = ctx.createBiquadFilter();
          f.type = 'highpass';
          f.frequency.value = 6000;
          src.connect(f);
          f.connect(musicGain);
          src.start(t);
        }
        step += 1;
      } catch { /* ignore */ }
    }, 300);
  }

  return {
    unlock() { ensure(); if (ctx && ctx.state === 'suspended') ctx.resume().catch(() => {}); },
    get muted() { return muted; },
    toggleMute() {
      muted = !muted;
      if (master && ctx) master.gain.value = muted ? 0 : 0.5;
      return muted;
    },
    click() { blip(660, 0.07, 'square', 0.15); },
    pickup() { blip(520, 0.09, 'sine', 0.3, 1040); },
    cash() { blip(880, 0.12, 'sine', 0.3); setTimeout(() => blip(1320, 0.18, 'sine', 0.3), 90); },
    gunshot() { noise(0.16, 0.5, 2600); blip(180, 0.1, 'square', 0.25, 60); },
    punch() { noise(0.08, 0.3, 900); },
    hit() { blip(220, 0.08, 'square', 0.25, 110); },
    crash() { noise(0.25, 0.5, 700); },
    siren(on) {
      if (!ensure()) return;
      try {
        sirenGain.gain.setTargetAtTime(on && !muted ? 0.05 : 0, ctx.currentTime, 0.2);
        if (on) sirenOsc.frequency.setTargetAtTime(700 + Math.sin(performance.now() / 350) * 220, ctx.currentTime, 0.1);
      } catch { /* ignore */ }
    },
    engine(speedRatio, driving) {
      if (!ensure()) return;
      try {
        engineGain.gain.setTargetAtTime(driving && !muted ? 0.05 + speedRatio * 0.08 : 0, ctx.currentTime, 0.1);
        engineOsc.frequency.setTargetAtTime(50 + speedRatio * 130, ctx.currentTime, 0.1);
      } catch { /* ignore */ }
    },
    fail() { blip(320, 0.25, 'sawtooth', 0.25, 140); },
    success() { blip(523, 0.12, 'sine', 0.3); setTimeout(() => blip(784, 0.2, 'sine', 0.3), 110); },
  };
}
