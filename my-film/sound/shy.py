"""Score for SHY: tiptoes for the people, swing for the shadows, dead silence whenever somebody looks. Run: python sound/shy.py"""
from loop import *
N = 450; put = ring(N); B = 7.5
def swing(a, b, roots, v=1.0):
    j = 0
    while a < b - 1:
        q = roots[(j // 4) % len(roots)]; put(a, tuba(q - 12 + (0, 4, 7, 9)[j % 4], .17), .8 * v); put(a + B * .66, tick(), .4 * v); put(a, tick(), .3 * v)
        if j % 2: put(a, snap(), .7 * v); put(a, pluck(q + 12, .12, .5), .32 * v, .25); put(a, pluck(q + 16, .12, .5), .28 * v, -.25)
        a += B; j += 1
def freeze(a): put(a, swish(.1), 1.0); put(a, whistle(70, .13, 92), .4); put(a, thump(200, 90, .07), .8)
put(0, snap(), 1.0); put(0, thump(500, 200, .04), .7); put(8, xylo(84, .15), .45); put(11, xylo(88, .2), .45); [put(14 + j * 4, reedy(67 + (j % 2) * 2, .08), .3) for j in range(3)]
swing(16, 54, (48, 53)); [put(24 + a, reedy(q, .16), .42) for a, q in ((0, 72), (5, 76), (10, 79), (17, 76), (22, 81), (27, 79))]; [put(26 + j * 10, bubble(420, 900, .08), .5) for j in range(3)]
freeze(54); [put(60 + j * 7, thump(700, 500, .02), .25) for j in range(3)]; put(74, reedy(55, .1), .3)
swing(84, 148, (48, 45, 50, 55), 1.15); TUNE = ((84, 76), (87, 79), (91.5, 84), (99, 83), (102, 84), (106.5, 79), (114, 81), (117, 83), (121.5, 86), (129, 84), (132, 83), (136.5, 88))
[(put(a, brass(q, .2), .42), put(a, reedy(q - 12, .16), .2)) for a, q in TUNE]; put(98, whistle(76, 1.4, 96), .14)
freeze(147); put(156, reedy(48, .1), .25); put(164, whistle(88, .62, 60), .34); [put(165 + j * 3, thump(260, 200, .03), .3) for j in range(6)]; put(183, xylo(60, .1), .4)
[put(188 + j * 8, brass(q, .24, -.5, .2), .34) for j, q in enumerate((62, 61, 60))]; put(212, bell(88, .5), .7); put(212, bell(93, .5), .4); swing(218, 248, (50, 51), .7)
j = 0
for a in range(248, 292, 4): put(a, pluck(45 + j // 2, .16, .4), .7); put(a, tuba(33 + j // 2, .1), .5); j += 1
for a in (268, 279): put(a, bubble(300, 520, .08), .9); put(a + 3, xylo(82, .1), .35)
put(288, whistle(66, .5, 90), .3); put(291, low(rng.normal(size=int(.45 * SR)), 2600) * np.linspace(0, 1, int(.45 * SR)) ** 2, 1.1)
put(304, thump(150, 36, .4), 2.0); put(304, crash(.7), .7); put(306, boing(.6), .5); [put(306 + i * 2.5, bell(q, .8), .35) for i, q in enumerate((72, 76, 79, 84, 88))]
put(331, xylo(72, .15), .4); put(335, xylo(79, .15), .4); put(340, snap(), 1.5); put(340, snare(.12), 1.1); put(340, crash(.4), .4)
for i, (a, q) in enumerate(((344, 76), (351, 79), (358, 84), (369, 83), (373, 79), (380, 81), (391, 79))): put(a, bell(q, 1), .5); put(a, brass(q - 12, .3), .18)
for a, c in ((344, (48, 60, 64, 67)), (369, (45, 57, 60, 64)), (384, (53, 57, 60, 65))): [put(a, brass(q, .7), .15) for q in c]; put(a, tuba(c[0] - 12, .4), .6)
freeze(398); put(406, reedy(67, .1), .3); put(412, reedy(71, .12), .3); swing(420, 438, (48,), 1.1); [put(420 + i * 4, brass(q, .13), .36) for i, q in enumerate((79, 81, 83, 84))]
put(438, snap(), 1.0); put(438, thump(400, 160, .04), .8); put(442, xylo(72, .12), .35); put(445, xylo(67, .15), .35)
save("shy", .01)
