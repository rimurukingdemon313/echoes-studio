"""Score for SHADOW: a music box for bed, a war under a red moon, tiptoes for the morning. Run: python sound/shadow.py"""
from mini import *
z = Story("shadow"); s, w = z.s, z.w
def sub(n, d=1.2, g=.8): x = t(d); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(hz(n) * (1 + g * np.exp(-x * 14))) / SR)) * np.clip(x * 200, 0, 1) * np.exp(-x * 2.2)
def choir(ns, d, a=.4): x = t(d); return low(sum(((x * hz(n) * q) % 1 - .5) for n in ns for q in (.996, 1, 1.005)), 900) * np.clip(x / a, 0, 1) * np.clip((d - x) / .4, 0, 1) * .1
def pad(a, b, chords, v=1.0): n = len(chords); L = (b - a) / n; [put(a + i * L, choir(c, L / 30 + .35), v) for i, c in enumerate(chords)]
def hitb(at, v=1.0): put(at, thump(150, 24, .9), 1.8 * v); put(at, sub(33), .9 * v); put(at, crash(1.2), .6 * v)
def war(a, b, v=1.0, st=10): bars(a, b, (0,), st * 4, lambda at, q, n: (put(at, thump(95, 32, .4), 1.3 * v), put(at + st * 2, thump(130, 40, .25), .8 * v), put(at + st * 3, snare(.2), .7 * v)))
def fire(at, d, v): x = t(d); put(at, low(rng.normal(size=len(x)), 1500) * np.clip(x * 8, 0, 1) * np.clip((d - x) * 4, 0, 1) * (.8 + .2 * np.sin(2 * np.pi * 13 * x)), v)
Am, F, Dm, E = (45, 52, 57, 60), (41, 53, 57, 60), (38, 50, 57, 62), (40, 52, 56, 59)
def box(a, b, v=.5, r=69): [put(at, xylo(r + (0, 7, 12, 7, 3, 10, 15, 10)[n % 8], .7), v) for n, at in enumerate(np.arange(a, b - 1, 10))]
g = w(0, "shadow") - 6; pad(0, s[1], (Am, F, Dm, E), 1.1); box(2, g, .55); put(26, xylo(93, .4), .4); put(g, low(brass(33, 1.4, -2, 1), 600), 1.7); put(g, swish(.8), 1.0); put(g + 24, sub(33), 1.0)
h = w(1, "war") - 5; hitb(h, 1.1); put(h, low(brass(45, 1, 0, .5), 1200), 1.2); war(s[1], s[3], 1.1, 5)
for n, at in enumerate(np.arange(s[2] + 4, s[3] - 2, 9)): put(at, swish(.16), 1.5, (-.4, .4)[n % 2]); put(at, clank(), .5, (-.3, .3)[n % 2]); put(at + 1, thump(190, 60, .12), 1.1); put(at, brass(57 + n, .14), .5)
o = w(3, "one") - 4; pad(s[3], o, (Dm,), 1.2); put(s[3], low(brass(30, (o - s[3]) / 30, -2, 2), 500), 1.8); hitb(o, 1.6); put(o, choir((57, 64, 69, 73), 1.6, .03), 2.4); put(o + 3, high(low(rng.normal(size=int(.6 * SR)), 6000), 1200) * np.exp(-t(.6) * 5), .9)
u, q = w(4, "up"), w(4, "runs") - 7; play(s[4], [(64, .3), (69, .3), (73, .3), (76, .9)], brass, .5); put(u, xylo(93, .5), .5); put(u + 2, whistle(80, .3, 92), .3); [put(at, pluck(57 + (n % 4) * 3, .14, .8), .9) for n, at in enumerate(np.arange(q, s[5], 4))]; [put(at, tick(), .7) for at in np.arange(q, s[5], 4.5)]
d = w(5, "bed") - 4; [put(at, pluck(60 + n * 2, .14, .8), .8) for n, at in enumerate(np.arange(s[5], d, 5))]; put(d, whistle(88, .3, 64), .4); put(d + 3, thump(120, 50, .2), 1.2); l = w(5, "fiftynine"); [put(l - 14 + k * 8, tick(), 1.0) for k in range(6)]; [put(l + 34 + k * 4, square(88, .06), .35) for k in range(4)]
sad(s[6] + 6, .5); walk(s[6], s[8], (48, 53), lambda n: pluck(n, .5, .4), .55); chop(s[7], s[8], (48, 53), lambda n: pluck(n, .2, .6), .3)
[put(s[8] + 10 + k * 12, bubble(300, 260, .12), .8) for k in range(3)]; put(s[8], tuba(33, .9), .6)
box(s[9], s[-1] - 24, .6, 72); walk(s[9], s[-1] - 24, (48, 53, 55, 48), lambda n: tuba(n - 12, .3), .7); y = w(9, "holds") - 8; ding(y + 4, .6); chop(y, s[-1] - 20, (48, 53, 55), lambda n: pluck(n, .3, .5), .35); z.end(.6)
