// RESCUE: he has a wooden sword, the dragon has fire, and the door was open all the time. The two halves again. No words but one.
import React from "react";
import { FONT, clamp, k, mix, pop, hit } from "./kit";
import { Cut } from "./paper";
import { GOLD, INK } from "./mini";
import { Dragon, Fire } from "./Aura";
import { Cat } from "./Fall";
import { Heart } from "./Quiet";
import { Burst, Sign } from "./Love2";
import { Sky, ease, one, seam } from "./Loops";
import { Hf, PINK, RED, Spark, span } from "./Half2";

export const RES_LEN = 446; const FIRE = 22, BOX = 76, PUFF = 112, FLICK = 124, LAND = 148, GRAB = 170, SIGH = 212, DOOR = 236, SIT = 268, TAME = 276, MEET = 322, G = 965, HY = G - 119;
const hump = (u: number) => Math.sin(clamp(u) * Math.PI);
const Sword: React.FC<{ rot: number; len?: number }> = ({ rot, len = 1 }) => <g transform={`translate(20 20) rotate(${rot})`}><Cut><path d={`M-17 0V${-250 * len}L0 ${-290 * len}L17 ${-250 * len}V0Z`} fill="#C88A4E" stroke="#F0C890" strokeWidth={6} /><path d="M-58 -8H58V18H-58ZM-14 18H14V70H-14Z" fill="#8A5A2E" /></Cut></g>;
const Pot: React.FC<{ rot?: number }> = ({ rot = -8 }) => <g transform={`translate(-124 -226) rotate(${rot})`}><Cut><path d="M-118 14H-196V-14H-118Z" fill="#3A4258" /><path d="M-112 26Q-116 -92 0 -96Q116 -92 112 26Z" fill="#98A4C0" stroke="#D8E2F4" strokeWidth={8} /><path d="M-122 12H122V36H-122Z" fill="#6E7A98" /></Cut></g>;
const Crate: React.FC<{ x: number; y: number; rot?: number; s?: number; children?: React.ReactNode }> = ({ x, y, rot = 0, s = 1, children }) => <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>{children}<Cut><path d="M-104 -66H104V68H-104Z" fill="#D8A468" stroke="#F4D0A0" strokeWidth={7} /><path d="M-104 -66H104V-42H-104Z" fill="#B8824A" /></Cut><text y={34} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={58} fill={INK}>NOT ME</text></g>;
const Cloud: React.FC<{ x: number; y: number; s: number; o?: number }> = ({ x, y, s, o = 1 }) => <g transform={`translate(${x} ${y}) scale(${s})`} opacity={o}><Cut><path d="M-150 40Q-190 40 -186 0Q-180 -40 -130 -36Q-110 -96 -40 -90Q10 -130 70 -86Q140 -90 148 -30Q196 -26 190 10Q184 42 150 40Z" fill="#FFFFFF" /></Cut></g>;

const Rescue: React.FC<{ f: number }> = ({ f }) => {
  if (f >= MEET) { const g = f - MEET, dy = Math.sin(g / 9) * 22, beat = 1 + 0.06 * Math.max(0, Math.sin(g / 4.6)) + 0.3 * hit(f, MEET, 8), up = (1 - ease(span(g, 0, 16))) * 260, S = 0.66 * beat, Y = 660 + dy + up;
    return <g><Sky c="#58BDF4" />{[[620, 60, 0.7, 4], [1250, 200, 0.9, 6], [760, 560, 0.8, 9], [1300, 760, 1.1, 11], [640, 900, 1.2, 14]].map(([x, y, s, v], i) => <Cloud key={i} x={((x - 300 - g * v + 14000) % 1300) + 300} y={y} s={s} />)}
      <g filter="url(#sheet)"><path d="M-300 1080Q400 980 960 1070T2300 1060V2300H-300Z" fill="#4AB86A" /></g>
      {g > 46 && <Crate x={1500 - (g - 46) * 11} y={70 + Math.sin(g / 7) * 26} rot={Math.sin(g / 9) * 10} s={0.8}><Cat x={0} y={-84} s={0.44} f={f} go={0} cool={1} face={{ look: [-0.6, 0.4], blink: 0, mouth: 1, open: 0 }} /></Crate>}
      <Dragon x={960} y={Y} s={0.8} f={f * 3} nice={0.5} open={0.3} look={[Math.sin(g / 16) * 0.6, -0.3]} c="#2FA85A" />
      <g transform={`translate(960 ${Y - 402}) rotate(${Math.sin(g / 9) * 4}) scale(${S})`}><Hf f={f} c={RED} x={0} y={0} dir={1} legs={false} mouth={1} o={0.6} look={[0.9, 0]} /><Hf f={f} c={PINK} x={0} y={0} dir={-1} legs={false} mouth={1} o={0.5} look={[0.6, 0]}><Pot rot={8} /></Hf></g>
      <Cloud x={960} y={Y + 296} s={1.5} /><Cloud x={760} y={Y + 330} s={0.8} /><Cloud x={1170} y={Y + 336} s={0.9} /><Burst f={f} at={MEET} y={360} />{[0, 1, 2, 3, 4].map((i) => { const u = ((g + i * 13) % 60) / 60; return <Heart key={i} x={960 + (i % 2 ? 1 : -1) * (200 + u * 160)} y={330 - u * 420 + i * 20} s={1.7 * hump(u)} c={i % 2 ? "#FFFFFF" : "#FF5A7A"} />; })}</g>; }
  const dim = span(f, GRAB + 14, GRAB + 28) * (1 - span(f, DOOR, DOOR + 10)), tame = f >= TAME, shock = hit(f, SIT, 10), burnt = span(f, FIRE + 9, FIRE + 12) * (1 - span(f, 62, 72)), sha = shock * Math.sin(f * 2.4) * 12;
  // he
  let x = 752, y = HY, rot = 0, go = 0, sw = -30, look: [number, number] = [0.9, -0.5], mouth = 0.7, brow = 0.7, o = 0;
  if (f < 14) { x = k(clamp(f / 12), [0, 1], [742, 756]); go = 1; o = 0.6; sw = 40 + Math.sin(f) * 14; y -= Math.abs(Math.sin(f / 2.6)) * 16; }
  else if (f < BOX) { sw = f < FIRE ? k(hump((f - 14) / 8), [0, 1], [30, 95]) : 34; if (burnt > 0.5) { look = f < 50 ? [0, 0] : [0.2, 0.2]; mouth = -0.4; brow = -0.4; } if (f > 60) rot = Math.sin(f * 2) * 5 * (1 - span(f, 68, 74)); }
  else if (f < FLICK) { const sneak = f > 86 && f < 104; x = 756 + ease(span(f, 86, 104)) * 32; go = sneak ? 0.8 : 0; brow = 0; mouth = f > PUFF + 2 ? 0.9 : 0.5; look = f > PUFF + 2 ? [0.4, -0.6] : [0.9, 0]; }
  else if (f < LAND) { const u = (f - FLICK) / (LAND - FLICK); x = 788 - u * 36 - Math.sin(u * Math.PI) * 40; y = HY - Math.sin(u * Math.PI) * 1500; rot = -u * 540; mouth = -0.9; o = 1; brow = -1; look = [0, 0]; }
  else if (f < GRAB) { rot = 180 * (1 - ease(span(f, LAND + 8, LAND + 16))); y = rot > 90 ? G - 128 : HY; x = 752; mouth = f < LAND + 12 ? -0.7 : 0.4; brow = f < LAND + 12 ? -1 : 1.2; look = f < LAND + 12 ? [0, 0] : [0.9, -0.5]; if (f > LAND + 12) sw = 60; }
  else if (f < TAME) { const u = ease(span(f, GRAB, GRAB + 16)); x = k(u, [0, 1], [752, 960]) + Math.sin(f / 7) * 26 * u; y = k(u, [0, 1], [HY, 176]) - hump(u) * 60; rot = u * 180 + Math.sin(f / 7) * 12 * u; mouth = f < SIT ? -0.9 : 0; o = f < SIT ? 0.9 : 0; brow = -1.1; look = f > SIGH + 22 ? [0.8, 0.6] : [0, 0.7]; }
  else { const u = clamp((f - TAME) / 12) ** 2, b = hump(span(f, TAME + 12, TAME + 22)); x = k(ease(span(f, TAME, TAME + 14)), [0, 1], [960, 800]); y = k(u, [0, 1], [176, HY]) - b * 70; rot = 180 + ease(span(f, TAME, TAME + 13)) * 180; mouth = f > TAME + 22 ? 0.9 : -0.4; brow = -0.6 * (1 - span(f, TAME + 18, TAME + 24)); look = [0.9, 0]; o = f > TAME + 24 ? 0.4 : 0; }
  const armed = f < FIRE + 9 ? 1 : (f > LAND + 12 && f < GRAB + 4) ? 1 : 0, boxed = f >= BOX && f < PUFF;
  // she
  const inside = f < SIGH + 18, drop = ease(span(f, SIGH + 14, SIGH + 20)), bored = f > SIGH - 4 && f < SIT - 6, walk = ease(span(f, DOOR + 6, DOOR + 24)), come = ease(span(f, TAME + 20, MEET - 2)), sx = 1236 - walk * 90 - come * 346, leaf = 1 - 0.86 * ease(span(f, DOOR, DOOR + 8));
  const eats = f > GRAB + 12 && f < SIT, eye: number[] = tame ? [0.7, 0.4] : f >= SIT ? [1, 0.2] : f > GRAB + 6 ? [0, -1] : f > FLICK && f < LAND ? [-0.5, -1] : [-0.9, 0.7];
  return <g><Sky c={mix("#6A5AD0", "#1C1546", dim)} /><g transform={`translate(${sha} 0)`}>
    <Cut><circle cx={690} cy={120} r={86} fill="#FFF0B8" /></Cut>{Array.from({ length: 14 }, (_, i) => i).filter((i) => Math.hypot(580 + ((i * 197) % 520) - 690, -240 + ((i * 131) % 560)) > 110).map((i) => <circle key={i} cx={580 + ((i * 197) % 520)} cy={-120 + ((i * 131) % 560)} r={4 + (i % 3) * 2} fill="#FFFFFF" opacity={0.8} />)}
    <g filter="url(#sheet)"><path d="M-300 760L520 560L700 720L860 540L1100 760L1300 620L2300 780V2300H-300Z" fill={mix("#4A3AA8", "#150F38", dim)} /></g><g filter="url(#sheet)"><path d={`M-300 ${G}Q960 ${G - 18} 2300 ${G}V2300H-300Z`} fill={mix("#33267E", "#0E0A28", dim)} /></g>
    {/* the dragon */}
    <Dragon x={940} y={tame ? 713 + hump(span(f, TAME, TAME + 9)) * 40 : 713 - (f >= PUFF - 6 && f < PUFF + 6 ? 10 : 0)} s={0.7} f={f} c="#2FA85A" nice={tame ? 1 : 0} brow={f >= SIT ? -1.6 : f > 84 && f < PUFF ? 0.3 : 1.2} lid={f > 86 && f < PUFF - 4 ? 0.5 : 0} look={eye} sq={tame ? 1 - hump(span(f, TAME, TAME + 9)) * 0.12 : 1} open={eats ? 0.85 + 0.15 * Math.sin(f / 3) : f >= SIT && !tame ? 0.1 : tame ? 0.35 : f >= FIRE - 4 && f < FIRE + 14 ? 1 : f >= PUFF - 3 && f < PUFF + 8 ? 0.35 : 0.1} armR={0} />
    {f >= GRAB - 5 && f < TAME + 3 && (() => { const a = (rot * Math.PI) / 180, fx = x - 30 * Math.cos(a) - 108 * Math.sin(a), fy = y - 30 * Math.sin(a) + 108 * Math.cos(a), g = f < GRAB ? span(f, GRAB - 5, GRAB) : 1 - span(f, SIT + 4, TAME + 3), d = `M862 900C${590 + Math.sin(f / 7) * 12} 860 600 ${Math.min(fy, 700) - 40} ${fx} ${fy}`; return <g fill="none" strokeLinecap="round"><path d={d} pathLength={100} stroke="#8AE0A0" strokeWidth={50} strokeDasharray={`${g * 100} 200`} /><path d={d} pathLength={100} stroke="#2FA85A" strokeWidth={38} strokeDasharray={`${g * 100} 200`} />{g > 0.98 && <path d={`M${fx - 26} ${fy + 16}Q${fx} ${fy + 34} ${fx + 30} ${fy + 8}`} stroke="#8AE0A0" strokeWidth={34} />}{g > 0.98 && <path d={`M${fx - 26} ${fy + 16}Q${fx} ${fy + 34} ${fx + 30} ${fy + 8}`} stroke="#2FA85A" strokeWidth={24} />}</g>; })()}
    {/* the tower, and a door with a sign */}
    <Cut><path d={`M1140 ${G + 4}V-40H1340V${G + 4}Z`} fill="#B4A8D4" stroke="#DCD4F0" strokeWidth={7} /><path d="M1118 -30V-120H1160V-84H1196V-120H1284V-84H1320V-120H1362V-30Z" fill="#9A8CC0" stroke="#DCD4F0" strokeWidth={7} /></Cut>{[[1160, 40], [1290, 330], [1158, 430], [1270, 540], [1160, 640]].map(([a, b]) => <rect key={b} x={a} y={b} width={46} height={22} fill="#9A8CC0" />)}
    <path d="M1172 292V190Q1240 90 1308 190V292Z" fill="#2A1E5A" stroke="#7A6CA8" strokeWidth={10} /><clipPath id="rw"><path d="M1172 292V-60H1340V292Z" /></clipPath>
    {inside && <g clipPath="url(#rw)"><Hf f={f} c={PINK} x={1186} y={214 + drop * 170} dir={-1} s={0.38} legs={false} look={bored ? [0, 0] : f > FLICK && f < LAND ? [0.7, -1] : [0.9, 0.7]} mouth={bored ? -0.5 : (f > FIRE && f < 60) || (f > FLICK && f < LAND + 8) ? -0.7 : 0.5} brow={bored ? 0.9 : 0} blink={bored ? 0.5 : undefined} o={f > FIRE && f < FIRE + 24 ? 0.6 : 0} /></g>}<Cut><path d="M1156 288H1324V312H1156Z" fill="#DCD4F0" /></Cut>
    <path d={`M1180 ${G}V850Q1240 770 1300 850V${G}Z`} fill={f >= DOOR ? "#FFE28A" : "#2A1E5A"} stroke="#7A6CA8" strokeWidth={10} />{f >= DOOR && <path d={`M1180 ${G}H1300L1240 ${G + 90}H980Z`} fill="#FFE28A" opacity={0.35} />}
    {!inside && f < DOOR + 14 && f > DOOR + 2 && <Hf f={f} c={PINK} x={sx} y={HY} dir={-1} s={0.6} go={1} look={[0.9, 0]} mouth={-0.4} brow={0.9} />}
    <g transform={`translate(1300 0) scale(${leaf} 1) translate(-1300 0)`}><Cut><path d={`M1180 ${G}V850Q1240 770 1300 850V${G}Z`} fill="#8A5230" stroke="#C08050" strokeWidth={7} /></Cut><circle cx={1202} cy={896} r={9} fill={GOLD} /></g>
    <g transform={`rotate(${Math.sin(f / 14) * 4} 1240 706)`}><path d="M1200 738L1240 706L1280 738" stroke={INK} strokeWidth={6} fill="none" /><Cut><path d="M1176 736H1304V790H1176Z" fill="#FFF4DC" stroke="#E8303A" strokeWidth={6} /></Cut><text x={1240} y={778} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={42} fill="#E8303A">OPEN</text></g>
    {/* he */}
    {boxed && <Hf f={f} c={RED} x={x} y={HY} dir={1} s={0.6} go={go} look={look} mouth={mouth} />}{!boxed && <Hf f={f} c={mix(RED, "#2A2430", burnt)} x={x} y={y} dir={1} s={0.6} rot={rot} go={go} look={look} mouth={mouth} brow={brow} o={o} blink={burnt > 0.5 ? (f % 16 < 3 ? 1 : 0) : undefined}>{f < TAME + 4 && <Pot rot={f > GRAB && f < TAME ? -8 : -8 + hit(f, LAND, 8) * 20} />}{armed ? <Sword rot={sw} /> : burnt > 0.5 ? <Sword rot={30} len={0.2} /> : null}</Hf>}
    {burnt > 0.3 && [0, 1, 2].map((i) => { const u = ((f + i * 9) % 27) / 27; return <circle key={i} cx={690 + i * 26 + Math.sin(u * 6 + i) * 12} cy={680 - u * 200} r={14 + u * 24} fill="#C8C0D8" opacity={(1 - u) * 0.8 * burnt} />; })}
    <Fire f={f} at={FIRE} x={925} y={628} tx={700} ty={830} />
    {f >= BOX && f < PUFF + 26 && <Crate x={x - 74} y={k(f >= PUFF ? 1 : ease(span(f, BOX, BOX + 8)), [0, 1], [200, HY + 50]) - (f > 86 && f < 104 ? Math.abs(Math.sin(f / 2.4)) * 12 : 0) - (f >= PUFF ? ((f - PUFF) / 14) * 900 : 0)} rot={f >= PUFF ? -(f - PUFF) * 16 : 0} s={1.02}><g /></Crate>}
    {f >= PUFF - 2 && f < PUFF + 12 && [0, 1, 2, 3].map((i) => { const u = clamp((f - PUFF + 2 - i * 2) / 10); return <circle key={i} cx={900 - u * 260} cy={640 + u * 120} r={16 + u * 44} fill="#FFFFFF" opacity={(1 - u) * 0.8} />; })}
    {f >= 40 && f < 62 && <Sign f={f} at={40} t="x" x={760} y={470} />}{f >= LAND && f < LAND + 16 && <Sign f={f} at={LAND} t="x" x={760} y={470} />}{f > LAND && f < LAND + 12 && [0, 1, 2].map((i) => <Spark key={i} x={690 + Math.cos(f / 4 + i * 2.1) * 110} y={690 + Math.sin(f / 4 + i * 2.1) * 26} s={0.8} c={GOLD} />)}
    {f > TAME + 14 && f < MEET - 8 && [0, 1, 2].map((i) => <Spark key={i} x={730 + Math.cos(f / 4 + i * 2.1) * 110} y={680 + Math.sin(f / 4 + i * 2.1) * 26} s={0.8} c={GOLD} />)}
    {f > SIGH + 2 && f < SIGH + 16 && <g transform={`translate(1240 26) scale(${pop(f, SIGH + 2)})`}><Cut><path d="M-86 -44H80V40H34L0 74L-20 40H-86Z" fill="#FFFFFF" /></Cut>{[-44, 0, 44].map((q) => <circle key={q} cx={q - 2} cy={-2} r={12} fill={INK} />)}</g>}
    {/* she, outside */}
    {f >= DOOR + 14 && <Hf f={f} c={PINK} x={sx} y={HY - (f >= SIT - 4 && f < SIT + 6 ? hump(span(f, SIT - 4, SIT + 6)) * 40 : 0)} dir={-1} s={0.6} go={(walk < 1 || (come > 0 && come < 1)) ? 0.8 : 0} look={f < SIT ? [0.8, -0.6] : [0.9, 0]} mouth={f >= SIT - 2 && f < TAME ? -0.3 : f < SIT ? -0.4 : 0.9} o={f >= SIT - 2 && f < TAME ? 1 : 0} brow={f < TAME ? 1.2 : 0} />}
    {f >= SIT && f < TAME + 16 && <g transform={`translate(1182 456) rotate(-6) scale(${0.84 * pop(f, SIT) * (1 + shock * 0.2) * (1 - span(f, TAME + 12, TAME + 16))})`}><Cut><path d="M-176 -96L-90 -78L-60 -128L0 -84L70 -132L86 -80L180 -92L150 -20L196 40L118 46L130 118L52 64L0 112L-40 62L-126 104L-112 40L-190 30L-146 -26Z" fill="#FFFFFF" /></Cut><text y={44} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={124} fill="#E8303A">SIT!</text></g>}
    {tame && [0, 1, 2].map((i) => { const u = ((f - TAME + i * 15) % 45) / 45; return <Heart key={i} x={860 + i * 80 + Math.sin(u * 6 + i) * 20} y={380 - u * 240} s={1.2 * hump(u)} c="#FF8AB0" />; })}
  </g></g>; };

export const RESCUE: [string, React.FC, number][] = [["Rescue-short", one(RES_LEN, seam(RES_LEN, Rescue), "rescue"), RES_LEN]];
