"""Score for COIN: a music box in the snow, a storm, and a warm brass sunrise. Run: python sound/coin.py"""
from mini import *

z = Story("coin"); s, w = z.s, z.w
def box(a, b, r=(60, 57, 53, 55), v=.42, step=15): bars(a, b, r, step, lambda at, q, n: put(at, xylo(q + (12, 19, 24, 28)[n % 4], .7), v, (-1) ** n * .2)); bars(a, b, r, 60, lambda at, q, n: put(at, pluck(q - 12, 1.8, .3), .6))
def wind(a, b, v): n = int((b - a) / 30 * SR); x = np.arange(n) / SR; put(a, low(high(rng.normal(size=n), 250), 900) * (.6 + .4 * np.sin(2 * np.pi * .7 * x)) * np.clip(x * 4, 0, 1) * np.clip((n / SR - x) * 4, 0, 1), v)
def swell(a, b, chord, v=.3):
    for n in chord: put(a, brass(n, (b - a) / 30, 0, .3), v)
ding(2, .55); ding(w(0, "one", 1) - 3, .6); box(0, s[2]); put(w(1, "soup") - 5, bubble(300, 700, .2), .4)
wind(0, s[5], .16); t0 = w(2, "tiny") - 5; put(t0, whistle(76, .5, 84), .2); walk(t0, s[3], (57, 57), lambda n: pluck(n, .3, .3), .5, (0, 3, 7, 3), 7.5)
for i in range(12): put(t0 + 14 + i * 4, tick(), .35)
for i, q in enumerate((w(3, "soup"), w(3, "dragon"), w(3, "soup", 1), w(3, "dragon", 1))): put(q - 3, bubble(400 + i * 80, 900 + i * 80, .12), .6); put(q - 3, thump(130, 50, .25), 1.0); put(q - 3, xylo((72, 79)[i % 2], .3), .5)
ding(s[4] + 6, .6); box(s[4], s[5], (60, 65), .5); swell(s[4], s[5], (60, 64, 67), .16)
wind(s[5], s[8], .85); drop(s[5] + 1, 1.3); e = w(5, "ever") - 4; drop(e, 1.5); put(e, brass(41, 1.2, -2, .9), .6)
for q in np.arange(s[5], s[6], 15): put(q, thump(100, 40, .3), 1.0); put(q, tuba(33 + (q // 15) % 2, .3), .7)
for i, q in enumerate(np.arange(s[6], s[7], 20)): put(q, thump(75, 38, .3), 1.0 - i * .06); put(q + 6, thump(70, 36, .25), .7 - i * .05)
put(w(6, "ice") - 2, high(clank(), 1600), .7)
for q in (w(7, "knock"), w(7, "knock", 1)): put(q - 2, thump(190, 60, .22), 1.6); put(q - 2, snap(), 1.0)
g = w(8, "gigantic") - 6; put(s[8], whistle(55, .8, 79), .2); drop(g + 2, 1.7); swell(g, s[9], (48, 55, 60, 64), .32); play(g, [(67, .5), (72, .5), (76, 1.5)], brass, .55)
b = w(9, "breath") - 3; put(b, low(rng.normal(size=int(1.6 * SR)), 1300) * np.exp(-t(1.6) * 1.6), .9); swell(b, s[10], (53, 60, 65, 69), .3); play(b + 12, [(77, .5), (76, .5), (77, .5), (81, .5), (84, 2)], xylo, .5); cheer(b + 14, 2.2, .4)
box(s[10], s[-1], (60, 65, 60), .5); swell(s[10], s[-1] - 10, (48, 60, 64, 67), .17); ding(w(10, "finger") + 10, .5); z.end()
