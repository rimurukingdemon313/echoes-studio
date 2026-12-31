"""Score for STUB: the tall ones laugh in trombones, the small one tries in a high reed, and the wall of drawings answers for him. Run: python sound/stub.py"""
from loop import *
N = 460; put = ring(N)
def haha(a, n, v=.4): [put(a + j * 4.4, brass(q, .12, -.8, .25), v * (1 - j * .05), (-.4, .4)[j % 2]) for j, q in enumerate((60, 57, 60, 57, 60, 57, 55)[:n])]
def scratch(a, sec, v=.7, rate=19): x = t(sec); put(a, low(rng.normal(size=len(x)), 5200) * (.35 + .65 * np.abs(np.sin(x * rate))) * np.minimum(1, x * 30) * np.minimum(1, (sec - x) * 30), v)
put(0, thump(200, 80, .1), .8); haha(0, 7); [put(i * 7, tuba((36, 43)[i % 2], .16), .7) for i in range(4)]; put(10, reedy(76, .14), .35); put(18, reedy(74, .2), .3)
# three jumps, each a little higher
for j, (a, q) in enumerate(((34, 67), (42.7, 71), (51.4, 74))): put(a, bubble(260 + 60 * j, 620 + 160 * j, .12), .7); put(a, pluck(q, .2, .5), .6); put(a + 8, thump(240, 110, .05), .6)
for j, a in enumerate((62, 69, 76)): put(a, thump(300 + 80 * j, 160, .06), 1.0); put(a, xylo(67 + 5 * j, .3), .7); put(a + 2, whistle(66 + 5 * j, .14, 74 + 5 * j), .22)
[put(80, brass(q, .35), .26) for q in (60, 64, 67, 72)]; put(80, bell(84, .7), .5)
[put(86 + j * 2.4, pluck((72, 66)[j % 2], .08, .3), .5) for j in range(5)]; put(97, whistle(88, .32, 58), .4); put(106, thump(170, 44, .25), 1.6); put(106, crash(.5), .5); put(107, clank(), .45); haha(109, 5, .45)
for j, q in enumerate((69, 68, 64, 60)): put(130 + j * 5, reedy(q, .3 if j == 3 else .2), .34); put(130 + j * 5, tuba(q - 24, .16), .4)
put(146, low(rng.normal(size=int(.35 * SR)), 1200) * np.sin(np.pi * t(.35) / .35), .8)
for j, a in enumerate((157, 165, 173, 184)): [put(a, bell(q, .4), .34) for q in (79 - 2 * j, 84 - 2 * j)]; put(a + 5, brass(58 - 2 * j, .16, -1.2, .2), .26)
[put(188 + j * 2, snare(.05), .12 + j * .02) for j in range(7)]; put(204, snap(), 1.0); put(204, whistle(62, .5, 88), .35); put(206, swish(.4), .7); [put(204 + j * 3, pluck(60 + (0, 4, 7, 12, 16)[j], .3, .5), .6) for j in range(5)]
scratch(220, .6, .9); [put(220 + j * 2.6, bell(q, .6), .4, (-.3, .3)[j % 2]) for j, q in enumerate((72, 76, 79, 84, 88, 91, 96))]; put(238, crash(.8), .35)
# the wall: every drawing is a note, and the bass climbs under them
put(240, swish(.45), .8); TUNE = (72, 74, 76, 79, 77, 76, 79, 84, 83, 79, 86, 88)
for i, q in enumerate(TUNE): a = 246 + i * 3.6; put(a, bell(q, 1.0), .5, -.5 + i / 11); put(a, thump(320, 180, .04), .35)
for a, c in ((246, (48, 60, 64, 67)), (262, (53, 57, 60, 65)), (278, (55, 59, 62, 67)), (292, (48, 60, 64, 72))): [put(a, brass(q, .62), .2) for q in c]; put(a, tuba(c[0] - 12, .5), .8); put(a, thump(110, 44, .16), .8)
put(292, crash(1.0), .35); put(310, swish(.35), .6); put(322, reedy(64, .1), .4); put(329, reedy(69, .1), .4); put(336, thump(150, 40, .25), 1.7); put(336, clank(), .5)
# into the machine: a quick march, one step up for every crayon
for n, a in enumerate((342, 354, 366, 378)):
    put(a - 8, whistle(70 + 2 * n, .25, 82 + 2 * n), .26); put(a, snare(.1), .5); x = t(.24); put(a, low(np.sign(np.sin(2 * np.pi * (95 + 12 * n) * x)) * .5 + rng.normal(size=len(x)) * .3, 2600) * np.sin(np.pi * x / .24), .6); put(a + 6, bubble(500, 1100 + 100 * n, .1), .9); put(a + 13, xylo(76 + 2 * n, .25), .7)
    for j in range(2): put(a + j * 6, tuba(36 + 2 * n + 7 * j, .14), .8); put(a + 3 + j * 6, tick(), .4)
put(394, swish(.4), .6); put(394, whistle(84, .4, 66), .25); put(406, thump(260, 90, .1), 1.2); put(406, bell(84, .8), .6); put(410, reedy(72, .1), .3); put(415, reedy(76, .1), .3); put(419, reedy(79, .1), .35)
for i, (a, q) in enumerate(((422, 84), (426, 83), (430, 84), (434, 88), (438, 86), (442, 84))): put(a, xylo(q, .3), .7); put(a, brass(q - 12, .12), .3)
for i in range(4): put(422 + i * 6.5, tuba((36, 43, 41, 43)[i], .16), .8); put(425 + i * 6.5, snap(), .6)
scratch(448, .42, 1.2, 60); put(448, swish(.4), .9); put(458, snare(.05), .4)
save("stub", .01)
