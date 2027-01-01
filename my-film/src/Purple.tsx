// PURPLE: somebody drew on the yellow one and the green one, in a colour that nobody here has. Look between the red one and the blue one. No words.
import React from "react";
import { P, clamp, k, mix, pop, hit, wave } from "./kit";
import { Cut } from "./paper";
import { INK } from "./mini";
import { Heart } from "./Quiet";
import { Sign } from "./Love2";
import { Pow } from "./Blocks2";
import { Sky, ease, one } from "./Loops";
import { Spark, span } from "./Half2";
import { Cr, Draw, heart, line, move, smooth, star } from "./Crayon";

export const PURPLE_LEN = 460;
type Face = { look?: [number, number]; mouth?: number; open?: number; brow?: number; blink?: number; fear?: number };
const PEEK = 16, REW = 48, NIGHT = 66, WAKE1 = 72, TIP = 88, CROSS = 104, WOW = 128, TOG = 148, MORE = 184, KISS = 214, BABY = 226, RUN = 246, STACHE = 262, GLASS = 282, LIGHT = 304, SEE = 312, ANGRY = 336, TEST = 344, NOBODY = 394;
const FL = 912, X = [662, 878, 1042, 1262], Y = "#FFC62E", R = "#F2354A", B = "#2E7BF0", G = "#2FB85A", V = "#9A3FE0";
const H = 74 + 176 + 82;
const at = (v: P[], u: number): P => v[Math.floor(clamp(u) * (v.length - 1))];
const BIG = move(heart, 960, 205, 8.6), STAR = move(star, 1236, 40, 62), FLOWER = line(120, (t) => { const a = (t / 0.8) * Math.PI * 2, r = 42 + 20 * Math.abs(Math.sin(a * 2.5)); return t > 0.8 ? [686 + Math.sin(t * 40) * 4, 340 + ((t - 0.8) / 0.2) * 54] : [686 + Math.sin(a) * r, 300 + Math.cos(a) * r]; });
const FLY = smooth([[1236, 330], [1196, 262], [1150, 268], [1160, 326], [1236, 336], [1172, 352], [1180, 404], [1222, 392], [1236, 340], [1250, 392], [1292, 404], [1300, 352], [1236, 336], [1312, 326], [1322, 268], [1276, 262], [1236, 330]], 120);
const SCRIB = line(260, (t) => [600 + t * 720 + Math.sin(t * 100) * 26, 552 + Math.cos(t * 100) * 26]);
const RL = line(50, (t) => [640 + t * 352, 360 - Math.sin(t * 1.5) * 190]), BL = line(50, (t) => [1290 - t * 352, 360 - Math.sin(t * 1.5) * 190]), TESTS = [0, 1, 2, 3].map((i) => line(40, (t) => [640 + i * 180 + t * 104, 466 + Math.sin(t * 19) * 15] as P));
const Grapes: React.FC<{ u: number; c: string }> = ({ u, c }) => <g>{[[650, 20], [692, 20], [734, 20], [671, 58], [713, 58], [692, 96]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={20 * clamp(u * 6 - i)} fill={c + "60"} stroke={c} strokeWidth={10} />)}{u >= 1 && <path d="M692 0Q690 -26 712 -38" stroke={c} strokeWidth={11} fill="none" strokeLinecap="round" />}</g>;
/** Where a crayon stands when its tip is at p and it leans by rot degrees. */
const tipAt = (p: P, rot: number): [number, number, number] => [p[0] - H * Math.sin((rot * Math.PI) / 180), p[1] + H * Math.cos((rot * Math.PI) / 180), rot];
const mixAt = (a: [number, number, number], b: [number, number, number], u: number, up = 0): [number, number, number] => [a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - Math.sin(u * Math.PI) * up, a[2] + (b[2] - a[2]) * u];
const STOPS: [number, P][] = [[MORE, BIG[0]], [MORE + 7, STAR[10]], [MORE + 14, [1236, 330]], [MORE + 21, [692, 40]], [MORE + 27, [686, 300]], [KISS - 2, [960, 400]]];
const SHELL = "#FFF9EC";

const Tale: React.FC<{ f: number }> = ({ f }) => {
  const night = f < REW ? 0 : f < LIGHT ? ease(span(f, REW + 2, NIGHT)) : 1 - span(f, LIGHT, LIGHT + 3), past = f >= NIGHT && f < LIGHT, back = f >= REW && f < NIGHT ? span(f, REW, NIGHT - 3) : 0, show = (a: number, b: number) => (f < NIGHT ? clamp(1 - back * 1.5 + 0.2) * (back > 0.8 ? 0 : 1) : span(f, a, b));
  const purple = mix(V, "#B45CFF", night * 0.5), stache = f < NIGHT ? back < 0.5 : f >= STACHE, glass = f < NIGHT ? back < 0.3 : f >= GLASS, tests = f < NIGHT ? back < 0.15 : f >= TEST;
  // the two of them
  const sneak = (i: 1 | 2): { p: [number, number, number]; go: number; face: Face } => { const s = i === 1 ? -1 : 1, rest: [number, number, number] = [X[i], FL, 0], lean = -s * 15, L = i === 1 ? RL : BL, far: [number, number] = [-s * 0.9, 0];
    if (f < REW) { const wh = wave(f, 30) * 4; return { p: [X[i], FL - Math.abs(wave(f, 15)) * 6, s * (f > PEEK && f < 42 ? 5 * ease(span(f, PEEK, PEEK + 5)) * (1 - ease(span(f, 38, 42))) : 0) + wh * 0], go: 0, face: { look: [s * 0.8, -0.8], mouth: 0, open: 0.16, brow: 0.2, blink: 0 } }; }
    if (f < NIGHT) return { p: rest, go: 0, face: { look: [Math.sin(f * 1.2), Math.cos(f * 1.2)], mouth: 0, open: 0.3, blink: 0 } };
    if (f < WAKE1) return { p: rest, go: 0, face: { mouth: 0.4, blink: 1 } };
    if (f < TIP) { const mine = i === 2 ? f < 80 : f >= 80; return { p: [X[i], FL, (i === 2 ? -5 : 5) * (mine ? 1 : 0)], go: 0, face: mine ? { look: far, mouth: 0.8, blink: 0 } : { look: [-far[0] * 0.3, -0.7], mouth: 0.9, blink: 0.2 } }; }
    if (f < CROSS) { const u = ease(span(f, TIP, CROSS)); return { p: mixAt(rest, tipAt(L[0], lean * -0.4), u, 50), go: 1, face: { look: [0, -0.9], mouth: 0.6, blink: 0 } }; }
    if (f < WOW) { const u = span(f, CROSS, WOW - 2); return { p: tipAt(at(L, u), -lean * 0.4 * (1 - u) + lean * -1 * 0 + (i === 1 ? 15 : -15) * u + Math.sin(f) * 4), go: 0, face: { look: [-s * 0.5, -0.9], mouth: 1, open: 0.3, blink: 0 } }; }
    const near = (p: P, j = 0): [number, number, number] => { const q = tipAt([p[0] + s * 6, p[1]], (i === 1 ? 15 : -15) + j), m = clamp(p[0], 742, 1178) - p[0]; return [q[0] + m, q[1], q[2]]; };
    if (f < TOG) { const u = ease(span(f, WOW, WOW + 6)); return { p: mixAt(near(at(L, 1)), near([960 + s * 90, 300]), u), go: 0, face: f < WOW + 10 ? { look: [-s * 0.3, -0.9], mouth: 0, open: 0.7, brow: -0.9, blink: 0 } : { look: far, mouth: 1, open: 0.3, blink: 0 } }; }
    if (f < MORE) { const u = span(f, TOG + 5, MORE - 3); return { p: mixAt(near([960 + s * 90, 300]), near(at(BIG, u), Math.sin(f * 1.1) * 3), ease(span(f, TOG, TOG + 5))), go: 0, face: { look: u > 0 ? far : [0, -0.9], mouth: 1, open: 0.4, blink: 0 } }; }
    if (f < KISS) { let j = 0; while (j < STOPS.length - 2 && f >= STOPS[j + 1][0]) j++; const u = ease(span(f, STOPS[j][0], STOPS[j + 1][0])); return { p: mixAt(near(STOPS[j][1]), near(STOPS[j + 1][1]), u, 40), go: 0, face: { look: far, mouth: 1, open: 0.8, blink: 0 } }; }
    if (f < BABY) { const u = ease(span(f, KISS - 2, KISS + 7)), c = hit(f, KISS + 8, 6); return { p: mixAt(near([960, 400]), [960 + s * 128, FL, -s * 8], u, 30), go: 0, face: { mouth: 0.8, blink: 1, brow: c } }; }
    if (f < RUN) return { p: [960 + s * (128 + 50 * ease(span(f, BABY, BABY + 5))), FL, 0], go: 0, face: f < BABY + 9 ? { look: [-s * 0.8, 0.7], mouth: 0, open: 0.8, brow: -1, blink: 0 } : { look: [-s * 0.8, 0.8], mouth: 1, open: 0.5, blink: 0 } };
    if (f < LIGHT + 2) { const g = f - 7 - (i === 2 ? 5 : 0), x = runX(g); return { p: [f < RUN + 6 ? k(f, [RUN, RUN + 6], [960 + s * 178, x + s * 40]) : f > LIGHT - 8 ? k(ease(span(f, LIGHT - 8, LIGHT + 1)), [0, 1], [x, X[i]]) : x + s * 40, FL - Math.abs(Math.sin(f / 2.2 + i)) * 40, clamp((runX(f) - x) / 30, -1, 1) * 9], go: 1.6, face: { look: [clamp((runX(f) - x) / 60, -1, 1), 0.3], mouth: -0.6, open: 0.9, brow: -1.1, blink: 0, fear: 0.5 } }; }
    const stiff: Face = f < LIGHT + 12 ? { look: [0, 0], mouth: 0, open: 0, brow: -1, blink: 0, fear: 0.7 } : { look: [f < TEST ? s * 0.9 : s * 0.8, f < TEST ? 0 : -0.8], mouth: 0, open: f > NOBODY ? 0.16 : 0, brow: f > NOBODY ? 0.2 : -0.5, blink: 0 };
    const t = TEST + (i === 1 ? 24 : 36), tu = span(f, t + 3, t + 9), up = ease(span(f, t, t + 3)) * (1 - ease(span(f, t + 9, t + 12)));
    return { p: up > 0 ? mixAt(rest, tipAt(at(TESTS[i], tu), 0), up) : [X[i], FL - (f > NOBODY + 10 ? Math.abs(wave(f - PURPLE_LEN, 15)) * 6 : 0), f > 404 && f < 440 ? s * 5 * ease(span(f, 404, 409)) * (1 - ease(span(f, 434, 440))) : 0], go: 0, face: up > 0 ? { look: [0, -0.9], mouth: 0.2, open: 0.3, brow: -0.8, blink: 0 } : stiff }; };
  const pal = (i: 0 | 3): { p: [number, number, number]; face: Face } => { const s = i ? 1 : -1, rest: [number, number, number] = [X[i], FL, 0], other: [number, number] = [-s * 0.95, 0];
    if (f < REW) return { p: [X[i], FL - hit(f, i ? 24 : 6, 9) * 24, 0], face: f < (i ? 14 : 20) ? { look: [-s * 0.5, -0.9], mouth: -0.6, brow: 1, blink: 0 } : f < 34 ? { look: other, mouth: -0.5, open: 0.5, brow: 1.2, blink: 0 } : { look: [-s * 0.5, -0.9], mouth: -0.6, brow: 1, blink: 0 } };
    if (f < NIGHT) return { p: rest, face: { look: [Math.sin(f * 1.2), Math.cos(f * 1.2)], mouth: 0, open: 0.3, blink: 0 } };
    if (f < LIGHT + 1) { const poke = hit(f, i ? GLASS : STACHE, 8); return { p: [X[i], FL - poke * 16, s * poke * 7], face: { mouth: 0.3, open: 0.12 + 0.12 * wave(f, 34), blink: 1 } }; }
    if (f < SEE) return { p: rest, face: { look: [0, 0], mouth: 0, open: 0.3, blink: f < LIGHT + 4 ? 0.5 : 0 } };
    if (f < ANGRY) return { p: [X[i], FL - Math.abs(Math.sin(f / 2.4 + i)) * 26, s * 5], face: f < SEE + 6 ? { look: other, mouth: 0, open: 0.5, brow: -0.8, blink: 0 } : { look: other, mouth: 1, open: 0.9, blink: f % 8 < 4 ? 1 : 0 } };
    if (f < TEST) return { p: rest, face: { look: [0, 0.6], mouth: -0.5, open: 0.5, brow: -0.6, blink: 0 } };
    const t = TEST + (i ? 12 : 0), tu = span(f, t + 3, t + 9), up = ease(span(f, t, t + 3)) * (1 - ease(span(f, t + 9, t + 12))); if (up > 0) return { p: mixAt(rest, tipAt(at(TESTS[i], tu), 0), up), face: { look: [0, -0.9], mouth: -0.4, brow: 1, blink: 0 } };
    return { p: rest, face: f < NOBODY ? { look: [f < TEST + 24 ? 0 : -s * 0.8, -0.6], mouth: -0.4, brow: 1, blink: 0.1 } : f < 440 ? { look: f < 416 ? other : [s * 0.5, -0.5], mouth: -0.3, open: f < 404 ? 0.4 : 0, brow: f < 416 ? -0.9 : 0.2, blink: 0 } : { look: [-s * 0.5, -0.9], mouth: -0.6, brow: 1, blink: 0 } }; };
  const a = sneak(1), b = sneak(2), p0 = pal(0), p3 = pal(3), stars = f >= NIGHT - 8 && f < LIGHT + 1, hue = Math.min(1, span(f, WOW, WOW + 8));
  // the small one
  let baby: [number, number, number] | null = null, bf: Face = { mouth: 1, open: 0.5, blink: 0 }, bs = 0.66, front = false;
  if (f < REW && back === 0) { const u = ease(span(f, PEEK, PEEK + 6)) * (1 - ease(span(f, 37, 42))); baby = [960, FL - u * 196, u * wave(f, 9) * 4]; bf = { look: [f < 28 ? -0.6 : 0, 0], mouth: 1, open: f > 28 ? 0.6 : 0, blink: f > 31 && f < 34 ? 1 : 0 }; }
  else if (f >= BABY && f < LIGHT + 4) { front = f < LIGHT - 1; bs = 0.66 * clamp(pop(f, BABY), 0, 1.2); baby = f < RUN ? [960, FL - Math.abs(wave(f, 9)) * 26 * span(f, BABY + 8, BABY + 12), 0] : [runX(f), FL - Math.abs(Math.sin(f / 2)) * 34 - (hit(f, STACHE - 4, 10) + hit(f, GLASS - 4, 10)) * 150, clamp((runX(f + 1) - runX(f)) / 6, -1, 1) * 12]; bf = f < RUN ? { look: [f < BABY + 9 ? 0 : f < BABY + 14 ? -0.8 : 0.8, -0.6], mouth: 1, open: f < BABY + 8 ? 0 : 0.5, blink: 0 } : { mouth: 1, open: 1, blink: 0, brow: 0.5 }; }
  else if (f >= LIGHT + 4) { const u = ease(span(f, 404, 410)) * (1 - ease(span(f, 434, 440))); baby = [960, FL - u * 196, u * wave(f, 9) * 4]; bf = { look: [0, 0], mouth: 1, open: u > 0.5 ? 0.6 : 0, blink: f > 420 && f < 424 ? 1 : 0 }; }
  const Baby = baby && <Cr x={baby[0]} y={baby[1]} rot={baby[2]} f={f} c={V} len={0.02} s={bs} go={f >= RUN && f < LIGHT ? 2 : 0} face={bf} />;
  const dim = night * 0.5, bow = <g transform="translate(0 -262)"><Cut><path d="M0 0L-52 -28V28ZM0 0L52 -28V28Z" fill="#FFD0E0" stroke="#FF8AB0" strokeWidth={6} strokeLinejoin="round" /><circle r={13} fill="#FF6A9A" /></Cut></g>;
  const Pal: React.FC<{ i: 0 | 3 }> = ({ i }) => { const { p, face } = i ? p3 : p0; return <Cr x={p[0]} y={p[1]} rot={p[2]} f={f + i * 17} c={mix(i ? G : Y, "#1A2050", dim)} face={face}>{i === 0 && stache && <path d="M0 -112Q-18 -128 -36 -114Q-50 -104 -54 -120M0 -112Q18 -128 36 -114Q50 -104 54 -120" stroke={V} strokeWidth={15} fill="none" strokeLinecap="round" strokeLinejoin="round" />}{i === 3 && glass && <g stroke={V} strokeWidth={8} fill="none" strokeLinecap="round" strokeLinejoin="round"><circle cx={-31} cy={-141} r={30} /><circle cx={31} cy={-141} r={30} /><path d="M-13 -88L0 -58L13 -88Z" fill={V} /></g>}</Cr>; };
  const io = (a: number, b: number, n = 8) => ease(span(f, a, a + n)) * (1 - ease(span(f, b - n, b))), zoom = 1 + 0.17 * (io(PEEK, 46) + io(404, 446)) + 0.13 * io(BABY, LIGHT + 2) + 0.12 * io(WOW - 4, TOG + 6);
  return <g transform={`translate(${hit(f, LIGHT, 7) * wave(f, 3) * 9} 0) translate(960 ${past && f < TOG + 8 ? 300 : 840}) scale(${zoom}) translate(-960 ${past && f < TOG + 8 ? -300 : -840})`}><Sky c={mix("#FF9E5A", "#1C2460", night)} />{Array.from({ length: 40 }, (_, i) => <circle key={i} cx={460 + (i % 8) * 140 + (Math.floor(i / 8) % 2) * 70} cy={-300 + Math.floor(i / 8) * 250} r={26} fill={mix("#FFB070", "#28327A", night)} />)}
    {stars && <g opacity={night}><Cut t="translate(1240 -140)"><path d="M26 -56A60 60 0 1 0 54 34A50 50 0 0 1 26 -56Z" fill="#FFF0B0" /></Cut>{[[640, -150], [780, -120], [1020, -160]].map(([x, y], i) => <Spark key={i} x={x} y={y} s={0.6 + 0.3 * wave(f, 30, i / 3)} c="#FFF6C0" />)}</g>}
    <g filter="url(#sheet)"><path d="M586 -72H1334V506H586Z" fill={mix(SHELL, "#AEB8EA", night)} /></g>{[[616, -44], [1304, -44]].map(([x, y]) => <Cut key={x} t={`translate(${x} ${y})`}><circle r={17} fill="#2FC8B8" stroke="#B0F4EC" strokeWidth={4} /></Cut>)}
    <Draw v={SCRIB} u={f < NIGHT ? 1 - back : span(f, RUN, LIGHT - 2)} c={purple} w={13} />
    {past && f < TOG + 14 && <g opacity={1 - span(f, TOG + 4, TOG + 14)}><Draw v={RL} u={span(f, CROSS, WOW - 2)} c={mix(R, V, hue)} w={22} /><Draw v={BL} u={span(f, CROSS, WOW - 2)} c={mix(B, V, hue)} w={22} /></g>}
    <Draw v={BIG} u={show(TOG + 5, MORE - 3)} c={purple} w={25} fill={purple + "50"} /><Draw v={STAR} u={show(MORE + 5, MORE + 10)} c={purple} w={14} fill={purple + "50"} /><Draw v={FLY} u={show(MORE + 12, MORE + 18)} c={purple} w={13} fill={purple + "50"} /><Grapes u={show(MORE + 19, MORE + 24)} c={purple} /><Draw v={FLOWER} u={show(MORE + 25, MORE + 30)} c={purple} w={13} fill={purple + "50"} />
    {tests && TESTS.map((v, i) => { const t = TEST + [0, 24, 36, 12][i]; return <Draw key={i} v={v} u={f < NIGHT ? 1 : span(f, t + 3, t + 9)} c={[Y, R, B, G][i]} w={17} />; })}
    <g filter="url(#sheet)"><path d={`M380 ${FL + 36}Q960 ${FL + 24} 1540 ${FL + 36}V2300H380Z`} fill={mix("#3AC0A8", "#1A4A6A", night)} /></g>
    <Pal i={0} /><Pal i={3} />{past && f < SEE && [0, 3].map((i) => [0, 1].map((j) => { const u = ((f + j * 22 + i * 6) % 44) / 44; return <text key={`${i}${j}`} x={X[i] + 50 + u * 40} y={FL - 330 - u * 90} fontSize={58} fontWeight={700} fontFamily="Comic Neue" fill="#FFFFFF" opacity={Math.sin(u * Math.PI)}>z</text>; }))}
    {!front && Baby}
    <Cr x={b.p[0]} y={b.p[1]} rot={b.p[2]} go={b.go} f={f + 9} c={B} face={b.face} /><Cr x={a.p[0]} y={a.p[1]} rot={a.p[2]} go={a.go} f={f} c={R} face={a.face}>{bow}</Cr>{front && Baby}
    {(f < REW || f > NOBODY + 14) && [0, 1, 2, 3].map((i) => { const u = (((f < REW ? f : f - PURPLE_LEN) + 480 + i * 12) % 48) / 48, s = i % 2 ? 1 : -1; return <g key={i} transform={`translate(${960 + s * (150 + u * 40)} ${FL - 300 - u * 110}) scale(${0.9 * Math.sin(u * Math.PI) + 0.001})`}><ellipse cx={-8} cy={20} rx={14} ry={11} fill={INK} /><path d="M4 20V-26L26 -16" stroke={INK} strokeWidth={8} fill="none" strokeLinecap="round" /></g>; })}
    {f >= WOW - 2 && f < WOW + 7 && <Pow x={965} y={180} s={1.5 * (1 - (f - WOW + 2) / 10)} f={f} />}{f >= WOW && f < TOG + 4 && <circle cx={965} cy={178} r={54 * clamp(pop(f, WOW), 0, 1.1) * (1 - span(f, TOG, TOG + 4))} fill={purple} />}{f >= WOW + 8 && f < BABY && [0, 1, 2].map((i) => { const u = ((f - WOW + i * 11) % 34) / 34, m = (a.p[0] + b.p[0]) / 2, y = Math.min(a.p[1], b.p[1]) - 260; return <Heart key={i} x={m + (i - 1) * 110} y={y - u * 130} s={0.9 * Math.sin(u * Math.PI)} c={[R, V, B][i]} />; })}
    {f >= KISS + 8 && f < BABY + 8 && <Pow x={960} y={FL - 150} s={1.5 * (1 - (f - KISS - 8) / 13)} f={f} />}{f >= BABY && f < RUN && [0, 1, 2, 3, 4, 5].map((i) => <Spark key={i} x={960 + Math.cos(i * 1.05) * (90 + (f - BABY) * 6)} y={FL - 60 + Math.sin(i * 1.05) * (90 + (f - BABY) * 5)} s={1.2 * (1 - (f - BABY) / 20)} c="#FFF0A0" />)}
    {f >= LIGHT && f < LIGHT + 4 && <rect x={300} y={-900} width={1400} height={2900} fill="#FFFFFF" opacity={0.8 * (1 - (f - LIGHT) / 4)} />}
    {f >= NOBODY && f < 436 && <><Sign f={f} at={NOBODY} t="?" x={726} y={470} c={V} /><Sign f={f} at={NOBODY + 4} t="?" x={1196} y={470} c={V} /></>}
    {back > 0 && back < 1 && <g transform="translate(960 220)"><Cut><circle r={150} fill="#FFFFFF" stroke={V} strokeWidth={22} /></Cut>{[0, 1, 2, 3].map((i) => <path key={i} d="M0 -122V-98" stroke={INK} strokeWidth={12} strokeLinecap="round" transform={`rotate(${i * 90})`} />)}<path d="M0 0V-94" stroke={INK} strokeWidth={14} strokeLinecap="round" transform={`rotate(${-back * 1440})`} /><path d="M0 0V-62" stroke={V} strokeWidth={17} strokeLinecap="round" transform={`rotate(${-back * 300})`} /><circle r={13} fill={INK} /></g>}</g>; };
/** The small one's way: to the yellow one, to the green one, home. */
const runX = (f: number) => k(f, [RUN, STACHE - 2, STACHE + 3, GLASS - 2, GLASS + 3, LIGHT - 1], [960, 770, 770, 1160, 1160, 960]);

export const PURPLES: [string, React.FC, number][] = [["Purple-short", one(PURPLE_LEN, Tale, "purple"), PURPLE_LEN]];
