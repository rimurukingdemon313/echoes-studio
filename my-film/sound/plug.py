"""Score for PLUG: an electric little tango that stops one centimetre short. Run: python sound/plug.py"""
from loop import *
N = 430; put = ring(N); K = ((57, 60, 64), (57, 60, 64), (50, 53, 57), (52, 56, 59))
for i in range(28):
    a = i * 7.6; c = K[i // 7 % 4]
    if 188 < a: break
    if i % 4 in (0, 3): put(a, tuba(c[0] - 12, .18), .9); put(a, thump(120, 46, .16), .8)
    put(a, square(c[(0, 2, 1, 2)[i % 4]] + 12, .09), .16, (-.4, .4)[i % 2]); put(a + 3.8, tick(), .35); put(a, pluck(c[(2, 1, 0, 1)[i % 4]], .2, .5), .5)
put(12, boing(.4), 1.0); put(12, thump(230, 80, .16), 1.3); [put(26 + j * 5, square(70 + j, .05), .14) for j in range(6)]; put(28, xylo(91, .3), .45)
put(78, whistle(62, .5, 88), .4); put(92, boing(.7), 1.2); put(92, crash(.35), .6); put(94, whistle(84, .5, 56), .35); put(112, thump(150, 50, .25), 1.5); put(116, square(42, .3), .45)
[put(124 + j * 6, low(rng.normal(size=int(.12 * SR)), 1400) * np.exp(-t(.12) * 14), 1.1) for j in range(11)]; put(126, whistle(60, 2.0, 76), .22); put(170, xylo(96, .3), .45)
put(192, boing(.9), 1.4); put(192, whistle(90, .5, 48), .6); put(203, clank(), .5); put(206, crash(.6), .6); put(206, thump(140, 36, .4), 1.6)
play(216, [(64, .3), (60, .3), (57, .6)], lambda q, d: brass(q - 12, d + .1), .42); [put(242 + j * 6, pluck(64 + j % 2 * 3, .1, .3), .4) for j in range(4)]
for j, q in enumerate((72, 71, 69, 64)): put(268 + j * 7, xylo(q, .5), .5)
[put(296 + j * 4, clank(), .14 + j * .05) for j in range(5)]; put(314, snap(), 2.2); put(314, crash(.3), .6); [put(318 + j * 14, thump(210, 80, .14), 1.2) for j in range(2)]; put(320, whistle(64, .8, 88), .35)
put(346, snap(), 2.0); [put(346 + j * 2, square(76 + j * 4, .05), .22) for j in range(5)]; put(346, thump(150, 40, .5), 1.6); put(346, crash(1.0), .5)
for q in (45, 57, 61, 64, 69): put(346, brass(q, 2.2), .34); put(346, pluck(q + 12, 1.6, .5), .5)
play(352, [(81, .12), (85, .12), (88, .12), (93, .5)], lambda q, d: xylo(q, d + .4), .8); [put(350 + j * 2, xylo((81, 85, 88, 93, 97)[j % 5], .3), .3, (j - 4) / 5) for j in range(9)]; [put(352 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(5)]; put(N - 11, swish(.3), .6); save("plug", .01)
