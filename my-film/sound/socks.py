"""Score for SOCKS. A toy army: xylophone, snare, kazoo, and one very large washing machine. Times match src/Socks.tsx. Run: python sound/socks.py"""
from kit import *

song(2595); say("socks")
S = [0, 180, 360, 540, 660, 855, 1065, 1230, 1380, 1500, 1680, 1860, 2025, 2235]


def xylo(note, sec=.35):
    x = t(sec); return (np.sin(2 * np.pi * hz(note) * x) + .4 * np.sin(2 * np.pi * hz(note) * 3.93 * x) * np.exp(-x * 40)) * np.exp(-x * 13) * .5
def kazoo(note, sec):
    x = t(sec); f = hz(note) * (1 + .012 * np.sin(2 * np.pi * 6 * x)); p = np.cumsum(f) / SR
    y = sum(np.sin(2 * np.pi * k * p) / k ** .7 for k in range(1, 12)); return high(low(y, 3800), 350) * np.minimum(1, x * 40) * np.minimum(1, (sec - x) * 24) * .13
def tune(at, notes, how, vol, pan=0.0, step=15):
    for n, b in notes:
        if n: put(at, how(n, max(.12, b * step / 30 * .92)), vol, pan)
        at += b * step
def march(a, b, roots, vol=1.0, drum=True):
    for i, at in enumerate(np.arange(a, b, 7.5)):
        r, th = roots[(i // 8) % len(roots)]
        if i % 2 == 0: put(at, tuba(r - 24 + (7 if i % 4 else 0), .22), .46 * vol)
        else:
            for d in (0, th, 7): put(at, pluck(r + d, .16, .8), .2 * vol, .25)
        if drum: put(at, snare(), (.24 if i % 4 == 2 else .1) * vol, -.2)
def slosh(a, b, vol=.5):
    for i, at in enumerate(np.arange(a, b, 20)): put(at, low(rng.normal(size=int(.6 * SR)), 700) * np.sin(np.pi * t(.6) / .6) ** 2, vol, (-1) ** i * .5)


TOY = [(C, 4), (C, 4), (G - 12, 4), (C, 4)]; WAR = [(A - 12, 3), (D, 3), (E, 4), (A - 12, 3)]
# the washing line, then the truth
tune(0, [(72, .5), (76, .5), (79, .5), (76, .5), (74, .5), (77, .5), (79, 1), (None, 1), (67, .5), (71, .5)], xylo, .5); march(0, 100, TOY, .55, False)
put(30, bubble(400, 1100), .6); put(110, thump(150, 40, .5), .9); put(118, boing(.4), .35)
for i in range(9): put(112 + i * 7.5, snare(), .12 + .02 * i, -.2)
# twins
for i, n in enumerate((60, 64, 67, 72, 67, 64, 57, 60, 64, 69, 64, 60, 62, 65, 69, 74, 69, 65, 67, 71, 74, 79)): put(180 + i * 7.5, pluck(n, .9, .4), .34, (-1) ** i * .3)
put(268, xylo(79), .6, -.4); put(286, xylo(84), .6, .4); tune(306, [(76, .5), (79, .5), (84, 1.4)], xylo, .45)
# the good one
march(360, 485, TOY, .5, False); put(400, xylo(88, .6), .4); put(416, xylo(91, .6), .4)
for at in (492, 493): put(at, thump(170, 45, .3), .5)
put(492, bubble(900, 260, .35), .6); put(520, kazoo(58, .3), .5)
# war is declared
march(540, 660, WAR, 1.1); tune(540, [(69, .5), (69, .25), (69, .25), (72, .5), (76, .5), (74, .5), (72, .5), (76, 1)], kazoo, .5)
put(612, thump(170, 30, .9), 1.3); put(612, clank(), .35); tune(612, [(81, .5), (81, .5), (84, 2)], lambda n, d: brass(n - 12, d), .45)
# the drawers
for a in (660, 720, 764): put(a, low(swish(.4), 1500), .7); put(a + 14, thump(130, 50, .2), .9)
march(675, 770, TOY, .55); tune(676, [(72, .5), (74, .5), (76, .5), (79, .5)], xylo, .4, -.4); tune(736, [(67, .5), (65, .5), (64, .5), (60, .5)], xylo, .4, .4)
for i, n in enumerate((67, 71, 74, 79)): put(784 + i * 9, pluck(n, .8, .4), .35)
put(832, bubble(300, 700), .4)
# buttons, soap, zipper
march(855, 965, WAR, 1.0); tune(855, [(76, .5), (77, .5), (76, .5), (74, .5), (72, .5), (74, .5), (76, 1), (69, .5), (72, .5), (76, .5), (81, .5), (80, 1)], kazoo, .4)
for i in range(14): put(855 + i * 7, swish(.12), .3, (-1) ** i * .6)
for a in (22, 44, 66, 88): put(855 + a, bubble(700, 200, .12), .8); put(855 + a, xylo(70 + a // 6), .5)
put(963, whistle(90, .35, 60), .25); put(975, thump(150, 35, .6), 1.2); put(976, clank(), .4)
for i in range(16): put(984 + i * .9, tick(.02), .3)
put(1005, bubble(260, 800), .6); put(1030, kazoo(55, .5), .4)
# into the tunnel
march(1065, 1230, [(C, 4), (F, 4), (G, 4), (C, 4)], .9); tune(1065, [(67, .5), (72, .5), (76, .5), (79, 1), (76, .5), (79, 2)], lambda n, d: brass(n, d), .42)
for i in range(4): put(1146 + i * 9, whistle(80 - i * 3, .5, 58 - i * 3), .2, .3); put(1186 + i * 9, thump(90, 60, .1), .5)
# oh no
for i in range(4): put(1236 + i * 18, tuba(33, .2), .4); put(1245 + i * 18, tick(), .3)
put(1302, low(swish(.7), 900), .8); put(1303, brass(45, 1.0, -2, .1), .5); put(1303, brass(51, 1.0, -2, .1), .4)
put(1336, thump(160, 30, .8), 1.4); put(1336, clank(), .5)
for i in range(6): put(1345 + i * 5, xylo(60 + i * 2, .15), .4)
# round and round
slosh(1376, 1500, .9)
for i, at in enumerate(np.arange(1380, 1500, 5)): put(at, xylo(60 + (i * 7) % 24 + i // 6, .2), .4, np.sin(i / 2) * .7)
for i, at in enumerate(np.arange(1380, 1500, 10)): put(at, tuba((36, 43, 43)[i % 3] + i // 3, .2), .45)
for i in range(3): put(1386 + i * 36, whistle(66, .6, 90), .14, (-1) ** i * .6); put(1404 + i * 36, whistle(90, .6, 66), .14, (-1) ** i * -.6)
# everybody is pink
put(1502, xylo(84, .8), .6); put(1522, low(swish(.4), 1800), .6)
for i in range(5): put(1540 + i * 5, bubble(300 + i * 60, 700 + i * 90), .5, -.6 + i * .3)
put(1560, thump(110, 50, .2), .7); put(1614, kazoo(60, .3), .4); put(1624, kazoo(57, .6), .4)
for i in range(4): put(1597 + i * 5, thump(170, 110, .06), .4, .5)
# who is who
march(1680, 1784, TOY, .5, False)
for i in range(4): put(1790 + i * 14, bubble(420, 900 + i * 120), .45, (-1) ** i * .5); put(1797 + i * 14, xylo(68 + i, .2), .35)
# the hug
for i, n in enumerate((60, 64, 67, 72, 76, 72, 65, 69, 72, 77, 72, 69, 67, 71, 74, 79, 74, 71, 72, 76, 79, 84)): put(1860 + i * 7.5, pluck(n, 1.0, .4), .36, (-1) ** i * .3)
put(1934, thump(110, 50, .2), .6); tune(1935, [(79, 1), (77, .5), (76, .5), (74, 1), (72, 2)], lambda n, d: brass(n, d, 0, .2), .26)
# still at war
for i in range(5): put(2030 + i * 36, thump(70, 38, .5), .5)
put(2060, low(rng.normal(size=int(2.0 * SR)), 260) * np.sin(np.pi * t(2.0) / 2.0) ** 2, .8)
for i in range(3): put(2110 + i * 34, bubble(1400, 900, .06), .3, .5)
for i in range(12): put(2125 + i * 7.5, snare(), .08 + (i % 4 == 0) * .08, .2)
tune(2140, [(64, .75), (64, .25), (69, 1), (None, .5), (69, .25), (69, .25), (72, 1.4)], kazoo, .22)
# the title
for i, n in enumerate((60, 64, 67, 72, 76)): put(2247 + i * 7.5, xylo(n + 12), .5); put(2247 + i * 7.5, pluck(n, .6, .8), .4)
march(2310, 2340, TOY, .5); put(2345, whistle(90, .4, 60), .16); put(2363, boing(.5), .5); put(2363, thump(120, 50, .3), .8)
for i in range(8): put(2386 + i * 3, snare(), .1 + i * .02)
put(2411, thump(150, 40, .4), 1.0); march(2430, 2550, TOY, .8); tune(2430, [(72, .5), (76, .5), (79, 1), (77, .5), (74, .5), (71, 1), (72, .5), (76, .5), (79, .5), (83, .5), (84, 1.4)], kazoo, .3)
for n in (48, 60, 64, 67, 72): put(2550, pluck(n, 1.3, .8), .4)
put(2550, tuba(36, .5), .5); put(2550, xylo(84, .8), .5); put(2572, bubble(300, 1300), .4)

save("socks")
