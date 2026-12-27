"""Score for EATEN: six gulps, each a step lower, for ever. Run: python sound/eaten.py"""
from loop import *
N = 240; put = ring(N)
for i in range(6):
    a, n = i * 40, (57, 55, 53, 52, 50, 48)[i]
    for q in range(8): put(a + q * 5, pluck(n + (0, 7, 12, 16 if i % 2 else 15, 12, 7, 19, 12)[q], .5, .5), .5, (-.4, .4)[q % 2])
    for s in (0, 20): put(a + s + 9, thump(240, 50, .16), 1.2); put(a + s + 9, bubble(700, 160, .12), 1.1); put(a + s + 12, snap(), .7); put(a + s, swish(.25), .5)
    x = t(1.6); put(a, low(((x * hz(n - 12)) % 1 - .5) + ((x * hz(n - 5) * 1.003) % 1 - .5), 500) * np.sin(np.pi * x / 1.6), .7); put(a, thump(110, 34, .3), 1.0)
    [put(a + 14 + b * 5, bubble(500 + b * 220, 1100 + b * 260, .05), .35, .3) for b in range(4)]
save("eaten", .01)
