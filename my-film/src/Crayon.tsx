// WHITE: the white crayon draws on white paper and nobody sees it. Then the lights go out and the next sheet is black. No words.
import React from "react";
import { P, clamp, k, mix, pop, hit, wave } from "./kit";
import { Cut } from "./paper";
import { GOLD, INK } from "./mini";
import { Mug } from "./Minis6";
import { Heart, Legs } from "./Quiet";
import { Sign } from "./Love2";
import { Sky, ease, one } from "./Loops";
import { Spark, Tear, span } from "./Half2";

export const WHITE_LEN = 446; const N = 70;
export const line = (n: number, g: (t: number) => P): P[] => Array.from({ length: n + 1 }, (_, i) => g(i / n));
export const poly = (v: P[], n = N): P[] => line(n, (t) => { const q = t * (v.length - 1), i = Math.min(v.length - 2, Math.floor(q)), u = q - i; return [v[i][0] + (v[i + 1][0] - v[i][0]) * u, v[i][1] + (v[i + 1][1] - v[i][1]) * u]; });
export const smooth = (v: P[], n = 140): P[] => line(n, (t) => { const q = t * (v.length - 1), i = Math.min(v.length - 2, Math.floor(q)), u = q - i, at = (j: number) => v[Math.max(0, Math.min(v.length - 1, j))], [a, b, c, d] = [at(i - 1), at(i), at(i + 1), at(i + 2)]; return [0, 1].map((z) => 0.5 * (2 * b[z] + (c[z] - a[z]) * u + (2 * a[z] - 5 * b[z] + 4 * c[z] - d[z]) * u * u + (3 * b[z] - a[z] - 3 * c[z] + d[z]) * u * u * u)) as P; });
export const move = (v: P[], x: number, y: number, s = 1): P[] => v.map(([a, b]) => [x + a * s, y + b * s]);
export const heart = line(N, (t) => { const a = t * Math.PI * 2; return [16 * Math.sin(a) ** 3, -(13 * Math.cos(a) - 5 * Math.cos(2 * a) - 2 * Math.cos(3 * a) - Math.cos(4 * a))]; }), fish = line(N, (t) => { const a = t * Math.PI * 2 + 1.57; return [-(Math.cos(a) - Math.sin(a) ** 2 / 1.41), Math.cos(a) * Math.sin(a)]; });
const spiky = (n: number, q: number) => poly(Array.from({ length: n * 2 + 1 }, (_, i) => { const a = (i / n) * Math.PI - Math.PI / 2, r = i % 2 ? q : 1; return [Math.cos(a) * r, Math.sin(a) * r] as P; }), n * 14);
export const sun = spiky(10, 0.66), star = spiky(5, 0.45), moon = smooth([[0.3, -1], [-0.5, -0.8], [-0.95, 0], [-0.5, 0.8], [0.3, 1], [-0.12, 0.55], [-0.25, 0], [-0.12, -0.55], [0.3, -1]], 60);
export const whale = smooth([[-300, 60], [-320, -30], [-270, -130], [-130, -190], [40, -170], [170, -90], [270, -30], [340, -90], [330, -200], [410, -170], [440, -110], [500, -190], [520, -100], [450, -10], [380, 60], [240, 150], [60, 200], [-140, 190], [-260, 130], [-300, 60]]), smile = smooth([[-296, 70], [-220, 96], [-130, 60]], 20), eye = line(16, (t) => [-190 + Math.cos(t * 6.4) * 18, -20 + Math.sin(t * 6.4) * 18]);
const TWINKLE: [number, number, number][] = [[622, 262, 32], [1312, 118, 32], [612, 462, 28], [930, -22, 30], [1306, 452, 30], [1200, 520, 24]];
/** A crayon line, as far as it has been drawn. */
export const Draw: React.FC<{ v: P[]; u?: number; c: string; w?: number; glow?: boolean; fill?: string }> = ({ v, u = 1, c, w = 17, glow, fill = "none" }) => { const n = Math.floor(clamp(u) * (v.length - 1)); if (n < 1) return null; const d = "M" + v.slice(0, n + 1).map((q) => q.map((z) => z.toFixed(1)).join(" ")).join("L"); return <g fill={u >= 1 ? fill : "none"} strokeLinecap="round" strokeLinejoin="round">{glow && <path d={d} stroke={c} strokeWidth={w * 2.9} opacity={0.2} fill="none" />}<path d={d} stroke={c} strokeWidth={w} /><path d={d} stroke={mix(c, "#FFFFFF", 0.35)} strokeWidth={w * 0.3} strokeDasharray="22 15 7 19" fill="none" /></g>; };
const tip = (v: P[], u: number): P => v[Math.floor(clamp(u) * (v.length - 1))];
type Face = { look?: [number, number]; mouth?: number; open?: number; brow?: number; blink?: number; fear?: number };
/** A crayon with a face, standing on x, y. `len` 1 is new. */
export const Cr: React.FC<{ x: number; y: number; f: number; c: string; len?: number; rot?: number; go?: number; s?: number; face?: Face; medal?: boolean; children?: React.ReactNode }> = ({ x, y, f, c, len = 1, rot = 0, go = 0, s = 1, face, medal, children }) => { const B = 74 + 176 * len, white = c === "#FFFFFF", d = white ? "#B9CBE6" : mix(c, INK, 0.28), l = white ? "#DCE8F8" : mix(c, "#FFFFFF", 0.5); return <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
  <Legs f={f} go={go} c={INK} y={0} gap={56} /><Cut><path d={`M-54 ${-B + 4}L-20 ${-B - 74}Q0 ${-B - 88} 20 ${-B - 74}L54 ${-B + 4}Z`} fill={white ? "#F4F8FF" : mix(c, "#FFFFFF", 0.12)} stroke={l} strokeWidth={5} strokeLinejoin="round" /><path d={`M-62 0V${-B}H62V0Z`} fill={c} stroke={l} strokeWidth={6} strokeLinejoin="round" /><path d={`M-60 ${-B + 12}H60V${-B + 26}H-60ZM-60 -26H60V-12H-60Z`} fill={d} /></Cut>
  <Mug f={f} x={0} y={-B / 2 - 14 - clamp((0.4 - len) / 0.3) * 4} s={0.42 - clamp((0.4 - len) / 0.3) * 0.06} lid={white ? "#DCE8F8" : c} {...face} />{medal && <g transform={`translate(46 ${-B * 0.16})`}><path d="M-14 -30L0 0L14 -30" stroke="#FF3A5E" strokeWidth={11} fill="none" /><circle r={21} cy={8} fill={GOLD} stroke="#FFF3B0" strokeWidth={5} /></g>}{children}</g>; };

const FL = 912, REST = [640, 795, 960, 1125, 1280], COL = ["#F2354A", "#FFC62E", "#FFFFFF", "#2E7BF0", "#2FB85A"];
const RED = move(heart, 745, 150, 7.4), SUN = move(sun, 1180, 110, 108), FISH = move(fish, 965, 375, 118), STAR0 = move(star, 962, 160, 118), SCR = line(120, (t) => [660 + t * 600, 220 + Math.sin(t * 60) * 200]), NSTAR = move(star, 960, 210, 150), NMOON = move(moon, 760, 130, 120), W = move(whale, 905, 340, 0.7), WS = move(smile, 905, 340, 0.7), WE = move(eye, 905, 340, 0.7);
const DARK = 214, OWN = 292, WIDE = 334, ALIVE = 380;
/** Up to the sheet, draw, and back. from, start, end of drawing, home. */
const trip = (f: number, i: number, v: P[], a: number, b: number, c: number, d: number, len: number) => { const h = 74 + 176 * len + 82, u = span(f, b, c), up = ease(span(f, a, b)) * (1 - ease(span(f, c, d))), rot = Math.sin(f * 1.1) * 9 * (u > 0 && u < 1 ? 1 : 0) + (tip(v, u)[0] - 960) * 0.03 * up, r = (rot * Math.PI) / 180, [tx, ty] = tip(v, u); return { x: k(up, [0, 1], [REST[i], tx - h * Math.sin(r)]), y: k(up, [0, 1], [FL, ty + h * Math.cos(r)]) - Math.sin(Math.PI * (f < b ? span(f, a, b) : span(f, c, d))) * 60, rot, u, up }; };

const White: React.FC<{ f: number }> = ({ f }) => {
  const night = ease(span(f, DARK, DARK + 5)), fall = clamp((f - DARK - 8) / 22), wide = ease(span(f, WIDE, WIDE + 14)), alive = f >= ALIVE, len = k(f, [94, 176, OWN, ALIVE - 4], [1, 0.86, 0.86, 0.06]);
  const jump = (a: number, n = 16, h = 60) => (f >= a && f < a + n ? Math.sin(((f - a) / n) * Math.PI) * h : 0);
  const me = f < 84 ? null : f < 126 ? trip(f, 2, STAR0, 84, 94, 116, 126, len) : f >= 142 && f < 184 ? trip(f, 2, SCR, 142, 149, 174, 184, len) : null;
  const TOUR: [number, number, P[]][] = [[OWN, 306, NSTAR], [310, 322, NMOON], [324, 334, poly(TWINKLE.map(([x, y]) => [x, y] as P), 60)], [340, 372, W], [373, 376, WE], [377, ALIVE, WS]];
  let wx = REST[2], wy = FL, wr = 0; if (me) { wx = me.x; wy = me.y; wr = me.rot; }
  if (f >= OWN - 10) { const h = 74 + 176 * len + 82; let p: P = NSTAR[0]; for (let i = 0; i < TOUR.length; i++) { const [a, b, v] = TOUR[i]; if (f >= a) p = tip(v, (f - a) / (b - a)); if (f >= b && TOUR[i + 1] && f < TOUR[i + 1][0]) { const u = ease((f - b) / (TOUR[i + 1][0] - b)), e = v[v.length - 1], n = TOUR[i + 1][2][0]; p = [k(u, [0, 1], [e[0], n[0]]), k(u, [0, 1], [e[1], n[1]])]; } } const up = ease(span(f, OWN - 10, OWN)) * (1 - ease(span(f, ALIVE + 2, ALIVE + 16))); wr = Math.sin(f * 1.1) * 10 * (f >= OWN && f < ALIVE ? 1 : 0); wx = k(up, [0, 1], [REST[2], p[0]]); wy = k(up, [0, 1], [FL, p[1] + h]) - Math.sin(Math.PI * (f < OWN ? span(f, OWN - 10, OWN) : span(f, ALIVE + 2, ALIVE + 16))) * 70; }
  const sad = f >= 184 && f < 268, joy = f >= 398, wf: Face = f < 84 ? { look: [f < 26 ? -0.7 : f < 54 ? 0.7 : 0, -0.8], mouth: 1, open: 0 } : f < 116 ? { look: [0, -0.9], mouth: 1, open: 0 } : f < 130 ? { look: [0, -0.9], mouth: 0.8, brow: 0 } : f < 142 ? { look: [0, -0.8], mouth: -0.5, brow: -0.8 } : f < 174 ? { look: [0, -0.9], mouth: -0.4, brow: 1.1, blink: 0 } : sad ? { look: f > DARK + 10 ? [f < 250 ? -0.6 : 0.6, -0.6] : [0, 0.7], mouth: -0.8, brow: -1.1, blink: f < DARK ? 0.35 : 0 } : f < OWN - 12 ? { look: [0, 0], mouth: 0, brow: -0.6, blink: 0 } : f < ALIVE ? { look: [0, -0.9], mouth: 1, open: 0.6, blink: 0 } : { look: [0, joy ? 0 : -0.8], mouth: 1, open: 0.6, blink: f > 428 && f < 434 ? 1 : 0 };
  const pal = (i: number) => {
    const c = COL[i]; let x = REST[i], y = FL, rot = 0, go = 0; const far = Math.sign(960 - x);
    let face: Face = { look: [far * 0.4, -0.9], mouth: 0.7 };
    const t = f < 184 ? (i === 0 ? trip(f, 0, RED, -20, -9, 16, 26, 1) : i === 1 ? trip(f, 1, SUN, 20, 28, 46, 54, 1) : i === 3 ? trip(f, 3, FISH, 48, 56, 74, 82, 1) : null) : i === 0 ? trip(f, 0, move(heart, 780, 190, 7), 232, 238, 247, 254, 1) : i === 3 ? trip(f, 3, move(fish, 1130, 200, 110), 246, 252, 261, 268, 1) : null;
    if (t && t.up > 0) { x = t.x; y = t.y; rot = t.rot; face = { look: [0, -0.9], mouth: 1, open: f < 184 ? 0.6 : 0 }; }
    else if (f < 84) { y -= jump(17 + i, 14, 46) + jump(47 + i, 14, 46) + jump(75 + i, 14, 46); }
    else if (f >= 118 && f < 140) face = { look: f < 128 ? [far * 0.3, -0.9] : [far, 0.1], mouth: -0.1, brow: -0.5 };
    else if (f >= 176 && f < DARK) { face = { look: [far * -0.9, -0.3], mouth: 0.1, blink: 0.45 }; }
    else if (f >= DARK && f < 268) face = { look: f < 232 ? [0, -0.6] : [f < 250 ? (640 - x) / 700 : (1130 - x) / 700, -0.7], mouth: -0.5, brow: -0.8, blink: 0 };
    else if (f >= 268 && f < OWN - 4) face = { look: [far, 0.1], mouth: 0.1, brow: -0.3, blink: 0 };
    else if (f >= OWN - 4 && f < ALIVE) { face = { look: [clamp((wx - x) / 300, -1, 1), -0.9], mouth: 0.9, open: 0.6, brow: -0.7, blink: 0 }; y -= jump(OWN + 4 + i * 2, 14, 40); }
    else if (f >= ALIVE) { face = { look: f < 398 ? [0, -0.9] : [far, 0.3], mouth: 1, open: 0.6, blink: 0 }; y -= Math.abs(Math.sin((f - ALIVE) / 5.5 + i * 0.7)) * 46; rot = far * 5 * span(f, 398, 408); }
    if (f >= 250 && f < 258 && i === 0) face = { look: [0, -0.9], mouth: -0.6, brow: -0.6 };
    return <Cr key={i} x={x} y={y} rot={rot} go={go} f={f + i * 17} c={c} face={face} />; };
  const wall = mix("#22B8A8", "#141A3E", night), sway = Math.sin((f - ALIVE) / 16), W2 = alive ? `translate(${sway * 26} ${Math.sin((f - ALIVE) / 11) * 20 - 20}) rotate(${sway * 4} 905 340)` : undefined;
  return <g><Sky c={wall} />{f < WIDE + 14 && <g opacity={0.16}>{[0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={440 + i * 160} y={-900} width={80} height={2000} fill="#FFFFFF" />)}</g>}
    {/* the black sheet under the white one */}
    {f >= DARK - 2 && <g filter="url(#sheet)"><path d={`M${k(wide, [0, 1], [596, -300])} ${k(wide, [0, 1], [-66, -900])}H${k(wide, [0, 1], [1326, 2300])}V${k(wide, [0, 1], [500, 1000])}H${k(wide, [0, 1], [596, -300])}Z`} fill="#0B0E22" /></g>}
    {f >= DARK - 2 && f < OWN && <g><Draw v={move(heart, 780, 190, 7)} u={span(f, 238, 247)} c="#241019" /><Draw v={move(fish, 1130, 200, 110)} u={span(f, 252, 261)} c="#0F1634" /></g>}
    {f >= OWN && <g>{f >= ALIVE - 34 && Array.from({ length: 46 }, (_, i) => { const x = 560 + ((i * 263) % 810), y = -220 + ((i * 181) % 900), o = clamp((f - ALIVE + 34 - i * 0.5) / 8); return <circle key={i} cx={x} cy={y} r={(3 + (i % 4) * 1.6) * (0.75 + 0.25 * Math.sin(f / 6 + i))} fill="#FFFFFF" opacity={o * 0.9} />; })}
      <g transform={`translate(${k(wide, [0, 1], [0, 210])} ${k(wide, [0, 1], [0, -200])}) translate(960 210) scale(${k(wide, [0, 1], [1, 0.62]) * (1 + 0.16 * hit(f, 306, 8))}) translate(-960 -210)`}><Draw v={NSTAR} u={(f - OWN) / 14} c="#FFFFFF" glow fill="#FFFFFF22" /></g>
      <g transform={`translate(${k(wide, [0, 1], [0, -70])} ${k(wide, [0, 1], [0, -172])})`}><Draw v={NMOON} u={(f - 310) / 12} c="#FFFFFF" glow fill="#FFFFFF33" /></g>
      {TWINKLE.map(([x, y, r], i) => f > 324 + i * 2 && <Draw key={i} v={move(star, x, y, r * pop(f, 324 + i * 2))} c="#FFFFFF" w={8} glow fill="#FFFFFF" />)}
      <g transform={W2}><Draw v={W} u={(f - 340) / 32} c="#FFFFFF" w={19} glow fill={alive ? "#FFFFFF2E" : "none"} /><Draw v={WE} u={(f - 373) / 3} c="#FFFFFF" w={15} fill="#FFFFFF" /><Draw v={WS} u={(f - 377) / 3} c="#FFFFFF" w={13} />{alive && [-1, 0, 1].map((q) => <path key={q} d={`M${842 + q * 12} ${182}q${q * 40} ${-70 - 20 * Math.sin(f / 4 + q)} ${q * 90} ${-50 + 20 * Math.abs(q)}`} stroke="#FFFFFF" strokeWidth={12} fill="none" strokeLinecap="round" />)}</g></g>}
    {/* the white sheet, with everything they made */}
    {fall < 1 && <g transform={`translate(${fall * 260 + Math.sin(fall * 9) * 60 * fall} ${fall * fall * 1700}) rotate(${fall * 58} 960 200)`}><g filter="url(#sheet)"><path d="M590 -72H1330V506H590Z" fill={mix("#FFFFFF", "#8088A8", night * 0.5)} /></g>
      <Draw v={RED} u={(f + 9) / 25} c={COL[0]} w={21} fill="#F2354A40" /><Draw v={SUN} u={(f - 28) / 18} c={COL[1]} w={21} fill="#FFC62E50" /><Draw v={FISH} u={(f - 56) / 18} c={COL[3]} w={21} fill="#2E7BF040" />
      <g opacity={0.3 + 0.7 * night}><Draw v={STAR0} u={(f - 94) / 22} c="#F5F7FB" w={19} /></g></g>}
    {f < DARK + 8 && [[620, -44], [1300, -44]].map(([x, y]) => <Cut key={x} t={`translate(${x} ${y})`}><circle r={17} fill="#FF4A5E" stroke="#FFB0B8" strokeWidth={4} /></Cut>)}
    <g filter="url(#sheet)"><path d={`M-300 ${FL + 40}Q960 ${FL + 28} 2300 ${FL + 40}V2300H-300Z`} fill={mix("#E89A4A", "#2A1E48", night)} /></g>
    {[0, 1, 3, 4].map(pal)}
    {f < 141 && <Sign f={f} at={122} t="x" x={960} y={500} />}{f >= 247 && f < 256 && <Sign f={f} at={247} t="x" x={780} y={190} />}{f >= 261 && f < 270 && <Sign f={f} at={261} t="x" x={1130} y={200} />}
    <Cr x={wx} y={wy - (joy ? Math.abs(Math.sin((f - 398) / 5)) * 60 : 0)} rot={wr} f={f} c="#FFFFFF" len={len} s={joy ? 1 + 0.22 * ease(span(f, 398, 408)) : 1} medal={joy} face={wf}>{sad && f < DARK + 30 && <Tear f={f} x={30} y={-116} />}{f >= 148 && f < 174 && [0, 1, 2].map((i) => <circle key={i} cx={(i - 1) * 90} cy={-230 - ((f * 9 + i * 40) % 70)} r={9} fill="#7FD8FF" />)}</Cr>
    {f >= 180 && f < 200 && <Sign f={f} at={180} t="x" x={960} y={500} />}{f >= 270 && f < OWN - 8 && <Sign f={f} at={270} t="?" x={960} y={490} c="#2E7BF0" />}
    {f >= OWN + 14 && f < OWN + 26 && [0, 1, 2, 3, 4, 5].map((i) => { const u = (f - OWN - 14) / 12, a = i * 1.05; return <Spark key={i} x={960 + Math.cos(a) * (150 + u * 220)} y={210 + Math.sin(a) * (150 + u * 220)} s={1.5 * (1 - u)} c="#FFFFFF" />; })}
    {f >= ALIVE && f < ALIVE + 12 && <circle cx={905} cy={340} r={(f - ALIVE) * 80} fill="none" stroke="#FFFFFF" strokeWidth={30 * (1 - (f - ALIVE) / 12)} />}
    {joy && [0, 1, 2, 3, 4].map((i) => { const u = ((f - 398 + i * 11) % 48) / 48; return <Heart key={i} x={960 + (i - 2) * 90 + wave(f, 40, i * 0.2) * 16} y={660 - u * 260} s={1.3 * Math.sin(u * Math.PI)} c={["#F2354A", "#FFC62E", "#FFFFFF", "#2E7BF0", "#2FB85A"][i]} />; })}
  </g>; };

export const CRAYON: [string, React.FC, number][] = [["White-short", one(WHITE_LEN, White, "white"), WHITE_LEN]];
