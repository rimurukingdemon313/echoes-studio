// Paper cut-out kit: sheets of cut paper in a light box, and the paper actors that live between them.
import React, { createContext, useContext } from "react";
import { AbsoluteFill, Audio, Img, Sequence, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import queue from "../films/queue.json";
import { ACCENT, BAR, FLOOR, FONT, Face, Glow, H, P, Pose, W, clamp, mix, pop, wave, FPS } from "./kit";

export const PAPER = "#FFF4DC";
/** Real paper (`paper-wide.jpg` is `paper.jpg` mirrored into four, so that no sheet on the stage reaches its edge): a photographed-looking surface, a cut edge that catches the light, a contact shadow and a soft one. */
const Paper: React.FC<{ id: string; x: string; y: string; w: string; h: string; at: [number, number, number]; rim: number; near: [number, number, number, number]; far: [number, number, number, number]; blur?: number }> = ({ id, x, y, w, h, at, rim, near, far, blur }) => (
  <filter id={id} x={x} y={y} width={w} height={h} colorInterpolationFilters="sRGB">
    <feImage href={staticFile("paper-wide.jpg")} x={at[0]} y={at[1]} width={at[2] * 2} height={at[2] * 1.125} preserveAspectRatio="none" result="tile" />
    <feBlend in="SourceGraphic" in2="tile" mode="multiply" result="m" /><feComposite in="m" in2="SourceAlpha" operator="in" result="body" />
    <feOffset in="SourceAlpha" dx={rim} dy={rim * 1.2} result="o1" /><feComposite in="SourceAlpha" in2="o1" operator="out" result="e1" /><feFlood floodColor="#FFF6E4" floodOpacity=".48" /><feComposite in2="e1" operator="in" result="hi" />
    <feOffset in="SourceAlpha" dx={-rim} dy={-rim * 1.2} result="o2" /><feComposite in="SourceAlpha" in2="o2" operator="out" result="e2" /><feFlood floodColor="#1A0805" floodOpacity=".34" /><feComposite in2="e2" operator="in" result="lo" />
    <feMerge result="piece"><feMergeNode in="body" /><feMergeNode in="lo" /><feMergeNode in="hi" /></feMerge>{blur ? <feGaussianBlur in="piece" stdDeviation={blur} result="piece" /> : null}
    {[near, far].map(([dx, dy, s, o], i) => (<React.Fragment key={i}><feGaussianBlur in="SourceAlpha" stdDeviation={s} /><feOffset dx={dx} dy={dy} /><feComponentTransfer result={`s${i}`}><feFuncR type="linear" slope="0" intercept=".07" /><feFuncG type="linear" slope="0" intercept=".02" /><feFuncB type="linear" slope="0" intercept=".03" /><feFuncA type="linear" slope={o} /></feComponentTransfer></React.Fragment>))}
    <feMerge><feMergeNode in="s1" /><feMergeNode in="s0" /><feMergeNode in="piece" /></feMerge>
  </filter>);
/** Shared filters. Stage puts them in for you. */
export const Defs: React.FC = () => (
  <defs>
    <Paper id="sheet" x="-3%" y="-12%" w="106%" h="124%" at={[-320, -260, 2700]} rim={2.4} near={[0, -3, 3, 0.55]} far={[0, -14, 22, 0.5]} />
    <Paper id="near" x="-3%" y="-12%" w="106%" h="124%" at={[-320, 200, 2700]} rim={3} near={[0, -4, 5, 0.5]} far={[0, -18, 28, 0.5]} blur={3.2} />
    <Paper id="disc" x="-4%" y="-4%" w="108%" h="110%" at={[-320, -480, 2700]} rim={2.2} near={[3, 4, 3, 0.5]} far={[12, 18, 18, 0.42]} />
    <Paper id="cut" x="-35%" y="-35%" w="190%" h="210%" at={[-900, -560, 1800]} rim={2} near={[3, 4, 2.4, 0.55]} far={[13, 17, 13, 0.42]} />
  </defs>
);
/** `tall` is a 1080x1920 short: the same paper stage, seen through a taller window that follows the action. */
export const View = createContext<{ tall: boolean; from?: number }>({ tall: false });
/** The box every film is played in: textures loaded first, a lens on top, black bars. `cx` is what a short looks at. */
export const Stage: React.FC<{ children: React.ReactNode; bars?: boolean; words?: React.ReactNode; cx?: number; cam?: number[] }> = ({ children, bars = true, words, cx = W / 2, cam = [1, 0, 0] }) => {
  const { tall } = useContext(View), full: React.CSSProperties = { position: "absolute", inset: 0, width: "100%", height: "100%" };
  return (<AbsoluteFill style={{ background: "#000" }}><Img src={staticFile("paper-wide.jpg")} style={{ position: "absolute", width: 8, height: 8 }} />
    <svg viewBox={tall ? `${cx - 400} -230 800 1422` : `0 0 ${W} ${H}`} style={tall ? { ...full, filter: "saturate(1.22) contrast(1.06) brightness(1.05)" } : full}><Defs /><g transform={tall ? `translate(${cx + cam[1]} ${560 + cam[2]}) scale(${cam[0]}) translate(${-cx} -560)` : undefined}>{children}</g></svg>
    <div style={{ ...full, background: `radial-gradient(ellipse 74% 74% at 50% 46%, rgba(26,5,8,0) 52%, rgba(26,5,8,${tall ? 0.34 : 0.6}) 100%)` }} />
    <Img src={staticFile("grain.png")} style={{ ...full, objectFit: "cover", mixBlendMode: "soft-light", opacity: 0.32 }} />
    <svg viewBox={tall ? "0 0 1080 1920" : `0 0 ${W} ${H}`} style={full}>{words}{bars && !tall && <><rect width={W} height={BAR} /><rect y={H - BAR} width={W} height={BAR} /></>}</svg></AbsoluteFill>);
};

/** Shorts do not all share one background: rays, stripes, dots, tilted squares or waves, chosen by the name of the short. */
const Behind: React.FC<{ look: number; x: number; y: number; r: number; c: string; deep: string }> = ({ look, x, y, r, c, deep }) => {
  const a = mix(deep, c, 0.3), b = mix(deep, c, 0.55), all = (n: number) => Array.from({ length: n }, (_, i) => i);
  if (look === 1) return (<g>{[0, 1].map((q) => <path key={q} filter="url(#disc)" fill={q ? b : a} d={all(9).map((i) => { const t = ((i + q * 0.5) / 9) * Math.PI * 2, w = 0.13; return `M${x} ${y}L${x + Math.cos(t - w) * 1900} ${y + Math.sin(t - w) * 1900}L${x + Math.cos(t + w) * 1900} ${y + Math.sin(t + w) * 1900}Z`; }).join("")} />)}</g>);
  if (look === 2) return (<g>{[0, 1].map((q) => <path key={q} filter="url(#disc)" fill={q ? b : a} d={all(9).map((i) => { const l = x - 1270 + i * 280 + q * 140; return `M${l} -300H${l + 74}V1800H${l - 6}Z`; }).join("")} />)}</g>);
  if (look === 3) return (<path filter="url(#disc)" fill={a} d={all(110).map((i) => { const px = x - 1100 + (i % 11) * 220 + (Math.floor(i / 11) % 2) * 110, py = -190 + Math.floor(i / 11) * 150, s = 34 + random(`dot${i}`) * 16; return `M${px - s} ${py}a${s} ${s} 0 1 0 ${s * 2} 0a${s} ${s} 0 1 0 ${-s * 2} 0Z`; }).join("")} />);
  if (look === 4) return (<g>{[3.6, 2.5, 1.7].map((q, i) => <rect key={i} filter="url(#disc)" x={x - r * q} y={y - r * q} width={r * q * 2} height={r * q * 2} transform={`rotate(${8 + i * 24} ${x} ${y})`} fill={mix(deep, c, 0.24 + i * 0.22)} />)}</g>);
  return (<g>{all(6).map((i) => <path key={i} filter="url(#disc)" fill={mix(deep, c, 0.12 + i * 0.13)} d={`M-300 ${-60 + i * 170}` + all(13).map(() => "q100 -120 200 0").join("") + "V1900H-300Z"} />)}</g>);
};
/** The light at the back of the box, with rings of paler paper around it. */
export const Backlight: React.FC<{ x: number; y: number; r: number; c: string; deep: string; hot?: string }> = ({ x, y, r, c, deep, hot = PAPER }) => {
  const { tall } = useContext(View), { id } = useVideoConfig(), look = tall ? Math.floor(random(`look${id}`) * 6) : 0;
  return (<g><rect x={-300} y={-300} width={W + 600} height={H + 600} fill={deep} filter="url(#disc)" />
    {look ? <Behind look={look} x={x} y={y} r={r} c={c} deep={deep} /> : [4.6, 3.5, 2.6, 1.85, 1.35].map((q, i) => <path key={i} d={ring(x, y, r * q, `rg${i}`)} fill={mix(deep, c, 0.16 + i * 0.17)} filter="url(#disc)" />)}
    <circle cx={x} cy={y} r={look ? r * 0.86 : r} fill={hot} filter="url(#disc)" /></g>);
};
const ring = (x: number, y: number, r: number, seed: string) => "M" + Array.from({ length: 40 }, (_, i) => { const a = (i / 40) * Math.PI * 2, q = r * (0.985 + random(seed + i) * 0.03); return `${(x + Math.cos(a) * q).toFixed(1)} ${(y + Math.sin(a) * q).toFixed(1)}`; }).join("L") + "Z";

/** A hand-cut horizon: `pts` across the top edge, everything below is paper. */
export const Sheet: React.FC<{ pts: P[]; c: string; dx?: number; rim?: number }> = ({ pts, c, dx = 0, rim = 0.3 }) => {
  const top = pts.map((p, i) => (i ? "L" : "M") + p.join(" ")).join("");
  return (<g transform={`translate(${dx} 0)`} filter="url(#sheet)"><path d={`${top}L${pts[pts.length - 1][0]} ${H + 200}L${pts[0][0]} ${H + 200}Z`} fill={c} /><path d={top} fill="none" stroke={mix(c, PAPER, rim * 0.4)} strokeWidth={2} strokeLinejoin="round" /></g>);
};
/** Rolling ground with scissor-cut facets. */
export const ridge = (seed: string, y: number, amp: number, step = 90, from = -200, to = W + 200): P[] => {
  const n = Math.ceil((to - from) / step);
  return Array.from({ length: n + 1 }, (_, i) => [from + i * step + (random(seed + "x" + i) - 0.5) * step * 0.35, y + Math.sin(i * 0.7 + random(seed) * 9) * amp * 0.6 + (random(seed + "y" + i) - 0.5) * amp]);
};
export const Cut: React.FC<{ children: React.ReactNode; t?: string }> = ({ children, t }) => <g transform={t} filter="url(#cut)">{children}</g>;
/** Cut paper drawn in the coordinates of the whole stage: the grain of `Cut` ends at 900 across, this one covers everything. */
export const Big: React.FC<{ children: React.ReactNode }> = ({ children }) => <g filter="url(#disc)">{children}</g>;

// ---------- paper actors
const R = 84, TORSO = 104, ARM = 170, LEG = 146;
const bend = (a: P, b: P, L: number, s: number) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1, o = Math.sqrt(Math.max(0, L * L - d * d)) * 0.5 * s;
  return [(a[0] + b[0]) / 2 + (-dy / d) * o, (a[1] + b[1]) / 2 + (dx / d) * o] as P;
};
/** Two paper strips joined by a pin. */
export const Limb: React.FC<{ a: P; b: P; L: number; s: number; c: string; w?: number; end?: React.ReactNode }> = ({ a, b, L, s, c, w = 27, end }) => {
  const m = bend(a, b, L, s), e = mix(c, PAPER, 0.1);
  return (<Cut><path d={`M${a}L${m}L${b}`} fill="none" stroke={e} strokeWidth={w + 4} strokeLinecap="round" strokeLinejoin="round" /><path d={`M${a}L${m}L${b}`} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" />{end}<circle cx={m[0]} cy={m[1]} r={4.5} fill={mix(c, "#000000", 0.45)} /></Cut>);
};
export const Actor: React.FC<{ x: number; y?: number; s?: number; p: Pose; f: number; c: string; coat?: string; light?: string; lit?: number; from?: P; hat?: React.ReactNode; held?: React.ReactNode; over?: React.ReactNode; armOver?: boolean }> = ({ x, y = FLOOR, s = 1, p, f, c, coat, light = PAPER, lit = 0.5, from = [0.6, -0.4], hat, held, over, armOver }) => {
  const dir = p.dir ?? 1, lean = p.lean ?? 0, hip = p.hip ?? [0, -140], dark = (q: string, k = 0) => mix(mix(q, "#0A0D18", 0.52 - lit * 0.4 + k), light, lit * 0.12);
  const at = (t: number): P => [hip[0] + Math.sin(lean) * TORSO * t, hip[1] - Math.cos(lean) * TORSO * t];
  const sh = at(0.8), hd: P = [at(1.46)[0] + (p.neck?.[0] ?? 0), at(1.46)[1] + (p.neck?.[1] ?? 0)], hl = p.hl ?? [-46, -84], hr = p.hr ?? [46, -84], fl = p.fl ?? [-28, 0], fr = p.fr ?? [28, 0], body = coat ?? c, sq = p.sq ?? 1;
  const foot = (q: P, k: number) => <path d={`M${q[0] - 17 * dir} ${q[1]}Q${q[0] - 17 * dir} ${q[1] - 28} ${q[0] + 8 * dir} ${q[1] - 24}Q${q[0] + 37 * dir} ${q[1] - 18} ${q[0] + 36 * dir} ${q[1]}Z`} fill={dark(coat ? "#3A3030" : c, k)} />;
  const w = 41, near = (<>{held && <g transform={`translate(${hr[0]} ${hr[1]})`}>{held}</g>}<Limb a={sh} b={hr} L={ARM} s={p.ar ?? dir} c={dark(body, -0.04)} end={<circle cx={hr[0]} cy={hr[1]} r={18} fill={mix(c, light, 0.2 * lit)} />} /></>);
  return (
    <g transform={`translate(${x} ${y}) scale(${s * sq} ${s / sq})`}>
      <Limb a={sh} b={hl} L={ARM} s={p.al ?? dir} c={dark(body, 0.14)} end={<circle cx={hl[0]} cy={hl[1]} r={17} fill={dark(c, 0.14)} />} />
      <Limb a={hip} b={[fl[0], fl[1] - 14]} L={LEG} s={p.ll ?? -dir} c={dark(body, 0.18)} end={foot(fl, 0.18)} />
      <Limb a={hip} b={[fr[0], fr[1] - 14]} L={LEG} s={p.lr ?? -dir} c={dark(body, 0.04)} end={foot(fr, 0.04)} />
      <Cut t={`translate(${hip[0]} ${hip[1]}) rotate(${(lean * 180) / Math.PI})`}>
        <path d={`M${-w} 22L${-w + 9} ${-TORSO - 4}Q0 ${-TORSO - 34} ${w - 9} ${-TORSO - 4}L${w} 22Q0 36 ${-w} 22Z`} fill={dark(body)} stroke={mix(dark(body), PAPER, 0.1)} strokeWidth={2.5} />{over}
      </Cut>
      {!armOver && near}
      <Cut t={`translate(${hd[0]} ${hd[1]}) rotate(${(p.tilt ?? 0) + (lean * 180) / Math.PI * 0.4})`}>
        <circle r={R + 2} fill={mix(dark(c), PAPER, 0.1)} /><circle r={R} fill={dark(c)} />
        {/* a second, lighter disc: the side that faces the light */}
        <clipPath id={`hc${Math.round(x)}`}><circle r={R} /></clipPath><circle clipPath={`url(#hc${Math.round(x)})`} cx={from[0] * 34} cy={from[1] * 34} r={R * 0.95} fill={mix(c, light, 0.22 * lit)} opacity={clamp(lit * 1.25)} />
        <Face p={{ ...p, blink: p.blink ?? ((f + 48) % 97 < 5 ? 1 : 0) }} r={R} />{hat}
      </Cut>
      {armOver && near}
    </g>
  );
};
/** Soft caps: steel helmets were not issued until 1915 and later. */
export const Cap: React.FC<{ c: string; peak?: boolean; dir?: number }> = ({ c, peak, dir = 1 }) => (<Cut t={`scale(${dir} 1)`}>
  {peak && <path d="M8 -50Q70 -62 104 -34Q66 -38 10 -34Z" fill={mix(c, "#000000", 0.4)} />}
  <path d={peak ? "M-80 -40Q-104 -92 -58 -108Q8 -128 78 -104Q104 -88 78 -44Q0 -62 -80 -40Z" : "M-82 -40Q-86 -112 0 -116Q86 -112 82 -40Q0 -60 -82 -40Z"} fill={c} stroke={mix(c, PAPER, 0.1)} strokeWidth={3} />
  <path d="M-80 -40Q0 -62 79 -43L78 -60Q0 -80 -83 -58Z" fill={mix(c, "#000000", 0.28)} /></Cut>);
export const Scarf: React.FC<{ f: number; c?: string; dir?: number }> = ({ f, c = "#FFC857", dir = 1 }) => (<Cut t={`scale(${dir} 1)`}>
  <path d={`M-22 -118Q-66 ${-92 + wave(f, 46) * 7} -88 ${-46 + wave(f, 46, 0.2) * 12}L-62 ${-36 + wave(f, 46, 0.2) * 12}Q-44 -80 -6 -100Z`} fill={mix(c, "#000000", 0.18)} /><path d="M-46 -128Q0 -104 46 -128L48 -102Q0 -76 -48 -102Z" fill={c} stroke={mix(c, PAPER, 0.1)} strokeWidth={2.5} /></Cut>);
export const Flame: React.FC<{ f: number; s?: number }> = ({ f, s = 1 }) => { const w = wave(f, 11) * 4; return (<g transform={`scale(${s})`}><path d={`M-15 0Q-19 -24 ${w} -52Q19 -24 15 0Q0 11 -15 0Z`} fill="#FF9A3D" /><path d={`M-8 0Q-9 -15 ${w * 0.6} -31Q9 -15 8 0Q0 6 -8 0Z`} fill={PAPER} /></g>); };
/** The Australian slouch hat, one side pinned up. */
export const Slouch: React.FC<{ c?: string }> = ({ c = "#A98A52" }) => (<g>
  <path d="M-64 -46Q-60 -122 -22 -120Q0 -106 22 -120Q60 -122 64 -46Z" fill={c} stroke={mix(c, PAPER, 0.1)} strokeWidth={3} /><path d="M-65 -44Q0 -62 65 -44L64 -66Q0 -84 -64 -66Z" fill={mix(c, "#000000", 0.5)} />
  <path d="M-62 -40Q-104 -58 -98 -112Q-84 -118 -70 -66Q0 -70 64 -52Q104 -44 126 -22Q60 -30 0 -40Q-40 -44 -62 -40Z" fill={mix(c, "#000000", 0.14)} stroke={mix(c, PAPER, 0.1)} strokeWidth={3} strokeLinejoin="round" /></g>);
/** Layered paper blast. */
export const Blast: React.FC<{ f: number; at: number; x: number; y: number; s?: number }> = ({ f, at, x, y, s = 1 }) => {
  if (f < at || f > at + 46) return null;
  const t = (f - at) / 46, g = pop(f, at) * (1 + t * 0.35) * s, o = 1 - clamp((t - 0.55) / 0.45);
  const star = (r: number, n: number, sd: string) => "M" + Array.from({ length: n * 2 }, (_, i) => { const a = (i / (n * 2)) * Math.PI * 2, q = r * (i % 2 ? 0.62 : 0.9 + random(sd + i) * 0.35); return `${Math.cos(a) * q} ${Math.sin(a) * q}`; }).join("L") + "Z";
  return (<g opacity={o}><Glow x={x} y={y} r={620 * s} c="#FF7A3D" o={(1 - t) * 0.9} />
    {([[190, ACCENT], [140, "#FF7A3D"], [92, "#FFC857"], [48, PAPER]] as [number, string][]).map(([r, c], i) => <Cut key={i} t={`translate(${x} ${y}) scale(${g * (1 - t * 0.12 * i)}) rotate(${i * 13 + t * 14})`}><path d={star(r, 10 + i, `st${at}${i}`)} fill={c} /></Cut>)}
    {Array.from({ length: 14 }, (_, i) => { const a = -Math.PI * random(`d${at}${i}`), v = (260 + random(`e${at}${i}`) * 420) * s; return <path key={i} transform={`translate(${x + Math.cos(a) * v * t} ${y + Math.sin(a) * v * t + 620 * t * t * s}) rotate(${t * 700 + i * 30})`} d="M-13 -9L12 -11L9 10L-10 8Z" fill={i % 3 ? "#1A1020" : ACCENT} />; })}
  </g>);
};

export const walk = (t: number, dir: number, e = 1): Pose => {
  const a = t * Math.PI * 2, foot = (h: number): P => [dir * Math.cos(h) * 46 * e, -Math.max(0, Math.sin(h)) * 24 * e];
  return { dir, hip: [0, -138 - Math.abs(Math.sin(a)) * 6 * e], lean: 0.05 * dir * e, fl: foot(a + Math.PI), fr: foot(a), hl: [dir * (-8 + Math.cos(a) * 40 * e) - 26 * dir, -86], tilt: wave(t, 1) * 1.6 * e };
};
/** Narrator line: small, white, top centre. */
export const Line: React.FC<{ f: number; a: number; b: number; children: string }> = ({ f, a, b, children }) => {
  const o = Math.min(clamp((f - a) / 10), clamp((b - f) / 10));
  const { tall } = useContext(View);
  if (o <= 0) return null;
  const rows = [""], z = tall ? 82 : 56;
  const wrap = (max: number) => { rows.length = 1; rows[0] = ""; for (const w of children.split(" ")) { const i = rows.length - 1; if (rows[i] && (rows[i] + " " + w).length > max) rows.push(w); else rows[i] = (rows[i] + " " + w).trim(); } return rows.length; };
  // the narrowest wrap that needs no extra line, so no word is left alone
  if (tall) { const n = wrap(22); let m = 22; while (m > 6 && wrap(m - 1) === n && Math.max(...rows.map((t) => t.length)) <= m - 1) m--; wrap(m); } else rows[0] = children;
  return (<g opacity={o}>{rows.map((t, i) => <text key={i} x={tall ? 540 : W / 2} y={(tall ? 340 : 178) + i * z * 1.14} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={z} fill="#fff" stroke="#2A0F0C" strokeWidth={z * 0.21} strokeOpacity={0.6} strokeLinejoin="round" paintOrder="stroke">{t}</text>)}</g>);
};
/** The closing card, 12 seconds: one word, a wavy line, one white line, one accent line, black. */
export const TitleCard: React.FC<{ f: number; word: string; line: string; last: string; deep: string; glow: string; children?: React.ReactNode }> = ({ f, word, line, last, deep, glow, children }) => {
  const wide = (c: string) => (/[MW]/.test(c) ? 1.32 : /[I.!']/.test(c) ? 0.55 : 1), total = [...word].reduce((a, c) => a + wide(c), 0) * 150, x0 = W / 2 - total / 2;
  const u = clamp((f - 78) / 26), n = 60, pts = Array.from({ length: n + 1 }, (_, i) => [x0 + (i / n) * total, 640 + Math.sin(i * 0.62 + f * 0.09) * 11]).slice(0, Math.max(2, Math.round(u * n) + 1));
  const txt = (y: number, a: number, s: string, c: string, z: number) => { const q = pop(f, a); return q > 0 && <text transform={`translate(${W / 2} ${y}) scale(${0.8 + 0.2 * q})`} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={z} fill={c} opacity={clamp((f - a) / 10)}>{s}</text>; };
  const { tall } = useContext(View), fit = tall ? Math.min(1, 730 / Math.max(total, line.length * 26, last.length * 29)) : 1;
  let x = x0;
  return (<g opacity={1 - clamp((f - 318) / 36)}><rect x={-300} y={-300} width={W + 600} height={H + 600} fill={deep} filter="url(#disc)" /><Glow x={W / 2} y={540} r={950} c={glow} o={0.8} />{children}<g transform={`translate(${W / 2} 600) scale(${fit}) translate(${-W / 2} -600)`}>
    {[...word].map((ch, i) => { const cx = x + wide(ch) * 75, q = pop(f, 15 + i * 9); x += wide(ch) * 150; return q > 0 && <Cut key={i} t={`translate(${cx} 580) scale(${q}) rotate(${(random(`tl${i}`) - 0.5) * 9 + wave(f, 70, i * 0.2) * 1.5})`}><text textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={240} fill="#fff">{ch}</text></Cut>; })}
    {u > 0 && <Cut><path d={"M" + pts.map((q) => q.join(" ")).join("L")} fill="none" stroke={ACCENT} strokeWidth={15} strokeLinecap="round" strokeLinejoin="round" /></Cut>}
    {txt(770, 120, line, "#fff", 54)}{txt(864, 180, last, "#FF6B84", 62)}</g></g>);
};

// ---------- the narrator
/** voice/<film>.json (words, feelings, and `at`: the frame each line starts) with voice/<film>.times.json. */
export type Voice = { at: number[]; hide: number[]; lines: number[][]; words: [string, number, number, number][] };
export const voice = (script: { at: number[]; hide?: number[] }, times: { lines: number[][]; words: (string | number)[][] }): Voice => ({ at: script.at, hide: script.hide ?? [], lines: times.lines, words: times.words as Voice["words"] });
/** The spoken words, a few at a time, the one being said in yellow. */
export const Captions: React.FC<{ f: number; v: Voice }> = ({ f, v }) => {
  const { tall, from = 0 } = useContext(View), max = tall ? 15 : 30, z = tall ? 106 : 78, on = (w: Voice["words"][0]) => v.at[w[3]] + (w[1] - v.lines[w[3]][0]) * FPS;
  const groups: Voice["words"][] = [], size = (g: Voice["words"]) => g.reduce((n, u) => n + u[0].length + 1, -1);
  // sentence by sentence, each cut into even pieces so no word is left behind alone
  let part: Voice["words"] = [];
  v.words.forEach((w, n) => { part.push(w); const next = v.words[n + 1]; if (next && next[3] === w[3] && !/[.!?:]$/.test(w[0])) return;
    let room = Math.max(Math.ceil(size(part) / Math.ceil(size(part) / max)), ...part.map((u) => u[0].length)), cut: Voice["words"][] = []; const want = Math.ceil(size(part) / max);
    for (;; room++) { cut = [[]]; for (const u of part) { const g = cut[cut.length - 1]; if (g.length && size(g) + 1 + u[0].length > room) cut.push([u]); else g.push(u); } if (cut.length <= want || room >= max) break; }
    groups.push(...cut); part = []; });
  const i = groups.findLastIndex((g) => f >= on(g[0])); if (i < 0) return null;
  const g = groups[i]; if (v.hide.includes(g[0][3]) || on(g[0]) < from) return null;
  const end = v.at[g[0][3]] + (g[g.length - 1][2] - v.lines[g[0][3]][0]) * FPS + 14; if (f > end) return null;
  const now = g.findLastIndex((w) => f >= on(w)), s = 0.86 + 0.14 * Math.min(1.12, pop(f, on(g[0]) - 2));
  return (<text transform={`translate(${tall ? 540 : W / 2} ${tall ? 350 : 192}) scale(${s})`} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={z} stroke="#2A0F0C" strokeWidth={z * 0.22} strokeOpacity={0.85} strokeLinejoin="round" paintOrder="stroke">{g.map((w, j) => <tspan key={j} fill={j === now ? "#FFD84D" : "#fff"}>{(j ? " " : "") + (j === g.length - 1 ? w[0].replace(/,$/, "") : w[0])}</tspan>)}</text>);
};

// ---------- putting a film together
/** Length in frames, the picture (it gets its own clock, from 0), and the x a short looks at. */
export type Shot = [number, React.FC<{ f: number }>, (f: number) => number];
/** First frame, last frame, words. Frames count from the start of the film. */
export type Words = [number, number, string];
export const lengthOf = (shots: Shot[]) => shots.reduce((a, s) => a + s[0], 0);
export const Film: React.FC<{ shots: Shot[]; words?: Words[]; voice?: Voice; audio: string; still?: boolean; over?: (f: number) => React.ReactNode }> = ({ shots, words = [], voice: v, audio, still, over }) => {
  const f = useCurrentFrame(); let at = 0, i = 0;
  while (i < shots.length - 1 && f >= at + shots[i][0]) at += shots[i++][0];
  const Picture = shots[i][1], { tall } = useContext(View), g = f - at;
  // every new picture, and every new sentence inside one, gets a quick push of the lens; between them it keeps creeping in and swaying
  const said = v ? Math.max(0, ...v.at.filter((q, n) => q <= f && q > at + 8 && !v.hide.includes(n))) : 0, jab = (q: number, z: number) => z * Math.exp(-(f - q) * 0.22) * Math.cos((f - q) * 0.3);
  const cam = still ? [1.03, 0, 0] : tall ? [1.03 + Math.min(0.05, g * 0.0006) + jab(at, 0.09) + (said ? jab(said, 0.05) : 0), wave(f, 97) * 7, wave(f, 71) * 6] : undefined;
  return (<><Audio src={staticFile(`${audio}.wav`)} /><Stage cam={cam} cx={shots[i][2](f - at)} words={<>{words.map(([a, b, t]) => <Line key={a} f={f} a={a} b={b}>{t}</Line>)}{v && <Captions f={f} v={v} />}</>}><Picture f={f - at} />{over?.(f)}</Stage></>);
};
/** The promise of a short, on a yellow strip, there from the very first frame: people decide in a second, often without sound. */
const Hook: React.FC = () => {
  const f = useCurrentFrame(), { id, durationInFrames: all } = useVideoConfig(), left = (queue as { comp: string; timer?: number }[]).find((e) => e.comp === id)?.timer;
  if (left) { // a countdown that ends exactly when the short does
    const s = left * (1 - f / all), n = Math.min(left, Math.ceil(s)), beat = Math.max(0, 1 - (n - s) * 5) * (f > 4 ? 1 : 0), hot = n <= 5;
    return (<AbsoluteFill><svg viewBox="0 0 1080 1920" style={{ width: "100%", height: "100%" }}><g transform={`translate(540 142) rotate(${-2 + beat * 2}) scale(${1 + beat * (hot ? 0.22 : 0.1)})`}>
      <Cut><path d="M-212 -92L-60 -99L90 -90L208 -97L216 30L206 92L70 97L-90 90L-216 96Z" fill={hot ? "#FF2E4C" : "#FFD23F"} /></Cut>
      <text y={57} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={168} fill={hot ? "#fff" : "#2A0F0C"}>{`0:${String(n).padStart(2, "0")}`}</text></g></svg></AbsoluteFill>);
  }
  const t = (queue as { comp: string; hook?: string }[]).find((e) => e.comp === id)?.hook, out = clamp((f - 78) / 9);
  if (!t || out >= 1) return null;
  const z = Math.min(118, 940 / (t.length * 0.52)), w = Math.min(1040, t.length * z * 0.52 + 90), h = z * 0.7;
  return (<AbsoluteFill><svg viewBox="0 0 1080 1920" style={{ width: "100%", height: "100%" }}><g transform={`translate(540 ${168 - out * 420}) rotate(${-2 + out * 8}) scale(${1 + 0.05 * Math.max(0, 1 - f / 8)})`}>
    <Cut><path d={`M${-w / 2} ${-h}L${-w / 5} ${-h - 7}L${w / 4} ${-h + 2}L${w / 2} ${-h - 5}L${w / 2 + 6} ${h * 0.2}L${w / 2 - 4} ${h}L${w / 6} ${h + 5}L${-w / 4} ${h - 2}L${-w / 2 - 5} ${h + 3}Z`} fill="#FFD23F" /></Cut>
    <text y={z * 0.34} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={z} fill="#2A0F0C">{t}</text></g></svg></AbsoluteFill>);
};
/** A golden egg looks round the edge for a second in every short, at the frame queue.json calls "egg". Finding it is a game across the whole channel. */
const GoldenEgg: React.FC = () => {
  const f = useCurrentFrame(), { id } = useVideoConfig(), at = (queue as { comp: string; egg?: number }[]).find((e) => e.comp === id)?.egg, g = f - (at ?? 0);
  if (!at || g < 0 || g > 38) return null;
  const n = [...id].reduce((a, c) => (a * 31 + c.charCodeAt(0)) % 9973, 7), left = n % 5 < 3, y = left ? 640 + (n % 500) : 560 + (n % 270), u = Math.min(1, g / 6, (38 - g) / 6), out = u * u * (3 - 2 * u);
  return (<AbsoluteFill><svg viewBox="0 0 1080 1920" style={{ width: "100%", height: "100%" }}><g transform={`translate(${left ? -70 + out * 96 : 1150 - out * 96} ${y}) rotate(${left ? 24 : -24})`}>
    <Cut><path d="M-46 14Q-46 -70 0 -76Q46 -70 46 14Q42 62 0 62Q-42 62 -46 14Z" fill="#FFC93C" stroke="#FFF0B0" strokeWidth={5} /></Cut><path d="M-24 -30Q-18 -50 -2 -56" stroke="#FFF6D0" strokeWidth={9} strokeLinecap="round" fill="none" />
    {[-15, 17].map((x) => <g key={x}><circle cx={x} cy={2} r={11} fill="#fff" /><circle cx={x + (left ? 3 : -3)} cy={2} r={g > 18 && g < 22 ? 0 : 6} fill="#2A0F0C" /></g>)}<path d="M-8 24Q1 33 10 24" stroke="#2A0F0C" strokeWidth={5} strokeLinecap="round" fill="none" /></g></svg></AbsoluteFill>);
};
/** A film as a vertical short, starting at frame `start`. Put the same number in queue.json as "start". */
export const Tall: React.FC<{ children: React.ReactNode; start?: number }> = ({ children, start = 0 }) => <View.Provider value={{ tall: true, from: start }}><Sequence from={-start} layout="none">{children}</Sequence><GoldenEgg /><Hook /></View.Provider>;
