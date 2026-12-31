"""Score for the umbrella in the DESERT: one drop, no customers, a wind, a falling cat, a waltz, and rain. Run: python sound/desert.py"""
from loop import *
N = 444; put = ring(N); K = ((57, 61, 64), (52, 56, 59), (50, 54, 57), (52, 56, 62))
def camel(a, b):
    i = 0
    while a < b: put(a, tuba((45, 40)[i % 2], .2), .7); put(a + 7, pluck((61, 64, 62, 56)[i % 4], .2, .5), .6, .2); put(a + 7, tick(), .3); a += 14; i += 1
def blow(a, sec, v=1.0): x = t(sec); put(a, low(rng.normal(size=len(x)), 1500) * np.sin(np.pi * x / sec) * (.7 + .3 * np.sin(x * 9)), 1.0 * v); put(a, whistle(62, sec * .9, 74), .22 * v)
def no(a): put(a, square(47, .14), .3); put(a + 5, square(42, .28), .32)
put(3, swish(.2), .9); put(4, thump(260, 120, .1), 1.1); put(8, whistle(88, .5, 70), .35); put(24, bubble(500, 1200, .12), 1.2); play(12, [(81, .1), (85, .1), (88, .2)], xylo, .6); camel(6, 74); no(44)
put(34, whistle(70, .7, 60), .22); put(58, whistle(74, .3, 58), .3); put(56, swish(.2), .6)
put(78, whistle(64, .35, 78), .35); put(92, swish(.22), 1.0); put(93, thump(260, 120, .1), 1.1); camel(92, 146); play(100, [(74, .12), (78, .2)], xylo, .6); put(112, reedy(50, .4), .7); put(125, thump(300, 120, .1), 1.4); put(126, boing(.35), .9); no(130); put(140, swish(.2), .6)
blow(150, 2.1, 1.3); put(161, swish(.2), .9); put(173, thump(320, 90, .12), 1.5); put(173, snap(), 1.1); [put(178 + j * 4, reedy(66 + j % 2 * 3, .1), .4) for j in range(6)]; put(184, whistle(66, .8, 88), .35); put(214, thump(180, 60, .2), 1.5)
play(220, [(64, .4), (61, .4), (57, .7)], lambda q, d: xylo(q, d + .6), .7); put(222, tuba(33, 1.0), .5)
put(256, whistle(94, 1.2, 62), .6); put(260, xylo(93, .3), .9); [put(262 + j * 5, snare(.05), .16 + j * .06) for j in range(5)]; put(284, swish(.3), .9)
put(292, thump(170, 44, .4), 1.9); put(292, crash(.6), .5); put(292, swish(.25), 1.0)
for j in range(5):
    c = K[j % 4]; a = 296 + j * 13.2; put(a, tuba(c[0] - 12, .3), .8); [put(a + 4.4 * z, pluck(c[z] + 12, .25, .5), .5, .2) for z in (1, 2)]
for j, q in enumerate((76, 81, 80, 78, 76, 73, 74, 78, 76, 73)): put(296 + j * 6.6, xylo(q, .5), .65, (-.3, .3)[j % 2])
put(362, thump(80, 30, .9), 1.8); put(362, crash(1.0), .4); x = t(2.7); put(362, high(low(rng.normal(size=len(x)), 5200), 900) * np.minimum(1, x * 6) * np.minimum(1, (2.72 - x) * 5), .3)
for q in (45, 57, 61, 64, 69): put(364, brass(q, 1.2), .24)
for j, q in enumerate((81, 85, 88, 93, 92, 88, 85, 88, 90, 86, 90, 88)): put(366 + j * 6, xylo(q, .4), .75, (-.3, .3)[j % 2])
for j in range(6): put(366 + j * 12, tuba((45, 40, 45, 38, 40, 45)[j] - 0, .22), .8); put(366 + j * 12, thump(110, 46, .18), .9); put(372 + j * 12, pluck((61, 56, 61, 54, 56, 64)[j] + 12, .22, .5), .6); put(372 + j * 12, snare(.05), .25)
put(N - 11, swish(.3), .6); save("desert", .01)
