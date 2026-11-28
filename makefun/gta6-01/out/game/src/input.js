// Keyboard + mouse input. Held keys are read every frame; one-shot presses are
// queued as bit flags and taken once by the loop, so a press between frames is
// never lost and never counted twice.
export const ACT_CONFIRM = 1;
export const ACT_PAUSE = 2;
export const ACT_ENTER_CAR = 4;
export const ACT_PUNCH = 8;
export const ACT_INTERACT = 16;
export const ACT_MUTE = 32;
export const ACT_RAIN = 64;
export const ACT_MISSION = 128;

const FORWARD = new Set(['KeyW', 'ArrowUp']);
const BACK = new Set(['KeyS', 'ArrowDown']);
const LEFT = new Set(['KeyA', 'ArrowLeft']);
const RIGHT = new Set(['KeyD', 'ArrowRight']);

export function createInput(canvas) {
  const held = new Set();
  let actions = 0;
  let mouseDX = 0;
  let mouseDY = 0;
  let mouseDown = false;
  let shootQueued = false;
  let dragging = false;
  let lastX = 0;
  let lastY = 0;
  let downX = 0;
  let downY = 0;
  let downT = 0;

  window.addEventListener('keydown', (event) => {
    if (event.repeat) return;
    held.add(event.code);
    if (event.code === 'Space' || event.code === 'Enter') actions |= ACT_CONFIRM;
    if (event.code === 'Escape' || event.code === 'KeyP') actions |= ACT_PAUSE;
    if (event.code === 'KeyE') actions |= ACT_ENTER_CAR | ACT_INTERACT;
    if (event.code === 'KeyF') actions |= ACT_PUNCH;
    if (event.code === 'KeyM') actions |= ACT_MUTE;
    if (event.code === 'KeyT') actions |= ACT_RAIN;
    if (event.code === 'KeyN') actions |= ACT_MISSION;
    if (['Space', 'ArrowUp', 'ArrowDown', 'ArrowLeft', 'ArrowRight'].includes(event.code)) {
      event.preventDefault();
    }
  });
  window.addEventListener('keyup', (event) => held.delete(event.code));
  window.addEventListener('blur', () => held.clear());

  canvas.addEventListener('pointerdown', (event) => {
    dragging = true;
    mouseDown = true;
    lastX = event.clientX;
    lastY = event.clientY;
    downX = event.clientX;
    downY = event.clientY;
    downT = performance.now();
    canvas.setPointerCapture?.(event.pointerId);
  });
  canvas.addEventListener('pointermove', (event) => {
    if (!dragging) return;
    mouseDX += event.clientX - lastX;
    mouseDY += event.clientY - lastY;
    lastX = event.clientX;
    lastY = event.clientY;
  });
  const endDrag = (event) => {
    // A quick click without dragging is a shot; a drag is camera movement.
    if (event && Math.hypot(event.clientX - downX, event.clientY - downY) < 8 && performance.now() - downT < 400) {
      shootQueued = true;
    }
    dragging = false;
    mouseDown = false;
  };
  canvas.addEventListener('pointerup', endDrag);
  canvas.addEventListener('pointercancel', endDrag);

  return {
    get shift() { return held.has('ShiftLeft') || held.has('ShiftRight'); },
    get jump() { return held.has('Space'); },
    get handbrake() { return held.has('Space'); },
    get run() { return held.has('ShiftLeft') || held.has('ShiftRight'); },
    get mouseDown() { return mouseDown; },
    forward() { return (FORWARD.has('KeyW') && held.has('KeyW')) || held.has('ArrowUp') ? 1 : 0; },
    axis() {
      const f = (held.has('KeyW') || held.has('ArrowUp') ? 1 : 0) - (held.has('KeyS') || held.has('ArrowDown') ? 1 : 0);
      const s = (held.has('KeyD') || held.has('ArrowRight') ? 1 : 0) - (held.has('KeyA') || held.has('ArrowLeft') ? 1 : 0);
      return { f, s };
    },
    takeMouseDelta() {
      const d = { x: mouseDX, y: mouseDY };
      mouseDX = 0;
      mouseDY = 0;
      return d;
    },
    takeShoot() {
      const s = shootQueued;
      shootQueued = false;
      return s;
    },
    takeActions() {
      const taken = actions;
      actions = 0;
      return taken;
    },
  };
}
