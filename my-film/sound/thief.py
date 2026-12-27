"""Score for THIEF: spy jazz with one very loud mistake. Run: python sound/thief.py"""
from mini import *

z = Story("thief"); s, w = z.s, z.w
BASS = (0, 0, 3, 5, 6, 6, 5, 3)
def spy(a, b, r, v=1.0, step=7.5):
    walk(a, b, r, lambda n: pluck(n - 12, .35, .5), .9 * v, BASS, step); bars(a, b, r, step, lambda at, q, n: put(at, tick(), .4 * v, .3)); bars(a + step * 2, b, r, step * 4, lambda at, q, n: put(at, snap(), .8 * v))
    bars(a, b, r, step * 8, lambda at, q, n: (put(at + step * 3, brass(q + 12, .12, 0, .8), .35 * v), put(at + step * 5, brass(q + 15, .3, 1, .8), .35 * v)))
put(0, brass(52, .5, 0, .8), .6); spy(5, s[2], (52, 52, 57, 55)); d = w(0, "biggest") - 6; play(d, [(76, .12), (80, .12), (83, .12), (88, .9)], xylo, .7); drop(d, .9)
[put(s[1] + i * 17, swish(.3), .8, (-1) ** i * .4) for i in range(5)]
walk(s[2], s[3], (52, 53), lambda n: pluck(n, .4, .3), .55, (0, 1, 0, 1), 10); n_ = s[3] - s[2]; put(s[2], thump(70, 40, .4), .9); [put(s[2] + i, thump(65, 38, .3), .8) for i in range(15, int(n_), 15)]
for i in range(int((s[4] - s[3]) // 5)): put(s[3] + i * 5, square(60 + i * 2, .1), .1 + i * .02)
put(s[3], whistle(60, (s[4] - s[3]) / 30, 92), .22)
put(s[4], high(low(rng.normal(size=int(1.2 * SR)), 3800), 200) * np.exp(-t(1.2) * 3.5), 1.5); drop(s[4], 1.8); put(s[4], brass(38, 1.2, -6, 1.0), .9); put(s[4] + 6, crash(1.5), .7)
for i, at in enumerate(np.arange(s[5], s[6], 6)): put(at, square((88, 82)[i % 2], .18), .26, (-1) ** i * .5); put(at, thump(150, 45, .18), .8); put(at + 3, snare(), .4)
walk(s[5], s[6], (52, 53), lambda n: tuba(n - 12, .14), .8, (0, 0, 3, 0), 6); cheer(w(5, "forty"), 1.0, .5)
ding(s[6], .7); [put(s[6], brass(n, .9, 0, .3), .3) for n in (60, 64, 67, 72)]; cheer(s[6] + 4, 1.0, .5); ding(s[7], .5); play(s[7], [(79, .2), (76, .2), (72, .5)], xylo, .5)
a = w(8, "animal") - 5; spy(s[8], a, (52, 52), .8); put(a, boing(.4), .5); put(a + 14, whistle(60, .5, 88), .3); spy(a + 14, s[-1], (57, 57), 1.2, 4); z.end(.25)
