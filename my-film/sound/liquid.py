"""Score for LIQUID: a waltz that never stops, and a cat being poured. Run: python sound/liquid.py"""
from loop import *
N = 360; put = ring(N); K = ((48, 64, 67), (45, 60, 64), (41, 60, 65), (43, 59, 65), (48, 64, 67), (40, 59, 64), (41, 60, 65), (43, 62, 65))
for i, c in enumerate(K):
    a = i * 45; put(a, tuba(c[0], .35), .8); [put(a + z, pluck(q, .25, .5), .4, .25) for z in (15, 30) for q in c[1:]]; [put(a + z, tick(), .25) for z in (15, 30)]
for a, q in ((0, 79), (22, 76), (30, 79), (45, 81), (67, 79), (75, 76), (90, 77), (112, 76), (120, 74), (135, 71), (180, 79), (202, 84), (210, 83), (225, 80), (240, 76), (270, 72), (277, 74), (285, 76), (292, 77), (300, 79), (307, 81), (315, 83), (322, 84), (330, 86)): put(a, xylo(q, .5), .5, -.2)
def glug(a, b, lo=240, hi=520):
    j = 0
    while a < b: u = j / 9; put(a, bubble(lo + 30 * (j % 3) + (hi - lo) * min(1, u), lo + 160 + 30 * (j % 3) + (hi - lo) * min(1, u), .1), 1.0, (-.2, .2)[j % 2]); a += 4.4; j += 1
def mew(a, up=0, sec=.4): put(a, whistle(74 + up, sec, 66 + up), .35); put(a, reedy(62 + up, sec * .8), .3)
put(334, snap(), 1.0); put(334, bubble(700, 260, .15), 1.1); glug(338, 360); glug(0, 38, 300, 760); mew(44, 0, .5)
put(74, whistle(60, .4, 72), .25); mew(84, 6, .5); glug(89, 114, 300, 620); put(84, clank(), .35); put(118, clank(), .6); put(118, thump(300, 160, .06), .8)
play(122, [(72, .12), (76, .12), (72, .12), (76, .12), (79, .2)], lambda q, d: pluck(q, d + .1, .5), .7); put(148, whistle(64, .35, 74), .25); mew(153, 8, .35); glug(156, 190, 260, 620)
put(192, thump(200, 60, .25), 1.4); put(192, low(rng.normal(size=int(.6 * SR)), 1800) * np.exp(-t(.6) * 6), 1.6); [put(q, whistle(92, .1, 97), .4) for q in (202, 206)]; put(214, reedy(45, .9), .35); put(228, reedy(43, .7), .3)
put(239, snap(), 1.3); put(239, bubble(300, 1200, .12), 1.2); mew(243, 7, .6); x = t(1.05); put(241, low(rng.normal(size=len(x)), 1400) * np.minimum(1, x * 5) * (.6 + .4 * np.sin(x * x * 40)) * .9, .9); [put(246 + j * 3, bubble(640 - j * 45, 300 - j * 20, .09), .8, (-.4, .4)[j % 2]) for j in range(9)]
x = t(2.1); put(271, low(rng.normal(size=len(x)), 2200) * np.sin(np.pi * x / 2.1), .8); put(272, whistle(58, 2.0, 86), .35); [put(q, clank(), .5) for q in (272, 278, 323, 331)]; [put(q, thump(260, 120, .07), 1.0) for q in (272, 278, 323, 331)]
save("liquid", .01)
