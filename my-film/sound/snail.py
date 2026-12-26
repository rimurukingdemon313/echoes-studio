"""Score for SNAIL: a stadium fanfare that loses patience. Run: python sound/snail.py"""
from mini import *

z = Story("snail"); s, w = z.s, z.w
def beat(a, b, v=1.0): bars(a, b, [0], 15, lambda at, r, n: (put(at, thump(140, 48, .2), v), put(at + 7.5, tick(), .5 * v), n % 2 and put(at, snare(), .7 * v)))
br = lambda n, d=.2: brass(n, d)
cheer(0, 2.2, .4); beat(0, s[1]); play(0, [(67, .5), (67, .25), (67, .25), (72, 1), (67, .5), (72, .5), (76, 2)], br, .5); walk(0, s[1], [36, 41, 43, 36], tuba, .6, (0, 0, 7, 0)); play(75, [(74, .5), (76, .5), (77, .5), (76, .5), (79, 2)], br, .42)
for i in range(40): put(s[1] + i * 3.2, snare(), .05 + i * .006)
for q, n in ((w(1, "three", 1), 72), (w(1, "two"), 72), (w(1, "one", 1), 72), (w(1, "go"), 84)): put(q, square(n, .25 if n < 80 else .8, .5), .25)
put(w(1, "go"), shot(), 1.2); cheer(w(1, "go"), 1.2, .45)
for i in range(7): put(s[2] + 6 + i * 8, high(bubble(4200, 4600, .035), 3000), .3, .5)
put(s[2] + 12, whistle(64, 1.3, 61), .07)
beat(s[3], s[4], 1.1); bars(s[3], s[4], [43, 46, 48, 50], 7.5, lambda at, r, n: put(at, square(r + (0, 12, 7, 12)[n % 4], .1, .3), .16)); cheer(s[3], 2, .3); put(w(3, "lead"), brass(67, .8, 2, .2), .5)
for i in range(60): put(s[4] + i * 1.8, tick(.03), .1 + .06 * (i % 3), np.sin(i * 7) * .8)
play(s[4], [(72, 1), (76, 1), (79, 1), (84, 2), (81, 1), (79, 1)], xylo, .34); walk(s[4], s[5], [48, 53], lambda n: pluck(n, 1, .3), .35)
play(s[5], [(67, 1), (64, 1), (60, 2), (65, 1), (62, 1), (59, 2)], lambda n, d=.4: whistle(n + 12, d * .9), .12); walk(s[5], s[6], [36, 41], tuba, .35, (0, 7), 30); run(w(5, "baby"), (84, 88, 91), xylo, .3, 5)
beat(s[6], s[7], 1.2); walk(s[6], s[7], [43, 45, 47, 48], tuba, .7, (0, 0, 0, 0), 7.5); g = w(6, "gary", 1); put(g, crash(1.6), .7); cheer(g, 2.4, .6); play(g, [(72, .5), (76, .5), (79, .5), (84, 2)], br, .55)
put(s[7], whistle(96, .5), .3); put(s[7] + 2, high(rng.normal(size=int(.5 * SR)), 4000) * np.exp(-t(.5) * 4), .1); sad(w(7, "everybody"), .5); put(s[8] - 14, thump(120, 50, .3), .9); z.end()
