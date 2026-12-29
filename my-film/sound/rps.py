"""Score for RPS: three rounds of a fight that never ends. Run: python sound/rps.py"""
from loop import *
N, R = 360, 120; put = ring(N, 24)
for n in range(3):
    o, root = n * R, (45, 48, 43)[n]
    for i in range(16):
        a = o + i * 7.5; put(a, tick(), .35 if i % 2 else .2)
        if i % 2 == 0: put(a, tuba(root - 9 + (0, 0, 3, 5, 7, 5, 3, 0)[i // 2], .25), .9)
        if i % 4 == 0: put(a, thump(140, 42, .22), 1.0)
        if i % 4 == 2: put(a, snare(), .6)
        put(a, square(root + 24 + (0, 3, 7, 12, 10, 7, 3, 7)[i % 8], .12), .2)
    put(o + 12, whistle(60, .5, 76), .3); put(o + 30, thump((200, 160, 110)[n - 1], 50, .2), 1.3); play(o + 32, [(root + 12, .1), (root + 15, .1), (root + 19, .25)], brass, .7)
    put(o + 42, swish(.3), 1.1); h = o + 52; put(h, thump(160, 30, .6), 2.0); put(h, crash(.8), .7)
    if n == 0: [put(h + i * 3, high(low(rng.normal(size=int(.09 * SR)), 6000), 1200) * np.exp(-t(.09) * 30), 1.0) for i in range(5)]; put(h + 20, whistle(84, .7, 60), .35)
    if n == 1: [put(h - 8 + i * 5, snap(), 1.2) for i in range(3)]; put(h + 2, high(low(rng.normal(size=int(.4 * SR)), 7000), 1500) * np.exp(-t(.4) * 7), .9)
    if n == 2: put(h, clank(), 1.3); put(h + 3, high(clank(), 1200), .7); put(h + 6, whistle(72, .7, 90), .35)
    play(o + 86, [(root + 19, .1), (root + 24, .1), (root + 28, .3)], lambda q, d: xylo(q + 12, d + .2), .7); put(o + 86, bubble(400, 1200, .12), .8); put(o + 104, thump(170, 60, .12), .8)
save("rps", .01)
