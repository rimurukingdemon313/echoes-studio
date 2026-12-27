"""Score for SHEEP: ten steps up a scale, one bark. Run: python sound/sheep.py"""
from loop import *
N, S = 600, 54; put = ring(N)
def bark(p=300, d=.2): x = t(d); return low(np.sign(np.sin(2 * np.pi * np.cumsum(p * (1 + .7 * np.exp(-x * 30))) / SR)) * np.exp(-x * 14), 1800) * .6
for i in range(10):
    a, n = i * S, (60, 62, 64, 65, 67, 69, 71, 72, 74, 76)[i]
    for q in range(4): put(a + q * 13.5, pluck((48, 55, 52, 55)[q] + (0, 0, 5, 5, 0, 0, 7, 7, 5, 7)[i], .6, .5), .6); put(a + 6.75 + q * 13.5, tick(), .25)
    put(a, xylo(n + 12, .8), .8); put(a, bubble(300 + i * 60, 900 + i * 80, .14), .7); put(a, thump(130, 48, .22), .9)
    if i < 9: put(a + 27, xylo(n + 19, .3), .3); put(a + 40, xylo(n + 16, .3), .25)
for i in range(4): put(500 + i * 10, bark(310 - i % 2 * 40), 1.5)
put(566, whistle(72, .9, 84), .35); save("sheep", .01)
