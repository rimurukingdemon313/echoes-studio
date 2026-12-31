"""Score for FAR: a jump, a ladder, a rocket, and a winch. Run: python sound/far.py"""
from loop import *
N = 420; put = ring(N); K = ((53, 57, 60, 64), (50, 53, 57, 62), (55, 59, 62, 65), (48, 52, 55, 60))
for i in range(28):
    a = i * 9.5; c = K[i // 6 % 4]
    if 158 < a < 218 or a > 262: continue
    put(a, pluck(c[(0, 2, 3)[i % 3]] + (0 if i % 3 else -12), .5, .6), .85); put(a, xylo(c[(3, 1, 2)[i % 3]] + 24, .5), .32, (-.4, .4)[i % 2])
put(2, whistle(58, .5, 86), .45); put(17, whistle(86, .5, 58), .35); put(32, thump(170, 44, .35), 1.8); put(32, crash(.3), .5); put(38, square(43, .3), .45)
for j in range(4): put(64 + j * 6, clank(), .3 + j * .05); put(64 + j * 6, thump(260, 120, .1), .9)
[put(91 + j * 3.3, pluck(60 + j * 2, .15, .3), .7) for j in range(6)]; [put(109 + j * 3, square(70 + (j % 2) * 3, .06), .2) for j in range(5)]
put(122, whistle(84, .5, 48), .5); put(137, thump(180, 40, .4), 2.0); put(137, crash(.5), .7); [put(139 + j * 3, clank(), .3 - j * .05) for j in range(4)]
put(142, high(low(rng.normal(size=int(.6 * SR)), 7000), 2500) * np.linspace(.3, 1, int(.6 * SR)), .3); [put(144 + j * 3, tick(), .5) for j in range(5)]
put(160, low(rng.normal(size=int(.95 * SR)), 1500) * np.exp(-t(.95) * 1.6), 1.8); put(160, whistle(50, .8, 98), .55)
put(185, thump(100, 34, .5), 1.7); put(185, crash(.7), .6); [put(188 + j * 2, high(rng.normal(size=int(.03 * SR)), 2000) * np.exp(-t(.03) * 90), .5, (-.5, .5)[j % 2]) for j in range(10)]; play(188, [(84, .1), (88, .1), (91, .24)], lambda q, d: xylo(q, d + .3), .5)
put(200, whistle(96, .44, 46), .55); put(213, thump(150, 32, .5), 2.0); put(213, crash(.5), .7); put(220, square(40, .35), .5)
play(230, [(69, .3), (67, .3), (64, .3), (60, .5)], lambda q, d: brass(q - 12, d + .1), .42); put(263, square(58, .1), .4); put(269, square(65, .16), .4)
for j in range(4): a = 284 + j * 12; [put(a + m * 1.6, clank(), .22) for m in range(4)]; put(a, tuba((36, 38, 40, 41)[j], .3), 1.0); put(a, whistle(84 - j * 3, .3, 79 - j * 3), .3); put(a + 6, pluck((60, 64, 67, 72)[j], .3, .6), .8)
put(332, thump(120, 36, .5), 2.0); put(332, crash(.4), .5); put(336, boing(.5), .9); put(338, whistle(66, .5, 86), .35)
put(354, thump(150, 40, .5), 1.6); put(354, crash(1.0), .5)
for q in (41, 53, 57, 60, 65): put(354, brass(q, 2.1), .34); put(354, pluck(q + 12, 1.6, .5), .5)
play(360, [(77, .12), (81, .12), (84, .12), (89, .5)], lambda q, d: xylo(q, d + .4), .8); [put(360 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(4)]; put(N - 11, swish(.3), .6); save("far", .01)
