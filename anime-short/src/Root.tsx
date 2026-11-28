import { Composition } from "remotion";
import { AnimeShort } from "./Composition";
import { AnimeMoving } from "./CompositionMoving";
import { PeacefulNight } from "./CompositionNight";

export const RemotionRoot: React.FC = () => {
  return (
    <>
      <Composition
        id="AnimeShort"
        component={AnimeShort}
        durationInFrames={450}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="AnimeMoving"
        component={AnimeMoving}
        durationInFrames={450}
        fps={30}
        width={1080}
        height={1920}
      />
      <Composition
        id="PeacefulNight"
        component={PeacefulNight}
        durationInFrames={300}
        fps={30}
        width={1080}
        height={1920}
      />
    </>
  );
};
