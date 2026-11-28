// Vehicles: car factory, arcade driving physics, traffic AI, police cruisers
// and the search helicopter. All cars are boxes, cabins and cylinder wheels built
// in code — no models are loaded.
import * as THREE from '../vendor/three.module.min.js';
import { CAR_TYPES, CITY, WANTED } from './config.js';
import { createRng } from './rng.js';

const { pitch, halfBlocks } = CITY;
const STREETS = [];
for (let k = -halfBlocks; k <= halfBlocks; k += 1) STREETS.push(k * pitch);

function laneOffset(axis, dir) {
  // Right-hand traffic: keep to the right of the direction of travel.
  return dir > 0 ? -4 : 4;
}

export function createCar(scene, type, x, z, yaw = 0, colorOverride = null) {
  const spec = CAR_TYPES[type];
  const color = colorOverride ?? spec.color;
  const group = new THREE.Group();
  const bodyMat = new THREE.MeshLambertMaterial({ color });
  const glassMat = new THREE.MeshLambertMaterial({ color: 0x18242e });
  const darkMat = new THREE.MeshLambertMaterial({ color: 0x141414 });

  const len = type === 'truck' ? 6.4 : 4.6;
  const wid = type === 'truck' ? 2.4 : 2.0;
  const bodyH = type === 'truck' ? 1.5 : 0.85;
  const body = new THREE.Mesh(new THREE.BoxGeometry(wid, bodyH, len), bodyMat);
  body.position.y = 0.75;
  group.add(body);
  if (type === 'truck') {
    const bed = new THREE.Mesh(new THREE.BoxGeometry(wid - 0.2, 1.0, len * 0.5), darkMat);
    bed.position.set(0, 1.9, -len * 0.2);
    group.add(bed);
    const cab = new THREE.Mesh(new THREE.BoxGeometry(wid - 0.2, 1.1, len * 0.28), glassMat);
    cab.position.set(0, 1.9, len * 0.32);
    group.add(cab);
  } else {
    const cabin = new THREE.Mesh(new THREE.BoxGeometry(wid - 0.3, 0.75, len * 0.48), glassMat);
    cabin.position.set(0, 1.5, -len * 0.05);
    group.add(cabin);
  }
  // Headlights + taillights.
  const hl = new THREE.MeshBasicMaterial({ color: 0xfff6c0 });
  const tl = new THREE.MeshBasicMaterial({ color: 0xff2222 });
  for (const sx of [-1, 1]) {
    const h = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.2, 0.1), hl);
    h.position.set(sx * (wid / 2 - 0.3), 0.8, len / 2);
    group.add(h);
    const t = new THREE.Mesh(new THREE.BoxGeometry(0.35, 0.2, 0.1), tl);
    t.position.set(sx * (wid / 2 - 0.3), 0.8, -len / 2);
    group.add(t);
  }
  if (type === 'police') {
    const bar = new THREE.Mesh(new THREE.BoxGeometry(1.2, 0.25, 0.4), new THREE.MeshBasicMaterial({ color: 0x2244ff }));
    bar.position.set(0, 2.0, -0.2);
    bar.name = 'lightbar';
    group.add(bar);
    const bar2 = new THREE.Mesh(new THREE.BoxGeometry(0.5, 0.26, 0.42), new THREE.MeshBasicMaterial({ color: 0xff2222 }));
    bar2.position.set(0.55, 2.0, -0.2);
    bar2.name = 'lightbar2';
    group.add(bar2);
  }
  if (type === 'taxi') {
    const sign = new THREE.Mesh(new THREE.BoxGeometry(0.9, 0.25, 0.4), new THREE.MeshBasicMaterial({ color: 0xffe600 }));
    sign.position.set(0, 2.0, -0.2);
    group.add(sign);
  }

  const wheels = [];
  const wheelGeo = new THREE.CylinderGeometry(0.42, 0.42, 0.3, 10);
  wheelGeo.rotateZ(Math.PI / 2);
  for (const [wx, wz] of [[-wid / 2, len / 2 - 0.9], [wid / 2, len / 2 - 0.9], [-wid / 2, -len / 2 + 0.9], [wid / 2, -len / 2 + 0.9]]) {
    const w = new THREE.Mesh(wheelGeo, darkMat);
    w.position.set(wx, 0.42, wz);
    group.add(w);
    wheels.push(w);
  }

  group.position.set(x, 0, z);
  group.rotation.y = yaw;
  scene.add(group);
  return {
    type, spec, mesh: group, wheels,
    yaw, speed: 0, steer: 0, damage: 0,
    isPlayer: false, isTraffic: false, isPolice: false, parked: false,
    // traffic state
    axis: 'z', dir: 1, cruise: 10, stopped: false,
    radius: 2.4, dead: false,
    get x() { return group.position.x; },
    get z() { return group.position.z; },
  };
}

function collideBuildings(G, car) {
  const p = car.mesh.position;
  for (const c of G.city.colliders) {
    if (p.x > c.minX - car.radius && p.x < c.maxX + car.radius && p.z > c.minZ - car.radius && p.z < c.maxZ + car.radius) {
      const dxl = p.x - (c.minX - car.radius);
      const dxr = (c.maxX + car.radius) - p.x;
      const dzl = p.z - (c.minZ - car.radius);
      const dzr = (c.maxZ + car.radius) - p.z;
      const m = Math.min(dxl, dxr, dzl, dzr);
      if (m === dxl) p.x = c.minX - car.radius;
      else if (m === dxr) p.x = c.maxX + car.radius;
      else if (m === dzl) p.z = c.minZ - car.radius;
      else p.z = c.maxZ + car.radius;
      return true;
    }
  }
  return false;
}

function collideCars(G, car) {
  let hit = false;
  for (const other of G.cars) {
    if (other === car || other.dead) continue;
    const dx = car.x - other.x;
    const dz = car.z - other.z;
    const d = Math.hypot(dx, dz);
    const min = car.radius + other.radius - 0.4;
    if (d > 0.01 && d < min) {
      const push = (min - d) / 2;
      const nx = dx / d;
      const nz = dz / d;
      car.mesh.position.x += nx * push;
      car.mesh.position.z += nz * push;
      other.mesh.position.x -= nx * push;
      other.mesh.position.z -= nz * push;
      hit = true;
    }
  }
  return hit;
}

export function updatePlayerCar(G, car, input, dt) {
  const { f, s } = input.axis();
  const handbrake = input.handbrake;
  const top = car.spec.topSpeed * (1 - car.damage / 220);
  if (f > 0) car.speed += car.spec.accel * dt * (car.speed < 0 ? 1.6 : 1);
  else if (f < 0) {
    if (car.speed > 0.5) car.speed -= car.spec.brake * dt;
    else car.speed -= car.spec.accel * 0.6 * dt;
  } else {
    car.speed -= Math.sign(car.speed) * Math.min(Math.abs(car.speed), 8 * dt);
  }
  if (handbrake) car.speed -= Math.sign(car.speed) * Math.min(Math.abs(car.speed), 22 * dt);
  car.speed = Math.max(-top * 0.45, Math.min(top, car.speed));
  const grip = handbrake ? car.spec.grip * 0.35 : car.spec.grip;
  const turnRate = car.spec.turn * (handbrake ? 1.7 : 1) * Math.min(1, Math.abs(car.speed) / 8);
  car.yaw += s * turnRate * Math.sign(car.speed) * dt * (car.speed >= 0 ? 1 : -1);
  const nx = Math.sin(car.yaw);
  const nz = Math.cos(car.yaw);
  const prevSpeed = car.speed;
  car.mesh.position.x += nx * car.speed * dt;
  car.mesh.position.z += nz * car.speed * dt;
  // Keep inside the city; the bay is to the east.
  car.mesh.position.x = Math.max(-300, Math.min(296, car.mesh.position.x));
  car.mesh.position.z = Math.max(-300, Math.min(300, car.mesh.position.z));
  car.mesh.rotation.y = car.yaw;
  car.mesh.rotation.z = -s * Math.min(0.09, Math.abs(car.speed) / 300) * (handbrake ? 2 : 1);
  for (const w of car.wheels) w.rotation.x += car.speed * dt * 2;
  if (collideBuildings(G, car) || collideCars(G, car)) {
    if (Math.abs(prevSpeed) > 12) {
      car.damage += Math.abs(prevSpeed) * 0.5;
      G.audio.crash();
      if (Math.abs(prevSpeed) > 20) G.player.health -= 4;
      G.hud.toast('Crash!');
    }
    car.speed *= 0.4;
  }
  if (car.damage >= 100) {
    car.dead = true;
    G.hud.toast('Car wrecked — get out!');
  }
  // Keep Mara's on-foot position synced with the car she drives: cops, the
  // minimap and the camera all read the player position, and a stale one
  // makes police chase a point inside a building they can never reach.
  G.player.mesh.position.set(car.mesh.position.x, 0, car.mesh.position.z);
  G.audio.engine(Math.abs(car.speed) / car.spec.topSpeed, true);
  return { speedKmh: Math.abs(car.speed) * 3.6 };
}

function nearestStreetCoord(v) {
  let best = STREETS[0];
  for (const s of STREETS) if (Math.abs(v - s) < Math.abs(v - best)) best = s;
  return best;
}

function lightIsGreen(G, axis) {
  // phase cycles every 12 s: NS green 5, yellow 1, EW green 5, yellow 1.
  const phase = G.elapsed % 12;
  const nsGreen = phase < 5;
  return axis === 'z' ? nsGreen : !nsGreen && phase >= 6;
}

export function updateTraffic(G, dt, rng) {
  for (const car of G.cars) {
    if (!car.isTraffic || car.dead) continue;
    const p = car.mesh.position;
    // Car ahead in the same lane?
    let ahead = null;
    let aheadD = 1e9;
    for (const other of G.cars) {
      if (other === car || other.dead) continue;
      const dx = other.x - car.x;
      const dz = other.z - car.z;
      const along = car.axis === 'z' ? dz * car.dir : dx * car.dir;
      const side = car.axis === 'z' ? Math.abs(dx) : Math.abs(dz);
      if (along > 0 && along < aheadD && side < 3.5) { aheadD = along; ahead = other; }
    }
    // Red light ahead?
    let redStop = false;
    if (car.axis === 'z') {
      const nextLine = nearestStreetCoord(p.z + car.dir * 8);
      if (Math.abs(p.z - nextLine) < 10 && !lightIsGreen(G, 'z')) redStop = true;
    } else {
      const nextLine = nearestStreetCoord(p.x + car.dir * 8);
      if (Math.abs(p.x - nextLine) < 10 && !lightIsGreen(G, 'x')) redStop = true;
    }
    const target = (ahead && aheadD < 11) || redStop ? 0 : car.cruise;
    car.speed += Math.sign(target - car.speed) * Math.min(Math.abs(target - car.speed), 10 * dt);
    // Maybe turn at an intersection.
    const onX = Math.abs(p.x - nearestStreetCoord(p.x)) < 1.5;
    const onZ = Math.abs(p.z - nearestStreetCoord(p.z)) < 1.5;
    if (onX && onZ && rng.next() < 0.25 * dt * 10) {
      if (car.axis === 'z') { car.axis = 'x'; car.dir = rng.next() < 0.5 ? 1 : -1; }
      else { car.axis = 'z'; car.dir = rng.next() < 0.5 ? 1 : -1; }
    }
    const targetYaw = car.axis === 'z' ? (car.dir > 0 ? 0 : Math.PI) : (car.dir > 0 ? Math.PI / 2 : -Math.PI / 2);
    let dy = targetYaw - car.yaw;
    while (dy > Math.PI) dy -= 2 * Math.PI;
    while (dy < -Math.PI) dy += 2 * Math.PI;
    car.yaw += Math.max(-2.4 * dt, Math.min(2.4 * dt, dy));
    const street = car.axis === 'z' ? nearestStreetCoord(p.x) : nearestStreetCoord(p.z);
    const off = laneOffset(car.axis, car.dir);
    if (car.axis === 'z') p.x += (street + off - p.x) * Math.min(1, 3 * dt);
    else p.z += (street + off - p.z) * Math.min(1, 3 * dt);
    p.x += Math.sin(car.yaw) * car.speed * dt;
    p.z += Math.cos(car.yaw) * car.speed * dt;
    car.mesh.rotation.y = car.yaw;
    for (const w of car.wheels) w.rotation.x += car.speed * dt * 2;
    // Wrap around the city edge instead of driving into the bay.
    if (p.x > 290 || p.x < -290 || p.z > 290 || p.z < -290) {
      car.dir *= -1;
      car.axis = car.axis === 'z' ? 'z' : 'z';
      p.x = Math.max(-280, Math.min(280, p.x));
      p.z = Math.max(-280, Math.min(280, p.z));
    }
    collideCars(G, car);
  }
}

export function spawnTraffic(G, rng) {
  const types = ['sedan', 'coupe', 'truck', 'taxi', 'sedan', 'taxi'];
  for (let i = 0; i < 14; i += 1) {
    const type = rng.pick(types);
    const axis = rng.next() < 0.5 ? 'z' : 'x';
    const street = rng.pick(STREETS.slice(1, -1));
    const along = rng.range(-240, 240);
    const dir = rng.next() < 0.5 ? 1 : -1;
    const x = axis === 'z' ? street + laneOffset('z', dir) : along;
    const z = axis === 'z' ? along : street + laneOffset('x', dir);
    const car = createCar(G.scene, type, x, z, axis === 'z' ? (dir > 0 ? 0 : Math.PI) : (dir > 0 ? Math.PI / 2 : -Math.PI / 2));
    car.isTraffic = true;
    car.axis = axis;
    car.dir = dir;
    car.cruise = rng.range(8, 13);
    car.speed = car.cruise;
    G.cars.push(car);
  }
  // Parked cars (stealable) along sidewalks.
  for (let i = 0; i < 9; i += 1) {
    const type = rng.pick(['sedan', 'coupe', 'truck', 'taxi']);
    const street = rng.pick(STREETS.slice(1, -1));
    const along = rng.range(-240, 240);
    const ns = rng.next() < 0.5;
    const x = ns ? street + 11 : along;
    const z = ns ? along : street + 11;
    const car = createCar(G.scene, type, x, z, ns ? 0 : Math.PI / 2);
    car.parked = true;
    G.cars.push(car);
  }
}

export function spawnPoliceCruiser(G, rng) {
  const p = G.player.mesh.position;
  const angle = rng.range(0, Math.PI * 2);
  const x = Math.max(-280, Math.min(280, p.x + Math.cos(angle) * 60));
  const z = Math.max(-280, Math.min(280, p.z + Math.sin(angle) * 60));
  const car = createCar(G.scene, 'police', x, z, 0);
  car.isPolice = true;
  car.cruise = 30;
  G.cars.push(car);
  G.cruisers.push(car);
  return car;
}

export function updateCruisers(G, dt) {
  for (const car of [...G.cruisers]) {
    if (car.dead || car.isPlayer) continue;
    const p = G.player.mesh.position;
    const dx = p.x - car.x;
    const dz = p.z - car.z;
    const dist = Math.hypot(dx, dz);
    const wantYaw = Math.atan2(dx, dz);
    let dy = wantYaw - car.yaw;
    while (dy > Math.PI) dy -= 2 * Math.PI;
    while (dy < -Math.PI) dy += 2 * Math.PI;
    car.yaw += Math.max(-2.2 * dt, Math.min(2.2 * dt, dy));
    const target = dist > 6 ? car.spec.topSpeed * 0.92 : 4;
    car.speed += Math.sign(target - car.speed) * Math.min(Math.abs(target - car.speed), 18 * dt);
    car.mesh.position.x += Math.sin(car.yaw) * car.speed * dt;
    car.mesh.position.z += Math.cos(car.yaw) * car.speed * dt;
    car.mesh.rotation.y = car.yaw;
    if (collideBuildings(G, car)) car.speed *= 0.3;
    collideCars(G, car);
    // Ram the player's car.
    if (G.player.car && dist < 5) {
      G.player.car.damage += 6 * dt;
      G.player.car.speed *= 0.995;
    }
    // Lost the trail: a cruiser far behind gives up and does not respawn
    // until the heat rises again, so hiding/outrunning can cool wanted down.
    if (dist > 160) {
      G.scene.remove(car.mesh);
      G.cars.splice(G.cars.indexOf(car), 1);
      G.cruisers.splice(G.cruisers.indexOf(car), 1);
      continue;
    }
    // Flash the light bar.
    const t = performance.now() / 300;
    const bar = car.mesh.getObjectByName('lightbar');
    const bar2 = car.mesh.getObjectByName('lightbar2');
    if (bar) bar.material.color.setHex(Math.sin(t) > 0 ? 0x2244ff : 0x881111);
    if (bar2) bar2.material.color.setHex(Math.sin(t) > 0 ? 0xff2222 : 0x2222ff);
    // Despawn when the heat is off.
    if (G.player.wanted === 0 && dist > 90) {
      G.scene.remove(car.mesh);
      G.cars.splice(G.cars.indexOf(car), 1);
      G.cruisers.splice(G.cruisers.indexOf(car), 1);
    }
  }
}

export function createHelicopter(scene) {
  const group = new THREE.Group();
  const body = new THREE.Mesh(
    new THREE.BoxGeometry(4, 1.6, 7),
    new THREE.MeshLambertMaterial({ color: 0x1c2f6e }),
  );
  body.position.y = 0;
  group.add(body);
  const tail = new THREE.Mesh(
    new THREE.BoxGeometry(0.8, 0.8, 5),
    new THREE.MeshLambertMaterial({ color: 0x1c2f6e }),
  );
  tail.position.set(0, 0.3, -5.5);
  group.add(tail);
  const rotor = new THREE.Mesh(new THREE.BoxGeometry(12, 0.12, 0.5), new THREE.MeshLambertMaterial({ color: 0x222222 }));
  rotor.position.y = 1.2;
  rotor.name = 'rotor';
  group.add(rotor);
  const lamp = new THREE.Mesh(new THREE.SphereGeometry(0.5, 8, 6), new THREE.MeshBasicMaterial({ color: 0xffffff }));
  lamp.position.set(0, -1, 2);
  lamp.name = 'lamp';
  group.add(lamp);
  const cone = new THREE.Mesh(
    new THREE.ConeGeometry(9, 55, 16, 1, true),
    new THREE.MeshBasicMaterial({ color: 0xfff6c0, transparent: true, opacity: 0.14, side: THREE.DoubleSide, depthWrite: false }),
  );
  cone.position.y = -28;
  cone.rotation.x = Math.PI;
  group.add(cone);
  scene.add(group);
  return { mesh: group, rotor, angle: 0 };
}

export function updateHelicopter(G, dt) {
  const heli = G.heli;
  if (!heli) return;
  const p = G.player.mesh.position;
  heli.angle += dt * 0.35;
  heli.mesh.position.set(
    p.x + Math.cos(heli.angle) * 34,
    58 + Math.sin(heli.angle * 2) * 3,
    p.z + Math.sin(heli.angle) * 34,
  );
  heli.mesh.rotation.y = Math.atan2(p.x - heli.mesh.position.x, p.z - heli.mesh.position.z);
  heli.rotor.rotation.y += dt * 22;
  // The spotlight keeps the player visible: wanted cannot decay under the heli.
  G.heliWatching = true;
}
