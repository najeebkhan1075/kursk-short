import React from "react";
import { Composition } from "remotion";
import { KurskShort, KURSK_FRAMES } from "./videos/kursk/Bridge";

export const RemotionRoot: React.FC = () => (
  <>
    <Composition id="KurskShort" component={KurskShort} durationInFrames={KURSK_FRAMES} fps={30} width={1080} height={1920} />
  </>
);
