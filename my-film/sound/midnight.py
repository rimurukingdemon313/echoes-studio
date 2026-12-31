"""Score for MIDNIGHT: our two hearts' little tune, four times. It stops at midnight three times, and the fourth time it does not. Run: python sound/midnight.py"""
from loop import *
N = 412; put = ring(N)
C1, F1, LON, C2, F2, NYC, C3, F3, ISL, POP, C4, RING = 44, 78, 94, 112, 146, 162, 180, 214, 240, 264, 322, 368
def chord(a, c, sec=.6, v=.15): [put(a, brass(q, sec), v) for q in c]
def boom(a, v=1.0): put(a, thump(150, 38, .3), 1.5 * v); put(a, crash(1.2), .5 * v)
def rocket(a, p=0, v=1): put(a, whistle(72, .3, 96), .11 * v, p); put(a + 7, high(rng.normal(size=int(SR * .5)), 2500) * np.exp(-t(.5) * 9), .28 * v, p); [put(a + 8 + j * 1.6, tick(), .28 * v, p) for j in range(5)]
def count(at, base=72, v=1): [(put(a, bell(base + (0, 0, 5)[j], .7), .8 * v), put(a, snap(), .5 * v), put(a, thump(260, 120, .07), .7 * v)) for j, a in enumerate(at)]
def heart(a, b, v=.5):
    while a < b: put(a, thump(80, 46, .12), v); put(a + 4, thump(72, 42, .1), v * .7); a += 13
def bong(a, v=1): [put(a, bell(q, 2.4), x * v) for q, x in ((48, 1.0), (55, .6), (60, .6))]
def lost(a): [put(a + j * 5, brass(q, .22, -.7, .3), .38) for j, q in enumerate((67, 65, 64))]; put(a + 15, brass(60, .4, -1.6, .35), .4); put(a + 6, snap(), .6)
TUNE = (67, 72, 76, 74, 72, 79)
# Paris
for j, q in enumerate(TUNE): put(1 + j * 6.4, bell(q, 1.0), .42); put(1 + j * 6.4, pluck(q - 12, .2, .5), .35)
chord(0, (48, 55, 60, 64), 1.0, .11); chord(20, (53, 57, 60, 65), .8, .11); count((8, 20, 32)); heart(6, C1 - 4)
[put(C1 - 12 + j * 2, tick(), .5) for j in range(4)]; put(C1 - 5, bubble(300, 900, .12), .8); bong(C1, .9); put(C1, boing(.3), .8); put(C1 + 1, bubble(900, 500, .08), .7); rocket(C1 - 7, -.4); rocket(C1 + 4, .4)
put(C1 + 12, brass(70, .16, 1), .45); put(C1 + 12, brass(77, .16, 1), .4); put(C1 + 12, thump(220, 90, .08), .9); lost(C1 + 17)
# west
def fly(a, b, sick=0):
    n = b - a; x = t(n / 30); put(a, low(rng.normal(size=len(x)), 1400) * np.sin(np.pi * x / x[-1]), .34); put(a, whistle(88, n / 30, 64), .16)
    for j in range(int(n / 1.6)): put(a + j * 1.6, tick(), .55)
    for j, q in enumerate((84, 79, 76, 72)): put(a + 1 + j * 3.4, bell(q, .35), .4); put(a + 1 + j * 3.4, tuba(q - 36, .1), .7)
    if sick: [put(a + 3 + j * 4, thump(170 - 12 * j, 60, .07), 1.0) for j in range(6)]; put(a + 12, whistle(84, .45, 46), .36)
fly(F1, LON); fly(F2, NYC); fly(F3, ISL, 1)
# London
count((97, 102, 107), 74); heart(LON, C2 - 3); chord(LON, (50, 57, 62, 66), .7, .13); bong(C2, 1.7); boom(C2, .9); [put(C2 + 9 * j, bell(43, 1.6), .7) for j in (1, 2)]; put(C2, whistle(60, .35, 84), .3); put(C2 + 10, thump(150, 60, .1), 1.0, -.4); put(C2 + 12, thump(150, 60, .1), 1.0, .4); lost(C2 + 15)
# New York
count((165, 170, 175), 76); heart(NYC, C3 - 3); chord(NYC, (52, 59, 64, 68), .7, .13); put(C3 - 8, whistle(90, .28, 58), .4); boom(C3, 1.15); put(C3, clank(), .6); put(C3 + 1, boing(.5), .7); rocket(C3 - 6, .4); rocket(C3 + 6, -.4); put(C3 + 16, bubble(300, 900, .12), .7); lost(C3 + 17)
for j in range(5): put(C3 + 2 + j * 3, reedy((72, 76, 79, 76, 72)[j], .08), .3)
# the last one
boom(ISL, .8); put(ISL + 1, low(rng.normal(size=int(SR * 3)), 500) * (.5 + .5 * np.sin(2 * np.pi * .5 * t(3.0))) * np.minimum(1, t(3.0)) * np.minimum(1, 3 - t(3.0)), .22)
for a, q in ((ISL + 7, 64), (ISL + 14, 60)): put(a, bell(q, 1.4), .42); put(a, reedy(q, .3), .15)
[put(POP - 12 + j * 2.4, tick(), .6) for j in range(5)]; put(POP, bubble(300, 900, .12), .9); put(POP, boing(.25), .6); put(POP + 2, brass(70, .14, 1), .4); put(POP + 2, brass(76, .14, 1), .36); put(272, bell(91, .6), .6)
count((280, 294, 308), 72, 1.1); heart(276, C4 - 4, .8)
for j, q in enumerate(TUNE): put(277 + j * 7.4, bell(q + 12, 1.2), .4); put(277 + j * 7.4, pluck(q, .24, .5), .3)
x = t(1.0); put(C4 - 30, low(rng.normal(size=len(x)), 2600) * (x / x[-1]) ** 2, .2)
put(C4, bubble(700, 1300, .06), .9)
boom(C4 + 4, 1.3); chord(C4 + 4, (48, 55, 60, 64, 67, 72), 1.3, .19)
for i, a in enumerate((-2, 3, 14, 24, 38, 50)): rocket(C4 + a, (-.4, .4)[i % 2])
UP = (84, 88, 91, 88, 86, 91, 96, 91)
for i, q in enumerate(UP): put(C4 + 5 + i * 5.2, bell(q, 1.0), .46, (-.3, .3)[i % 2]); put(C4 + 5 + i * 5.2, brass(q - 12, .2), .22)
for i, q in enumerate((36, 43, 41, 43)): put(C4 + 5 + i * 10.4, tuba(q + 12, .22), .85); put(C4 + 10 + i * 10.4, snap(), .5)
# and now it rings
for j in range(15): put(RING + j * 2.1, bell(88 + 5 * (j % 2), .16), .62, .4); put(RING + j * 2.1, clank(), .16, .4)
put(RING + 1, brass(72, .2, 1.4), .4); put(RING + 1, brass(79, .2, 1.4), .36); put(RING + 1, thump(220, 90, .08), 1.0); put(N - 11, swish(.3), .6)
save("midnight", .01)
