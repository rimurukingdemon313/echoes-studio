// LIQUID: a cat comes out of the tap and goes round the kitchen: glass, teapot, bath, drain, pipe, tap. The end is the beginning. No words.
import React from "react";
import { clamp, k, hit } from "./kit";
import { Cut } from "./paper";
import { GOLD, INK } from "./mini";
import { Mug } from "./Minis6";
import { Sky, ease, one } from "./Loops";
import { span } from "./Half2";

export const LIQ_LEN = 360; const CAT = "#F58A2A", DARK = "#D2640E", LIGHT = "#FFC080", FL = 1010;
type KF = [number, number, number, number]; // frame, x, y, size of the face
const WAY: KF[] = [[-26, 800, 70, 0.2], [-12, 800, 300, 0.32], [0, 800, 322, 0.48], [36, 800, 240, 0.6], [72, 800, 240, 0.6], [86, 935, 288, 0.54], [98, 1075, 335, 0.4], [110, 1130, 500, 0.32], [118, 1130, 600, 0.5], [127, 1130, 506, 0.58], [146, 1130, 506, 0.58], [153, 1100, 610, 0.4], [162, 884, 652, 0.2], [174, 850, 800, 0.26], [194, 920, 806, 0.86], [240, 920, 806, 0.86], [252, 860, 880, 0.6], [264, 790, 940, 0.36], [270, 760, 985, 0.28]];
const PIPE = [[760, 985], [760, 1045], [622, 1045], [622, -20], [800, -20], [800, 70]], PLEN = 60 + 138 + 1065 + 178 + 90, SPEED = PLEN / 64;
const along = (d: number) => { let r = clamp(d / PLEN) * PLEN; for (let i = 1; i < PIPE.length; i++) { const [a, b] = [PIPE[i - 1], PIPE[i]], l = Math.abs(b[0] - a[0]) + Math.abs(b[1] - a[1]); if (r <= l) return [a[0] + (b[0] - a[0]) * (r / l), a[1] + (b[1] - a[1]) * (r / l)]; r -= l; } return PIPE[5]; };
const PD = "M" + PIPE.map((p) => p.join(" ")).join("L");
/** Where the face is, at any frame of the round. */
const where = (a: number, f: number) => { if (f >= 270 && f < 334) { const [x, y] = along((f - 270) * SPEED); return { x, y, s: k((f - 270) / 64, [0, 1], [0.28, 0.26]) }; } const t = f < 200 ? a : f >= 334 ? a : f; let i = 1; while (i < WAY.length - 1 && WAY[i][0] < t) i++; const [p, q] = [WAY[i - 1], WAY[i]], u = ease(clamp((t - p[0]) / (q[0] - p[0]))); return { x: k(u, [0, 1], [p[1], q[1]]), y: k(u, [0, 1], [p[2], q[2]]), s: k(u, [0, 1], [p[3], q[3]]) }; };
const Puss: React.FC<{ f: number; x: number; y: number; s: number; rot?: number; look?: [number, number]; mouth?: number; o?: number; blink?: number; brow?: number; fear?: number }> = ({ f, x, y, s, rot = 0, look = [0, 0], mouth = 1, o = 0, blink, brow = 0, fear = 0 }) => <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
  {[-1, 1].map((q) => <g key={q} transform={`scale(${q} 1)`}><path filter="url(#cut)" d="M22 -118L122 -226L150 -50Z" fill={CAT} stroke={LIGHT} strokeWidth={6} strokeLinejoin="round" /><path d="M58 -126L114 -182L130 -84Z" fill="#FF9AA8" /></g>)}
  <path d="M-150 -30Q-152 -138 0 -142Q152 -138 150 -30Q146 116 0 122Q-146 116 -150 -30Z" fill={CAT} /><path d="M-18 -140H18L8 -92H-8ZM-66 -134H-38L-42 -98H-56ZM66 -134H38L42 -98H56Z" fill={DARK} /><path d="M-78 84Q-66 40 0 42Q66 40 78 84Q56 120 0 120Q-56 120 -78 84Z" fill="#FFE6C4" />
  <Mug f={f} y={-14} s={0.86} lid={CAT} look={look} mouth={mouth} open={o} blink={blink} brow={brow} fear={fear} />{[-1, 1].map((q) => <path key={q} d={`M${q * 96} 62L${q * 168} 46M${q * 96} 82L${q * 168} 90`} stroke="#8A3A0A" strokeWidth={7} strokeLinecap="round" />)}</g>;
/** Cat, up to a level, inside whatever `id` clips him to. */
const Fill: React.FC<{ id: string; y: number; f: number; x0: number; x1: number }> = ({ id, y, f, x0, x1 }) => <g clipPath={`url(#${id})`}><path d={`M${x0} ${y}Q${(x0 * 3 + x1) / 4} ${y - 13 * Math.sin(f / 5)} ${(x0 + x1) / 2} ${y}T${x1} ${y}V1300H${x0}Z`} fill={CAT} />{[0, 1, 2].map((i) => <g key={i} stroke={DARK} strokeWidth={17} strokeLinecap="round" fill="none"><path d={`M${x0 - 10} ${y + 62 + i * 46}q34 14 62 0M${x1 + 10} ${y + 62 + i * 46}q-34 14 -62 0`} /></g>)}</g>;
const Flow: React.FC<{ d: string; a: number; b: number; f: number; w?: number; plain?: boolean }> = ({ d, a, b, f, w = 44, plain }) => a <= b ? null : <g fill="none" strokeLinecap="round"><path filter={plain ? undefined : "url(#cut)"} d={d} pathLength={100} stroke={CAT} strokeWidth={w} strokeDasharray={`${(a - b) * 100} 300`} strokeDashoffset={-b * 100} />{Array.from({ length: 7 }, (_, i) => { const u = ((i / 7 + f / 22) % 1); return u < a && u > b ? <path key={i} d={d} pathLength={100} stroke={DARK} strokeWidth={w * 0.62} strokeLinecap="butt" strokeDasharray="4 300" strokeDashoffset={-u * 100} /> : null; })}</g>;
const Tail: React.FC<{ x: number; y: number; f: number; u: number; s?: number }> = ({ x, y, f, u, s = 1 }) => u < 0.03 ? null : <path filter="url(#cut)" transform={`translate(${x} ${y}) scale(${s} ${s * u})`} d={`M0 60Q${30 + Math.sin(f / 9) * 20} -60 ${10 + Math.sin(f / 9) * 46} -150`} stroke={CAT} strokeWidth={36} fill="none" strokeLinecap="round" />;
const GLASS = "M-95 -232L-70 0H70L95 -232Z", TUB = "M690 826H1120Q1112 970 1030 990H784Q700 970 690 826Z";

const Liquid: React.FC<{ f: number }> = ({ f }) => {
  const a = f < 200 ? f : f - LIQ_LEN, c = where(a, f), tip = ease(span(a, 72, 88)) * (1 - ease(span(a, 116, 134))), lvl = span(a, -14, 36) * (1 - span(a, 82, 112)), gy = k(tip, [0, 1], [364 - 206 * lvl, 380 - 140 * lvl]);
  const pour = ease(span(f, 146, 156)) * (1 - ease(span(f, 186, 200))), peek = ease(span(f, 118, 127)) * (1 - ease(span(f, 146, 151))), open = ease(span(a, 84, 92)) * (1 - ease(span(a, 112, 119))), tl = span(f, 164, 194) * (1 - span(f, 242, 270)), ty = 992 - 168 * tl, slug = (f - 270) * SPEED;
  const spin = f >= 240 && f < 272 ? ease(span(f, 240, 270)) * 720 : f >= 270 && f < 334 ? Math.sin(f) * 8 : 0, stage = f >= 270 && f < 334 ? "pipe" : (f >= 110 && f < 154) ? "pot" : f >= 174 && f < 270 ? "tub" : "glass";
  const wow = (a > 78 && a < 112) || (f > 152 && f < 182) || (a > -30 && a < -4), cosy = f >= 200 && f < 238, dizzy = f >= 240 && f < 336, face = <Puss f={f} x={c.x} y={c.y} s={c.s} rot={spin} look={dizzy ? [Math.cos(f) * 0.7, Math.sin(f) * 0.7] : stage === "pot" ? [Math.sin((f - 118) / 4.2) * 0.9, 0] : a >= 0 && a < 72 ? [Math.sin(a / 11) * 0.8, 0.1] : [0, 0.5]} mouth={wow || dizzy ? -0.6 : 1} o={wow || dizzy ? 0.7 : a > 44 && a < 62 ? 0.5 : 0} blink={cosy ? 0.55 : stage === "pot" || wow || dizzy ? 0 : undefined} fear={wow || dizzy ? 0.7 : 0} />;
  return <g><Sky c="#2E8FC8" />
    {/* tiles */}
    <g stroke="#FFFFFF" strokeWidth={5} opacity={0.13}>{Array.from({ length: 9 }, (_, i) => <path key={i} d={`M${500 + i * 116} -900V${FL}`} />)}{Array.from({ length: 17 }, (_, i) => <path key={i} d={`M300 ${-880 + i * 116}H1700`} />)}</g>{[[4, 9], [6, 12], [2, 13], [5, 15], [1, 9]].map(([x, y]) => <rect key={`${x}${y}`} x={503 + x * 116} y={-877 + y * 116} width={110} height={110} fill="#FFFFFF" opacity={0.1} />)}
    <g filter="url(#sheet)"><path d={`M-300 ${FL}Q960 ${FL - 10} 2300 ${FL}V2300H-300Z`} fill="#1E3A78" /></g>
    {/* two shelves */}
    <Cut><path d="M690 372H908V398H690Z" fill="#E8B878" /><path d="M716 398H746V436ZM882 398H852V436Z" fill="#B8804A" /><path d="M1040 728H1330V756H1040Z" fill="#E8B878" /><path d="M1080 756H1112V796ZM1290 756H1258V796Z" fill="#B8804A" /></Cut>
    {/* the pipe, and what is in it */}
    <path d={PD} stroke="#0E3A6A" strokeWidth={92} fill="none" strokeLinejoin="round" opacity={0.55} />
    {f >= 268 && f < 346 && <g fill="none" strokeLinejoin="round"><path d={PD} pathLength={PLEN} stroke={CAT} strokeWidth={74} strokeLinecap="round" strokeDasharray={`${Math.max(0, Math.min(PLEN, slug) - Math.max(0, slug - 270))} ${PLEN * 2}`} strokeDashoffset={-Math.max(0, slug - 270)} />{[70, 130, 190, 240].map((q) => slug - q > 6 && slug - q < PLEN - 6 && <path key={q} d={PD} pathLength={PLEN} stroke={DARK} strokeWidth={74} strokeDasharray={`18 ${PLEN * 2}`} strokeDashoffset={-(slug - q)} />)}</g>}
    {stage === "pipe" && face}
    <g fill="none" strokeLinejoin="round"><path d={PD} stroke="#FFFFFF" strokeWidth={92} opacity={0.14} /><path d="M594 990V60M728 -46H740" stroke="#FFFFFF" strokeWidth={11} strokeLinecap="round" opacity={0.6} /></g>
    <Cut>{[[622, 1045, 0], [622, -20, 0]].map(([x, y]) => <g key={y}><path d={y > 0 ? "M574 985H670V997H736V1093H640Q574 1093 574 1027Z" : "M574 40H670V28H736V-68H640Q574 -68 574 -2Z"} fill={GOLD} stroke="#FFF0A8" strokeWidth={6} /></g>)}<path d="M706 975H814V1001H706Z" fill="#C8D0E0" /></Cut>
    {/* the tap */}
    <Flow d={`M800 60V${Math.max(120, gy + 20)}`} a={span(a, -26, -14)} b={span(a, 30, 40)} f={f} w={52} plain />
    <g transform={`translate(800 0) scale(${1 + 0.16 * hit(f, 334, 8)} 1)`}><Cut><path d="M-104 -66H20Q64 -66 64 -20V70H-54V44H-104Z" fill="#C8D0E0" stroke="#FFFFFF" strokeWidth={7} /><path d="M-66 62H76V92H-66Z" fill="#98A4BC" /><path d="M-20 -66H8V-104H-20ZM-62 -128H50V-98H-62Z" fill="#E8303A" /></Cut></g>
    {/* the glass */}
    <clipPath id="lqg"><path d={GLASS} transform={`translate(870 370) rotate(${tip * 78}) translate(-70 0)`} /></clipPath>
    <Tail x={866} y={gy} f={f} u={span(a, 24, 40) * (1 - span(a, 70, 80))} s={0.86} />
    <g transform={`translate(870 370) rotate(${tip * 78}) translate(-70 0)`}><path d={GLASS} fill="#E8FAFF" opacity={0.25} /></g><Fill id="lqg" y={gy} f={f} x0={k(tip, [0, 1], [700, 800])} x1={k(tip, [0, 1], [900, 1110])} />{stage === "glass" && (f < 120 || f >= 334) && face}
    <g transform={`translate(870 370) rotate(${tip * 78}) translate(-70 0)`}><path d="M-95 -232L-70 0H70L95 -232" fill="none" stroke="#FFFFFF" strokeWidth={12} strokeLinejoin="round" strokeLinecap="round" /><path d="M-66 -190L-54 -50" stroke="#FFFFFF" strokeWidth={13} strokeLinecap="round" opacity={0.7} /></g>
    <Flow d="M1086 340Q1140 352 1134 580" a={span(a, 88, 97)} b={span(a, 106, 115)} f={f} w={46} />
    {/* the teapot */}
    <g transform={`rotate(${-36 * pour} 1060 726)`}>{stage === "pot" && f > 114 && face}
      <Cut><path d="M1040 690Q960 680 962 590L930 566Q936 548 962 548L1000 560Q1006 620 1050 622Z" fill="#F0507A" stroke="#FFB8CC" strokeWidth={7} strokeLinejoin="round" /><path d="M1232 590Q1330 570 1322 650Q1310 712 1222 700" stroke="#F0507A" strokeWidth={30} fill="none" strokeLinecap="round" /><path d="M1070 560H1190Q1262 590 1256 656Q1250 716 1200 726H1060Q1010 716 1004 656Q998 590 1070 560Z" fill="#F0507A" stroke="#FFB8CC" strokeWidth={7} /></Cut>{[[1060, 660], [1130, 690], [1200, 660], [1096, 612], [1166, 612]].map(([x, y]) => <circle key={x} cx={x} cy={y} r={15} fill="#FFFFFF" opacity={0.85} />)}
      <g transform={`translate(0 ${-118 * peek}) rotate(${open * 66} 1196 560) rotate(${peek * Math.sin(f / 3) * 3} 1130 560)`}><Cut><path d="M1062 562Q1070 512 1130 510Q1190 512 1198 562Z" fill="#D83A66" stroke="#FFB8CC" strokeWidth={7} /><circle cx={1130} cy={498} r={18} fill={GOLD} /></Cut></g></g>
    <Flow d="M872 660Q846 680 850 900" a={span(f, 154, 164)} b={span(f, 178, 190)} f={f} w={38} />{stage === "glass" && f > 160 && f < 174 && face}
    {/* the bath, and who takes it */}
    <clipPath id="lqt"><path d={TUB} /></clipPath><Tail x={1070} y={ty} f={f + 20} u={span(f, 188, 204) * (1 - span(f, 240, 250))} s={1.1} /><path d={TUB} fill="#E8FAFF" opacity={0.25} /><Fill id="lqt" y={ty} f={f} x0={690} x1={1120} />{stage === "tub" && face}
    {cosy && <g transform={`translate(${920 + Math.sin(f / 9) * 4} ${676 - Math.abs(Math.sin(f / 9)) * 5}) scale(${ease(span(f, 200, 207)) * 0.94})`}><Cut><path d="M-62 14Q-70 -22 -34 -22Q-20 -22 -14 -30Q-22 -70 16 -72Q50 -70 46 -34Q66 -20 58 6Q50 30 0 32Q-50 34 -62 14Z" fill="#FFD83A" stroke="#FFF3A8" strokeWidth={5} /><path d="M44 -50L78 -42L44 -32Z" fill="#FF7A2A" /></Cut><circle cx={24} cy={-48} r={7} fill={INK} /></g>}
    <path d="M690 826Q700 970 784 990H1030Q1112 970 1120 826" fill="none" stroke="#FFFFFF" strokeWidth={13} strokeLinecap="round" /><path d="M724 856Q734 930 770 954" stroke="#FFFFFF" strokeWidth={14} strokeLinecap="round" fill="none" opacity={0.7} /><Cut><path d="M668 812H1142V838H668Z" fill="#FFFFFF" /></Cut>{cosy && [-1, 1].map((q) => <Cut key={q}><ellipse cx={920 + q * 128} cy={824} rx={38} ry={26} fill={CAT} stroke={LIGHT} strokeWidth={5} /></Cut>)}{tl > 0.2 && [0, 1, 2, 3, 4].map((i) => { const u = ((f + i * 17) % 60) / 60; return <circle key={i} cx={740 + i * 86 + Math.sin(u * 7 + i) * 16} cy={800 - u * 210} r={(9 + (i % 3) * 7) * (1 - u * 0.4)} fill="none" stroke="#FFFFFF" strokeWidth={5} opacity={(1 - u) * 0.8} />; })}
    {/* somebody who saw everything */}
    <Cut><path d="M1180 878Q1130 960 1186 1008H1294Q1350 960 1300 878Z" fill="#BFEAFF" stroke="#FFFFFF" strokeWidth={8} /></Cut><path d={`M1168 912Q1240 ${906 + Math.sin(f / 7) * 5} 1312 912Q1334 966 1290 1000H1190Q1146 966 1168 912Z`} fill="#4AB8F0" />
    {(() => { const dx = c.x - 1240, dy = c.y - 950, l = Math.hypot(dx, dy) || 1; return <g transform={`translate(${1240 + Math.sin(f * Math.PI * 4 / LIQ_LEN) * 8} ${954 + Math.sin(f * Math.PI * 8 / LIQ_LEN) * 5})`}><path d="M44 0L78 -28V28Z" fill="#8A4AE0" /><ellipse rx={54} ry={37} fill="#8A4AE0" stroke="#C8A8FF" strokeWidth={5} /><Mug f={f + 30} y={-8} s={0.3} lid="#8A4AE0" look={[(dx / l) * 0.95, (dy / l) * 0.95]} mouth={-0.7} open={f > 190 && f < 262 ? 0.7 : 0.15} fear={0.6} brow={-0.8} /></g>; })()}
  </g>; };

export const LIQUID: [string, React.FC, number][] = [["Liquid-short", one(LIQ_LEN, Liquid, "liquid"), LIQ_LEN]];

