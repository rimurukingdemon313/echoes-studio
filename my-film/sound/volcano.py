"""Score for VOLCANO: ukulele weather, then the end of the world. Run: python sound/volcano.py"""
from mini import *

z = Story("volcano"); s, w = z.s, z.w
def uke(a, b, r, v=1.0, step=7.5):
    for n, at in enumerate(np.arange(a, b - 1, step)):
        q = r[int(n // 8) % len(r)]; put(at, pluck(q + (0, 7, 4, 12, 7, 4, 12, 7)[n % 8], .4, .6), .55 * v, (-1) ** n * .2); put(at, tick(), .3 * v)
        if n % 4 == 0: put(at, tuba(q - 24, .3), .6 * v); put(at, thump(120, 48, .2), .7 * v)
        if n % 4 == 2: put(at, snap(), .6 * v)
def rumble(a, b, v): n = int((b - a) / 30 * SR); put(a, low(rng.normal(size=n), 160) * np.linspace(.3, 1, n), v)
uke(0, s[1], (60, 60, 65, 67)); drop(w(0, "scary") - 4, .9); r2 = w(1, "rrrrr") - 4; put(s[1], bubble(140, 180, .4), .6); rumble(r2, s[2], 2.4); put(r2, brass(36, .6, 2, .9), .6)
put(s[2] + 10, bubble(200, 700, .3), .6); put(s[2] + 28, bubble(700, 1500, .06), 1.0); uke(s[3], s[4], (65, 65, 60, 67)); [put(s[3] + i * 12, boing(.2), .25) for i in range(5)]
drop(s[4], 1.5); play(s[4], [(45, .3), (45, .15), (45, .15), (50, .3), (49, .8)], brass, .75)
def pirates(a, b, r, v=1.0, step=5): walk(a, b, r, lambda n: tuba(n - 12, .15), .8 * v, (0, 0, 7, 0, 8, 7), step); walk(a, b, r, lambda n: reedy(n + 12, .12), .3 * v, (0, 3, 7, 8, 7, 3), step); bars(a, b, r, step * 3, lambda at, q, n: put(at, thump(140, 45, .2), .9 * v)); bars(a + step * 1.5, b, r, step * 3, lambda at, q, n: put(at, snare(), .5 * v))
pirates(s[4] + 14, s[6], (50, 50, 53, 55)); rumble(s[6], s[8], 3.0)
for i, at in enumerate(np.arange(s[6], s[8], 7.5)): put(at, thump(70 + i * 3, 40, .25), .8 + .03 * i); put(at, brass(38 + i, .2, 0, .9), .2 + .02 * i)
put(s[7], whistle(55, (s[8] - s[7]) / 30, 91), .3)
b = s[8]; put(b, low(rng.normal(size=int(2.0 * SR)), 1500) * np.exp(-t(2.0) * 1.8), 2.0); drop(b, 2.0); put(b, thump(90, 24, 1.4), 2.0); put(b, crash(2.0), 1.0); put(b, brass(33, 1.4, -5, 1.0), .9); [put(b + 6 + i * 4, whistle(90 - i * 4, .3, 70 - i * 3), .14, (-1) ** i * .6) for i in range(6)]
uke(s[9], s[-1], (65, 60, 65, 67), 1.1); [put(s[9] + i * 9, bubble(500, 260, .12), .4, (-1) ** i * .6) for i in range(int((s[-1] - s[9]) // 9))]; z.end(.8)
