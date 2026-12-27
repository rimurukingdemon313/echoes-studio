"""Score for BATTERY: a bicycle chase inside a phone. Run: python sound/battery.py"""
from mini import *

z = Story("battery"); s, w = z.s, z.w
def ride(a, b, r, step=7.5, v=1.0):
    walk(a, b, r, lambda n: tuba(n - 12, .15), .75 * v, (0, 0, 12, 0, 7, 0, 10, 0), step); bars(a, b, r, step * 2, lambda at, q, n: put(at, thump(150, 45, .2), .9 * v)); bars(a + step, b, r, step * 2, lambda at, q, n: put(at, snare(), .5 * v)); bars(a, b, r, step / 2, lambda at, q, n: put(at, tick(), .25 * v, (-1) ** n * .4))
    walk(a, b, r, lambda n: square(n + 24, .09), .13 * v, (0, 3, 7, 12, 7, 3, 10, 7), step)
for i in range(3): put(w(0, "two") - 4 + i * 8, square(93, .12), .3); put(w(0, "two") - 4 + i * 8, square(88, .12), .25)
put(0, brass(45, .7, 0, .8), .6); drop(w(0, "two") - 4, 1.2); walk(6, s[1], (45, 45), lambda n: pluck(n, .3, .4), .5, (0, 1), 7.5)
put(s[1], high(swish(.45), 500), .8); ride(s[1] + 8, s[2], (45, 45, 48, 50), 7.5, .75); put(w(1, "gary") - 4, xylo(81, .6), .6); put(w(1, "gary"), xylo(88, .8), .6)
ride(s[2], s[3], (47, 47, 50, 52), 6); m = w(2, "mom") - 4; drop(m, 1.2)
for i in range(5): put(m + i * 4, xylo((88, 84)[i % 2], .15), .5)
ride(s[3], s[4], (49, 49, 52, 54), 5, 1.1); [put(s[3] + i * 12, whistle(76, .3, 88), .22) for i in range(int((s[4] - s[3]) // 12))]; put(w(3, "legs", 1) - 4, brass(40, .8, 4, 1.0), .8)
p = w(4, "plugs") - 4; put(s[4], thump(70, 35, .6), 1.0); put(p - 12, high(swish(.35), 700), .5); put(p, clank(), .8); drop(p, 1.4); play(p + 3, [(72, .15), (76, .15), (79, .15), (84, .8)], xylo, .7)
for n in (48, 55, 64, 72): put(p + 3, brass(n, (s[6] - p) / 30, 0, .3), .2)
bars(s[5], s[6], (72,), 7, lambda at, q, n: put(at, xylo(q + (0, 4, 7, 12, 16, 19, 24)[n % 7], .5), .35, (-1) ** n * .4))
ride(s[6], s[7], (60, 60, 65, 67), 6, .9); h = w(6, "hours") - 5; drop(h, 1.3); play(h, [(76, .2), (79, .2), (84, .8)], brass, .5); cheer(s[6], 1.6, .35)
g = w(7, "gary") + 2; sad(g + 6, .55); put(g + 8, square(69, .5), .16); put(g + 24, square(66, .5), .14); z.end(.3)
