"""Score for RESCUE: a small fanfare, fire, tiptoes, a long fall, three dots, and SIT! Run: python sound/rescue.py"""
from loop import *
N = 446; put = ring(N); M = (45, 52, 57, 52)
def march(a, b, up=0):
    i = 0
    while a < b: put(a, tuba(M[i % 4] - 12 + up, .18), .75 if i % 2 == 0 else .4); put(a + 6, pluck(69 + up + (0, 3, 7, 3)[i % 4], .2, .5), .5, .2); put(a, snare(.04), .2); a += 12; i += 1
def no(a): put(a, square(47, .16), .32); put(a + 6, square(42, .3), .34)
def steps(a, n, gap=4.5, v=.5): [put(a + j * gap, thump(280 - j % 2 * 50, 130, .05), v, (-.2, .2)[j % 2]) for j in range(n)]
def roar(a, sec, v=1.0): x = t(sec); put(a, low(rng.normal(size=len(x)), 1100) * np.minimum(1, x * 14) * np.minimum(1, (sec - x) * 6), 2.0 * v); put(a, square(33, sec), .3 * v)
play(0, [(69, .1), (69, .1), (69, .1), (76, .3)], lambda q, d: brass(q - 12, d + .05), .5); steps(0, 4, 3); put(14, swish(.22), 1.0); put(18, boing(.35), .9)
roar(21, .65); put(33, crash(.6), .5); [put(36 + j * 3, tick(), .6) for j in range(5)]; no(40); put(50, bubble(300, 180, .12), .8); put(56, bubble(320, 180, .12), .7); [put(62 + j * 1.6, tick(), .5) for j in range(7)]
put(76, whistle(80, .25, 62), .3); put(83, thump(200, 80, .12), 1.4)
for j, q in enumerate((57, 60, 64, 63)): put(86 + j * 5, pluck(q, .2, .5), .9); put(86 + j * 5, tick(), .3)
put(106, reedy(40, .25), .6); put(111, swish(.35), 1.3); put(112, thump(260, 90, .12), 1.0); put(114, whistle(70, .5, 88), .3)
put(124, boing(.35), 1.2); put(124, thump(220, 70, .15), 1.4); put(125, whistle(66, .38, 92), .45); put(137, whistle(92, .38, 58), .45); put(148, thump(170, 42, .35), 1.9); put(148, clank(), 1.0); no(149); [put(150 + j * 3, xylo(93 + j % 2 * 3, .15), .3) for j in range(4)]
put(157, swish(.25), .7); play(161, [(69, .08), (69, .08), (76, .2)], lambda q, d: brass(q - 12, d + .05), .4); put(168, swish(.35), 1.2); put(171, whistle(60, .5, 80), .4)
[put(186 + j * 7, thump(80, 40, .14), 1.1) for j in range(4)]; put(186, tuba(28, 1.4), .7); put(186, brass(45, 1.0, -1, .4), .25); roar(198, .4, .4)
[put(214 + j * 5, pluck(52, .12, .4), .9) for j in range(3)]; put(229, whistle(74, .25, 60), .25); x = t(.35); put(236, square(50, .35) * (.6 + .4 * np.sin(x * 160)), .2); steps(243, 5, 4, .8)
put(268, crash(.5), .8); put(268, thump(160, 50, .3), 1.8); [put(268, brass(q, .45), .45) for q in (45, 57, 64, 69)]; [put(268 + j * 1.5, snare(.05), .4) for j in range(3)]
put(277, thump(120, 60, .2), 1.2); [put(280 + j * 4, low(rng.normal(size=int(.07 * SR)), 2600), .5) for j in range(6)]; play(279, [(76, .1), (81, .1), (85, .25)], lambda q, d: xylo(q, d + .3), .6); put(288, thump(190, 60, .2), 1.4); put(288, clank(), .5); [put(292 + j * 3, xylo(88 + j % 2 * 3, .15), .3) for j in range(6)]; steps(298, 5, 4.5, .5); [put(314 + j * 2, snare(.05), .14 + j * .07) for j in range(4)]
put(322, thump(150, 38, .5), 1.7); put(322, crash(1.1), .55); [put(322, brass(q, 1.2), .3) for q in (45, 57, 61, 64, 69)]
W = ((45, 61, 64), (50, 62, 66), (52, 64, 68), (45, 61, 64))
for i in range(10): c = W[i // 3 % 4]; a = 326 + i * 12; put(a, tuba(c[0] - 12 * (c[0] > 48), .2), .75); put(a, thump(110, 46, .15), .8); put(a + 6, snare(.05), .28); [put(a + 6, pluck(q, .2, .5), .4, .2) for q in c[1:]]
for j, q in enumerate((81, 85, 88, 85, 86, 90, 93, 90, 88, 92, 95, 92, 93, 88, 85, 88, 93)): put(330 + j * 6.4, xylo(q, .4), .65, (-.3, .3)[j % 2])
put(374, whistle(62, 1.2, 70), .2); put(N - 11, swish(.3), .6); save("rescue", .01)
