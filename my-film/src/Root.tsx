import React from "react";
import { Composition, Still, staticFile } from "remotion";
import { loadFont } from "@remotion/fonts";
import { FONT, FPS, H, W } from "./kit";
import { View } from "./paper";
import { Badge, EmuFilm, LEN, Thumb } from "./Emu";

for (const weight of ["400", "700"]) loadFont({ family: FONT, url: staticFile(`comic-neue-latin-${weight}-normal.woff2`), weight });
const EmuShort: React.FC = () => <View.Provider value={{ tall: true }}><EmuFilm /></View.Provider>;
export const Root: React.FC = () => (<>
  <Composition id="Emu" component={EmuFilm} durationInFrames={LEN} fps={FPS} width={W} height={H} />
  <Composition id="Emu-short" component={EmuShort} durationInFrames={LEN - 105} fps={FPS} width={1080} height={1920} />
  {[1, 2, 3].map((n) => <Still key={n} id={`Emu-thumb-${n}`} component={Thumb} width={1280} height={720} defaultProps={{ n }} />)}
  <Still id="Picture" component={Badge} width={1920} height={1080} defaultProps={{}} />
  <Still id="Banner" component={Badge} width={2560} height={1440} defaultProps={{ wide: true }} />
</>);
