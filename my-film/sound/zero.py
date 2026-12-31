"""Score for ZERO: a little sum march, a bang, a lonely tune, and one, ten, a hundred, a million. Run: python sound/zero.py"""
from loop import *
N = 436; put = ring(N); C = ((60, 64, 67), (57, 60, 64), (53, 57, 60), (55, 59, 62))
def march(a, b, up=0, v=1.0):
    i = 0
    while a < b: c = C[i // 4 % 4]; put(a, tuba(c[0] - 24 + up, .2), .75 * v if i % 2 == 0 else .4 * v); put(a + 6, pluck(c[1 + i % 2] + up, .22, .5), .6 * v, .2); put(a, tick(), .3); a += 12; i += 1
def step(a, n, v=.5): [put(a + j * 5, thump(260 - j % 2 * 50, 120, .05), v, (-.2, .2)[j % 2]) for j in range(n)]
put(0, whistle(66, .3, 78), .3); put(14, boing(.35), .7); march(18, 116); put(12, xylo(79, .2), .5); play(24, [(84, .08), (79, .2)], xylo, .7)
[put(34 + j * 5, reedy(64 + (3, 0)[j % 2], .12), .5) for j in range(5)]; put(44, square(46, .3), .25); step(60, 4); step(70, 4)
put(88, whistle(68, .3, 80), .3); put(104, boing(.35), .7); put(94, xylo(79, .2), .5); [put(108 + j * 2, square(60 + j * 2, .05), .2 + j * .02) for j in range(7)]
put(122, thump(200, 40, .4), 2.0); put(122, crash(.8), .9); put(128, bubble(900, 300, .3), .6); [put(130 + j * 2.5, thump(300 - j % 3 * 40, 140, .04), .55, (-.5, .5)[j % 2]) for j in range(11)]; put(132, whistle(80, .7, 60), .3)
play(164, [(64, .5), (62, .5), (60, .5), (57, .9)], lambda q, d: xylo(q, d + .6), .75); [put(164 + j * 16, tuba(q, .5), .45) for j, q in enumerate((45, 43, 41, 40))]
step(228, 6, .6); play(242, [(60, .2), (64, .2), (67, .5)], lambda q, d: xylo(q, d + .4), .6); play(264, [(67, .13), (72, .3)], lambda q, d: xylo(q, d + .3), .7); [put(274 + j * 2, snare(.05), .12 + j * .05) for j in range(7)]
put(288, thump(150, 38, .5), 1.7); put(288, crash(1.0), .55)
for q in (48, 60, 64, 67, 72): put(288, brass(q, 1.2), .3)
play(292, [(72, .1), (76, .1), (79, .1), (84, .35)], lambda q, d: xylo(q, d + .3), .8); march(302, 326, 0, 1.1)
for j, m in enumerate((330, 344, 356, 367, 377)): put(m, whistle(64 + j * 3, .25, 76 + j * 3), .3); put(m + 9, thump(200 + j * 20, 60, .2), 1.3); put(m + 9, xylo(72 + (0, 4, 7, 12, 16)[j], .5), .8); [put(m + 9, brass(q + (0, 2, 4, 5, 7)[j], .35), .24) for q in (48, 60, 64, 67)]
put(388, crash(1.2), .5); [put(392 + j * 12, thump(110, 46, .2), 1.1) for j in range(3)]; [put(398 + j * 12, snare(.06), .3) for j in range(3)]; put(425, swish(.3), .7); play(392, [(84, .2), (83, .2), (84, .2), (88, .2), (91, .5)], lambda q, d: xylo(q, d + .3), .7)
for q in (48, 55, 64, 72): put(392, brass(q, 1.7), .2)
save("zero", .01)
