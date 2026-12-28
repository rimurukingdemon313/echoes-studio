"""Score for DIG: a pickaxe on the beat, going down and down. Run: python sound/dig.py"""
from mini import *
def chip(n, d=.12): x = t(d); return np.sign(np.sin(2 * np.pi * hz(n) * x)) * np.exp(-x * 9) * .3
def beat(a, b, st=15, v=1.0): bars(a, b, (0,), st, lambda at, r, n: (put(at, thump(140, 44, .18), 1.1 * v), put(at + st / 2, tick(), .5 * v), put(at, snare(.09), .55 * v) if n % 2 else None))
def groove(a, b, roots, how, v=.6, st=7.5): bars(a, b, roots, st, lambda at, r, n: put(at, how(r + (0, 12, 7, 12, 3, 12, 7, 10)[n % 8]), v))
def boom(at, v=1.0): put(at, thump(150, 26, .8), 1.8 * v); put(at, crash(1.0), .5 * v)
def coin(at, v=.4): put(at, chip(83, .07), v); put(at + 2, chip(88, .3), v)
def dead(at): [put(at + i * 3, chip(n, .1), .7) for i, n in enumerate((76, 71, 67, 60))]

z = Story("dig"); s, w = z.s, z.w
def pick(a, b, v=1.0, st=8): [put(at, clank(), .3 * v, (-.2, .2)[n % 2]) or put(at, thump(180, 70, .08), 1.1 * v) for n, at in enumerate(np.arange(a, b - 2, st))]
def down(a, b, r, v=.65): [put(at, pluck(r - (n % 8) + (12 if n % 2 else 0), .16, .8), v) for n, at in enumerate(np.arange(a, b - 1, 7.5))]
pick(4, s[1]); down(0, s[1], 60); beat(0, s[1])
n = w(1, "never") - 4; [put(s[1] + i * 7.5, brass(57 + i, .2), .5) for i in range(int((n - s[1]) // 7.5))]; boom(n, .9); put(n, brass(52, 1.0), .8); put(n, brass(58, 1.0), .6); put(n + 4, whistle(86, .6, 92), .3)
beat(s[2], s[4], 15); pick(s[2], s[4], .8); down(s[2], s[3], 64); down(s[3], s[4], 59); g, d = w(2, "gold"), w(2, "diamonds"); [coin(g + i * 5, .6) for i in range(5)]; run(d, (84, 88, 91, 96, 100), lambda n: xylo(n, .5), .5)
h, b = w(3, "hi"), w(3, "bye"); put(h, low(brass(38, .4, 0, 4), 900), 1.4); put(b, low(brass(43, .4, 0, 4), 900), 1.1); put(b + 6, swish(.5), .8)
o = w(4, "ow") - 3; put(s[4], low(rng.normal(size=int((s[5] - s[4]) / 30 * SR)), 700), .7); [put(o + i * 11, boing(.25), .8) or put(o + i * 11, whistle(88, .15, 94), .4) for i in range(int((s[5] - o) // 11))]
b = w(5, "blue") - 8; pick(s[5], b - 4, 1.0, 10); down(s[5], b, 55); put(b, xylo(96, 1.2), .7); put(b + 2, xylo(100, 1.2), .6); put(b, clank(), .7)
[put(s[6] + 6 + i * 12, xylo(n, .8), .5) for i, n in enumerate((81, 85, 88, 93))]; put(w(6, "clouds"), whistle(76, .4, 84), .3)
x = t((s[8] - s[7]) / 30 + .3); put(s[7], high(low(rng.normal(size=len(x)), 3000), 600) * np.clip(x * 3, 0, 1), .8); put(s[7], whistle(98, 1.4, 66), .4); beat(s[7], s[8], 7.5)
boom(s[8] + 12, 1.3); put(s[8] + 14, boing(.4), .8); y = w(8, "his") - 4; put(y, xylo(76, .3), .6); put(y + 5, xylo(71, .5), .6)
pick(s[9] + 4, s[-1]); down(s[9], s[-1], 60); beat(s[9], s[-1]); z.end(.2)
