"""Score for PUSH: tiptoes, a stare, and a crash, three sizes of it. Run: python sound/push.py"""
from loop import *
N = 396; put = ring(N); TIP = (57, 60, 64, 63, 62, 59, 56, 59)
def tip(a, b, up=0, st=0):
    i = st
    while a < b: put(a, pluck(TIP[i % 8] + up, .22, .5), .95, (-.2, .2)[i % 2]); put(a, tuba(TIP[i % 8] - 24 + up, .12), .6 if i % 2 == 0 else 0); put(a + 3.5, tick(), .3); a += 7; i += 1
def shove(a, big=1.0): put(a, swish(.22), .8 * big); put(a + 9, whistle(86 - 6 * big, .4, 54), .4)
def smash(a, big=1.0): put(a, thump(180 / big, 38, .3 + .1 * big), 1.6); put(a, crash(.4 + .3 * big), .8); [put(a + 1 + j * 2, clank(), .32 - j * .05, (-.4, .4)[j % 2]) for j in range(5)]
def giggle(a, up=0): play(a, [(76 + up, .07), (79 + up, .07), (83 + up, .16)], lambda q, d: xylo(q, d + .25), .55)
def no(a, n, deep=0): [put(a + j * 5, reedy(53 - deep, .2 if j < n - 1 else .3), .75) for j in range(n)]
shove(8, .8); [put(31 + j * 6, thump(420 - j * 20, 200, .07), 1.0 - j * .2) for j in range(4)]; giggle(20)
tip(36, 58); no(42, 1); shove(60); smash(83); giggle(72)
tip(86, 106, 1, 3); no(90, 2); shove(108); smash(131, 1.1); giggle(120, 1)
put(140, low(rng.normal(size=int(1.0 * SR)), 1800) * np.sin(np.pi * t(1.0)), .9); put(140, whistle(50, .8, 82), .4); [put(142 + j * 3, xylo(60 + j * 4, .4), .4) for j in range(8)]
[put(168 + j * 2, thump(90, 60, .05), .55) for j in range(22)]; tip(166, 194, -3); no(178, 2, 5); shove(196, 1.2); put(217, low(rng.normal(size=int(.9 * SR)), 1500) * np.exp(-t(.9) * 4), 2.4); put(217, thump(90, 34, .5), 1.8); put(220, bubble(200, 700, .3), 1.2); giggle(208, -2)
put(236, low(rng.normal(size=int(1.0 * SR)), 1800) * np.sin(np.pi * t(1.0)), .9); put(236, whistle(46, .8, 78), .4); [put(238 + j * 3, xylo(56 + j * 4, .5), .4) for j in range(8)]
for q in (45, 52, 57): put(262, brass(q, 1.7), .22)
put(276, brass(55, 1.3, -1, .5), .5); put(276, whistle(74, 1.3, 70), .25); [put(284 + j * 6, snare(.05), .16 + j * .07) for j in range(5)]; put(316, thump(60, 40, .1), .4)
put(318, thump(120, 30, .6), 2.0); put(318, crash(.8), .7); put(322, whistle(92, 1.75, 50), .5); x = t(1.6); put(328, low(rng.normal(size=len(x)), 2600) * np.minimum(1, x * 3) * (1 - x / 1.7), .7); [put(334 + j * 5, xylo(93 - j * 4, .25), .35, (-.5, .5)[j % 2]) for j in range(8)]
put(376, thump(400, 170, .1), 1.5); put(376, xylo(88, .5), .7); [put(376 + (6.6, 10)[j], thump(420, 200, .06), .9 - j * .3) for j in range(2)]; put(386, pluck(57, .3), .8); put(391, pluck(60, .3), .8)
save("push", .01)
