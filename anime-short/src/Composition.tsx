import { AbsoluteFill, Img, interpolate, staticFile, useCurrentFrame } from "remotion";

const SCENES = [
  { img: "scene1.webp", caption: "Senja di pantai" },
  { img: "scene2.webp", caption: "Di bawah sakura" },
  { img: "scene3.webp", caption: "Lampu kota" },
];
const SCENE_FRAMES = 150;
const FADE = 20;

export const AnimeShort: React.FC = () => {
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
