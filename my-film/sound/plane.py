"""Score for PLANE: a hero theme for a very small hole. Run: python sound/plane.py"""
from mini import *

z = Story("plane"); s, w = z.s, z.w
def pop_(a, b, r, v=1.0, step=7):
    walk(a, b, r, lambda n: tuba(n - 12, .2), .85 * v, (0, 0, 12, 0, 7, 0, 10, 12), step); walk(a, b, r, lambda n: pluck(n + 12, .25, .6), .4 * v, (0, 7, 12, 7), step * 2)
    bars(a, b, r, step * 4, lambda at, q, n: put(at, thump(140, 46, .22), .95 * v)); bars(a + step * 2, b, r, step * 4, lambda at, q, n: (put(at, snare(), .5 * v), put(at, snap(), .4 * v))); bars(a, b, r, step, lambda at, q, n: put(at, tick(), .3 * v))
pop_(0, s[1], (57, 57, 62, 64)); ding(w(0, "hole") - 5, .6); put(w(0, "why") - 4, boing(.4), .7)
play(s[1], [(65, .12), (69, .12), (72, .12), (77, .6)], brass, .7); pop_(s[1] + 8, s[2], (65, 65)); wind = int((s[3] - s[2]) / 30 * SR); put(s[2], high(low(rng.normal(size=wind), 1600), 400) * (0.7 + .3 * np.sin(np.arange(wind) / SR * 3)), .55)
[put(s[2] + i * 14, reedy(45 + i % 2, .5), .3) for i in range(int((s[3] - s[2]) // 14))]; drop(w(2, "almost") - 4, 1.0)
h = w(3, "hank") - 6
for i, at in enumerate(np.arange(s[3], h, 9)): put(at, thump(70 + 4 * i, 38, .25), 1.0); put(at, brass(40 + i, .22, 0, .8), .35)
put(h, high(rng.normal(size=int(1.2 * SR)), 4000) * np.exp(-t(1.2) * 2.5), .3); pop_(h + 10, s[4], (60, 65), .8)
play(s[4], [(67, .13), (67, .13), (72, .5)], brass, .7); pop_(s[4], s[6], (60, 65, 67, 65), 1.1); [put(s[5] + i * 14, whistle(80, .2, 90), .16, (-1) ** i * .6) for i in range(int((s[6] - s[5]) // 14))]
for i, at in enumerate(np.arange(s[6], s[7], 20)): put(at, reedy((60, 57, 55, 52)[i % 4], .65), .3)
cheer(s[7], 1.8, .9); play(s[7], [(65, .1), (69, .1), (72, .1), (77, .9)], brass, .8); pop_(s[7], s[-1], (65, 70, 72, 65), 1.2); z.end(.8)
