"""Score for WATCH: sneaking bass, three keys, and a small shock whenever somebody turns round. Run: python sound/watch.py"""
from loop import *
N = 300; put = ring(N)
for i in range(24):
    a = i * 12.5; k = i // 8; r = (45, 41, 43)[k]
    put(a, pluck(r + (0, 0, 7, 0, 10, 7, 12, 7)[i % 8], .4, .5), 1.0); put(a, thump(120, 44, .22), 1.1 if i % 2 == 0 else .5); put(a + 6.25, tick(), .45)
    if i % 2: put(a, snap(), .7)
    if i % 4 in (0, 3): put(a + 6.25, xylo(r + 36 + (0, 0, 0, 3)[i % 4], .3), .35, (-.4, .4)[i % 2])
for j in range(3):
    a = 50 + j * 100; put(a - 2, swish(.25), .8); put(a + 6, boing(.3), .7); play(a + 6, [(69 + (0, 3, 5)[j], .08), (75 + (0, 3, 5)[j], .3)], brass, .6)
    put(100 * j + 60, whistle(60, 1.3, 84), .16)
save("watch", .01)
