"""Score for EARTH: a fight march, three hits, then elevator music for the fridge. Run: python sound/earth.py"""
from mini import *
z = Story("earth"); s, w = z.s, z.w
def sub(n, d=1.2, g=.8): x = t(d); return np.tanh(2 * np.sin(2 * np.pi * np.cumsum(hz(n) * (1 + g * np.exp(-x * 14))) / SR)) * np.clip(x * 200, 0, 1) * np.exp(-x * 2.2)
def hitb(at, v=1.0): put(at, thump(170, 24, .9), 1.9 * v); put(at, sub(33), 1.0 * v); put(at, crash(1.2), .7 * v); put(at, high(clank(), 1500), .4 * v)
def march(a, b, r, v=1.0, st=7.5): walk(a, b, r, lambda n: brass(n, .16, 0, 1.0), .5 * v, (0, 0, 3, 0, 5, 0, 3, 7), st); walk(a, b, r, lambda n: tuba(n - 12, .3), .9 * v, (0, 0), st * 2); bars(a, b, (0,), st * 4, lambda at, q, n: (put(at, thump(100, 34, .35), 1.3 * v), put(at + st * 2, snare(.18), 1.0 * v), put(at + st * 3, thump(120, 40, .2), .7 * v)))
march(0, s[1], (45, 45), .8); [put(i, high(rng.normal(size=int(.05 * SR)), 3500) * np.exp(-t(.05) * 40), .5) for i in range(6, int(s[1]), 14)]
march(s[1], s[2], (48,), .9); p = w(1, "punch") - 4; hitb(p, .9); [put(p + 6 + i * 4, thump(200, 90, .1), .5) for i in range(5)]
walk(s[2], s[3], (57, 53), lambda n: xylo(n + 12, .4), .4, (0, 3, 7, 10), 7.5); c = w(2, "cut") - 4; put(c, swish(.5), 1.8); put(c, high(clank(), 3000), .9); x = t(1.4); put(c + 2, low(rng.normal(size=len(x)), 1300) * np.clip(x * 6, 0, 1) * np.exp(-x * 1.8), 1.3)
[put(s[3] + i * 15, thump(56, 36, .35), 1.3) for i in range(6)]; put(s[3], reedy(33, 2.6), .35); [put(s[3] + 60 + i * 5, snare(), .15 + i * .1) for i in range(6)]
for i, r in ((4, (45, 48)), (5, (46, 50))): march(s[i], s[i + 1], r, 1.0, 6); hitb(w(i, "hit") - 6, 1.2)
x = t(1.6); put(w(4, "clouds") - 6, low(rng.normal(size=len(x)), 2500) * np.sin(np.pi * x / 1.6) ** 2, .9); m = w(5, "moves") - 5; put(m, whistle(72, .9, 90), .3); put(w(5, "hit"), boing(.5), .7)
[put(s[6] + i * 10, thump(52, 38, .3), 1.0) for i in range(3)]
p = w(7, "splits") - 5; hitb(p, 1.6); x = t(2.0); put(p, low(rng.normal(size=len(x)), 420) * np.exp(-x * 1.5), 2.8); [put(p + 3 + i * 3, high(low(rng.normal(size=int(.06 * SR)), 5000), 900) * np.exp(-t(.06) * 45), 1.0 - i * .07) for i in range(12)]
put(w(8, "one") - 5, snap(), .7); put(w(8, "other") - 5, snap(), .7); walk(s[8], s[9], (45, 43), lambda n: pluck(n, .6), .7, (0, 7, 12, 7), 12)
def lift(a, b, v=1.0): walk(a, b, (60, 57, 62, 55), lambda n: xylo(n + 12, .5), .42 * v, (0, 4, 7, 11, 9, 7, 4, 2), 7.5); walk(a, b, (60, 57, 62, 55), lambda n: tuba(n - 24, .4), .7 * v, (0, 7), 15); bars(a, b, (0,), 15, lambda at, q, n: put(at + 7.5, tick(), .5 * v))
lift(s[9], s[10]); h = w(10, "hungry"); [put(h + i * 9, low(boing(.4), 400), 1.8) for i in range(2)]; put(s[10], tuba(41, .5), .8)
f, b = w(11, "fridge") - 5, w(11, "half") - 6; lift(s[11], f, .5); put(f, brass(57, .9, -1, .5), .7); put(f, xylo(93, .8), .6); lift(b, b + 26, 1.0); put(b, boing(.3), .7); q = b + 28; hitb(min(q, s[-1] - 14), .8); march(q + 4, s[-1], (45,), .7, 5); z.end(.5)
