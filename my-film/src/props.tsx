// Places and props any film may use.
import React, { useContext } from "react";
import { random } from "remotion";
import { ACCENT, FONT, P, W, mix, pop, wave } from "./kit";
import { Backlight, Cut, PAPER, Sheet, View } from "./paper";

/** Two or three colours that light a whole scene: `mid` is the light, `deep` the far edge of the sky. */
export type Pal = { deep: string; mid: string };
export const DAY: Pal = { deep: "#A8432B", mid: "#F6B04E" }, DUSK: Pal = { deep: "#4A1E48", mid: "#F07A55" };

/** Endless ground: the same seed gives the same hills however far the camera has gone. */
export const roll = (seed: string, y: number, amp: number, step: number, cam = 0): P[] => { const i0 = Math.floor((cam - 300) / step); return Array.from({ length: Math.ceil(2600 / step) }, (_, j) => { const i = i0 + j; return [i * step - cam + (random(`${seed}x${i}`) - 0.5) * step * 0.4, y + (random(`${seed}y${i}`) - 0.5) * amp]; }); };
export const Wheat: React.FC<{ y: number; h: number; c: string; f: number; cam?: number; seed: string; step?: number; gap?: P; near?: boolean; foot?: number }> = ({ y, h, c, f, cam = 0, seed, step = 30, gap, near, foot = 0 }) => {
  const i0 = Math.floor((cam - 80) / step), ears: string[] = [], stalks: string[] = [];
  for (let j = 0; j < 2100 / step; j++) {
    const i = i0 + j, x = i * step - cam + random(`${seed}${i}`) * step * 0.7; if (gap && x > gap[0] && x < gap[1]) continue;
    const t = h * (0.75 + random(`${seed}h${i}`) * 0.4), sw = wave(f, 96, i * 0.043) * 13 + 5, X = x + sw, Y = y - t, r = h * 0.085;
    stalks.push(`M${x.toFixed(0)} ${y + foot + 40}Q${x.toFixed(0)} ${(y - t * 0.6).toFixed(0)} ${X.toFixed(1)} ${Y.toFixed(0)}`); ears.push(`M${X.toFixed(1)} ${Y.toFixed(0)}q${-r} ${-r * 1.7} ${sw * 0.25} ${-r * 4.4}q${r * 1.1} ${r * 2.4} ${-sw * 0.25} ${r * 4.4}Z`);
  }
  return (<g filter={`url(#${near ? "near" : "sheet"})`}><path d={stalks.join("")} stroke={mix(c, "#5A2A10", 0.25)} strokeWidth={step * 0.24} fill="none" /><path d={ears.join("")} fill={c} stroke={mix(c, "#5A2A10", 0.18)} strokeWidth={1.5} /><rect x={-200} y={y + foot} width={W + 400} height={500} fill={mix(c, "#5A2A10", 0.45)} /></g>);
};
export const Windpump: React.FC<{ x: number; y: number; s: number; f: number; c: string }> = ({ x, y, s, f, c }) => (<Cut t={`translate(${x} ${y}) scale(${s})`}><path d="M-46 20L-7 -260M46 20L7 -260M-36 -50L30 -120M36 -50L-30 -120M-24 -140L18 -200M24 -140L-18 -200" stroke={c} strokeWidth={9} strokeLinecap="round" /><path d="M0 -262L96 -282L96 -238Z" fill={c} />
  <g transform={`translate(0 -262) rotate(${f * 2.2})`}>{Array.from({ length: 10 }, (_, i) => <path key={i} transform={`rotate(${i * 36})`} d="M-5 -14L-16 -78L16 -78L5 -14Z" fill={mix(c, PAPER, 0.12)} />)}</g></Cut>);
export const Farm: React.FC<{ f: number; pal?: Pal; sun?: P; r?: number; cam?: number; pump?: number; back?: React.ReactNode; mid?: React.ReactNode; front?: React.ReactNode; wheat?: boolean; z?: number; at?: P; d?: P; gap?: P }> = ({ f, pal = DAY, sun = [1240, 440], r = 165, cam = 0, pump = 330, back, mid, front, wheat = true, z = 1, at = [W / 2, 640], d = [0, 0], gap }) => {
  const { tall } = useContext(View), c = (t: number) => mix(pal.mid, pal.deep, t), dark = mix(pal.deep, "#1C0A12", 0.62);
  return (<g transform={`translate(${at[0] + d[0]} ${at[1] + d[1]}) scale(${z}) translate(${-at[0]} ${-at[1]})`}>
    <Backlight x={sun[0]} y={sun[1]} r={r} c={pal.mid} deep={pal.deep} />
    {[[260, 330, 1], [900, 318, 0.7], [1720, 350, 1.1]].map(([x, y, s], i) => <Cut key={i} t={`translate(${((x - cam * 0.05 + f * 0.25 + 9000) % 2300) - 180} ${y}) scale(${s})`}><path d="M-120 0Q-116 -44 -66 -40Q-40 -84 14 -58Q60 -70 72 -30Q122 -30 124 0Z" fill={mix(pal.mid, PAPER, 0.55)} /></Cut>)}
    <Sheet pts={roll("h1", 640, 70, 210, cam * 0.12)} c={c(0.28)} />
    <Windpump x={((pump - cam * 0.3 + 60000) % 2400) - 200} y={705} s={0.95} f={f} c={c(0.72)} />
    <Sheet pts={roll("h2", 716, 40, 160, cam * 0.3)} c={c(0.5)} />{back}
    {wheat && <Wheat y={800} h={120} c="#F2C05A" f={f} cam={cam * 0.6} seed="w1" step={27} gap={gap} />}{mid}
    <Sheet pts={roll("h3", wheat ? 850 : 822, 16, 130, cam)} c={wheat ? "#B5702E" : c(0.86)} />{front}
    <Wheat y={1030} h={170} c={dark} f={f + 40} cam={cam * 1.5} seed="w3" step={44} near foot={tall ? 210 : 0} /></g>);
};
export const Gun: React.FC<{ x: number; y: number; s?: number; kick?: number; broken?: number; f: number; legs?: boolean }> = ({ x, y, s = 1, kick = 0, broken = 0, f, legs = true }) => (<Cut t={`translate(${x - kick * 14} ${y}) scale(${s}) rotate(${-kick * 3 + broken * 13})`}>
  {legs && <path d="M0 -118L-62 0M0 -118L58 0M0 -118L4 -6" stroke="#4A3B3A" strokeWidth={13} strokeLinecap="round" />}
  <path d="M-150 -118L-60 -146L-60 -122L-138 -88Z" fill="#7B4E2E" /><rect x={-66} y={-150} width={112} height={34} rx={6} fill="#4B5560" /><rect x={40} y={-158} width={190} height={44} rx={20} fill="#5F6C78" stroke="#A9B4BC" strokeWidth={2.5} /><rect x={226} y={-146} width={32} height={20} rx={4} fill="#2C333B" />
  <ellipse cx={-4} cy={-160} rx={62} ry={15} fill="#2C333B" stroke="#A9B4BC" strokeWidth={2.5} transform={`translate(0 ${-broken * 6}) rotate(${broken * -14})`} />
  {broken > 0 && <path d={"M-4 -170" + Array.from({ length: 9 }, (_, i) => `q${i % 2 ? -30 : 30} ${-7 * broken} 0 ${-15 * broken}`).join("")} transform={`rotate(${wave(f, 9) * 9 * broken} -4 -170)`} stroke="#D8DEE2" strokeWidth={6} fill="none" strokeLinecap="round" />}</Cut>);
export const Dust: React.FC<{ f: number; x: number; y: number; at?: number; n?: number; c?: string }> = ({ f, x, y, at, n = 9, c = "#F7D79A" }) => (<g filter="url(#disc)">{Array.from({ length: n }, (_, i) => { const life = 24, t = at === undefined ? ((f + i * 2.7) % life) / life : (f - at) / life; if (t < 0 || t >= 1) return null; const a = random(`du${i}`); return <circle key={i} cx={x + (at === undefined ? -t * 190 - a * 40 : (a - 0.5) * 420 * Math.sqrt(t) * 1.3)} cy={y - t * (40 + 70 * random(`dv${i}`))} r={(15 + 21 * a) * Math.sin(Math.PI * Math.min(1, t * 0.86 + 0.14))} fill={mix(c, "#B5702E", random(`dw${i}`) * 0.35)} />; })}</g>);
export const Bang: React.FC<{ f: number; at: number; to: number; x: number; tx?: number; y: number; s?: number; children: string }> = ({ f, at, to, x, tx, y, s = 1, children }) => { const { tall } = useContext(View); return (f < at || f > to ? null : <Cut t={`translate(${tall && tx !== undefined ? tx : x} ${y}) scale(${pop(f, at) * s}) rotate(${-8 + wave(f, 12) * 3})`}><text textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={120} fill={ACCENT} stroke={PAPER} strokeWidth={20} strokeLinejoin="round" paintOrder="stroke">{children}</text></Cut>); };
