"""Score for HEAVY: a glass note for truth, a crash for every lie, wings at the end. Run: python sound/heavy.py"""
from mini import *
z = Story("heavy"); s, w = z.s, z.w
def sub(n, d=1.2, g=.8): x = t(d); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(hz(n) * (1 + g * np.exp(-x * 14))) / SR)) * np.clip(x * 200, 0, 1) * np.exp(-x * 2.2)
def choir(ns, d, a=.4): x = t(d); return low(sum(((x * hz(n) * q) % 1 - .5) for n in ns for q in (.996, 1, 1.005)), 900) * np.clip(x / a, 0, 1) * np.clip((d - x) / .4, 0, 1) * .1
def pad(a, b, chords, v=1.0): n = len(chords); L = (b - a) / n; [put(a + i * L, choir(c, L / 30 + .35), v) for i, c in enumerate(chords)]
def hitb(at, v=1.0): put(at, thump(150, 24, .9), 1.8 * v); put(at, sub(33), .9 * v); put(at, crash(1.2), .6 * v)
def war(a, b, v=1.0, st=10): bars(a, b, (0,), st * 4, lambda at, q, n: (put(at, thump(95, 32, .4), 1.3 * v), put(at + st * 2, thump(130, 40, .25), .8 * v), put(at + st * 3, snare(.2), .7 * v)))
def fire(at, d, v): x = t(d); put(at, low(rng.normal(size=len(x)), 1500) * np.clip(x * 8, 0, 1) * np.clip((d - x) * 4, 0, 1) * (.8 + .2 * np.sin(2 * np.pi * 13 * x)), v)
Am, F, Dm, E = (45, 52, 57, 60), (41, 53, 57, 60), (38, 50, 57, 62), (40, 52, 56, 59)
def glass(at, r=69, v=.5): [put(at + i * 3, xylo(r + n, 1.1), v) for i, n in enumerate((0, 7, 12, 16))]
pad(0, s[1], (Am, F), 1.0); glass(4); glass(38, 72, .4)
l = w(1, "lie") - 5; pad(s[1], l, (Dm, E), 1.1); put(l, swish(.25), 1.2); hitb(l + 4, 1.5); put(l + 4, clank(), 1.4)
walk(s[2], s[3], (45, 50), lambda n: tuba(n - 12, .3), .9, (0, 7)); b = w(2, "brave") - 6; play(s[2] + 6, [(57, .2), (57, .1), (57, .1), (64, .5)], brass, .6); put(b, low(brass(33, 1.2, -2, 1.5), 500), 1.4); [put(b + 4 + i * 5, clank(), .16 + i * .05) for i in range(int((s[3] - b) // 5))]
k_ = max(s[3] + 2, w(3, "breaks") - 6); hitb(k_, 1.7); put(k_ + 2, high(low(rng.normal(size=int(.8 * SR)), 4000), 300) * np.exp(-t(.8) * 4), 1.4); put(k_ + 6, whistle(92, .9, 58), .35)
bars(s[4], s[5], (0,), 15, lambda at, r, n: (put(at, snare(.09), .6), put(at + 7.5, snare(.06), .35), put(at, tuba(33 if n % 2 else 38, .2), .9))); a = w(4, "afraid") - 5; put(a, low(brass(33, .9, -2, 1.5), 500), 1.3); play(s[4] + 4, [(62, .15), (62, .15), (69, .5)], brass, .5); [put(s[5] - 9 + i * 3, clank(), .5) for i in range(3)]
hitb(s[5], .9); put(s[5] + 3, whistle(86, 1.2, 50), .3); [put(s[5] + 24 + i * 16, bubble(500, 420, .12), .6) for i in range(5)]; [put(s[5] + 30 + i * 30, tick(), .8) for i in range(3)]
u = w(6, "finger") - 8; pad(s[6], s[7], (F, Am, F, E), 1.2); glass(u, 72, .7); put(u, choir((60, 64, 69, 72), 1.6, .1), 1.6)
pad(s[7], s[8], (Dm,), 1.3); [put(s[7] + i * 8, thump(56, 36, .2), .9) for i in range(7)]
h = w(8, "hungry") - 4; walk(s[8], s[9], (57, 53), lambda n: pluck(n, .6, .4), .6, step=12); put(h, low(brass(28, .8, 3, 6), 300), 1.6); put(h + 6, bubble(90, 160, .5), 1.4)
g = w(9, "flew") - 6; put(s[9], swish(.8), .9); hitb(g, 1.2); pad(g, s[-1], ((45, 57, 61, 64), (50, 57, 62, 66), (45, 57, 61, 64)), 2.2); war(g, s[-1] - 10, .9, 7.5); play(g, [(69, .25), (73, .25), (76, .25), (81, .5), (78, .25), (81, 1.0)], brass, .85); glass(g + 20, 81, .5); z.end(.8)
