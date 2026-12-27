"""Score for DANCE: 120 beats a minute; everybody gets two bars, then the old lady. No words. Run: python sound/dance.py"""
from mini import *
N = 660; song(N); B = 15; G = 60 * 7; IN = [lambda n: xylo(n + 12, .2), lambda n: reedy(n, .18), lambda n: square(n, .12) * .6, lambda n: whistle(n + 12, .2) * .5, lambda n: tuba(n, .2), lambda n: brass(n, .16, 0, .8) * .7, lambda n: brass(n - 12, .2, 0, 1.0)]
RI = [(0, 0, 7, 0, 10, 7, 12, 10), (12, 7, 3, 7, 12, 7, 15, 12), (0, 12, 0, 12, 3, 15, 5, 17), (7, 5, 3, 0, 3, 5, 7, 12), (0, 0, 0, 3, 0, 0, 5, 3), (12, 12, 10, 12, 7, 10, 12, 15), (0, 3, 5, 6, 7, 6, 5, 3)]; CH = (57, 53, 60, 55, 57, 53, 55)
def groove(a, b, r, v=1.0):
    bars(a, b, (r,), B, lambda at, q, n: put(at, thump(150, 44, .24), 1.2 * v)); bars(a + B, b, (r,), 2 * B, lambda at, q, n: (put(at, snare(), .7 * v), put(at, snap(), .6 * v))); bars(a + B / 2, b, (r,), B, lambda at, q, n: put(at, high(tick(), 4000), .7 * v))
    walk(a, b, (r,), lambda n: tuba(n - 24, .2), 1.0 * v, (0, 0, 12, 0, 0, 10, 7, 10), B / 2)
for i in range(7):
    a = i * 60; groove(a, a + 60, CH[i]); walk(a, a + 60, (CH[i],), IN[i], .6, RI[i], B / 2); put(a, swish(.2), .5); put(a + 32, xylo(79 + i * 2, .4), .8); put(a + 32, xylo(83 + i * 2, .4), .5)
drop(G, 1.1); [put(G + 8 + i * 15, high(clank(), 1800), .25) for i in range(3)]; [put(G + 14 + i * 14, tick(), .7) for i in range(3)]; [put(G + 46 + i * 2, snare(), .2 + i * .09) for i in range(7)]
a = G + 60; put(a, crash(1.0), .8); cheer(a, 2.0, .8)
for i, r in enumerate((57, 53, 60)): b = a + i * 60; groove(b, b + 60, r, 1.15); walk(b, b + 60, (r,), lambda n: brass(n, .2, 0, 1.0), .6, (0, 7, 12, 7, 15, 12, 10, 7), B / 2); walk(b, b + 60, (r,), IN[2], .5, (12, 24, 19, 24, 15, 27, 22, 24), B / 2)
play(a + 16, [(69, .1), (72, .1), (76, .1), (81, .5)], brass, .8); cheer(a + 60, 2.0, .7); save("dance", .05)
