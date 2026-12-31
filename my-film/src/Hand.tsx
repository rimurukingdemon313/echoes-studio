// A paper hand that reaches in from above. x, y is the point where its two fingers pinch.
import React from "react";
import { Cut } from "./paper";
export const Hand: React.FC<{ x: number; y: number; s?: number; open?: number; rot?: number; sleeve?: string }> = ({ x, y, s = 1.15, open = 0, rot = 0, sleeve = "#3A6AF0" }) => <g transform={`translate(${x} ${y}) rotate(${rot}) scale(${s})`}>
  <Cut><path d="M-84 -890H84V-250H-84Z" fill={sleeve} /><path d="M-98 -268H98V-212H-98Z" fill="#FFFFFF" /></Cut>
  <Cut><path d={`M44 -128Q${64 + open * 30} -66 ${20 + open * 34} -8`} stroke="#F0AE80" strokeWidth={42} fill="none" strokeLinecap="round" /><path d="M-72 -216H72Q92 -150 62 -96Q20 -66 -44 -84Q-92 -120 -72 -216Z" fill="#FFCBA4" /><path d={`M-40 -112Q${-66 - open * 30} -56 ${-20 - open * 34} -4`} stroke="#FFCBA4" strokeWidth={44} fill="none" strokeLinecap="round" /><path d="M2 -98Q10 -70 4 -58M38 -104Q50 -84 46 -70" stroke="#F0AE80" strokeWidth={9} fill="none" strokeLinecap="round" /></Cut></g>;
