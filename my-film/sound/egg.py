"""Score for EGG: an action film in a fridge. Run: python sound/egg.py"""
from mini import *

z = Story("egg"); s, w = z.s, z.w
def spy(a, b, r, v=1.0, step=7): walk(a, b, r, lambda n: tuba(n - 12, .2), .9 * v, (0, 0, 3, 0, 5, 0, 6, 5), step); bars(a, b, r, step * 2, lambda at, q, n: put(at, thump(140, 46, .2), .9 * v)); bars(a + step, b, r, step * 2, lambda at, q, n: put(at, snap(), .6 * v)); bars(a, b, r, step, lambda at, q, n: put(at, tick(), .3 * v))
play(0, [(64, .12), (67, .12), (71, .12), (76, .5)], brass, .7); spy(0, w(0, "edge") - 6, (52, 52, 55, 57)); put(w(0, "edge") - 4, whistle(84, .7, 72), .25)
o = w(1, "opens") - 6; put(o, clank(), .8); put(o, swish(.4), .8); [put(o + i * 13, boing(.25), .5, (-1) ** i * .6) for i in range(5)]; spy(s[1], o - 6, (52, 52), .6); drop(o, .9)
for q in (w(2, "left") - 3, w(2, "right") - 3, w(2, "left", 1) - 3): put(q, swish(.2), .9); put(q, brass(45, .22, 2, 1.0), .55); put(q, thump(90, 40, .3), 1.0)
put(w(2, "phew") - 4, reedy(60, .8), .25); play(s[3], [(72, .15), (76, .15), (79, .3)], xylo, .6); a = w(3, "breakfast") - 5; drop(a, 1.2); put(a, crackle(.9) if "crackle" in globals() else high(rng.normal(size=int(.9 * SR)), 5000) * .3, .4); sad(a + 8, .5)
walk(s[4], s[5], (45, 46), lambda n: reedy(n, .3), .35, (0, 1, 0, 1, 3, 1), 6); put(s[4], whistle(50, .9, 80), .2); put(w(4, "me") - 5, thump(60, 30, .5), 1.4)
for i, at in enumerate(np.arange(s[5], s[6], 15)): put(at, reedy((64, 62, 60, 59)[i % 4], .55), .3); put(at, tuba((45, 41, 38, 40)[i % 4], .4), .5)
for n in (60, 64, 67, 71): put(s[6], reedy(n, (s[7] - s[6]) / 30), .09)
for i, at in enumerate(np.arange(s[6], s[7], 12)): put(at, pluck((72, 76, 79, 83, 79, 76)[i % 6], 1.0, .2), .45)
put(s[7], high(clank(), 500), 1.2); drop(s[7], 1.6); play(s[8], [(65, .13), (69, .13), (72, .13), (77, .8)], brass, .8); cheer(s[8], 1.4, .5); [put(s[8] + i * 8, bubble(1500, 2300, .06), .5) for i in range(4)]
f0 = w(9, "opens") - 4; spy(s[9], s[-1], (57, 57, 60, 62), 1.1, 6); put(f0, clank(), .7); put(f0 + 4, brass(57, 1.0, 0, .6), .5); put(f0 + 4, brass(64, 1.0, 0, .6), .45); ding(s[-1] - 34, .5); z.end(.5)
