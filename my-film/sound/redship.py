"""Score for REDSHIP: a squeezebox shanty that slows down with the ship. Run: python sound/redship.py"""
from mini import *

z = Story("redship"); s, w = z.s, z.w
TUNE = (0, 4, 7, 12, 7, 4, 2, 5, 9, 12, 9, 5)
def shanty(a, b, r=(57, 57, 62, 64), step=5, v=1.0):
    for n, at in enumerate(np.arange(a, b - 1, step)):
        q = r[int(n // 12) % len(r)]
        if n % 3 == 0: put(at, tuba(q - 24 + (0, 7)[(n // 3) % 2], .2), .8 * v); put(at, thump(130, 50, .18), .7 * v)
        else: put(at, reedy(q + 4, step / 40), .22 * v); put(at, reedy(q + 7, step / 40), .2 * v)
        if n % 6 == 3: put(at, snare(), .4 * v)
        put(at, reedy(q + 12 + TUNE[n % 12], step / 34), .26 * v, -.2)
glug = lambda: bubble(260, 620, .14)
r = w(0, "red") - 4; put(1, brass(45, .8, 0, .7), .6); drop(r, 1.4); play(r, [(69, .3), (73, .3), (76, .8)], brass, .55); shanty(12, s[2], step=5)
d = w(2, "duck") - 4
for i, q in enumerate(np.cumsum(5 + np.arange(24) * .9) + s[2]):
    if q < d - 6: put(q, reedy(69 + TUNE[i % 12] - i * .35, .2), .3); put(q, tuba(45 - i // 3, .2), .5) if i % 3 == 0 else None
quack = lambda: (lambda x: np.tanh(np.sin(2 * np.pi * np.cumsum(520 - 900 * x) / SR) * 5) * np.sin(np.pi * x / .2) ** .5 * .4)(t(.2))
put(d, quack(), 1.1); put(d + 10, quack(), 1.0); drop(d, .8)
walk(s[3], s[4], (45, 46), lambda n: pluck(n, .4, .3), .6, (0, 1, 0, 1), 10); [put(s[3] + i * 9, glug(), .4, (-1) ** i * .4) for i in range(8)]
drop(s[4] + 3, 1.6); put(s[4] + 3, brass(50, .6, 3, .9), .6); shanty(s[4] + 12, s[6], (62, 62, 67, 69), 3.75, 1.0); cheer(w(4, "barbecue"), 1.4, .4)
sc = w(5, "scrapes") - 4
for i in range(6): put(sc + i * 4, high(low(rng.normal(size=int(.1 * SR)), 5200), 1500) * np.sin(np.pi * t(.1) / .1), .9)
for i in range(7): put(w(5, "back") - 6 + i * 2, bubble(500 + i * 90, 1000 + i * 90, .08), .5); put(w(5, "wave") - 5 + i * 2, xylo(76 + i, .1), .35)
put(w(5, "yells"), brass(52, .5, 4, .9), .6)
c = w(6, "copper") - 5; walk(s[6], c, (45, 48), lambda n: pluck(n, .3, .5), .7, (0, 3, 6, 9), 7.5); drop(c, 1.6); play(c, [(69, .25), (73, .25), (76, .25), (81, 1.5)], brass, .65); [put(c + i * 5, clank(), .4) for i in range(3)]
shanty(s[7], w(7, "hate") - 4, (57, 62), 3.75); [put(s[7] + i * 7, swish(.2), .5, (-1) ** i * .5) for i in range(int((s[8] - s[7]) // 7))]
put(w(7, "hate") - 4, brass(56, .5, -3, .9), .6); put(s[8], brass(47, 1.0, -5, 1.0), .8); drop(s[8], 1.4); [put(s[8] + 10 + i * 6, bubble(700 - i * 60, 300, .16), .5) for i in range(6)]
shanty(s[9], s[10], (69, 69, 74, 76), 3.75, 1.15); cheer(s[9], 2.0, .45); put(w(9, "bye"), square(57, .5), .3); put(w(9, "bye"), square(61, .5), .25); put(w(9, "duck"), quack(), 1.0)
q = w(10, "red") - 5; put(s[10], whistle(74, .7, 68), .16); drop(q + 8, 1.4); put(q + 8, quack(), 1.0); play(q + 12, [(57, .5), (56, .5), (55, .5), (54, 2)], lambda n, d: brass(n, d, 0, .5), .6); z.end(.5)
