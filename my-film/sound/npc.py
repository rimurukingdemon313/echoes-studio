"""Score for NPC: the village tune, again and again and again. Run: python sound/npc.py"""
from mini import *
z = Story("npc"); s, w = z.s, z.w
def town(a, b, r, v=1.0, step=7):
    walk(a, b, r, lambda n: xylo(n + 12, .25), .5 * v, (0, 4, 7, 9, 7, 4), step); walk(a, b, r, lambda n: tuba(n - 12, .22), .85 * v, (0, 7), step * 2); walk(a, b, r, lambda n: pluck(n, .2, .5), .4 * v, (4, 7), step * 2); bars(a, b, r, step * 2, lambda at, q, n: put(at, thump(140, 50, .18), .7 * v)); bars(a + step, b, r, step * 2, lambda at, q, n: put(at, snap(), .5 * v))
def dread(a, b, v=1.0, step=9): walk(a, b, (45, 46), lambda n: brass(n, .25, 0, .9), .6 * v, (0, 0, 1, 0), step); bars(a, b, (45,), step, lambda at, q, n: put(at, thump(80, 34, .35), 1.2 * v))
town(0, s[1], (60, 65)); ding(w(0, "one") - 4, .7); ding(s[1], .7); town(s[2], s[3], (60, 62, 60, 62)); [ding(w(2, "nice", i) - 3, .7) for i in range(2)]; [put(w(2, "hey", i) - 2, reedy(55, .15), .4) for i in range(2)]
town(s[3], s[4], (60, 63, 66, 69), 1.2, 3); drop(w(4, "dragon") - 6, 1.5); put(w(4, "dragon") - 6, brass(33, 1.2, -4, 1.0), .9); dread(s[4] + 20, s[5], 1.0, 7); [put(w(4, "everybody") + i * 4, thump(200, 90, .07), .5, (-1) ** i * .7) for i in range(14)]
dread(s[5], s[6], .8, 14); put(w(5, "opens"), reedy(38, 1.0), .4); [put(s[6] + i * 11, thump(66, 40, .2), 1.0) for i in range(int((s[7] - s[6]) // 11))]
put(w(7, "up") - 4, xylo(72, 1.2), .5); put(w(7, "huh") - 2, reedy(45, .4), .4); ding(w(7, "it") - 4, .8); walk(w(7, "it"), s[8], (65, 60), lambda n: xylo(n + 12, .4), .5, (0, 4, 7, 12), 7)
town(s[8], s[-1], (60, 65, 67, 60), 1.3, 6); play(w(8, "saved") - 4, [(67, .1), (72, .1), (76, .5)], brass, .8); cheer(w(8, "saved") - 4, 1.8, .7); z.end(.7)
