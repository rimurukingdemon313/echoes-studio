import React from "react";
import { Composition, Still, staticFile } from "remotion";
import { loadFont } from "@remotion/fonts";
import { FONT, FPS, H, W } from "./kit";
import { Tall, lengthOf } from "./paper";
import { Badge, Banner } from "./Brand";
import { EmuFilm, LEN, Thumb } from "./Emu";
import { AIR_CUT, AIR_LEN, AirFilm, AirThumb } from "./Air";
import { CAKE_CUT, CAKE_LEN, CakeFilm, CakeThumb } from "./Cake";
import { MOON_AT, MOON_LEN, MoonFilm, MoonThumb } from "./Moon";
import { SOCKS_AT, SOCKS_LEN, SocksFilm, SocksThumb } from "./Socks";
import { GENERAL_AT, GENERAL_LEN, GeneralFilm, GeneralThumb } from "./General";
import { MINIS, Mini } from "./Minis";
import { COURT_, DINO_, PARROT_, SNAIL_ } from "./Minis3";
import { GHOST_, PENCIL_, PIZZA_, WIFI_ } from "./Minis4";
import { AURA_ } from "./Aura";
import { COIN_, REDSHIP_ } from "./Minis7";
import { ZOOM_LEN, ZoomShort } from "./Zoom";
import { SNOWMAN_, THIEF_ } from "./Minis9";
import { HORSE_, MEDUSA_, MIDAS_ } from "./Minis10";
import { SWORDS_LEN, SwordsShort } from "./Swords";
import { BROTHER_, EARTH_ } from "./Epic";
import { BUTTON_, DIG_, ELBOWS_, RESPAWN_ } from "./Blocks4";
import { CART_, KING_, MOLES_, UMBRELLA_ } from "./Minis15";
import { HEAVY_, NAP_, SHADOW_ } from "./Epic2";
import { LOOPS } from "./Loops";
import { LOOPS2 } from "./Loops2";
import { RIDDLES } from "./Riddles";
import { RIDDLES2 } from "./Riddles2";
import { QUIET } from "./Quiet";
import { BLOCKS3 } from "./Blocks3";
import { QUIET2 } from "./Quiet2";
import { PRESENCE } from "./Presence";
import { WATCH } from "./Watch";
import { LOVE2 } from "./Love2";
import { LOVE3 } from "./Love3";
import { HALF2 } from "./Half2";
import { HALF3 } from "./Half3";
import { PUSH } from "./Push";
import { FIT } from "./Fit";
import { LIQUID } from "./Liquid";
import { RESCUE } from "./Rescue";
import { CRAYON } from "./Crayon";
import { BOXES } from "./Boxes";
import { STOLEN } from "./Stolen";
import { MEET } from "./Meet";
import { STUBS } from "./Stub";
import { BREADS } from "./Bread";
import { SPARES } from "./Spare";
import { RUBOUTS } from "./Rubout";
import { SIXES } from "./Six";
import { GYMS } from "./Gym";
import { MIDNIGHTS } from "./Midnight";
import { LIFTS } from "./Lift";
import { PAIRS } from "./Socks2";
import { PENNIES } from "./Penny";
import { SCUFFS } from "./Scuff";
import { PURPLES } from "./Purple";
import { CURLS } from "./Curl";
import { SOAPS } from "./Soap";
import { TINS } from "./Tin";
import { LIGHTS } from "./Lights";
import { LEVELS } from "./Levels";
import { MIND2 } from "./Mind2";
import { MIND } from "./Mind";
import { BEATS } from "./Beat";
import { DOOR_, LAG_, ROUND_ } from "./Blocks2";
import { FOLD2_LEN, Fold2Short } from "./Fold2";
import { FOLD_LEN, FoldShort } from "./Fold";
import { FLOCK_LEN, FlockShort } from "./Flock";
import { BOSS_, NPC_, TOWER_ } from "./Minis14";
import { DANCE_LEN, DUEL_LEN, DanceShort, DuelShort, LAVA_LEN, LavaShort, RUN_LEN, RunShort } from "./Action";
import { ICARUS_, NOBODY_, PLANE_ } from "./Minis13";
import { ECLIPSE_, EGG_, MAGNET_ } from "./Minis12";
import { ROBOTVAC_, TOAST_, VOLCANO_ } from "./Minis11";
import { BATTERY_ } from "./Minis8";
import { FALL_LEN, FallShort } from "./Fall";
import { CHIP_ } from "./Minis6";
import { MARS_, RABBITS_, SPY_ } from "./Minis5";
import { MINIS2, Mini2 } from "./Minis2";
import { PIG_LEN, PigFilm, PigThumb } from "./Pig";
import { SOUP_CUT, SOUP_LEN, SoupFilm, SoupThumb } from "./Soup";

for (const weight of ["400", "700"]) loadFont({ family: FONT, url: staticFile(`comic-neue-latin-${weight}-normal.woff2`), weight });
const EmuShort: React.FC = () => <Tall><EmuFilm /></Tall>;
/** The same film as two shorts: frames 0 to 1155, and 1500 to 2580. */
const AirShort1: React.FC = () => <Tall start={AIR_CUT[0] + 9}><AirFilm /></Tall>;
const AirShort2: React.FC = () => <Tall start={AIR_CUT[2]}><AirFilm /></Tall>;
const CakeShort1: React.FC = () => <Tall start={CAKE_CUT[0] + 6}><CakeFilm /></Tall>;
const CakeShort2: React.FC = () => <Tall start={CAKE_CUT[1]}><CakeFilm /></Tall>;
const MoonShort1: React.FC = () => <Tall><MoonFilm /></Tall>;
const MoonShort2: React.FC = () => <Tall start={MOON_AT[9]}><MoonFilm /></Tall>;
const SocksShort1: React.FC = () => <Tall start={SOCKS_AT[2]}><SocksFilm /></Tall>;
const SocksShort2: React.FC = () => <Tall start={SOCKS_AT[6]}><SocksFilm /></Tall>;
const GeneralShort1: React.FC = () => <Tall start={GENERAL_AT[2]}><GeneralFilm /></Tall>;
const GeneralShort2: React.FC = () => <Tall start={GENERAL_AT[9]}><GeneralFilm /></Tall>;
const Fridge: React.FC = () => <Tall><Mini name="fridge" /></Tall>, Alarm: React.FC = () => <Tall><Mini name="alarm" /></Tall>, Blocks: React.FC = () => <Tall><Mini name="blocks" /></Tall>, Pigeons: React.FC = () => <Tall><Mini name="pigeons" /></Tall>;
const Chair: React.FC = () => <Tall><Mini2 name="chair" /></Tall>, Oops: React.FC = () => <Tall><Mini2 name="oops" /></Tall>, PlusOne: React.FC = () => <Tall><Mini2 name="plusone" /></Tall>;
const PigShort1: React.FC = () => <Tall><PigFilm /></Tall>;
const PigShort2: React.FC = () => <Tall start={1500}><PigFilm /></Tall>;
const SoupShort1: React.FC = () => <Tall start={SOUP_CUT[0]}><SoupFilm /></Tall>;
const SoupShort2: React.FC = () => <Tall start={SOUP_CUT[1]}><SoupFilm /></Tall>;
export const Root: React.FC = () => (<>
  <Composition id="Emu" component={EmuFilm} durationInFrames={LEN} fps={FPS} width={W} height={H} />
  <Composition id="Emu-short" component={EmuShort} durationInFrames={LEN - 105} fps={FPS} width={1080} height={1920} />
  {[1, 2, 3].map((n) => <Still key={n} id={`Emu-thumb-${n}`} component={Thumb} width={1280} height={720} defaultProps={{ n }} />)}
  <Composition id="Air" component={AirFilm} durationInFrames={AIR_LEN} fps={FPS} width={W} height={H} />
  <Composition id="Air-short-1" component={AirShort1} durationInFrames={AIR_CUT[1] - AIR_CUT[0] - 9} fps={FPS} width={1080} height={1920} />
  <Composition id="Air-short-2" component={AirShort2} durationInFrames={AIR_LEN - AIR_CUT[2]} fps={FPS} width={1080} height={1920} />
  <Still id="Air-thumb" component={AirThumb} width={1280} height={720} />
  <Composition id="Cake" component={CakeFilm} durationInFrames={CAKE_LEN} fps={FPS} width={W} height={H} />
  <Composition id="Cake-short-1" component={CakeShort1} durationInFrames={CAKE_CUT[1] - CAKE_CUT[0] - 6} fps={FPS} width={1080} height={1920} />
  <Composition id="Cake-short-2" component={CakeShort2} durationInFrames={CAKE_CUT[2] - CAKE_CUT[1] + 165} fps={FPS} width={1080} height={1920} />
  <Still id="Cake-thumb" component={CakeThumb} width={1280} height={720} />
  <Composition id="Moon" component={MoonFilm} durationInFrames={MOON_LEN} fps={FPS} width={W} height={H} />
  <Composition id="Moon-short-1" component={MoonShort1} durationInFrames={MOON_AT[7]} fps={FPS} width={1080} height={1920} />
  <Composition id="Moon-short-2" component={MoonShort2} durationInFrames={MOON_LEN - MOON_AT[9]} fps={FPS} width={1080} height={1920} />
  <Still id="Moon-thumb" component={MoonThumb} width={1280} height={720} />
  <Composition id="Socks" component={SocksFilm} durationInFrames={SOCKS_LEN} fps={FPS} width={W} height={H} />
  <Composition id="Socks-short-1" component={SocksShort1} durationInFrames={SOCKS_AT[6] - SOCKS_AT[2]} fps={FPS} width={1080} height={1920} />
  <Composition id="Socks-short-2" component={SocksShort2} durationInFrames={SOCKS_LEN - SOCKS_AT[6]} fps={FPS} width={1080} height={1920} />
  <Still id="Socks-thumb" component={SocksThumb} width={1280} height={720} />
  <Composition id="General" component={GeneralFilm} durationInFrames={GENERAL_LEN} fps={FPS} width={W} height={H} />
  <Composition id="General-short-1" component={GeneralShort1} durationInFrames={GENERAL_AT[6] - GENERAL_AT[2]} fps={FPS} width={1080} height={1920} />
  <Composition id="General-short-2" component={GeneralShort2} durationInFrames={GENERAL_LEN - GENERAL_AT[9]} fps={FPS} width={1080} height={1920} />
  <Still id="General-thumb" component={GeneralThumb} width={1280} height={720} />
  <Composition id="Fridge-short" component={Fridge} durationInFrames={lengthOf(MINIS.fridge.shots)} fps={FPS} width={1080} height={1920} />
  <Composition id="Alarm-short" component={Alarm} durationInFrames={lengthOf(MINIS.alarm.shots)} fps={FPS} width={1080} height={1920} />
  <Composition id="Blocks-short" component={Blocks} durationInFrames={lengthOf(MINIS.blocks.shots)} fps={FPS} width={1080} height={1920} />
  <Composition id="Pigeons-short" component={Pigeons} durationInFrames={lengthOf(MINIS.pigeons.shots)} fps={FPS} width={1080} height={1920} />
  {[["Respawn-short", RESPAWN_], ["Dig-short", DIG_], ["Elbows-short", ELBOWS_], ["Button-short", BUTTON_], ["King-short", KING_], ["Moles-short", MOLES_], ["Cart-short", CART_], ["Umbrella-short", UMBRELLA_], ["Shadow-short", SHADOW_], ["Heavy-short", HEAVY_], ["Nap-short", NAP_], ["Round-short", ROUND_], ["Lag-short", LAG_], ["Door-short", DOOR_], ["Brother-short", BROTHER_], ["Earth-short", EARTH_], ["Dino-short", DINO_], ["Tower-short", TOWER_], ["Npc-short", NPC_], ["Boss-short", BOSS_], ["Catcourt-short", COURT_], ["Parrot-short", PARROT_], ["Snail-short", SNAIL_], ["Pencil-short", PENCIL_], ["Ghost-short", GHOST_], ["Wifi-short", WIFI_], ["Pizza-short", PIZZA_], ["Mars-short", MARS_], ["Catspy-short", SPY_], ["Rabbits-short", RABBITS_], ["Chip-short", CHIP_], ["Aura-short", AURA_], ["Coin-short", COIN_], ["Redship-short", REDSHIP_], ["Battery-short", BATTERY_], ["Snowman-short", SNOWMAN_], ["Thief-short", THIEF_], ["Horse-short", HORSE_], ["Midas-short", MIDAS_], ["Medusa-short", MEDUSA_], ["Toast-short", TOAST_], ["Robotvac-short", ROBOTVAC_], ["Volcano-short", VOLCANO_], ["Egg-short", EGG_], ["Eclipse-short", ECLIPSE_], ["Magnet-short", MAGNET_], ["Icarus-short", ICARUS_], ["Nobody-short", NOBODY_], ["Plane-short", PLANE_]].map(([id, m]) => { const q = m as typeof DINO_; return <Composition key={q.name} id={id as string} component={() => <Tall>{q.el}</Tall>} durationInFrames={q.frames} fps={FPS} width={1080} height={1920} />; })}
  <Composition id="Zoom-short" component={() => <Tall><ZoomShort /></Tall>} durationInFrames={ZOOM_LEN} fps={FPS} width={1080} height={1920} />
  {[...LOOPS, ...LOOPS2, ...RIDDLES, ...QUIET, ...BLOCKS3, ...QUIET2, ...BEATS, ...MIND, ...RIDDLES2, ...MIND2, ...LEVELS, ...PRESENCE, ...WATCH, ...LOVE2, ...LOVE3, ...HALF2, ...HALF3, ...PUSH, ...FIT, ...LIQUID, ...RESCUE, ...CRAYON, ...BOXES, ...STOLEN, ...MEET, ...STUBS, ...BREADS, ...SPARES, ...RUBOUTS, ...SIXES, ...GYMS, ...MIDNIGHTS, ...LIFTS, ...PAIRS, ...PENNIES, ...SCUFFS, ...PURPLES, ...CURLS, ...SOAPS, ...TINS, ...LIGHTS].map(([id, C, len]) => <Composition key={id} id={id} component={() => <Tall><C /></Tall>} durationInFrames={len} fps={FPS} width={1080} height={1920} />)}
  <Composition id="Fold-short" component={() => <Tall><FoldShort /></Tall>} durationInFrames={FOLD_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Fold2-short" component={() => <Tall><Fold2Short /></Tall>} durationInFrames={FOLD2_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Flock-short" component={() => <Tall><FlockShort /></Tall>} durationInFrames={FLOCK_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Swords-short" component={() => <Tall><SwordsShort /></Tall>} durationInFrames={SWORDS_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Run-short" component={() => <Tall><RunShort /></Tall>} durationInFrames={RUN_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Duel-short" component={() => <Tall><DuelShort /></Tall>} durationInFrames={DUEL_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Lava-short" component={() => <Tall><LavaShort /></Tall>} durationInFrames={LAVA_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Dance-short" component={() => <Tall><DanceShort /></Tall>} durationInFrames={DANCE_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Fall-short" component={() => <Tall><FallShort /></Tall>} durationInFrames={FALL_LEN} fps={FPS} width={1080} height={1920} />
  <Composition id="Chair-short" component={Chair} durationInFrames={lengthOf(MINIS2.chair.shots)} fps={FPS} width={1080} height={1920} />
  <Composition id="Oops-short" component={Oops} durationInFrames={lengthOf(MINIS2.oops.shots)} fps={FPS} width={1080} height={1920} />
  <Composition id="PlusOne-short" component={PlusOne} durationInFrames={lengthOf(MINIS2.plusone.shots)} fps={FPS} width={1080} height={1920} />
  <Composition id="Pig" component={PigFilm} durationInFrames={PIG_LEN} fps={FPS} width={W} height={H} />
  <Composition id="Pig-short-1" component={PigShort1} durationInFrames={1155} fps={FPS} width={1080} height={1920} />
  <Composition id="Pig-short-2" component={PigShort2} durationInFrames={1080} fps={FPS} width={1080} height={1920} />
  <Still id="Pig-thumb" component={PigThumb} width={1280} height={720} />
  <Composition id="Soup" component={SoupFilm} durationInFrames={SOUP_LEN} fps={FPS} width={W} height={H} />
  <Composition id="Soup-short-1" component={SoupShort1} durationInFrames={SOUP_CUT[1] - SOUP_CUT[0]} fps={FPS} width={1080} height={1920} />
  <Composition id="Soup-short-2" component={SoupShort2} durationInFrames={SOUP_LEN - SOUP_CUT[1]} fps={FPS} width={1080} height={1920} />
  <Still id="Soup-thumb" component={SoupThumb} width={1280} height={720} />
  <Still id="Picture" component={Badge} width={1920} height={1080} />
  <Still id="Banner" component={Banner} width={2560} height={1440} />
</>);
