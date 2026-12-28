"""Score for DOMINO: twenty-nine clacks, each one deeper and louder, and the sea. Run: python sound/domino.py"""
from loop import *
N, STEP, T0, DN = 510, 12.5, 26, 29; TIP = T0 + STEP * (DN - 1); put = ring(N)
put(4, whistle(80, .5, 86), .22); put(T0 - 1, bubble(900, 1500, .07), .8)
for i in range(DN):
    a = T0 + i * STEP; u = i / (DN - 1); put(a, thump(700 - 560 * u ** .5, 260 - 228 * u ** .5, .07 + .5 * u * u), .9 + 1.3 * u); x = t(.05); put(a, high(rng.normal(size=len(x)), 2600 - 1900 * u) * np.exp(-x * (90 - 50 * u)) * .5, .9)
    m = 45 + (0, 3, 7, 10, 12, 10, 7, 3)[i % 8] + (i // 8) * 2; put(a, pluck(m, .3, .6), .8); put(a + STEP / 2, pluck(m + 12, .2, .6), .5); put(a + STEP / 2, tick(), .4 + .4 * u)
    if i > 7: put(a, tuba(m - 12, .2), .3 + .7 * u)
    if i > 14: put(a + STEP / 2, snare(.06), .2 + .5 * u); put(a, brass(m + 12, .22), .2 + .4 * u)
def noise(a, b, lo, hi, v): x = t((b - a) / 30); put(a, high(low(rng.normal(size=len(x)), hi), lo) * np.clip(x * 6, 0, 1) * np.clip((x[-1] - x) * 3, 0, 1), v)
h = TIP + 26; put(TIP + 2, whistle(84, .8, 50), .3); put(h, thump(110, 20, 1.2), 2.6); put(h, crash(1.4), .6); noise(h, 480, 80, 2200, 1.3); play(h + 20, [(69, .12), (73, .12), (76, .12), (81, .7)], brass, .9); noise(478, 508, 300, 3000, .7)
save("domino", .01)
