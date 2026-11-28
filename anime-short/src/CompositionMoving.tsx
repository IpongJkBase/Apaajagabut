import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame } from "remotion";

const SCENE_FRAMES = 150;
const FADE = 20;
const W = 1080;
const H = 1920;

// Deterministic pseudo-random from an index, so frames are stable.
const rnd = (i: number, salt: number) => {
  const v = Math.sin(i * 127.1 + salt * 311.7) * 43758.5453;
  return v - Math.floor(v);
};

const Petals: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <>
      {Array.from({ length: 26 }).map((_, i) => {
        const cycle = 320;
        const offset = rnd(i, 1) * cycle;
        const progress = (((frame + offset) % cycle) + cycle) % cycle / cycle;
        const x0 = rnd(i, 2) * W;
        const size = 12 + rnd(i, 3) * 14;
        const sway = 30 + rnd(i, 4) * 60;
        const x =
          x0 + Math.sin(progress * Math.PI * 2 * (1 + rnd(i, 5)) + rnd(i, 6) * 6) * sway;
        const y = -60 + progress * (H + 120);
        const rot = progress * 360 * (rnd(i, 7) > 0.5 ? 1 : -1) + rnd(i, 8) * 180;
        const opacity = interpolate(progress, [0, 0.08, 0.85, 1], [0, 1, 1, 0]);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: size,
              height: size * 0.7,
              backgroundColor: "#ffb7c9",
              borderRadius: "60% 40% 60% 40%",
              opacity,
              transform: `rotate(${rot}deg)`,
            }}
          />
        );
      })}
    </>
  );
};

const Bokeh: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <>
      {Array.from({ length: 18 }).map((_, i) => {
        const x = rnd(i, 11) * W;
        const y = rnd(i, 12) * H;
        const size = 14 + rnd(i, 13) * 46;
        const phase = rnd(i, 14) * Math.PI * 2;
        const opacity =
          0.15 + 0.55 * (0.5 + 0.5 * Math.sin(frame * 0.04 + phase));
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: y,
              width: size,
              height: size,
              borderRadius: "50%",
              background:
                "radial-gradient(circle, rgba(255,200,90,0.9) 0%, rgba(255,180,60,0.25) 60%, transparent 100%)",
              opacity,
            }}
          />
        );
      })}
    </>
  );
};

const SunGlow: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = 0.08 + 0.07 * (0.5 + 0.5 * Math.sin(frame * 0.03));
  return (
    <div
      style={{
        position: "absolute",
        inset: 0,
        background:
          "radial-gradient(circle at 50% 30%, rgba(255,190,80,0.55) 0%, transparent 55%)",
        opacity,
      }}
    />
  );
};

const SCENES = [
  { img: "scene1.webp", caption: "Senja di pantai", overlay: <SunGlow /> },
  { img: "scene2.webp", caption: "Di bawah sakura", overlay: <Petals /> },
  { img: "scene3.webp", caption: "Lampu kota", overlay: <Bokeh /> },
];

export const AnimeMoving: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ backgroundColor: "#000" }}>
      {SCENES.map((scene, i) => {
        const start = i * SCENE_FRAMES;
        const local = frame - start;
        if (local < 0 || local >= SCENE_FRAMES) return null;
        const scale = interpolate(local, [0, SCENE_FRAMES], [1.0, 1.12]);
        const opacity = interpolate(
          local,
          [0, FADE, SCENE_FRAMES - FADE, SCENE_FRAMES],
          [0, 1, 1, 0]
        );
        return (
          <AbsoluteFill key={i} style={{ opacity }}>
            <Img
              src={staticFile(scene.img)}
              style={{
                width: "100%",
                height: "100%",
                objectFit: "cover",
                transform: `scale(${scale})`,
              }}
            />
            {scene.overlay}
            <div
              style={{
                position: "absolute",
                bottom: 140,
                left: 0,
                right: 0,
                textAlign: "center",
                color: "white",
                fontSize: 44,
                fontWeight: 600,
                fontFamily: "sans-serif",
                textShadow: "0 2px 18px rgba(0,0,0,0.8)",
              }}
            >
              {scene.caption}
            </div>
          </AbsoluteFill>
        );
      })}
    </AbsoluteFill>
  );
};
