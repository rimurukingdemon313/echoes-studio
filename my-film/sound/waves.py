"""Score for WAVES: slow water and a lullaby. Run: python sound/waves.py"""
from loop import *
N = 300; put = ring(N)
def sea(d): x = t(d); return low(rng.normal(size=len(x)), 700) * np.sin(np.pi * x / d) ** 2
for i in range(3): put(i * 100, sea(4.6), .9, (-1) ** i * .4)
for i, (r, m) in enumerate(((48, 4), (45, 3), (41, 4), (43, 4))):
    for q in range(6): put(i * 75 + q * 12.5, pluck(r + (0, 7, 12, 12 + m, 12, 7)[q], 1.3, .35), .6)
for a, n in ((0, 76), (25, 79), (37.5, 76), (75, 72), (100, 76), (112.5, 74), (150, 69), (175, 72), (187.5, 77), (225, 74), (250, 71), (275, 67)): put(a, xylo(n, 1.2), .5); put(a + 12, xylo(n, .8), .12)
for a in (60, 210): x = t(.13); put(a, low(np.sign(np.sin(2 * np.pi * 330 * x)) * np.exp(-x * 14), 1600), .35); put(a + 6, low(np.sign(np.sin(2 * np.pi * 300 * x)) * np.exp(-x * 14), 1600), .3)
save("waves", .01)
