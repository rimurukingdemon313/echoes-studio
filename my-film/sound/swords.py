"""Score for SWORDS: a chase, two blades, a long back, one breath, two cuts, and relief. No words. Run: python sound/swords.py"""
from mini import *
N = 630; song(N); A = [0, 90, 150, 240, 360, 426, 495, 630]
def drums(a, b, v=1.0, st=5): bars(a, b, (0,), st * 4, lambda at, q, n: (put(at, thump(95, 34, .35), 1.2 * v), put(at + st * 2, snare(), .6 * v), put(at + st * 3, thump(110, 40, .25), .8 * v))); bars(a, b, (0,), st, lambda at, q, n: put(at, tick(), .3 * v))
def strings(a, b, r, v=1.0, st=5): walk(a, b, r, lambda n: reedy(n, .14), .32 * v, (0, 3, 7, 3, 10, 7, 3, 0), st); walk(a, b, r, lambda n: tuba(n - 24, .25), .9 * v, (0, 0), st * 2)
def horn(at, notes, v=.7): play(at, notes, brass, v)
drums(0, 90); strings(0, 90, (57, 57, 60, 62)); horn(8, [(57, .3), (64, .3), (62, .15), (60, .15), (64, .6)])
for b in (26, 56, 80): put(b, high(clank(), 900), .9); put(b, thump(140, 34, .3), 1.4); put(b - 8, reedy(33, .4), .5)
[put(i, thump(180, 90, .08), .4, .4) for i in np.arange(0, 90, 6.5)]
drop(90, 1.0); put(98, high(clank(), 3000), .9); put(101, high(clank(), 3600), .8); put(102, xylo(100, 1.0), .5); [put(108 + i * 4, snare(), .15 + i * .1) for i in range(5)]; put(125, thump(120, 30, .7), 1.8); horn(125, [(57, .1), (64, .1), (69, .5)], .9)
drums(150, 240, 1.0, 4.5); strings(150, 240, (62, 62, 65, 60), 1.1, 4.5); put(162, low(rng.normal(size=int(1.8 * SR)), 1100) * np.clip(t(1.8) * 5, 0, 1) * np.exp(-t(1.8) * .9), 1.5); put(172, swish(.5), .8); put(208, swish(.35), .9); put(208, whistle(66, .8, 88), .25)
drums(240, 360, 1.15, 4); strings(240, 360, (57, 60, 65, 67), 1.2, 4); horn(244, [(69, .35), (72, .17), (76, .5), (74, .17), (72, .17), (74, .35), (69, .7)], .75); [put(i, thump(200, 100, .07), .35) for i in np.arange(240, 360, 5.5)]; [put(i, swish(.25), .6) for i in (262, 292, 322, 350)]
n = 66 / 30; x = t(n); put(360, (np.sin(2 * np.pi * 220 * x) + np.sin(2 * np.pi * 330 * x) + .6 * np.sin(2 * np.pi * 440 * x)) * np.clip(x * 3, 0, 1) * .22, .8); [put(360 + i * 22, thump(58, 40, .3), 1.0) for i in range(3)]; put(368, swish(.8), .5); put(412, high(clank(), 3400), .6); [put(404 + i * 3, tick(), .1 + i * .05) for i in range(7)]
for c, v in ((432, 1.0), (440, 1.4)): put(c, high(clank(), 2600), 1.2 * v); put(c, high(rng.normal(size=int(.18 * SR)), 3000) * np.exp(-t(.18) * 22), .8 * v); put(c, thump(160, 26, .7), 1.6 * v)
put(440, crash(1.0), .8); put(466, whistle(84, .7, 60), .25); put(489, xylo(60, .2), .5)
for i, a in enumerate(range(495, 625, 30)): r = (65, 60, 62, 65, 60)[i]; [put(a + j * 7.5, xylo(r + 12 + (0, 4, 7, 12)[j], .4), .5) for j in range(4)]; [put(a + j * 15, tuba(r - 12 + j * 7, .4), .7) for j in range(2)]; [put(a + 7.5 + j * 15, snap(), .4) for j in range(2)]
put(497, reedy(48, 1.0), .3); [put(573 + i * 7, boing(.3), .6) for i in range(2)]; put(585, ding if False else xylo(88, .6), .7); save("swords", .05)
