// Missions: the five-job story arc with Dante Reyes against the Harbor Kings.
// Each mission has an objective marker (minimap + 3D beacon), start/finish
// triggers, success/fail states and a cash reward.
import { MISSIONS, LANDMARKS } from './config.js';
import { createCar } from './vehicles.js';

export function createMissions(G) {
  const state = {
    completed: 0,       // missions finished
    active: null,       // { def, stage, objective, timer, goldCar }
    allDone: false,
  };

  function setObjective(x, z, label) {
    state.active.objective = { x, z, label };
    G.city.beacon.visible = true;
    G.city.beacon.position.set(x, 30, z);
    G.city.ring.visible = true;
    G.city.ring.position.set(x, 0.15, z);
    G.hud.setObjective(label);
  }

  function clearObjective() {
    G.city.beacon.visible = false;
    G.city.ring.visible = false;
    G.hud.setObjective(state.completed >= MISSIONS.length ? 'Story complete — Crescent Bay is yours' : 'Press N or Start Mission for the next job');
  }

  function startNext() {
    if (state.active) return false;
    if (state.completed >= MISSIONS.length) {
      G.hud.toast('All missions complete!');
      return false;
    }
    const def = MISSIONS[state.completed];
    state.active = { def, stage: 0, objective: null, timer: 0, goldCar: null, enemiesDown: 0 };
    G.player.ammo += 30;
    G.audio.pickup();
    G.hud.showBriefing(def.name, `Job ${def.id} of 5 — ${def.contact}`, def.brief, `Reward: $${def.reward}  •  Ammo +30`, 12000);
    if (def.id === 1) setObjective(LANDMARKS.dropOff.x, LANDMARKS.dropOff.z, 'Drive a car to the drop-off — Coral Row');
    if (def.id === 2) setObjective(LANDMARKS.ferryTerminal.x, LANDMARKS.ferryTerminal.z + 14, 'Pick up the package at the Ferry Terminal (E)');
    if (def.id === 3) {
      G.addWanted(3);
      G.player.wantedTimer = 0;
      state.active.timer = 100;
      setObjective(LANDMARKS.northPier.x, LANDMARKS.northPier.z, 'Deliver the case to the North Pier — cops on you!');
    }
    if (def.id === 4) {
      const car = createCar(G.scene, 'coupe', LANDMARKS.meridianHotel.x + 14, LANDMARKS.meridianHotel.z + 6, Math.PI / 2, 0xd8b400);
      car.parked = true;
      car.gold = true;
      G.cars.push(car);
      state.active.goldCar = car;
      setObjective(LANDMARKS.meridianHotel.x + 14, LANDMARKS.meridianHotel.z + 6, 'Steal the gold coupe at the Meridian Hotel');
    }
    if (def.id === 5) setObjective(LANDMARKS.warehouse.x, LANDMARKS.warehouse.z + 18, 'Go to the Harbor Warehouse');
    G.hud.toast(`Job ${def.id} started: ${def.name}`);
    return true;
  }

  function complete() {
    const def = state.active.def;
    G.player.cash += def.reward;
    state.completed += 1;
    state.active = null;
    clearObjective();
    G.audio.cash();
    G.hud.toast(`Job complete: ${def.name} — +$${def.reward}`);
    G.hud.showBriefing('Job Complete', def.name, `Dante Reyes: "Clean work, Mara. $${def.reward} is yours."`, `Cash: $${G.player.cash}`, 4500);
    if (state.completed >= MISSIONS.length) state.allDone = true;
    G.save();
  }

  function fail(reason) {
    const def = state.active.def;
    if (state.active.goldCar && !state.active.goldCar.isPlayer) {
      // Leave the gold coupe where it is; the job can be retried.
    }
    state.active = null;
    clearObjective();
    G.audio.fail();
    G.hud.toast(`Job failed: ${reason} — press N to retry`);
  }

  function nearObjective(radius) {
    if (!state.active?.objective) return false;
    const o = state.active.objective;
    const d = Math.hypot(G.player.x - o.x, G.player.z - o.z);
    return d < radius;
  }

  function update(dt) {
    if (!state.active) return;
    const m = state.active;
    // Mission 3 timer.
    if (m.def.id === 3) {
      m.timer -= dt;
      G.hud.setObjective(`Deliver the case to the North Pier — ${Math.max(0, Math.ceil(m.timer))}s left, wanted ${G.player.wanted}★`);
      if (m.timer <= 0) { fail('Out of time'); return; }
    }
    // Beacon pulse.
    if (G.city.beacon.visible) {
      const s = 1 + Math.sin(performance.now() / 300) * 0.15;
      G.city.beacon.scale.set(s, 1, s);
    }
    if (m.def.id === 1) {
      // Arrival radius 15: the drop-off can sit against a building, and the
      // collision push-out can leave a car ~13 units from the marker.
      if (nearObjective(15)) {
        if (G.player.car) complete();
        else G.hud.toast('Get in a car first — Dante wants a driver, not a pedestrian');
      }
    } else if (m.def.id === 2) {
      if (m.stage === 0 && nearObjective(12)) {
        G.hud.setObjective('Package here — press E to pick it up');
      } else if (m.stage === 1 && nearObjective(15)) {
        complete();
      }
    } else if (m.def.id === 3) {
      if (nearObjective(15)) complete();
    } else if (m.def.id === 4) {
      if (m.stage === 0 && G.player.car === m.goldCar) {
        m.stage = 1;
        setObjective(LANDMARKS.danteGarage.x, LANDMARKS.danteGarage.z, 'Bring the gold coupe to Dante\'s Garage');
        G.hud.toast('Gold coupe stolen — get it to the garage!');
        G.addWanted(1, 'Stole the gold coupe');
      } else if (m.stage === 1 && nearObjective(15) && G.player.car === m.goldCar) {
        complete();
      }
    } else if (m.def.id === 5) {
      if (m.stage === 0 && nearObjective(14)) {
        m.stage = 1;
        const spots = [
          [LANDMARKS.warehouse.x - 10, LANDMARKS.warehouse.z - 8],
          [LANDMARKS.warehouse.x + 12, LANDMARKS.warehouse.z + 6],
          [LANDMARKS.warehouse.x, LANDMARKS.warehouse.z + 14],
        ];
        G.people.spawnEnemies(G, spots);
        setObjective(LANDMARKS.warehouse.x, LANDMARKS.warehouse.z, 'Take out the 3 Harbor Kings gunmen');
        G.hud.toast('Harbor Kings gunmen — take them out!');
        G.audio.gunshot();
      } else if (m.stage === 1 && m.enemiesDown >= 3) {
        m.stage = 2;
        setObjective(LANDMARKS.escapeBoat.x, LANDMARKS.escapeBoat.z, 'Get to the escape boat at the east docks');
        G.hud.toast('Warehouse clear — get to the escape boat!');
      } else if (m.stage === 2 && nearObjective(14)) {
        complete();
      }
    }
  }

  function interact() {
    // E at a mission pickup point (mission 2 stage 0).
    if (state.active?.def.id === 2 && state.active.stage === 0 && nearObjective(12)) {
      state.active.stage = 1;
      setObjective(LANDMARKS.danteGarage.x, LANDMARKS.danteGarage.z, 'Bring the package back to Dante\'s Garage');
      G.audio.pickup();
      G.hud.toast('Package collected — back to Dante\'s Garage');
      return true;
    }
    return false;
  }

  function onEnemyDown() {
    if (state.active?.def.id === 5 && state.active.stage === 1) {
      state.active.enemiesDown += 1;
      G.hud.toast(`Gunmen down: ${state.active.enemiesDown}/3`);
    }
  }

  return {
    state,
    startNext,
    update,
    interact,
    onEnemyDown,
    fail,
    objective() { return state.active?.objective ?? null; },
    isActive() { return !!state.active; },
    load(completed) {
      state.completed = completed;
      state.allDone = completed >= MISSIONS.length;
      clearObjective();
    },
  };
}
