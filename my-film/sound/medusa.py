"""Score for MEDUSA: a monster theme that learns to dance. Run: python sound/medusa.py"""
from mini import *

z = Story("medusa"); s, w = z.s, z.w
SNAKE = (0, 1, 4, 5, 7, 5, 4, 1)
def creep(a, b, r, v=1.0, step=7.5): walk(a, b, r, lambda n: reedy(n, .22), .4 * v, SNAKE, step); bars(a, b, r, step * 2, lambda at, q, n: (put(at, tuba(q - 24, .3), .7 * v), put(at, thump(100, 45, .2), .7 * v)))
def turn(at): put(at, high(low(rng.normal(size=int(.35 * SR)), 2600), 300) * np.exp(-t(.35) * 11), 1.2); drop(at, 1.3); put(at, brass(40, .4, -3, 1.0), .7)
q = w(0, "stone") - 5; creep(0, q - 4, (57, 57)); turn(q)
for i, a in enumerate((s[1], w(1, "the", 1) - 3, w(1, "her") - 3)): put(a, xylo(76 + i * 2, .3), .6); put(a + 5, xylo(81 + i * 2, .3), .5); walk(a + 8, w(1, "stone", i) - 6, (64 + i * 2,), lambda n: pluck(n, .2, .5), .5, (0, 4, 7), 5); turn(w(1, "stone", i) - 4)
for i, at in enumerate(np.arange(s[2], s[3], 15)): put(at, pluck((57, 60, 64, 69, 65, 64, 60, 59)[i % 8], 1.6, .15), .6)
put(s[2], reedy(69, 1.4), .16)
k = w(3, "knocks") - 3; walk(s[3], k - 4, (57, 58), lambda n: pluck(n, .3, .3), .5, (0, 1), 10); [put(k + i, thump(190, 60, .2), 1.5) for i in (0, 9)]
put(s[4], brass(47, .9, 5, 1.0), .8); drop(s[4] + 2, 1.4); [put(s[4] + i * 5, square(82 + (i % 2) * 3, .1), .2) for i in range(int((s[5] - s[4]) // 5))]
def dance(a, b, r, v=1.0, step=6):
    walk(a, b, r, lambda n: xylo(n + 12, .25), .5 * v, (0, 4, 7, 9, 12, 9, 7, 4), step); bars(a, b, r, step * 2, lambda at, q, n: (put(at, tuba(q - 12, .2), .7 * v), put(at, thump(130, 48, .2), .9 * v))); bars(a + step, b, r, step * 2, lambda at, q, n: (put(at, snare(), .45 * v), put(at, snap(), .5 * v)))
dance(s[5], s[6], (60, 60, 65, 67), .8, 7.5); put(w(5, "mole") - 4, boing(.4), .5); ding(s[6], .6); dance(s[6], s[-1], (65, 65, 70, 72), 1.2, 6); cheer(s[6], 2.0, .45); [put(s[7] + i * 9, bubble(500 + i * 60, 900 + i * 60, .12), .35, (-1) ** i * .5) for i in range(8)]; z.end(.8)
