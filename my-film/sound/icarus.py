"""Score for ICARUS: up, up, up, down. Run: python sound/icarus.py"""
from mini import *

z = Story("icarus"); s, w = z.s, z.w
def fly(a, b, r, v=1.0, step=6.5):
    walk(a, b, r, lambda n: tuba(n - 12, .2), .8 * v, (0, 0, 7, 7), step * 2); walk(a, b, r, lambda n: pluck(n + 12, .3, .7), .55 * v, (0, 4, 7, 12, 16, 12, 7, 4), step)
    bars(a, b, r, step * 4, lambda at, q, n: put(at, thump(140, 46, .22), .95 * v)); bars(a + step * 2, b, r, step * 4, lambda at, q, n: put(at, snare(), .55 * v)); bars(a, b, r, step, lambda at, q, n: put(at, tick(), .3 * v))
play(0, [(60, .1), (64, .1), (67, .1), (72, .6)], brass, .7); fly(6, s[1], (60, 65)); [put(s[0] + i * 7, swish(.15), .4) for i in range(12)]
put(s[1], brass(41, 1.2, 0, .7), .6); [put(s[1] + i * 15, thump(80, 40, .3), 1.1) for i in range(int((s[2] - s[1]) // 15))]; put(w(1, "sun") - 5, square(52, .7), .35); put(w(1, "sun") - 5, square(55, .7), .3); drop(w(1, "sun") - 5, .8)
walk(s[2], s[3], (57, 60), lambda n: xylo(n + 12, .25), .5, (0, 3, 0, 5), 9); ding(w(2, "flew") - 3, .5)
fly(s[3], s[4], (65, 67, 69, 72), 1.15, 5); put(s[3], whistle(60, (s[4] - s[3]) / 30, 91), .22); [put(w(3, "hi") + i * 9, bubble(1400, 2200, .07), .6, (-1) ** i * .6) for i in range(5)]
for i, at in enumerate(np.arange(s[4], s[5], 12)): put(at, bubble(900 - i * 60, 500 - i * 30, .12), .7, (-1) ** i * .4); put(at, reedy(64 - i % 4, .4), .22)
d = w(5, "daaaad") - 5; put(d, whistle(92, (s[6] - d) / 30, 48), .45); drop(d, .9); [put(d + i * 5, swish(.15), .5, (-1) ** i * .7) for i in range(int((s[6] - d) // 5))]
put(s[6], low(rng.normal(size=int(1.6 * SR)), 1800) * np.exp(-t(1.6) * 3), 1.8); drop(s[6], 1.7); put(s[6], crash(1.2), .7)
fly(s[7], s[-1], (60, 65, 67, 60), 1.0, 7); ding(w(7, "life") - 5, .7); z.end(.7)
