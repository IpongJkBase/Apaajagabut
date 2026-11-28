// ASTRAL HARVEST — keyboard and mouse input. The game reads one plain object:
// { left, right, up, down, mouse: {x, y} | null }. Mouse coordinates are in
// world space (1280x720); main.js converts them from the canvas.
const KEYMAP = {
  ArrowLeft: 'left',
  KeyA: 'left',
  ArrowRight: 'right',
  KeyD: 'right',
  ArrowUp: 'up',
  KeyW: 'up',
  ArrowDown: 'down',
  KeyS: 'down',
};

export function createInput() {
  return {
    left: false,
    right: false,
    up: false,
    down: false,
    mouse: null, // { x, y } in world coordinates, or null when the mouse is idle
    mouseFresh: false, // set on every mouse move, cleared by the game each frame
    pressed: new Set(), // keys pressed since the last read, for one-shot actions
  };
}

/** Attach listeners to the window/canvas. Returns a detach function. */
export function attachInput(input, canvas, toWorld) {
  function onKeyDown(event) {
    const action = KEYMAP[event.code];
    if (action) {
      input[action] = true;
      event.preventDefault();
    }
    if (!event.repeat) input.pressed.add(event.code);
    if (event.code === 'Space') event.preventDefault();
  }
  function onKeyUp(event) {
    const action = KEYMAP[event.code];
    if (action) input[action] = false;
  }
  function onMouseMove(event) {
    const rect = canvas.getBoundingClientRect();
    const world = toWorld(event.clientX - rect.left, event.clientY - rect.top);
    input.mouse = world;
    input.mouseFresh = true;
  }
  function onMouseLeave() {
    input.mouse = null;
  }
  function onBlur() {
    input.left = false;
    input.right = false;
    input.up = false;
    input.down = false;
  }
  window.addEventListener('keydown', onKeyDown);
  window.addEventListener('keyup', onKeyUp);
  window.addEventListener('blur', onBlur);
  canvas.addEventListener('mousemove', onMouseMove);
  canvas.addEventListener('mouseleave', onMouseLeave);
  return () => {
    window.removeEventListener('keydown', onKeyDown);
    window.removeEventListener('keyup', onKeyUp);
    window.removeEventListener('blur', onBlur);
    canvas.removeEventListener('mousemove', onMouseMove);
    canvas.removeEventListener('mouseleave', onMouseLeave);
  };
}

/** True when the key was pressed since the last call to takePress. */
export function takePress(input, code) {
  if (input.pressed.has(code)) {
    input.pressed.delete(code);
    return true;
  }
  return false;
}

/** Clear one-shot presses, called once per frame after the game reads them. */
export function clearPresses(input) {
  input.pressed.clear();
}
