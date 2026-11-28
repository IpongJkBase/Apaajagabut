import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame } from "remotion";

const W = 1080;
const H = 1920;
const DURATION = 300;

const rnd = (i: number, salt: number) => {
  const v = Math.sin(i * 127.1 + salt * 311.7) * 43758.5453;
  return v - Math.floor(v);
};

// Twinkling stars across the upper sky (y < 45% of frame).
const Stars: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <>
      {Array.from({ length: 80 }).map((_, i) => {
        const x = (0.03 + rnd(i, 21) * 0.94) * W;
        const y = (0.02 + rnd(i, 22) * 0.43) * H;
        const size = 1.5 + rnd(i, 23) * 2.5;
        const speed = 0.03 + rnd(i, 24) * 0.05;
        const phase = rnd(i, 25) * Math.PI * 2;
        const opacity = 0.15 + 0.8 * (0.5 + 0.5 * Math.sin(frame * speed + phase));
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
              backgroundColor: "#ffffff",
              boxShadow: "0 0 6px 1px rgba(255,255,255,0.8)",
              opacity,
            }}
          />
        );
      })}
    </>
  );
};

// Two soft clouds drifting slowly across the sky.
const Clouds: React.FC = () => {
  const frame = useCurrentFrame();
  const clouds = [
    { y: 0.16 * H, w: 760, h: 200, speed: 0.55, start: -500 },
    { y: 0.3 * H, w: 900, h: 240, speed: 0.35, start: -700 },
  ];
  return (
    <>
      {clouds.map((c, i) => {
        const span = W + 900;
        const x = c.start + (((frame * c.speed) % span) + span) % span;
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: x,
              top: c.y,
              width: c.w,
              height: c.h,
              borderRadius: "50%",
              background:
                "radial-gradient(ellipse, rgba(190,205,240,0.13) 0%, transparent 70%)",
            }}
          />
        );
      })}
    </>
  );
};

// Soft halo around the moon (moon center ~822, 250 in the 1080x1920 frame).
const MoonGlow: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = 0.14 + 0.07 * (0.5 + 0.5 * Math.sin(frame * 0.02));
  return (
    <div
      style={{
        position: "absolute",
        left: 822 - 320,
        top: 250 - 320,
        width: 640,
        height: 640,
        borderRadius: "50%",
        background:
          "radial-gradient(circle, rgba(210,225,255,0.5) 0%, rgba(190,210,255,0.12) 45%, transparent 70%)",
        opacity,
      }}
    />
  );
};

// Warm flicker around the paper lantern (center ~73, 787).
const LanternGlow: React.FC = () => {
  const frame = useCurrentFrame();
  const flicker =
    0.7 +
    0.18 * Math.sin(frame * 0.35) * Math.sin(frame * 0.13 + 1.7) +
    0.06 * Math.sin(frame * 0.9);
  return (
    <div
      style={{
        position: "absolute",
        left: 73 - 260,
        top: 787 - 260,
        width: 520,
        height: 520,
        borderRadius: "50%",
        background:
          "radial-gradient(circle, rgba(255,180,80,0.55) 0%, rgba(255,160,60,0.15) 45%, transparent 70%)",
        opacity: flicker,
      }}
    />
  );
};

// Faint shimmer band over the river (around x 600-880, y ~1150-1300).
const RiverShimmer: React.FC = () => {
  const frame = useCurrentFrame();
  const opacity = 0.05 + 0.05 * (0.5 + 0.5 * Math.sin(frame * 0.06));
  return (
    <div
      style={{
        position: "absolute",
        left: 560,
        top: 1180,
        width: 340,
        height: 90,
        background:
          "linear-gradient(180deg, transparent, rgba(190,215,255,0.5), transparent)",
        transform: "rotate(-24deg)",
        borderRadius: 45,
        opacity,
      }}
    />
  );
};

// One shooting star crossing the sky, frames 120-180.
const ShootingStar: React.FC = () => {
  const frame = useCurrentFrame();
  if (frame < 120 || frame > 180) return null;
  const p = (frame - 120) / 60;
  const x = 180 + p * 520;
  const y = 120 + p * 300;
  const opacity = Math.sin(p * Math.PI) * 0.9;
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        width: 130,
        height: 2,
        background:
          "linear-gradient(90deg, transparent, rgba(255,255,255,0.95))",
        transform: "rotate(30deg)",
        borderRadius: 2,
        opacity,
        boxShadow: "0 0 8px 1px rgba(255,255,255,0.6)",
      }}
    />
  );
};

export const PeacefulNight: React.FC = () => {
  const frame = useCurrentFrame();
  const scale = interpolate(frame, [0, DURATION], [1.0, 1.03]);
  const fadeIn = interpolate(frame, [0, 15], [0, 1]);
  const fadeOut = interpolate(frame, [DURATION - 15, DURATION], [1, 0]);
  return (
    <AbsoluteFill style={{ backgroundColor: "#050a18" }}>
      <AbsoluteFill
        style={{ opacity: fadeIn * fadeOut, transform: `scale(${scale})` }}
      >
        <Img
          src={staticFile("night.webp")}
          style={{ width: "100%", height: "100%", objectFit: "cover" }}
        />
      </AbsoluteFill>
      <AbsoluteFill style={{ opacity: fadeIn * fadeOut }}>
        <MoonGlow />
        <Clouds />
        <Stars />
        <ShootingStar />
        <RiverShimmer />
        <LanternGlow />
      </AbsoluteFill>
    </AbsoluteFill>
  );
};
