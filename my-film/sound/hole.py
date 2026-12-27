"""Score for HOLE: four ways to fall. Screams, then jazz, then tea, then snoring. Run: python sound/hole.py"""
from loop import *
N = 320; put = ring(N); root = (45, 43, 48, 41)
for n in range(8):
    o, m = n * 40, n // 2; put(o, swish(.35), .8); put(o, bubble(900, 300, .14), .6); put(o + 1, thump(150, 50, .16), .8)
    if m == 0: put(o + 4, whistle(93, 1.1, 70), .5); put(o + 4, whistle(92.4, 1.1, 69), .3)
    for i in range(4):
        put(o + i * 10, pluck(root[m] + (0, 7, 10, 12)[i] , .35, .7), .9); put(o + i * 10 + 5, snap() if m else tick(), .5)
    if m == 1: play(o + 4, [(69, .16), (67, .16), (64, .3)], lambda q, d: square(q, d), .28); put(o + 26, high(low(rng.normal(size=int(.12 * SR)), 6000), 2000) * np.exp(-t(.12) * 25), .9)
    if m == 2: play(o + 4, [(72, .16), (76, .16), (79, .16), (84, .4)], lambda q, d: xylo(q, d + .3), .6); put(o + 24, clank(), .25)
    if m == 3: put(o + 4, low(rng.normal(size=int(.55 * SR)), 420) * np.sin(np.pi * t(.55) / .55) * (1 + .6 * np.sin(2 * np.pi * 28 * t(.55))), 1.6); put(o + 24, whistle(76, .45, 84), .25)
save("hole", .01)
