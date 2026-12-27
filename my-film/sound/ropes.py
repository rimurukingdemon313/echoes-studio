"""Score for ROPES: a puzzle on plucked strings, a trace, a drop, a lot of chewing. Run: python sound/ropes.py"""
from loop import *
N, P = 420, 215; put = ring(N); C = ((50, 57, 62, 65), (46, 53, 58, 62), (43, 50, 58, 62), (45, 52, 57, 61))
for i in range(28):
    a = i * 7.5; c = C[i // 8 % 4]; put(a, pluck(c[(0, 2, 1, 3, 2, 3, 1, 2)[i % 8]] + 12, .5, .5), .7, (-.3, .3)[i % 2])
    if i % 4 == 0: put(a, tuba(c[0] - 12, .4), .8); put(a, thump(110, 44, .2), .7)
    if i % 2: put(a, tick(), .5)
[put(170 + i * 5, tick(), .8) for i in range(9)]
for i in range(6): put(P + i * 10, xylo((62, 65, 69, 74, 77, 81)[i], .4), .7); put(P + i * 10, swish(.3), .5)
put(P + 60, clank(), .8); put(P + 62, boing(.25), .6); put(P + 66, whistle(88, .5, 62), .4); put(P + 82, thump(180, 40, .4), 1.6); play(P + 84, [(74, .1), (78, .1), (81, .35)], brass, .8)
for i in range(9): put(P + 90 + i * 7.5, snap(), .9); put(P + 90 + i * 7.5, thump(260, 120, .06), .6); put(P + 90 + i * 7.5, pluck((62, 69, 66, 69)[i % 4] + 12, .3), .5)
[put(366 + i * 5, high(clank(), 1800), .22) for i in range(8)]; put(366, whistle(62, 1.2, 74), .2); save("ropes", .01)
