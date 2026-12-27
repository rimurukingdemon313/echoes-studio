"""Score for MIDAS: a harpsichord that keeps turning to gold. Run: python sound/midas.py"""
from mini import *

z = Story("midas"); s, w = z.s, z.w
def court(a, b, r, v=1.0, step=5):
    for n, at in enumerate(np.arange(a, b - 1, step)):
        q = r[int(n // 12) % len(r)]; put(at, pluck(q + 12 + (0, 7, 12, 16, 12, 7, 4, 7, 12, 19, 12, 7)[n % 12], .35, .95), .42 * v, .2)
        if n % 6 == 0: put(at, tuba(q - 12, .3), .7 * v); put(at, thump(120, 48, .2), .8 * v)
        if n % 6 == 3: put(at, snare(), .4 * v)
def gold(at, v=.8): put(at, clank(), .5 * v); [put(at + i * 1.5, xylo(n, .7), .5 * v, (-1) ** i * .4) for i, n in enumerate((76, 81, 85, 88, 93, 97))]; put(at, thump(150, 40, .3), 1.0 * v)
[put(i * 2, xylo(n, .6), .4) for i, n in enumerate((81, 85, 88, 93))]; court(8, s[1], (57, 57)); ding(w(0, "one") - 4, .6)
g = w(1, "gold") - 6; court(s[1], g - 4, (57, 62)); gold(g, 1.1); court(g + 10, s[3], (62, 62, 64, 57))
for q in (w(2, "chair"), w(2, "tree"), w(2, "cat")): gold(q - 4, .9)
play(s[3], [(69, .25), (73, .25), (76, .25), (81, 1)], brass, .6); court(s[3], s[4], (57, 62, 64), 1.2, 4); cheer(s[3], 1.8, .45); [put(s[3] + i * 4, clank(), .18, (-1) ** i * .5) for i in range(14)]
x = t(.9); put(s[4], thump(70, 36, .7), 1.0); put(w(4, "hungry") - 6, np.sin(2 * np.pi * np.cumsum(75 + 45 * np.sin(2 * np.pi * 6 * x)) / SR) * np.sin(np.pi * x / .9), 1.2)
gold(w(5, "burger") - 2, .6); c = w(5, "crunch") - 4; put(c, high(low(rng.normal(size=int(.3 * SR)), 5000), 800) * np.exp(-t(.3) * 12), 1.3); put(c, clank(), 1.1); drop(c, 1.4); put(w(5, "ow") - 3, brass(52, .5, 5, 1.0), .5)
i_ = w(6, "itches") + 16
for k in range(int((i_ - s[6]) // 7.5)): put(s[6] + k * 7.5, pluck(57 + k % 2, .3, .4), .4 + k * .02); put(s[6] + k * 7.5, tick(), .5)
gold(i_, 1.3); drop(i_, 1.5); put(i_, brass(45, 1.2, -4, .9), .6)
bars(s[7], s[-1], (72, 77, 79), 10, lambda at, q, n: put(at, xylo(q + (0, 7, 12, 16)[n % 4], .5), .4)); ding(w(7, "please") - 5, .6); sad(s[-1] - 34, .45); z.end(.3)
