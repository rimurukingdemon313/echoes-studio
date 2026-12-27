"""Score for CHASE: a gallop that never arrives; roar, clank and cluck take turns. Run: python sound/chase.py"""
from loop import *
N = 240; put = ring(N); R = (45, 45, 41, 43)
for i in range(32):
    a, n = i * 7.5, R[i // 8]
    put(a, pluck(n + 24 + (0, 7, 12, 15, 12, 7, 3, 7)[i % 8], .3), .55); put(a, tick(), .4 if i % 2 else .2)
    if i % 4 != 1: put(a, tuba(n - 9 + (0, 0, 7, 12)[i % 4], .2), .75)
    if i % 4 == 0: put(a, thump(140, 42, .22), 1.0)
    if i % 4 == 2: put(a, snare(), .6)
[put(8 * 7.5 * b, brass(R[b] + 12, .5, 0, .8), .5) for b in range(4)]
for i in range(40): put(i * 6, thump(320 if i % 2 else 260, 170, .04), .35, (-.4, .4)[i % 2])
def cluck(p=700): x = t(.09); return np.sign(np.sin(2 * np.pi * np.cumsum(p * (1 + .8 * np.sin(np.pi * x / .09))) / SR)) * np.exp(-x * 22) * .3
for a in (22, 30, 38, 142, 150, 158, 164): put(a, low(cluck(650 + a % 5 * 50), 3500), 1.0, .3)
for a in (75, 195): put(a, high(clank(), 1200), .5); put(a + 5, high(clank(), 1500), .35)
x = t(.8); g = low(np.sign(np.sin(2 * np.pi * np.cumsum(95 - 35 * x + 16 * np.sin(2 * np.pi * 27 * x)) / SR)) * np.sin(np.pi * x / .8), 900) * .6
put(100, g, .9); put(222, g, .9); save("chase", .01)
