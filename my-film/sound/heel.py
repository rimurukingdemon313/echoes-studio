"""Score for HEEL: a cheerful breakfast shuffle that always leaves out the two at the ends, until there is nobody else. Run: python sound/heel.py"""
from loop import *
N = 452; put = ring(N)
def groove(a, b, step, roots, v=.75):
    j = 0
    while a < b - 1: q = roots[(j // 4) % len(roots)]; put(a, tuba(q - 12 + (0, 7, 4, 7)[j % 4], .15), v); put(a, thump(110, 50, .07), .5 * v); j % 2 and put(a, snap(), .5 * v); put(a + step / 2, tick(), .35 * v); a += step; j += 1
def asked(a, up): [put(a + j * 2.6, bell(q + up, .35), .34) for j, q in enumerate((76, 79, 84))]
def left(a, up): put(a, thump(260, 120, .07), .7); [put(a + 2 + j * 4, brass(q + up, .16, -.9, .25), .3) for j, q in enumerate((62, 59))]
def taken(a, up): put(a, bubble(420, 980, .1), .8); put(a, whistle(70 + up, .32, 84 + up), .24)
put(0, thump(150, 44, .2), .8); groove(8, 118, 7, (48, 53, 50, 55)); [put(8 + a, xylo(q, .2), .55) for a, q in ((0, 72), (3.5, 74), (7, 76), (10.5, 79))]
for i, (t0, lead) in enumerate(((34, 18), (62, 18), (86, 13), (104, 13), (118, 13))): asked(t0 - lead, i); left(t0 - lead * .45, -i); taken(t0, i)
# nobody left
for j, q in enumerate((67, 65, 64, 60)): put(129 + j * 4.5, reedy(q, .3), .34); put(129 + j * 4.5, tuba(q - 24, .2), .4)
for j in range(6): put(147 + j * 3.3, thump(300 - 20 * j, 200, .04), .45); put(147 + j * 3.3, pluck(50 + j, .1, .3), .4)
put(166, boing(.5), .8); put(166, thump(200, 70, .1), 1.2); [put(167, bell(q, .5), .4) for q in (83, 88)]; [put(174 + j * 3, tick(), .5) for j in range(4)]
# they turn round
TUNE = (76, 79, 84, 83, 79, 81, 84, 88, 86, 84)
put(184, crash(1.0), .4); [put(184 + i * 5.6, bell(q, 1.0), .5) for i, q in enumerate(TUNE)]; [put(184 + i * 5.6, brass(q - 12, .22), .2) for i, q in enumerate(TUNE)]
for a, c in ((184, (48, 60, 64, 67)), (198, (53, 57, 60, 65)), (212, (55, 59, 62, 67)), (226, (48, 60, 64, 67))): [put(a, brass(q, .5), .16) for q in c]; [put(a + b, tuba(c[0] - 12 + z, .15), .8) for b, z in ((0, 0), (7, 7))]; put(a + 3.5, pluck(c[2] + 12, .2, .5), .4); put(a + 10.5, pluck(c[3] + 12, .2, .5), .4)
# the hand again
put(240, whistle(84, .4, 58), .34); [put(241 + j * 2, pluck(45 + (j % 2), .08, .3), .6) for j in range(6)]; put(252, snap(), 1.2); put(252, whistle(60, .4, 82), .3); put(266, whistle(84, .34, 56), .3); put(276, thump(220, 80, .1), 1.2); put(276, clank(), .4); put(279, clank(), .5); put(279, thump(400, 200, .05), .8)
for i in range(12): put(284 + i * 4, tick(), .35 + .02 * i)
for a, c in ((288, (53, 57, 60, 64)), (304, (52, 55, 60, 64))): [put(a, brass(q, .6), .13) for q in c]
for i, (a, q) in enumerate(((290, 72), (296, 76), (301, 79), (308, 77), (313, 76))): put(a, bell(q, .9), .4)
x = t(1.3); put(286, high(rng.normal(size=len(x)), 4000) * np.sin(np.pi * x / 1.3), .16); [put(317 + j * 1.6, snare(.03), .16 + j * .04) for j in range(9)]
# pop
put(332, bell(96, 1.4), .8); put(332, clank(), .5); put(333, boing(.5), .6); put(333, whistle(60, .5, 96), .4); put(334, thump(150, 40, .3), 1.5); put(336, crash(1.3), .55)
UP = (84, 88, 91, 88, 86, 84, 83, 86, 91, 88)
[put(340 + i * 6, bell(q, 1.0), .5, (-.3, .3)[i % 2]) for i, q in enumerate(UP)]; [put(340 + i * 6, brass(q - 12, .24), .24) for i, q in enumerate(UP)]
for a, c in ((340, (48, 60, 64, 67)), (358, (55, 59, 62, 67)), (376, (53, 57, 60, 65)), (390, (55, 59, 62, 67))): [put(a, brass(q, .6), .17) for q in c]; put(a, tuba(c[0] - 12, .4), .8); put(a + 6, snap(), .5); put(a + 12, snap(), .5)
put(402, thump(180, 60, .14), 1.2); [put(404, bell(q, 1.2), .36) for q in (72, 76, 79, 84)]; put(410, bubble(700, 1100, .07), .8)
put(424, whistle(92, .52, 54), .4); put(440, thump(130, 34, .4), 2.0); put(440, crash(.6), .6); put(441, clank(), .4); put(444, brass(56, .22, -1.5, .3), .45); put(444, brass(50, .22, -1.5, .3), .4)
save("heel", .01)
