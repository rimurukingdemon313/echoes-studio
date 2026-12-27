"""Score for PAINT: a rising scale that comes back to its own beginning, and a brush. Run: python sound/paint.py"""
from loop import *
N = 180; put = ring(N); C = ((57, 61, 64, 69), (54, 57, 61, 66), (50, 54, 57, 62), (52, 56, 59, 64))
for i in range(24):
    a = i * 7.5; c = C[i // 6]; put(a, xylo(c[(0, 1, 2, 3, 2, 1)[i % 6]] + 12, .4), .6, (-.3, .3)[i % 2])
    if i % 3 == 0: put(a, pluck(c[0] - 12, .6, .5), .9); put(a, thump(110, 46, .2), .6)
    if i % 3 == 2: put(a, tick(), .4)
for i in range(18):
    if not 8 <= i <= 12: put(i * 10, high(low(rng.normal(size=int(.16 * SR)), 5000), 1500) * np.sin(np.pi * t(.16) / .16), .35)
put(0, whistle(57, 6.0, 81), .14); put(86, square(76, .08), .3); put(92, square(83, .14), .3); save("paint", .01)
