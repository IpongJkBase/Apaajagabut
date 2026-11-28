// People: Mara Voss on foot, pedestrians, foot cops and mission gunmen.
// Everyone is built from boxes in code; no models are loaded.
import * as THREE from '../vendor/three.module.min.js';
import { PLAYER, WANTED } from './config.js';
import { createRng } from './rng.js';

function makeHumanoid(jacket, pants, skin = 0xc89878) {
  const g = new THREE.Group();
  const torso = new THREE.Mesh(new THREE.BoxGeometry(0.62, 0.85, 0.34), new THREE.MeshLambertMaterial({ color: jacket }));
  torso.position.y = 1.15;
  g.add(torso);
  const head = new THREE.Mesh(new THREE.SphereGeometry(0.24, 10, 8), new THREE.MeshLambertMaterial({ color: skin }));
  head.position.y = 1.78;
  g.add(head);
  const hair = new THREE.Mesh(new THREE.SphereGeometry(0.25, 10, 8, 0, Math.PI * 2, 0, Math.PI / 2), new THREE.MeshLambertMaterial({ color: 0x1a1210 }));
  hair.position.y = 1.82;
  g.add(hair);
  const legMat = new THREE.MeshLambertMaterial({ color: pants });
  const legL = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.75, 0.26), legMat);
  legL.position.set(-0.16, 0.38, 0);
  legL.name = 'legL';
  g.add(legL);
  const legR = new THREE.Mesh(new THREE.BoxGeometry(0.24, 0.75, 0.26), legMat);
  legR.position.set(0.16, 0.38, 0);
  legR.name = 'legR';
  g.add(legR);
  const armMat = new THREE.MeshLambertMaterial({ color: jacket });
  const armL = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.7, 0.2), armMat);
  armL.position.set(-0.42, 1.15, 0);
  armL.name = 'armL';
  g.add(armL);
  const armR = new THREE.Mesh(new THREE.BoxGeometry(0.18, 0.7, 0.2), armMat);
  armR.position.set(0.42, 1.15, 0);
  armR.name = 'armR';
  g.add(armR);
  return g;
}

export function createPlayer(scene, x, z) {
  const mesh = makeHumanoid(0x7a2a2a, 0x222a33); // Mara: dark red jacket
  mesh.position.set(x, 0, z);
  scene.add(mesh);
  return {
    mesh, yaw: 0, velY: 0, grounded: true,
    health: PLAYER.maxHealth, cash: PLAYER.startCash, ammo: PLAYER.startAmmo,
    wanted: 0, wantedTimer: 0, bustedTimer: 0, dead: false,
    car: null, camYaw: Math.PI, camPitch: 0.32, walkPhase: 0,
    get x() { return mesh.position.x; },
    get z() { return mesh.position.z; },
  };
}

function collideBuildings(G, pos, radius) {
  for (const c of G.city.colliders) {
    if (pos.x > c.minX - radius && pos.x < c.maxX + radius && pos.z > c.minZ - radius && pos.z < c.maxZ + radius) {
      const dxl = pos.x - (c.minX - radius);
      const dxr = (c.maxX + radius) - pos.x;
      const dzl = pos.z - (c.minZ - radius);
      const dzr = (c.maxZ + radius) - pos.z;
      const m = Math.min(dxl, dxr, dzl, dzr);
      if (m === dxl) pos.x = c.minX - radius;
      else if (m === dxr) pos.x = c.maxX + radius;
      else if (m === dzl) pos.z = c.minZ - radius;
      else pos.z = c.maxZ + radius;
    }
  }
}

export function updatePlayer(G, input, dt) {
  const p = G.player;
  if (p.dead || p.car) return;
  const md = input.takeMouseDelta();
  p.camYaw -= md.x * 0.004;
  p.camPitch = Math.max(-0.15, Math.min(1.1, p.camPitch + md.y * 0.003));
  const { f, s } = input.axis();
  const speed = input.run ? PLAYER.runSpeed : PLAYER.walkSpeed;
  const sin = Math.sin(p.camYaw);
  const cos = Math.cos(p.camYaw);
  // Forward is away from the camera: camera sits behind the player.
  let mx = (-sin * f + cos * s);
  let mz = (-cos * f - sin * s);
  const len = Math.hypot(mx, mz);
  if (len > 0.01) {
    mx /= len;
    mz /= len;
    p.mesh.position.x += mx * speed * dt;
    p.mesh.position.z += mz * speed * dt;
    const targetYaw = Math.atan2(mx, mz);
    let dy = targetYaw - p.yaw;
    while (dy > Math.PI) dy -= 2 * Math.PI;
    while (dy < -Math.PI) dy += 2 * Math.PI;
    p.yaw += Math.max(-10 * dt, Math.min(10 * dt, dy));
    p.walkPhase += dt * speed * 1.6;
    const swing = Math.sin(p.walkPhase) * 0.55;
    const legL = p.mesh.getObjectByName('legL');
    const legR = p.mesh.getObjectByName('legR');
    if (legL) legL.rotation.x = swing;
    if (legR) legR.rotation.x = -swing;
  }
  p.mesh.position.x = Math.max(-300, Math.min(300, p.mesh.position.x));
  p.mesh.position.z = Math.max(-300, Math.min(300, p.mesh.position.z));
  collideBuildings(G, p.mesh.position, PLAYER.radius);
  p.mesh.rotation.y = p.yaw;
  // Jump + gravity.
  if (input.jump && p.grounded) {
    p.velY = PLAYER.jumpSpeed;
    p.grounded = false;
  }
  if (!p.grounded) {
    p.velY -= PLAYER.gravity * dt;
    p.mesh.position.y += p.velY * dt;
    if (p.mesh.position.y <= 0) {
      p.mesh.position.y = 0;
      p.velY = 0;
      p.grounded = true;
    }
  }
}

export function spawnPeds(G, rng) {
  const jackets = [0x3a6a8a, 0x8a6a3a, 0x4a7a4a, 0x7a4a6a, 0x555555, 0x9a3a3a, 0x3a8a7a];
  for (let i = 0; i < 22; i += 1) {
    const street = rng.pick([-256, -192, -128, -64, 0, 64, 128, 192, 256]);
    const along = rng.range(-250, 250);
    const ns = rng.next() < 0.5;
    const x = ns ? street + 12 : along;
    const z = ns ? along : street + 12;
    const mesh = makeHumanoid(rng.pick(jackets), 0x2a2a2a, rng.pick([0xc89878, 0x8a5a3a, 0xe8b890, 0x6a3a22]));
    mesh.position.set(x, 0, z);
    G.scene.add(mesh);
    G.peds.push({
      mesh, yaw: rng.range(0, Math.PI * 2), speed: rng.range(1.2, 2),
      state: 'walk', downTimer: 0, fleeTimer: 0, tx: x, tz: z,
      axis: ns ? 'z' : 'x', street,
      get x() { return mesh.position.x; },
      get z() { return mesh.position.z; },
    });
  }
}

export function scarePeds(G, x, z, radius) {
  for (const ped of G.peds) {
    if (ped.state === 'down') continue;
    const d = Math.hypot(ped.x - x, ped.z - z);
    if (d < radius) {
      ped.state = 'flee';
      ped.fleeTimer = 3;
      const away = Math.atan2(ped.x - x, ped.z - z);
      ped.tx = ped.x + Math.sin(away) * 40;
      ped.tz = ped.z + Math.cos(away) * 40;
    }
  }
}

export function knockPed(G, ped, byCar) {
  if (ped.state === 'down') return;
  ped.state = 'down';
  ped.downTimer = 4;
  ped.mesh.rotation.x = -Math.PI / 2;
  ped.mesh.position.y = 0.4;
  G.audio.hit();
  if (byCar) G.addWanted(WANTED.hitPed, 'Hit a pedestrian');
}

export function updatePeds(G, dt, rng) {
  const p = G.player;
  for (const ped of G.peds) {
    if (ped.state === 'down') {
      ped.downTimer -= dt;
      if (ped.downTimer <= 0) {
        ped.state = 'flee';
        ped.fleeTimer = 3;
        ped.mesh.rotation.x = 0;
        ped.mesh.position.y = 0;
      }
      continue;
    }
    if (ped.state === 'flee') {
      ped.fleeTimer -= dt;
      if (ped.fleeTimer <= 0) ped.state = 'walk';
    }
    // Fast car nearby while walking -> flee.
    if (ped.state === 'walk' && p.car && Math.abs(p.car.speed) > 14) {
      const d = Math.hypot(ped.x - p.x, ped.z - p.z);
      if (d < 10) scarePeds(G, p.x, p.z, 12);
    }
    const dx = ped.tx - ped.x;
    const dz = ped.tz - ped.z;
    const dist = Math.hypot(dx, dz);
    if (dist < 2) {
      // New waypoint: keep walking along the sidewalk.
      const dir = rng.next() < 0.5 ? 1 : -1;
      const along = rng.range(-250, 250);
      if (ped.axis === 'z') { ped.tx = ped.street + 12; ped.tz = along; }
      else { ped.tx = along; ped.tz = ped.street + 12; }
      continue;
    }
    const speed = ped.state === 'flee' ? 5 : ped.speed;
    ped.yaw = Math.atan2(dx, dz);
    ped.mesh.position.x += (dx / dist) * speed * dt;
    ped.mesh.position.z += (dz / dist) * speed * dt;
    ped.mesh.rotation.y = ped.yaw;
    ped.mesh.position.x = Math.max(-295, Math.min(295, ped.mesh.position.x));
    ped.mesh.position.z = Math.max(-295, Math.min(295, ped.mesh.position.z));
    // Player's car knocks peds down.
    if (p.car && Math.abs(p.car.speed) > 5) {
      const d = Math.hypot(ped.x - p.x, ped.z - p.z);
      if (d < 2.6) knockPed(G, ped, true);
    }
  }
}

export function spawnCop(G, rng) {
  const p = G.player;
  const angle = rng.range(0, Math.PI * 2);
  const x = Math.max(-280, Math.min(280, p.x + Math.cos(angle) * 30));
  const z = Math.max(-280, Math.min(280, p.z + Math.sin(angle) * 30));
  const mesh = makeHumanoid(0x1c2f6e, 0x14181f, 0xc89878);
  // Police cap.
  const cap = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.28, 0.12, 10), new THREE.MeshLambertMaterial({ color: 0x101828 }));
  cap.position.y = 1.98;
  mesh.add(cap);
  mesh.position.set(x, 0, z);
  G.scene.add(mesh);
  const cop = { mesh, yaw: 0, touchTimer: 0, get x() { return mesh.position.x; }, get z() { return mesh.position.z; } };
  G.cops.push(cop);
  return cop;
}

export function updateCops(G, dt, rng) {
  const p = G.player;
  // Cops only arrive when the heat rises (see addWanted in main.js). A cop
  // left far behind loses the trail and is not replaced until wanted rises
  // again — that is what makes hiding cool the wanted level down.
  if (p.wanted === 0) {
    for (const cop of G.cops) G.scene.remove(cop.mesh);
    G.cops.length = 0;
    return;
  }
  for (let i = G.cops.length - 1; i >= 0; i -= 1) {
    const cop = G.cops[i];
    const d = Math.hypot(cop.x - p.x, cop.z - p.z);
    if (d > 150) {
      G.scene.remove(cop.mesh);
      G.cops.splice(i, 1);
    }
  }
  for (const cop of G.cops) {
    const dx = p.x - cop.x;
    const dz = p.z - cop.z;
    const dist = Math.hypot(dx, dz);
    cop.yaw = Math.atan2(dx, dz);
    cop.mesh.rotation.y = cop.yaw;
    const speed = p.car ? 6.8 : 6.4; // cops run; they cannot outrun a car
    cop.mesh.position.x += (dx / Math.max(dist, 0.01)) * speed * dt;
    cop.mesh.position.z += (dz / Math.max(dist, 0.01)) * speed * dt;
    collideBuildings(G, cop.mesh.position, 0.7);
    if (dist < 1.7) {
      cop.touchTimer += dt;
      if (cop.touchTimer > 1.4 && !p.car) {
        G.busted();
        return;
      }
      if (p.car && dist < 2.2) {
        // Cop yanks Mara out of a slow car.
        if (Math.abs(p.car.speed) < 3) G.busted();
      }
    } else {
      cop.touchTimer = Math.max(0, cop.touchTimer - dt);
    }
  }
}

export function spawnEnemies(G, spots) {
  for (const [x, z] of spots) {
    const mesh = makeHumanoid(0x2a2a2a, 0x1a1a1a, 0xc89878);
    const band = new THREE.Mesh(new THREE.CylinderGeometry(0.26, 0.26, 0.1, 10), new THREE.MeshLambertMaterial({ color: 0x8a1a1a }));
    band.position.y = 1.95;
    mesh.add(band);
    mesh.position.set(x, 0, z);
    G.scene.add(mesh);
    G.enemies.push({ mesh, hp: 20, shootTimer: 1, dead: false, get x() { return mesh.position.x; }, get z() { return mesh.position.z; } });
  }
}

export function updateEnemies(G, dt, rng) {
  const p = G.player;
  for (const e of G.enemies) {
    if (e.dead) continue;
    const dx = p.x - e.x;
    const dz = p.z - e.z;
    const dist = Math.hypot(dx, dz);
    e.mesh.rotation.y = Math.atan2(dx, dz);
    if (dist < 46 && !p.dead) {
      e.shootTimer -= dt;
      if (e.shootTimer <= 0) {
        e.shootTimer = 1.3;
        G.audio.gunshot();
        // Hit chance falls with distance; a hit hurts.
        const hitChance = Math.max(0.12, 0.55 - dist / 90);
        if (rng.next() < hitChance) {
          p.health -= rng.int(5, 11);
          G.hud.flashDamage();
          G.hud.toast('Shot by a Harbor King gunman!');
          if (p.health <= 0) G.die();
        }
        // Tracer flash at the gunman's hands.
        G.effects.enemyShot(e);
      }
    }
  }
}

// Player shooting: cone check from the camera through the screen centre.
// Returns the thing hit, if any.
export function playerShoot(G) {
  const p = G.player;
  if (p.ammo <= 0) {
    G.hud.toast('Out of ammo — find an ammo crate');
    G.audio.click();
    return null;
  }
  p.ammo -= 1;
  G.audio.gunshot();
  const cam = G.camera;
  const dir = new THREE.Vector3();
  cam.getWorldDirection(dir);
  // Raycast from Mara's chest along the camera's aim: a ray from the camera
  // itself passes over the head of a close enemy (the camera sits 7+ units
  // behind her and looks down at a shallow angle).
  const origin = new THREE.Vector3(p.x, 1.4, p.z);
  let best = null;
  let bestD = 70;
  const targets = [];
  for (const e of G.enemies) if (!e.dead) targets.push({ kind: 'enemy', ref: e, x: e.x, z: e.z, y: 1.2, r: 1.2 });
  for (const ped of G.peds) if (ped.state !== 'down') targets.push({ kind: 'ped', ref: ped, x: ped.x, z: ped.z, y: 1.1, r: 0.9 });
  for (const cop of G.cops) targets.push({ kind: 'cop', ref: cop, x: cop.x, z: cop.z, y: 1.2, r: 0.9 });
  for (const t of targets) {
    const to = new THREE.Vector3(t.x - origin.x, t.y - origin.y, t.z - origin.z);
    const d = to.length();
    if (d > bestD) continue;
    to.normalize();
    const dot = to.dot(dir);
    if (dot > 0.995) { best = t; bestD = d; }
  }
  if (best) {
    G.effects.hitMarker(best.x, best.y, best.z);
    if (best.kind === 'enemy') {
      best.ref.hp -= 10;
      G.audio.hit();
      if (best.ref.hp <= 0) {
        best.ref.dead = true;
        best.ref.mesh.rotation.x = -Math.PI / 2;
        best.ref.mesh.position.y = 0.4;
        G.hud.toast('Gunman down!');
        G.missions.onEnemyDown();
      }
    } else if (best.kind === 'ped') {
      knockPed(G, best.ref, false);
      G.addWanted(WANTED.hitPed, 'Shot a pedestrian');
    } else if (best.kind === 'cop') {
      G.addWanted(2, 'Shot a cop');
      const i = G.cops.indexOf(best.ref);
      if (i >= 0) { G.scene.remove(best.ref.mesh); G.cops.splice(i, 1); }
      G.hud.toast('Cop down — the whole force is coming!');
    }
    return best;
  }
  return null;
}

export function punch(G) {
  const p = G.player;
  if (p.car) return;
  G.audio.punch();
  let hitAny = false;
  for (const e of G.enemies) {
    if (e.dead) continue;
    if (Math.hypot(e.x - p.x, e.z - p.z) < PLAYER.punchRange) {
      e.hp -= PLAYER.punchDamage;
      hitAny = true;
      if (e.hp <= 0) {
        e.dead = true;
        e.mesh.rotation.x = -Math.PI / 2;
        e.mesh.position.y = 0.4;
        G.missions.onEnemyDown();
      }
    }
  }
  for (const ped of G.peds) {
    if (ped.state !== 'down' && Math.hypot(ped.x - p.x, ped.z - p.z) < PLAYER.punchRange) {
      knockPed(G, ped, false);
      G.addWanted(1, 'Assaulted a pedestrian');
      hitAny = true;
    }
  }
  if (hitAny) G.audio.hit();
}
