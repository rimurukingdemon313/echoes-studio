"""Score for TOAST: horror, then disco, then a spa. Run: python sound/toast.py"""
from mini import *

z = Story("toast"); s, w = z.s, z.w
d = w(0, "dark") - 6; [put(i * 12, thump(70, 38, .4), 1.0) for i in range(int(d // 12))]; put(0, reedy(45, 2.2), .25); put(0, reedy(46, 2.2), .2); put(d - 8, swish(.35), .8); put(d, clank(), 1.0); drop(d, 1.2)
walk(d + 8, w(1, "different") - 6, (57, 58), lambda n: xylo(n + 12, .4), .4, (0, 1, 6, 1), 7.5); q = w(1, "different") - 5; put(q, boing(.5), .7); ding(q, .5); put(q + 2, brass(44, .9, 0, .9), .7); put(q + 2, brass(50, .9, 0, .9), .6)
[put(s[2] + i * 5, xylo(81 + i % 2, .1), .35) for i in range(int((s[3] - s[2]) // 5))]; put(s[2], tuba(33, .8), .6)
def run_(a, b, r, v=1.0, step=5): walk(a, b, r, lambda n: tuba(n - 12, .13), .8 * v, (0, 0, 12, 0), step); bars(a, b, r, step * 2, lambda at, x, n: put(at, thump(150, 45, .18), .9 * v)); bars(a + step, b, r, step * 2, lambda at, x, n: put(at, snare(), .5 * v))
run_(s[3], s[4], (57, 58, 59, 60), 1.0, 4.5); put(s[3], low(rng.normal(size=int((s[4] - s[3]) / 30 * SR)), 900), .35); put(s[3], whistle(66, (s[4] - s[3]) / 30, 86), .18)
put(s[4], boing(.7), .9); put(s[4], clank(), .7); put(s[4], whistle(72, .9, 94), .3); drop(s[4], 1.0)
k_ = w(6, "knife") - 5; run_(s[5], k_ - 6, (65, 65, 70, 72), 1.0, 5); play(s[5], [(77, .25), (81, .25), (84, .25), (89, .8)], brass, .55); cheer(s[5], 1.2, .3)
put(k_, high(clank(), 900), 1.0); drop(k_, 1.5); [put(k_ + i * 8, brass(64, .18, 4, 1.0), .5) for i in range(3)]
for i, at in enumerate(np.arange(s[7], s[-1], 10)): put(at, pluck((65, 69, 72, 76, 77, 76, 72, 69)[i % 8], 1.4, .15), .6, (-1) ** i * .3)
for n in (53, 60, 65, 69): put(s[7], reedy(n, (s[-1] - s[7]) / 30), .07)
z.end(.8)
