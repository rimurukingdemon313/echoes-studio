"""Score for MATCH: a cold music box, one flame, and warm brass. Run: python sound/match.py"""
from loop import *
N = 440; put = ring(N); K = ((60, 63, 67, 72), (56, 60, 63, 68), (53, 56, 60, 65), (55, 59, 62, 67))
wind = low(rng.normal(size=int(5.8 * SR)), 700); put(0, wind * (0.6 + 0.4 * np.sin(t(5.8) * 2.2)) * np.minimum(1, t(5.8) * 3) * np.minimum(1, (5.8 - t(5.8)) * 2), .5)
for i in range(23):
    a = i * 7.6; c = K[i // 6 % 4]
    if a > 172: break
    put(a, xylo(c[(0, 2, 3, 1, 3, 2)[i % 6]] + 12, .5), .55, (-.3, .3)[i % 2])
    if i % 3 == 0: put(a, tuba(c[0] - 24, .35), .7)
[put(2 + j * 3, clank(), .1) for j in range(4)]; put(50, swish(.4), .7); put(58, xylo(84, .3), .4); [put(72 + j * 9, high(low(rng.normal(size=int(.3 * SR)), 2600), 500) * np.sin(np.linspace(0, np.pi, int(.3 * SR))), .7) for j in range(3)]; put(108, square(46, .25), .4)
put(140, bubble(500, 900, .12), .8); put(144, xylo(88, .4), .5); [put(156 + j * 5, thump(110, 50, .14), .8 + j * .2) for j in range(4)]
put(172, high(low(rng.normal(size=int(.36 * SR)), 6000), 1800) * np.linspace(.2, 1, int(.36 * SR)), .34); put(185, low(rng.normal(size=int(.9 * SR)), 1700) * np.exp(-t(.9) * 4), 1.0); put(185, crash(.7), .45); put(185, thump(120, 40, .4), 1.1)
fire = low(rng.normal(size=int(8.2 * SR)), 900) * .5; put(190, fire * np.minimum(1, t(8.2) * 2) * np.minimum(1, (8.2 - t(8.2)) * 2), .35)
[put(192 + j * 7.6, pluck((60, 64, 67, 72, 76)[j % 5], .4, .4), .7) for j in range(6)]; put(232, low(rng.normal(size=int(.5 * SR)), 1900) * np.exp(-t(.5) * 6), 1.0); play(234, [(79, .12), (84, .12), (88, .3)], lambda q, d: xylo(q, d + .3), .7)
put(262, high(low(rng.normal(size=int(.5 * SR)), 6500), 2000) * np.exp(-t(.5) * 7), .6); put(264, whistle(72, .7, 50), .3)
play(270, [(67, .36), (65, .36), (63, .36), (60, .8)], lambda q, d: brass(q - 12, d + .1), .42); [put(276 + j * 10, xylo((79, 75, 72, 67, 65)[j], .6), .4) for j in range(5)]
[put(304 + j * 7, bubble(300 + j * 50, 420 + j * 60, .16), .7) for j in range(5)]; put(322, whistle(60, .7, 79), .22)
put(344, thump(150, 40, .5), 1.5); put(344, crash(.9), .4)
for q in (48, 60, 64, 67, 72): put(344, brass(q, 2.3), .34); put(344, pluck(q + 12, 1.8, .6), .55)
play(350, [(84, .12), (88, .12), (91, .12), (96, .5)], lambda q, d: xylo(q, d + .4), .75); [put(350 + j * 14.5, thump(110, 46, .2), 1.0) for j in range(5)]; put(N - 11, swish(.3), .6); save("match", .01)
