"""Score for BUTTON: an alarm, a silence, and somebody big waking up. Run: python sound/button.py"""
from mini import *
def chip(n, d=.12): x = t(d); return np.sign(np.sin(2 * np.pi * hz(n) * x)) * np.exp(-x * 9) * .3
def beat(a, b, st=15, v=1.0): bars(a, b, (0,), st, lambda at, r, n: (put(at, thump(140, 44, .18), 1.1 * v), put(at + st / 2, tick(), .5 * v), put(at, snare(.09), .55 * v) if n % 2 else None))
def groove(a, b, roots, how, v=.6, st=7.5): bars(a, b, roots, st, lambda at, r, n: put(at, how(r + (0, 12, 7, 12, 3, 12, 7, 10)[n % 8]), v))
def boom(at, v=1.0): put(at, thump(150, 26, .8), 1.8 * v); put(at, crash(1.0), .5 * v)
def coin(at, v=.4): put(at, chip(83, .07), v); put(at + 2, chip(88, .3), v)
def dead(at): [put(at + i * 3, chip(n, .1), .7) for i, n in enumerate((76, 71, 67, 60))]

z = Story("button"); s, w = z.s, z.w
n = w(0, "not") - 4; bars(0, s[1], (64, 58), 15, lambda at, r, i: put(at, brass((64, 58)[i % 2], .45), .8)); boom(n, .9); beat(0, s[1], 15)
p = w(1, "presses") - 3; [put(at, pluck((52, 55, 58, 57)[i % 4], .15, .6), 1.0) for i, at in enumerate(np.arange(s[1], p - 6, 9))]; put(p, thump(300, 150, .06), 2.0); put(p, clank(), .7)
[put(s[2] + 6 + i * 12, high(tick(), 3000), .8) for i in range(3)]; put(s[2] + 4, whistle(74, .8, 72), .16)
[put(at, thump(300, 150, .05), 1.5) or put(at, tick(), .7) for at in np.arange(s[3], s[4] - 2, 5)]; [put(at, chip(60 + i, .08), .7) for i, at in enumerate(np.arange(s[3], s[4] - 4, 3))]; boom(s[4] - 4, .7); beat(s[3], s[4], 7.5)
put(s[4] + 4, brass(50, .5, -3, 2), .6)
[put(s[5] + 4 + i * 11, xylo(n, 1.0), .5) for i, n in enumerate((81, 76, 84, 81, 88, 84, 81, 76, 79, 83, 86, 83))]; put(s[5], low(rng.normal(size=int((s[6] - s[5]) / 30 * SR)), 400), .5)
[put(at, xylo(88 if i % 2 else 84, .3), 1.0) or put(at, clank(), .2) for i, at in enumerate(np.arange(s[6], s[7] - 2, 6))]; beat(s[6], s[7], 7.5, .8)
q = w(7, "shoes") - 6; put(s[7], brass(28, 1.2, -1, 1), 1.6); boom(q, 1.8); put(q + 2, brass(33, .8, -2, 1), 1.4)
d, e = w(8, "ding"), w(8, "dong"); put(d, xylo(76, 1.6), 1.3); put(e, xylo(72, 2.0), 1.3); put(e, brass(24, 1.6, -1, 2), 1.7); [put(s[8] + i * 14, thump(60, 34, .3), 1.4) for i in range(3)]; z.end(.5)
