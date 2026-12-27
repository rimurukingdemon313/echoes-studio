"""Score for ECLIPSE: a waltz that runs around the Earth. Run: python sound/eclipse.py"""
from mini import *

z = Story("eclipse"); s, w = z.s, z.w
def waltz(a, b, r, v=1.0, step=9):
    for n, at in enumerate(np.arange(a, b - 1, step)):
        q = r[int(n // 3) % len(r)]
        if n % 3 == 0: put(at, tuba(q - 24, .4), .75 * v)
        else: put(at, pluck(q, .35, .4), .45 * v); put(at, pluck(q + 4, .35, .4), .4 * v)
        put(at, xylo(q + (12, 16, 19, 24, 19, 16)[n % 6], .4), .3 * v, (-1) ** n * .3)
waltz(0, s[2], (60, 65, 67, 60)); u = w(0, "sun") - 5; put(u, brass(60, .9, 0, .9), .5); put(u, brass(67, .9, 0, .9), .4); ding(u, .5); put(w(1, "sleep") - 6, whistle(79, .9, 55), .22)
play(s[2], [(72, .15), (76, .15), (79, .3)], xylo, .6); sad(w(2, "late") - 5, .55); waltz(s[3], w(3, "burns") - 8, (65, 60), .9); b = w(3, "burns") - 5; put(b, high(rng.normal(size=int(.8 * SR)), 3000) * np.exp(-t(.8) * 4), .6); drop(b, 1.1)
for i, at in enumerate(np.arange(s[4], s[6] - 12, 6)):
    e = min(1, i / 24); q = (57, 57, 60, 62, 64, 65)[int(i // 6) % 6]; put(at, tuba(q - 12 + (0, 7)[i % 2], .16), .8); put(at, tick(), .4)
    if i % 2 == 0: put(at, thump(140, 45, .2), .8 + .2 * e)
    else: put(at, snare(), .5)
    if i % 3 == 0: put(at, swish(.2), .3 + .3 * e, (-1) ** i * .7)
    if at > s[5]: put(at, xylo(q + 24, .2), .3)
for n in (60, 64, 67): put(s[6], reedy(n, (s[7] - s[6]) / 30), .1)
[put(s[6] + i * 14, thump(70, 38, .3), 1.0) for i in range(int((s[7] - s[6]) // 14))]; put(s[7] - 24, whistle(64, .8, 88), .22)
put(s[7], crash(1.8), .7); [put(s[7], brass(n, 1.3, 0, .8), .45) for n in (53, 60, 65, 69)]; cheer(s[7], 1.4, .5); drop(s[7], 1.0)
for n in (53, 60, 64, 69, 76): put(s[8], reedy(n, (s[9] - s[8]) / 30 + .4), .08)
for i, at in enumerate(np.arange(s[8], s[9], 10)): put(at, pluck((77, 81, 84, 88, 84, 81)[i % 6], 1.4, .15), .45, (-1) ** i * .5)
waltz(s[9], s[-1], (65, 60, 67, 60), 1.15); ding(w(9, "eclipse") - 5, .7); z.end(.9)
