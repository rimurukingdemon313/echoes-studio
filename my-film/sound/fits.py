"""Score for FITS: jump, land, squeeze, and every box is a third higher. The expensive one gets a flat no. Run: python sound/fits.py"""
from loop import *
N = 372; put = ring(N); K = (0, 2, 4, 5, 7)
def squeak(a, q, sec=.3, v=.4): put(a, whistle(q, sec, q + 7), v); put(a, reedy(q - 24, sec * .7), v * .5)
def land(a, up, small): put(a, thump(200 + small * 60, 60 + small * 40, .2 - small * .03), 1.6 - small * .2); put(a + 1, bubble(260 + small * 170, 520 + small * 260, .12), 1.1); squeak(a + 2, 66 + small * 7, .28 - small * .03, .3); [put(a + 7 + j * 3, bell(q + up, .5), .5, (-.3, .3)[j % 2]) for j, q in enumerate((72, 76, 79))]
def jump(a, up): put(a, boing(.3), 1.1); put(a, whistle(60 + up, .36, 84 + up), .3); x = t(.36); put(a + 5, low(rng.normal(size=len(x)), 1600) * np.sin(np.pi * x / .36), .7)
def groove(a, b, up):
    i = 0
    while a < b: put(a, tuba((36, 43)[i % 2] + up, .18), .75); put(a, thump(105, 48, .12), .7); [put(a + 7, pluck(q + up, .16, .5), .4, .2) for q in (60, 64, 67)]; put(a + 7, snare(.04), .22); a += 14; i += 1
put(8, bubble(300, 900, .14), 1.2); put(9, whistle(58, .5, 76), .3); land(30, 0, 0); groove(30, 66, 0)
for i, h in enumerate((66, 122, 178)): jump(h, K[i]); land(h + 22, K[i + 1], i + 1); groove(h + 22, h + 56, K[i + 1])
jump(234, 7); put(256, thump(190, 60, .2), 1.6); [put(258 + j * 2.5, bell(q, .6), .35) for j, q in enumerate((84, 88, 91, 96, 100))]; put(270, square(47, .15), .32); put(276, square(42, .3), .34); [put(z, tick(), .5) for z in (262, 266)]
put(286, bell(96, .7), .6); put(286, whistle(72, .15, 92), .4)
for j in range(8): put(302 + j * 3.6, thump(240 + j * 14, 110, .07), .6 + j * .07, (-.2, .2)[j % 2]); put(302 + j * 3.6, snare(.04), .1 + j * .05)
put(300, whistle(60, 1.0, 88), .35); put(326, swish(.25), 1.3); put(332, thump(150, 44, .35), 2.0); put(332, clank(), .4); [put(332, brass(q, .4), .4) for q in (36, 48, 60, 64, 67)]; squeak(338, 80, .5, .35); put(341, reedy(43, .9), .3); put(346, bell(84, .6), .4)
groove(344, 372, 0); save("fits", .01)
