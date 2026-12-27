"""Score for CATS: a sneaking bass that never lands. Run: python sound/cats.py"""
from loop import *
N = 300; put = ring(N)
def meow(p, d=.45): x = t(d); q = x / d; return low(np.sign(np.sin(2 * np.pi * np.cumsum(p * (1 + .45 * np.sin(np.pi * q ** .7))) / SR)), 2200) * np.sin(np.pi * q) * .3
for i in range(20):
    a = i * 15; put(a, tuba((33, 40, 36, 40, 38, 45, 41, 45, 40, 47)[i // 2] if i % 2 == 0 else 45, .3), .8); put(a + 7.5, snap(), .6); put(a, tick(), .3)
    put(a + 3.75 * (i % 3), xylo((69, 72, 76, 75, 72, 69, 74, 77, 81, 80)[i % 10], .25), .4)
    if i % 2 == 0: put(a, thump(110, 42, .22), .8)
for a, p in ((20, 520), (140, 440), (262, 600)): put(a, meow(p), .8)
put(76, boing(.4), .5); x = t(.16); put(84, low(np.sign(np.sin(2 * np.pi * 260 * x)) * np.exp(-x * 18), 1500), .8); save("cats", .01)
