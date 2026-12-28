"""Score for STARE: ten slow heartbeats, a held breath, and a chord that lights up. Run: python sound/stare.py"""
from loop import *
N, G0, G1 = 540, 15, 315; put = ring(N)
put(0, thump(120, 40, .3), 1.4); put(0, brass(45, .8, 0, .6), .4)
for i in range(10):
    a = G0 + i * 30; v = .8 + i * .07; put(a, thump(76, 36, .22), 1.5 * v); put(a + 7, thump(66, 34, .2), 1.0 * v); put(a, tick(), .5 + i * .06); put(a + 15, tick(), .3 + i * .05)
    if i > 6: put(a + 7.5, tick(), .5); put(a + 22.5, tick(), .5)
    put(a, pluck((45, 45, 48, 48, 50, 50, 52, 52, 53, 54)[i], 1.1, .4), .8); put(a + 15, xylo((69, 72, 76, 74, 77, 74, 79, 76, 80, 81)[i], .8), .3)
put(G1 - 24, high(swish(.8), 800), .8); put(G1, thump(130, 26, .9), 2.0); put(G1, crash(1.2), .35)
for i, n in enumerate((57, 64, 69, 73, 76)): put(G1 + i, brass(n, 2.4, 0, 1.0), .32)
for i, n in enumerate((81, 85, 88, 93, 97, 93, 88, 85, 86, 90, 93, 98, 93, 90)): put(G1 + 12 + i * 10, xylo(n, 1.2), .55)
q = G1 + 146; put(q, thump(300, 150, .08), 1.8); put(q, boing(.35), .5); [put(q + 26 + i * 4, xylo(n, 1.0), .5) for i, n in enumerate((76, 81, 85, 88))]
bars(q, N - 6, (57, 62), 7.5, lambda at, r, n: (put(at, pluck(r + (0, 7, 12, 7)[n % 4], .2, .6), .8), put(at, thump(140, 50, .12), .8) if n % 2 == 0 else None))
save("stare", .01)
