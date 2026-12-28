"""Score for MOLES: a marching band underground that turns into a stadium. Run: python sound/moles.py"""
from mini import *
def beat(a, b, st=15, v=1.0): bars(a, b, (0,), st, lambda at, r, n: (put(at, thump(140, 44, .18), 1.1 * v), put(at + st / 2, tick(), .5 * v), put(at, snare(.09), .5 * v) if n % 2 else None))
def boom(at, v=1.0): put(at, thump(150, 26, .8), 1.8 * v); put(at, crash(1.0), .5 * v)
def noise(a, b, hi, v): x = t((b - a) / 30 + .2); put(a, low(rng.normal(size=len(x)), hi) * np.clip(x * 5, 0, 1) * np.clip((x[-1] - x) * 5, 0, 1), v)
def oompah(a, b, roots, v=.9): walk(a, b, roots, lambda n: tuba(n - 12, .3), v); chop(a, b, roots, lambda n: pluck(n, .2, .6), .42 * v)

z = Story("moles"); s, w = z.s, z.w
oompah(0, s[2], (45, 50, 52, 45), 1.0); bars(0, s[2], (0,), 7.5, lambda at, r, n: put(at, snare(.05), .25 if n % 2 else .45)); d = w(0, "dig") - 5; [put(at, high(swish(.1), 900), 1.0) for at in np.arange(d, s[1], 8)]; put(d, boing(.2), .4)
[put(s[1] + 24 + i * 7, thump(260, 100, .1), 1.6) or put(s[1] + 24 + i * 7, xylo((88, 84, 91)[i], .4), .6) for i in range(3)]
n = w(2, "no") - 4; beat(s[2], s[3], 7.5, 1.0); [put(at, high(swish(.1), 900), .9) for at in np.arange(s[2], s[3], 6)]; put(w(2, "left") - 2, whistle(76, .2, 82), .35); put(n + 8, thump(90, 40, .3), 1.8); put(n, whistle(86, .3, 74), .4)
l = w(3, "light") - 5; [put(s[3] + i * 10, tick(), .9) for i in range(int((l - s[3]) // 10))]; [put(l + i * 3, xylo(n, 1.2), .6) for i, n in enumerate((72, 76, 79, 84, 88))]; put(l, brass(60, 1.0, 0, .6), .6)
[put(s[4] + 6 + i * 10, pluck((60, 63, 66)[i % 3], .3, .5), .9) for i in range(3)]
cheer(s[5], (s[6] - s[5]) / 30, .9); noise(s[5], s[6], 1200, .5); g = w(6, "goal") - 5; noise(s[6], g, 1200, .6); [put(at, thump(130, 55, .15), 1.0) for at in np.arange(s[6], g, 7)]; [put(s[6] + (g - 4 - s[6]) * q, thump(220, 90, .09), 1.7) for q in (.02, .5, .98)]
boom(g, 1.5); cheer(g, 2.6, 2.0); [put(g + i * 3, whistle(98, .1, 98), .2) for i in range(4)]; play(g + 4, [(67, .15), (72, .15), (76, .15), (79, .5), (76, .15), (79, .8)], brass, 1.0); beat(g, s[7], 7.5)
oompah(s[7], s[-1], (60, 65), 1.0); play(s[7] + 2, [(72, .2), (76, .2), (79, .2), (84, .9)], brass, .7); z.end(.4)
