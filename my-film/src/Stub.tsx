// STUB: everybody laughs at the smallest crayon. He is small because he was always the favourite. No words.
import React from "react";
import { clamp, k, mix, pop, hit, wave } from "./kit";
import { Cut } from "./paper";
import { GOLD, INK } from "./mini";
import { Heart } from "./Quiet";
import { Pow } from "./Blocks2";
import { Sky, ease, one } from "./Loops";
import { Spark, Tear, span } from "./Half2";
import { Cr, Draw, fish, heart, line, moon, move, poly, smooth, star, sun, whale } from "./Crayon";
import { Hand } from "./Hand";

export const STUB_LEN = 460;
type V = [number, number][];
const FL = 912, X = [652, 798, 960, 1122, 1268], C = ["#FFC62E", "#2E9BFF", "#F2354A", "#2FC86A", "#E9C9A2"], RED = C[2];
const TAKE = 204, DRAW = 220, WALL = 240, BACK = 320, CUT = [342, 354, 366, 378], ORDER = [3, 1, 4, 0], HOME = 406, MESS = 448;
const house = poly([[-90, 100], [-90, -10], [-120, -10], [0, -110], [120, -10], [90, -10], [90, 100], [30, 100], [30, 30], [-30, 30], [-30, 100], [-90, 100]]), car = smooth([[-140, 40], [-130, -20], [-70, -30], [-40, -80], [50, -80], [80, -30], [140, -10], [140, 40], [90, 40], [60, 80], [30, 40], [-40, 40], [-70, 80], [-100, 40], [-140, 40]]);
const flower = line(150, (t) => { const a = (t / 0.8) * Math.PI * 2, r = 62 + 30 * Math.abs(Math.sin(a * 2.5)); return t > 0.8 ? [Math.sin(t * 40) * 6, 40 + ((t - 0.8) / 0.2) * 75] : [Math.sin(a) * r, -30 + Math.cos(a) * r]; }), tree = poly([[0, -110], [70, -20], [35, -20], [90, 60], [20, 60], [20, 105], [-20, 105], [-20, 60], [-90, 60], [-35, -20], [-70, -20], [0, -110]]), boat = poly([[-120, 30], [120, 30], [80, 90], [-80, 90], [-120, 30], [0, 30], [0, -110], [90, 0], [0, 0]]), cake = poly([[-100, 90], [-100, 0], [-70, -30], [-10, -30], [-10, -80], [10, -80], [10, -30], [70, -30], [100, 0], [100, 90], [-100, 90]]);
/** The whole wall is his work, oldest first. */
const ART: [V, number, number, number][] = ([[house, 0.9], [move(sun, 0, 0, 95), 1], [car, 0.8], [move(fish, 0, 0, 95), 1], [tree, 0.95], [boat, 0.9], [flower, 1], [move(moon, 0, 0, 90), 1], [move(whale, -80, 0, 0.25), 1], [cake, 0.95], [move(star, 0, 0, 100), 1], [move(heart, 0, 0, 5.6), 1]] as [V, number][]).map(([v, q], i) => [v, i < 8 ? 408 + (i % 4) * 360 : i % 2 ? 1502 : 408, i < 4 ? -740 : i < 8 ? -370 : i < 10 ? 0 : 370, q]);
const BIG = move(heart, 960, 170, 10);
const at = (v: V, u: number) => v[Math.floor(clamp(u) * (v.length - 1))];
const arc = (u: number, a: V[0], b: V[0], h: number): V[0] => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - Math.sin(u * Math.PI) * h];

const Tale: React.FC<{ f: number }> = ({ f }) => {
  const out = ease(span(f, WALL, WALL + 14)) * (1 - ease(span(f, BACK - 10, BACK))), z = 1 - 0.49 * out, laugh = f < 30 || (f > 106 && f < 128), held = f >= TAKE && f < HOME;
  const shake = hit(f, 106, 8) * wave(f, 3) * 12 + hit(f, 336, 8) * wave(f, 3) * 12;
  // his tower: rubber, dice, book
  const up = f < 98 ? [58, 76, 70].reduce((n, h, i) => n + h * clamp(pop(f, 62 + i * 7), 0, 1.06), 0) : 0, lean = f > 86 && f < 98 ? wave(f, 6) * (f - 86) * 1.1 : 0, fall = span(f, 98, 106);
  const hops = f >= 34 && f < 60 ? Math.abs(Math.sin(((f - 34) / 26) * Math.PI * 3)) * (50 + (f - 34) * 3) : 0;
  const carry = ease(span(f, TAKE, DRAW)), u = span(f, DRAW, WALL - 2), pt = at(BIG, u), home = ease(span(f, HOME - 12, HOME));
  let rx = X[2], ry = FL - up - hops, rr = lean; if (f >= 98 && f < 106) { [rx, ry] = arc(fall, [X[2], FL - 204], [X[2], FL], 40); rr = 12 + fall * 348; }
  if (held) { const tx = pt[0], ty = pt[1] + 118; rx = X[2] + (tx - X[2]) * carry * (1 - home); ry = FL + (ty - FL) * carry * (1 - home); rr = Math.sin(f * 1.3) * 10 * (u > 0 && u < 1 ? 1 : 0); }
  const sad = f >= 128 && f < TAKE - 2, king = f >= HOME, tall = f >= HOME;
  const face = f < 30 ? { look: [Math.sin(f / 5), -0.7] as [number, number], mouth: -0.7, brow: -1, blink: 0 } : f < 60 ? { look: [0, -0.8] as [number, number], mouth: 0.1, brow: 1.1, blink: 0 } : f < 86 ? { look: [0, f < 78 ? 0.6 : 0] as [number, number], mouth: 1, open: f > 78 ? 0.7 : 0.2, blink: 0 } : f < 106 ? { look: [wave(f, 6), 0.4] as [number, number], mouth: -0.8, open: 0.7, brow: -1.2, blink: 0, fear: 0.8 } : f < 128 ? { look: [0, -0.6] as [number, number], mouth: -0.7, brow: -1.1, blink: f < 116 ? 1 : 0 } : sad ? { look: [0, 0.8] as [number, number], mouth: -0.8, brow: -1.1, blink: 0.4 } : f < DRAW ? { look: [0, -0.8] as [number, number], mouth: 0.2, open: 0.5, brow: -0.9, blink: 0, fear: 0.4 } : f < HOME ? { look: [0, f < WALL ? -0.8 : 0.2] as [number, number], mouth: 1, open: 0.5, blink: 0 } : { look: [f < 422 ? (Math.floor((f - HOME) / 5) % 2 ? 0.9 : -0.9) : 0, f < 422 ? 0.6 : 0] as [number, number], mouth: 1, open: f < 416 ? 0.2 : 0.7, blink: 0 };
  // the hand: past everybody proud, then to the one who has stopped hoping
  const hx = f < TAKE ? k(f, [146, 156, 164, 172, 182, 196], [1430, X[4], X[3], X[1], X[0], X[2]]) : f < HOME ? rx : X[2], hy = f < TAKE ? k(f, [146, 156, 184, 196, TAKE], [180, 470, 470, 540, 800]) : f < HOME ? ry - 96 : k(f, [HOME, HOME + 12], [816, -260]);
  const pal = (i: number) => {
    const c = C[i], n = ORDER.indexOf(i), t = CUT[n], far = Math.sign(960 - X[i]), cut = f >= t + 6; let x = X[i], y = FL, rot = 0, len = cut ? 0.02 : 1, s = cut ? 0.56 : 1; const me = Math.abs(hx - x) < 60 && f >= 146 && f < TAKE;
    let fc: { look?: [number, number]; mouth?: number; open?: number; brow?: number; blink?: number; fear?: number } = { look: [far * 0.8, 0.8], mouth: 0.8 };
    if (laugh) { y -= Math.abs(Math.sin(f / 3.4 + i)) * 26; rot = Math.sin(f / 3.4 + i) * 6; fc = { look: [far * 0.7, 0.9], mouth: 1, open: 0.9, brow: 0.5, blink: f % 20 < 9 ? 0.6 : 0.2 }; }
    else if (f < 60) fc = { look: [far * 0.7, 0.8 - hops / 90], mouth: 0.5, brow: 0.7, blink: 0.3 };
    else if (f < 86) fc = { look: [far * 0.9, 0.5 - up / 230], mouth: -0.3, open: f > 76 ? 0.6 : 0, brow: -0.5, blink: 0 };
    else if (f < 107) fc = { look: [far * 0.9, 0], mouth: 0.6, brow: 0.6, blink: 0.3 };
    else if (f < 146) fc = { look: f < 138 ? [far * 0.6, 0.9] : [0.5, -0.9], mouth: 0.7, brow: 0.5 };
    else if (f < TAKE) { const past = f > [184, 173, 0, 165, 157][i] + 3; fc = me ? { look: [0, -0.9], mouth: 1, open: 0.6, blink: 0 } : { look: [clamp((hx - x) / 200, -1, 1), -0.8], mouth: past ? -0.6 : 0.9, brow: past ? -0.8 : 0, blink: 0 }; if (me) y -= 24; }
    else if (f < BACK) fc = { look: [clamp((rx - x) / 300, -1, 1), -0.9], mouth: -0.4, open: 0.8, brow: -1, blink: 0, fear: 0.4 };
    else if (f < t - 8) fc = f < 334 ? { look: [f < 327 ? -far : far, 0], mouth: -0.2, brow: -0.6, blink: 0 } : { look: [far, 0.3], mouth: 1, open: 0.6, brow: -0.4, blink: 0 };
    if (f >= t - 8 && f < t) { [x, y] = arc((f - t + 8) / 8, [X[i], FL], [960, 720], 260); rot = far * 20; fc = { look: [far, 0.4], mouth: 1, open: 0.9, blink: 0 }; }
    if (f >= t && f < t + 6) return null;
    if (cut) { const v = clamp((f - t - 6) / 8); [x, y] = arc(v, [960, 720], [X[i], FL], 220); rot = (1 - v) * far * -300; fc = f < HOME ? { look: [0, f < t + 28 ? 0.7 : -0.7], mouth: 1, open: 0.5, blink: 0 } : { look: [far * 0.9, f < MESS ? -0.8 : -1], mouth: f < 422 ? -0.1 : 1, open: f < 422 ? 0.8 : 0.5, brow: f < 422 ? -0.9 : 0, blink: 0 }; if (f > 422) y -= Math.abs(Math.sin(f / 4 + i)) * 40; }
    return <Cr key={i} x={x} y={y} rot={rot} f={f + i * 17} c={c} len={len} s={s} face={fc}>{me && [0, 1, 2].map((q) => <Spark key={q} x={(q - 1) * 74} y={-300 - (q % 2) * 40} s={0.8 * Math.abs(Math.sin(f / 3 + q))} c="#FFF6C0" />)}</Cr>; };
  const off = span(f, 206, 222), wall = "#6A4CD6", busy = CUT.some((t) => f >= t - 1 && f < t + 6);
  return <g transform={`translate(${shake} 0)`}><rect x={-1200} y={-2600} width={4400} height={6000} fill={wall} /><g transform={`translate(960 ${481 + out * 330}) scale(${z}) translate(-960 -481)`}><Sky c={wall} />{Array.from({ length: 60 }, (_, i) => <circle key={i} cx={-120 + (i % 10) * 240 + (Math.floor(i / 10) % 2) * 120} cy={-820 + Math.floor(i / 10) * 280} r={26} fill="#7D61E4" />)}
    {out > 0 && ART.map(([v, x, y, s], i) => { const p = pop(f, 246 + i * 3.6), len = 1 - i / 11; return p > 0 && <g key={i} transform={`translate(${x} ${y}) rotate(${((i * 37) % 9) - 4}) scale(${p})`}><Cut><path d="M-176 -150H176V150H-176Z" fill="#FFFFFF" /></Cut><g transform="translate(-44 0) scale(0.92)"><Draw v={move(v, 0, 0, s)} c={RED} w={16} fill="#F2354A30" /></g><Cr x={128} y={140} f={f + i * 9} c={RED} len={Math.max(0.03, len)} s={0.95 - 0.35 * (i / 11)} face={{ look: [-0.6, -0.4], mouth: 1 }} /></g>; })}
    <g filter="url(#sheet)"><path d="M590 -92H1330V466H590Z" fill="#FFFFFF" /></g>{[[622, -62], [1298, -62]].map(([x, y]) => <Cut key={x} t={`translate(${x} ${y})`}><circle r={17} fill={GOLD} stroke="#FFF0B0" strokeWidth={4} /></Cut>)}
    {f < 222 && <g transform={`translate(${off * 220 + Math.sin(off * 9) * 60 * off} ${off * off * 1500}) rotate(${off * 40} 960 190)`}><g filter="url(#sheet)"><path d="M590 -92H1330V466H590Z" fill="#FFFFFF" /></g>{([[house, 770, 330, 0.95], [move(sun, 0, 0, 84), 1190, 60, 1], [tree, 1010, 340, 0.75], [flower, 1200, 330, 0.95], [move(heart, 0, 0, 4), 740, 110, 1], [move(fish, 0, 0, 74), 960, 110, 1]] as [V, number, number, number][]).map(([v, x, y, q], i) => <Draw key={i} v={move(v, x, y, q)} c={RED} w={15} fill="#F2354A38" />)}</g>}
    {f >= DRAW && <Draw v={BIG} u={u} c={RED} w={26} fill="#F2354A" />}
    <g filter="url(#sheet)"><path d={`M-300 ${FL + 40}Q960 ${FL + 28} 2300 ${FL + 40}V2300H-300Z`} fill="#F2B45E" /></g>
    {/* the ruler says it too */}
    {f < 62 && <g transform={`translate(${866 - ease(span(f, 52, 62)) * 40} ${FL + 40 + ease(span(f, 50, 62)) * 700})`}><Cut><path d="M-30 -396H30V0H-30Z" fill="#FFE27A" stroke="#FFF4C0" strokeWidth={5} />{Array.from({ length: 11 }, (_, i) => <path key={i} d={`M30 ${-20 - i * 34}h${i % 2 ? -18 : -30}`} stroke={INK} strokeWidth={5} />)}</Cut></g>}
    {[0, 1, 3, 4].map((i) => !(f >= CUT[ORDER.indexOf(i)] - 8 && f < CUT[ORDER.indexOf(i)] + 14) && pal(i))}
    {f >= 62 && f < 122 && [["#FF9AB8", 58, 150], ["#FFFFFF", 76, 80], ["#2FB8A8", 70, 170]].map(([c, h, w], i) => { const H = Number(h), W = Number(w), y0 = [0, 58, 134][i], q = pop(f, 62 + i * 7), a = span(f, 98, 112), dx = [-150, 130, 190][i] * a; return q > 0 && f < 120 && <g key={i} opacity={1 - span(f, 114, 120)} transform={`translate(${X[2] + lean * (i + 1) * 0.5 + dx} ${FL + 40 - y0 * (1 - a) - Math.sin(a * Math.PI) * 70}) rotate(${lean * 0.3 + [-190, 170, 200][i] * a}) scale(${q})`}><Cut><path d={`M${-W / 2} ${-H}H${W / 2}V0H${-W / 2}Z`} fill={String(c)} stroke="#FFFFFF" strokeWidth={5} />{i === 0 ? <path d={`M20 ${-H}H48V0H20Z`} fill="#5A8AF0" /> : i === 1 ? [[-18, -56], [18, -56], [0, -38], [-18, -20], [18, -20]].map(([x, y]) => <circle key={x + "," + y} cx={x} cy={y} r={7} fill={INK} />) : <path d={`M${-W / 2 + 12} -12H${W / 2}`} stroke="#FFFFFF" strokeWidth={9} />}</Cut></g>; })}
    {f >= 326 && f < HOME && <g transform={`translate(${960 + (busy ? wave(f, 3) * 9 : 0)} ${FL + 40 - 760 * (1 - span(f, 326, 336) ** 2) - 900 * ease(span(f, 394, HOME - 2))}) scale(${1 + hit(f, 336, 8) * 0.14} ${1 - hit(f, 336, 8) * 0.16})`}><Cut><path d="M-120 -212H120L142 0H-142Z" fill="#22C4C0" stroke="#A8F4EC" strokeWidth={7} strokeLinejoin="round" /><path d="M-62 -224H62L46 -188H-46Z" fill="#0E3A4A" /><path d="M-86 -120L70 -164L86 -116L-70 -72Z" fill="#E8F0FA" stroke="#FFFFFF" strokeWidth={5} /><circle cx={0} cy={-118} r={15} fill="#8AA0B8" /></Cut></g>}
    {CUT.map((t, n) => f >= t && f < t + 26 && Array.from({ length: 7 }, (_, i) => { const v = (f - t) / 26, a = -2.7 + i * 0.38; return <path key={t + "," + i} transform={`translate(${960 + Math.cos(a) * (90 + v * 300)} ${740 + Math.sin(a) * (60 + v * 330) + v * v * 380}) rotate(${i * 50 + f * 14}) scale(${1.2 * (1 - v * 0.5)})`} d="M-26 0Q-14 -26 8 -20Q30 -10 22 14Q6 2 -26 0Z" fill={i % 3 ? C[ORDER[n]] : "#E8B878"} />; }))}
    {[0, 1, 3, 4].map((i) => f >= CUT[ORDER.indexOf(i)] - 8 && f < CUT[ORDER.indexOf(i)] + 14 && pal(i))}
    {f >= TAKE && f < HOME + 12 && f >= DRAW - 16 && <g opacity={out > 0.4 ? 0 : 1}><Hand x={hx} y={hy} open={held ? 0 : 0.8} sleeve="#FF8A2E" /></g>}
    <Cr x={rx} y={ry - (king && f > 422 ? Math.abs(Math.sin(f / 4)) * 50 : 0)} rot={rr} f={f} c={RED} len={0.06} s={0.8 + 0.16 * (tall ? pop(f, HOME) : 0)} face={face}>{((f > 108 && f < 128) || sad) && <Tear f={f} x={30} y={-46} />}</Cr>
    {f >= 146 && f < TAKE && <Hand x={hx} y={hy} open={0.8} sleeve="#FF8A2E" />}
    {f >= 106 && f < 114 && <Pow x={960} y={860} s={1.5 * (1 - (f - 106) / 8)} f={f} />}
    {f > 422 && [0, 1, 2, 3, 4].map((i) => { const v = ((f - 422 + i * 9) % 30) / 30; return <Heart key={i} x={960 + (i - 2) * 130} y={680 - v * 260} s={1.2 * Math.sin(v * Math.PI)} c={C[i]} />; })}
  </g>
  {/* and off he goes again, over the whole picture */}
  </g>; };

/** At the end the red one scribbles over everything, and when the scribble goes, it is the first picture again. */
const SCRIB = line(108, (t) => [588 + t * 760, 481 + Math.cos(t * 9 * Math.PI * 2) * 780]);
const Stub: React.FC<{ f: number }> = ({ f }) => { const a = Math.round(span(f, MESS, MESS + 6) * 108), b = Math.round(span(f, MESS + 6, MESS + 13) * 108), v = SCRIB.slice(b, Math.max(b, a) + 1); return <g><Tale f={f >= MESS + 6 ? 0 : f} />{f >= MESS && v.length > 1 && <g fill="none" strokeLinecap="round" strokeLinejoin="round">{([[RED, 176, 0], ["#FF5A6C", 60, 40]] as [string, number, number][]).map(([c, q, dx]) => <path key={c} d={"M" + v.map(([x, y]) => `${(x + dx).toFixed(0)} ${y.toFixed(0)}`).join("L")} stroke={c} strokeWidth={q} />)}</g>}</g>; };

export const STUBS: [string, React.FC, number][] = [["Stub-short", one(STUB_LEN, Stub, "stub"), STUB_LEN]];
