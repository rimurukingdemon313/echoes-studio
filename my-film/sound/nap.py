"""Score for NAP: taiko for the strongest man, a lullaby that keeps getting interrupted. Run: python sound/nap.py"""
from mini import *
z = Story("nap"); s, w = z.s, z.w
def sub(n, d=1.2, g=.8): x = t(d); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(hz(n) * (1 + g * np.exp(-x * 14))) / SR)) * np.clip(x * 200, 0, 1) * np.exp(-x * 2.2)
def choir(ns, d, a=.4): x = t(d); return low(sum(((x * hz(n) * q) % 1 - .5) for n in ns for q in (.996, 1, 1.005)), 900) * np.clip(x / a, 0, 1) * np.clip((d - x) / .4, 0, 1) * .1
def pad(a, b, chords, v=1.0): n = len(chords); L = (b - a) / n; [put(a + i * L, choir(c, L / 30 + .35), v) for i, c in enumerate(chords)]
def hitb(at, v=1.0): put(at, thump(150, 24, .9), 1.8 * v); put(at, sub(33), .9 * v); put(at, crash(1.2), .6 * v)
def war(a, b, v=1.0, st=10): bars(a, b, (0,), st * 4, lambda at, q, n: (put(at, thump(95, 32, .4), 1.3 * v), put(at + st * 2, thump(130, 40, .25), .8 * v), put(at + st * 3, snare(.2), .7 * v)))
def fire(at, d, v): x = t(d); put(at, low(rng.normal(size=len(x)), 1500) * np.clip(x * 8, 0, 1) * np.clip((d - x) * 4, 0, 1) * (.8 + .2 * np.sin(2 * np.pi * 13 * x)), v)
Am, F, Dm, E = (45, 52, 57, 60), (41, 53, 57, 60), (38, 50, 57, 62), (40, 52, 56, 59)
def lull(a, b, v=.55, r=72): [put(at, xylo(r + (0, 4, 7, 12, 7, 4)[n % 6], .8), v) for n, at in enumerate(np.arange(a, b - 1, 11))]
def stop(at): put(at, high(swish(.25), 900), .9); put(at, whistle(80, .2, 60), .3)
hitb(4, 1.4); war(4, s[1] - 14, 1.2, 7.5); pad(0, s[1] - 12, (Am, F, Dm, E), 1.5); play(6, [(57, .3), (57, .15), (60, .15), (64, .6), (62, .3), (57, .8)], brass, .8); stop(s[1] - 12)
lull(s[1], s[2], .8); ding(s[1] + 2, .6)
k_ = w(2, "wake") - 6; lull(s[2], s[2] + 26, .5); bars(s[2] + 20, s[3], (0,), 15, lambda at, r, n: (put(at, snare(.09), .3 + n * .05), put(at + 7.5, snare(.06), .2 + n * .04), put(at, thump(110, 44, .2), .5 + n * .08))); play(k_, [(65, .15), (65, .15), (65, .15), (70, .5), (65, .15), (70, .6)], brass, .9); cheer(k_, 2.0, 1.1)
o = w(3, "out") - 6; put(s[3], swish(.7), .5); x = t(1.4); put(o, low(rng.normal(size=len(x)), 900) * np.exp(-x * 1.7), 2.4); put(o, sub(36), .9)
put(s[4] + 4, whistle(76, 1.5, 74), .16); [put(s[4] + 6 + i * 9, clank(), .14 - i * .015) for i in range(6)]; [put(s[4] + 14 + i * 7, bubble(900 - i * 60, 500, .15), .25) for i in range(5)]
l = w(5, "lands") - 5; lull(s[5], l - 14, .5); put(l - 16, whistle(96, .55, 60), .4); hitb(l, 1.7); put(l + 4, low(brass(33, 1.4, -3, 3), 700), 2.0); war(l + 14, s[6], 1.0, 6)
e = w(6, "one") - 5; put(s[6], thump(56, 34, .4), 1.4); put(s[6] + 16, thump(56, 34, .4), 1.4); hitb(e, 1.2); put(e, choir((45, 51, 57, 63), 1.3, .03), 2.2); put(e + 9, xylo(98, .8), .5)
walk(s[7], s[8], (48, 53, 55, 48), lambda n: tuba(n - 12, .25), .8); chop(s[7], s[8], (48, 53, 55, 48), lambda n: pluck(n, .2, .6), .35); put(s[7] + 8, bubble(500, 200, .3), .8); f_ = w(7, "fixes") - 6
[put(at, thump(260, 140, .06), 1.3) for at in np.arange(f_ + 7, s[8] - 2, 7)]; [put(at, clank(), .25) for at in np.arange(f_ + 7, s[8] - 2, 7)]
lull(s[8] + 4, w(9, "fly") - 40, .7); pad(s[8], w(9, "fly") - 40, (F, (43, 55, 59, 62)), .6)
def buzz(d, a, b): x = t(d); q = np.linspace(a, b, len(x)) + 14 * np.sin(2 * np.pi * 5 * x); return low(np.sign(np.sin(2 * np.pi * np.cumsum(q) / SR)), 1800) * np.clip(x * 8, 0, 1) * .3
y = w(9, "fly") - 3; put(s[9], buzz((y - s[9]) / 30, 180, 215), 1.0); hitb(y, 1.7); put(y, buzz((s[-1] - y) / 30, 150, 170), 1.7); put(y, low(brass(33, 1.6, -2, 1), 700), 2.0); put(y + 4, choir((45, 51, 57, 63), 1.6, .03), 2.4); z.end(.3)
