# Crescent Bay

An original open-world crime game for the make.fun **gta6-01** bounty — a
complete rendition of the genre, built from scratch in a desktop browser.
No Rockstar names, characters, maps or assets: the city, the people, the
story, the art and the sound are all original and generated in code.

**Mara Voss is out of prison and back in Crescent Bay.** Dante Reyes has
five jobs for her against the Harbor Kings, who run the docks.

## Play

Serve `game/` locally (`node serve.ts`, then open http://localhost:8080)
or open `game/index.html` from any static server. Desktop browser,
keyboard + mouse. No network requests at runtime.

- **On foot:** WASD move, Shift run, Space jump, mouse drag to look.
- **Driving:** E near a car to steal it, WASD to drive, Space handbrake drift.
- **Combat:** click to shoot the pistol, F to punch.
- **Jobs:** N (or the Start Mission button) starts the next job from Dante.
  Follow the gold beacon and the minimap marker.
- **Wanted 0–5 stars:** crimes raise it; foot cops chase, cruisers pursue
  at 2+, a helicopter searches at 4+. Hide to cool off, or pay $150 at the
  pink Spray Shop to clear it.
- **Save:** progress saves after every job; Continue on the title screen.
  Death sends Mara to the hospital minus 25% of her cash.
- **Extras:** day/night cycle, traffic that stops at red lights,
  pedestrians who flee gunfire, synthesized sound + music (M mute),
  rain (T).

## Tech

- three.js r160, vendored as `game/vendor/three.module.min.js`.
- ES modules under `game/src/`; all art (buildings, cars, people) and all
  sound (WebAudio synthesis) generated in code. Zero runtime network use.
- `main.ts` (Node 22) copies `game/` + `screenshots/` to `/output` and
  writes `/output/dossier.json` with the vendored make.fun library.
- Screenshots are real renders of the game via `?shot=start|drive|chase|mission`.

## License

MIT — see `LICENSE`.
