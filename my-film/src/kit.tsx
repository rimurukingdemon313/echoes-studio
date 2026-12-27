// The channel's drawing kit: light, wobbly props, the hero, and the shadow.
import React from "react";
import { random } from "remotion";

export const W = 1920, H = 1080, FPS = 30, FLOOR = 820, BAR = 84;
export const TEAL = "#4FD1B8", ACCENT = "#FF3B5C", BAND = "#FFC857", NIGHT = "#0B0F1C", LINE = "#6E7689";
export const FONT = "Comic Neue";
export type P = [number, number];

// ---------- timing
export const clamp = (v: number, a = 0, b = 1) => Math.max(a, Math.min(b, v));
export const smooth = (t: number) => t * t * (3 - 2 * t);
/** Eased keyframes: k(f, [0, 30], [0, 1]). */
export const k = (f: number, t: number[], v: number[]) => {
  if (f <= t[0]) return v[0];
  for (let i = 1; i < t.length; i++)
    if (f <= t[i]) return v[i - 1] + (v[i] - v[i - 1]) * smooth((f - t[i - 1]) / (t[i] - t[i - 1]));
  return v[v.length - 1];
};
/** Overshooting pop from 0 to 1, starting at t0. */
export const pop = (f: number, t0: number) => (f < t0 ? 0 : 1 - Math.exp(-(f - t0) * 0.28) * Math.cos((f - t0) * 0.55));
export const wave = (f: number, period: number, ph = 0) => Math.sin((f / period + ph) * Math.PI * 2);
/** 1 at the moment of a hit, falling away over `len` frames. */
export const hit = (f: number, at: number, len = 10) => (f < at ? 0 : clamp(1 - (f - at) / len) ** 2);

export const mix = (a: string, b: string, t: number) => {
  const p = (c: string) => [1, 3, 5].map((i) => parseInt(c.slice(i, i + 2), 16));
  const A = p(a), B = p(b);
  return "#" + A.map((x, i) => Math.round(x + (B[i] - x) * clamp(t)).toString(16).padStart(2, "0")).join("");
};
const key = (...a: (string | number)[]) => "g" + a.join("_").replace(/[^a-zA-Z0-9_]/g, "x");

// ---------- light
export const Glow: React.FC<{ x: number; y: number; r: number; c: string; o?: number; ry?: number }> = ({ x, y, r, c, o = 1, ry }) => {
  const id = key("gl", c, Math.round(r), Math.round(ry ?? r));
  return (
    <g style={{ mixBlendMode: "screen" }} opacity={o}>
      <defs><radialGradient id={id}>
        <stop offset="0" stopColor={c} stopOpacity=".85" /><stop offset=".25" stopColor={c} stopOpacity=".38" />
        <stop offset=".6" stopColor={c} stopOpacity=".1" /><stop offset="1" stopColor={c} stopOpacity="0" />
      </radialGradient></defs>
      <ellipse cx={x} cy={y} rx={r} ry={ry ?? r} fill={`url(#${id})`} />
    </g>
  );
};

/** A soft beam falling from (x, y), `w` wide where it lands. */
export const Beam: React.FC<{ x: number; y: number; to?: number; w: number; c: string; o?: number; top?: number }> = ({ x, y, to = FLOOR, w, c, o = 1, top = 30 }) => {
  const id = key("bm", c, Math.round(y), Math.round(to));
  return (
    <g opacity={o} style={{ mixBlendMode: "screen" }}>
      <defs><linearGradient id={id} x1="0" y1={y} x2="0" y2={to} gradientUnits="userSpaceOnUse">
        <stop offset="0" stopColor={c} stopOpacity=".5" /><stop offset="1" stopColor={c} stopOpacity=".06" />
      </linearGradient></defs>
      {[1, 0.82, 0.62].map((q) => (
        <path key={q} d={`M${x - top * q} ${y}L${x + top * q} ${y}L${x + (w / 2) * q} ${to}L${x - (w / 2) * q} ${to}Z`} fill={`url(#${id})`} opacity={0.5} />
      ))}
      <ellipse cx={x} cy={to} rx={w / 2} ry={16} fill={c} opacity={0.16} />
    </g>
  );
};

// ---------- wobbly props
const jag = (pts: P[], seed: string, amp: number, closed: boolean) => {
  const out: P[] = [];
  const n = closed ? pts.length : pts.length - 1;
  for (let i = 0; i < n; i++) {
    const a = pts[i], b = pts[(i + 1) % pts.length], len = Math.hypot(b[0] - a[0], b[1] - a[1]), m = Math.max(1, Math.round(len / 70));
    for (let j = 0; j < m; j++) {
      const t = j / m;
      out.push([a[0] + (b[0] - a[0]) * t + (random(`${seed}x${i}_${j}`) - 0.5) * amp, a[1] + (b[1] - a[1]) * t + (random(`${seed}y${i}_${j}`) - 0.5) * amp]);
    }
  }
  if (!closed) out.push(pts[pts.length - 1]);
  return "M" + out.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join("L") + (closed ? "Z" : "");
};
export const Poly: React.FC<{ p: P[]; fill?: string; s?: string; sw?: number; amp?: number; seed?: string; open?: boolean; o?: number }> = ({ p, fill = "#151B2B", s = LINE, sw = 3, amp = 5, seed = "a", open, o = 1 }) => (
  <path d={jag(p, seed, amp, !open)} fill={open ? "none" : fill} stroke={s} strokeWidth={sw} strokeLinejoin="round" strokeLinecap="round" opacity={o} />
);
export const Box: React.FC<{ x: number; y: number; w: number; h: number; fill?: string; s?: string; sw?: number; amp?: number; seed?: string; o?: number }> = ({ x, y, w, h, ...r }) => (
  <Poly p={[[x, y], [x + w, y], [x + w, y + h], [x, y + h]]} seed={`b${Math.round(w)}_${Math.round(h)}`} {...r} />
);
export const Floor: React.FC<{ y?: number }> = ({ y = FLOOR }) => (
  <g><rect x={-400} y={y} width={W + 800} height={500} fill="#070A13" /><Poly open p={[[-300, y], [W + 300, y]]} seed="floor" amp={3} /></g>
);
export const Sky: React.FC<{ a?: string; b?: string }> = ({ a = "#090C17", b = "#131A2C" }) => {
  const id = key("sky", a, b);
  return (<g><defs><linearGradient id={id} x1="0" x2="0" y1="0" y2="1"><stop offset="0" stopColor={a} /><stop offset="1" stopColor={b} /></linearGradient></defs>
    <rect x={-400} y={-300} width={W + 800} height={H + 600} fill={`url(#${id})`} /></g>);
};

// ---------- the body, shared by the hero and the shadow
export type Pose = {
  hip?: P; lean?: number; neck?: P; // hip is measured from the point on the floor under the figure
  hl?: P; hr?: P; fl?: P; fr?: P; // hands and feet, same origin
  al?: number; ar?: number; ll?: number; lr?: number; // which way each limb bends
  sq?: number; // squash (>1 is wide and short)
  brow?: number; mouth?: number; open?: number; look?: P; blink?: number; dir?: number; tilt?: number;
};
const R = 80, TORSO = 104, ARM = 176, LEG = 150;
const limb = (a: P, b: P, L: number, bend: number) => {
  const dx = b[0] - a[0], dy = b[1] - a[1], d = Math.hypot(dx, dy) || 1;
  const o = Math.sqrt(Math.max(0, L * L - d * d)) * 0.62 * bend;
  return `M${a[0]} ${a[1]}Q${(a[0] + b[0]) / 2 + (-dy / d) * o} ${(a[1] + b[1]) / 2 + (dx / d) * o} ${b[0]} ${b[1]}`;
};
const solve = (p: Pose) => {
  const dir = p.dir ?? 1, hip = p.hip ?? [0, -132], lean = p.lean ?? 0;
  const chest: P = [hip[0] + Math.sin(lean) * TORSO, hip[1] - Math.cos(lean) * TORSO];
  const head: P = [chest[0] + Math.sin(lean) * 52 + (p.neck?.[0] ?? 0), chest[1] - Math.cos(lean) * 52 + (p.neck?.[1] ?? 0)];
  const sh: P = [hip[0] + Math.sin(lean) * TORSO * 0.72, hip[1] - Math.cos(lean) * TORSO * 0.72];
  return { dir, hip, chest, head, sh, hl: p.hl ?? [-46, -100], hr: p.hr ?? [46, -100], fl: p.fl ?? [-26, 0], fr: p.fr ?? [26, 0] } as const;
};
const Parts: React.FC<{ p: Pose; col: string; far: string; g?: number }> = ({ p, col, far, g = 0 }) => {
  const s = solve(p), foot = (q: P, c: string) => <ellipse cx={q[0] + 9 * s.dir} cy={q[1] - 11} rx={25 + g / 2} ry={12 + g / 2} fill={c} />;
  const line = (d: string, c: string, w = 25) => <path d={d} stroke={c} strokeWidth={w + g} fill="none" strokeLinecap="round" />;
  const lf = p.ll ?? -s.dir, rf = p.lr ?? -s.dir;
  return (
    <g>
      {line(limb(s.sh, s.hl as P, ARM, p.al ?? s.dir), far)}<circle cx={s.hl[0]} cy={s.hl[1]} r={17 + g / 2} fill={far} />
      {line(limb(s.hip as P, [s.fl[0], s.fl[1] - 13], LEG, lf), far, 27)}{foot(s.fl as P, far)}
      <path d={`M${s.hip[0]} ${s.hip[1]}L${s.chest[0]} ${s.chest[1]}`} stroke={col} strokeWidth={64 + g} strokeLinecap="round" />
      {line(limb(s.hip as P, [s.fr[0], s.fr[1] - 13], LEG, rf), col, 27)}{foot(s.fr as P, col)}
      <circle cx={s.head[0]} cy={s.head[1]} r={R + g / 2} fill={col} />
      {line(limb(s.sh, s.hr as P, ARM, p.ar ?? s.dir), col)}<circle cx={s.hr[0]} cy={s.hr[1]} r={18 + g / 2} fill={col} />
    </g>
  );
};

export const Face: React.FC<{ p: Pose; r?: number }> = ({ p, r = R }) => {
  const dir = p.dir ?? 1, [lx, ly] = p.look ?? [0, 0], b = p.brow ?? 0, m = p.mouth ?? 0, cx = (0.24 * dir + lx * 0.16) * r, cy = ly * 0.16 * r;
  const ink = "#0B1A1C";
  return (
    <g stroke={ink} strokeLinecap="round" fill="none">
      {[-1, 1].map((s) => {
        const ex = cx + s * 0.27 * r, ey = cy - 0.02 * r, inner = ex - s * 0.17 * r, outer = ex + s * 0.17 * r, by = ey - 0.33 * r - (b < 0 ? 0.05 * r : 0) + Math.max(0, b) * 0.07 * r;
        return (<g key={s}>
          <ellipse cx={ex} cy={ey} rx={0.075 * r} ry={0.095 * r * (1 - (p.blink ?? 0)) + 0.6} fill={ink} stroke="none" />
          <path d={`M${inner} ${by + b * 0.15 * r}L${outer} ${by - b * 0.13 * r}`} strokeWidth={0.075 * r} />
        </g>);
      })}
      {p.open
        ? <ellipse cx={cx} cy={cy + 0.42 * r} rx={0.12 * r} ry={0.05 * r + 0.14 * r * p.open} fill={ink} stroke="none" />
        : <path d={`M${cx - 0.2 * r} ${cy + (0.42 - m * 0.05) * r}Q${cx} ${cy + (0.42 + m * 0.2) * r} ${cx + 0.2 * r} ${cy + (0.42 - m * 0.05) * r}`} strokeWidth={0.07 * r} />}
    </g>
  );
};
export const Headband: React.FC<{ f: number; dir?: number; r?: number; wind?: number }> = ({ f, dir = 1, r = R, wind = 0.3 }) => {
  const x = -dir * 0.86 * r, y = -0.5 * r;
  const tail = (n: number) => { const L = r * (0.95 + n * 0.2); return `M${x} ${y}Q${x - dir * L * 0.5} ${y + (0.36 - wind * 0.4) * r + wave(f, 14, n * 0.3) * 9} ${x - dir * L * (0.45 + wind * 0.6)} ${y + (0.95 - wind) * r + n * 13 + wave(f, 14, 0.25 + n * 0.3) * 13}`; };
  const id = key("hb", Math.round(r));
  return (<g><path d={tail(1)} stroke="#C8923A" strokeWidth={0.15 * r} fill="none" strokeLinecap="round" /><path d={tail(0)} stroke={BAND} strokeWidth={0.15 * r} fill="none" strokeLinecap="round" />
    <clipPath id={id}><circle r={r + 1} /></clipPath>
    <path clipPath={`url(#${id})`} d={`M${-r * 1.1} ${-0.52 * r}Q0 ${-0.42 * r} ${r * 1.1} ${-0.52 * r}`} stroke={BAND} strokeWidth={0.2 * r} fill="none" /></g>);
};

export type Light = { from: P; c?: string; k?: number };
/** Our hero. `light.from` is the direction the light comes from; `light.k` is how much reaches him. */
export const Hero: React.FC<{ x: number; y?: number; s?: number; p: Pose; f: number; light?: Light; band?: boolean; wind?: number; sweat?: number }> = ({ x, y = FLOOR, s = 1, p, f, light = { from: [0, -1] }, band, wind, sweat = 0 }) => {
  const kk = light.k ?? 0.8, base = mix(TEAL, NIGHT, 0.74 - kk * 0.42), far = mix(TEAL, NIGHT, 0.86 - kk * 0.36), lit = mix(TEAL, light.c ?? "#FFFFFF", 0.22 * kk);
  const q = solve(p), sq = p.sq ?? 1, id = key("hero", Math.round(x), Math.round(light.from[0] * 9), Math.round(light.from[1] * 9), Math.round(s * 100), Math.round(kk * 50));
  const auto = (f + 48) % 97 < 5 ? 1 : 0;
  return (
    <g transform={`translate(${x} ${y}) scale(${s * sq} ${s / sq})`}>
      <ellipse cx={(q.fl[0] + q.fr[0]) / 2} cy={4} rx={92} ry={9} fill="#000" opacity={0.45} />
      <defs><radialGradient id={id} cx={0.5 + light.from[0] * 0.4} cy={0.5 + light.from[1] * 0.4} r=".95">
        <stop offset="0" stopColor={mix(base, lit, kk + 0.12)} /><stop offset=".5" stopColor={mix(base, lit, kk * 0.72)} /><stop offset="1" stopColor={base} />
      </radialGradient></defs>
      <Parts p={p} col={mix(base, lit, kk * 0.55)} far={far} />
      <g transform={`translate(${q.head[0]} ${q.head[1]}) rotate(${(p.tilt ?? 0) + ((p.lean ?? 0) * 180) / Math.PI * 0.45})`}>
        <circle r={R} fill={`url(#${id})`} />
        {band && <Headband f={f} dir={q.dir} wind={wind} />}
        <Face p={{ ...p, blink: p.blink ?? auto }} />
        {sweat > 0 && [0, 1, 2].map((i) => { const t = ((f + i * 13) % 38) / 38; return <ellipse key={i} cx={-q.dir * (30 + i * 26) - t * 40 * q.dir} cy={-R * 0.7 + t * 90} rx={5} ry={9} fill="#BDF3FF" opacity={(1 - t) * sweat} />; })}
      </g>
      {/* the near arm goes over the head again so punches read clearly */}
      <path d={limb(q.sh, q.hr as P, ARM, p.ar ?? q.dir)} stroke={mix(base, lit, kk * 0.68)} strokeWidth={25} fill="none" strokeLinecap="round" /><circle cx={q.hr[0]} cy={q.hr[1]} r={18} fill={mix(base, lit, kk * 0.8)} />
    </g>
  );
};

/** His inner voice. Pure black, a glowing outline, two slits for eyes. */
export const Shadow: React.FC<{ x: number; y?: number; s?: number; p?: Pose; f: number; o?: number; smile?: number }> = ({ x, y = FLOOR, s = 1.4, p = {}, f, o = 1, smile = 0 }) => {
  const q = solve(p), d = q.dir, b = 0.9 + 0.1 * wave(f, 50), blink = (f + 65) % 131 < 4 ? 0.15 : 1;
  return (
    <g opacity={o} transform={`translate(${x} ${y}) scale(${s} ${s * 1.1 * (1 + 0.008 * wave(f, 70))})`}>
      <Glow x={q.head[0]} y={q.head[1] + 60} r={330} c={ACCENT} o={0.42 * b} />
      <g opacity={0.1 * b}><Parts p={p} col={ACCENT} far={ACCENT} g={34 / s} /></g><g opacity={0.2 * b}><Parts p={p} col={ACCENT} far={ACCENT} g={18 / s} /></g>
      <Parts p={p} col={ACCENT} far={mix(ACCENT, "#000000", 0.35)} g={8 / s} /><Parts p={p} col="#020308" far="#020308" />
      <g transform={`translate(${q.head[0]} ${q.head[1]}) rotate(${p.tilt ?? 0})`}>
        {[-1, 1].map((e) => (<g key={e} transform={`translate(${20 * d + e * 27} -4) rotate(${e * 17}) scale(1 ${blink})`}><ellipse rx={21} ry={11} fill={ACCENT} opacity={0.3} /><path d="M-18 0Q0 -9 18 0Q0 7 -18 0Z" fill="#FFD9DF" stroke={ACCENT} strokeWidth={3} /></g>))}
        {smile > 0 && <path d={`M${20 * d - 26 * smile} 32Q${20 * d} ${32 + 22 * smile} ${20 * d + 26 * smile} 32`} stroke={ACCENT} strokeWidth={5} fill="none" strokeLinecap="round" />}
      </g>
    </g>
  );
};

/** One cycle of running, for feet, hands and hips. `t` counts strides. */
export const run = (t: number, e = 1): Pose => {
  const a = t * Math.PI * 2, foot = (h: number): P => [Math.cos(h) * 84 * e + 4, -Math.max(0, Math.sin(h)) * 74 * e];
  return {
    hip: [0, -126 - Math.abs(Math.sin(a)) * 20 * e], lean: 0.2 * e, fl: foot(a + Math.PI), fr: foot(a), dir: 1,
    hl: [40 + Math.cos(a) * 74 * e, -196 - Math.cos(a) * 26 * e], hr: [40 - Math.cos(a) * 74 * e, -196 + Math.cos(a) * 26 * e], al: 1, ar: 1, sq: 1 + 0.03 * Math.cos(a * 2) * e,
  };
};

// ---------- words
export const Narrator: React.FC<{ f: number; from: number; to: number; children: string }> = ({ f, from, to, children }) => {
  const o = Math.min(clamp((f - from) / 14), clamp((to - f) / 14));
  return o <= 0 ? null : <text x={W / 2} y={184 - 8 * (1 - o)} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={46} fill="#fff" opacity={o}>{children}</text>;
};
export const Says: React.FC<{ f: number; from: number; to: number; x: number; y: number; size?: number; children: string; anchor?: "start" | "middle" | "end" }> = ({ f, from, to, x, y, size = 58, children, anchor = "start" }) => {
  if (f < from || f > to) return null;
  const o = Math.min(clamp((f - from) / 6), clamp((to - f) / 12));
  return <g opacity={o} transform={`translate(${x + wave(f, 9) * 0.8} ${y}) scale(${0.85 + 0.15 * pop(f, from)}) rotate(${wave(f, 80) * 0.7})`}>
    <text textAnchor={anchor} fontFamily={FONT} fontWeight={700} fontSize={size} fill={ACCENT} stroke={ACCENT} strokeWidth={16} opacity={0.14} strokeLinejoin="round">{children}</text>
    <text textAnchor={anchor} fontFamily={FONT} fontWeight={700} fontSize={size} fill={ACCENT}>{children}</text></g>;
};
export const Day: React.FC<{ n: number; f: number; bump?: number }> = ({ n, f, bump }) => {
  const s = bump === undefined ? 1 : 1 + 0.35 * hit(f, bump, 14);
  return <g transform={`translate(64 158) scale(${s})`}><text fontFamily={FONT} fontWeight={700} fontSize={38} fill={s > 1.02 ? BAND : "#C9CFDD"} letterSpacing={2}>DAY {n}</text></g>;
};
export const Reps: React.FC<{ n: number; f: number; at: number; x: number; y: number }> = ({ n, f, at, x, y }) => {
  const q = pop(f, at), t = clamp((f - at) / 26);
  return f < at ? null : <text x={x} y={y - t * 34} textAnchor="middle" fontFamily={FONT} fontWeight={700} fontSize={104 * (0.6 + 0.4 * q)} fill={BAND} opacity={1 - t ** 3} transform={`rotate(-5 ${x} ${y})`}>{n}</text>;
};

// ---------- impact
export const Impact: React.FC<{ f: number; at: number; x: number; y: number; big?: number }> = ({ f, at, x, y, big = 1 }) => {
  const h = hit(f, at, 9);
  if (h <= 0) return null;
  const t = 1 - h;
  return (<g>
    {Array.from({ length: 22 }, (_, i) => { const a = (i / 22) * Math.PI * 2 + random(`sp${at}_${i}`) * 0.25, r0 = (90 + t * 260 + random(`r${at}_${i}`) * 70) * big, L = (90 + random(`l${at}_${i}`) * 230) * big; return <path key={i} d={`M${x + Math.cos(a) * r0} ${y + Math.sin(a) * r0}L${x + Math.cos(a) * (r0 + L)} ${y + Math.sin(a) * (r0 + L)}`} stroke="#fff" strokeWidth={(3 + 6 * random(`w${i}`)) * big} strokeLinecap="round" opacity={h} />; })}
    <Glow x={x} y={y} r={420 * big} c="#FFFFFF" o={h * 0.9} /><rect x={-400} y={-300} width={W + 800} height={H + 600} fill="#fff" opacity={h * 0.32 * big} />
  </g>);
};
export const shake = (f: number, at: number, amp = 16): P => { const h = hit(f, at, 12); return [Math.sin(f * 2.9) * amp * h, Math.cos(f * 3.7) * amp * h]; };
/** Locked camera with an optional slow push-in on a point. */
export const Cam: React.FC<{ z?: number; at?: P; d?: P; children: React.ReactNode }> = ({ z = 1, at = [W / 2, H / 2], d = [0, 0], children }) => (
  <g transform={`translate(${W / 2 + d[0]} ${H / 2 + d[1]}) scale(${z}) translate(${-(W / 2 + (at[0] - W / 2) * (1 - 1 / z) * 1.0) * 1} ${-(H / 2 + (at[1] - H / 2) * (1 - 1 / z))})`}>{children}</g>
);
