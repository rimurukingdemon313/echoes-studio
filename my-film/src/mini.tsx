// One picture per spoken line, for mini stories laid out by films/layout.py. A picture is a function of its own frame `f`,
// its length `n`, and `c("word")`: the frame on which the narrator says that word (`c("word", 1)` for the second time).
import React from "react";
import { FPS, P, mix, wave } from "./kit";
import { Cut, Film, PAPER, Shot, voice } from "./paper";
import { Face } from "./Minis";

export type At = { f: number; n: number; c: (word: string, nth?: number) => number; say: number };
export type Picture = (a: At) => React.ReactNode;
type Script = { at: number[]; len?: number[]; hide?: number[] };
type Times = { lines: number[][]; words: (string | number)[][] };
const plain = (w: string) => w.toLowerCase().replace(/[^a-z0-9]/g, "");
export const build = (name: string, s: Script, t: Times, pictures: Picture[], cx: Record<number, (f: number) => number> = {}) => {
  if (!s.len || s.len.length !== pictures.length) throw new Error(`${name}: ${pictures.length} pictures for ${s.len?.length ?? 0} lines; run films/layout.py`);
  let start = 0;
  const shots: Shot[] = pictures.map((Pic, i) => {
    const from = start, n = s.len![i]; start += n;
    const c = (w: string, nth = 0) => { const q = t.words.filter((z) => z[3] === i && plain(String(z[0])) === w)[nth]; if (!q) throw new Error(`${name}: line ${i} has no word "${w}" number ${nth}`); return Math.round(s.at[i] - from + (Number(q[1]) - t.lines[i][0]) * FPS); };
    // how far a mouth is open for the word being said, for characters who tell their own story
    const lips = (f: number) => { const now = (f + from - s.at[i]) / FPS + t.lines[i][0], q = t.words.find((z) => z[3] === i && now >= Number(z[1]) - 0.02 && now < Number(z[2])); return q ? 0.25 + 0.75 * Math.abs(Math.sin(((now - Number(q[1])) * FPS * Math.PI) / 5 + 0.6)) : 0; };
    return [n, ({ f }: { f: number }) => <>{Pic({ f, n, c, say: lips(f) })}</>, cx[i] ?? (() => 960)];
  });
  return { shots, frames: start, name, el: <Film shots={shots} audio={name} voice={voice(s, t)} /> };
};

export type Mood = { brow?: number; mouth?: number; open?: number; blink?: number; look?: P };
export type Thing = Mood & { x: number; y: number; s?: number; f: number; rot?: number; sq?: number; dir?: number };
export const INK = "#1A1830", GOLD = "#FFC857";
export const Put: React.FC<{ x: number; y: number; s?: number; rot?: number; sq?: number; dir?: number; children: React.ReactNode }> = ({ x, y, s = 1, rot = 0, sq = 1, dir = 1, children }) => <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s * sq * dir} ${s / sq})`}>{children}</g>;
/** A paper shape with a paler cut edge. */
export const Bit: React.FC<{ d: string; c: string; w?: number; t?: string; e?: number }> = ({ d, c, w = 4, t, e = 0.35 }) => <path d={d} transform={t} fill={c} stroke={mix(c, PAPER, e)} strokeWidth={w} strokeLinejoin="round" />;
export const Line2: React.FC<{ d: string; c?: string; w?: number; t?: string }> = ({ d, c = INK, w = 10, t }) => <path d={d} transform={t} fill="none" stroke={c} strokeWidth={w} strokeLinecap="round" strokeLinejoin="round" />;
export const Star: React.FC<{ x: number; y: number; r?: number; c?: string; rot?: number }> = ({ x, y, r = 30, c = GOLD, rot = 0 }) => <path transform={`translate(${x} ${y}) rotate(${rot}) scale(${r / 30})`} d="M0 -30L8 -8L30 0L8 8L0 30L-8 8L-30 0L-8 -8Z" fill={c} filter="url(#cut)" />;
export const twinkle = (f: number, n: number, y0 = -200, y1 = 600) => Array.from({ length: n }, (_, i) => <circle key={i} cx={560 + ((i * 197) % 800)} cy={y0 + ((i * 131) % (y1 - y0))} r={(3 + (i % 3) * 2) * (0.75 + 0.25 * wave(f, 40, i * 0.17))} fill="#FFF4D0" />);
export { Face };
