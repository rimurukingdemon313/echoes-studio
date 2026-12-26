"""Score for DINO: jungle drums, then a barn dance. Run: python sound/dino.py"""
from mini import *

z = Story("dino"); s, w = z.s, z.w
roar = lambda sec=1.1: (lambda x: low(rng.normal(size=len(x)), 700) * (1 + .7 * np.sin(2 * np.pi * 23 * x)) * np.clip(x * 9, 0, 1) * np.exp(-x * 2.2) * 2.2)(t(sec))
put(1, roar(), .8); drop(2)
def tribe(a, b, v=1.0):
    bars(a, b, [0], 7.5, lambda at, r, n: put(at, thump((150, 90, 110, 90, 190, 90, 120, 100)[n % 8], 52, .2), (.8, .25, .4, .25, .65, .25, .45, .3)[n % 8] * v, (n % 4 - 1.5) * .2))
tribe(30, s[1]); walk(30, s[1], [38, 38, 41], tuba, .6)
for i in range(3): put(s[1] + 8 + i * 14, bubble(900, 1500, .06), .35)
tribe(s[1], s[4], .6); play(s[1], [(74, .5), (77, .5), (74, .5), (72, 1.5)] * 1, xylo, .35)
for q in (w(2, "tries"), w(2, "tries", 1)): put(q, whistle(70, .4, 60), .22)
sad(w(2, "short"), .4); sad(w(3, "problem"), .4)
for i in range(16): put(s[4] + i * 11, xylo((86, 91, 93, 98)[(i * 3) % 4], .8), .14, np.sin(i) * .6)
put(s[4] + 4, whistle(98, 1.6, 86), .14); play(s[5], [(74, 1), (78, 1), (81, 2), (79, 1), (78, 1), (74, 2)], xylo, .3); walk(s[5], s[6], [50, 55], lambda n: pluck(n, 1.2, .3), .35, (0, 7, 12, 16))
n = s[7] - s[6]; put(s[6], whistle(46, n / 30, 92), .3)
for i in range(int(n / 5)): put(s[6] + i * 5, thump(80, 40, .16), .3 + .7 * i / (n / 5))
drop(s[7] - 2, 1.2)
oompah(s[7] + 8, s[8], [(67, 4), (72, 4)], .8)
for i in range(6): put(s[7] + 12 + i * 11, bubble(520, 900, .07), .3, .3)
for i in range(3): put(w(7, "still") + i * 6, bubble(700, 1300, .08), .4)
put(s[8] - 20, tuba(36, .5), 1.0); z.end()
