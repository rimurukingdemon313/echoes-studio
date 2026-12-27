"""Score for CHIP: a clock running out over a chase. Run: python sound/chip.py"""
from mini import *

z = Story("chip"); s, w = z.s, z.w; N = s[-1]
def chase(a, b, r, v=1.0):
    walk(a, b, r, lambda n: tuba(n - 12, .16), .75 * v, (0, 0, 7, 0), 7.5); bars(a, b, r, 15, lambda at, q, n: put(at, thump(150, 45, .2), .9 * v)); bars(a + 7.5, b, r, 15, lambda at, q, n: put(at, snare(), .42 * v)); bars(a, b, r, 3.75, lambda at, q, n: put(at, tick(), .22 * v, .3))
for i in range(20): put(i * N / 20, square(96 if i % 2 else 91, .05), .16 + .012 * i); put(i * N / 20, tick(), .5)
f = w(1, "forty", 1); now = w(1, "now")
chase(0, s[1], (45, 46)); put(0, brass(57, .5, 4, .5), .45); put(w(0, "twenty"), crash(.8), .4); drop(w(0, "twenty"), .9)
chase(s[1], now - 4, (45, 48, 50, 52)); drop(f, 1.3); play(f, [(69, .3), (72, .3), (76, .8)], brass, .5)
for i in range(8): put(s[1] + i * 7, bubble(500 + i * 90, 900 + i * 110, .08), .3, (-1) ** i * .5)
put(now, whistle(84, .5, 72), .2); sad(w(1, "me"), .4)
h = w(2, "hand") - 5; put(s[2], tuba(33, .9), .7); put(h, high(swish(.35), 600), .8); drop(h + 8, 1.4); put(h + 8, brass(44, .8, -2, .8), .7)
for i in np.arange(s[3], s[4], 15): put(i, thump(85, 40, .25), .9); put(i + 5, thump(80, 38, .2), .6)
walk(s[3], s[4], (57, 58), lambda n: pluck(n, .2, .4), .4, (0, 1, 0, 1), 7.5)
L, W = w(4, "leaving", 1) - 3, w(4, "win") - 3
put(w(4, "leaving") - 4, whistle(60, .9, 79), .2); chase(L, W, (57, 57)); drop(W, 1.4); play(W, [(72, .25), (72, .25), (72, .25), (77, .5), (76, .25), (79, 1.2)], brass, .55); cheer(W, 1.8, .45); chase(W, s[5] + (s[6] - s[5]) * .55, (53, 53, 55, 57))
put(s[5] + (s[6] - s[5]) * .4, whistle(86, 1.3, 62), .24); put(s[6], boing(.8), .5)
walk(s[6] + 6, N - 27, (45, 44), lambda n: pluck(n, .3, .3), .55, (0, 1, 0, 1), 7.5); put(N - 27, whistle(92, .75, 58), .32); put(N - 8, clank(), 1.0); drop(N - 8, 1.5); put(N - 7, high(low(rng.normal(size=int(.25 * SR)), 4200), 700) * np.exp(-t(.25) * 14), 1.1); z.end(.12)
