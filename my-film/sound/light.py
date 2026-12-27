"""Score for LIGHT: a slow waltz in the dark, three looks, one silence, and a warm answer. Run: python sound/light.py"""
from loop import *
N, FIND, KISS = 420, 262, 318; put = ring(N); C = ((57, 64, 69, 72), (53, 60, 65, 69), (50, 57, 62, 65), (52, 59, 64, 68))
sea = low(rng.normal(size=int(14 * SR)), 500); put(0, sea * (.6 + .4 * np.sin(2 * np.pi * np.arange(len(sea)) / SR / 3.5)), .28)
for i in range(18):
    a = 6 + i * 14
    if 196 < a < FIND: continue
    if a >= KISS: break
    c = C[i // 3 % 4]; put(a, pluck(c[0] - 12 if i % 3 == 0 else c[1 + i % 3], .6, .4), .9 if i % 3 == 0 else .55)
for n, T in enumerate((44, 114, 184)): put(T - 34, swish(1.6), .3); [put(T - 2 + j * 4, xylo(q + (n == 1) * 5, .5), .55) for j, q in enumerate((76, 81, 84) if n < 2 else (72, 71))]
put(200, tuba(45, .9), .5); put(222, tuba(44, 1.0), .5)
[put(FIND + 6 + i * 8, bubble(500 + i * 120, 900 + i * 140, .14), .6) for i in range(5)]; put(FIND + 26, xylo(88, .6), .6)
play(KISS, [(69, .3), (73, .3), (76, .3), (81, .6), (80, .3), (76, .3), (73, .3), (69, .5)], lambda q, d: xylo(q, d + .4), .6)
for i in range(7): c = ((57, 61, 64), (54, 61, 66), (50, 57, 62), (52, 56, 64))[i // 2 % 4]; [put(KISS + i * 14 + j * 2, pluck(q, .7, .5), .5) for j, q in enumerate(c)]; put(KISS + i * 14, tuba(c[0] - 12, .4), .6); put(KISS + i * 14, thump(80, 44, .18), .7); put(KISS + i * 14 + 5, thump(70, 40, .16), .5)
save("light", .01)
