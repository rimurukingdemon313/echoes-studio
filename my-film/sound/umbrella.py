"""Score for UMBRELLA: rain on a piano, then every light goes on. Run: python sound/umbrella.py"""
from mini import *
def beat(a, b, st=15, v=1.0): bars(a, b, (0,), st, lambda at, r, n: (put(at, thump(140, 44, .18), 1.1 * v), put(at + st / 2, tick(), .5 * v), put(at, snare(.09), .5 * v) if n % 2 else None))
def boom(at, v=1.0): put(at, thump(150, 26, .8), 1.8 * v); put(at, crash(1.0), .5 * v)
def noise(a, b, hi, v): x = t((b - a) / 30 + .2); put(a, low(rng.normal(size=len(x)), hi) * np.clip(x * 5, 0, 1) * np.clip((x[-1] - x) * 5, 0, 1), v)
def oompah(a, b, roots, v=.9): walk(a, b, roots, lambda n: tuba(n - 12, .3), v); chop(a, b, roots, lambda n: pluck(n, .2, .6), .42 * v)

z = Story("umbrella"); s, w = z.s, z.w
P = ((57, 64, 72, 76), (53, 60, 69, 72), (50, 57, 65, 69), (52, 59, 68, 71))
def drops(a, b, v=.6): bars(a, b, range(4), 7.5, lambda at, r, n: put(at, xylo(P[r][(0, 2, 1, 3, 2, 1, 3, 2)[n % 8]] + 12, .9), v)); bars(a, b, range(4), 60, lambda at, r, n: put(at, pluck(P[r][0] - 12, 1.6, .4), 1.0))
def rain(a, b, v): x = t((b - a) / 30); put(a, high(low(rng.normal(size=len(x)), 7000), 1500) * np.clip(x * 4, 0, 1) * np.clip((x[-1] - x) * 3, 0, 1), v)
q = w(2, "stops") - 8; drops(0, q, .6); rain(0, s[1], .12); rain(s[1], q + 24, .35); put(w(0, "sun") - 5, xylo(100, .8), .4); put(w(1, "maybe"), brass(57, .8, -2, .4), .4); put(w(1, "me"), brass(53, .9, -2, .4), .4)
[put(q + 12 + i * 11, bubble(900, 500, .1), .5) for i in range(3)]; o = w(3, "oh", 1) - 5; [put(s[3] + 4 + i * 10, xylo(n, .8), .5) for i, n in enumerate((76, 79, 83))]; boom(o, .7); [put(o + i, brass(n, 1.4, 0, .7), .6) for i, n in enumerate((60, 64, 67, 72))]; run(o + 4, (72, 76, 79, 84, 88, 91, 96), lambda n: xylo(n, .8), .6)
walk(o + 10, s[4], (60, 65, 67), lambda n: tuba(n - 12, .3), .9); chop(o + 10, s[4], (60, 65, 67), lambda n: pluck(n, .2, .6), .4)
noise(s[4], s[5] + 20, 260, 1.2); put(w(4, "leaves") - 6, whistle(84, .5, 66), .35); sad(w(4, "leaves") + 8, .5)
b = w(5, "beach") - 6; put(s[5] + 4, brass(65, .15), .6); put(s[5] + 10, brass(65, .25), .6); noise(b, s[-1], 900, .35); bars(b, s[-1], (60, 65), 15, lambda at, r, n: [put(at + (0, 0, 5)[i], pluck(r + 12 + q, .3, .7), .55) for i, q in enumerate((0, 4, 7))]); play(b, [(79, .2), (84, .2), (88, .2), (91, .8)], xylo, .8); put(b, boing(.3), .4); z.end(.6)
