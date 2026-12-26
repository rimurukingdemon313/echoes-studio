import React from "react";
import { Composition, Still, staticFile } from "remotion";
import { loadFont } from "@remotion/fonts";
import { FONT, FPS, H, W } from "./kit";
import { EmuFilm, LEN, Thumb } from "./Emu";

for (const weight of ["400", "700"]) loadFont({ family: FONT, url: staticFile(`comic-neue-latin-${weight}-normal.woff2`), weight });
export const Root: React.FC = () => (<>
  <Composition id="Emu" component={EmuFilm} durationInFrames={LEN} fps={FPS} width={W} height={H} />
  {[1, 2, 3].map((n) => <Still key={n} id={`Emu-thumb-${n}`} component={Thumb} width={1280} height={720} defaultProps={{ n }} />)}
</>);
