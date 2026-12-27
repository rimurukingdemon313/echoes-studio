"""Score for MAGNET: a romance interrupted by springs. Run: python sound/magnet.py"""
from mini import *

z = Story("magnet"); s, w = z.s, z.w
def bossa(a, b, r, v=1.0, step=7.5): walk(a, b, r, lambda n: tuba(n - 12, .22), .75 * v, (0, 0, 7, 7), step * 2); walk(a, b, r, lambda n: pluck(n + 12, .3, .5), .5 * v, (0, 4, 7, 12, 7, 4), step); bars(a, b, r, step * 2, lambda at, q, n: put(at, tick(), .5 * v)); bars(a + step, b, r, step * 4, lambda at, q, n: put(at, snap(), .5 * v))
bossa(0, s[1], (60, 60, 57, 62)); l = w(0, "but") - 4; put(l, whistle(60, (s[1] - l) / 30, 78), .16)
def boing_(q, i=0): put(q, boing(.55), 1.0); put(q, whistle(60 + i * 4, .45, 90 + i * 2), .25); put(q, thump(160, 50, .3), 1.0); put(q, bubble(300, 1200, .2), .5)
b0 = w(1, "boing") - 3; boing_(b0); bossa(b0 + 14, s[2], (62, 62), .8)
qs = [w(2, "boing", i) - 3 for i in range(3)]; bossa(s[2], qs[2], (60, 62, 64, 65), 1.0, 6); [boing_(q, i + 1) for i, q in enumerate(qs)]; play(w(2, "sings") - 4, [(79, .1), (83, .1), (86, .2)], reedy, .3)
for i, at in enumerate(np.arange(s[3], s[4], 16)): put(at, reedy((57, 55, 53, 52)[i % 4], .55), .3); put(at + 4, bubble(900, 700, .05), .3)
walk(s[4], s[5], (57, 58, 59, 60), lambda n: pluck(n, .22, .5), .6, (0, 1, 3, 1), 7); put(w(4, "moving") - 5, whistle(57, .8, 69), .2)
for i, at in enumerate(np.arange(s[5], s[6], 4)): put(at, snare(), .3 + .04 * i); put(at, tuba(40 + i, .12), .6)
put(s[5], whistle(60, (s[6] - s[5]) / 30, 96), .3); put(s[6], clank(), 1.3); drop(s[6], 1.6); ding(s[6] + 4, .7); [put(s[6], brass(n, 1.0, 0, .9), .5) for n in (55, 60, 64)]
bossa(s[7], s[-1], (65, 65, 60, 67), 1.2); cheer(s[7], 1.5, .4); z.end(.5)
