"""Score for FLOCK: a sleepy field, a sneaking bassoon, zips, a silence, one small lie. No words. Run: python sound/flock.py"""
from mini import *
N = 699; song(N); A = [0, 96, 180, 264, 336, 384, 474, 534, 618, 699]
def baa(p, d=.45): x = t(d); return np.sign(np.sin(2 * np.pi * p * x + .5 * np.sin(2 * np.pi * 9 * x))) * (.6 + .4 * np.sin(2 * np.pi * 9 * x)) * np.clip(x * 30, 0, 1) * np.clip((d - x) * 9, 0, 1) * .22
def zipp(d=.32, up=1): x = t(d); q = x / d; fr = 300 + 1500 * (q if up else 1 - q); return high(np.sign(np.sin(2 * np.pi * np.cumsum(fr) / SR)) * rng.uniform(.5, 1, len(x)), 700) * .5
def awoo(a, d=1.3): return whistle(a, d * .4, a + 7) * .9, whistle(a + 7, d * .6, a + 4) * .9
def farm(a, b, v=1.0): bars(a, b, (60, 65, 67, 60), 32, lambda at, q, n: ([put(at + i * 16, tuba(q - 24 + i * 7, .4), .8 * v) for i in range(2)], [put(at + 8 + i * 16, xylo(q + 12 + i * 4, .3), .4 * v) for i in range(2)], [put(at + i * 8, tick(), .16 * v) for i in range(4)]))
farm(0, 96); play(4, [(72, .27), (76, .27), (79, .53), (76, .27), (74, .27), (72, .53)], reedy, .4); [put(i, low(baa(p), 2400), .8) for i, p in ((10, 330), (34, 260), (66, 390))]; put(52, boing(.3), .5)
put(96, thump(110, 34, .5), 1.4); put(96, swish(.3), .5); walk(98, 158, (45, 45, 46, 44), lambda n: tuba(n - 12, .3), 1.0, (0, 0, 7, 6), 8); put(104, low(baa(90, .7), 500), 1.4); put(134, zipp(.4), .8); put(158, boing(.35), .9); put(162, low(baa(180, .5), 1600), 1.0)
walk(182, 244, (57, 58, 57, 56), lambda n: reedy(n - 12, .16), .5, (0, 3, 7, 3), 7); [put(i, xylo(84 - (i % 2) * 5, .08), .4) for i in range(182, 242, 7)]; put(244, snap(), .8); put(250, low(baa(210, .4), 1800), .7)
[put(i, thump(60, 40, .25), .9) for i in range(268, 334, 22)]; put(278, boing(.2), .4); put(296, boing(.2), .4); put(308, xylo(90, .5), .5); [put(312 + i * 4, tick(), .1 + i * .06) for i in range(6)]
[put(336 + i * 3, snare(), .1 + i * .1) for i in range(4)]; put(348, zipp(.35), 1.3); put(349, thump(120, 30, .7), 1.7); play(350, [(57, .1), (64, .1), (69, .7)], brass, .9)
for i, a in enumerate((392, 408, 422, 434, 448)): put(a, zipp(.25), 1.1); put(a + 1, thump(130, 36, .4), 1.2); put(a + 2, brass(60 + (0, 3, 7, 10, 12)[i], .3), .7)
[put(i, tick(), .35) for i in range(384, 448, 4)]; put(449, crash(.8), .5); drop(462, .8); put(476, boing(.3), .4)
[put(480 + i * 11, thump(62, 38, .22), .6 + i * .13) for i in range(5)]; put(500, low(baa(520, .3), 3000), .45)
[put(536 + i * 8, tick(), .3) for i in range(4)]; put(566, swish(.3), .9); put(571, thump(130, 40, .4), 1.3); put(571, boing(.3), .6)
a, b = awoo(76, .9); put(592, a, .8); put(592 + .36 * 30, b, .8)
farm(618, 693, 1.1); [put(618 + i * 16, snap(), .5) for i in range(5)]
for i, m in enumerate((64, 59, 67, 62)): a, b = awoo(m, 1.5); put(620 + i * 5, a, .3); put(620 + i * 5 + 18, b, .3)
play(622, [(72, .27), (76, .27), (79, .53), (84, .5)], brass, .5); put(648, xylo(91, .6), .7); put(650, xylo(96, .7), .6); save("flock", .05)
