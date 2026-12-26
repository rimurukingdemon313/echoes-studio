"""Score for CATCOURT: a harpsichord minuet with claws. Run: python sound/catcourt.py"""
from mini import *

z = Story("catcourt"); s, w = z.s, z.w
cemb = lambda n, d=.4: pluck(n, max(d, .3), .95)
for i in (1, 17, 33): put(i, clank(), .55); put(i, thump(260, 90, .12), 1.2)
def minuet(a, b, v=1.0):
    walk(a, b, [38, 45, 43, 45], lambda n: cemb(n, .5), .5 * v, (0, 12, 7, 12)); chop(a, b, [50, 57, 55, 57], cemb, .13 * v)
minuet(45, s[2]); play(45, [(74, .5), (73, .5), (74, .5), (76, .5), (77, 1), (74, 1), (76, .5), (73, .5), (69, 1)], cemb, .3)
put(w(0, "glass"), high(clank(), 2500), .7); put(w(0, "glass") + 3, xylo(96, .3), .3)
put(w(1, "push"), brass(50, .6, 0, .2), .6)
for i in range(4): put(s[2] + 8 + i * 15, tick(), .5); 
put(s[2] + 30, tuba(33, .8), .6)
def tv(a, b): bars(a, b, [60, 65], 7.5, lambda at, r, n: put(at, square(r + (12, 0, 7, 4)[n % 4], .09, .25), .1))
tv(s[3], s[4])
for i in range(int((s[4] - s[3]) / 60) + 1): put(min(s[3] + i * 60 + 43, s[5]), high(clank(), 2200), .45)
minuet(s[4], w(4, "then"), .7)
for i, q in enumerate(np.arange(w(4, "then"), s[5], 7.5)): put(q, cemb(62 + i % 2, .2), .16 + i * .012)
for i, q in enumerate(np.arange(s[5], s[6] - 4, 6)): put(q, pluck(50 + i * .7, .25, .6), .16 + .012 * i); 
bars(s[5], s[6] - 6, [38], 15, lambda at, r, n: put(at, tuba(r + n * .5, .25), .6))
put(s[6] + 1, high(clank(), 1800), .9); put(s[6] + 2, thump(200, 60, .25), 1.1); put(s[6] + 6, bubble(500, 150, .3), .5)
for i in range(4): put(s[7] + i * 12, bubble(900 - i * 90, 1300, .06), .35)
minuet(s[7], s[8] - 12); put(w(7, "please") + 14, swish(.5), .7); ding(w(7, "please") + 32); put(s[8] - 14, cemb(38, .8), .8); put(s[8] - 14, cemb(74, .8), .4); z.end()
