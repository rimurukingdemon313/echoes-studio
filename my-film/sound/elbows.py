"""Score for ELBOWS: a jingle for the update, a meter that never stops. Run: python sound/elbows.py"""
from mini import *
def chip(n, d=.12): x = t(d); return np.sign(np.sin(2 * np.pi * hz(n) * x)) * np.exp(-x * 9) * .3
def beat(a, b, st=15, v=1.0): bars(a, b, (0,), st, lambda at, r, n: (put(at, thump(140, 44, .18), 1.1 * v), put(at + st / 2, tick(), .5 * v), put(at, snare(.09), .55 * v) if n % 2 else None))
def groove(a, b, roots, how, v=.6, st=7.5): bars(a, b, roots, st, lambda at, r, n: put(at, how(r + (0, 12, 7, 12, 3, 12, 7, 10)[n % 8]), v))
def boom(at, v=1.0): put(at, thump(150, 26, .8), 1.8 * v); put(at, crash(1.0), .5 * v)
def coin(at, v=.4): put(at, chip(83, .07), v); put(at + 2, chip(88, .3), v)
def dead(at): [put(at + i * 3, chip(n, .1), .7) for i, n in enumerate((76, 71, 67, 60))]

z = Story("elbows"); s, w = z.s, z.w
u = w(0, "update") - 5; groove(0, s[1], (60, 65), lambda n: pluck(n, .2, .7), .8); beat(0, s[1]); run(u, (72, 76, 79, 84), lambda n: chip(n, .2), .8); cheer(u, 1.2, .7)
e = w(1, "elbows") - 6; [put(s[1] + i * 4, snare(.06), .2 + i * .06) for i in range(int((e - s[1]) // 4))]; boom(e, 1.0); play(e, [(72, .15), (76, .15), (79, .15), (84, .8)], brass, .9)
h = w(2, "hug") - 7; groove(s[2], h, (60, 65), lambda n: pluck(n, .2, .7), .8); beat(s[2], h); [put(s[2] + 6 + i * 4, high(swish(.08), 1500), 1.0) for i in range(int((h - s[2] - 8) // 4))]; [put(h + i * 9, xylo(n, .9), .6) for i, n in enumerate((84, 88, 91, 96))]
walk(s[3], s[4], (60, 65), lambda n: tuba(n - 12, .3), .9); chop(s[3], s[4], (60, 65), lambda n: pluck(n, .2, .6), .4); [put(s[3] + 14 + i * 26, bubble(600, 220, .25), 1.1) for i in range(2)]
[put(at, pluck((45, 48, 51, 50)[n % 4], .5, .4), .9) for n, at in enumerate(np.arange(s[4], s[5], 12))]; put(w(4, "small") - 4, brass(39, .9, -1, .5), .9)
o, p = w(5, "one") - 5, w(5, "per") - 4; boom(o, .8); beat(s[5], s[7], 10); groove(s[5], s[7], (45, 46), lambda n: tuba(n - 12, .12), .8, 5); [coin(p + i * 7, .5 + min(.3, i * .02)) for i in range(int((s[7] - p) // 7))]; [put(at, high(swish(.06), 1500), .9) for at in np.arange(s[6], s[7], 4)]
n = w(7, "nine") - 5; [put(s[7] + i * 8, tick(), 1.0) for i in range(int((n - s[7]) // 8))]; put(n - 2, whistle(90, .3, 60), .4); boom(n + 6, 1.4); sad(n + 16, .7)
k_ = w(8, "knees") - 6; walk(s[8], s[-1], (60, 65), lambda n: tuba(n - 12, .3), .9); chop(s[8], s[-1], (60, 65), lambda n: pluck(n, .2, .6), .4); coin(k_, .8); [put(at, boing(.2), .5) for at in np.arange(k_ + 8, s[-1] - 6, 12)]; z.end(.3)
