// HEEL: nobody wants the end piece of a loaf. There are two of them, back to back, and they have never met. No words.
import React from "react";
import { clamp, k, mix, pop, hit, wave } from "./kit";
import { Cut } from "./paper";
import { Tag } from "./props";
import { Mug } from "./Minis6";
import { Heart, Legs } from "./Quiet";
import { Burst, Joy } from "./Love2";
import { Sky, ease, one } from "./Loops";
import { Spark, Tear, span } from "./Half2";
import { Pow } from "./Blocks2";
import { Hand } from "./Hand";

export const HEEL_LEN = 452;
type Face = { look?: [number, number]; mouth?: number; open?: number; brow?: number; blink?: number; fear?: number }; type XY = [number, number];
const BY = 890, S = 83, W = 150;
/** [which slice, when it is gone, from which side the hand asks] */
const TAKE: [number, number, number][] = [[0, 34, -1], [4, 62, 1], [1, 86, -1], [3, 104, 1], [2, 118, -1]];
const SAD = 128, BUMP = 166, SEE = 184, GRAB = 252, IN = 276, POP = 332, LAND = 402, THUD = 440;
const toast = (w: number, h: number) => `M${-w / 2} 0V${-h * 0.58}C${-w * 0.66} ${-h * 0.72} ${-w * 0.56} ${-h} ${-w * 0.2} ${-h}H${w * 0.2}C${w * 0.56} ${-h} ${w * 0.66} ${-h * 0.72} ${w / 2} ${-h * 0.58}V0Q0 9 ${-w / 2} 0Z`;
const End: React.FC<{ f: number; x: number; y: number; rot?: number; sx?: number; sy?: number; face: Face; arms?: XY[]; dir: number; go?: number; toasted?: number; legs?: boolean; children?: React.ReactNode }> = ({ f, x, y, rot = 0, sx = 1, sy = 1, face, arms = [], dir, go = 0, toasted = 0, legs = true, children }) => { const c = mix("#C8803C", "#A85A20", toasted * 0.6); return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${sx} ${sy})`}>
  {legs && <Legs f={f} go={go} c="#5A3018" y={0} gap={62} />}{arms.map(([a, b], i) => <Cut key={i}><path d={`M${Math.sign(a) * 62} -92Q${(Math.sign(a) * 62 + a) / 2} ${(b - 92) / 2 + 26} ${a} ${b}`} stroke="#8A4E20" strokeWidth={20} fill="none" strokeLinecap="round" /></Cut>)}
  <Cut><path d={toast(W, 244)} fill={c} stroke={mix("#EDB46A", "#D08A40", toasted)} strokeWidth={8} strokeLinejoin="round" /><path d={`M${dir * 30} -226L${dir * 58} -196M${-dir * 46} -222L${-dir * 14} -232M${dir * 52} -34L${dir * 30} -18M${-dir * 54} -44L${-dir * 40} -20`} stroke="#EBB66E" strokeWidth={9} strokeLinecap="round" /></Cut>
  <Mug f={f} y={-134} s={0.56} lid={c} {...face} />{toasted > 0 && <Heart x={dir * -44} y={-34} s={0.42 * toasted} c="#7A3A10" />}{children}</g>; };
const Slice: React.FC<{ f: number; x: number; y: number; i: number; rot?: number; face: Face; sq?: number }> = ({ f, x, y, i, rot = 0, face, sq = 1 }) => <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${2 - sq} ${sq})`}><Cut><path d={toast(94, 230)} fill="#FFEBC6" stroke="#D8944C" strokeWidth={12} strokeLinejoin="round" />{[[-18, -190], [22, -60], [-24, -36], [12, -206]].map(([a, b]) => <circle key={a} cx={a} cy={b} r={6} fill="#F0D09A" />)}</Cut><Mug f={f + i * 19} y={-124} s={0.36} lid="#F2D09A" {...face} /></g>;

const Heel: React.FC<{ f: number }> = ({ f }) => {
  const gone = (i: number) => TAKE.find(([j]) => j === i)![1], left = [0, 1, 2, 3, 4].map((i) => (f >= THUD ? 1 : 1 - ease(span(f, gone(i) + 4, gone(i) + 14)))), total = left.reduce((a, b) => a + b, 0) * S;
  const shake = (hit(f, THUD, 12) + hit(f, 0, 6) * 0.3) * wave(f, 3) * 16, squash = hit(f, THUD, 9) * 0.16;
  // where the two ends stand
  const extra = f >= THUD ? 0 : k(f, [118, SAD, 146, 153, 159, BUMP], [0, 66, 66, 42, 20, 0]), scoot = f >= 146 && f < BUMP ? Math.abs(Math.sin((f - 146) / 2.1)) * 9 : 0;
  const turn = ((f - 196) / 44) * Math.PI * 2, dance = f >= 196 && f < 240, wide = 74 + 8 * (f >= SEE && f < GRAB ? 1 : 0);
  let lx = 960 - total / 2 - W / 2 - 2 - extra, rx = 960 + total / 2 + W / 2 + 2 + extra, ly = BY - scoot, ry = BY - scoot, lr = 0, rr = 0;
  if (f >= SEE && f < IN) { lx = 960 - wide * (dance ? Math.cos(turn) : 1); rx = 960 + wide * (dance ? Math.cos(turn) : 1); if (dance) { ly = BY - Math.abs(Math.sin(f / 3.5)) * 34; ry = ly; lr = wave(f, 22) * 6; rr = lr; } }
  const lift = ease(span(f, GRAB, 264)), drop = ease(span(f, 266, IN)); if (f >= GRAB && f < POP) { const y = BY - lift * 560 + drop * 420; ly = ry = y + (f >= IN + 6 ? 20 : 0); lx = 960 - 78; rx = 960 + 78; }
  const fly = f >= POP && f < LAND; if (fly) { const h = k(f, [POP, POP + 16, LAND - 18, LAND], [0, 1, 1.03, 0]); ly = ry = BY - 140 * (1 - span(f, POP, POP + 14)) - h * 420; lx = 960 - 78; rx = 960 + 78; lr = rr = wave(f - POP, 40) * 9 * Math.min(1, h); }
  if (f >= LAND) { const p = ease(span(f, THUD - 2, THUD + 4)), half = (5 * S) / 2 + W / 2 + 2; lx = 960 - 78 - (half - 78) * p; rx = 960 + 78 + (half - 78) * p; ly = ry = BY; lr = -Math.sin(p * Math.PI) * 12; rr = -lr; }
  // the hand asks an end, pushes it aside and takes the slice behind it
  const near = TAKE.find(([, t]) => f >= t - (t === 34 ? 24 : 20) && f < t + 12); let hand: XY | null = null, held = -1, lean = 0, side = 0;
  if (near) { const [i, t, d] = near, end = d < 0 ? lx : rx, slot = 960 - total / 2 + S * (left.slice(0, i).reduce((a, b) => a + b, 0) + 0.5), quick = t > 80 ? 0.72 : 1, a = t - 18 * quick, b = t - 8 * quick; side = d; lean = ease(span(f, b, b + 3)) * (1 - ease(span(f, t, t + 8)));
    hand = f < t ? [k(f, [a, b, t - 2], [end, end, slot]), k(f, [a - 5, a, b, t - 4, t], [-260, 600, 600, 640, 664])] : [slot, k(f, [t, t + 11], [664, -500])]; if (f >= t) held = i; }
  if (side < 0) { lr = -lean * 15; lx -= lean * 14; } if (side > 0) { rr = lean * 15; rx += lean * 14; }
  if (f >= 240 && f < IN) hand = [960, f < GRAB ? k(f, [240, GRAB], [-300, BY - 236]) : f < 266 ? ly - 236 : k(f, [266, IN], [ly - 236, -500])];
  const asked = (d: number) => near && near[2] === d ? (f < near[1] - 7 ? 1 : f < near[1] + 14 ? 2 : 0) : 0, last = TAKE.filter(([, t, d]) => f >= t + 12).length;
  const mood = (d: number): Face => {
    if (f < 6 || f >= THUD) return { look: [d * -0.9, 0], mouth: -0.8, open: 0.8, brow: -1.2, blink: 0, fear: 0.7 };
    if (f < 122) { const a = asked(d); return a === 1 ? { look: [0, -0.9], mouth: 1, open: 0.8, blink: 0 } : a === 2 ? { look: [-d * 0.9, f > near![1] ? -0.6 : 0], mouth: -0.7, brow: -1.1, blink: 0, open: 0.2 } : f < 14 ? { look: [0, -0.9], mouth: 0.9, open: 0.4, blink: 0 } : last > 1 ? { look: [d * 0.5, 0.5], mouth: -0.6, brow: -0.9, blink: 0.25 } : { look: [near ? -d * 0.9 : 0, -0.6], mouth: 0.1, brow: -0.4 }; }
    if (f < BUMP) return { look: [d * 0.6, 0.9], mouth: -0.9, brow: -1.2, blink: 0.4 };
    if (f < BUMP + 8) return { look: [d * 0.3, -0.2], mouth: -0.1, open: 0.7, brow: -0.7, blink: 0, fear: 0.3 };
    if (f < SEE) return { look: [-d * clamp((f - BUMP - 8) / 6), 0], mouth: 0, open: 0.5, brow: -0.8, blink: 0 };
    if (f < 240) return { look: [-d * (dance && Math.cos(turn) < 0 ? -0.8 : 0.8), 0], mouth: 1, open: f < 192 ? 0.8 : 0.4, blink: f > 206 && f < 228 ? 1 : 0 };
    if (f < IN) return { look: [f < GRAB ? 0 : -d * 0.8, f < GRAB ? -0.9 : 0.6], mouth: -0.7, open: 0.8, brow: -1.2, blink: 0, fear: 0.8 };
    if (f < 288) return { look: [-d * 0.6, 0.6], mouth: 0, open: 0.4, brow: -0.7, blink: 0 };
    if (f < POP - 6) return { look: [-d * 0.7, 0], mouth: 1, blink: f % 34 < 20 ? 1 : 0.2 };
    if (f < LAND) return { look: [-d * 0.9, f < POP + 8 ? -0.9 : 0], mouth: 1, open: 0.8, blink: f > POP + 28 && f < POP + 48 ? 1 : 0 };
    return f < 426 ? { look: [-d * 0.9, 0], mouth: 1, open: 0.2, blink: f > 408 && f < 422 ? 1 : 0 } : { look: [0, -1], mouth: -0.3, open: 0.5, brow: -1, blink: 0, fear: 0.4 }; };
  const arms = (d: number): XY[] => { const a = f < 122 ? asked(d) : 0; return a === 1 ? [[d * 104, -262 + wave(f, 7) * 22], [-d * 60, -270 - wave(f, 7) * 22]].slice(0, f < 40 ? 2 : 1) as XY[] : a === 2 ? [[d * 112, -150 + wave(f, 5) * 30]] : f >= BUMP && f < BUMP + 8 ? [[d * 112, -200]] : f >= SEE && f < 196 ? [[d * 108, -230]] : dance ? [[d * Math.sign(Math.cos(turn)) * -40, -110], [d * 110, -190 + wave(f, 14) * 20]] : f >= 240 && f < GRAB ? [[-d * 70, -120]] : fly ? [[d * 128, -226 + wave(f, 10) * 26], [-d * 74, -100]] : f >= LAND && f < THUD ? [[-d * 72, -110]] : []; };
  const warm = ease(span(f, SEE, SEE + 8)) * (1 - ease(span(f, 240, 250))) + ease(span(f, POP, POP + 6)) * (1 - ease(span(f, 424, 434))), bar = f < THUD - 14 ? 0 : 1;
  const wall = mix("#38B4EA", "#FF9AB4", warm), box = f < THUD && f >= THUD - 9 ? k(f, [THUD - 9, THUD], [-520, BY]) : BY, toastee = clamp((f - IN) / 40) * (f >= THUD ? 0 : 1), dark = ease(span(f, 424, THUD - 2)) * (f < THUD ? 1 : 0) + ease(span(f, 240, 250)) * (1 - ease(span(f, 258, 268)));
  const sad = f >= SAD && f < BUMP, inside = f >= IN - 6 && f < POP, oven = f >= 246 && f < 362 ? 1200 * (1 - ease(span(f, 246, 262))) + 1200 * ease(span(f, 348, 361)) : 2000, rumble = f > 316 && f < POP ? wave(f, 3) * 7 : 0;
  const pair = <g>{(dance && Math.sin(turn) > 0 ? [1, -1] : [-1, 1]).map((d) => <End key={d} f={f + (d > 0 ? 23 : 0)} dir={-d} x={(d < 0 ? lx : rx) + (inside ? rumble : 0)} y={d < 0 ? ly : ry} rot={d < 0 ? lr : rr} sx={1 + squash} sy={1 - squash} face={mood(d)} arms={arms(d)} go={f >= 146 && f < BUMP ? 0.5 : f >= GRAB && f < IN ? 1 : fly ? 0.7 : 0} toasted={toastee} legs={!inside}>
    {sad && <Tear x={d * 34} y={-96} f={f + (d > 0 ? 11 : 0)} />}{d > 0 && f >= 44 && f < 118 && <Tag x={-2} y={-34} s={0.52 * pop(f, 44)} rot={-6} c="#E8303A">FREE</Tag>}{d < 0 && f >= 68 && f < 118 && <Tag x={2} y={-34} s={0.5 * pop(f, 68)} rot={5} c="#2A6AE0">HI :)</Tag>}</End>)}</g>;
  const zoom = 1 + 0.42 * ease(span(f, 122, 144)) * (1 - ease(span(f, 236, 250))) + 0.2 * ease(span(f, 280, 296)) * (1 - ease(span(f, 326, POP))) + 0.34 * ease(span(f, LAND - 8, LAND + 6)) * (1 - ease(span(f, 424, 436)));
  return <g transform={`translate(${960 + shake} ${770 - 118 + Math.abs(shake) * 0.4 - (zoom - 1) * 60}) scale(${zoom}) translate(-960 -770)`}><Sky c={wall} />
    <g opacity={0.35}>{Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${360 + i * 150} -900V900`} stroke={mix(wall, "#FFFFFF", 0.55)} strokeWidth={7} />)}{Array.from({ length: 13 }, (_, i) => <path key={i} d={`M-300 ${-900 + i * 150}H2300`} stroke={mix(wall, "#FFFFFF", 0.55)} strokeWidth={7} />)}</g>
    {warm > 0 && <Joy f={f} at={SEE} y={600} c={mix(wall, "#FFC4D4", warm * 0.8)} />}
    {/* the shelf */}
    <g transform="translate(960 262)"><Cut><path d="M-330 0H330V26H-330Z" fill="#B87434" stroke="#E0A058" strokeWidth={5} /></Cut>{[[-250, "#F2354A", 96], [-140, "#FFC62E", 120], [232, "#7A4AE0", 104]].map(([x, c, h], i) => <Cut key={i} t={`translate(${x} 0)`}><path d={`M-42 0V${-Number(h) + 16}Q-42 ${-Number(h)} -26 ${-Number(h)}H26Q42 ${-Number(h)} 42 ${-Number(h) + 16}V0Z`} fill={String(c)} stroke="#FFFFFF" strokeWidth={6} /><path d={`M-38 ${-Number(h) - 26}H38V${-Number(h) + 2}H-38Z`} fill="#FFF6E0" /><path d="M-30 -58H30V-20H-30Z" fill="#FFF6E0" /></Cut>)}<Cut t="translate(70 0)"><path d="M-58 -84H48V-20Q48 0 28 0H-38Q-58 0 -58 -20Z" fill="#FFFFFF" /><path d="M48 -66Q88 -66 84 -40Q80 -14 46 -18" stroke="#FFFFFF" strokeWidth={15} fill="none" /></Cut><Heart x={65} y={-40} s={0.4} c="#F2354A" /></g>
    <g filter="url(#sheet)"><path d="M-300 960H2300V2300H-300Z" fill="#FFFFFF" /></g><g opacity={0.9}>{Array.from({ length: 14 }, (_, i) => <path key={i} d={`M${300 + i * 110} 966L${220 + i * 122} 1500`} stroke="#F2354A" strokeWidth={44} opacity={0.55} />)}{[1010, 1110, 1220, 1340].map((y) => <path key={y} d={`M-300 ${y}H2300`} stroke="#F2354A" strokeWidth={40} opacity={0.55} />)}</g>
    <g filter="url(#sheet)"><path d="M560 944Q560 930 580 930H1340Q1360 930 1360 944V976Q1360 992 1340 992H580Q560 992 560 976Z" fill="#B87434" /><path d="M580 940H1340" stroke="#E0A058" strokeWidth={8} /></g>
    {dark > 0 && <ellipse cx={960} cy={948} rx={330} ry={24} fill="#3A1A10" opacity={0.4 * dark} />}
    {/* the middle ones, very pleased with themselves */}
    {[0, 1, 2, 3, 4].map((i) => { if (f < THUD - 9 && f >= gone(i) + 11) return null; const falling = f >= THUD - 9 && f < THUD, x = falling ? 960 + (i - 2) * S : 960 - total / 2 + S * (left.slice(0, i).reduce((a, b) => a + b, 0) + 0.5), up = held === i && f < THUD - 9; if (up && hand) return <Slice key={i} f={f} i={i} x={x} y={hand[1] + 226} rot={wave(f, 9) * 7} face={{ look: [0, 0.8], mouth: 1, open: 0.7, blink: 0 }} />;
      const back = f >= THUD || f < 8; return <Slice key={i} f={f} i={i} x={x} y={(falling ? box : BY) + 40} sq={1 - squash} face={back ? { look: [0, 0], mouth: 0.9, brow: 0.3, blink: 0.35 } : { look: [hand ? clamp((hand[0] - x) / 200, -1, 1) : 0, hand ? -0.8 : 0], mouth: 0.9, brow: 0.6, blink: 0.35 }} />; })}
    {!inside && pair}
    {oven < 1300 && <g><g transform={`translate(${oven + rumble} 0)`}><Cut t="translate(960 940)"><path d="M-168 -196H-8V-172H-168ZM8 -196H168V-172H8Z" fill="#3A1420" /></Cut></g>{inside && <g>{pair}</g>}
      <g transform={`translate(${oven + rumble} ${hit(f, POP, 8) * -26})`}><Cut t="translate(960 940)"><path d="M-226 -150Q-226 -186 -190 -186H190Q226 -186 226 -150V-14H-226Z" fill="#FFD23F" stroke="#FFF0A8" strokeWidth={8} /><path d="M-190 -14H-130V14H-190ZM130 -14H190V14H130Z" fill="#3A2A50" /><path d="M-160 -56H160" stroke="#E8A818" strokeWidth={14} strokeLinecap="round" /></Cut><Cut t="translate(960 940)"><circle cx={0} cy={-108} r={34} fill="#FFFFFF" stroke="#E8A818" strokeWidth={8} /><path d={`M0 -108L${Math.sin(clamp((f - IN) / (POP - IN)) * 6) * 24} ${-108 - Math.cos(clamp((f - IN) / (POP - IN)) * 6) * 24}`} stroke="#E8303A" strokeWidth={9} strokeLinecap="round" /><path d="M226 -160V-40" stroke="#3A2A50" strokeWidth={12} /><path d={`M214 ${k(f, [IN, IN + 5, POP - 1, POP], [-150, -60, -60, -150])}h46`} stroke="#E8303A" strokeWidth={26} strokeLinecap="round" /></Cut></g></g>}
    {inside && f > 288 && [0, 1, 2, 3, 4, 5].map((i) => { const u = ((f + i * 13) % 44) / 44; return <path key={i} d={`M${800 + i * 64} ${560 - u * 240}q-26 -34 0 -62q26 -30 0 -62`} stroke="#FFFFFF" strokeWidth={15} fill="none" strokeLinecap="round" opacity={0.75 * Math.sin(u * Math.PI)} />; })}
    {inside && f > 296 && [0, 1].map((i) => { const u = ((f - 296 + i * 14) % 28) / 28; return <Heart key={i} x={960 + (i ? 30 : -26)} y={560 - u * 190} s={0.9 * Math.sin(u * Math.PI)} c="#FF3A5E" />; })}
    {hand && <Hand x={hand[0]} y={hand[1]} open={held >= 0 || (f >= GRAB && f < 266) ? 0 : 0.8} s={f >= 240 ? 1.35 : 1.15} sleeve="#7A4AE0" />}
    {f >= BUMP && f < BUMP + 14 && [-1, 1].map((d) => <g key={d} transform={`translate(${960 + d * 104} 560) rotate(${d * 14}) scale(${pop(f, BUMP)})`}><Cut><path d="M-13 -70H13L8 14H-8ZM-10 32H10V52H-10Z" fill="#FFFFFF" /></Cut></g>)}
    {f >= SEE && f < 244 && <Burst f={f} at={SEE} y={620} n={14} pow={0} />}{f >= POP && f < LAND && <Burst f={f} at={POP + 4} y={430} n={20} pow={1} />}
    {fly && [0, 1, 2, 3, 4, 5].map((i) => <Spark key={i} x={960 + Math.cos(i * 1.05 + f / 30) * 300} y={430 + Math.sin(i * 1.05 + f / 30) * 260} s={0.9 * Math.abs(Math.sin(f / 6 + i))} c="#FFF6C0" />)}
    {f >= LAND + 6 && f < 428 && <Heart x={960} y={600 - (f - LAND) * 2.4} s={1.5 * pop(f, LAND + 6) * (1 - span(f, 420, 428))} c="#FF3A5E" />}
    {f >= THUD && f < THUD + 8 && [-1, 1].map((d) => <Pow key={d} x={960 + d * 250} y={860} s={1.2 * (1 - (f - THUD) / 8)} f={f} />)}{bar > 2 && null}
  </g>; };

export const BREADS: [string, React.FC, number][] = [["Heel-short", one(HEEL_LEN, Heel, "heel"), HEEL_LEN]];
