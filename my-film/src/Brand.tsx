// The channel's own face: a folded paper hat, a wooden sword and far too much confidence.
import React from "react";
import { random } from "remotion";
import { ACCENT, FONT, Pose, TEAL, W } from "./kit";
import { Cow, Duck, Kettle, Meadow, Pig, RubberTank, Ship, Spud } from "./props";
import { Actor, Cut, PAPER, Stage } from "./paper";
import { Emu } from "./Emu";

/** Newspaper, folded into a general's hat. */
export const PaperHat: React.FC = () => (<Cut t="translate(0 -6)"><path d="M-128 -34L4 -190L132 -40L118 -34Q0 -64 -128 -34Z" fill="#FFF8E6" stroke="#fff" strokeWidth={4} strokeLinejoin="round" /><path d="M4 -190L14 -52L132 -40Z" fill="#E6D8BC" />
  {Array.from({ length: 7 }, (_, i) => <path key={i} d={`M${-20 - i * 12} ${-138 + i * 14}L${-2} ${-150 + i * 15}`} stroke="#9D9484" strokeWidth={4} />)}<path d="M-136 -26Q0 -66 138 -32L126 -72Q0 -98 -122 -62Z" fill="#FFF8E6" stroke="#D9CBAE" strokeWidth={3} strokeLinejoin="round" /><path d="M-96 -54Q0 -82 100 -58" stroke={ACCENT} strokeWidth={11} fill="none" /></Cut>);
const Sword: React.FC = () => (<Cut><path d="M-9 20L-13 -210L0 -250L13 -210L9 20Z" fill="#E2B777" stroke="#FBE3B8" strokeWidth={4} /><rect x={-46} y={0} width={92} height={22} rx={8} fill="#8A5230" /><rect x={-11} y={18} width={22} height={54} rx={8} fill="#6B3D22" /></Cut>);
const General: React.FC<{ x: number; y: number; s: number; p?: Pose; rot?: number; sword?: boolean }> = ({ x, y, s, p, rot = 24, sword = true }) => <Actor x={x} y={y} s={s} f={20} c={TEAL} coat="#D8455A" lit={1} light="#FFF3D0" from={[0.45, -0.4]} hat={<PaperHat />} armOver={sword} over={<path d="M0 -100V14" stroke="#FFC857" strokeWidth={10} strokeDasharray="10 17" />} p={{ dir: 1, brow: 0.9, mouth: 1, open: 0.85, look: [0.3, 0], hr: [112, -232], hl: [-60, -120], blink: 0, ...p }} held={sword && <g transform={`rotate(${rot})`}><Sword /></g>} />;
const Rays: React.FC<{ x: number; y: number; a: string; b: string }> = ({ x, y, a, b }) => (<g><rect x={-400} y={-400} width={W + 800} height={2000} fill={a} filter="url(#disc)" /><g filter="url(#disc)">{Array.from({ length: 14 }, (_, i) => { const q = (i / 14) * Math.PI * 2, w = 0.115 + random(`ry${i}`) * 0.02; return <path key={i} d={`M${x} ${y}L${x + Math.cos(q - w) * 1900} ${y + Math.sin(q - w) * 1900}L${x + Math.cos(q + w) * 1900} ${y + Math.sin(q + w) * 1900}Z`} fill={b} />; })}</g></g>);

/** Cut out the middle 1080 x 1080. */
export const Badge: React.FC = () => (<Stage bars={false}><Rays x={960} y={560} a="#F2A02E" b="#FFCB52" /><Cut><circle cx={960} cy={560} r={420} fill="#E4483F" stroke="#FFE3A0" strokeWidth={14} /></Cut><General x={935} y={1560} s={3.1} p={{ hr: [44, -96], hl: [-52, -92], open: 1.5, tilt: -5 }} sword={false} /></Stage>);

export const Banner: React.FC = () => { const t = (y: number, z: number, s: string, c: string) => <text x={960} y={y} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={z} fill={c} stroke="#2A1430" strokeWidth={z * 0.2} strokeLinejoin="round" paintOrder="stroke">{s}</text>; return (<Stage bars={false}>
  <Meadow f={20} pal={{ deep: "#E4574A", mid: "#FFD56B" }} sun={[960, 470]} r={150} land={540} green="#6FA84A" trees={[[70, 0.6], [1880, 0.62]]} grass={false} front={<g>
    <Ship x={205} y={560} s={0.42} f={20} dir={1} /><Cow x={1660} y={575} s={0.62} f={20} turn={-1} /><Cow x={1840} y={568} s={0.58} f={34} turn={-1} seed={1} />
    <RubberTank x={545} y={568} s={0.4} f={20} dir={1} /><Pig x={800} y={572} s={0.44} f={10} chew look={[0.3, 0.3]} lid={0.3} brow={0.5} snack={<Spud s={0.9} />} />
    <Kettle x={1165} y={572} s={0.4} f={20} boil steam /><Emu x={1370} y={574} s={0.37} dir={-1} f={30} hat brow={0.4} seed={2} /><Duck x={1505} y={574} s={0.55} dir={-1} f={20} />
    <General x={968} y={576} s={0.4} /></g>} />
  {t(638, 98, "Tiny Paper Wars", "#fff")}{t(691, 35, "Tiny soldiers. Terrible decisions.", "#FFE08A")}</Stage>); };
