"""Score for FOLD: slowed, heavy and calm. Long sub bass, a glass bell, a choir of soft saws. No words. Run: python sound/fold.py"""
from mini import *
N = 609; song(N); A = [0, 84, 150, 198, 270, 330, 414, 459, 525, 609]
def sub(n, d=1.2, g=0): x = t(d); f = hz(n) * (1 + g * np.exp(-x * 14)); return np.tanh(2.2 * np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.clip(x * 200, 0, 1) * np.exp(-x * 1.9)
def choir(ns, d, a=.5): x = t(d); return low(sum(((x * hz(n) * q) % 1 - .5) for n in ns for q in (.996, 1, 1.005)), 1100) * np.clip(x / a, 0, 1) * np.clip((d - x) / .5, 0, 1) * .11
def bell(at, n, v=.5): x = t(1.4); b = (np.sin(2 * np.pi * hz(n) * x) + .4 * np.sin(2 * np.pi * hz(n) * 2.76 * x) * np.exp(-x * 5)) * np.exp(-x * 3.2) * .4; [put(at + i * 7.5, b, v * .42 ** i, (-.3, .3, -.4, .4)[i]) for i in range(4)]
def rise(at, d, v=.6): x = t(d); put(at, high(low(rng.normal(size=len(x)), 5000), 500) * (x / d) ** 3, v)
LINE = [(0, 76), (15, 72), (30, 69), (45, 71), (60, 72), (75, 71), (90, 67), (105, 64)]
def beat(a, b, v=1.0, busy=False):
    bars(a, b, (0,), 60, lambda at, q, n: (put(at, thump(120, 32, .4), 1.3 * v), put(at, sub((33, 29, 24, 28)[n % 4] + 12, 1.5, .5), .8 * v), put(at + 22.5, thump(110, 34, .3), .8 * v), put(at + 30, snare(.2), 1.1 * v)))
    bars(a, b, (0,), 7.5 if busy else 15, lambda at, q, n: put(at, tick(), .3 * v))
beat(0, 84, .9); [bell(o, n, .55) for o, n in LINE if o < 84]; put(0, choir((57, 60, 64), 3.0), .8); rise(50, 34 / 30, .7); put(44, low(rng.normal(size=int(1.2 * SR)), 300) * np.clip(t(1.2) * 3, 0, 1), .8)
put(84, swish(.35), 1.2); put(95, high(clank(), 900), 1.3); put(95, thump(150, 24, .9), 2.0); put(95, sub(33, 2.0, 1.2), 1.1); put(95, crash(1.3), .8); [put(97 + i * 2, high(low(rng.normal(size=int(.05 * SR)), 5000), 1500) * np.exp(-t(.05) * 60), .9 - i * .06) for i in range(9)]; [bell(o, n, .5) for o, n in ((118, 76), (128, 72), (138, 69))]
beat(150, 198, 1.0); [put(i, thump(80, 40, .2), .6) for i in range(150, 164, 5)]; put(164, thump(140, 30, .6), 1.5); [put(166 + i * 1.6, swish(.4), .5, (i % 5 - 2) * .2) for i in range(12)]
[put(198 + i * 2, swish(.18), .6) for i in range(6)]; [put(210 + i * 2.4, xylo(76 + (0, 3, 7, 10, 12, 15, 19)[i], .5), .45) for i in range(7)]; put(210, choir((57, 60, 64, 69), 2.4, .3), 1.1); beat(214, 270, .8); [bell(214 + o, n, .5) for o, n in LINE if o < 50]
rise(300, .8, 1.0); [put(i, thump(50, 36, .35), 1.0) for i in (272, 280, 292)]; put(355 - 0, sub(33, .01), 0); put(295, thump(150, 24, .9), 2.0); put(295, sub(33, 2.2, 1.5), 1.2); put(295, crash(1.5), .8); put(295, choir((57, 64, 69, 72), 1.3, .05), 1.6)
beat(330, 414, 1.15, True); [bell(330 + o, n + (12 if o % 30 else 0), .6) for o, n in LINE if o < 84]; put(330, choir((53, 57, 60, 65), 2.0), 1.4); put(388, choir((55, 59, 62, 67), 1.1, .2), 1.4); [put(i, swish(.5), .9) for i in (378, 404)]
x = t(1.6); put(414, low(rng.normal(size=len(x)), 1800) * np.clip(x * 6, 0, 1) * np.exp(-x * 1.4), 2.0); put(414, thump(150, 24, .9), 1.8); put(414, crash(1.4), .9); put(416, sub(28, 1.6, .8), 1.0); [put(420 + i * 4, boing(.2), .3) for i in range(5)]
[bell(462 + i * 15, n, .4) for i, n in enumerate((81, 76, 72, 69))]; put(474, xylo(93, .5), .5); put(488, reedy(57, .8) * np.linspace(1, .3, int(.8 * SR)) if len(reedy(57, .8)) == int(.8 * SR) else reedy(57, .8), .3)
[put(529 + i * 3, high(low(rng.normal(size=int(.06 * SR)), 6000), 1200) * np.exp(-t(.06) * 45), .7) for i in range(4)]; put(541, boing(.2), .3); y = t(1.5); put(549, high(low(rng.normal(size=len(y)), 3500), 700) * (.5 + .5 * np.sin(2 * np.pi * 11 * y)) * np.sin(np.pi * y / 1.5), .9)
put(549, choir((45, 52, 57, 60), 2.0, 1.0), 1.7); put(552, sub(21 + 12, 2.0, .2), 1.0); put(583, thump(150, 24, .9), 2.0); put(583, sub(28, 1.0, 1.0), 1.2); bell(583, 64, .7); save("fold", .05)
