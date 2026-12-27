"""Score for BROTHER: a low choir and a slow drum, a hammer for iron, a roar for fire, a music box for the cake. Run: python sound/brother.py"""
from mini import *
z = Story("brother"); s, w = z.s, z.w
def sub(n, d=1.2, g=.8): x = t(d); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(hz(n) * (1 + g * np.exp(-x * 14))) / SR)) * np.clip(x * 200, 0, 1) * np.exp(-x * 2.2)
def choir(ns, d, a=.4): x = t(d); return low(sum(((x * hz(n) * q) % 1 - .5) for n in ns for q in (.996, 1, 1.005)), 900) * np.clip(x / a, 0, 1) * np.clip((d - x) / .4, 0, 1) * .1
def pad(a, b, chords, v=1.0): n = len(chords); L = (b - a) / n; [put(a + i * L, choir(c, L / 30 + .35), v) for i, c in enumerate(chords)]
def hitb(at, v=1.0): put(at, thump(150, 24, .9), 1.8 * v); put(at, sub(33), .9 * v); put(at, crash(1.2), .6 * v)
def war(a, b, v=1.0, st=10): bars(a, b, (0,), st * 4, lambda at, q, n: (put(at, thump(95, 32, .4), 1.3 * v), put(at + st * 2, thump(130, 40, .25), .8 * v), put(at + st * 3, snare(.2), .7 * v)))
def fire(at, d, v): x = t(d); put(at, low(rng.normal(size=len(x)), 1500) * np.clip(x * 8, 0, 1) * np.clip((d - x) * 4, 0, 1) * (.8 + .2 * np.sin(2 * np.pi * 13 * x)), v)
Am, F, Dm, E = (45, 52, 57, 60), (41, 53, 57, 60), (38, 50, 57, 62), (40, 52, 56, 59)
pad(0, s[2], (Am, F, Dm, E), 1.3); [put(i, thump(60, 34, .5), 1.2) for i in np.arange(4, s[2], 30)]; put(w(0, "eats") - 3, low(brass(33, .9, -2, 2), 500), 1.6); put(w(1, "little") - 5, swish(.4), .8)
pad(s[2], s[3], (Am, E), 1.0); [put(s[2] + i * 16, tick(), .7) for i in range(4)]; put(w(2, "stick") + 6, xylo(88, .6), .5); put(w(2, "stick") + 9, pluck(76, .4), .5)
a = w(3, "tore") - 3; [put(a + i * 2, swish(.22), 1.5) for i in range(3)]; hitb(a, 1.1); put(a + 2, high(low(rng.normal(size=int(.5 * SR)), 6000), 1500) * np.exp(-t(.5) * 6), .9)
pad(s[4], s[5], (Am, F), .7); i = w(4, "iron") - 5; put(i, clank(), 2.2); put(i, low(clank(), 900), 2.0); hitb(i, .8); put(i, choir((57, 64, 69), 1.2, .03), 1.8); put(i + 14, high(clank(), 3000), .6)
fire(s[5], (s[6] - s[5]) / 30, 1.3); war(s[5], s[6], .8); put(w(5, "melted"), whistle(76, .9, 60), .25)
i = w(6, "fire") - 6; pad(s[6], i, (Dm,), .7); hitb(i, 1.1); fire(i, (s[8] - i) / 30, .5); put(i, choir((60, 64, 69, 72), 1.4, .03), 2.0); war(i, s[8], .9)
b = w(7, "step") + 6; put(b, thump(80, 26, .7), 2.0); put(b + 2, boing(.3), .3)
x = t(max(.5, (w(8, "whole") - s[8] - 4) / 30)); put(s[8], low(rng.normal(size=len(x)), 900) * (x / x[-1]) ** 2, 1.6); g = w(8, "whole") - 4; hitb(g, 1.2); put(g + 8, bubble(300, 80, .3), 1.3)
[put(i, thump(56, 36, .3), 1.3) for i in np.arange(s[9] + 4, s[10], 14)]
h, c = w(10, "he") - 6, w(10, "becomes") - 6; [hitb(i, .6) for i in (s[10] + (h - s[10]) / 2, h)]; [put(s[10] + k * 5, snare(), .1 + k * .05) for k in range(int((c - s[10]) // 5))]; hitb(c, 1.4); put(c, low(brass(33, 1.1, -3, 2), 700), 2.0); put(c, choir((57, 64, 69, 73), 1.3, .03), 2.2)
p = w(11, "split") - 5; war(s[11], s[12], 1.2, 7); hitb(p, 1.5); x = t(1.5); put(p, low(rng.normal(size=len(x)), 500) * np.exp(-x * 2), 2.4); play(p, [(69, .2), (73, .2), (76, .9)], brass, 1.0)
[put(s[12] + 4 + k * 7.5, xylo(n, .7), .5) for k, n in enumerate((81, 85, 88, 85, 86, 83, 80, 83, 81, 85, 88, 93, 90, 88, 85, 81))]; walk(s[12] + 4, s[-1] - 20, (57, 62, 64, 57), lambda n: tuba(n - 12, .35), .7, (0, 7), 15); d = w(12, "one") - 6; put(d, boing(.3), .5); cheer(w(12, "cake") + 10, 1.4, .9); z.end(.6)
