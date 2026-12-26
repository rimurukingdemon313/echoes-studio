"""Score for PENCIL: a sneaky tune for snapping fingers. Run: python sound/pencil.py"""
from mini import *

z = Story("pencil"); s, w = z.s, z.w
def sneak(a, b, r=(45, 45, 50, 52), v=1.0):
    walk(a, b, r, lambda n: pluck(n, .35, .35), .6 * v, (0, 3, 7, 6)); bars(a + 15, b, [0], 30, lambda at, q, n: put(at, snap(), .5 * v))
scribble = lambda: (lambda x: high(low(rng.normal(size=len(x)), 6000), 1800) * np.abs(np.sin(2 * np.pi * 8 * x)) * .5)(t(.24))
rub = lambda: low(rng.normal(size=int(.12 * SR)), 1500) * np.sin(np.pi * np.linspace(0, 1, int(.12 * SR)))
put(6, high(swish(1.0), 2500), .5); sneak(0, s[4]); put(w(0, "war"), clank(), .6); put(w(0, "war"), brass(57, .5), .4)
for i in (1, 2):
    e = w(i, "eraser")
    for q in np.arange(s[i] + 4, e - 8, 8): put(q, scribble(), .3, .2)
    for q in np.arange(e, e + 46, 6): put(q, rub(), .6, -.2)
    play(s[i], [(76, .5), (79, .5), (81, 1)], xylo, .3)
b = w(2, "burps"); put(b, brass(38, .7, -3, .9), .9); put(b, bubble(170, 70, .5), .9)
for i in range(2): put(s[3] + 4 + i * 16, square(84, .06), .16); put(s[3] + 8 + i * 16, square(88, .06), .16)
put(w(3, "big"), tuba(33, 1.0), .9); drop(w(4, "pen"), 1.2); play(w(4, "pen"), [(57, .5), (57, .5), (60, 2)], brass, .7)
sneak(s[5], s[6], (45, 44, 43, 42))
for i, q in enumerate(np.arange(s[5] + 6, w(5, "very"), 7)): put(q, rub(), .5, (-1) ** i * .4); put(q, xylo(86 - i, .1), .16)
put(w(5, "very"), whistle(80, .8, 92), .16); put(w(5, "small") + 6, bubble(1500, 2100, .08), .4)
for i in range(6): put(s[6] + 4 + i * 7, brass(50 - i % 2, .14, 2, .5), .4)
m = w(6, "mistake"); put(m, high(clank(), 1500), .7); put(m, square(46, .5), .3); sad(m + 10, .3)
put(s[7] + 6, bubble(400, 700, .1), .4); put(w(7, "help"), bubble(500, 1100, .16), .4)
play(s[8], [(69, .5), (73, .5), (76, .5), (81, 1.5)], xylo, .42); b = w(8, "boss"); sneak(s[8], b, (45, 50))
for i, q in enumerate(np.arange(b, w(8, "homework"), 7.5)): put(q, thump(90, 40, .3), .8 + .1 * i)
h = w(8, "homework"); drop(h, 1.3); play(h, [(45, .5), (46, .5), (45, 2)], lambda n, d: brass(n, d, 0, .4), .8); z.end()
