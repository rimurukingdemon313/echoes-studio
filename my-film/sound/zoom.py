"""Score for ZOOM: eight worlds, each a step up the same rising loop, ending where it began. No words. Run: python sound/zoom.py"""
from mini import *

STEP, N = 66, 66 * 8; song(N)
ROOT = (60, 62, 64, 65, 67, 69, 71, 72); ARP = (0, 7, 12, 16, 19, 16, 12, 7)
HOW = [lambda n: xylo(n + 12, .5), lambda n: xylo(n + 12, .4), lambda n: reedy(n, .2), lambda n: bubble(hz(n), hz(n) * 1.25, .16), lambda n: pluck(n, .6, .5), lambda n: whistle(n, .22, n - 2) * .6, lambda n: pluck(n, .5, .2), lambda n: brass(n - 12, .2, 0, .3)]
for i in range(8):
    a, r = STEP * i, ROOT[i] - 5
    for k in range(8): put(a + k * 8.25, HOW[(i + 1) % 8](r + ARP[k]), .55, (-1) ** k * .3)
    for k in range(4): put(a + k * 16.5, tuba(r - 24 + (0, 0, 7, 5)[k], .3), .6); put(a + k * 16.5, thump(120, 46, .2), .7); put(a + 8.25 + k * 16.5, tick(), .4); put(a + 8.25 + k * 16.5, snap(), .3)
    m = a + STEP * .5; put(m - 14, high(swish(.7), 500), .55); drop(m, .9); put(m, xylo(r + 24, .9), .35)
for i, at in ((2, 1.4), (4, 3.5), (6, 6.0)): put(STEP * at, bubble(400, 900, .15), .4)
put(STEP * 3.9, brass(38, .9, -4, .9), .7); put(STEP * 6.8, brass(45, .7, 3, 1.0), .7); save("zoom", 0.03)
