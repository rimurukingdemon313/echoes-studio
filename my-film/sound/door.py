"""Score for DOOR: a music box and its echo, each one smaller. Run: python sound/door.py"""
from mini import *
z = Story("door"); s, w = z.s, z.w
def echo(at, x, v=1.0, gap=8): [put(at + i * gap, low(x, 9000 / 2.4 ** i), v * .55 ** i, (-1) ** i * .3 * (i > 0)) for i in range(5)]
def box(a, b, r, v=1.0, st=15): bars(a, b, r, st, lambda at, q, n: (echo(at, xylo(q + 12 + (0, 7, 3, 8, 7, 3)[n % 6], .5), .45 * v, 5), put(at, tuba(q - 24, .4), .6 * v) if n % 2 == 0 else None))
box(0, s[2], (57, 57, 56, 57)); o = w(1, "opened") - 4; x = t(.8); put(o, low(np.sign(np.sin(2 * np.pi * np.cumsum(90 + 60 * x + 14 * np.sin(2 * np.pi * 9 * x)) / SR)), 1400) * np.sin(np.pi * x / .8) * .4, .9); echo(w(1, "saw") - 4, brass(45, .8, 1, 1), .7, 9)
box(s[2], s[3], (57, 60), .9); echo(w(2, "waved", 0) - 4, swish(.3), .8); a = w(3, "threw") - 2; echo(a, swish(.35), 1.3, 7); put(a, whistle(80, .5, 88), .2)
h = w(4, "back") - 4; [put(s[4] + i * 9, tick(), .5) for i in range(int((h - s[4]) // 9))]; echo(h, thump(190, 60, .3), 1.9, 6); echo(h, clank(), .8, 6); put(h + 10, boing(.5), .7)
k = w(5, "smart") - 4; walk(s[5], k, (52,), lambda n: pluck(n, .4), .6, (0, 1, 3, 4), 8); put(k, xylo(88, .8), .8); put(k + 4, xylo(93, .8), .8); play(k, [(65, .1), (69, .1), (72, .5)], brass, .7)
b = w(6, "butt") - 5; [put(s[6] + i * 5, snare(), .1 + i * .05) for i in range(int((b - s[6]) // 5))]; echo(b, thump(170, 28, .6), 2.0, 7); echo(b, low(brass(50, .4, 4, 1), 2500), 1.1, 7); put(b, crash(.8), .7); echo(b + 4, whistle(70, .6, 90), .35, 7); z.end(.4)
