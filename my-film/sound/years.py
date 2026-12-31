"""Score for YEARS: one small tune, played at five ages and then by the stars. Run: python sound/years.py"""
from loop import *
N = 488; put = ring(N); T = (67, 72, 76, 74, 72, 69, 67, 64); C = ((48, 52, 55), (53, 57, 60), (45, 48, 52), (43, 47, 50))
# 5: a toy piano, in a hurry
for j, q in enumerate(T): put(j * 7.6, xylo(q + 12, .25), .75, (-.2, .2)[j % 2]); put(j * 7.6 + 3.8, tick(), .35); put(j * 7.6, pluck(C[j // 4][j % 3] + 12, .2, .4), .5)
put(22, thump(240, 80, .2), 1.5); put(22, crash(.35), .6); put(25, square(76, .1), .3); put(36, whistle(72, .3, 80), .3)
# 17: a guitar
for j, q in enumerate(T): put(68 + j * 8.4, pluck(q, .5, .6), .95); put(68 + j * 8.4, pluck(C[j // 2 % 4][0], .4, .4), .8 if j % 2 == 0 else 0); put(68 + j * 8.4 + 4.2, tick(), .3)
put(74, bubble(500, 900, .1), .7); put(108, xylo(88, .4), .5); [put(108 + j * 9, bubble(600 + j * 80, 1000 + j * 90, .1), .5) for j in range(3)]
# 28: the whole band
for j, q in enumerate(T): a = 136 + j * 8.8; put(a, brass(q, .32), .5); put(a, xylo(q + 12, .3), .5); put(a, tuba(C[j // 2 % 4][0] - 12, .25), 1.0); put(a, thump(120, 46, .16), .9); put(a + 4.4, snare(.07), .45)
put(136, crash(.8), .5); [put(138 + j * 11, clank(), .16) for j in range(6)]
# 45: a tuba trips over the children, and then a silence
for j, q in enumerate(T[:3]): put(210 + j * 5, tuba(q - 24, .2), 1.0); put(210 + j * 5, snare(.05), .4)
put(222, square(45, .35), .5); put(222, crash(.5), .6); put(226, thump(100, 34, .4), 1.6); play(232, [(63, .2), (62, .3)], lambda q, d: brass(q - 12, d + .1), .4)
[put(246 + j * 3, thump(260, 120, .07), .8) for j in range(4)]; put(256, boing(.3), .7)
for j, q in enumerate(T[4:]): put(262 + j * 6.4, pluck(q, .4, .6), .9); put(262 + j * 6.4, xylo(q + 12, .3), .4); put(262 + j * 6.4, tuba(C[j % 4][0] - 12, .2), .8)
# 80: half as fast
for j, q in enumerate(T[:6]): put(290 + j * 12.4, pluck(q - 12, .9, .4), 1.0); put(290 + j * 12.4, xylo(q, .8), .4); put(290 + j * 12.4, brass(C[j // 2 % 4][0], .4), .2 if j % 2 == 0 else 0)
# alone: the same tune with one hand
wind = low(rng.normal(size=int(2.9 * SR)), 600); put(366, wind * np.sin(np.pi * t(2.9) / 2.9), .5)
for j, q in enumerate((67, 72, 76)): put(370 + j * 10, xylo(q, 1.0), .55)
for j, q in enumerate((76, 79, 81, 84, 86, 88, 91, 96)): put(400 + j * 5.6, xylo(q, 1.0), .42, (j - 3.5) / 6); put(400 + j * 5.6, pluck(q - 12, .6, .3), .3)
for q in (36, 48, 55, 60, 64, 67, 72): put(450, brass(q, 1.7), .27); put(450, pluck(q + 12, 1.6, .5), .5)
put(450, thump(110, 38, .5), 1.2); put(450, crash(.9), .28)
for j, q in enumerate(T): put(454 + j * 3.6, xylo(q + 12, .7), .7)
put(477, swish(.3), .5)
save("years", .01)
