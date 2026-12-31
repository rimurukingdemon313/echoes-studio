"""Score for SHADE: three quiz rounds that tick, then the light goes out. Run: python sound/shade.py"""
from loop import *
N, RD, TH = 438, 124, 84; put = ring(N)
for n in range(3):
    o = n * RD; r = 57 + n * 2
    for i in range(7):
        a = o + 6 + i * 11; q = r + (0, 3, 7, 10, 7, 3, 5)[i]; put(a, pluck(q - 12, .35, .6), .9); put(a, thump(110, 46, .16), .7); put(a + 5.5, tick(), .55 + i * .05); put(a + 5.5, xylo(q + 12, .18), .35)
        if i > 4: put(a + 2.7, tick(), .5); put(a + 8.2, tick(), .5)
    if n: [put(o + 1 + i * 2, bubble(500 + i * 120, 900 + i * 150, .1), .5, (-.4, .4)[i % 2]) for i in range(4)]
    put(o + TH, square(76, .1), .4); play(o + TH, [(r + 12, .1), (r + 16, .1), (r + 19, .3)], xylo, .8); put(o + TH, thump(200, 60, .16), 1.2)
D = RD * 3; put(D, thump(130, 20, 1.0), 2.2); put(D, clank(), .4); [put(D + 14 + i * 2, xylo(96 - i, .12), .4) for i in range(4)]
for q in (33, 34, 39.5): put(D + 8, whistle(q + 12, 2.0, q + 13), .5)
for i in range(6): x = t(.16); put(D + 22 + i * 7, np.tanh(3 * np.sin(2 * np.pi * np.cumsum(170 - i * 8 + 40 * np.sin(np.pi * x / .16)) / SR)) * np.sin(np.pi * x / .16), .6, (-.5, .5)[i % 2])
put(427, swish(.3), .7)
save("shade", .01)
