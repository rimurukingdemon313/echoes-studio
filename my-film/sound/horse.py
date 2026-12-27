"""Score for HORSE: a heroic march with a stomach ache. Run: python sound/horse.py"""
from mini import *

z = Story("horse"); s, w = z.s, z.w
def march(a, b, r, v=1.0, step=7.5):
    bars(a, b, r, step * 2, lambda at, q, n: (put(at, tuba(q - 12, .2), .8 * v), put(at, thump(130, 48, .2), .9 * v))); bars(a + step, b, r, step * 2, lambda at, q, n: (put(at, brass(q + 4, .1, 0, .5), .28 * v), put(at, brass(q + 7, .1, 0, .5), .24 * v), put(at, snare(), .5 * v)))
g = w(0, "giant") - 5; play(0, [(64, .25), (64, .12), (64, .12), (69, .5)], brass, .55); march(20, s[1], (57, 57)); drop(g, 1.4)
march(s[1], w(1, "nobody") - 6, (57, 62), 1.0); h = w(1, "nobody") - 4; put(h, high(low(rng.normal(size=int(.5 * SR)), 7000), 2500) * np.exp(-t(.5) * 4), .6)
walk(h, s[2], (45, 46), lambda n: pluck(n, .3, .4), .5, (0, 1, 0, 1), 7.5); march(s[2], s[3], (57, 57, 62, 64), 1.0, 6)
[put(s[2] + i * 15, whistle(70, .3, 76), .14) for i in range(int((s[3] - s[2]) // 15))]; [put(s[3] + i * 5, xylo(n, .5), .5) for i, n in enumerate((76, 80, 83, 88, 92))]; ding(w(3, "free"), .5)
b = w(4, "beans") - 4; put(s[4], thump(70, 35, .7), 1.0); drop(b, 1.1)
def tummy(at, v=.8): x = t(.8); put(at, np.sin(2 * np.pi * np.cumsum(70 + 50 * np.sin(2 * np.pi * 5 * x) * np.sin(2 * np.pi * 1.7 * x)) / SR) * np.sin(np.pi * x / .8), v)
tummy(b + 6, 1.2); tummy(s[5], 1.0); tummy(s[5] + 24, 1.2)
for i in range(int((s[6] - s[5]) // 4)): put(s[5] + i * 4, square(57 + i, .08), .1 + .012 * i); put(s[5] + i * 4, tick(), .5)
o = w(6, "oh") + 9
def toot(sec, f0, f1): x = t(sec); f = np.linspace(f0, f1, len(x)) * (1 + .12 * np.sin(2 * np.pi * 13 * x) + .06 * np.sin(2 * np.pi * 31 * x)); y = np.tanh(np.sin(2 * np.pi * np.cumsum(f) / SR) * 6) * (.6 + .4 * np.sign(np.sin(2 * np.pi * np.cumsum(f * .5) / SR))); return low(y, 1500) * np.clip(x * 40, 0, 1) * np.clip((sec - x) * 9, 0, 1)
put(o, toot(1.05, 150, 62), 1.5); drop(o, 1.2)
put(s[7], tuba(33, .6), .6); put(w(7, "fart") - 4, brass(47, .7, 4, 1.0), .7); march(s[8], s[9], (62, 62), 1.1, 3.75); cheer(s[8], 1.6, .5)
march(s[9], s[-1], (69, 69, 74, 69), 1.1, 6); play(s[9], [(76, .25), (76, .12), (76, .12), (81, .5), (80, .25), (81, 1.2)], brass, .6); cheer(w(9, "won"), 2.0, .45); put(s[-1] - 14, toot(.28, 210, 170), .9); z.end(0.05)
