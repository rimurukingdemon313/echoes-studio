"""Score for TINY: big tune, small tune, and a balloon. Run: python sound/tiny.py"""
from loop import *
N = 426; put = ring(N)
def wee(a, b, up=12):  # his music is so high because he is so small
    i = 0
    while a < b: put(a, pluck((60, 64, 67, 72, 69, 67)[i % 6] + up, .25, .7), .7, (-.3, .3)[i % 2]); put(a, pluck((48, 55)[i % 2], .3, .4), .8 if i % 2 == 0 else 0); put(a + 3.5, tick(), .3); a += 7; i += 1
put(0, whistle(98, .3, 70), .5); put(0, pluck(60, .3), .8); put(4, pluck(64, .3), .8); put(9, crash(.8), .8); put(9, thump(170, 40, .4), 1.8); [put(10 + j * 1.8, xylo(96 - j * 3, .3), .5, (j - 4) / 5) for j in range(9)]; put(11, whistle(74, .5, 104), .3)
put(31, clank(), .5); wee(26, 60, 24); play(34, [(58, .14), (57, .3)], lambda q, d: brass(q, d + .1), .4)
for j in range(4): put(64 + j * 7, thump(200 - j * 10, 70, .16), 1.4); put(64 + j * 7, xylo(72 + (0, 4, 7, 12)[j], .3), .5)
wee(92, 104); put(106, square(44, .35), .5); put(113, whistle(84, .3, 60), .3)
for j in range(3): put(134 + j * 9, high(low(rng.normal(size=int(.22 * SR)), 4000), 700) * np.sin(np.pi * t(.22) / .22), 1.1); put(134 + j * 9, whistle(50 + j * 7, .24, 57 + j * 7), .5); put(134 + j * 9, tuba(36 + j * 4, .2), 1.0)
put(154, brass(67, .2), .4); put(157, clank(), .2)
x = t(1.15); put(160, np.sin(2 * np.pi * np.cumsum(520 - 330 * x / 1.15 + 60 * np.sin(2 * np.pi * 23 * x)) / SR) * (1 - x / 1.2) * .5, .9); put(160, high(low(rng.normal(size=len(x)), 5200), 1200) * (1 - x / 1.2), .4); put(194, thump(320, 160, .1), 1.3); put(196, xylo(84, .3), .4)
play(206, [(69, .4), (65, .4), (62, .6)], lambda q, d: brass(q - 12, d + .1), .42); put(212, whistle(88, .6, 66), .35); put(230, bubble(300, 900, .2), 1.5); put(230, low(rng.normal(size=int(.4 * SR)), 2600) * np.exp(-t(.4) * 9), 1.3); put(233, bubble(500, 1200, .12), .9)
[put(238 + j * 4, xylo((79, 83, 86, 91)[j], .5), .55) for j in range(4)]; [put(252 + j * 5, thump(110, 50, .15), .9 + j * .12) for j in range(5)]; put(266, whistle(60, .4, 90), .35)
put(279, crash(.9), .8); put(279, thump(170, 40, .4), 1.8); [put(280 + j * 1.8, xylo(96 - j * 3, .3), .5, (4 - j) / 5) for j in range(9)]; put(298, clank(), .3); wee(302, 334, 24)
put(336, thump(150, 40, .5), 1.6); put(336, crash(1.0), .5)
for q in (48, 60, 64, 67, 72): put(336, brass(q, 2.1), .32); put(336, pluck(q + 12, 1.6, .5), .5)
play(342, [(84, .12), (88, .12), (91, .12), (96, .5)], lambda q, d: xylo(q, d + .4), .8); [put(342 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(5)]; put(N - 11, swish(.3), .6); save("tiny", .01)
