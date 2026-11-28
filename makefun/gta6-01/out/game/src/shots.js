// Screenshot scenes behind ?shot=start|drive|chase|mission. Each one stages the
// real game (same city, same rules, same seed) in a chosen state and sets
// window.__shotReady once the frame has painted, so a screenshot is what a
// short game really looks like.
import { LANDMARKS } from './config.js';
import { createCar } from './vehicles.js';

export function stageShot(name, G, hooks) {
  const { startGame, updateCamera, updateSky, enterNearestCar } = hooks;
  const p = G.player;
  const sceneName = ['start', 'drive', 'chase', 'mission'].includes(name) ? name : 'start';

  // Start from a fresh, running game.
  startGame(false);
  G.hud.hideTitle();
  G.screen = 'play';
  G.timeOfDay = sceneName === 'start' ? 8.5 * 3600 : 13 * 3600; // morning title, midday action
  updateSky();

  if (sceneName === 'start') {
    // Title over the city at dawn: Mara on foot outside the garage.
    p.mesh.position.set(LANDMARKS.danteGarage.x, 0, LANDMARKS.danteGarage.z + 26);
    p.camYaw = Math.PI * 0.9;
    G.snapCamera = true;
    G.hud.showTitle();
    G.screen = 'title';
  } else if (sceneName === 'drive') {
    // On street x=-64, driving +z down a proper road.
    p.mesh.position.set(-64, 0, 120);
    const car = createCar(G.scene, 'coupe', -64, 128, 0, 0xd8342c);
    car.parked = true;
    G.cars.push(car);
    enterNearestCar(10);
    p.car.speed = 26;
    p.car.yaw = 0;
    p.camYaw = p.car.yaw + Math.PI;
    G.snapCamera = true;
  } else if (sceneName === 'chase') {
    p.mesh.position.set(-64, 0, 120);
    const car = createCar(G.scene, 'sedan', -64, 128, 0, 0x3a6fd8);
    car.parked = true;
    G.cars.push(car);
    enterNearestCar(10);
    p.car.speed = 30;
    G.addWanted(2); // +1 from the steal above = 3 stars
    // Cruisers where the camera can see them: ahead on the road, closing in.
    // (The player car drives +z here, so "ahead" is +z.)
    const c1 = createCar(G.scene, 'police', -60, 162, Math.PI);
    c1.isPolice = true;
    G.cars.push(c1);
    G.cruisers.push(c1);
    const c2 = createCar(G.scene, 'police', -72, 150, Math.PI);
    c2.isPolice = true;
    G.cars.push(c2);
    G.cruisers.push(c2);
    G.snapCamera = true;
  } else if (sceneName === 'mission') {
    // Final heist: Mara on foot at the warehouse, gunmen out, beacon up.
    G.missions.state.completed = 4;
    G.missions.startNext();
    G.hud.hideBriefing();
    p.mesh.position.set(LANDMARKS.warehouse.x - 16, 0, LANDMARKS.warehouse.z + 20);
    p.camYaw = Math.atan2(-(LANDMARKS.warehouse.x - p.x), -(LANDMARKS.warehouse.z - p.z));
    G.missions.state.active.stage = 1;
    G.hud.setObjective('Take out the 3 Harbor Kings gunmen');
    G.people.spawnEnemies(G, [
      [LANDMARKS.warehouse.x - 10, LANDMARKS.warehouse.z - 8],
      [LANDMARKS.warehouse.x + 12, LANDMARKS.warehouse.z + 6],
      [LANDMARKS.warehouse.x, LANDMARKS.warehouse.z + 14],
    ]);
    G.snapCamera = true;
  }

  // Let the world settle for a few frames, then flag readiness.
  let painted = 0;
  function paint() {
    updateCamera(0.05);
    G.hud.update();
    G.renderer.render(G.scene, G.camera);
    painted += 1;
    if (painted < 4) requestAnimationFrame(paint);
    else window.__shotReady = true;
  }
  requestAnimationFrame(paint);
}
