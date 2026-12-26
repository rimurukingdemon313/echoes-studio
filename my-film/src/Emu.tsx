// EMUS. The Great Emu War of 1932, played for laughs. Facts and sources: films/emu.md
// Every shot length is a multiple of 15 frames, one beat of the music in sound/emu.py.
import React from "react";
import { AbsoluteFill, Audio, random, staticFile, useCurrentFrame } from "remotion";
import { ACCENT, BAR, FONT, H, P, Pose, TEAL, W, clamp, hit, k, mix, pop, shake, wave } from "./kit";
import { Actor, Backlight, Cap, Cut, Defs, Grain, Limb, Line, PAPER, Sheet, Slouch, TitleCard, walk } from "./paper";

const KHAKI = "#8C7A4E", DAY = { deep: "#A8432B", mid: "#F6B04E" }, DUSK = { deep: "#4A1E48", mid: "#F07A55" };
type Pal = typeof DAY;

// ---------- the enemy
export const Emu: React.FC<{ x: number; y?: number; s?: number; dir?: number; f: number; run?: number; e?: number; up?: number; brow?: number; blink?: number; open?: number; tilt?: number; hat?: boolean; snack?: boolean; sq?: number; sh?: number; seed?: number }> = ({ x, y = 830, s = 1, dir = 1, f, run, e = 1, up = 0, brow = 0.4, blink, open = 0, tilt = 0, hat, snack, sq = 1, sh = 0, seed = 0 }) => {
  const a = (run ?? 0) * Math.PI * 2, go = run === undefined ? 0 : e, foot = (h: number, d: number): P => (go ? [Math.cos(h) * 105 * go, -Math.max(0, Math.sin(h)) * 90 * go] : [d, 0]);
  const by = -Math.abs(Math.sin(a)) * 24 * go, c = mix(["#7A5238", "#6B4A3A", "#8A5C38"][seed % 3], "#120A0A", sh), leg = mix("#5C5560", "#120A0A", sh), neck = mix("#7FB0C4", "#120A0A", sh * 0.8);
  const hx = 128 + go * 26 + Math.sin(a * 2 + 0.6) * 12 * go, hy = -430 - up * 80 + by + Math.cos(a * 2) * 10 * go + (go ? 26 : wave(f, 58, seed * 0.37) * 5);
  const fringe = (dy: number, w: number, col: string) => <path d={"M" + Array.from({ length: 13 }, (_, i) => `${-w + (i / 12) * w * 1.75} ${-318 + dy + Math.abs(i - 6) * 3.4 + (i % 2 ? 30 : 0) + wave(f, 26, i * 0.13) * 3}`).join("L")} fill="none" stroke={col} strokeWidth={11} strokeLinejoin="round" strokeLinecap="round" />;
  const toe = (q: P) => <path d={`M${q[0] - 22} ${q[1]}L${q[0]} ${q[1] - 20}L${q[0] + 40} ${q[1]}L${q[0] + 14} ${q[1] - 5}L${q[0] + 8} ${q[1]}Z`} fill={leg} />;
  const lid = Math.min(0.97, blink ?? ((f + seed * 31) % 83 < 5 ? 1 : 0)), half = 16 * Math.sqrt(Math.max(0, 1 - (1 - 2 * lid) ** 2));
  const f1 = foot(a + Math.PI, -34), f2 = foot(a, 30), hip: P = [-18, -172 + by];
  return (<g transform={`translate(${x} ${y}) scale(${s * dir * sq} ${s / sq})`}>
    <Limb a={hip} b={[f1[0], f1[1] - 12]} L={196} s={1} c={mix(leg, "#120A0A", 0.35)} w={19} end={toe(f1)} />
    <Limb a={[hip[0] + 14, hip[1]]} b={[f2[0], f2[1] - 12]} L={196} s={1} c={leg} w={20} end={toe(f2)} />
    <Cut><path d={`M76 ${-236 + by}Q${150 + go * 16} ${-262 + by} ${hx - 6} ${hy + 26}`} fill="none" stroke={mix(neck, PAPER, 0.4)} strokeWidth={41} strokeLinecap="round" /><path d={`M76 ${-236 + by}Q${150 + go * 16} ${-262 + by} ${hx - 6} ${hy + 26}`} fill="none" stroke={neck} strokeWidth={36} strokeLinecap="round" /></Cut>
    <Cut t={`translate(0 ${by})`}><path d="M104 -250Q70 -334 -40 -322Q-152 -304 -184 -176Q-150 -172 -128 -156Q-20 -122 74 -158Q130 -190 104 -250Z" fill={c} stroke={mix(c, PAPER, 0.4)} strokeWidth={3} />{fringe(34, 118, mix(c, PAPER, 0.16))}{fringe(76, 142, mix(c, "#000000", 0.22))}{fringe(116, 128, mix(c, PAPER, 0.1))}</Cut>
    <Cut t={`translate(${hx} ${hy}) rotate(${tilt + (go ? Math.sin(a * 2) * 5 : 0)})`}>
      {!hat && [-34, -14, 6, 24].map((q, i) => <path key={q} d={`M${q * 0.5} -28Q${q * 0.8 - 6} -56 ${q - 14 + wave(f, 21, i * 0.2) * 4} -72`} stroke={mix(c, "#000000", 0.35)} strokeWidth={7} strokeLinecap="round" fill="none" />)}
      <g transform={`rotate(${open * 26} 20 6)`}><path d="M18 6L84 12L20 24Z" fill="#33262B" /></g><circle r={39} fill={mix(neck, PAPER, 0.4)} /><circle r={36} fill={mix(neck, c, 0.35)} /><path d={`M20 -16Q62 -14 90 ${10 - open * 5}L22 13Z`} fill="#46343A" stroke="#8A7378" strokeWidth={2} transform={`rotate(${-open * 9} 20 6)`} />
      {snack && <g transform={`translate(66 14) rotate(${14 + wave(f, 15) * 7})`}><path d="M0 0L78 -26" stroke="#E2B457" strokeWidth={6} strokeLinecap="round" /><path d="M66 -34Q92 -54 122 -44Q104 -14 74 -14Z" fill="#FFD36B" /></g>}
      <circle cx={5} cy={-6} r={15} fill="#FFB03A" /><ellipse cx={9} cy={-5} rx={7.5} ry={8.5} fill="#1A0F12" />
      {lid > 0.02 && <path d={`M${5 - half} ${-22 + 32 * lid}A16 16 0 ${lid > 0.5 ? 1 : 0} 1 ${5 + half} ${-22 + 32 * lid}Z`} fill={mix(neck, c, lid > 0.9 ? 0.45 : 0.62)} />}
      {lid > 0.02 && <path d={lid > 0.9 ? "M-10 -5Q5 8 20 -5" : `M${5 - half} ${-22 + 32 * lid}H${5 + half}`} stroke="#1A0F12" strokeWidth={4} strokeLinecap="round" fill="none" />}
      <path d={`M-12 ${-25 - brow * 7}L24 ${-25 + brow * 7}`} stroke="#1A0F12" strokeWidth={7} strokeLinecap="round" />
      {hat && <g transform="translate(-3 -2) scale(.56) rotate(-6)"><Slouch /></g>}
    </Cut></g>);
};

// ---------- places and props
/** Endless ground: the same seed gives the same hills however far the camera has gone. */
const roll = (seed: string, y: number, amp: number, step: number, cam = 0): P[] => { const i0 = Math.floor((cam - 300) / step); return Array.from({ length: Math.ceil(2600 / step) }, (_, j) => { const i = i0 + j; return [i * step - cam + (random(`${seed}x${i}`) - 0.5) * step * 0.4, y + (random(`${seed}y${i}`) - 0.5) * amp]; }); };
const Wheat: React.FC<{ y: number; h: number; c: string; f: number; cam?: number; seed: string; step?: number; gap?: P }> = ({ y, h, c, f, cam = 0, seed, step = 30, gap }) => {
  const i0 = Math.floor((cam - 80) / step), ears: string[] = [], stalks: string[] = [];
  for (let j = 0; j < 2100 / step; j++) {
    const i = i0 + j, x = i * step - cam + random(`${seed}${i}`) * step * 0.7; if (gap && x > gap[0] && x < gap[1]) continue;
    const t = h * (0.75 + random(`${seed}h${i}`) * 0.4), sw = wave(f, 96, i * 0.043) * 13 + 5, X = x + sw, Y = y - t, r = h * 0.085;
    stalks.push(`M${x.toFixed(0)} ${y + 40}Q${x.toFixed(0)} ${(y - t * 0.6).toFixed(0)} ${X.toFixed(1)} ${Y.toFixed(0)}`); ears.push(`M${X.toFixed(1)} ${Y.toFixed(0)}q${-r} ${-r * 1.7} ${sw * 0.25} ${-r * 4.4}q${r * 1.1} ${r * 2.4} ${-sw * 0.25} ${r * 4.4}Z`);
  }
  return (<g filter="url(#sheet)"><path d={stalks.join("")} stroke={mix(c, "#5A2A10", 0.25)} strokeWidth={step * 0.24} fill="none" /><path d={ears.join("")} fill={c} stroke={mix(c, PAPER, 0.5)} strokeWidth={1.5} /><rect x={-200} y={y} width={W + 400} height={500} fill={mix(c, "#5A2A10", 0.45)} /></g>);
};
const Windpump: React.FC<{ x: number; y: number; s: number; f: number; c: string }> = ({ x, y, s, f, c }) => (<Cut t={`translate(${x} ${y}) scale(${s})`}><path d="M-46 20L-7 -260M46 20L7 -260M-36 -50L30 -120M36 -50L-30 -120M-24 -140L18 -200M24 -140L-18 -200" stroke={c} strokeWidth={9} strokeLinecap="round" /><path d="M0 -262L96 -282L96 -238Z" fill={c} />
  <g transform={`translate(0 -262) rotate(${f * 2.2})`}>{Array.from({ length: 10 }, (_, i) => <path key={i} transform={`rotate(${i * 36})`} d="M-5 -14L-16 -78L16 -78L5 -14Z" fill={mix(c, PAPER, 0.12)} />)}</g></Cut>);
const Farm: React.FC<{ f: number; pal?: Pal; sun?: P; r?: number; cam?: number; pump?: number; back?: React.ReactNode; mid?: React.ReactNode; front?: React.ReactNode; wheat?: boolean; z?: number; at?: P; d?: P; gap?: P }> = ({ f, pal = DAY, sun = [1240, 440], r = 165, cam = 0, pump = 330, back, mid, front, wheat = true, z = 1, at = [W / 2, 640], d = [0, 0], gap }) => {
  const c = (t: number) => mix(pal.mid, pal.deep, t), dark = mix(pal.deep, "#1C0A12", 0.62);
  return (<g transform={`translate(${at[0] + d[0]} ${at[1] + d[1]}) scale(${z}) translate(${-at[0]} ${-at[1]})`}>
    <Backlight x={sun[0]} y={sun[1]} r={r} c={pal.mid} deep={pal.deep} />
    {[[260, 330, 1], [900, 318, 0.7], [1720, 350, 1.1]].map(([x, y, s], i) => <Cut key={i} t={`translate(${((x - cam * 0.05 + f * 0.25 + 9000) % 2300) - 180} ${y}) scale(${s})`}><path d="M-120 0Q-116 -44 -66 -40Q-40 -84 14 -58Q60 -70 72 -30Q122 -30 124 0Z" fill={mix(pal.mid, PAPER, 0.55)} /></Cut>)}
    <Sheet pts={roll("h1", 640, 70, 210, cam * 0.12)} c={c(0.28)} />
    <Windpump x={((pump - cam * 0.3 + 60000) % 2400) - 200} y={705} s={0.95} f={f} c={c(0.72)} />
    <Sheet pts={roll("h2", 716, 40, 160, cam * 0.3)} c={c(0.5)} />{back}
    {wheat && <Wheat y={800} h={120} c="#F2C05A" f={f} cam={cam * 0.6} seed="w1" step={27} gap={gap} />}{mid}
    <Sheet pts={roll("h3", wheat ? 850 : 822, 16, 130, cam)} c={wheat ? "#B5702E" : c(0.86)} />{front}
    <Wheat y={1030} h={170} c={dark} f={f + 40} cam={cam * 1.5} seed="w3" step={44} /></g>);
};
const Gun: React.FC<{ x: number; y: number; s?: number; kick?: number; broken?: number; f: number; legs?: boolean }> = ({ x, y, s = 1, kick = 0, broken = 0, f, legs = true }) => (<Cut t={`translate(${x - kick * 14} ${y}) scale(${s}) rotate(${-kick * 3 + broken * 13})`}>
  {legs && <path d="M0 -118L-62 0M0 -118L58 0M0 -118L4 -6" stroke="#4A3B3A" strokeWidth={13} strokeLinecap="round" />}
  <path d="M-150 -118L-60 -146L-60 -122L-138 -88Z" fill="#7B4E2E" /><rect x={-66} y={-150} width={112} height={34} rx={6} fill="#4B5560" /><rect x={40} y={-158} width={190} height={44} rx={20} fill="#5F6C78" stroke="#A9B4BC" strokeWidth={2.5} /><rect x={226} y={-146} width={32} height={20} rx={4} fill="#2C333B" />
  <ellipse cx={-4} cy={-160} rx={62} ry={15} fill="#2C333B" stroke="#A9B4BC" strokeWidth={2.5} transform={`translate(0 ${-broken * 6}) rotate(${broken * -14})`} />
  {broken > 0 && <path d={"M-4 -170" + Array.from({ length: 9 }, (_, i) => `q${i % 2 ? -30 : 30} ${-7 * broken} 0 ${-15 * broken}`).join("")} transform={`rotate(${wave(f, 9) * 9 * broken} -4 -170)`} stroke="#D8DEE2" strokeWidth={6} fill="none" strokeLinecap="round" />}</Cut>);
const Dust: React.FC<{ f: number; x: number; y: number; at?: number; n?: number; c?: string }> = ({ f, x, y, at, n = 9, c = "#F7D79A" }) => (<g>{Array.from({ length: n }, (_, i) => { const life = 24, t = at === undefined ? ((f + i * 2.7) % life) / life : (f - at) / life; if (t < 0 || t >= 1) return null; const a = random(`du${i}`); return <circle key={i} cx={x + (at === undefined ? -t * 190 - a * 40 : (a - 0.5) * 420 * Math.sqrt(t) * 1.3)} cy={y - t * (40 + 70 * random(`dv${i}`))} r={(14 + 22 * a) * (0.5 + t)} fill={c} opacity={(1 - t) * 0.85} />; })}</g>);
const Bang: React.FC<{ f: number; at: number; to: number; x: number; y: number; s?: number; children: string }> = ({ f, at, to, x, y, s = 1, children }) => (f < at || f > to ? null : <Cut t={`translate(${x} ${y}) scale(${pop(f, at) * s}) rotate(${-8 + wave(f, 12) * 3})`}><text textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={120} fill={ACCENT} stroke={PAPER} strokeWidth={20} strokeLinejoin="round" paintOrder="stroke">{children}</text></Cut>);
const Gunner: React.FC<{ x: number; y?: number; s?: number; f: number; p: Pose; hat?: boolean; held?: React.ReactNode; lit?: number; armOver?: boolean }> = ({ hat = true, lit = 0.85, ...r }) => <Actor c={TEAL} coat={KHAKI} lit={lit} light="#FFE9B8" from={[0.5 * (r.p.dir ?? 1), -0.25]} hat={hat ? <Slouch /> : undefined} over={<path d="M-37 -98L36 4" stroke="#5E4526" strokeWidth={13} />} {...r} />;
const Major: React.FC<{ x: number; y?: number; s?: number; f: number; p: Pose }> = (r) => <Actor c="#F0A878" coat="#7C6A40" lit={0.85} light="#FFE9B8" from={[0.4, -0.25]} hat={<g><Cap c="#7C6A40" peak dir={r.p.dir ?? 1} /><path d={`M${19 * (r.p.dir ?? 1) - 36} 24q18 -17 36 0q18 -17 36 0q-18 15 -36 5q-18 10 -36 -5Z`} fill="#5A3420" /></g>} {...r} />;

// ---------- shots
const Hello: React.FC<{ f: number }> = ({ f }) => { const q = f < 62 ? 0 : pop(f, 62); return (<Farm f={f} z={k(f, [0, 120], [1, 1.06])} back={<Emu x={905} y={k(q, [0, 1], [1420, 905]) + (q > 1 ? (1 - q) * 300 : 0)} s={0.95} f={f} up={0.2} brow={f > 88 ? 0.1 : -0.6} tilt={k(f, [84, 92], [0, -12])} blink={f > 78 && f < 84 ? 1 : 0} sq={1 - hit(f, 62, 12) * 0.08} />} />); };
const Crowd: React.FC<{ f: number }> = ({ f }) => (<Farm f={f + 120} z={k(f, [0, 105], [1.06, 1])} back={<g>
  {Array.from({ length: 15 }, (_, i) => { const at = i === 7 ? -40 : 4 + ((i * 7) % 15) * 4.6, q = f < at ? 0 : pop(f, at), far = i % 2; return q > 0 && <Emu key={i} seed={i} x={90 + i * 124} y={(far ? 850 : 905) + (1 - q) * 480} s={far ? 0.66 : 0.92} dir={i % 3 === 1 ? -1 : 1} f={f} up={0.2 * random(`up${i}`)} brow={0.5} open={i === 7 && f > 80 ? 0.9 : 0} tilt={wave(f, 40, i * 0.17) * 5} />; })}</g>} />);
const Army: React.FC<{ f: number }> = ({ f }) => {
  const t = clamp(f / 56), e = 1 - clamp((f - 50) / 8), dn = clamp((f - 60) / 12) ** 2, land = hit(f, 72, 16), s = shake(f, 72, 16), sal = k(f, [84, 94], [0, 1]);
  return (<Farm f={f + 225} wheat={false} sun={[1500, 420]} pump={1700} d={s} front={<g>
    <Major x={-420 + t * 800} y={856} s={1.02} f={f + 9} p={{ ...walk(t * 4, 1, e), brow: 0.7, mouth: -0.2, hr: f > 58 ? [118, -240 + wave(f, 14) * 10] : [46, -90], open: f > 60 && f < 84 ? 0.4 + 0.3 * wave(f, 7) : 0 }} />
    <Gunner x={-160 + t * 880} y={862} s={1.12} f={f} p={{ ...walk(t * 4 + 0.5, 1, e), brow: f > 72 ? 0.6 : 0.2, mouth: 0.8, sq: 1 + land * 0.1, hr: [46 + sal * 34, -90 - sal * 236] }} armOver />
    {f > 58 && <Gun x={1130} y={870 - (1 - dn) * 900} s={1.32} f={f} />}<Dust f={f} x={1130} y={866} at={72} n={14} />
  </g>} />);
};
const Stare: React.FC<{ f: number }> = ({ f }) => {
  const a = k(f, [0, 9], [-1920, 0]), b = k(f, [18, 27], [1920, 0]), sq = k(f, [44, 56], [0, 0.55]), z = 1 + f * 0.0016;
  return (<g><rect width={W} height={H} fill="#2A0F0C" /><defs><clipPath id="up"><path d={`M0 0H${W}V500L0 560Z`} /></clipPath><clipPath id="lo"><path d={`M0 584L${W} 524V${H}H0Z`} /></clipPath></defs>
    <g clipPath="url(#up)"><g transform={`translate(${a} 0)`}><Backlight x={1500} y={300} r={210} c={DAY.mid} deep={DAY.deep} /><g transform={`translate(960 330) scale(${z}) translate(-960 -330)`}><Gunner x={900} y={1420} s={3.6} f={f} p={{ dir: 1, brow: 1.15, mouth: -0.3, look: [0.5, 0.1], blink: sq }} /></g>
      {f > 40 && <ellipse cx={645} cy={210 + (f - 40) * 4.2} rx={13} ry={21} fill="#C9F4FF" />}</g></g>
    <g clipPath="url(#lo)"><g transform={`translate(${b} 0)`}><Backlight x={420} y={780} r={210} c={DUSK.mid} deep={DUSK.deep} /><g transform={`translate(960 790) scale(${z}) translate(-960 -790)`}><Emu x={1780} y={3530} s={6.2} dir={-1} f={5} brow={1} blink={f > 60 ? 0.5 : 0} /></g></g></g>
    <path d={`M0 572L${W} 512`} stroke={PAPER} strokeWidth={24} strokeDasharray={W * 1.1} strokeDashoffset={k(f, [9, 18], [W * 1.1, 0])} /></g>);
};
const Fire: React.FC<{ f: number }> = ({ f }) => {
  const on = f > 6 && f < 92, kick = on ? (f % 4 < 2 ? 1 : 0.2) : 0, br = f < 98 ? 0 : pop(f, 98), peek = k(f, [112, 128], [0, 1]);
  const flock = Array.from({ length: 9 }, (_, i) => { const dir = i % 3 === 0 ? -1 : 1, v = 9 + random(`v${i}`) * 9, x0 = 980 + i * 95, t = Math.max(0, f - 8 - i), x = x0 + dir * v * t + wave(t, 38, i * 0.3) * 70, bk = random(`b${i}`) > 0.5; return { i, dir, x, bk, t }; });
  return (<Farm f={f + 435} wheat={false} sun={[1180, 420]} d={on ? [Math.sin(f * 2.7) * 5, Math.cos(f * 3.3) * 4] : [0, 0]} pump={1560}
    back={<g>{flock.filter((q) => q.bk).map((q) => <g key={q.i}><Emu seed={q.i} x={q.x} y={812} s={0.62} dir={q.dir} f={f} run={q.t / 13} brow={-0.8} open={0.8} /><Dust f={f + q.i * 5} x={q.x} y={806} n={5} /></g>)}</g>}
    front={<g>{flock.filter((q) => !q.bk).map((q) => <g key={q.i}><Emu seed={q.i} x={q.x} y={858 - Math.abs(wave(q.t, 44, q.i)) * 40} s={0.88} dir={q.dir} f={f} run={q.t / 14} brow={-0.8} open={0.9} /><Dust f={f + q.i * 5} x={q.x} y={858} n={6} /></g>)}
      {on && [0, 1, 2, 3].map((i) => { const t = ((f * 1.0 + i * 5) % 20) / 20, an = -0.3 - random(`tr${Math.floor((f + i * 5) / 20)}${i}`) * 0.28; return <path key={i} d={`M${900 + Math.cos(an) * t * 1300} ${680 + Math.sin(an) * t * 1300}l${Math.cos(an) * 90} ${Math.sin(an) * 90}`} stroke={PAPER} strokeWidth={9} strokeLinecap="round" />; })}
      {peek > 0 && <Emu x={-150 + peek * 205} y={866} s={1.12} f={f} up={0.1} brow={-0.5} tilt={wave(f, 26) * 9} seed={1} />}
      <Gunner x={420} y={868} s={1.12} f={f} armOver p={f < 98 ? { dir: 1, lean: 0.12 - kick * 0.05, brow: 1, open: on ? 0.8 : 0, mouth: 0.3, hr: [104, -172], hl: [80, -150], sq: 1 + kick * 0.03 } : { dir: 1, lean: 0.03, brow: k(f, [100, 108], [0.6, -1]), mouth: -0.7, look: [k(f, [122, 132], [0.7, -1]), k(f, [100, 108], [0, 0.5])], hr: [92, -150], hl: [-50, -84] }} />
      <Gun x={610} y={872} s={1.12} f={f} kick={kick} broken={br} />
      {on && f % 4 < 2 && <Cut t={`translate(930 ${694}) rotate(${f * 40}) scale(${0.8 + (f % 3) * 0.2})`}><path d="M0 -80L20 -24L76 -34L34 6L56 60L4 34L-44 66L-28 10L-78 -20L-22 -24Z" fill="#FF9A3D" /><path d="M0 -44L12 -14L42 -18L18 4L30 32L2 18L-24 36L-16 6L-42 -10L-12 -14Z" fill={PAPER} /></Cut>}</g>} />);
};
const Truck: React.FC<{ f: number }> = ({ f }) => {
  const cam = 2200 + f * 24, b = Math.abs(Math.sin(f * 0.42)) * 22 + (f % 37 < 6 ? 26 * Math.sin(((f % 37) / 6) * Math.PI) : 0), rot = Math.sin(f * 0.42) * 2.6, tx = 760 + wave(f, 130) * 40, grab = 78, ex = k(f, [22, grab, 150], [-300, tx - 330, 1620]), wheel = (x: number) => <g transform={`translate(${x} -34) rotate(${f * 19})`}><circle r={52} fill="#2B2024" /><circle r={30} fill="#C9A15C" /><path d="M-30 0H30M0 -30V30" stroke="#2B2024" strokeWidth={8} /></g>;
  return (<Farm f={f + 585} cam={cam} sun={[1420, 400]} back={<g>{[0, 1, 2].map((i) => <Emu key={i} seed={i} x={k(f, [0, 150], [-100 - i * 300, 1500 + i * 260 - i * 420])} y={800} s={0.6} f={f} run={f / 12 + i * 0.3} brow={0.3} />)}</g>}
    front={<g><Dust f={f} x={tx - 330} y={880} n={12} /><g transform={`translate(${tx} ${880 - b}) rotate(${rot})`}>
      <Gunner x={-150} y={-126} s={0.98} f={f} hat={f < grab} armOver p={{ dir: 1, lean: 0.08 + rot * 0.02, hip: [0, -140 - b * 0.7], brow: f < grab ? 0.6 : -1, open: f < grab ? 0.25 : 0.9, mouth: -0.4, look: [f > grab && f < 98 ? 0.2 : 0.8, f > grab && f < 98 ? -1 : 0], hr: f < grab ? [84, -170] : [40, -330 + wave(f, 8) * 20], hl: [64, -146], sq: 1 - b * 0.002 }} />
      <Gun x={36} y={-132} s={0.86} f={f} legs={false} kick={b * 0.03} />
      <Cut><path d="M-330 -150H150V-60H-330Z" fill="#6F7F4A" stroke="#B9C48A" strokeWidth={3} /><path d="M-330 -128H150M-210 -150V-60M-90 -150V-60M30 -150V-60" stroke="#55633A" strokeWidth={6} /><path d="M150 -290H290L322 -180L420 -166Q440 -160 440 -60H150Z" fill="#7F9054" stroke="#B9C48A" strokeWidth={3} /><path d="M190 -268H276L300 -190H190Z" fill="#FFE7B0" /><circle cx={432} cy={-128} r={17} fill={PAPER} /><rect x={-344} y={-68} width={800} height={24} rx={8} fill="#3B4229" /></Cut><Cut>{wheel(-210)}{wheel(320)}</Cut></g>
      <Emu x={ex} y={902} s={1.12} f={f} run={f / 11} brow={0.7} hat={f >= grab} open={f > grab ? 0.4 : 0} seed={2} up={f > grab - 14 && f < grab + 4 ? 0.9 : 0} /><Dust f={f} x={ex - 60} y={900} n={7} /></g>} />);
};
const Smug: React.FC<{ f: number }> = ({ f }) => (<Farm f={f + 735} sun={[960, 520]} r={250} pump={-900} back={<Emu x={960 - 150 * 3.1 * k(f, [0, 75], [1, 1.07])} y={1835} s={3.1 * k(f, [0, 75], [1, 1.07])} f={f} hat snack brow={-0.35} blink={f > 40 && f < 52 ? 1 : 0.38} tilt={wave(f, 60) * 4 - 4} seed={2} />} />);
const Home: React.FC<{ f: number }> = ({ f }) => {
  const x = k(f / 1, [0, 120], [1060, 640]), t = f / 30, copy = f / 30 + 0.06;
  return (<Farm f={f + 810} pal={DUSK} wheat={false} sun={[560, 500]} r={210} pump={1500} front={<g>
    <Major x={x - 390} y={858} s={0.96} f={f + 20} p={{ ...walk(t + 0.4, -1), lean: -0.2, neck: [-12, 26], brow: -0.9, mouth: -0.9 }} />
    <Gunner x={x} y={864} s={1.1} f={f} hat={false} lit={0.6} p={{ ...walk(t, -1), lean: -0.22, neck: [-14, 28], brow: -1, mouth: -0.9, look: [-0.4, 0.8], hr: [66, -190] }} held={<g transform={`rotate(${20 + wave(f, 30) * 5})`}><path d="M0 60L0 -230" stroke="#6B4A30" strokeWidth={11} strokeLinecap="round" /><path d={`M0 -228Q50 ${-250 + wave(f, 22) * 14} 90 -226T176 -222L172 -124Q130 ${-108 + wave(f, 22, 0.3) * 14} 86 -128T0 -126Z`} fill="#fff" stroke="#E8D9C0" strokeWidth={3} /></g>} />
    <Emu x={x + 610} y={872} s={1.0} dir={-1} f={f} run={copy} e={0.42} hat brow={0.2} seed={2} open={f > 78 && f < 96 ? 0.8 : 0} />
    <Emu x={x + 910} y={866} s={0.86} dir={-1} f={f} run={copy + 0.3} e={0.42} brow={0.2} seed={0} /><Emu x={x + 1180} y={860} s={0.74} dir={-1} f={f} run={copy + 0.6} e={0.42} brow={0.2} seed={1} /></g>} />);
};
const End: React.FC<{ f: number }> = ({ f }) => (<TitleCard f={f} word="EMUS." line="Australia lost a war to birds." last="The birds never even knew." deep="#4A1C22" glow="#F0894A"><Emu x={1590} y={k(f, [210, 228], [1900, 1130])} s={1.25} dir={-1} f={f} hat brow={-0.2} blink={f > 262 && f < 272 ? 1 : 0} tilt={wave(f, 50) * 5} seed={2} /></TitleCard>);

const SHOTS: [number, React.FC<{ f: number }>][] = [[120, Hello], [105, Crowd], [120, Army], [90, Stare], [150, Fire], [150, Truck], [75, Smug], [120, Home], [360, End]];
export const LEN = SHOTS.reduce((a, s) => a + s[0], 0);
export const EmuFilm: React.FC = () => {
  const f = useCurrentFrame(); let at = 0, i = 0;
  while (i < SHOTS.length - 1 && f >= at + SHOTS[i][0]) at += SHOTS[i++][0];
  const Shot = SHOTS[i][1];
  return (<AbsoluteFill style={{ background: "#000" }}><Audio src={staticFile("emu.wav")} /><svg viewBox={`0 0 ${W} ${H}`} width={W} height={H}><Defs /><Shot f={f - at} />
    <Bang f={f} at={532} to={582} x={880} y={470}>CLICK.</Bang><Grain />
    <Line f={f} a={8} b={58}>Australia, 1932. A quiet farm.</Line><Line f={f} a={136} b={222}>Then 20,000 emus came for lunch.</Line><Line f={f} a={238} b={342}>So the army sent machine guns.</Line>
    <Line f={f} a={442} b={524}>The emus had a plan: run.</Line><Line f={f} a={594} b={722}>The army tried a truck. Too slow.</Line><Line f={f} a={822} b={925}>In December, the army went home.</Line>
    <rect width={W} height={BAR} /><rect y={H - BAR} width={W} height={BAR} /></svg></AbsoluteFill>);
};

/** Three thumbnails. */
export const Thumb: React.FC<{ n: number }> = ({ n }) => {
  const f = 20, big = (x: number, y: number, t: string, z: number, c = "#fff") => <text x={x} y={y} fontFamily={FONT} fontWeight={700} fontSize={z} fill={c} stroke="#2A0F0C" strokeWidth={z * 0.17} strokeLinejoin="round" paintOrder="stroke">{t}</text>;
  return (<AbsoluteFill><svg viewBox={`0 0 ${W} ${H}`} width="100%" height="100%"><Defs />
    {n === 1 && <><Farm f={f} sun={[1330, 520]} r={330} pump={-900} back={<Emu x={690} y={2330} s={4.3} f={f} hat snack brow={-0.3} blink={0.36} seed={2} />} />{big(90, 400, "THE", 230)}{big(90, 640, "BIRDS", 230, "#FFE08A")}{big(90, 880, "WON", 230)}</>}
    {n === 2 && <><Stare f={52} />{big(1190, 480, "WHO WINS?", 122)}</>}
    {n === 3 && <><Farm f={f} pal={DUSK} sun={[1180, 470]} r={290} wheat={false} pump={-900} front={<g><Emu x={1010} y={1180} s={1.95} f={f} hat brow={-0.3} blink={0.3} up={0.3} seed={2} /><Gunner x={560} y={1500} s={2.7} f={f} hat={false} p={{ dir: 1, brow: -1.1, mouth: -1, look: [0.5, -0.3] }} /></g>} />{big(1290, 930, "WE LOST", 135)}</>}
  </svg></AbsoluteFill>);
};
