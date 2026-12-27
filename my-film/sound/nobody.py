"""Score for NOBODY: a monster film with a cheese thief in it. Run: python sound/nobody.py"""
from mini import *

z = Story("nobody"); s, w = z.s, z.w
def stomp(a, b, r, v=1.0, step=11): bars(a, b, r, step * 2, lambda at, q, n: (put(at, thump(80, 32, .5), 1.4 * v), put(at, tuba(q - 24, .5), .9 * v))); walk(a, b, r, lambda n: brass(n - 12, .22, 0, .9), .35 * v, (0, 0, 1, 0, 3, 0, 1, -2), step)
def sneak(a, b, r, v=1.0, step=8): walk(a, b, r, lambda n: pluck(n - 12, .25, .3), .8 * v, (0, 3, 6, 7, 6, 3), step); bars(a, b, r, step * 2, lambda at, q, n: put(at, snap(), .5 * v)); walk(a, b, r, lambda n: xylo(n + 12, .2), .3 * v, (7, None, 6, None, 3, None) if False else (7, 6, 3), step * 2)
def rage(q, v=1.0): put(q, brass(33, 1.1, -4, 1.0), .9 * v); put(q, brass(39, 1.1, -4, 1.0), .7 * v); drop(q, 1.6 * v); put(q, crash(.8), .5 * v)
stomp(0, s[1], (50, 50, 51, 48)); rage(s[1], .9); [put(s[1] + i * 10, thump(70, 30, .4), 1.2) for i in range(int((s[2] - s[1]) // 10))]
sneak(s[2], s[3], (57, 57), .8); ding(w(2, "nobody") - 4, .6); sneak(s[3], s[4], (57, 60, 62, 57), 1.0, 6); [put(s[3] + i * 45, reedy(38, .9), .16) for i in range(int((s[4] - s[3]) // 45) + 1)]
stomp(s[4], s[5], (53, 53), .8); rage(s[5]); put(s[6], pluck(60, .5, .3), .7); put(s[6] + 12, pluck(59, .8, .3), .7); rage(s[7], 1.1); [put(s[7] + i * 6, snare(), .5) for i in range(int((s[8] - s[7]) // 6))]
stomp(s[8], s[9], (53, 52), .9)
a, b = s[9], s[-1]; walk(a, b, (60, 65, 67, 60), lambda n: reedy(n + 12, .18), .35, (0, 4, 7, 12, 7, 4), 6); walk(a, b, (60, 65, 67, 60), lambda n: tuba(n - 12, .2), .9, (0, 7), 12); bars(a, b, (60, 65), 12, lambda at, q, n: put(at, thump(140, 46, .2), .9)); bars(a + 6, b, (60, 65), 12, lambda at, q, n: put(at, snap(), .6)); cheer(a, 1.5, .5); z.end(.5)
