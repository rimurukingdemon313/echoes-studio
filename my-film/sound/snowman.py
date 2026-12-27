"""Score for SNOWMAN: a tango for ice and iron. Run: python sound/snowman.py"""
from mini import *

z = Story("snowman"); s, w = z.s, z.w
def tango(a, b, r, v=1.0, step=7.5):
    for n, at in enumerate(np.arange(a, b - 1, step)):
        q = r[int(n // 8) % len(r)]
        if n % 8 in (0, 3, 4, 6): put(at, tuba(q - 24 + (0, 0, 0, 7, 7, 0, 12, 0)[n % 8], .2), .8 * v); put(at, reedy(q + 3, .14), .3 * v); put(at, reedy(q + 7, .14), .26 * v); put(at, thump(130, 48, .18), .7 * v)
        if n % 8 == 6: put(at, snare(), .4 * v)
        put(at, pluck(q + 12 + (0, 3, 7, 8, 7, 3, 2, -1)[n % 8], .25, .5), .3 * v, .2)
h = w(0, "huge") - 4; put(0, xylo(88, .5), .4); drop(h, 1.2); tango(6, s[1], (57, 57))
t0 = w(1, "heater") - 5; [put(s[1] + i * 9, xylo(76 + (0, 4, 7, 11, 12, 16)[i % 6], .5), .4) for i in range(int((t0 - s[1]) // 9))]; drop(t0, 1.4); put(t0, brass(57, .9, 0, .8), .6); put(t0, brass(64, .9, 0, .8), .5)
tango(t0 + 12, s[3], (57, 62, 64, 57)); c = w(2, "every", 1) - 3
for q in (0, 18): put(s[2] + q, boing(.35), .5)
for i in range(3): put(c + i * 14, bubble(900 - i * 150, 400 - i * 60, .2), .6); put(c + i * 14, boing(.3), .35)
put(s[3], brass(46, 1.0, 5, 1.0), .8); drop(s[3] + 2, 1.5); [put(s[3] + i * 6, square(81 + (i % 2) * 3, .1), .22) for i in range(int((s[4] - s[3]) // 6))]
put(s[4], xylo(84, .8), .45); put(w(4, "worth"), pluck(72, 1.0, .2), .5)
def warm(a, b, ch, v=.2):
    for i, n in enumerate(ch): put(a, brass(n, (b - a) / 30, 0, .25), v); 
    for i, at in enumerate(np.arange(a, b - 4, 10)): put(at, pluck(ch[i % len(ch)] + 12, 1.0, .2), .45, (-1) ** i * .2)
warm(s[5], s[6], (53, 57, 60, 64)); o = w(6, "off") - 3; warm(s[6], o, (52, 55, 60, 64), .15); put(o, clank(), .7); put(o, whistle(76, .9, 48), .25)
g = w(7, "hat") - 5; [put(s[7] + i * 9, tick(), .4) for i in range(int((g - 14 - s[7]) // 9))]; put(g - 14, high(swish(.45), 500), .6); put(g, boing(.4), .5); ding(g + 2, .6); warm(g, s[-1], (53, 60, 65, 69), .22); z.end(.8)
