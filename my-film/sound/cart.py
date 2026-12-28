"""Score for CART: supermarket music with one squeaky wheel, then a waltz to the moon. Run: python sound/cart.py"""
from mini import *
def beat(a, b, st=15, v=1.0): bars(a, b, (0,), st, lambda at, r, n: (put(at, thump(140, 44, .18), 1.1 * v), put(at + st / 2, tick(), .5 * v), put(at, snare(.09), .5 * v) if n % 2 else None))
def boom(at, v=1.0): put(at, thump(150, 26, .8), 1.8 * v); put(at, crash(1.0), .5 * v)
def noise(a, b, hi, v): x = t((b - a) / 30 + .2); put(a, low(rng.normal(size=len(x)), hi) * np.clip(x * 5, 0, 1) * np.clip((x[-1] - x) * 5, 0, 1), v)
def oompah(a, b, roots, v=.9): walk(a, b, roots, lambda n: tuba(n - 12, .3), v); chop(a, b, roots, lambda n: pluck(n, .2, .6), .42 * v)

z = Story("cart"); s, w = z.s, z.w
def muzak(a, b, v=.7): bars(a, b, (60, 57, 62, 55), 15, lambda at, r, n: put(at, low(pluck(r + (12, 16, 19, 16)[n % 4], .6, .5), 2500), v)); bars(a, b, (60, 57, 62, 55), 30, lambda at, r, n: put(at, tuba(r - 24, .4), .7 * v))
def squeak(a, b, st=9): [put(at, whistle(92 + (n % 2) * 3, .1, 95 + (n % 2) * 3), .2) for n, at in enumerate(np.arange(a, b, st))]
muzak(0, s[3]); squeak(2, s[1]); l = w(0, "left") - 6; put(l, whistle(74, .4, 88), .3); put(l, swish(.4), .8)
for i in range(3):
    q = w(1, "left", i) - 4; put(q, swish(.4), 1.3); put(q, whistle(70 + i * 5, .4, 86 + i * 4), .4); put(q + 14, thump(130, 50, .25), 1.2 + i * .5); put(q + 14, crash(.5), .25 + i * .2); squeak(q, q + 14, 3)
put(w(2, "nobody"), brass(57, .6, -2, .3), .4); [put(w(2, "what") + i * 8, xylo(n, .7), .55) for i, n in enumerate((76, 79, 83))]
[put(s[3] + 4 + i * 9, pluck((57, 60, 64, 69)[i % 4], .4, .5), .8) for i in range(5)]; d = w(3, "door") - 8; put(d, low(brass(38, .8, 5, 3), 600), .6); [put(d + 10 + i * 4, xylo(n, 1.0), .5) for i, n in enumerate((81, 85, 88, 93))]
for n, at in enumerate(np.arange(s[4], s[5] - 4, 10)): r = (57, 62, 64)[int(n // 3) % 3]; put(at, tuba(r - 12, .3) if n % 3 == 0 else pluck(r + 12, .25, .6), 1.0); put(at, xylo((81, 85, 88, 90, 88, 85, 83, 88, 92)[n % 9], .9), .7)
[put(w(4, "left", i) - 4, swish(.4), 1.0) for i in range(3)]; squeak(s[4], s[5], 10)
muzak(s[5], s[6], .8); put(s[5], thump(120, 50, .2), 1.4); sad(s[5] + 20, .4); m = w(6, "moon") - 6; [put(s[6] + 2 + i * 9, xylo(n, 1.2), .65) for i, n in enumerate((81, 85, 88, 90, 88, 93))]; [put(m + i, pluck(n, 1.2, .4), .6) for i, n in enumerate((57, 64, 69, 73))]; z.end(.8)
