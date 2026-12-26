"""Score for WIFI: a computer game, then candlelight. Run: python sound/wifi.py"""
from mini import *

z = Story("wifi"); s, w = z.s, z.w
chip = lambda n, d=.12: square(n, d, .25)
def game(a, b, v=1.0): bars(a, b, [57, 53, 60, 55], 7.5, lambda at, r, n: put(at, chip(r + (0, 12, 7, 12, 4, 12, 7, 16)[n % 8]), .13 * v)); bars(a, b, [0], 15, lambda at, r, n: put(at, (thump(140, 48, .14), snare())[n % 2], .6 * v))
d = w(0, "dies"); game(0, d); [put(d + i * 3, chip(72 - i * 3, .14), .2) for i in range(10)]; put(d + 30, thump(90, 35, .5), .9)
for i, q in enumerate(np.arange(s[1], s[2], 15)): put(q, pluck((45, 48, 44, 47)[i % 4], .4, .3), .36)
for i in range(3): put(s[1] + 6 + i * 3, whistle(60 + i * 3, .8, 66 + i * 3), .07)
for i in range(3): put(w(1, "strange") + i * 6, thump(100, 60, .12), .7)
put(s[2] + 2, brass(66, .2, 3), .4); put(w(2, "brother"), brass(62, .2, 3), .4); put(w(2, "since"), brass(59, .45, -3), .4)
gt = lambda n, d=1.1: pluck(n, d, .4)
def waltz(a, b, v=1.0): bars(a, b, [48, 53, 55, 48], 15, lambda at, r, n: (put(at, gt(r), .5 * v) if n % 4 == 0 else [put(at, gt(r + 12 + q, .6), .17 * v) for q in (0, 4, 7)]))
waltz(s[3], w(3, "he")); play(s[3], [(76, 1.5), (74, .5), (72, 1), (67, 1), (69, 1.5), (72, .5), (77, 2)], lambda n, d: whistle(n, d * .48), .16)
put(w(3, "he") - 2, boing(), .5); ding(w(3, "he") + 14, .35)
waltz(s[4], s[5], 1.1); play(s[4], [(79, 1), (76, 1), (72, 1), (76, 1), (77, 1), (81, 1), (79, 2)], xylo, .32); [put(s[4] + 6 + i * 9, bubble(500 + 90 * (i % 4), 900, .07), .2, np.sin(i)) for i in range(12)]
put(s[5] + 8, tuba(34, .9), .5); put(s[6] - 16, chip(84, .1), .2)
b = s[6]; [put(b + i * 3, chip(60 + i * 4, .12), .22) for i in range(8)]; game(b + 4, s[7], 1.2); put(b + 16, swish(.4), .7, -.6); put(b + 18, swish(.4), .7, .6)
play(s[7] + 4, [(76, 1.5), (74, .5), (72, 1), (67, 1)], lambda n, d: whistle(n, d * .5), .12)
q = w(8, "off"); [put(a, pluck(n, .5, .4), .32) for a, n in zip(np.arange(s[8], q, 15), (45, 48, 52, 51, 45, 48, 52, 51))]; put(q, tick(), .9); ding(q + 8, .5); play(q + 15, [(72, .5), (76, .5), (79, 1)], gt, .4); z.end()
