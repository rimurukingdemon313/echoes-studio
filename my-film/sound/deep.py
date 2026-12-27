"""Score for DEEP: twelve rings, a warm falling arpeggio. Run: python sound/deep.py"""
from loop import *
N = 240; put = ring(N)
def pad(ns, d): x = t(d); return low(sum(((x * hz(n) * q) % 1 - .5) for n in ns for q in (.997, 1.004)), 1100) * np.sin(np.pi * x / d) ** .5 * .13
for i, c in enumerate(((45, 57, 60, 64), (41, 57, 60, 65), (48, 55, 60, 64), (43, 55, 59, 62))): put(i * 60, pad(c, 2.4), 1.3); put(i * 60, tuba(c[0] - 12, .8), .6)
for i in range(48): c = ((57, 60, 64, 69), (53, 57, 60, 65), (55, 60, 64, 67), (55, 59, 62, 67))[i // 12]; put(i * 5, pluck(c[(i * 3) % 4] + 12 * (1 + i % 2), .6, .7), .45, (-1) ** i * .5)
for i in range(12): put(i * 20, thump(95, 40, .3), 1.0); put(i * 20 + 10, tick(), .5); put(i * 20, bubble(900 - i * 40, 380, .2), .25)
save("deep", .01)
