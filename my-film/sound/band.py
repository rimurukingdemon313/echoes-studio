"""BAND, our own little song: drum, bass, claps, bells, horn, and a hen who sings the tune. Run: python sound/band.py"""
from loop import *
N, BAR = 480, 48; put = ring(N); R = (45, 41, 48, 43)
def bawk(q, d=.16, bend=5):
    x = t(d); f = 440 * 2 ** ((q - 69 + bend * np.exp(-x * 26) + .35 * np.sin(2 * np.pi * 7 * x)) / 12); ph = 2 * np.pi * np.cumsum(f) / SR
    y = np.tanh(2.4 * (np.sin(ph) + .55 * np.sin(2 * ph + .4) + .4 * np.sin(3 * ph))); return y * np.minimum(1, x / .008) * np.minimum(1, (d - x) / .03) * .55
for b in range(10):
    if b == 5: continue
    o = b * BAR; r = R[b % 4]; full = b >= 6
    for i in range(4):
        a = o + i * 12; put(a, thump(130, 42, .24), 1.5 if full else 1.2)
        if b >= 1: [put(a + j, pluck(r + q, .26, .75), 1.0) for j, q in ((0, 0), (6, 12), (9, 7))]; put(a + 6, tuba(r, .12), .5)
        if b >= 2 and i % 2: put(a, snare(.12), .8); put(a, snap(), .9)
        if b >= 2: put(a + 6, tick(), .6)
        if b >= 3: [put(a + j * 6, xylo(r + 24 + (0, 7, 3, 10, 7, 12, 10, 7)[i * 2 + j], .25), .5) for j in range(2)]
        if full: put(a + 3, tick(), .35); put(a + 9, tick(), .45)
    if b >= 4: put(o, brass(r + 12, .3), .6); put(o + 18, brass(r + 15, .14), .55); put(o + 24, brass(r + 19, .4), .6)
    if 0 < b < 5: put(o - 5, whistle(86, .2, 62), .35); put(o + 7, thump(200, 60, .1), .9)
s = 5 * BAR; [put(s + 4 + i * 4, tick(), .8) for i in range(5)]; put(s + 32, xylo(96, .1), .4); put(s + 34, xylo(96, .1), .4)
for i, q in enumerate((69, 69, 76)): put(6 * BAR - 6 + i * 0, bawk(76, .2), .8) if i == 0 else None
put(6 * BAR, crash(1.2), .7); put(6 * BAR, thump(170, 28, .5), 1.6)
TUNE = ((0, 69), (6, 69), (12, 72), (18, 69), (24, 76), (30, 74), (36, 72), (42, 69)), ((0, 65), (6, 65), (12, 69), (18, 72), (24, 77), (36, 76), (42, 72)), ((0, 67), (6, 67), (12, 72), (18, 76), (24, 79), (30, 76), (36, 74), (42, 72)), ((0, 67), (6, 71), (12, 74), (18, 71), (24, 79), (36, 81))
for b, bar in enumerate(TUNE):
    for a, q in bar: put((6 + b) * BAR + a, bawk(q, .17 if a != 24 else .3), 1.0); put((6 + b) * BAR + a, square(q - 12, .1), .16)
save("band", .01)
