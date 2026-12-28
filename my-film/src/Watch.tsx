// WATCH: a cat watches a dragon who watches an alien who watches the cat. The camera falls through their phones,
// and each of them feels it coming and turns round. No words, no end.
import React from "react";
import { FONT, clamp, mix, pop } from "./kit";
import { Cut } from "./paper";
import { GOLD, INK } from "./mini";
import { Mug } from "./Minis6";
import { Sky, ease, mod, one, w } from "./Loops";

const span = (f: number, a: number, b: number) => clamp((f - a) / (b - a));
export const WATCH_LEN = 300; const T = 100, Q = 0.42, CX = 960, CY = 350, SX = 960, SY = 543, HW = 540 * Q, HH = 960 * Q, HY = 1000;
const FUR = ["#FF9A3E", "#4CC46A", "#A67CF4"], WALL = ["#2A3C86", "#B8403A", "#147A86"];

const Back: React.FC<{ who: number }> = ({ who }) => who === 0 ? <g><path d="M560 -60V330H700V-60Z" fill="#8FC0FF" /><circle cx={632} cy={80} r={46} fill="#FFF0B8" /><path d="M630 -60V330M560 135H700" stroke="#1C2A66" strokeWidth={14} />{[[1270, 20], [1330, 240], [1250, 430], [600, 480], [660, 640]].map(([x, y]) => <path key={x} d={`M${x} ${y - 24}l7 17l17 7l-17 7l-7 17l-7 -17l-17 -7l17 -7Z`} fill={GOLD} />)}</g>
  : who === 1 ? <g>{[610, 1310].map((x) => <g key={x}><path d={`M${x - 16} 150h32l-8 190h-16Z`} fill="#5A2418" /><path d={`M${x} -20Q${x + 66} 80 ${x + 34} 150H${x - 34}Q${x - 66} 80 ${x} -20Z`} fill="#FFB03A" /><path d={`M${x} 50Q${x + 30} 100 ${x + 16} 148H${x - 16}Q${x - 30} 100 ${x} 50Z`} fill="#FFF0A0" /></g>)}{[[600, 640], [650, 660], [1280, 650], [1330, 630]].map(([x, y]) => <circle key={x} cx={x} cy={y} r={34} fill={GOLD} stroke="#E89A1E" strokeWidth={6} />)}</g>
  : <g>{[[610, 90, 78], [1318, 300, 92]].map(([x, y, r]) => <g key={x}><circle cx={x} cy={y} r={r} fill="#101A4A" stroke="#7AE0E8" strokeWidth={16} /><circle cx={x + 18} cy={y + 12} r={r * 0.42} fill="#FF8AC0" /><path d={`M${x - r * 0.4} ${y + 24}L${x + r * 0.8} ${y - 6}`} stroke="#FFD0E8" strokeWidth={7} /><circle cx={x - 30} cy={y - 34} r={5} fill="#FFFFFF" /></g>)}{[0, 1, 2, 3].map((i) => <circle key={i} cx={590 + i * 34} cy={520} r={12} fill={["#FF5A6A", GOLD, "#7CF29A", "#FFFFFF"][i]} />)}</g>;

const Head: React.FC<{ who: number; f: number; turn: number }> = ({ who, f, turn }) => { const c = FUR[who], lite = mix(c, "#FFFFFF", 0.35), dark = mix(c, "#000000", 0.25), face = turn > 0.5, sx = Math.max(0.08, Math.abs(Math.cos(turn * Math.PI))), tw = w(f, WATCH_LEN, 12) * 3; return <g>
  {who === 0 ? <Cut>{[-1, 1].map((d) => <g key={d} transform={`rotate(${d * tw})`}><path d={`M${d * 60} -150L${d * 172} -286L${d * 190} -70Z`} fill={c} stroke={lite} strokeWidth={6} />{face && <path d={`M${d * 100} -150L${d * 156} -230L${d * 164} -104Z`} fill="#FFB0BC" />}</g>)}</Cut>
    : who === 1 ? <Cut>{[-1, 1].map((d) => <path key={d} d={`M${d * 70} -150Q${d * 80} -270 ${d * 170} -300Q${d * 180} -200 ${d * 142} -110Z`} fill="#FFF0C8" stroke="#FFFFFF" strokeWidth={5} />)}</Cut>
    : <Cut>{[-1, 1].map((d) => <g key={d} transform={`rotate(${d * tw * 1.6})`}><path d={`M${d * 70} -150Q${d * 80} -230 ${d * 134} -268`} stroke={c} strokeWidth={18} fill="none" strokeLinecap="round" /><circle cx={d * 138} cy={-274} r={30} fill="#7CF29A" /></g>)}</Cut>}
  <Cut><path d="M-206 -10Q-206 -190 0 -190Q206 -190 206 -10Q200 170 0 176Q-200 170 -206 -10Z" fill={c} stroke={lite} strokeWidth={8} /></Cut>
  <g transform={`scale(${sx} 1)`}>{face ? <g>{who === 1 && <ellipse cx={0} cy={86} rx={112} ry={60} fill={lite} />}<Mug f={f} y={-16} s={1.12} lid={c} brow={-0.9} mouth={-0.15} open={turn > 0.9 ? 0.35 : 0} blink={0} look={[0, -0.15]} /></g>
    : who === 0 ? <g>{[-1, 0, 1].map((i) => <path key={i} d={`M${i * 62 - 15} -168L${i * 50} -40L${i * 62 + 15} -168Z`} fill={dark} />)}</g> : who === 1 ? <g>{[0, 1, 2].map((i) => <path key={i} d={`M-34 ${-96 + i * 84}L0 ${-168 + i * 84}L34 ${-96 + i * 84}Z`} fill="#FFB03A" />)}</g> : <g>{[[-70, -60, 30], [60, -96, 22], [40, 40, 34], [-50, 80, 20]].map(([x, y, r]) => <circle key={x} cx={x} cy={y} r={r} fill={dark} />)}</g>}</g></g>; };

/** One room. `t` is its own clock: at 0 it fills the screen, at 100 its phone does. */
const Den: React.FC<{ f: number; d: number; left: number }> = ({ f, d, left }) => { const who = mod(d, 3), t = f - d * T, turn = ease(span(t, -52, -42)) * (1 - ease(span(t, 62, 72))), c = FUR[who], lite = mix(c, "#FFFFFF", 0.35), id = `ph${left}`, jump = t > -46 && t < -30 ? Math.sin(((t + 46) / 16) * Math.PI) * 34 : 0; return <g>
  <Sky c={WALL[who]} />{Array.from({ length: 8 }, (_, i) => <rect key={i} x={440 + i * 150} y={-900} width={62} height={3000} fill={mix(WALL[who], "#FFFFFF", 0.07)} />)}<Cut><Back who={who} /></Cut>
  <g filter="url(#sheet)"><path d="M-300 1120Q960 1060 2300 1120V2400H-300Z" fill={mix(WALL[who], "#000000", 0.35)} /></g>
  {/* the phone and, in it, the next one */}
  <Cut><rect x={CX - HW - 24} y={CY - HH - 24} width={HW * 2 + 48} height={HH * 2 + 48} rx={34} fill="#14122A" stroke="#6A68A0" strokeWidth={6} /></Cut>
  <clipPath id={id}><rect x={CX - HW} y={CY - HH} width={HW * 2} height={HH * 2} /></clipPath><g clipPath={`url(#${id})`}>{left > 0 ? <g transform={`translate(${CX} ${CY}) scale(${Q}) translate(${-SX} ${-SY})`}><Den f={f} d={d + 1} left={left - 1} /></g> : <rect x={CX - HW} y={CY - HH} width={HW * 2} height={HH * 2} fill={WALL[mod(d + 1, 3)]} />}
    <g transform={`translate(${CX - HW + 20} ${CY - HH + 22})`} opacity={1 - span(t, 30, 60)}><rect width={104} height={42} rx={10} fill="#E8303A" /><text x={52} y={32} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={31} fill="#FFFFFF">LIVE</text></g></g>
  {/* its owner */}
  <path d="M644 1700Q644 1194 960 1174Q1276 1194 1276 1700Z" fill={mix(c, "#000000", 0.14)} />
  <Cut><path d={`M640 1700Q640 1190 960 1170Q1280 1190 1280 1700Z`} fill={mix(c, "#000000", 0.12)} stroke={lite} strokeWidth={8} /></Cut>
  {[-1, 1].map((q) => <Cut key={q}><path d={`M${960 + q * 270} 1300Q${960 + q * 372} 1000 ${960 + q * 268} 690`} stroke={mix(c, "#000000", 0.08)} strokeWidth={76} fill="none" strokeLinecap="round" /><ellipse cx={960 + q * 252} cy={660} rx={58} ry={50} fill={c} stroke={lite} strokeWidth={7} /><path d={`M${960 + q * 214} 640h${q * 34}M${960 + q * 212} 666h${q * 36}`} stroke={mix(c, "#000000", 0.3)} strokeWidth={7} strokeLinecap="round" /></Cut>)}
  <g transform={`translate(960 ${HY - jump}) rotate(${w(f, WATCH_LEN, 6) * 2})`}><Head who={who} f={f} turn={turn} /></g>
  {t > -42 && t < 40 && <g transform={`translate(1250 ${HY - 210}) rotate(12) scale(${pop(t + 42, 0)})`}><Cut><path d="M-24 -120H24L14 -10H-14ZM-18 12H18V48H-18Z" fill={GOLD} stroke={INK} strokeWidth={6} /></Cut></g>}
</g>; };
const Watch: React.FC<{ f: number }> = ({ f }) => { const n = Math.floor(f / T), px = (CX - Q * SX) / (1 - Q), py = (CY - Q * SY) / (1 - Q), z = Math.pow(1 / Q, (f - n * T) / T); return <g transform={`translate(${px} ${py}) scale(${z}) translate(${-px} ${-py})`}><Den f={f} d={n} left={4} /></g>; };

export const WATCH: [string, React.FC, number][] = [["Watch-short", one(WATCH_LEN, Watch, "watch"), WATCH_LEN]];
