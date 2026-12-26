"""Score for RABBITS: a proud march, overrun. Run: python sound/rabbits.py"""
from mini import *

z = Story("rabbits"); s, w = z.s, z.w
def march(a, b, r=(43, 48, 50, 43), v=1.0):
    bars(a, b, r, 15, lambda at, q, n: put(at, tuba(q - (0, 5)[n % 2], .3), .7 * v)); bars(a, b, [0], 7.5, lambda at, q, n: put(at, snare(), (.34, .12, .22, .2)[n % 4] * v))
def gallop(a, b, v=1.0, r=(43, 44, 45, 46)):
    bars(a, b, r, 7.5, lambda at, q, n: put(at, tuba(q - (0, 5)[n % 2], .14), .65 * v)); bars(a, b, [0], 5, lambda at, q, n: put(at, thump(210 - 40 * (n % 3), 90, .06), (.6, .3, .4)[n % 3] * v, np.sin(n) * .5)); bars(a, b, [0], 15, lambda at, q, n: put(at + 7.5, snare(), .4 * v))
br = lambda n, d=.3: brass(n, d); fl = lambda n, d=.2: whistle(n + 12, d * .5)
march(0, s[2]); play(0, [(67, .75), (67, .25), (71, 1), (74, 1), (79, 1.5), (76, .5), (74, 2)], br, .45); put(w(0, "relax"), whistle(79, .8, 62), .18)
play(s[1], [(79, .5), (78, .5), (79, .5), (81, .5), (83, 1), (79, 1), (81, .5), (78, .5), (74, 1)], fl, .22); [put(w(1, "his") + i * 4, thump(230, 110, .08), .8, np.sin(i * 2) * .6) for i in range(9)]
o = w(2, "open"); [put(o + i * 4, clank(), .4) for i in range(3)]; q = w(2, "see"); [put(a, snare(), .06 + .012 * i) for i, a in enumerate(np.arange(o + 14, w(2, "run"), 3))]; ding(q, .3); gallop(w(2, "run"), s[3])
put(s[3], crash(1.2), .7); put(s[3], brass(43, 1.0, 0, .7), .8); gallop(s[3], s[4])
buzz = lambda: square(41, .35, .5)
put(w(4, "wild"), buzz(), .3); play(w(4, "farm"), [(67, .5), (71, .5), (74, 1)], xylo, .4); march(s[4], s[5], (43, 48), .5); [put(w(4, "bringing") + i * 7, high(clank(), 3200), .22) for i in range(4)]
gallop(s[5], s[6], 1.15, (43, 45, 47, 48)); play(s[5], [(79, .25), (81, .25), (83, .25), (81, .25), (79, .5), (74, .5), (79, .25), (81, .25), (83, .25), (86, .25), (83, 1)] * 2, fl, .24)
[put(s[5] + 5 + i * 11, boing(.35), .22, np.sin(i * 3) * .6) for i in range(7)]; put(w(5, "emperor"), brass(67, .6, 4, .3), .5)
put(s[6], low(thump(200, 60, .25), 900), 1.4); g = w(6, "get"); put(g, bubble(300, 900, .2), .6); [put(g + 16 + i * 9, tick(), .4) for i in range(3)]
march(s[7], s[8], (43, 48, 50, 43), .5); play(s[7], [(74, .5), (76, .5), (79, 1), (76, .5), (74, .5), (71, 2)], lambda n, d: pluck(n, .7, .6), .34); put(w(7, "napoleon"), tuba(31, .7), .6)
put(s[8] + 10, bubble(420, 1000, .14), .5); put(w(8, "why") + 8, br(67, .15), .4); put(w(8, "why") + 16, br(71, .15), .4); put(w(8, "why") + 24, br(79, .5), .5); put(w(8, "why") + 24, tuba(43, .5), .9); z.end()
