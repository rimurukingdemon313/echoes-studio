// BOXES: he fits in a big box, a small box, a matchbox and a ring box. Not in the expensive cat house. And then he sees your phone. An endless loop, no words but a label.
import React from "react";
import { FONT, clamp, k, pop, hit } from "./kit";
import { Cut } from "./paper";
import { GOLD, INK } from "./mini";
import { Cat } from "./Fall";
import { Heart } from "./Quiet";
import { Sign } from "./Love2";
import { Sky, ease, one } from "./Loops";
import { span } from "./Half2";

export const BOX_LEN = 372; const HOP = [66, 122, 178, 234], FL = 930, SEE = 292, THUNK = 332, WALL = ["#FF8A5A", "#7A5AF0", "#12A8A0", "#F0508A", "#3A8AF0"], FLOOR = ["#A8482E", "#4A2EB0", "#0A6E78", "#A82460", "#1E4EB0"];
type Shape = { w: number; h: number; sx: number; sy: number };
const BOX: Shape[] = [{ w: 420, h: 250, sx: 1.06, sy: 1.0 }, { w: 236, h: 150, sx: 0.6, sy: 1.12 }, { w: 122, h: 84, sx: 0.32, sy: 1.34 }, { w: 60, h: 56, sx: 0.155, sy: 1.66 }];
const Check: React.FC<{ f: number; at: number; x: number; y: number }> = ({ f, at, x, y }) => f < at ? null : <g transform={`translate(${x} ${y}) scale(${pop(f, at)})`}><Cut><circle r={80} fill="#FFFFFF" /></Cut><path d="M-38 4L-10 34L42 -34" stroke="#2FB85A" strokeWidth={26} strokeLinecap="round" strokeLinejoin="round" fill="none" /></g>;
/** What stands behind him in the box, and what stands in front. */
const Back: React.FC<{ i: number }> = ({ i }) => { const { w, h } = BOX[i]; return i === 0 ? <Cut><path d={`M${-w / 2} ${-h}H${w / 2}V0H${-w / 2}Z`} fill="#8A5A30" /><path d={`M${-w / 2} ${-h}L${-w / 2 - 96} ${-h - 54}L${-w / 2 - 70} ${-h + 20}Z`} fill="#C88A4E" /><path d={`M${w / 2} ${-h}L${w / 2 + 96} ${-h - 54}L${w / 2 + 70} ${-h + 20}Z`} fill="#C88A4E" /></Cut> : i === 3 ? <Cut><path d={`M-42 ${-h}L-50 ${-h - 74}Q0 ${-h - 96} 50 ${-h - 74}L42 ${-h}Z`} fill="#2A3AA8" stroke="#8A9AF8" strokeWidth={5} /></Cut> : <Cut><path d={`M${-w / 2} ${-h - 8}H${w / 2}V0H${-w / 2}Z`} fill={i === 1 ? "#7A3A20" : "#5A4A3A"} /></Cut>; };
const Front: React.FC<{ i: number }> = ({ i }) => { const { w, h } = BOX[i]; return i === 0 ? <g><Cut><path d={`M${-w / 2 - 4} ${-h}H${w / 2 + 4}L${w / 2} 0H${-w / 2}Z`} fill="#DDA868" stroke="#F6D4A0" strokeWidth={7} /><path d={`M-30 ${-h + 4}H30V-4H-30Z`} fill="#F0C890" /></Cut><path d={`M${-w / 2 + 40} -46V-104M${-w / 2 + 22} -84L${-w / 2 + 40} -104L${-w / 2 + 58} -84M${-w / 2 + 84} -46V-104M${-w / 2 + 66} -84L${-w / 2 + 84} -104L${-w / 2 + 102} -84`} stroke="#8A5A30" strokeWidth={10} fill="none" strokeLinecap="round" strokeLinejoin="round" /></g>
  : i === 1 ? <Cut><path d={`M${-w / 2} ${-h}H${w / 2}V0H${-w / 2}Z`} fill="#E8503A" stroke="#FFB0A0" strokeWidth={7} /><path d="M-72 -46Q-40 -52 -26 -92L4 -96Q8 -62 60 -56Q76 -50 74 -32H-72Z" fill="#FFFFFF" /></Cut> : i === 2 ? <Cut><path d={`M${-w / 2} ${-h}H${w / 2}V0H${-w / 2}Z`} fill="#FFD23F" stroke="#FFF3B0" strokeWidth={6} /><path d="M-6 -20H6V-46H-6Z" fill="#D8A468" /><circle cy={-54} r={13} fill="#E8303A" /></Cut> : <Cut><path d={`M${-w / 2} ${-h}H${w / 2}L${w / 2 - 4} 0H${-w / 2 + 4}Z`} fill="#3A4EE0" stroke="#8A9AF8" strokeWidth={5} /><path d="M-9 -34H9V-14H-9Z" fill={GOLD} /></Cut>; };
const Palace: React.FC<{ f: number }> = ({ f }) => <g><Cut><path d="M-230 0V-420H-120V-300H120V-420H230V0Z" fill="#FFB8D8" stroke="#FFFFFF" strokeWidth={8} /><path d="M-258 -416L-175 -560L-92 -416ZM258 -416L175 -560L92 -416Z" fill="#B04AE0" stroke="#F0C0FF" strokeWidth={7} /><path d="M-124 -300Q0 -430 124 -300Z" fill="#B04AE0" stroke="#F0C0FF" strokeWidth={7} /></Cut><path d="M-62 0V-120Q0 -200 62 -120V0Z" fill="#7A2A8A" />{[-175, 175].map((x) => <circle key={x} cx={x} cy={-300} r={32} fill="#7A2A8A" stroke="#FFFFFF" strokeWidth={7} />)}<Heart x={0} y={-318} s={0.8} c="#FFFFFF" />
  <g transform={`translate(148 -130) rotate(${9 + Math.sin(f / 9) * 3})`}><Cut><path d="M-92 -46H92V46H-92Z" fill={GOLD} stroke="#FFF3B0" strokeWidth={6} /></Cut><text y={24} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={66} fill={INK}>$999</text></g></g>;
const COOL = { look: [0, 0.1] as [number, number], mouth: 1, open: 0, blink: 0.42, brow: 0.2, fear: 0 };

const Boxes: React.FC<{ f: number }> = ({ f }) => {
  const n = f < HOP[0] ? 0 : f < HOP[1] ? 1 : f < HOP[2] ? 2 : f < HOP[3] ? 3 : 4, a = n ? HOP[n - 1] : 8, g = f - a, land = f >= THUNK ? 0 : g >= 22 ? n : Math.max(0, n - 1);
  let p = 0; for (let i = 0; i < 4; i++) p += ease(span(f, HOP[i] + 5, HOP[i] + 16)); p += ease(span(f, THUNK - 16, THUNK));
  const phone = f < 8 ? 1 : f < 26 ? 1 - ease(span(f, 8, 26)) : f >= SEE + 10 ? ease(span(f, SEE + 10, THUNK)) : 0, sh = hit(f, THUNK, 9) * Math.sin(f * 2.6) * 14, thud = Math.max(...HOP.map((h) => hit(f, h + 22, 8)), hit(f, 30, 8)) * 8 * Math.sin(f * 2.7);
  let cat: React.ReactNode, front: React.ReactNode = null; const boxed = (i: number, u: number) => { const { h, sx, sy } = BOX[i], q = 1 - 0.3 * hit(f, u, 9) + 0.05 * Math.sin((f - u) / 5) * clamp((f - u) / 9), rim = FL - h; return <g><clipPath id="bxin"><rect x={300} y={-900} width={1320} height={900 + rim + 8} /></clipPath><g clipPath="url(#bxin)"><g transform={`translate(960 ${rim + 20}) scale(${sx * (2 - q)} ${sy * q}) translate(0 -46)`}><Cat x={0} y={0} f={f} go={0} face={{ ...COOL, blink: f < u + 10 ? 0 : COOL.blink, look: [0, f < u + 10 ? 0.4 : 0.1] }} /></g></g></g>; };
  const inbox = n < 4 && (n === 0 ? f >= 30 : g >= 22);
  if (inbox) cat = boxed(n, n ? a + 22 : 30);
  else if (n === 0) { const u = ease(span(f, 8, 26)), d = clamp((f - 26) / 4); cat = <g transform={`translate(960 ${k(u, [0, 1], [610, 330]) + d * d * 300}) scale(${k(u, [0, 1], [2.42, 0.96])} ${k(u, [0, 1], [2.2, 1.02 + d * 0.2])})`}><Cat x={0} y={0} f={f} go={f < 8 ? 0 : 0.9} cool={0} face={f < 8 ? { look: [0, 0.1], mouth: 1, open: 0, blink: 0.25, brow: 0 } : { look: [0, 0.4], mouth: 1, open: 0.6, blink: 0, brow: 0 }} /></g>; }
  else if (f < SEE + 10) { const { h, sx, sy } = BOX[n - 1], up = clamp(g / 11), dn = clamp((g - 14) / 8), y0 = FL - h - 40, end = n < 4 ? FL - BOX[n].h - 20 : FL - 176, y = g < 14 ? k(Math.sin((up * Math.PI) / 2), [0, 1], [y0, 160]) : k(dn * dn, [0, 1], [160, end]), un = ease(clamp(g / 8)), tx = n < 4 ? BOX[n].sx : 1, q = clamp((g - 19) / 3), sit = n === 4 && g >= 22, x = n === 4 ? k(ease(span(g, 12, 22)), [0, 1], [960, 735]) : 960, sq = sit ? 1 - 0.22 * hit(f, a + 22, 9) : 1;
    const look: [number, number] = !sit ? [0, 0.6] : f < 268 ? [0.9, -0.4] : f < SEE - 6 ? [Math.sin((f - 268) / 2.6) * 0.9, 0.1] : [0, 0.1];
    cat = <g transform={`translate(${x} ${y}) scale(${k(un, [0, 1], [sx, 0.96]) * (1 - q) + (n < 4 ? tx : 0.92) * q} ${(k(un, [0, 1], [sy, 1.05]) * (1 - q) + (n < 4 ? BOX[n].sy : 0.92) * q) * sq}) translate(0 ${sit ? (1 - sq) * 170 : 0})`}><Cat x={0} y={0} f={f} go={sit ? 0 : 0.9} cool={0} face={sit ? { look, mouth: f >= SEE - 6 ? 0.8 : f < 268 ? 0.2 : -0.5, open: f >= SEE - 6 ? 0.5 : 0, blink: f >= 268 && f < SEE - 6 ? 0.4 : 0, brow: f >= SEE - 6 ? 0 : 0.4 } : { look, mouth: 1, open: 0.5, blink: 0, brow: 0 }} /></g>; }
  else { const u = phone, run = f < THUNK, q = 1 - 0.12 * hit(f, THUNK, 10); cat = <g transform={`translate(${k(u, [0, 1], [735, 960])} ${k(u, [0, 1], [FL - 176, 610]) - (run ? Math.abs(Math.sin(f / 2.8)) * 26 : 0)}) scale(${k(u, [0, 1], [0.92, 2.42]) * (2 - q)} ${k(u, [0, 1], [0.92, 2.2]) * q})`}><Cat x={0} y={0} f={f} go={run ? 0.6 : 0} cool={0} face={run ? { look: [0, 0.1], mouth: 1, open: 0.6, blink: 0, brow: 0 } : f < THUNK + 9 ? { look: [0, 0], mouth: 0.2, open: 0, blink: 0, brow: -0.6 } : { look: [0, 0.1], mouth: 1, open: 0, blink: 0.25, brow: 0 }} /></g>; }
  const frame = f < 14 ? 1 - ease(span(f, 7, 14)) : ease(span(f, THUNK - 7, THUNK)), at = (i: number) => 960 + (i - p) * 1000;
  return <g><Sky c={WALL[land]} /><g transform={`translate(${sh} ${thud})`}>
    <g opacity={0.2} fill="#FFFFFF">{Array.from({ length: 40 }, (_, i) => <circle key={i} cx={560 + (i % 6) * 160 + (Math.floor(i / 6) % 2) * 80} cy={-240 + Math.floor(i / 6) * 160} r={16} />)}</g><Cut><path d={`M-300 ${FL - 34}H2300V${FL + 4}H-300Z`} fill="#FFFFFF" /></Cut><g filter="url(#sheet)"><path d={`M-300 ${FL}H2300V2300H-300Z`} fill={FLOOR[land]} /></g>
    {[0, 1, 2, 3, 4, 5].map((i) => Math.abs(at(i) - 960) < 760 && (i === 4 ? <g key={i} transform={`translate(${at(i) + 100} ${FL})`}><Palace f={f} /></g> : <g key={i} transform={`translate(${at(i)} ${FL})`}><Back i={i % 5} /></g>))}
    {f >= 26 && f < SEE + 10 && cat}
    {[0, 1, 2, 3, 5].map((i) => Math.abs(at(i) - 960) < 760 && <g key={i} transform={`translate(${at(i)} ${FL})`}><Front i={i % 5} /></g>)}
    {inbox && n < 2 && [-1, 1].map((q) => <Cut key={q}><ellipse cx={960 + q * BOX[n].w * 0.27} cy={FL - BOX[n].h + 2} rx={n ? 24 : 42} ry={n ? 20 : 28} fill="#F58A2A" stroke="#FFC080" strokeWidth={5} /></Cut>)}
    {(f < 26 || f >= SEE + 10) && cat}
    {inbox && <Check f={f} at={(n ? a + 22 : 30) + 7} x={1250} y={250} />}{f >= 270 && f < SEE - 6 && <Sign f={f} at={270} t="x" x={1060} y={210} />}
    {f >= SEE - 6 && f < SEE + 12 && <g transform={`translate(735 330) scale(${pop(f, SEE - 6)})`}><Cut><path d="M-24 -120H24L14 20H-14ZM-20 40H20V80H-20Z" fill="#FFFFFF" /></Cut></g>}</g>
    {/* your phone is a box too */}
    {frame > 0 && <g><g transform={`translate(${-(1 - frame) * 260} 0)`}><Cut><path d="M300 -900H600L586 1500H300Z" fill="#DDA868" stroke="#F6D4A0" strokeWidth={7} /></Cut></g><g transform={`translate(${(1 - frame) * 260} 0)`}><Cut><path d="M1620 -900H1320L1334 1500H1620Z" fill="#DDA868" stroke="#F6D4A0" strokeWidth={7} /></Cut></g><g transform={`translate(0 ${(1 - frame) * 900})`}><Cut><path d="M300 810H1620V2300H300Z" fill="#E8B878" stroke="#F6D4A0" strokeWidth={8} /></Cut>{[-1, 1].map((q) => <Cut key={q}><path d={`M${960 + q * 190 - 78} 852V790Q${960 + q * 190} 700 ${960 + q * 190 + 78} 790V852Q${960 + q * 190} 890 ${960 + q * 190 - 78} 852Z`} fill="#F58A2A" stroke="#FFC080" strokeWidth={7} /></Cut>)}<text x={960} y={975} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={98} fill="#7A4A20">YOUR PHONE</text></g></g>}
  </g>; };

export const BOXES: [string, React.FC, number][] = [["Fits-short", one(BOX_LEN, Boxes, "fits"), BOX_LEN]];

