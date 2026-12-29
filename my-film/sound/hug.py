"""Score for HUG: a guitar in the desert, a bang, a howl, a long whistle, and a flower. Run: python sound/hug.py"""
from loop import *
N = 432; put = ring(N); K = ((52, 59, 64, 68), (57, 64, 69, 72), (50, 57, 62, 66), (55, 62, 67, 71))
for i in range(35):
    a = i * 7.5; c = K[i // 8 % 4]; v = 1.0
    if i % 8 in (0, 3, 6): put(a, pluck(c[0] - 12, .5, .5), 1.0); put(a, thump(110, 48, .16), .6)
    put(a, pluck(c[(0, 2, 1, 3, 2, 1, 3, 2)[i % 8]] + 0, .35, .8), .62, (-.25, .25)[i % 2]); put(a + 3.75, tick(), .28)
for T in (4, 92, 180): [put(T + j * 5, bubble(500 + j * 40, 800 + j * 60, .07), .5) for j in range(5)]; put(T + 34, square(46, .14), .45); put(T + 40, square(41, .28), .5)
put(34, shot(), 2.4); put(34, crash(.5), .8); put(36, whistle(56, .6, 90), .3)
put(122, square(76, .1), .3); put(122, whistle(90, .5, 74), .55); [put(138 + j * 5, pluck(69 - j, .1, .3), .5) for j in range(8)]
put(210, whistle(66, 1.35, 98), .5); put(210, high(low(rng.normal(size=int(1.2 * SR)), 6000), 1800) * np.exp(-t(1.2) * 1.4), .3); [put(212 + j * 5, square(60 + (j * 7) % 12, .06), .16) for j in range(8)]
play(264, [(64, .3), (62, .3), (59, .6)], lambda q, d: brass(q - 12, d + .1), .42)
[put(280 + j * 6, pluck(76 + j % 2 * 2, .1, .3), .45) for j in range(5)]; put(309, square(58, .1), .4); put(315, square(63, .16), .4); put(330, swish(.4), .5)
[put(344 + j * 9, thump(90, 44, .16), 1.0) for j in range(3)]; put(344, whistle(64, .9, 70), .16)
put(372, thump(150, 40, .5), 1.4)
for q in (40, 52, 59, 64, 68): put(372, brass(q, 2.0), .32); put(372, pluck(q + 12, 1.6, .7), .6)
put(378, bubble(400, 1400, .2), 1.0); play(378, [(76, .12), (80, .12), (83, .12), (88, .5)], lambda q, d: xylo(q, d + .4), .8); [put(376 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(4)]; save("hug", .01)
