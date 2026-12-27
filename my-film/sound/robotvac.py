"""Score for ROBOTVAC: a duel, a funeral, a taxi. Run: python sound/robotvac.py"""
from mini import *

z = Story("robotvac"); s, w = z.s, z.w
def hum(a, b, n=57, v=.12): x = t((b - a) / 30); put(a, (square(n - 12, (b - a) / 30) * .4 + np.sin(2 * np.pi * hz(n) * x) * .6) * np.clip(x * 6, 0, 1), v)
def funk(a, b, r, v=1.0, step=7.5): walk(a, b, r, lambda n: pluck(n - 12, .25, .7), .9 * v, (0, 0, 7, 10, 12, 10, 7, 3), step); bars(a, b, r, step * 2, lambda at, q, n: put(at, thump(140, 46, .2), .9 * v)); bars(a + step, b, r, step * 2, lambda at, q, n: put(at, snare(), .5 * v)); bars(a, b, r, step, lambda at, q, n: put(at, tick(), .3 * v))
h = w(0, "hates") - 5; ding(4, .5); hum(8, h, 69); funk(8, h - 4, (57, 57, 62, 57)); put(h, brass(38, .8, -3, 1.0), .9); drop(h, 1.4)
for i, at in enumerate(np.arange(s[1], s[2], 11)): put(at, (low(rng.normal(size=int(.25 * SR)), 900) * np.exp(-t(.25) * 12) * 1.4) if i % 2 == 0 else swish(.3), .9); put(at, bubble(300, 160, .14) if i % 2 == 0 else xylo(88, .3), .6)
funk(s[1], s[2], (62, 62, 65, 67), 1.1, 5.5)
e = w(2, "empty") - 4; [put(s[2] + i * 14, reedy(n, .5), .3) for i, n in enumerate((64, 62, 60, 59, 57)) if s[2] + i * 14 < e]; put(e, square(69, .9) * np.linspace(1, 0, len(square(69, .9))), .2); put(e, whistle(74, 1.0, 50), .2)
walk(s[3], s[4], (57, 58), lambda n: pluck(n, .3, .3), .55, (0, 1, 0, 3), 10); put(w(3, "left") - 2, tick(), .8); put(w(3, "right") - 2, tick(), .8)
for i, at in enumerate(np.arange(s[4], s[5], 7.5)): put(at, xylo((65, 69, 72, 77, 76, 72, 69, 72)[i % 8] + 12, .5), .45); put(at, tuba((41, 48)[i % 2], .2), .5)
ding(w(4, "home"), .6); funk(s[5], s[6], (65, 65, 70, 72), 1.2, 6); play(s[5], [(77, .2), (77, .2), (81, .2), (84, .7)], brass, .6); cheer(s[5], 1.5, .4); hum(s[5], s[6], 77, .08); [put(w(5, "taxi") + i * 7, square(76, .13), .35) for i in (0, 1)]
[put(s[6] + i * 22, thump(60, 34, .5), .9) for i in range(4)]; put(s[6], brass(45, 1.3, 0, .4), .4); sad(s[-1] - 40, .5); z.end(.4)
