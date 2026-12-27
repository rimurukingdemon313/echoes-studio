"""Score for HALF: a small waltz of hope, three wrong notes, one right chord. Run: python sound/half.py"""
from loop import *
N = 420; put = ring(N)
for i in range(29):
    a = i * 12; c = ((57, 60, 64), (53, 57, 60), (48, 52, 55), (55, 59, 62))[i // 6 % 4]; m = i % 3; v = .55 if 248 < a < 300 else 1
    put(a, pluck(c[0] - 12 if m == 0 else c[m] , .5, .6), .9 * v, (-.2, .2)[i % 2])
    if m == 0: put(a, xylo(c[(0, 2, 1, 2)[i // 3 % 4]] + 24, .5), .5 * v)
for n, T in enumerate((18, 98, 178)):
    [put(T + j * 5, pluck((72, 76, 79)[n] + j % 2 * 2, .12, .3), .4) for j in range(5)]; put(T + 24, thump(260, 90, .12), 1.0); put(T + 32, square(46, .16), .55); put(T + 38, square(42, .3), .6); put(T + 54, boing(.3), .7); put(T + 56, whistle(84, .5, 64), .3)
play(250, [(69, .28), (68, .28), (67, .28), (65, .5)], lambda q, d: brass(q - 12, d + .1), .45)
[put(268 + j * 6, pluck(76 + j % 2 * 3, .12, .3), .45) for j in range(6)]; put(306, square(58, .1), .4); put(312, square(65, .16), .4); put(326, swish(.4), .9); put(346, whistle(64, .33, 84), .4)
put(356, thump(150, 40, .5), 1.6); put(356, crash(1.0), .55)
for q in (48, 60, 64, 67, 72): put(356, brass(q, 1.9), .34); put(356, pluck(q + 12, 1.6, .5), .5)
play(362, [(84, .12), (88, .12), (91, .12), (96, .5)], lambda q, d: xylo(q, d + .4), .8); [put(362 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(4)]; save("half", .01)
