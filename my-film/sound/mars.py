"""Score for MARS: one small tune in a lot of empty space. Run: python sound/mars.py"""
from mini import *

z = Story("mars"); s, w = z.s, z.w
pad = lambda n, d=3.0: (lambda x: sum(np.sin(2 * np.pi * hz(n) * q * x + q) for q in (1, 1.004, .996)) / 3 * np.clip(x, 0, 1) * np.clip(d - x, 0, 1))(t(d))
def space(a, b, v=1.0): bars(a, b, [50, 47, 43, 45], 60, lambda at, r, n: [put(at, pad(r + q), .085 * v, (i - 1) * .5) for i, q in enumerate((0, 7, 16))])
space(0, s[7]); bell = lambda n, d=1.4: xylo(n, max(d, 1.2))
play(6, [(78, 1), (81, 1), (86, 2), (85, 1), (81, 1), (78, 3)], bell, .26)
bars(s[1], s[2], [38, 35], 7.5, lambda at, r, n: put(at, thump(160 + 40 * (n % 2), 90, .05), .22)); play(s[1], [(74, .5), (78, .5), (81, 1), (79, .5), (78, .5), (74, 2)], bell, .26); ding(w(1, "one"), .3)
sad(w(2, "cake"), .22); put(w(2, "friends"), whistle(66, .8, 61), .09)
for i in range(9): put(w(2, "nearest") + i * 7, bell(74 + i * 2, .8), .11, i / 9)
k0 = w(3, "shake"); bars(k0, s[4], [0], 3, lambda at, r, n: put(at, high(low(rng.normal(size=int(.05 * SR)), 2400), 500), .22, (-1) ** n * .4)); [put(w(3, "sound") + i * 14, square(62 + (0, 4, 7)[i % 3], .3, .5), .11) for i in range(3)]
bars(s[4], s[5], [50, 55, 57, 50], 15, lambda at, r, n: put(at, pluck(r + (0, 7, 12, 16)[n % 4], .8, .4), .34)); put(w(4, "send"), whistle(74, 1.4, 93), .13); play(w(4, "song"), [(81, .5), (83, .5), (86, 1.5)], bell, .32)
h = w(5, "hums"); hum = lambda n, d=.5: (lambda x: (square(n - 12, d, .5)[:len(x)] * .35 + np.sin(2 * np.pi * hz(n) * (1 + .006 * np.sin(2 * np.pi * 6 * x)) * x)) * np.clip(x * 12, 0, 1) * np.clip((d - x) * 12, 0, 1))(t(d))
play(s[5], [(74, 1), (78, 1), (81, 2)], bell, .2)
at = h
for n, d in ((69, 1), (74, 1), (73, .5), (71, .5), (69, 2), (66, 1), (71, 1), (69, .5), (67, .5), (66, 2.5)):
    if at < s[6]: put(at, hum(n, d * .48), .12); at += d * 15
play(s[6], [(74, .5), (78, .5), (81, .5), (86, 1)], bell, .32); k1 = w(6, "cake"); put(k1, boing(), .35); ding(k1 + 14, .35); z.end()
