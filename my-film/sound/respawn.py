"""Score for RESPAWN: a chiptune that dies and starts again, then tiptoes. Run: python sound/respawn.py"""
from mini import *
def chip(n, d=.12): x = t(d); return np.sign(np.sin(2 * np.pi * hz(n) * x)) * np.exp(-x * 9) * .3
def beat(a, b, st=15, v=1.0): bars(a, b, (0,), st, lambda at, r, n: (put(at, thump(140, 44, .18), 1.1 * v), put(at + st / 2, tick(), .5 * v), put(at, snare(.09), .55 * v) if n % 2 else None))
def groove(a, b, roots, how, v=.6, st=7.5): bars(a, b, roots, st, lambda at, r, n: put(at, how(r + (0, 12, 7, 12, 3, 12, 7, 10)[n % 8]), v))
def boom(at, v=1.0): put(at, thump(150, 26, .8), 1.8 * v); put(at, crash(1.0), .5 * v)
def coin(at, v=.4): put(at, chip(83, .07), v); put(at + 2, chip(88, .3), v)
def dead(at): [put(at + i * 3, chip(n, .1), .7) for i, n in enumerate((76, 71, 67, 60))]

z = Story("respawn"); s, w = z.s, z.w
groove(0, s[1], (57, 60), chip, .7); beat(0, s[1]); h = w(0, "hundred") - 5; [put(i * 4, chip(72 + i, .06), .5) for i in range(int(h // 4))]; boom(h, .6)
q = w(1, "touches"); b = w(1, "bye"); groove(s[1], q, (57,), chip, .7); beat(s[1], q); put(q, bubble(120, 300, .5), 1.4); dead(b + 4)
j, g = w(2, "jumps") - 6, w(2, "hugs") - 6; groove(s[2], j, (60,), chip, .7); beat(s[2], j); put(j, bubble(300, 1200, .4), 1.2); run(j + 4, (72, 76, 79, 84, 88), lambda n: chip(n), .6); put(g, thump(200, 90, .12), 1.5); put(g + 2, whistle(94, .3, 88), .4); dead(g + 14)
b, q = w(3, "beats") - 4, w(3, "trips") - 5; groove(s[3], b, (62,), chip, .7); beat(s[3], b, 10); boom(b, 1.0); play(b + 8, [(72, .12), (76, .12), (79, .12), (84, .5)], brass, .8); put(q, whistle(84, .3, 60), .4); put(q + 8, thump(120, 40, .3), 2.0); dead(q + 14)
u = w(4, "strong") - 5; groove(s[4], s[5], (57, 60, 62, 64), chip, .8, 5); beat(s[4], s[5], 10, 1.1); boom(u, .8); put(u, brass(57, .8), .8)
o = w(5, "one") - 4; put(s[5], brass(33, (o - s[5]) / 30, -2, 2), 1.4); [put(s[5] + i * 6, thump(80, 34, .2), .6 + i * .06) for i in range(int((o - s[5]) // 6))]; boom(o, 1.7); put(o + 2, whistle(70, 1.0, 100), .4)
o = w(6, "one") - 4; play(s[6] + 2, [(72, .15), (72, .15), (72, .15), (76, .3), (79, .3), (84, .8)], brass, .9); beat(s[6], o); cheer(s[6], 1.5, .8); put(o, thump(56, 34, .5), 1.8); sad(o + 4, .6)
[put(at, pluck((57, 60, 64, 63)[n % 4], .15, .6), .9) for n, at in enumerate(np.arange(s[7] + 4, s[8] - 4, 11))]; [put(at, tick(), .5) for at in np.arange(s[7], s[8], 22)]
put(s[8] + 4, xylo(76, .8), .5); put(s[8] + 10, xylo(81, 1.0), .5); put(s[8], swish(.8), .6); boom(s[9], 1.5); put(s[9], brass(33, 1.2, -3, 2), 1.6); put(s[9], brass(39, 1.2, -3, 2), 1.2); dead(s[9] + 26); z.end(.3)
