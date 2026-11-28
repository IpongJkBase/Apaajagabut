import {
  AbsoluteFill,
  Composition,
  Img,
  Sequence,
  interpolate,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";

const LIME = "#D7FF00";
const BLACK = "#0A0A0A";
const WHITE = "#FFFFFF";
const MUTED = "#9A9A9A";

const FONT = "Arial, Helvetica, sans-serif";

const center: React.CSSProperties = {
  display: "flex",
  flexDirection: "column",
  alignItems: "center",
  justifyContent: "center",
  textAlign: "center",
};

const Scene1: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const scale = spring({ frame, fps, config: { damping: 200 } });
  const tagOpacity = interpolate(frame, [28, 45], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const tagY = interpolate(frame, [28, 45], [40, 0], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ backgroundColor: BLACK, ...center }}>
      <div style={{ scale, width: 780, height: 780 }}>
        <Img
          src={staticFile("logo.webp")}
          style={{ width: "100%", height: "100%", objectFit: "contain" }}
        />
      </div>
      <div
        style={{
          opacity: tagOpacity,
          translate: `0px ${tagY}px`,
          marginTop: 30,
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 64,
          lineHeight: 1.15,
          color: WHITE,
          padding: "0 90px",
        }}
      >
        JANGAN CUMA NONTON,
        <br />
        <span style={{ color: LIME }}>IKUT MAIN &amp; BUAT BARENG!</span>
      </div>
    </AbsoluteFill>
  );
};

const Coin: React.FC<{ left: number; delay: number; size: number }> = ({
  left,
  delay,
  size,
}) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const span = 7 * fps;
  const local = (frame + delay) % span;
  const y = interpolate(local, [0, span], [-160, 1250], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  const wobble = Math.sin((frame + delay) * 0.06) * 24;
  return (
    <div
      style={{
        position: "absolute",
        left: left + wobble,
        top: y,
        width: size,
        height: size,
        borderRadius: "50%",
        backgroundColor: LIME,
        display: "flex",
        alignItems: "center",
        justifyContent: "center",
        fontFamily: FONT,
        fontWeight: 900,
        fontSize: size * 0.34,
        color: BLACK,
        boxShadow: `0 0 ${size * 0.35}px rgba(215,255,0,0.55)`,
      }}
    >
      $GF
    </div>
  );
};

const Scene2: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const titleScale = spring({ frame, fps, config: { damping: 200 } });
  const subOpacity = interpolate(frame, [20, 38], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ backgroundColor: BLACK, overflow: "hidden" }}>
      <Coin left={90} delay={0} size={120} />
      <Coin left={420} delay={70} size={95} />
      <Coin left={700} delay={140} size={115} />
      <Coin left={880} delay={40} size={85} />
      <Coin left={250} delay={110} size={80} />
      <div
        style={{
          position: "absolute",
          inset: 0,
          ...center,
          pointerEvents: "none",
        }}
      >
        <div
          style={{
            backgroundColor: "rgba(10,10,10,0.78)",
            border: "2px solid rgba(215,255,0,0.35)",
            borderRadius: 36,
            padding: "44px 56px",
            ...center,
          }}
        >
        <div
          style={{
            scale: titleScale,
            fontFamily: FONT,
            fontWeight: 900,
            fontSize: 116,
            lineHeight: 1.02,
            color: WHITE,
          }}
        >
          MAIN
          <br />
          <span style={{ color: LIME }}>TRENCH RUN</span>
        </div>
        <div
          style={{
            opacity: subOpacity,
            marginTop: 40,
            fontFamily: FONT,
            fontWeight: 700,
            fontSize: 44,
            color: WHITE,
            lineHeight: 1.3,
          }}
        >
          Tangkap koin $GF
          <br />
          Hindari RUG · Kejar combo!
        </div>
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Scene3: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const cardScale = spring({ frame: frame - 15, fps, config: { damping: 200 } });
  const titleOpacity = interpolate(frame, [0, 18], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ backgroundColor: BLACK, ...center }}>
      <div
        style={{
          opacity: titleOpacity,
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 110,
          color: WHITE,
          lineHeight: 1.05,
        }}
      >
        LEADERBOARD
        <br />
        <span style={{ color: LIME }}>LIVE</span>
      </div>
      <div
        style={{
          scale: cardScale,
          marginTop: 60,
          width: 820,
          backgroundColor: "#141414",
          border: `3px solid ${LIME}`,
          borderRadius: 28,
          padding: "36px 44px",
        }}
      >
        <div
          style={{
            display: "flex",
            gap: 16,
            justifyContent: "center",
            marginBottom: 28,
          }}
        >
          {["24 Jam", "7 Hari", "30 Hari"].map((t, i) => (
            <div
              key={t}
              style={{
                fontFamily: FONT,
                fontWeight: 900,
                fontSize: 34,
                padding: "12px 26px",
                borderRadius: 999,
                backgroundColor: i === 0 ? LIME : "transparent",
                color: i === 0 ? BLACK : WHITE,
                border: `2px solid ${i === 0 ? LIME : "#444"}`,
              }}
            >
              {t}
            </div>
          ))}
        </div>
        <div
          style={{
            display: "flex",
            justifyContent: "space-between",
            alignItems: "center",
            fontFamily: FONT,
            fontWeight: 900,
            fontSize: 52,
            color: LIME,
          }}
        >
          <span>1 · Tamu</span>
          <span>140</span>
        </div>
        <div
          style={{
            marginTop: 18,
            fontFamily: FONT,
            fontWeight: 700,
            fontSize: 34,
            color: MUTED,
          }}
        >
          Skor tertinggi hari ini — bisa kamu kalahkan?
        </div>
      </div>
    </AbsoluteFill>
  );
};

const Scene4: React.FC = () => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const scale = spring({ frame, fps, config: { damping: 200 } });
  const ctaOpacity = interpolate(frame, [25, 42], [0, 1], {
    extrapolateLeft: "clamp",
    extrapolateRight: "clamp",
  });
  return (
    <AbsoluteFill style={{ backgroundColor: BLACK, ...center }}>
      <div style={{ scale, width: 420, height: 420 }}>
        <Img
          src={staticFile("logo.webp")}
          style={{ width: "100%", height: "100%", objectFit: "contain" }}
        />
      </div>
      <div
        style={{
          opacity: ctaOpacity,
          fontFamily: FONT,
          fontWeight: 900,
          fontSize: 96,
          color: LIME,
          marginTop: 20,
        }}
      >
        MAIN SEKARANG
      </div>
      <div
        style={{
          opacity: ctaOpacity,
          fontFamily: FONT,
          fontWeight: 800,
          fontSize: 52,
          color: WHITE,
          marginTop: 30,
        }}
      >
        gvibeforge.pages.dev
      </div>
      <div
        style={{
          opacity: ctaOpacity,
          fontFamily: FONT,
          fontWeight: 700,
          fontSize: 44,
          color: MUTED,
          marginTop: 18,
        }}
      >
        X · @gvibeforge
      </div>
    </AbsoluteFill>
  );
};

export const GvibeClip: React.FC = () => {
  return (
    <AbsoluteFill style={{ backgroundColor: BLACK }}>
      <Sequence from={0} durationInFrames={105} name="Intro logo">
        <Scene1 />
      </Sequence>
      <Sequence from={105} durationInFrames={120} name="Trench Run">
        <Scene2 />
      </Sequence>
      <Sequence from={225} durationInFrames={105} name="Leaderboard">
        <Scene3 />
      </Sequence>
      <Sequence from={330} durationInFrames={120} name="End card">
        <Scene4 />
      </Sequence>
    </AbsoluteFill>
  );
};

export const MyComposition = () => {
  return (
    <Composition
      id="GvibeClip"
      component={GvibeClip}
      durationInFrames={450}
      fps={30}
      width={1080}
      height={1920}
    />
  );
};

export const MyComponent: React.FC = () => {
  return null;
};
