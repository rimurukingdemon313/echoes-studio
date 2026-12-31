// LOVE 3: a plug whose cord is one centimetre too short, and a match who loves a cold candle. No words.
import React from "react";
import { FONT, clamp, k, mix, pop, hit } from "./kit";
import { Cut } from "./paper";
import { GOLD, INK } from "./mini";
import { Mug } from "./Minis6";
import { Pow } from "./Blocks2";
import { Heart, Legs } from "./Quiet";
import { Burst, Joy, Sign } from "./Love2";
import { Sky, ease, one, w, seam } from "./Loops";

const span = (f: number, a: number, b: number) => clamp((f - a) / (b - a));
const Tear: React.FC<{ x: number; y: number; f: number }> = ({ x, y, f }) => <path transform={`translate(${x} ${y + (f % 24) * 9})`} d="M0 -24Q20 6 0 18Q-20 6 0 -24Z" fill="#8AD8FF" />;

// ---------- 1. PLUG: so close to her, and the cord ends
export const PLUG_LEN = 430; const REACH = 882, SOCK = 1216, Z = 0.86, CLICK = 346;
const Plug: React.FC<{ f: number }> = ({ f }) => {
  const done = f >= CLICK, gone = f >= 206 && f < 240;
  // where he is: run, jerk, stretch; run-up and jump; pull; whoosh; crawl back
  const x = f < 12 ? k(f, [0, 12], [704, REACH]) : f < 60 ? REACH + Math.sin(f * 1.7) * 3 * span(f, 24, 34) - hit(f, 12, 8) * 26 : f < 76 ? k(ease(span(f, 60, 74)), [0, 1], [REACH, 704]) : f < 92 ? k(span(f, 78, 92), [0, 1], [704, REACH + 10]) : f < 122 ? k(ease(span(f, 92, 112)), [0, 1], [REACH + 10, 730]) : f < 190 ? k(span(f, 124, 186), [0, 1], [730, REACH + 24]) + Math.sin(f * 1.4) * 3 : f < 206 ? REACH + 24 - span(f, 192, 206) ** 2 * 1100 : f < 240 ? -300 : f < 268 ? k(ease(span(f, 240, 268)), [0, 1], [380, REACH - 10]) : REACH - 10;
  const jumpY = f >= 78 && f < 92 ? Math.sin(span(f, 78, 92) * Math.PI * 0.6) * 200 : f >= 92 && f < 112 ? 190 * (1 - span(f, 92, 112) ** 2) : 0, rot = f >= 78 && f < 92 ? -10 : f >= 92 && f < 112 ? k(span(f, 92, 112), [0, 1], [0, -360]) : f >= 124 && f < 190 ? 12 : f >= 192 && f < 206 ? -18 : f >= 240 && f < 268 ? 14 : 0, tight = (f >= 12 && f < 60) || (f >= 90 && f < 96) || (f >= 124 && f < 206), pull = f >= 124 && f < 190;
  const sad = span(f, 268, 280) * (1 - span(f, 306, 316)), shy = f >= 212 && f < 240, sx = f < 318 ? SOCK : SOCK - ease(span(f, 318, CLICK)) * 116, shake = f >= 296 && f < 316 ? Math.sin(f * 2.6) * 9 : 0, free = f >= 314, hopY = f >= 318 && f < CLICK ? Math.abs(Math.sin(((f - 318) / 28) * Math.PI * 2)) * 46 : 0;
  const lit = done ? 1 : 0, bg = done ? mix("#2C489E", "#FFB84A", span(f, CLICK, CLICK + 10)) : "#2C489E", beat = done ? 1 + 0.04 * Math.max(0, Math.sin((f - CLICK) / 4.6)) + 0.1 * hit(f, CLICK, 8) : 1, Y = 795, drag = pull ? span(f, 124, 186) : 0, lampX = f < 124 ? -100 : f < 192 ? k(drag, [0, 1], [470, 684]) : 684 - span(f, 192, 206) ** 2 * 1100;
  const bulbs = Array.from({ length: 9 }, (_, i) => { const u = i / 8; return [520 + u * 880, 60 + Math.sin(u * Math.PI * 2) ** 2 * 86 + 40] as number[]; });
  return <g><Sky c={bg} /><Joy f={f} at={CLICK} y={620} c="#FFE48A" />
    {!done && <g><path d="M1040 200V560H1340V200Z" fill="#101A40" stroke="#3A4A8A" strokeWidth={14} transform="translate(-390 60) scale(0.9)" /><path d="M618 330Q700 300 690 400Q760 390 770 470" stroke="#1C2A5E" strokeWidth={20} fill="none" />{[[640, 300], [700, 470], [760, 320], [790, 440]].map(([x0, y0]) => <circle key={x0} cx={x0} cy={y0} r={6} fill="#C8D4FF" />)}</g>}
    <path d={`M${bulbs.map(([a, b]) => `${a} ${b - 34}`).join("L")}`} stroke={INK} strokeWidth={9} fill="none" />{bulbs.map(([a, b], i) => { const on = done && f > CLICK + 4 + i * 2, c = ["#FF5A6A", GOLD, "#7CF29A", "#6AC8FF", "#FF8AD0"][i % 5]; return <g key={i}>{on && <circle cx={a} cy={b + 12} r={64} fill={c} opacity={0.35} />}<Cut><path d={`M${a - 11} ${b - 36}h22v18h-22Z`} fill="#5A6478" /><circle cx={a} cy={b + 8} r={30} fill={on ? c : "#5A6894"} stroke={on ? "#FFFFFF" : "#7A88B4"} strokeWidth={5} /></Cut></g>; })}
    <g filter="url(#sheet)"><path d="M-300 960H2300V2300H-300Z" fill={done ? "#C8643A" : "#10183A"} /></g><path d="M-300 960H2300" stroke={done ? "#FFD89A" : "#3A4A8A"} strokeWidth={16} />
    {/* what hangs on the other end */}
    {pull || (f >= 192 && f < 206) ? <g transform={`translate(${lampX} 960) rotate(${pull ? 9 : -14})`}><Cut><path d="M-70 0H70L56 -24H-56ZM-9 -20V-380H9V-20Z" fill="#5A6478" /><path d="M-96 -360L-56 -510H56L96 -360Z" fill="#8A5AC8" stroke="#B88AF0" strokeWidth={6} /></Cut><Mug f={f} y={-436} s={0.36} lid="#8A5AC8" mouth={-0.8} open={0.6} brow={-1.2} /></g> : null}
    {/* the cord */}
    {!gone && (() => { const bx = x - 100 * beat, by = Y - jumpY + (rot > 0 ? -16 : 0), to = pull || (f >= 192 && f < 206) ? lampX : 380, ty = pull || (f >= 192 && f < 206) ? 940 : 900; return <path d={tight ? `M${bx} ${by}L${to} ${ty}` : `M${bx} ${by}Q${bx - 90} ${930} ${(bx + to) / 2} 944T${to - 60} ${ty}`} stroke={done ? "#5A3420" : "#F08A2E"} strokeWidth={tight ? 17 : 22} fill="none" strokeLinecap="round" />; })()}
    {(() => { const socket = <g key="s" transform={`translate(${sx + shake} ${Y - hopY}) scale(${beat * Z})`}>{free && !done && <Legs f={f} go={f > 316 ? 1 : 0} c={INK} y={138} gap={90} />}{free && done && <Legs f={f} go={0} c={INK} y={138} gap={90} />}
      <Cut><rect x={-140} y={-170} width={280} height={320} rx={44} fill="#F4EEE0" stroke="#FFFFFF" strokeWidth={8} /><rect x={-112} y={-142} width={224} height={264} rx={30} fill="#FFFBF0" /></Cut><path d="M-142 -52h64M-142 30h64" stroke={INK} strokeWidth={22} />{[[-104, -134], [104, -134], [-104, 114], [104, 114]].map(([a, b], i) => <circle key={i} cx={a} cy={b} r={10} fill="#B8B0A0" />)}
      <Mug f={f} x={26} y={-60} s={0.78} lid="#FFFBF0" look={done ? [-0.7, 0] : shy || sad > 0.4 ? [-0.6, 0.8] : f >= 92 && f < 112 ? [-0.5, -0.8] : [-0.95, 0.1]} mouth={done ? 1 : shy || sad > 0.3 ? -0.8 : f >= 296 ? 0.3 : (f >= 92 && f < 122) || (f >= 192 && f < 212) ? -0.6 : 0.7} open={done ? 0.5 : (f >= 92 && f < 110) || (f >= 192 && f < 210) ? 0.7 : 0} brow={shy || sad > 0.3 ? -1.1 : f >= 296 && !done ? 0.9 : 0} /></g>;
      const plug = gone ? null : <g key="p" transform={`translate(${x} ${Y - jumpY}) rotate(${rot}) scale(${beat * Z * (1 + (f >= 24 && f < 60 ? 0.05 : 0) + (pull ? 0.04 : 0))} ${beat * Z * (1 - (f >= 24 && f < 60 ? 0.04 : 0))})`}><Legs f={f} go={f < 12 || (f >= 60 && f < 78) || pull || (f >= 240 && f < 268) ? 1 : 0} c={INK} y={138} gap={90} />
      <path d="M96 -52H214M96 30H214" stroke="#D8E0EC" strokeWidth={24} strokeLinecap="round" /><path d="M100 -58H210M100 24H210" stroke="#FFFFFF" strokeWidth={7} strokeLinecap="round" />
      <Cut><path d="M-120 -30Q-120 -120 -30 -130H70Q112 -130 112 -90V80Q112 120 70 120H-30Q-120 110 -120 20Z" fill="#FF8A2E" stroke="#FFC08A" strokeWidth={8} /></Cut><Mug f={f} x={-6} y={-32} s={0.8} lid="#FF8A2E" look={sad > 0.4 ? [0.2, 0.9] : f >= 240 && f < 268 ? [0.6, 0.6] : [0.95, 0]} mouth={done ? 1 : f < 12 ? 0.9 : (f >= 24 && f < 60) || pull ? -0.3 : sad > 0.3 || (f >= 92 && f < 122) || (f >= 240 && f < 290) || f >= 190 ? -0.8 : 0.7} brow={done ? 0 : (f >= 24 && f < 92) || pull ? 1 : sad > 0.3 || f >= 92 ? -1.1 : 0} open={done ? 0.5 : f < 10 ? 0.3 : (f >= 12 && f < 22) || (f >= 92 && f < 112) || (f >= 190 && f < 206) ? 0.8 : 0} />{((f >= 28 && f < 60) || pull) && [0, 1].map((i) => <path key={i} transform={`translate(${-70 - i * 34} ${-150 - ((f * 5 + i * 26) % 52)}) rotate(-30)`} d="M0 -16Q13 4 0 12Q-13 4 0 -16Z" fill="#8AD8FF" />)}</g>;
      return f >= 318 ? [plug, socket] : [socket, plug]; })()}
    {f >= 314 && f < 336 && [[-1, -1.6], [1, -1.4], [-1, -0.6], [1, -0.5]].map(([a, b], i) => <circle key={i} cx={SOCK + a * (110 + (f - 314) * 9)} cy={Y + b * 90 - (f - 314) * 9 + (f - 314) ** 2 * 0.9} r={14} fill="#D8D0C0" stroke={INK} strokeWidth={4} />)}
    {/* one centimetre */}
    {((f >= 28 && f < 60) || (f >= 170 && f < 190)) && (() => { const a = x + 187, b = SOCK - 122, near = f > 100; return <g transform={`translate(0 ${pop(f, near ? 170 : 28) * 6 - 6})`}><path d={`M${a} ${Y - 118}v-54M${b} ${Y - 118}v-54`} stroke="#FFFFFF" strokeWidth={8} strokeLinecap="round" /><text x={(a + b) / 2} y={Y - 196} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={near ? 84 : 78} fill={near ? "#FF5A6A" : "#FFFFFF"} stroke={INK} strokeWidth={18} paintOrder="stroke" strokeLinejoin="round">{near ? "1 mm" : "1 cm"}</text></g>; })()}
    {f >= 92 && f < 98 && <Pow x={740} y={600} s={1.4 * (1 - (f - 92) / 7)} f={f} />}{sad > 0.3 && <><Tear x={x - 60} y={Y - 20} f={f} /><Tear x={SOCK + 74} y={Y - 40} f={f + 11} /></>}{shy && <Tear x={SOCK - 20} y={Y - 40} f={f} />}
    <Burst f={f} at={CLICK} y={620} pow={2} />
  </g>; };

// ---------- 2. MATCH: he can only shine once
export const MATCH_LEN = 440; const STRIKE = 176, LIT = 232, OUT = 262, WARM = 344;
const Flame: React.FC<{ f: number; s?: number }> = ({ f, s = 1 }) => <g transform={`scale(${s * (1 + Math.sin(f * 0.9) * 0.05)} ${s * (1 + Math.sin(f * 1.3) * 0.08)}) rotate(${Math.sin(f / 4) * 4})`}><Cut><path d="M0 40Q-74 30 -66 -40Q-58 -96 0 -170Q58 -96 66 -40Q74 30 0 40Z" fill="#FF8A2E" /><path d="M0 34Q-44 24 -40 -24Q-34 -60 0 -110Q34 -60 40 -24Q44 24 0 34Z" fill={GOLD} /></Cut></g>;
const Match: React.FC<{ f: number }> = ({ f }) => {
  const burning = f >= STRIKE + 10 && f < OUT, burnt = f >= OUT, wake = f >= WARM, lit = f >= LIT, glow = f < STRIKE + 10 ? 0 : burning ? 0.55 : lit ? (wake ? 1 : 0.62) : 0, bg = mix("#22386E", wake ? "#FF9A5A" : "#8A4A6A", glow), cold = !lit, shiver = cold ? Math.sin(f * 2.4) * 5 : 0, CX = 1170, G = 960;
  const mx = f < 20 ? 780 : f < 46 ? k(ease(span(f, 20, 40)), [0, 1], [780, 890]) : f < 108 ? 890 : f < 136 ? k(ease(span(f, 108, 132)), [0, 1], [890, 790]) : f < STRIKE - 4 ? 790 : f < STRIKE + 12 ? k(span(f, STRIKE - 4, STRIKE + 12), [0, 1], [790, 860]) : f < LIT - 14 ? 860 : f < OUT ? 900 : k(ease(span(f, OUT, OUT + 26)), [0, 1], [900, 846]);
  const lean = f >= 44 && f < 58 ? 14 * Math.sin(span(f, 44, 58) * Math.PI) : f >= 70 && f < 104 ? 9 : f >= LIT - 14 && f < LIT + 10 ? 30 * Math.sin(span(f, LIT - 14, LIT + 10) * Math.PI) : f >= STRIKE - 4 && f < STRIKE + 12 ? -13 * Math.sin(span(f, STRIKE - 4, STRIKE + 12) * Math.PI) : burnt && !wake ? k(ease(span(f, OUT, OUT + 26)), [0, 1], [0, 13]) : wake ? 6 : 0;
  const scarf = f >= 52, breath = f >= 72 && f < 102, idea = f >= 138 && f < 168, sorry = f >= OUT + 8 && f < WARM, bend = sorry ? ease(span(f, 290, 316)) * -8 : wake ? -6 : 0, headC = burnt ? "#3A3040" : "#E8303A", wood = burnt ? "#8A7060" : "#F0C890", beat = wake ? 1 + 0.035 * Math.max(0, Math.sin((f - WARM) / 4.6)) : 1, wax = ease(span(f, 300, WARM));
  return <g><Sky c={bg} />{glow > 0 && <g opacity={0.5 + 0.1 * Math.sin(f / 3)}>{[520, 380, 250].map((r, i) => <circle key={r} cx={burning && !lit ? mx : lit && f < OUT ? 1030 : CX - (wake ? 130 : 0)} cy={wake ? 470 : 380} r={r * (wake ? 1.3 : 1) * (0.7 + glow * 0.4)} fill="#FFD27A" opacity={0.2 + i * 0.1} />)}</g>}
    {wake && <g transform={`translate(1030 520) scale(${ease(span(f, WARM, WARM + 16)) * 9 * beat})`}><Heart x={0} y={0} s={1} c="#FFC46A" o={0.75} /></g>}
    <Cut><path d="M590 -60H860V330H590Z" fill="#14224E" stroke={mix("#4A5EA0", "#FFC08A", glow)} strokeWidth={18} /></Cut><path d="M725 -52V322M596 135H854" stroke={mix("#4A5EA0", "#FFC08A", glow)} strokeWidth={13} />{Array.from({ length: 10 }, (_, i) => <circle key={i} cx={608 + ((i * 97 + f * 1.6) % 236)} cy={-44 + ((i * 131 + f * 5) % 356)} r={7 + (i % 3) * 2} fill="#FFFFFF" />)}
    <g filter="url(#sheet)"><path d={`M-300 ${G}H2300V2300H-300Z`} fill={mix("#141E44", "#8A3A2E", glow)} /></g><path d={`M-300 ${G}H2300`} stroke={mix("#4A5EA0", "#FFC08A", glow)} strokeWidth={13} />
    {/* the box he lives in */}
    <g transform={`translate(742 ${G + 60})`}><Cut><path d="M-150 -70H150V70H-150Z" fill="#3A7AD8" stroke="#8AB8FF" strokeWidth={7} /><path d="M-150 -70H150V-34H-150Z" fill="#7A3A2E" /></Cut><Heart x={0} y={22} s={0.62} c="#FFFFFF" /></g>
    {/* the candle */}
    <g transform={`translate(${CX + shiver} ${G}) rotate(${bend}) scale(${beat})`}>
      <Cut><path d={`M-150 26Q-160 -26 -112 -30H112Q160 -26 150 26Z`} fill="#C89A4A" stroke="#FFE0A0" strokeWidth={6} /><path d={`M-104 -20V-${470}Q-104 -500 -60 -504Q0 -488 60 -506Q104 -500 104 -468V-20Z`} fill={mix("#BCD4F4", "#FFF0D8", lit ? 1 : 0)} stroke="#FFFFFF" strokeWidth={7} /></Cut>
      <path d="M0 -500V-548" stroke={INK} strokeWidth={13} strokeLinecap="round" />{lit && <g transform="translate(0 -566)"><Flame f={f} s={ease(span(f, LIT, LIT + 10)) * 1.05} /></g>}
      {lit && [[-104, -430, 90], [96, -400, 130], [40, -486, 60]].map(([a, b, l], i) => <path key={i} d={`M${a} ${b}v${l * span(f, LIT + 10 + i * 12, 330)}`} stroke="#FFFFFF" strokeWidth={26} strokeLinecap="round" />)}
      {scarf && <g transform={`translate(0 -190) scale(${1.06})`}><Cut><path d="M-118 -30Q0 10 118 -30V26Q0 66 -118 26Z" fill="#E8303A" stroke="#FF9AA0" strokeWidth={6} /><path d="M40 20H100L112 150H48Z" fill="#E8303A" stroke="#FF9AA0" strokeWidth={6} /></Cut></g>}
      <Mug f={f} x={-8} y={-360} s={0.78} lid={lit ? "#FFF0D8" : "#BCD4F4"} look={sorry ? [-0.8, 0.8] : wake ? [-0.8, -0.1] : [-0.9, cold && f < 20 ? 0.4 : 0]} mouth={wake ? 1 : sorry ? -0.8 : lit ? 0.9 : f >= 54 && f < 66 ? 0.5 : -0.5} brow={wake || (lit && !sorry) ? 0 : -1.1} open={wake ? 0.4 : lit && f < OUT ? 0.5 : sorry && f < 286 ? 0.5 : 0} blink={cold && f < 14 ? 1 : undefined} />{cold && [0, 1].map((i) => <path key={i} d={`M${i ? 134 : -134} ${-440 + i * 40}q${i ? 22 : -22} 20 0 40t0 40`} stroke="#DCEAFF" strokeWidth={9} fill="none" strokeLinecap="round" transform={`translate(${Math.sin(f * 1.6) * 6} 0)`} />)}
    </g>
    {/* the match */}
    <g transform={`translate(${mx} ${G}) rotate(${lean}) scale(${beat})`}>
      <Legs f={f} go={(f >= 20 && f < 40) || (f >= 108 && f < 132) || (f >= STRIKE - 4 && f < STRIKE + 12) ? 1 : 0} c={INK} y={-54} gap={46} />
      <Cut><path d="M-38 -50V-420H38V-50Z" fill={wood} stroke={burnt ? "#A89080" : "#FFE8C0"} strokeWidth={6} />{burnt && <path d="M-38 -420H38V-250L20 -280L0 -240L-18 -284L-38 -246Z" fill="#2A2230" />}</Cut>
      {!scarf && <g transform="translate(0 -300) scale(0.5)"><Cut><path d="M-118 -30Q0 10 118 -30V26Q0 66 -118 26Z" fill="#E8303A" stroke="#FF9AA0" strokeWidth={6} /></Cut></g>}
      {burning && <g transform="translate(0 -590)"><Flame f={f} s={1.25 * ease(span(f, STRIKE + 10, STRIKE + 20)) * (1 - 0.6 * span(f, OUT - 12, OUT))} /></g>}
      <Cut><path d="M-112 -470Q-112 -590 0 -596Q112 -590 112 -470Q112 -376 0 -370Q-112 -376 -112 -470Z" fill={headC} stroke={burnt ? "#6A5C74" : "#FF9AA0"} strokeWidth={7} /></Cut>
      <Mug f={f} x={0} y={-502} s={0.72} lid={headC} look={wake ? [0.8, 0] : f >= 136 && f < STRIKE - 4 ? [-0.4, 0.95] : [0.9, 0]} mouth={wake ? 1 : burnt ? -0.2 : burning ? 0.9 : breath ? 0.2 : f >= 100 && f < 136 ? -0.6 : f >= 136 && f < STRIKE ? 0.1 : 0.4} brow={burnt && !wake ? -0.6 : f >= 158 && f < LIT ? 0.8 : f < 136 ? -0.7 : 0} open={wake ? 0.4 : breath ? 0.35 : burning ? 0.4 : 0} blink={burnt && !wake ? 1 : undefined} />
      {burnt && !wake && [0, 1, 2].map((i) => { const u = ((f - OUT + i * 14) % 42) / 42; return <circle key={i} cx={Math.sin(u * 6 + i) * 20} cy={-600 - u * 170} r={16 + u * 26} fill="#D8D0E0" opacity={0.6 * (1 - u)} />; })}
    </g>
    {breath && [0, 1, 2].map((i) => { const u = ((f - 72 + i * 9) % 27) / 27; return <circle key={i} cx={990 + u * 100} cy={500 - u * 30} r={14 + u * 26} fill="#FFFFFF" opacity={0.7 * (1 - u)} />; })}
    {idea && <g transform={`translate(800 170) scale(${pop(f, 138)})`}><Cut><path d="M-120 0A120 104 0 1 1 60 90L20 160L4 100A120 104 0 0 1 -120 0Z" fill="#FFFFFF" /></Cut><g transform="translate(0 44) scale(0.8)"><Flame f={f} /></g></g>}
    {f >= STRIKE && f < STRIKE + 14 && Array.from({ length: 12 }, (_, i) => <path key={i} transform={`translate(${mx - 60 + Math.cos(i * 0.9) * (f - STRIKE) * 15} ${G - 20 - Math.abs(Math.sin(i * 1.7)) * (f - STRIKE) * 22}) rotate(${i * 50})`} d="M0 -20L6 -6L20 0L6 6L0 20L-6 6L-20 0L-6 -6Z" fill={i % 2 ? GOLD : "#FFFFFF"} />)}
    {f >= STRIKE + 9 && f < STRIKE + 18 && <Pow x={mx} y={400} s={2.4 * (1 - (f - STRIKE - 9) / 10)} f={f} />}
    {/* her wax runs round his feet and holds him */}
    {wax > 0 && <g><path d={`M${CX - 90} ${G + 8}Q${CX - 160 - wax * 60} ${G - 40 * wax} ${CX - 100 - wax * 190} ${G - 26 * wax}T${CX - 100 - wax * 250} ${G + 14}Z`} fill="#FFF0D8" /><path d={`M${mx - 70 * wax} ${G + 14}Q${mx} ${G - 90 * wax} ${mx + 70 * wax} ${G + 14}Z`} fill="#FFF0D8" stroke="#FFFFFF" strokeWidth={6} /></g>}
    {sorry && f > 280 && <Tear x={CX - 70} y={640} f={f} />}
    <Burst f={f} at={WARM} y={480} pow={0} n={14} />
  </g>; };

export const LOVE3: [string, React.FC, number][] = [["Plug-short", one(PLUG_LEN, seam(PLUG_LEN, Plug), "plug"), PLUG_LEN], ["Match-short", one(MATCH_LEN, seam(MATCH_LEN, Match), "match"), MATCH_LEN]];
void Sign;
