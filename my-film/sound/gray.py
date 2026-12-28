"""Score for GRAY: a sly cat walks from the dark into the light and back. Run: python sound/gray.py"""
from loop import *
N = 450; put = ring(N)
def sly(a, b, v=1.0): bars(a, b, (50, 50, 55, 53), 10, lambda at, r, n: (put(at, pluck(r + (0, 7, 3, 10)[n % 4], .3, .5), 1.0 * v), put(at + 5, tick(), .5 * v), put(at, thump(120, 48, .12), .9 * v) if n % 2 == 0 else put(at, clap_(), .5 * v)))
def clap_(): x = t(.08); return high(low(rng.normal(size=len(x)), 3500), 900) * np.exp(-x * 45) * .8
sly(0, 196); [put(q, whistle(m, .28, m + 1), .22) for q, m in ((20, 74), (40, 77), (60, 74), (100, 81), (120, 77), (140, 74))]
put(160, swish(.5), .9); put(202, boing(.3), .6); play(202, [(65, .16), (71, .3)], brass, .7); [put(212 + i * 8, tick(), .7) for i in range(4)]
put(238, bubble(200, 1300, .9), .8); put(268, thump(170, 50, .2), 1.4); put(296, swish(.6), 1.0); put(312, crash(.9), .4); put(312, thump(190, 45, .3), 1.5); play(312, [(74, .1), (78, .1), (81, .1), (86, .5)], brass, .9)
sly(318, 440, 1.0); [put(330 + i * 10, xylo((86, 81, 78, 81, 86, 90)[i], .4), .5) for i in range(6)]; put(400, swish(.7), .7)
save("gray", .01)
