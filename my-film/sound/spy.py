"""Score for SPY: tiptoes, a clock that hurries, one meow. Run: python sound/spy.py"""
from loop import *
N, T = 390, 270; put = ring(N)
for i in range(36):
    a = i * 7.5; q = (45, 0, 48, 0, 51, 50, 48, 0, 45, 0, 43, 0, 44, 45, 0, 0)[i % 16]
    if q: put(a, pluck(q, .3, .7), .9); put(a, xylo(q + 36, .2), .25)
    if i % 4 == 2: put(a, snap(), .5)
    if i % 8 == 0: put(a, thump(110, 44, .2), .8)
at = 0
while at < T: put(at, tick(), .75); at += 15 if at < 135 else 7.5 if at < 225 else 3.75
put(T, brass(57, .7, 0, 1), .9); put(T, crash(.7), .5); put(T, thump(140, 40, .3), 1.2)
x = t(.75); f = 520 + 420 * np.sin(np.pi * np.clip(x / .75, 0, 1) ** .7); v = np.sin(2 * np.pi * np.cumsum(f) / SR); put(T + 9, low(np.tanh(3 * v) + .5 * np.tanh(2 * np.sin(4 * np.pi * np.cumsum(f) / SR)), 2600) * np.sin(np.pi * x / .75) ** .6 * .5, 1.1)
[put(T + 15 + i * 7.5, snare(.06), .4) for i in range(10)]; [put(T + 15 + i * 15, boing(.2), .4, (-.4, .4)[i % 2]) for i in range(5)]; [put(T + 15 + i * 7.5, pluck((57, 60, 64, 69, 64, 60, 57, 64, 69, 72)[i], .3), .6) for i in range(10)]; put(368, swish(.4), .8); save("spy", .01)
