// CURL: a pencil gives the sharpener a flower. Every flower costs him a piece of himself. Look at his stripes in the first picture. No words.
import React from "react";
import { P, clamp, k, mix, pop, hit, wave } from "./kit";
import { Cut } from "./paper";
import { INK } from "./mini";
import { Mug } from "./Minis6";
import { Heart, Legs } from "./Quiet";
import { Pow } from "./Blocks2";
import { Sky, ease, one } from "./Loops";
import { Spark, Tear, span } from "./Half2";
import { heart, move } from "./Crayon";

export const CURL_LEN = 450; const N = 11, FL = 912, HX = 1052, HY = FL - 146, SHE = 1168, BAND = 28, YEL = "#FFC62E", WOOD = "#FBE3B4", RIM = "#E8912A";
type Face = { look?: [number, number]; mouth?: number; open?: number; brow?: number; blink?: number; fear?: number };
const SAW = 128, OUT = 176, MISS = 192, GHOST = 212, TRY = 236, NO1 = 244, NO2 = 256, SAD = 264, IDEA = 284, STOMP = 294, WRAP = 304, TALL = 356, CALM = 412;
/** Flower i (1..11): when its grinding starts and ends. */
const CUT: [number, number][] = [[24, 44], [69, 81], [97, 105], [116, 122], ...Array.from({ length: 7 }, (_, i) => [132 + i * 6, 138 + i * 6] as [number, number])];
const WALL = move(heart, 960, 222, 15.6), LONG = WALL.reduce<number[]>((v, q, i) => [...v, i ? v[i - 1] + Math.hypot(q[0] - WALL[i - 1][0], q[1] - WALL[i - 1][1]) : 0], []);
/** Twelve places along the heart, all the same way apart. */
const SPOT: P[] = Array.from({ length: 12 }, (_, i) => { const w = (i / 12) * LONG[LONG.length - 1], j = Math.max(1, LONG.findIndex((q) => q >= w)), u = (w - LONG[j - 1]) / (LONG[j] - LONG[j - 1]); return [WALL[j - 1][0] + (WALL[j][0] - WALL[j - 1][0]) * u, WALL[j - 1][1] + (WALL[j][1] - WALL[j - 1][1]) * u]; });
const body = (n: number) => 84 + BAND * n;
const bands = (f: number) => f < WRAP ? N - CUT.reduce((s, [a, b]) => s + span(f, a, b), 0) : k(f, [WRAP + 8, TALL - 2], [0, N]);
const scal = (r: number, q: number, n: number, a0 = 0) => "M" + Array.from({ length: 97 }, (_, i) => { const a = (i / 96) * Math.PI * 2, R = r * (1 - q + q * Math.abs(Math.cos((a * n) / 2 + a0))); return `${(Math.cos(a) * R).toFixed(1)} ${(Math.sin(a) * R).toFixed(1)}`; }).join("L") + "Z";
const R1 = scal(60, 0.3, 7), R2 = scal(51, 0.3, 7), R3 = scal(38, 0.3, 7, 1.57), R4 = scal(30, 0.3, 7, 1.57);
/** What comes out of a sharpener, and looks just like a flower. */
export const Rose: React.FC<{ x: number; y: number; s?: number; rot?: number; sx?: number }> = ({ x, y, s = 1, rot = 0, sx = 1 }) => <g transform={`translate(${x} ${y}) scale(${s * sx} ${s}) rotate(${rot})`}><Cut><path d={R1} fill={YEL} stroke={RIM} strokeWidth={4} strokeLinejoin="round" /><path d={R2} fill={WOOD} />{Array.from({ length: 7 }, (_, i) => <path key={i} d="M0 -28V-43" stroke="#E3B978" strokeWidth={5} strokeLinecap="round" transform={`rotate(${i * 51.43})`} />)}<path d={R3} fill={YEL} stroke={RIM} strokeWidth={4} strokeLinejoin="round" /><path d={R4} fill={WOOD} /><circle r={11} fill="#FF7FA8" stroke="#E8577F" strokeWidth={4} /></Cut></g>;
/** The pencil, standing on x, y. Every stripe is one flower. */
export const Pen: React.FC<{ x: number; y: number; n: number; f: number; rot?: number; go?: number; spin?: number; face?: Face; sq?: number; children?: React.ReactNode }> = ({ x, y, n, f, rot = 0, go = 0, spin = 0, face, sq = 0, children }) => { const B = body(n), turn = spin ? Math.sin(spin) : 0, m = Math.ceil(n); return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${1 + sq * 0.12} ${1 - sq * 0.14})`}><Legs f={f} go={go} c={INK} y={0} gap={46} />
  <Cut><path d="M-52 -4V-26H52V-4Q52 2 44 2H-44Q-52 2 -52 -4Z" fill="#FF7FA8" stroke="#FFC2D6" strokeWidth={4} /><path d="M-54 -24H54V-46H-54Z" fill="#C4CEDC" stroke="#EEF3FA" strokeWidth={4} /><path d="M-54 -35H54" stroke="#8E9AAE" strokeWidth={4} /></Cut>
  <Cut><path d={`M-52 ${-B + 3}L-13 ${-B - 64}H13L52 ${-B + 3}Z`} fill={WOOD} stroke="#FFF3D6" strokeWidth={4} /><path d={`M-14 ${-B - 62}L0 ${-B - 88}L14 ${-B - 62}Z`} fill={INK} stroke={INK} strokeWidth={4} strokeLinejoin="round" /><path d={`M-54 -46V${-B}Q-40 ${-B - 12} -27 ${-B}Q-13 ${-B - 12} 0 ${-B}Q13 ${-B - 12} 27 ${-B}Q40 ${-B - 12} 54 ${-B}V-46Z`} fill={YEL} stroke="#FFE28A" strokeWidth={5} strokeLinejoin="round" /></Cut>
  {Array.from({ length: m }, (_, i) => { const y0 = -B + (i + (m - n)) * BAND + 20 + turn * 8, c = clamp((-52 - y0) / 14); return c > 0 && <g key={i} opacity={c}><path d={`M-51 ${y0 + 7}Q0 ${y0 + 3} 51 ${y0 - 13}`} stroke={RIM} strokeWidth={15} fill="none" /><path d={`M-51 ${y0 + 6}Q0 ${y0 + 2} 51 ${y0 - 14}`} stroke={WOOD} strokeWidth={10} fill="none" /></g>; })}
  <Mug f={f} x={turn * 22} y={-Math.max(86, Math.min(B * 0.66, B - 60))} s={0.41} lid={YEL} {...face} />{children}</g>; };
/** The sharpener. Her mouth for pencils is on the left. */
const Her: React.FC<{ x: number; y: number; f: number; face?: Face; shut?: number; rot?: number; sq?: number; blush?: number }> = ({ x, y, f, face, shut = 0, rot = 0, sq = 0, blush = 0 }) => <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${1 + sq * 0.1} ${1 - sq * 0.12})`}><Legs f={f} go={0} c={INK} y={0} gap={92} />
  <Cut><path d="M-62 -222L66 -240L70 -262L-58 -246Z" fill="#DDE6F0" stroke="#FFFFFF" strokeWidth={5} strokeLinejoin="round" /></Cut><Cut><path d="M-122 0Q-94 -115 -122 -230H122Q94 -115 122 0Z" fill="#1FB9C4" stroke="#8BECEE" strokeWidth={6} strokeLinejoin="round" /><path d="M-106 -12Q-100 -40 -97 -60M106 -12Q100 -40 97 -60" stroke="#15909C" strokeWidth={8} fill="none" strokeLinecap="round" /></Cut>
  <ellipse cx={-102} cy={-146} rx={22} ry={56} fill="#0E4F5C" stroke="#8BECEE" strokeWidth={6} />{shut > 0 && <g transform={`translate(-102 -146) scale(${shut})`}><Cut><ellipse rx={30} ry={64} fill="#1FB9C4" stroke="#8BECEE" strokeWidth={6} /></Cut><path d="M0 -40V40" stroke="#0E4F5C" strokeWidth={8} strokeLinecap="round" /></g>}
  {blush > 0 && [-44, 84].map((q) => <ellipse key={q} cx={q} cy={-82} rx={20} ry={12} fill="#FF7FA8" opacity={blush * 0.8} />)}<Mug f={f} x={20} y={-116} s={0.58} lid="#1FB9C4" {...face} />
  <g transform="translate(78 -240) rotate(10)"><Cut><path d="M0 0L-46 -26V26ZM0 0L46 -26V26Z" fill="#FF4F86" stroke="#FFB3CC" strokeWidth={5} strokeLinejoin="round" /><circle r={12} fill="#FFD9E6" /></Cut></g></g>;

const Tale: React.FC<{ f: number }> = ({ f }) => {
  const n = bands(f), B = body(n), inn = (q: number): [number, number, number] => [HX - body(q) - 6, HY, 90], lerp = (a: [number, number, number], b: [number, number, number], u: number, up = 0): [number, number, number] => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - Math.sin(u * Math.PI) * up, a[2] + (b[2] - a[2]) * u];
  const S0: [number, number, number] = [720, FL, 0], grind = CUT.some(([a, b]) => f >= a && f < b), i0 = CUT.findIndex(([, b]) => f < b), love: Face = { look: [0.8, 0], mouth: 1, blink: 0 };
  let p: [number, number, number] = S0, go = 0, face: Face = love, sq = 0;
  const visit = (a: number, c0: number, c1: number, z: number, arc: number) => { if (f < c0) { p = lerp(S0, inn(n), ease(span(f, a, c0)), arc); face = { look: [0.3, -0.9], mouth: 1, open: 0.5, blink: 0 }; } else if (f < c1) { p = inn(n); face = { look: [Math.sin(f * 1.3) * 0.9, Math.cos(f * 1.3) * 0.9], mouth: 0, open: 0.5, brow: -0.6, blink: 0 }; } else { p = lerp(inn(n), [720, FL, 0], ease(span(f, c1, z)), arc); face = { look: [0.4, -0.9], mouth: 1, open: 0.4, blink: 0 }; sq = hit(f, z, 7); } };
  if (f < 12) { face = { look: f < 7 ? [0.5, -0.9] : [0.9, 0], mouth: 1, blink: 0 }; sq = hit(f, 8, 7); }
  else if (f < 62) visit(12, 24, 44, 53, 150); else if (f < 92) visit(62, 69, 81, 87, 120); else if (f < 112) visit(92, 97, 105, 110, 90); else if (f < SAW - 1) visit(112, 116, 122, 126, 80); else if (f < OUT) { p = f < 132 ? lerp(S0, inn(n), ease(span(f, SAW - 1, 132)), 60) : inn(n); face = { look: [Math.sin(f * 1.5) * 0.9, Math.cos(f * 1.5) * 0.9], mouth: 0, open: 0.9, brow: -0.9, blink: 0 }; }
  else if (f < MISS) { p = lerp(inn(0), [820, FL, -360], ease(span(f, OUT, 186)), 170); sq = hit(f, 186, 7); face = { look: [Math.sin(f), Math.cos(f)], mouth: 1, open: 0.3, blink: 0 }; }
  else if (f < GHOST) { p = [820, FL - Math.abs(Math.sin((f - MISS) / 3.2)) * 46, 0]; face = { look: [0.7, -0.9], mouth: 1, open: 0.7, blink: 0 }; }
  else if (f < TRY) { p = [820, FL, 0]; face = { look: f < 226 ? [0.9, -0.1] : [0.8, -0.6], mouth: f < 226 ? 1 : 0.8, blink: 0 }; }
  else if (f < SAD) { const a = f < NO1 + 4 ? TRY : NO1 + 6, b = f < NO1 + 4 ? NO1 : NO2; p = f < b ? lerp([820, FL, 0], [HX - B - 92, HY, 90], ease(span(f, a, b)), 70) : lerp([HX - B - 92, HY, 90], [820, FL, 0], ease(span(f, b, b + 6)), 60); sq = f >= b ? hit(f, b, 4) : 0; face = f < b ? { look: [0, -0.9], mouth: 1, open: 0.5, blink: 0 } : { look: [0.9, 0], mouth: -0.2, open: 0.6, brow: -0.9, blink: 0 }; }
  else if (f < STOMP) { p = [820, FL, 0]; face = { look: f < 276 ? [0.5, 0.8] : [0.7, -0.5], mouth: -0.9, brow: -1.1, blink: f < 276 ? 0.3 : 0 }; }
  else if (f < TALL) { const up = ease(span(f, WRAP, WRAP + 10)) * (1 - ease(span(f, TALL - 8, TALL))); p = [820 - 20 * ease(span(f, WRAP, TALL)), FL - up * 70, f >= WRAP ? Math.sin(f * 0.8) * 5 : 0]; face = f < WRAP ? { look: [0.2, -0.9], mouth: 0, open: 0.7, brow: -0.9, blink: 0 } : { look: [Math.sin(f * 0.7), -0.4], mouth: 1, open: 0.9, blink: 0 }; }
  else if (f < CALM) { p = [800, FL - Math.abs(Math.sin((f - TALL) / 4.8)) * 70 * (1 - span(f, 396, CALM)), Math.sin((f - TALL) / 4.8) * 5 * (1 - span(f, 396, CALM))]; sq = hit(f, TALL, 8); face = { look: f < 372 ? [0, 0.9] : [0.9, 0], mouth: 1, open: 0.8, blink: 0 }; }
  else { const u = ease(span(f, CALM + 4, 434)); p = [800 - 80 * u, FL, 0]; go = u > 0 && u < 1 ? 1 : 0; face = { look: f < 436 ? [0.9, 0] : [0.5, -0.9], mouth: 1, blink: f > 424 && f < 428 ? 1 : 0 }; }
  // her
  const shake = f >= NO1 && f < SAD ? Math.sin(f * 0.9) * 0.9 : 0; let hf: Face = { look: [-0.8, 0], mouth: 0.8, blink: 0 }, blush = 0;
  if (f < 12) hf = { look: [-0.8, -0.1], mouth: f < 8 ? -0.3 : 0.4, brow: -0.5, blink: 0 };
  else if (f < SAW) { hf = grind ? { mouth: 0, open: 0.25 + 0.25 * Math.sin(f * 1.4), blink: 1 } : i0 > 0 || f > 44 ? { look: f % 24 < 14 ? [-0.9, 0] : [-0.5, -0.9], mouth: 1, open: 0.4, blink: 0 } : { look: [-0.9, -0.4], mouth: 0, open: 0.4, brow: -0.7, blink: 0 }; blush = f > 50 ? 1 : 0; }
  else if (f < OUT) { hf = { mouth: 0, open: 0.4 + 0.4 * Math.sin(f * 1.6), blink: 1, brow: 0.4 }; blush = 1; }
  else if (f < GHOST) { hf = { look: f < MISS ? [-0.5, -0.9] : f < 202 ? [-0.5, -0.9] : [-0.9, 0.5], mouth: f < 202 ? 1 : 0.4, open: f < 198 ? 0.6 : 0, blink: 0 }; blush = f < 202 ? 1 : 0; }
  else if (f < TRY) hf = { look: [-0.9, f < 222 ? 0.6 : 0.3], mouth: -0.3, open: 0.8, brow: -1.1, blink: 0, fear: 0.6 };
  else if (f < SAD) hf = { look: [shake, 0.1], mouth: -0.8, brow: -1, blink: f % 6 < 3 ? 0.4 : 0.2 };
  else if (f < IDEA) hf = { look: f < 274 ? [-0.8, 0.6] : [-0.5, -0.9], mouth: -0.9, brow: -1.1, blink: 0.1 };
  else if (f < TALL) hf = { look: f < WRAP ? [-0.5, -0.9] : [-0.9, 0], mouth: 1, open: 0.8, brow: 0.3, blink: 0 };
  else if (f < CALM) { hf = { look: [-0.9, -0.2], mouth: 1, open: 0.8, blink: f > 384 && f < 388 ? 1 : 0 }; blush = 1; }
  else { hf = f < 436 ? { look: [-0.9, 0], mouth: 1, blink: 0 } : { look: [-0.8, -0.1], mouth: -0.3, brow: -0.5, blink: 0 }; blush = 1 - span(f, 430, 440); }
  const buzz = grind ? Math.sin(f * 2.6) * 5 : 0, hy = FL - (f >= IDEA && f < STOMP ? Math.sin(span(f, IDEA + 2, STOMP) * Math.PI) * 190 : 0) - (f >= TALL && f < 396 ? Math.abs(Math.sin((f - TALL) / 4.8 + 0.8)) * 46 : 0), hsq = hit(f, STOMP, 9) + (grind ? 0.25 + 0.25 * Math.sin(f * 1.3) : 0);
  const io = (a: number, b: number, q = 8) => ease(span(f, a, a + q)) * (1 - ease(span(f, b - q, b))), zoom = 1 + 0.16 * io(MISS + 4, IDEA) + 0.07 * io(SAW, OUT + 4) + 0.06 * io(WRAP, TALL + 8), quake = hit(f, STOMP, 10) * Math.sin(f * 3) * 14;
  const spot = (i: number) => SPOT[i], onWall = (i: number) => f >= CUT[i - 1][1] + 10 && f < STOMP + 2 + i * 0.4;
  const orbit = (i: number) => { const t0 = STOMP + 2 + i * 0.4, t1 = WRAP + 8 + (i - 1) * ((TALL - WRAP - 10) / N), u = ease(span(f, t0, t0 + 12)), a = f * 0.42 + i * 0.95, r = 168 * (1 - 0.55 * span(f, t1 - 8, t1)), q = spot(i), h = -40 - 26 * i, z = Math.sin(a); return { x: q[0] + (p[0] + Math.cos(a) * r - q[0]) * u, y: q[1] + (p[1] + h + z * 34 - q[1]) * u, z: u < 0.6 ? 1 : z, s: 0.95 - 0.35 * u, live: f >= t0 && f < t1 }; };
  const Fly: React.FC<{ front: boolean }> = ({ front }) => <>{f >= STOMP && f < TALL && Array.from({ length: N }, (_, j) => { const o = orbit(j + 1); return o.live && o.z >= 0 === front && <Rose key={j} x={o.x} y={o.y} s={o.s} rot={f * 14 + j * 40} />; })}{f >= WRAP + 4 && f < TALL + 3 && [0, 1, 2].map((j) => { const h = ((f * 15 + j * 150) % 450), w = 110; return h < B + 60 && <path key={j} d={front ? `M${p[0] - w} ${p[1] - h}q${w} 46 ${w * 2} 0` : `M${p[0] - w} ${p[1] - h}q${w} -40 ${w * 2} 0`} stroke={j % 2 ? YEL : WOOD} strokeWidth={15} fill="none" strokeLinecap="round" />; })}</>;
  const tip = f < WRAP || f >= TALL ? FL - B - 88 : FL - B - 88;
  return <g transform={`translate(0 ${quake}) translate(${960} 800) scale(${zoom}) translate(${-960} -800)`}><Sky c="#FF7C86" />{Array.from({ length: 35 }, (_, i) => <path key={i} d="M0 14C-26 -8 -14 -26 0 -12C14 -26 26 -8 0 14Z" transform={`translate(${440 + (i % 7) * 170 + (Math.floor(i / 7) % 2) * 85} ${-420 + Math.floor(i / 7) * 270}) scale(1.5)`} fill="#FF909A" />)}
    {/* the heart on the wall, waiting for its flowers */}
    <path d={"M" + WALL.map((q) => q.map((z) => z.toFixed(1)).join(" ")).join("L") + "Z"} fill="#FF6A76" stroke="#FFA3AA" strokeWidth={9} />
    {SPOT.map(([x, y], i) => <circle key={i} cx={x} cy={y} r={38} fill="#F2606E" stroke="#FFD3D6" strokeWidth={6} strokeDasharray="14 11" transform={`rotate(${f * 0.8} ${x} ${y})`} />)}
    {Array.from({ length: N }, (_, j) => j + 1).map((i) => { const [x, y] = spot(i), t = CUT[i - 1][1], g = CUT[i - 1][0], u = ease(span(f, t, t + 10)), top: P = [SHE - 4, FL - 276]; if (f >= WRAP || f < g) return null; if (onWall(i)) return <Rose key={i} x={x} y={y} s={0.95 * (0.7 + 0.3 * clamp(pop(f, t + 8), 0, 1.4))} rot={wave(f, 40, i * 0.3) * 8} />; if (f < t) return <Rose key={i} x={top[0]} y={top[1] - 30 * span(f, g, t)} s={0.95 * span(f, g, t)} rot={f * 22} />; if (f < t + 10) return <Rose key={i} x={top[0] + (x - top[0]) * u} y={top[1] - 30 + (y - top[1] + 30) * u - Math.sin(u * Math.PI) * 60} s={0.95 + 0.3 * Math.sin(u * Math.PI)} rot={f * 22} />; return null; })}
    {f >= MISS && f < SAD && <circle cx={SPOT[0][0]} cy={SPOT[0][1]} r={46 + 9 * wave(f, 12)} fill="none" stroke="#FFF0A0" strokeWidth={11} />}
    {/* how tall he is */}
    <g filter="url(#sheet)"><path d={`M574 ${FL + 20}V${FL - 520}H624V${FL + 20}Z`} fill="#FFF3D0" /></g>{Array.from({ length: 21 }, (_, i) => <path key={i} d={`M624 ${FL - i * 25}h${i % 2 ? -16 : -28}`} stroke="#C98A3A" strokeWidth={5} />)}<g transform={`translate(624 ${k(f, [0, CURL_LEN], [0, 0]) + tip})`}><Cut><path d="M0 0L36 -22V22Z" fill="#FF3A5E" stroke="#FFD0D8" strokeWidth={5} strokeLinejoin="round" /></Cut></g>
    <g filter="url(#sheet)"><path d={`M380 ${FL + 34}Q960 ${FL + 22} 1540 ${FL + 34}V2300H380Z`} fill="#6A3FB8" /></g>{[0, 1, 2].map((i) => <path key={i} d={`M420 ${FL + 110 + i * 96}Q960 ${FL + 98 + i * 96} 1500 ${FL + 112 + i * 96}`} stroke="#5A32A2" strokeWidth={9} fill="none" />)}
    {f >= GHOST && f < IDEA && <g opacity={ease(span(f, GHOST, GHOST + 6)) * (1 - span(f, IDEA - 6, IDEA)) * (0.75 + 0.25 * wave(f, 14))}><path d={`M${700 - 54} ${FL}V${FL - body(N)}L700 ${FL - body(N) - 88}L${700 + 54} ${FL - body(N)}V${FL}Z`} fill="#FFFFFF2A" stroke="#FFFFFF" strokeWidth={9} strokeDasharray="24 16" strokeLinejoin="round" /></g>}
    <Her x={SHE + buzz} y={hy} f={f} face={hf} shut={f >= NO1 - 3 && f < TALL ? clamp(pop(f, NO1 - 3), 0, 1.15) : f >= TALL ? 1 - span(f, 400, CALM) : 0} rot={shake * 4} sq={hsq} blush={blush} />
    {grind && Array.from({ length: 9 }, (_, i) => { const u = ((f * 0.13 + i * 0.37) % 1), a = -1.57 + (i - 4) * 0.34; return <rect key={i} x={-7} y={-5} width={15} height={9} rx={3} fill={i % 2 ? YEL : WOOD} transform={`translate(${SHE - 30 + Math.cos(a) * u * 190} ${FL - 262 + Math.sin(a) * u * 150 + u * u * 190}) rotate(${f * 30 + i * 50}) scale(${1.5 * (1 - u * 0.6)})`} />; })}
    <Fly front={false} /><Pen x={p[0]} y={p[1] + (grind ? Math.sin(f * 2.2) * 4 : 0)} n={n} f={f} rot={p[2]} go={go} spin={grind ? f * 1.1 : 0} face={face} sq={sq}>{f >= SAD && f < STOMP && <Tear f={f} x={26} y={-70} />}</Pen><Fly front />
    {f >= SAD && f < IDEA && <Tear f={f + 14} x={SHE - 30} y={FL - 90} />}{[NO1, NO2].map((t) => f >= t && f < t + 9 && <Pow key={t} x={HX - 60} y={HY} s={1.1 * (1 - (f - t) / 12)} f={f} />)}
    {f >= IDEA && f < STOMP + 4 && <g transform={`translate(${SHE - 20} ${hy - 352}) scale(${pop(f, IDEA)})`}><Cut><path d="M-24 34Q-30 22 -44 6A50 50 0 1 1 44 6Q30 22 24 34Z" fill="#FFF27A" stroke="#FFFFFF" strokeWidth={6} /><path d="M-22 36H22V58H-22Z" fill="#AEB8C8" /></Cut>{[-60, -30, 0, 30, 60].map((q) => <path key={q} d="M0 -84V-108" stroke="#FFF27A" strokeWidth={11} strokeLinecap="round" transform={`rotate(${q}) translate(0 -14)`} />)}</g>}
    {[56, 88].map((t) => f >= t && f < t + 22 && [0, 1, 2].map((i) => { const u = span(f, t + i * 3, t + 14 + i * 3); return <Heart key={`${t}${i}`} x={SHE - 60 + i * 60} y={FL - 290 - u * 120} s={0.9 * Math.sin(u * Math.PI)} c="#FFFFFF" />; }))}
    {f >= TALL && f < TALL + 10 && <circle cx={800} cy={FL - 230} r={(f - TALL) * 70} fill="none" stroke="#FFFFFF" strokeWidth={34 * (1 - (f - TALL) / 10)} />}{f >= TALL && f < TALL + 16 && Array.from({ length: 10 }, (_, i) => { const u = (f - TALL) / 16, a = i * 0.63; return <Spark key={i} x={800 + Math.cos(a) * (120 + u * 280)} y={FL - 230 + Math.sin(a) * (160 + u * 280)} s={1.7 * (1 - u)} c="#FFF6C0" />; })}
    {f >= TALL + 6 && f < CALM + 8 && [0, 1, 2, 3, 4].map((i) => { const u = ((f - TALL + i * 9) % 40) / 40; return <Heart key={i} x={990 + (i - 2) * 70 + wave(f, 30, i * 0.2) * 14} y={FL - 250 - u * 300} s={1.3 * Math.sin(u * Math.PI)} c={["#FFFFFF", "#FFC62E", "#1FB9C4", "#FFFFFF", "#FFC62E"][i]} />; })}
  </g>; };

export const CURLS: [string, React.FC, number][] = [["Curl-short", one(CURL_LEN, Tale, "curl"), CURL_LEN]];
