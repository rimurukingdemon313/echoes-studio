"""Score for FOLD, part 2: the same heavy calm, then a flight, a poke and a doubt. No words. Run: python sound/fold2.py"""
from mini import *
N = 570; song(N)
def sub(n, d=1.2, g=0): x = t(d); f = hz(n) * (1 + g * np.exp(-x * 14)); return np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.clip(x * 200, 0, 1) * np.exp(-x * 1.9)
def choir(ns, d, a=.5): x = t(d); return low(sum(((x * hz(n) * q) % 1 - .5) for n in ns for q in (.996, 1, 1.005)), 1100) * np.clip(x / a, 0, 1) * np.clip((d - x) / .5, 0, 1) * .11
def bell(at, n, v=.5): x = t(1.4); b = (np.sin(2 * np.pi * hz(n) * x) + .4 * np.sin(2 * np.pi * hz(n) * 2.76 * x) * np.exp(-x * 5)) * np.exp(-x * 3.2) * .4; [put(at + i * 7.5, b, v * .42 ** i, (-.3, .3, -.4, .4)[i]) for i in range(4)]
def rise(at, d, v=.6): x = t(d); put(at, high(low(rng.normal(size=len(x)), 5000), 500) * (x / d) ** 3, v)
LINE = [(0, 76), (15, 72), (30, 69), (45, 71), (60, 72), (75, 71), (90, 67), (105, 64)]
def beat(a, b, v=1.0, busy=False):
    bars(a, b, (0,), 60, lambda at, q, n: (put(at, thump(120, 32, .4), 1.3 * v), put(at, sub((33, 29, 24, 28)[n % 4] + 12, 1.5, .5), .8 * v), put(at + 22.5, thump(110, 34, .3), .8 * v), put(at + 30, snare(.2), 1.1 * v)))
    bars(a, b, (0,), 7.5 if busy else 15, lambda at, q, n: put(at, tick(), .3 * v))
def crinkle(at, d, v=.8): x = t(d); put(at, high(low(rng.normal(size=len(x)), 3800), 700) * (.45 + .55 * np.sin(2 * np.pi * 13 * x) ** 2) * np.sin(np.pi * x / d) ** .5, v)
put(0, choir((45, 52, 57, 60), 2.3, .1), 1.6); put(0, sub(33, 2.2, .4), 1.0); [bell(o, n, .5) for o, n in ((6, 76), (22, 75), (40, 69))]; put(24, boing(.15), .35); rise(44, 22 / 30, .7)
[(crinkle(66 + a, .35, 1.0), put(66 + a + 8, thump(150, 30 - i * 2, .5), 1.5), put(66 + a + 8, brass(45 - i, .3, -1, 1), .5)) for i, a in enumerate((6, 18, 30, 42))]; rise(108, .6, .9)
put(134, reedy(62, .7), .35); [put(o, tick(), .4) for o in range(130, 156, 6)]; put(161, thump(150, 24, .9), 2.0); put(161, sub(33, 2.0, 1.5), 1.2); put(161, crash(1.3), .8); put(161, choir((57, 64, 69, 72), 1.0, .05), 1.6)
put(188, swish(.3), 1.2); put(196, thump(170, 26, .8), 2.0); put(196, clank(), .8); crinkle(198, .8, 1.3); crinkle(220, .6, 1.2); [put(200 + i * 4, xylo(64 + (0, 3, 7, 10, 12, 15, 19)[i], .4), .5) for i in range(7)]; put(236, bubble(300, 1200, .15), 1.0); put(236, choir((57, 60, 64, 69), .9, .1), 1.4)
[put(o, thump(80, 40, .15), .5) for o in range(252, 276, 4)]; crinkle(262, .4, .8); put(276, thump(150, 24, .9), 1.9); put(276, crash(1.2), .8); beat(276, 378, 1.15, True); [bell(276 + o, n + 12, .55) for o, n in LINE if o < 100]; put(276, choir((53, 57, 60, 65), 1.7, .1), 1.4); [put(o, swish(.3), .8) for o in range(278, 352, 14)]
put(352, thump(220, 50, .3), 1.8); put(352, xylo(91, .5), .9); put(354, whistle(72, .5, 88), .4); put(352, boing(.6), 1.0)
put(378, choir((48, 55, 60), 1.3, .3), 1.0); put(384, sub(36, 1.4, .2), .9); put(408, xylo(88, .5), .8); put(412, xylo(95, .7), .8); [put(o, tick(), .4) for o in range(420, 444, 8)]
[bell(444 + i * 13, n, .4) for i, n in enumerate((81, 76, 72, 69))]; put(458, reedy(50, .9), .4); put(465, reedy(74, .7), .22)
crinkle(502, .4, .9); put(511, boing(.2), .3); y = t(1.5); put(518, high(low(rng.normal(size=len(y)), 3500), 700) * (.5 + .5 * np.sin(2 * np.pi * 11 * y)) * np.sin(np.pi * y / 1.5), .9); put(518, choir((45, 52, 57, 60), 1.7, .8), 1.7); put(520, sub(33, 1.7, .2), 1.0); put(546, thump(150, 24, .8), 1.8); bell(546, 64, .6); save("fold2", .05)
