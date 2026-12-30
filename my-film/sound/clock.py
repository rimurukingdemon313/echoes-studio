"""Score for CLOCK: tick, tock, faster and faster, and then the most beautiful silence. Run: python sound/clock.py"""
from loop import *
N = 456; put = ring(N); W = (1, 1.2)
def tock(a, i, v=.55): put(a, thump(900 if i % 2 else 680, 420 if i % 2 else 330, .035), v); put(a, tick(), .5 * v)
i, a = 0, 7.0
while a < 330: tock(a, i, .62); i += 1; a += 6
# the love tune, a music box in C: every meeting plays the next bit of it, and only the last one plays it all
LOVE = (76, 79, 84, 83, 79, 76, 81, 79)
def meet(a, bit, v=.5): [put(a + j * 3, bell(q, .9), v) for j, q in enumerate(bit)]; [put(a, brass(q, .5), .13) for q in (60, 64, 67)]
def torn(a, up=0): put(a, whistle(88 + up, .35, 70 + up), .3); put(a, swish(.25), .5); put(a + 1, reedy(52 + up, .16), .35)
def runs(a, b, step, roots, up=0, v=.62):
    j = 0
    while a < b: put(a, pluck(roots[(j // 4) % len(roots)] + (0, 7, 12, 7)[j % 4] + up, .2, .55), v, (-.2, .2)[j % 2]); j % 2 == 0 and put(a, tuba(roots[(j // 4) % len(roots)] - 12 + up, .14), .55); a += step; j += 1
torn(7); runs(12, 66, 4.5, (57, 53, 55)); meet(66, LOVE[:3]); torn(78, 1); runs(82, 122, 4, (57, 55), 1)
put(126, thump(200, 60, .2), 1.4); put(126, crash(.4), .5); put(128, boing(.5), .55); [put(131 + j * 4, reedy(64 + (j % 2) * 3, .09), .4) for j in range(4)]
runs(140, 262, 3, (57, 58, 60, 62, 63, 65, 67, 68), 0, .55)
for a, n in ((164, 1), (186, 2), (206, 3), (222, 4), (236, 5), (249, 6), (262, 7)): put(a, bell(76 + n, .3), .4); put(a + 2, whistle(80 + n, .14, 74 + n), .2)
[put(262 + j * 7, brass(q, .32, -.6, .2), .3) for j, q in enumerate((60, 58, 57))]; meet(288, LOVE[:4], .4); torn(296)
[put(294 + j * 6, pluck(45 + j, .2, .3), .8) for j in range(6)]; put(276, xylo(64, .2), .4); put(281, xylo(67, .2), .4)
put(322, swish(.2), .8); put(329, thump(260, 60, .16), 1.5); put(330, clank(), .5); [put(338 + j * 5, thump(500 - 90 * j, 240, .06), .5 - .13 * j) for j in range(3)]
# no more ticking: two notes, one look, the whole tune
put(350, bell(72, 1), .35); put(357, bell(76, 1), .4)
for j, q in enumerate(LOVE + (84,)): put(366 + j * 6.5, bell(q, 1.2), .6); put(366 + j * 6.5, xylo(q - 12, .4), .22)
for a, c in ((366, (48, 60, 64, 67)), (392, (45, 57, 60, 64)), (411, (43, 55, 59, 65))): [put(a, brass(q, .85), .17) for q in c]; put(a, tuba(c[0] - 12, .6), .6)
for a in range(366, 424, 14): put(a, thump(78, 46, .12), .8); put(a + 4, thump(70, 44, .1), .5)
put(392, thump(240, 90, .1), 1.2); put(394, snap(), .5)
[put(424 + j * 4, pluck(50 - j, .2, .3), .85) for j in range(4)]; put(440, clank(), .55); put(440, thump(300, 120, .08), 1.2); put(442, reedy(58, .35), .4); put(442, reedy(64, .35), .35); put(444, whistle(80, .3, 62), .3)
save("clock", .01)
