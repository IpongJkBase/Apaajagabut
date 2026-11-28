// Crescent Bay — every tuning number in one place.
// An original open-world crime game. All names, places and art are original.
export const SAVE_KEY = 'crescent-bay.save.v1';

export const CITY = {
  pitch: 64,          // distance between neighbouring street centrelines
  halfBlocks: 4,      // streets at -4..4 * pitch  =>  city spans -256..256
  streetWidth: 16,
  blockSize: 48,
  groundSize: 640,
};

export const PLAYER = {
  walkSpeed: 7,
  runSpeed: 12,
  jumpSpeed: 8.5,
  gravity: 24,
  radius: 0.7,
  height: 1.8,
  maxHealth: 100,
  punchRange: 2.4,
  punchDamage: 12,
  startCash: 50,
  startAmmo: 30,
};

export const CAR_TYPES = {
  sedan:  { topSpeed: 34, accel: 16, brake: 30, grip: 6.0, turn: 1.9, color: 0x3a6fd8, label: 'Sedan' },
  coupe:  { topSpeed: 42, accel: 20, brake: 32, grip: 5.2, turn: 2.1, color: 0xd8342c, label: 'Coupe' },
  truck:  { topSpeed: 26, accel: 11, brake: 24, grip: 7.0, turn: 1.4, color: 0x8a7a5a, label: 'Truck' },
  taxi:   { topSpeed: 33, accel: 16, brake: 30, grip: 6.0, turn: 1.9, color: 0xf2c200, label: 'Taxi' },
  police: { topSpeed: 38, accel: 19, brake: 34, grip: 6.4, turn: 2.0, color: 0x1c2f6e, label: 'Cruiser' },
};

export const WANTED = {
  stealCar: 1,
  hitPed: 1,
  shoot: 1,
  speedingNearCop: 1,
  killPed: 2,
  decaySecondsPerStar: 6,   // hidden from police: one star fades each 6 s
  copSeeRange: 55,
  decayBlockedRange: 70,
};

export const SPRAY_PRICE = 150;
export const DEATH_CASH_LOSS = 0.25;
export const BUSTED_FINE = 100;

export const MISSIONS = [
  {
    id: 1, name: 'Getaway Driver', contact: 'Dante Reyes',
    brief: 'Dante Reyes: "Mara, welcome home. First job is easy — get a car, any car, and bring it to the drop-off on Coral Row. Don\'t scratch it."',
    reward: 200,
  },
  {
    id: 2, name: 'The Package', contact: 'Dante Reyes',
    brief: 'Dante Reyes: "A package is waiting at the old ferry terminal. Pick it up on foot and bring it back to my garage. No cops, no noise."',
    reward: 450,
  },
  {
    id: 3, name: 'Hot Delivery', contact: 'Dante Reyes',
    brief: 'Dante Reyes: "The Harbor Kings tipped off the cops. You\'ve got heat on you — deliver the case to the north pier anyway. Lose them or outrun them."',
    reward: 400,
  },
  {
    id: 4, name: 'Grand Theft Coupe', contact: 'Dante Reyes',
    brief: 'Dante Reyes: "A gold coupe is parked outside the Meridian Hotel. It belongs to the Harbor Kings. Take it, bring it to my garage, and it\'s ours."',
    reward: 700,
  },
  {
    id: 5, name: 'The Harbor Heist', contact: 'Dante Reyes',
    brief: 'Dante Reyes: "Last one, Mara. The Harbor Kings keep their cut in the warehouse by the docks. Take out their gunmen, grab the case, and get to the escape boat. After this, Crescent Bay is ours."',
    reward: 1500,
  },
];

// Fixed landmarks (world units, y = 0 ground).
export const LANDMARKS = {
  danteGarage: { x: -96, z: 96, label: "Dante's Garage" },
  dropOff: { x: 160, z: -96, label: 'Drop-off — Coral Row' },
  ferryTerminal: { x: 224, z: 224, label: 'Ferry Terminal' },
  northPier: { x: 32, z: -224, label: 'North Pier' },
  meridianHotel: { x: -224, z: -160, label: 'Meridian Hotel' },
  warehouse: { x: 224, z: 32, label: 'Harbor Warehouse' },
  escapeBoat: { x: 224, z: -224, label: 'Escape Boat' },
  sprayShop: { x: -32, z: 224, label: 'Spray Shop — $150' },
  hospital: { x: -224, z: 224, label: 'St. Anselm Hospital' },
  policeStation: { x: 96, z: -224, label: 'Crescent Bay PD' },
  playerStart: { x: -96, z: 128 },
};

export const PALETTE = {
  skyDay: 0x87b5e0,
  skyDusk: 0xe08a5a,
  skyNight: 0x0b1026,
  sunDay: 0xfff2d0,
  sunNight: 0x8fa8ff,
  road: 0x2b2e33,
  sidewalk: 0x6f6f68,
  building: [0x9a8f7a, 0x7a8a99, 0xa89a80, 0x8a7a8a, 0x6a7a6a, 0xb0a090, 0x5a6a7a, 0x998866],
  windowLit: 0xffd27a,
  windowDark: 0x223344,
  grass: 0x4a7a3a,
  water: 0x1a4a6a,
};

export const DAY_LENGTH = 480; // seconds of real time for a full 24 h cycle
export const START_TIME = 9 * 3600; // 09:00

export const FONT = 'system-ui, -apple-system, "Segoe UI", sans-serif';
