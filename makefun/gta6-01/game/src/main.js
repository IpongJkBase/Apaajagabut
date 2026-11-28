// Crescent Bay — boot, main loop, screens, wanted system, spray shop, day/night,
// rain, camera, save/load and the debug hooks the play-tests use.
// An original open-world crime game. All names, places and art are original.
import * as THREE from '../vendor/three.module.min.js';
import { CITY, DAY_LENGTH, LANDMARKS, MISSIONS, PALETTE, PLAYER, SAVE_KEY, SPRAY_PRICE, START_TIME, WANTED } from './config.js';
import { createRng } from './rng.js';
import { ACT_CONFIRM, ACT_ENTER_CAR, ACT_MISSION, ACT_MUTE, ACT_PAUSE, ACT_PUNCH, ACT_RAIN, createInput } from './input.js';
import { createAudio } from './audio.js';
import { buildCity } from './city.js';
import {
  createCar, createHelicopter, spawnPoliceCruiser, spawnTraffic,
  updateCruisers, updateHelicopter, updatePlayerCar, updateTraffic,
} from './vehicles.js';
import * as peopleNs from './people.js';
import { createMissions } from './missions.js';
import { createHud } from './hud.js';
import { stageShot } from './shots.js';

const params = new URLSearchParams(window.location.search);
const shot = params.get('shot');
const seedParam = Number.parseInt(params.get('seed') ?? '', 10);
const seed = Number.isInteger(seedParam) ? seedParam : 20261123;

const canvas = document.getElementById('game');
const statusEl = document.getElementById('status');
const renderer = new THREE.WebGLRenderer({ canvas, antialias: true });
renderer.setPixelRatio(Math.min(window.devicePixelRatio, 2));
renderer.setSize(window.innerWidth, window.innerHeight);
renderer.shadowMap.enabled = false;

const scene = new THREE.Scene();
scene.background = new THREE.Color(PALETTE.skyDay);
scene.fog = new THREE.Fog(0x87b5e0, 180, 520);
const camera = new THREE.PerspectiveCamera(62, window.innerWidth / window.innerHeight, 0.1, 900);
camera.position.set(0, 40, 80);

const sun = new THREE.DirectionalLight(PALETTE.sunDay, 1.6);
sun.position.set(100, 160, 60);
scene.add(sun);
const hemi = new THREE.HemisphereLight(0xbfd8ff, 0x3a3a2a, 0.9);
scene.add(hemi);
const moon = new THREE.Mesh(new THREE.SphereGeometry(6, 12, 10), new THREE.MeshBasicMaterial({ color: 0xe8ecf5 }));
moon.visible = false;
scene.add(moon);

const rng = createRng(seed);
const city = buildCity(scene, seed);
const input = createInput(canvas);
const audio = createAudio();

const G = {
  scene, camera, renderer, city, input, audio,
  rng, seed,
  timeOfDay: START_TIME,
  elapsed: 0,
  cars: [], peds: [], cops: [], cruisers: [], enemies: [],
  heli: null, heliWatching: false,
  rainOn: false,
  snapCamera: true,
  player: null, hud: null, missions: null, people: peopleNs,
  effects: null,
  screen: 'title',
  sprayInZone: false,
  sprayCooldown: 0,
  cruiserCooldown: 0,
  lastWantedAt: -100,
  isNight: false,
};
G.player = peopleNs.createPlayer(scene, LANDMARKS.playerStart.x, LANDMARKS.playerStart.z);
G.hud = createHud(G);
G.missions = createMissions(G);
spawnTraffic(G, rng);
peopleNs.spawnPeds(G, rng);

// ---- Effects: muzzle flash, hit markers, enemy tracers --------------------
const flash = new THREE.Mesh(
  new THREE.SphereGeometry(0.35, 8, 6),
  new THREE.MeshBasicMaterial({ color: 0xffe9a0, transparent: true, opacity: 0.95 }),
);
flash.visible = false;
scene.add(flash);
const markers = [];
const tracers = [];
G.effects = {
  muzzle(pos) {
    flash.position.copy(pos);
    flash.visible = true;
    setTimeout(() => { flash.visible = false; }, 60);
  },
  hitMarker(x, y, z) {
    const m = new THREE.Mesh(
      new THREE.SphereGeometry(0.4, 8, 6),
      new THREE.MeshBasicMaterial({ color: 0xffd23a, transparent: true, opacity: 0.9 }),
    );
    m.position.set(x, y, z);
    scene.add(m);
    markers.push({ mesh: m, life: 0.4 });
  },
  enemyShot(e) {
    const geo = new THREE.BufferGeometry().setFromPoints([
      new THREE.Vector3(e.x, 1.4, e.z),
      new THREE.Vector3(G.player.x, 1.2, G.player.z),
    ]);
    const line = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0xffaa33, transparent: true, opacity: 0.9 }));
    scene.add(line);
    tracers.push({ line, life: 0.16 });
  },
};

// ---- Rain -----------------------------------------------------------------
const RAIN_COUNT = 900;
const rainGeo = new THREE.BufferGeometry();
const rainPos = new Float32Array(RAIN_COUNT * 3);
for (let i = 0; i < RAIN_COUNT; i += 1) {
  rainPos[i * 3] = rng.range(-30, 30);
  rainPos[i * 3 + 1] = rng.range(0, 35);
  rainPos[i * 3 + 2] = rng.range(-30, 30);
}
rainGeo.setAttribute('position', new THREE.BufferAttribute(rainPos, 3));
const rain = new THREE.Points(rainGeo, new THREE.PointsMaterial({ color: 0x9ab8d8, size: 0.22, transparent: true, opacity: 0.55 }));
rain.visible = false;
scene.add(rain);

// ---- Save / load -----------------------------------------------------------
function save() {
  try {
    const p = G.player;
    window.localStorage.setItem(SAVE_KEY, JSON.stringify({
      cash: p.cash, health: p.health, ammo: p.ammo, wanted: p.wanted,
      completed: G.missions.state.completed,
      x: p.x, z: p.z, timeOfDay: G.timeOfDay,
    }));
  } catch { /* storage can be off */ }
}
function loadSave() {
  try {
    const raw = window.localStorage.getItem(SAVE_KEY);
    return raw ? JSON.parse(raw) : null;
  } catch { return null; }
}
G.save = save;

// ---- Wanted, death, busted --------------------------------------------------
function addWanted(n) {
  if (n <= 0) return;
  G.player.wanted = Math.min(5, G.player.wanted + n);
  G.player.wantedTimer = 0;
  G.lastWantedAt = G.elapsed;
  // The heat brings foot cops: up to 1 + wanted of them, arriving near Mara.
  const want = Math.min(1 + G.player.wanted, 5);
  while (G.cops.length < want) peopleNs.spawnCop(G, rng);
  // ...and cruisers at 2+ stars, up to wanted - 1 of them. A cruiser that
  // loses the trail (despawns far away) is NOT replaced until the heat rises
  // again — that is what makes escaping cool the wanted level down.
  if (G.player.wanted >= 2) {
    const wantCruisers = Math.min(G.player.wanted - 1, 2);
    while (G.cruisers.length < wantCruisers) spawnPoliceCruiser(G, rng);
    audio.siren(true);
  }
}
G.addWanted = addWanted;

function exitCar(silent = false) {
  const p = G.player;
  if (!p.car) return;
  const car = p.car;
  car.isPlayer = false;
  car.parked = true;
  car.speed = 0;
  p.car = null;
  p.mesh.visible = true;
  p.mesh.position.set(car.x + 3, 0, car.z + 1);
  p.yaw = car.yaw;
  p.camYaw = car.yaw + Math.PI;
  if (!silent) audio.click();
}

function die() {
  const p = G.player;
  if (p.dead) return;
  p.dead = true;
  const lost = Math.floor(p.cash * 0.25);
  p.cash -= lost;
  p.health = PLAYER.maxHealth;
  p.wanted = 0;
  if (p.car) exitCar(true);
  p.mesh.position.set(LANDMARKS.hospital.x, 0, LANDMARKS.hospital.z + 12);
  p.mesh.visible = true;
  G.snapCamera = true;
  audio.fail();
  G.hud.hideBriefing();
  G.hud.hideBusted();
  G.hud.showDead(lost);
  G.screen = 'dead';
  save();
  announce('Wasted. Mara wakes up at the hospital.');
}
G.die = die;

function busted() {
  const p = G.player;
  if (p.dead) return;
  const fine = Math.min(100, Math.floor(p.cash));
  p.cash -= fine;
  p.wanted = 0;
  p.wantedTimer = 0;
  if (p.car) exitCar(true);
  p.mesh.position.set(LANDMARKS.policeStation.x, 0, LANDMARKS.policeStation.z + 12);
  p.mesh.visible = true;
  G.snapCamera = true;
  audio.fail();
  G.hud.hideBriefing();
  G.hud.hideDead();
  G.hud.showBusted(fine);
  G.screen = 'busted';
  save();
  announce('Busted by the Crescent Bay PD.');
}
G.busted = busted;

function enterCar(car) {
  const p = G.player;
  if (!car.stolen && (car.parked || car.isTraffic || car.isPolice)) {
    car.stolen = true;
    addWanted(1);
    G.hud.toast(`Stole a ${car.spec.label} — wanted ${G.player.wanted}★`);
    peopleNs.scarePeds(G, car.x, car.z, 18);
  }
  car.parked = false;
  car.isTraffic = false;
  car.isPlayer = true;
  // A stolen police cruiser stops being a pursuer: it is Mara's car now.
  if (car.isPolice) {
    car.isPolice = false;
    const ci = G.cruisers.indexOf(car);
    if (ci >= 0) G.cruisers.splice(ci, 1);
  }
  p.car = car;
  p.mesh.visible = false;
  audio.pickup();
}

function tryEnterCar(forceRange = 0) {
  const p = G.player;
  if (p.car) { exitCar(); return true; }
  let best = null;
  let bestD = forceRange > 0 ? forceRange : 4.5;
  for (const car of G.cars) {
    if (car.dead) continue;
    const d = Math.hypot(car.x - p.x, car.z - p.z);
    if (d < bestD) { bestD = d; best = car; }
  }
  if (!best) {
    G.hud.toast('No car nearby — get closer and press E');
    return false;
  }
  enterCar(best);
  return true;
}

// ---- Day / night ------------------------------------------------------------
function updateSky() {
  const hour = (G.timeOfDay / 3600) % 24;
  const sunAngle = ((hour - 6) / 12) * Math.PI; // 0 at 06:00, PI at 18:00
  const elev = Math.sin(sunAngle);
  const dayF = Math.max(0, Math.min(1, elev * 2 + 0.25));
  const sky = new THREE.Color(PALETTE.skyNight).lerp(new THREE.Color(PALETTE.skyDay), dayF);
  if (hour > 16 && hour < 20) sky.lerp(new THREE.Color(PALETTE.skyDusk), 0.45 * (1 - Math.abs(hour - 18) / 2));
  scene.background = sky;
  scene.fog.color.copy(sky);
  sun.intensity = 0.25 + dayF * 1.5;
  sun.color.setHex(dayF > 0.4 ? PALETTE.sunDay : PALETTE.sunNight);
  sun.position.set(Math.cos(sunAngle) * 180, Math.max(20, elev * 180 + 20), 80);
  hemi.intensity = 0.35 + dayF * 0.6;
  const night = hour < 6 || hour >= 19;
  moon.visible = night;
  if (night) moon.position.set(-Math.cos(sunAngle) * 200, 160, -120);
  if (night !== G.isNight) {
    G.isNight = night;
    city.setNight(night);
  }
  // Traffic-light lamps.
  const phase = G.elapsed % 12;
  const nsGreen = phase < 5;
  for (const tl of city.trafficLights) {
    tl.red.material.color.setHex(nsGreen ? 0x441111 : 0xff2222);
    tl.green.material.color.setHex(nsGreen ? 0x22ff66 : 0x113311);
  }
}

// ---- Camera -----------------------------------------------------------------
function updateCamera(dt) {
  const p = G.player;
  const target = new THREE.Vector3();
  const desired = new THREE.Vector3();
  // The camera looks well past the player, so the crosshair (screen centre)
  // points where Mara is facing and pistol shots go where you aim.
  const fwd = new THREE.Vector3(-Math.sin(p.camYaw), 0, -Math.cos(p.camYaw));
  if (p.car) {
    const car = p.car;
    // Auto-align behind the car, mouse drag still nudges.
    let want = car.yaw + Math.PI;
    let dy = want - p.camYaw;
    while (dy > Math.PI) dy -= 2 * Math.PI;
    while (dy < -Math.PI) dy += 2 * Math.PI;
    p.camYaw += dy * Math.min(1, 1.6 * dt);
    desired.set(car.x + Math.sin(p.camYaw) * 9.5, 4.2, car.z + Math.cos(p.camYaw) * 9.5);
    target.set(car.x + Math.sin(car.yaw) * 20, 1.5, car.z + Math.cos(car.yaw) * 20);
  } else {
    desired.set(p.x + Math.sin(p.camYaw) * 7.5, 2.6 + p.camPitch * 2.4, p.z + Math.cos(p.camYaw) * 7.5);
    target.set(p.x + fwd.x * 20, 1.2, p.z + fwd.z * 20);
  }
  if (G.snapCamera) {
    camera.position.copy(desired);
    G.snapCamera = false;
  } else {
    const k = 1 - Math.exp(-9 * dt);
    camera.position.lerp(desired, k);
  }
  camera.lookAt(target);
}

// ---- Spray shop ---------------------------------------------------------------
function updateSpray(dt) {
  const p = G.player;
  G.sprayCooldown = Math.max(0, G.sprayCooldown - dt);
  const d = Math.hypot(p.x - city.sprayPos.x, p.z - city.sprayPos.z);
  const inZone = !!p.car && d < 11;
  G.hud.showSpray(inZone && p.wanted > 0);
  if (inZone && !G.sprayInZone && p.wanted > 0) {
    if (p.cash >= SPRAY_PRICE) {
      p.cash -= SPRAY_PRICE;
      p.wanted = 0;
      p.wantedTimer = 0;
      p.car.mesh.children[0].material.color.setHex(Math.floor(rng.next() * 0xffffff));
      audio.cash();
      G.hud.toast(`Spray shop: fresh paint, wanted cleared — $${SPRAY_PRICE}`);
    } else if (G.sprayCooldown <= 0) {
      G.hud.toast(`Spray shop needs $${SPRAY_PRICE} — you have $${Math.floor(p.cash)}`);
      G.sprayCooldown = 4;
    }
  }
  G.sprayInZone = inZone;
}

// ---- Wanted decay + police pressure -------------------------------------------
// Line of sight: a building between Mara and a cop means that cop cannot see
// her, so hiding behind a block cools the heat down even while police are near.
function hasLOS(x1, z1, x2, z2) {
  const dx = x2 - x1;
  const dz = z2 - z1;
  const d = Math.hypot(dx, dz);
  const steps = Math.max(1, Math.ceil(d / 2));
  for (let i = 1; i < steps; i += 1) {
    const x = x1 + (dx * i) / steps;
    const z = z1 + (dz * i) / steps;
    for (const c of G.city.colliders) {
      if (x > c.minX - 0.5 && x < c.maxX + 0.5 && z > c.minZ - 0.5 && z < c.maxZ + 0.5) return false;
    }
  }
  return true;
}

function updateWanted(dt) {
  const p = G.player;
  // Helicopter at 4+ stars, gone once the heat is 2 or less — handled before
  // the early return, so clearing wanted by spray shop or debug also grounds it.
  if (p.wanted >= 4 && !G.heli) {
    G.heli = createHelicopter(scene);
    G.hud.toast('Police helicopter overhead — stay out of sight!');
  } else if (p.wanted <= 2 && G.heli) {
    scene.remove(G.heli.mesh);
    G.heli = null;
  }
  if (p.wanted <= 0) {
    if (G.cruisers.length === 0) audio.siren(false);
    return;
  }
  let nearest = 1e9;
  let seen = false;
  for (const cop of G.cops) {
    const d = Math.hypot(cop.x - p.x, cop.z - p.z);
    nearest = Math.min(nearest, d);
    if (d < WANTED.decayBlockedRange && hasLOS(p.x, p.z, cop.x, cop.z)) seen = true;
  }
  for (const c of G.cruisers) {
    const d = Math.hypot(c.x - p.x, c.z - p.z);
    nearest = Math.min(nearest, d);
    if (d < WANTED.decayBlockedRange && hasLOS(p.x, p.z, c.x, c.z)) seen = true;
  }
  if (G.heli) { nearest = Math.min(nearest, 0); seen = true; }
  if (!seen && !G.heliWatching) {
    p.wantedTimer += dt;
    if (p.wantedTimer >= WANTED.decaySecondsPerStar) {
      p.wanted -= 1;
      p.wantedTimer = 0;
      G.hud.toast(p.wanted === 0 ? 'You lost them — wanted cleared' : `Heat cooling off — wanted ${p.wanted}★`);
    }
  } else {
    p.wantedTimer = 0;
  }
  if (G.cruisers.length === 0) audio.siren(false);
}

// ---- Screens ------------------------------------------------------------------
function announce(msg) { statusEl.textContent = msg; }

function startGame(fromSave) {
  const s = fromSave ? loadSave() : null;
  const p = G.player;
  if (s) {
    p.cash = s.cash;
    p.health = s.health;
    p.ammo = s.ammo;
    p.wanted = s.wanted ?? 0;
    p.mesh.position.set(s.x ?? LANDMARKS.playerStart.x, 0, s.z ?? LANDMARKS.playerStart.z);
    G.timeOfDay = s.timeOfDay ?? START_TIME;
    G.missions.load(s.completed ?? 0);
  } else {
    p.cash = PLAYER.startCash;
    p.health = PLAYER.maxHealth;
    p.ammo = PLAYER.startAmmo;
    p.wanted = 0;
    p.dead = false;
    p.mesh.position.set(LANDMARKS.playerStart.x, 0, LANDMARKS.playerStart.z);
    G.timeOfDay = START_TIME;
    G.missions.load(0);
  }
  p.dead = false;
  G.snapCamera = true;
  G.hud.hideTitle();
  G.hud.hideDead();
  G.hud.hideBusted();
  G.hud.hidePause();
  G.screen = 'play';
  audio.unlock();
  announce('Playing Crescent Bay. Press N to start the next job.');
}

function quitToTitle() {
  save();
  G.hud.hidePause();
  G.hud.showTitle();
  G.screen = 'title';
}

document.getElementById('btn-start').addEventListener('click', () => startGame(false));
document.getElementById('btn-continue').addEventListener('click', () => startGame(true));
document.getElementById('btn-resume').addEventListener('click', () => { G.hud.hidePause(); G.screen = 'play'; });
document.getElementById('btn-quit').addEventListener('click', quitToTitle);
document.getElementById('btn-respawn').addEventListener('click', () => { G.player.dead = false; G.hud.hideDead(); G.screen = 'play'; G.snapCamera = true; });
document.getElementById('btn-release').addEventListener('click', () => { G.hud.hideBusted(); G.screen = 'play'; G.snapCamera = true; });
document.getElementById('btn-brief-ok').addEventListener('click', () => G.hud.hideBriefing());
document.getElementById('btn-mission').addEventListener('click', () => { if (G.screen === 'play') G.missions.startNext(); });

window.addEventListener('resize', () => {
  camera.aspect = window.innerWidth / window.innerHeight;
  camera.updateProjectionMatrix();
  renderer.setSize(window.innerWidth, window.innerHeight);
});

// ---- Shooting -----------------------------------------------------------------
function shoot() {
  const p = G.player;
  if (p.car || p.dead) return;
  if (p.ammo <= 0) { peopleNs.playerShoot(G); return; }
  addWanted(1);
  peopleNs.scarePeds(G, p.x, p.z, 26);
  const dir = new THREE.Vector3();
  camera.getWorldDirection(dir);
  const pos = camera.position.clone().add(dir.multiplyScalar(1.6));
  G.effects.muzzle(pos);
  peopleNs.playerShoot(G);
}

// ---- Main loop ------------------------------------------------------------------
let last = performance.now();
function frame(now) {
  requestAnimationFrame(frame);
  // Clamped at 0.1 s: on a slow machine the game keeps real time instead of
  // running in slow motion (a 10 fps frame still advances a tenth of a second).
  const dt = Math.min(0.1, Math.max(0.001, (now - last) / 1000));
  last = now;

  if (G.screen === 'title') {
    // Attract mode: slow orbit over the city, traffic alive.
    G.elapsed += dt;
    G.timeOfDay = (G.timeOfDay + dt * (86400 / DAY_LENGTH)) % 86400;
    updateTraffic(G, dt, rng);
    peopleNs.updatePeds(G, dt, rng);
    updateSky();
    const a = now / 24000;
    camera.position.set(Math.cos(a) * 190, 95, Math.sin(a) * 190);
    camera.lookAt(0, 0, 0);
    renderer.render(scene, camera);
    return;
  }
  if (G.screen !== 'play') {
    // Esc resumes from pause; Enter/click dismisses nothing here (buttons do).
    if (G.screen === 'pause') {
      const acts = input.takeActions();
      if (acts & ACT_PAUSE) { G.hud.hidePause(); G.screen = 'play'; }
    }
    renderer.render(scene, camera);
    return;
  }
  if (G.hud.briefingOpen()) {
    const acts = input.takeActions();
    if (acts & ACT_CONFIRM) G.hud.hideBriefing();
    renderer.render(scene, camera);
    return;
  }

  G.elapsed += dt;
  G.timeOfDay = (G.timeOfDay + dt * (86400 / DAY_LENGTH)) % 86400;

  const actions = input.takeActions();
  if (actions & ACT_PAUSE) {
    G.hud.showPause();
    G.screen = 'pause';
    renderer.render(scene, camera);
    return;
  }
  if (actions & ACT_MUTE) G.hud.toast(audio.toggleMute() ? 'Sound muted' : 'Sound on');
  if (actions & ACT_RAIN) {
    G.rainOn = !G.rainOn;
    rain.visible = G.rainOn;
    G.hud.toast(G.rainOn ? 'Rain on' : 'Rain off');
  }
  if (actions & ACT_MISSION) G.missions.startNext();
  if (actions & ACT_ENTER_CAR) {
    if (G.missions.interact()) { /* picked up the package */ }
    else tryEnterCar();
  }
  if (actions & ACT_PUNCH) peopleNs.punch(G);
  if (input.takeShoot()) shoot();

  // World updates.
  if (G.player.car) {
    updatePlayerCar(G, G.player.car, input, dt);
    if (G.player.car.damage >= 100) {
      G.hud.toast('Car wrecked!');
      exitCar();
    }
  } else {
    peopleNs.updatePlayer(G, input, dt);
  }
  updateTraffic(G, dt, rng);
  peopleNs.updatePeds(G, dt, rng);
  peopleNs.updateCops(G, dt, rng);
  updateCruisers(G, dt);
  G.heliWatching = false;
  if (G.heli) updateHelicopter(G, dt);
  peopleNs.updateEnemies(G, dt, rng);
  G.missions.update(dt);
  updateWanted(dt);
  updateSpray(dt);
  updateSky();

  // Rain falls around the camera.
  if (G.rainOn) {
    const arr = rainGeo.attributes.position.array;
    for (let i = 0; i < RAIN_COUNT; i += 1) {
      arr[i * 3 + 1] -= 34 * dt;
      if (arr[i * 3 + 1] < 0) {
        arr[i * 3] = camera.position.x + rng.range(-30, 30);
        arr[i * 3 + 1] = camera.position.y + rng.range(20, 35);
        arr[i * 3 + 2] = camera.position.z + rng.range(-30, 30);
      }
    }
    rainGeo.attributes.position.needsUpdate = true;
  }

  // Effect lifetimes.
  for (let i = markers.length - 1; i >= 0; i -= 1) {
    const m = markers[i];
    m.life -= dt;
    m.mesh.scale.multiplyScalar(1 + dt * 6);
    m.mesh.material.opacity = Math.max(0, m.life * 2);
    if (m.life <= 0) { scene.remove(m.mesh); markers.splice(i, 1); }
  }
  for (let i = tracers.length - 1; i >= 0; i -= 1) {
    const t = tracers[i];
    t.life -= dt;
    t.line.material.opacity = Math.max(0, t.life * 5);
    if (t.life <= 0) { scene.remove(t.line); tracers.splice(i, 1); }
  }

  // Health regen is slow; death check.
  if (G.player.health <= 0 && !G.player.dead) die();

  updateCamera(dt);
  G.hud.update();
  renderer.render(scene, camera);
}

// ---- Screenshot staging / normal boot -------------------------------------------
if (shot) {
  stageShot(shot, G, { startGame, updateCamera, updateSky, enterNearestCar: tryEnterCar });
} else {
  G.hud.showTitle();
  requestAnimationFrame(frame);
}

// ---- Debug / play-test hooks ------------------------------------------------------
function snapshot() {
  const p = G.player;
  return {
    screen: G.screen,
    cash: Math.floor(p.cash), health: Math.round(p.health), wanted: p.wanted, ammo: p.ammo,
    missionsCompleted: G.missions.state.completed,
    missionActive: G.missions.isActive(),
    missionId: G.missions.state.active?.def.id ?? null,
    objective: G.missions.objective(),
    playerX: +p.x.toFixed(1), playerZ: +p.z.toFixed(1),
    inCar: !!p.car, carType: p.car?.type ?? null, carDamage: p.car ? Math.round(p.car.damage) : null,
    speedKmh: p.car ? Math.round(Math.abs(p.car.speed) * 3.6) : 0,
    cops: G.cops.length, cruisers: G.cruisers.length, heli: !!G.heli,
    enemiesAlive: G.enemies.filter((e) => !e.dead).length,
    time: G.timeOfDay, rain: G.rainOn, muted: audio.muted,
  };
}

window.__game = {
  version: 'crescent-bay-1',
  G,
  get state() { return snapshot(); },
  start: () => startGame(false),
  continueGame: () => startGame(true),
  startMission: () => G.missions.startNext(),
  teleport(x, z) {
    const p = G.player;
    if (p.car) { p.car.mesh.position.set(x, 0, z); p.car.speed = 0; }
    p.mesh.position.set(x, 0, z);
    G.snapCamera = true;
  },
  enterNearestCar(range = 40) { return tryEnterCar(range); },
  getCar() {
    // Bring the nearest car to Mara and get in (test/debug helper).
    let best = null;
    let bestD = 1e9;
    for (const car of G.cars) {
      if (car.dead) continue;
      const d = Math.hypot(car.x - G.player.x, car.z - G.player.z);
      if (d < bestD) { bestD = d; best = car; }
    }
    if (!best) return false;
    if (G.player.car) exitCar(true);
    best.mesh.position.set(G.player.x + 3, 0, G.player.z);
    return tryEnterCar(8);
  },
  goToGoldCar() {
    const m = G.missions.state.active;
    if (!m?.goldCar) return false;
    if (G.player.car) exitCar(true);
    const gc = m.goldCar;
    G.player.mesh.position.set(gc.x + 2, 0, gc.z);
    G.snapCamera = true;
    enterCar(gc); // the gold coupe itself, never a passing taxi
    return true;
  },
  driveToObjective() {
    const obj = G.missions.objective();
    if (!obj) return false;
    const p = G.player;
    if (!p.car) {
      let best = null;
      let bestD = 1e9;
      for (const car of G.cars) {
        if (car.dead) continue;
        const d = Math.hypot(car.x - p.x, car.z - p.z);
        if (d < bestD) { bestD = d; best = car; }
      }
      if (!best) return false;
      best.mesh.position.set(p.x + 3, 0, p.z);
      tryEnterCar(8);
    }
    if (p.car) {
      // Land on the marker itself: the arrival radius covers the collision
      // push-out if a building stands on the marker.
      p.car.mesh.position.set(obj.x, 0, obj.z);
      p.car.speed = 0;
      p.mesh.position.set(obj.x, 0, obj.z);
    } else {
      p.mesh.position.set(obj.x, 0, obj.z);
    }
    G.snapCamera = true;
    return true;
  },
  walkToObjective() {
    const obj = G.missions.objective();
    if (!obj) return false;
    if (G.player.car) exitCar(true);
    G.player.mesh.position.set(obj.x, 0, obj.z);
    G.snapCamera = true;
    return true;
  },
  interact: () => G.missions.interact(),
  setWanted: (n) => { G.player.wanted = Math.max(0, Math.min(5, n)); G.player.wantedTimer = 0; },
  addWanted: (n) => addWanted(n),
  setCash: (n) => { G.player.cash = n; },
  setHealth: (n) => { G.player.health = n; },
  hurt: (n) => { G.player.health -= n; if (G.player.health <= 0) die(); },
  kill: () => { G.player.health = 0; die(); },
  shootNearestEnemy() {
    const p = G.player;
    let best = null;
    let bestD = 1e9;
    for (const e of G.enemies) {
      if (e.dead) continue;
      const d = Math.hypot(e.x - p.x, e.z - p.z);
      if (d < bestD) { bestD = d; best = e; }
    }
    if (!best) return false;
    const dx = best.x - p.x;
    const dz = best.z - p.z;
    p.camYaw = Math.atan2(-dx, -dz);
    updateCamera(0.05);
    camera.updateMatrixWorld(true);
    if (p.ammo > 0) shoot();
    return true;
  },
  save,
  loadSave,
  setRain: (on) => { G.rainOn = on; rain.visible = on; },
  setTime: (hour) => { G.timeOfDay = hour * 3600; updateSky(); },
};
