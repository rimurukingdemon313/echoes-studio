"""Score for KING: a very small fanfare and a very big war on furniture. Run: python sound/king.py"""
from mini import *
def beat(a, b, st=15, v=1.0): bars(a, b, (0,), st, lambda at, r, n: (put(at, thump(140, 44, .18), 1.1 * v), put(at + st / 2, tick(), .5 * v), put(at, snare(.09), .5 * v) if n % 2 else None))
def boom(at, v=1.0): put(at, thump(150, 26, .8), 1.8 * v); put(at, crash(1.0), .5 * v)
def noise(a, b, hi, v): x = t((b - a) / 30 + .2); put(a, low(rng.normal(size=len(x)), hi) * np.clip(x * 5, 0, 1) * np.clip((x[-1] - x) * 5, 0, 1), v)
def oompah(a, b, roots, v=.9): walk(a, b, roots, lambda n: tuba(n - 12, .3), v); chop(a, b, roots, lambda n: pluck(n, .2, .6), .42 * v)

z = Story("king"); s, w = z.s, z.w
fan = [(65, .15), (65, .15), (69, .15), (72, .5), (69, .15), (72, .6)]; play(2, fan, brass, .8); oompah(24, s[1], (53, 58, 55, 53)); put(w(0, "five"), xylo(89, .4), .6); play(w(0, "laws") - 6, fan[:4], brass, .8)
for i in (1, 2, 3): put(s[i], thump(300, 150, .08), 1.8); put(s[i] + 7, thump(300, 150, .08), 1.8)
oompah(s[1] + 12, s[2], (60, 65)); put(w(1, "cake"), boing(.3), .7); cheer(w(1, "breakfast"), 1.0, .5); [put(s[2] + 10 + i * 10, xylo(n, .8), .5) for i, n in enumerate((79, 76, 72, 67))]; q = w(2, "illegal") - 5; boom(q, .8); put(q, brass(47, .7, -2, .5), .9)
l = w(3, "lava") - 6; [put(s[3] + 14 + i * 7.5, pluck((41, 44, 47, 46)[i % 4], .2, .5), 1.0) for i in range(int((l - s[3] - 14) // 7.5))]; [put(l - 32 + i * 4, snare(.06), .2 + i * .08) for i in range(8)]; boom(l, 1.6); put(l, brass(53, .9), .9); put(l, brass(60, .9), .8)
noise(l, s[4], 500, .8); beat(l, s[5], 10, 1.0); play(s[4], [(53, .25), (53, .25), (60, .5), (58, .25), (56, .25), (60, .7)], brass, .9); [put(s[4] + 8 + (i * 5) % 26, thump(240, 120, .05), .6) for i in range(12)]
[put(s[5] + i * 7.5, thump(120, 50, .1), .9) for i in range(6)]; o = w(5, "oh") - 4; put(w(5, "what"), whistle(72, .3, 80), .3); boom(o, 1.1); beat(o, s[6], 6, .9); [put(o + i * 6, whistle(88, .12, 94), .3) for i in range(int((s[6] - o) // 6))]
walk(s[6], s[7], (57, 58), lambda n: pluck(n, .3, .5), .9); [put(s[6] + 10 + i * 23, low(brass(40, .4, -1, 2), 500), .7) for i in range(4)]; put(w(6, "small"), xylo(91, .3), .6)
[put(s[7] + i * 11, xylo(n, 1.0), .6) for i, n in enumerate((72, 76, 79, 84, 81, 79, 77, 81, 84, 89, 86, 84))]; walk(s[7], s[8], (53, 58, 60, 53), lambda n: tuba(n - 12, .5), .7, (0, 7)); cheer(w(7, "ended"), 1.4, .7)
[put(s[8] + 4 + i * 12, xylo(n, 1.0), .5) for i, n in enumerate((84, 81, 77, 72, 77))]; put(s[8] + 40, low(brass(40, .8, 0, 5), 400), .5); z.end(.6)
