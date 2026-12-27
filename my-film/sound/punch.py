"""Score for PUNCH: a charge, one blow, a wave that climbs round the world, and the bill. Run: python sound/punch.py"""
from loop import *
N, HIT, BACK, LAND = 360, 62, 206, 300; put = ring(N)
for i in range(6): put(4 + i * 9, tuba(33 + i, .28), .8 + i * .08); put(4 + i * 9, thump(90 + i * 14, 40, .2), .8)
put(12, whistle(45, 1.6, 81), .35); put(HIT, thump(200, 26, .9), 2.2); put(HIT, crash(1.4), .9); put(HIT, swish(.7), 1.0)
for i in range(16):
    a = HIT + 18 + i * 8; q = 45 + [0, 7, 12, 7][i % 4] + i // 4 * 2; put(a, pluck(q, .3, .7), .9); put(a, thump(110, 44, .16), .7); put(a + 4, tick(), .5)
    if i % 2 == 0: put(a, brass(q + 12, .22), .35)
for d in (48, 92, 138, 186, 232, 274, 318): a = HIT + 2 + d / 360 * (BACK - HIT - 2); put(a, bubble(500 + d * 2, 1400 + d * 2, .2), .9, np.sin(np.radians(d)) * .7); put(a + 11, thump(160, 70, .1), .7)
play(HIT + 26, [(69, .1), (73, .1), (76, .1), (81, .3)], square, .3); put(BACK - 26, square(88, .1), .5)
put(BACK, thump(180, 24, .8), 2.2); put(BACK, crash(1.0), .8); put(BACK + 2, whistle(93, 2.6, 57), .55)
for i in range(5): put(BACK + 14 + i * 16, swish(.4), .7, (.7, .3, -.3, -.7, 0)[i])
put(LAND, thump(140, 34, .4), 1.7); put(LAND + 1, clank(), .3); [put(LAND + 8 + i * 5, xylo(88 + i % 2 * 3, .16), .4) for i in range(6)]; save("punch", .01)
