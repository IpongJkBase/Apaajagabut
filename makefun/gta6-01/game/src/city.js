// Crescent Bay — the procedural city. A grid of streets and blocks: buildings with
// lit windows at night, parks, streetlights, a waterfront on the east edge, and the
// named landmarks (garage, spray shop, hospital, police station, warehouse, piers).
// All geometry is generated in code; no textures or models are loaded.
import * as THREE from '../vendor/three.module.min.js';
import { CITY, LANDMARKS, PALETTE } from './config.js';
import { createRng } from './rng.js';

const { pitch, halfBlocks, streetWidth, groundSize } = CITY;

function makeWindowTexture(rng, litRatio) {
  const c = document.createElement('canvas');
  c.width = 64;
  c.height = 128;
  const g = c.getContext('2d');
  // Light base so the building's palette colour shows through the multiply;
  // windows are the dark / lit cells.
  g.fillStyle = '#c9ccd2';
  g.fillRect(0, 0, 64, 128);
  for (let y = 4; y < 124; y += 12) {
    for (let x = 4; x < 60; x += 10) {
      const lit = rng.next() < litRatio;
      g.fillStyle = lit ? '#ffd27a' : '#2c3a4a';
      g.fillRect(x, y, 6, 8);
    }
  }
  const tex = new THREE.CanvasTexture(c);
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

function makeRoadTexture(horizontal = false) {
  const c = document.createElement('canvas');
  c.width = 128;
  c.height = 128;
  const g = c.getContext('2d');
  g.fillStyle = '#2b2e33';
  g.fillRect(0, 0, 128, 128);
  g.fillStyle = '#c8b23a';
  if (horizontal) g.fillRect(0, 62, 128, 4);
  else g.fillRect(62, 0, 4, 128);
  g.fillStyle = '#3a3d42';
  for (let i = 0; i < 40; i += 1) g.fillRect((i * 37) % 128, (i * 53) % 128, 2, 2);
  const tex = new THREE.CanvasTexture(c);
  tex.wrapS = THREE.RepeatWrapping;
  tex.wrapT = THREE.RepeatWrapping;
  tex.colorSpace = THREE.SRGBColorSpace;
  return tex;
}

export function buildCity(scene, seed) {
  const rng = createRng(seed);
  const group = new THREE.Group();
  group.name = 'city';
  scene.add(group);

  const colliders = []; // {minX,maxX,minZ,maxZ} building footprints
  const windowTexDay = makeWindowTexture(rng, 0.15);
  const windowTexNight = makeWindowTexture(rng, 0.65);
  const roadTexNS = makeRoadTexture(false);
  roadTexNS.repeat.set(1, 10);
  const roadTexEW = makeRoadTexture(true);
  roadTexEW.repeat.set(10, 1);

  // Ground: grass base, then road strips, then sidewalks.
  const ground = new THREE.Mesh(
    new THREE.PlaneGeometry(groundSize, groundSize),
    new THREE.MeshLambertMaterial({ color: PALETTE.grass }),
  );
  ground.rotation.x = -Math.PI / 2;
  ground.receiveShadow = true;
  group.add(ground);

  // Water on the east edge (the bay Crescent Bay is named for).
  const water = new THREE.Mesh(
    new THREE.PlaneGeometry(120, groundSize),
    new THREE.MeshLambertMaterial({ color: PALETTE.water }),
  );
  water.rotation.x = -Math.PI / 2;
  water.position.set(groundSize / 2 + 40, 0.05, 0);
  group.add(water);

  const roadMatNS = new THREE.MeshLambertMaterial({ map: roadTexNS });
  const roadMatEW = new THREE.MeshLambertMaterial({ map: roadTexEW });
  const walkMat = new THREE.MeshLambertMaterial({ color: PALETTE.sidewalk });
  for (let k = -halfBlocks; k <= halfBlocks; k += 1) {
    const c = k * pitch;
    const roadNS = new THREE.Mesh(new THREE.PlaneGeometry(streetWidth, groundSize), roadMatNS);
    roadNS.rotation.x = -Math.PI / 2;
    roadNS.position.set(c, 0.08, 0);
    group.add(roadNS);
    const roadEW = new THREE.Mesh(new THREE.PlaneGeometry(groundSize, streetWidth), roadMatEW);
    roadEW.rotation.x = -Math.PI / 2;
    roadEW.position.set(0, 0.08, c);
    group.add(roadEW);
    // Sidewalk strips along each road.
    for (const off of [-streetWidth / 2 - 3, streetWidth / 2 + 3]) {
      const w1 = new THREE.Mesh(new THREE.PlaneGeometry(6, groundSize), walkMat);
      w1.rotation.x = -Math.PI / 2;
      w1.position.set(c + off, 0.06, 0);
      group.add(w1);
      const w2 = new THREE.Mesh(new THREE.PlaneGeometry(groundSize, 6), walkMat);
      w2.rotation.x = -Math.PI / 2;
      w2.position.set(0, 0.06, c + off);
      group.add(w2);
    }
  }

  const buildingGeo = new THREE.BoxGeometry(1, 1, 1);
  buildingGeo.translate(0, 0.5, 0);
  const roofMat = new THREE.MeshLambertMaterial({ color: 0x3a3d42 });
  const lampPosts = [];
  const litWindows = []; // meshes whose material swaps day/night

  // Landmark blocks are kept clear of random buildings.
  const reserved = Object.values(LANDMARKS).map((l) => ({ x: l.x, z: l.z, r: 30 }));
  function isReserved(bx, bz) {
    return reserved.some((r) => Math.abs(bx - r.x) < r.r && Math.abs(bz - r.z) < r.r);
  }

  for (let i = -halfBlocks; i < halfBlocks; i += 1) {
    for (let j = -halfBlocks; j < halfBlocks; j += 1) {
      const bx = (i + 0.5) * pitch;
      const bz = (j + 0.5) * pitch;
      if (isReserved(bx, bz)) continue;
      const roll = rng.next();
      if (roll < 0.14) {
        // Park: grass + trees.
        for (let t = 0; t < 5; t += 1) {
          const tx = bx + rng.range(-18, 18);
          const tz = bz + rng.range(-18, 18);
          const trunk = new THREE.Mesh(
            new THREE.CylinderGeometry(0.5, 0.7, 3, 6),
            new THREE.MeshLambertMaterial({ color: 0x6a4a2a }),
          );
          trunk.position.set(tx, 1.5, tz);
          group.add(trunk);
          const top = new THREE.Mesh(
            new THREE.SphereGeometry(rng.range(2, 3.4), 8, 6),
            new THREE.MeshLambertMaterial({ color: 0x3a6a2a }),
          );
          top.position.set(tx, 4.4, tz);
          group.add(top);
        }
        continue;
      }
      if (roll < 0.2) continue; // empty lot / parking
      const count = rng.int(1, 3);
      for (let b = 0; b < count; b += 1) {
        const w = rng.range(12, 22);
        const d = rng.range(12, 22);
        const h = rng.range(8, 38) * (rng.next() < 0.12 ? 1.8 : 1);
        const ox = bx + (count === 1 ? 0 : rng.range(-12, 12));
        const oz = bz + (count === 1 ? 0 : rng.range(-12, 12));
        const color = rng.pick(PALETTE.building);
        const mat = new THREE.MeshLambertMaterial({ color, map: windowTexDay });
        const mesh = new THREE.Mesh(buildingGeo, mat);
        mesh.scale.set(w, h, d);
        mesh.position.set(ox, 0, oz);
        group.add(mesh);
        const roof = new THREE.Mesh(new THREE.BoxGeometry(w + 0.6, 0.5, d + 0.6), roofMat);
        roof.position.set(ox, h + 0.25, oz);
        group.add(roof);
        colliders.push({ minX: ox - w / 2, maxX: ox + w / 2, minZ: oz - d / 2, maxZ: oz + d / 2, h });
        litWindows.push({ mesh, mat, day: windowTexDay, night: windowTexNight });
        // Rooftop beacon on tall towers.
        if (h > 30) {
          const beacon = new THREE.Mesh(
            new THREE.SphereGeometry(0.5, 8, 6),
            new THREE.MeshBasicMaterial({ color: 0xff2222 }),
          );
          beacon.position.set(ox, h + 1, oz);
          beacon.name = 'beacon';
          group.add(beacon);
        }
      }
    }
  }

  // Landmark buildings: one distinctive block each.
  function landmark(x, z, w, h, d, color, label) {
    const mat = new THREE.MeshLambertMaterial({ color, map: windowTexDay });
    const mesh = new THREE.Mesh(buildingGeo, mat);
    mesh.scale.set(w, h, d);
    mesh.position.set(x, 0, z);
    group.add(mesh);
    colliders.push({ minX: x - w / 2, maxX: x + w / 2, minZ: z - d / 2, maxZ: z + d / 2, h });
    litWindows.push({ mesh, mat, day: windowTexDay, night: windowTexNight });
    return mesh;
  }
  landmark(LANDMARKS.danteGarage.x, LANDMARKS.danteGarage.z, 26, 10, 18, 0x8a5a2a, 'garage');
  landmark(LANDMARKS.warehouse.x, LANDMARKS.warehouse.z, 30, 12, 20, 0x5a5a6a, 'warehouse');
  landmark(LANDMARKS.hospital.x, LANDMARKS.hospital.z, 28, 22, 18, 0xd8d8d0, 'hospital');
  landmark(LANDMARKS.policeStation.x, LANDMARKS.policeStation.z, 24, 14, 18, 0x2a3a6a, 'police');
  landmark(LANDMARKS.meridianHotel.x, LANDMARKS.meridianHotel.z, 22, 30, 16, 0xb09050, 'hotel');
  landmark(LANDMARKS.ferryTerminal.x, LANDMARKS.ferryTerminal.z, 24, 9, 16, 0x4a6a7a, 'ferry');

  // Spray shop: low building + big painted sign board.
  const spray = landmark(LANDMARKS.sprayShop.x, LANDMARKS.sprayShop.z, 20, 8, 14, 0xc22a6a, 'spray');
  const sign = new THREE.Mesh(
    new THREE.BoxGeometry(16, 3, 0.5),
    new THREE.MeshBasicMaterial({ color: 0xff4aa0 }),
  );
  sign.position.set(LANDMARKS.sprayShop.x, 9.5, LANDMARKS.sprayShop.z - 7);
  group.add(sign);

  // Streetlights at every other intersection corner.
  const poleMat = new THREE.MeshLambertMaterial({ color: 0x222222 });
  const lampMat = new THREE.MeshBasicMaterial({ color: 0xffe9a0 });
  const lampGlowMat = new THREE.MeshBasicMaterial({ color: 0xffe9a0, transparent: true, opacity: 0.25 });
  for (let i = -halfBlocks; i <= halfBlocks; i += 1) {
    for (let j = -halfBlocks; j <= halfBlocks; j += 1) {
      if ((i + j) % 2 !== 0) continue;
      const x = i * pitch + streetWidth / 2 + 2;
      const z = j * pitch + streetWidth / 2 + 2;
      const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.18, 0.22, 7, 6), poleMat);
      pole.position.set(x, 3.5, z);
      group.add(pole);
      const arm = new THREE.Mesh(new THREE.BoxGeometry(2.4, 0.18, 0.18), poleMat);
      arm.position.set(x - 1.1, 6.9, z);
      group.add(arm);
      const bulb = new THREE.Mesh(new THREE.SphereGeometry(0.45, 8, 6), lampMat);
      bulb.position.set(x - 2.2, 6.8, z);
      bulb.name = 'lamp';
      group.add(bulb);
      const glow = new THREE.Mesh(new THREE.SphereGeometry(1.6, 8, 6), lampGlowMat);
      glow.position.copy(bulb.position);
      glow.name = 'lampGlow';
      glow.visible = false;
      group.add(glow);
      lampPosts.push({ bulb, glow });
    }
  }

  // Traffic-light poles at the four central intersections.
  const trafficLights = [];
  for (const [ix, iz] of [[0, 0], [0, 128], [-128, 0], [128, -128]]) {
    const pole = new THREE.Mesh(new THREE.CylinderGeometry(0.2, 0.25, 6, 6), poleMat);
    pole.position.set(ix + 10, 3, iz + 10);
    group.add(pole);
    const head = new THREE.Mesh(new THREE.BoxGeometry(1, 2.4, 0.8), new THREE.MeshLambertMaterial({ color: 0x111111 }));
    head.position.set(ix + 10, 6.4, iz + 10);
    group.add(head);
    const lampR = new THREE.Mesh(new THREE.SphereGeometry(0.32, 8, 6), new THREE.MeshBasicMaterial({ color: 0x881111 }));
    lampR.position.set(ix + 10, 7.1, iz + 9.55);
    group.add(lampR);
    const lampG = new THREE.Mesh(new THREE.SphereGeometry(0.32, 8, 6), new THREE.MeshBasicMaterial({ color: 0x11aa33 }));
    lampG.position.set(ix + 10, 5.7, iz + 9.55);
    group.add(lampG);
    trafficLights.push({ red: lampR, green: lampG, x: ix, z: iz });
  }

  // Mission beacon: a tall pulsing column + ring at the active objective.
  const beaconMat = new THREE.MeshBasicMaterial({ color: 0xffd23a, transparent: true, opacity: 0.35 });
  const beacon = new THREE.Mesh(new THREE.CylinderGeometry(2.2, 2.2, 60, 12, 1, true), beaconMat);
  beacon.position.y = 30;
  beacon.visible = false;
  scene.add(beacon);
  const ringMat = new THREE.MeshBasicMaterial({ color: 0xffd23a, transparent: true, opacity: 0.7, side: THREE.DoubleSide });
  const ring = new THREE.Mesh(new THREE.RingGeometry(3, 4.4, 24), ringMat);
  ring.rotation.x = -Math.PI / 2;
  ring.position.y = 0.15;
  ring.visible = false;
  scene.add(ring);

  return {
    group,
    colliders,
    lampPosts,
    trafficLights,
    litWindows,
    beacon,
    ring,
    sprayPos: { x: LANDMARKS.sprayShop.x, z: LANDMARKS.sprayShop.z + 14 },
    setNight(isNight) {
      for (const w of litWindows) w.mat.map = isNight ? w.night : w.day;
      for (const l of lampPosts) l.glow.visible = isNight;
    },
  };
}
