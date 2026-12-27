"""Score for STONE: a fanfare, two failures, a very big one, and a hen. Run: python sound/stone.py"""
from loop import *
N, S, PULL = 430, (0, 92, 186, 278), 344; put = ring(N)
for n in range(2):
    o = S[n]; r = 57 - n * 5; play(o + 2, [(r, .12), (r, .12), (r + 7, .3)], brass, .6); put(o + 14, thump(130 - n * 30, 40, .24), 1.2)
    for i in range(6): put(o + 22 + i * 6, tuba(r - 12 + i, .22), .7 + i * .06); put(o + 22 + i * 6, snare(.05), .25 + i * .06)
    put(o + 22, low(rng.normal(size=int(1.2 * SR)), 300 - n * 90) * np.linspace(.2, 1, int(1.2 * SR)), 1.0); put(o + 62, square(52 - n * 4, .16), .5); put(o + 62, swish(.6), 1.1); put(o + 63, whistle(70 - n * 6, .7, 96 - n * 6), .5)
o = S[2]; [put(o + i * 9, tuba((31, 30, 29)[i], .5), 1.2) for i in range(3)]; put(o + 28, thump(90, 30, .4), 1.4); put(o + 34, low(rng.normal(size=int(1.1 * SR)), 160) * np.linspace(.3, 1, int(1.1 * SR)), 2.4); put(o + 34, whistle(40, 1.0, 52), .4); put(o + 70, thump(120, 22, .7), 2.3); put(o + 70, crash(1.0), .7)
o = S[3]; [put(o + 4 + i * 5, tick(), .7) for i in range(6)]; put(o + 32, bubble(400, 1100, .3), .9); put(o + 48, thump(180, 80, .1), .7); [put(o + 40 + i * 6, pluck(64 + i % 2 * 3, .2, .4), .5) for i in range(4)]
put(PULL, clank(), .6); put(PULL, crash(1.6), .8); put(PULL, thump(150, 30, .6), 1.8); play(PULL + 2, [(69, .13), (69, .13), (69, .13), (73, .3), (76, .3), (81, .7)], brass, .75); [put(PULL + 4 + i * 11, tuba((33, 40, 38, 40, 33, 40)[i], .3), .9) for i in range(6)]; [put(PULL + 9 + i * 11, snare(.06), .5) for i in range(6)]; put(PULL + 48, xylo(93, .5), .7); save("stone", .01)
