import React from "react";
import { Composition, Still, staticFile } from "remotion";
import { loadFont } from "@remotion/fonts";
import { FONT, FPS, H, W } from "./kit";
import { Tall } from "./paper";
import { Badge, EmuFilm, LEN, Thumb } from "./Emu";
import { PIG_LEN, PigFilm, PigThumb } from "./Pig";
import { SOUP_CUT, SOUP_LEN, SoupFilm, SoupThumb } from "./Soup";

for (const weight of ["400", "700"]) loadFont({ family: FONT, url: staticFile(`comic-neue-latin-${weight}-normal.woff2`), weight });
const EmuShort: React.FC = () => <Tall><EmuFilm /></Tall>;
/** The same film as two shorts: frames 0 to 1155, and 1500 to 2580. */
const PigShort1: React.FC = () => <Tall><PigFilm /></Tall>;
const PigShort2: React.FC = () => <Tall start={1500}><PigFilm /></Tall>;
const SoupShort1: React.FC = () => <Tall start={SOUP_CUT[0]}><SoupFilm /></Tall>;
const SoupShort2: React.FC = () => <Tall start={SOUP_CUT[1]}><SoupFilm /></Tall>;
export const Root: React.FC = () => (<>
  <Composition id="Emu" component={EmuFilm} durationInFrames={LEN} fps={FPS} width={W} height={H} />
  <Composition id="Emu-short" component={EmuShort} durationInFrames={LEN - 105} fps={FPS} width={1080} height={1920} />
  {[1, 2, 3].map((n) => <Still key={n} id={`Emu-thumb-${n}`} component={Thumb} width={1280} height={720} defaultProps={{ n }} />)}
  <Composition id="Pig" component={PigFilm} durationInFrames={PIG_LEN} fps={FPS} width={W} height={H} />
  <Composition id="Pig-short-1" component={PigShort1} durationInFrames={1155} fps={FPS} width={1080} height={1920} />
  <Composition id="Pig-short-2" component={PigShort2} durationInFrames={1080} fps={FPS} width={1080} height={1920} />
  <Still id="Pig-thumb" component={PigThumb} width={1280} height={720} />
  <Composition id="Soup" component={SoupFilm} durationInFrames={SOUP_LEN} fps={FPS} width={W} height={H} />
  <Composition id="Soup-short-1" component={SoupShort1} durationInFrames={SOUP_CUT[1] - SOUP_CUT[0]} fps={FPS} width={1080} height={1920} />
  <Composition id="Soup-short-2" component={SoupShort2} durationInFrames={SOUP_LEN - SOUP_CUT[1]} fps={FPS} width={1080} height={1920} />
  <Still id="Soup-thumb" component={SoupThumb} width={1280} height={720} />
  <Still id="Picture" component={Badge} width={1920} height={1080} defaultProps={{}} />
  <Still id="Banner" component={Badge} width={2560} height={1440} defaultProps={{ wide: true }} />
</>);
