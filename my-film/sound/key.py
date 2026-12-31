"""Score for KEY: three locks that say no, dust, three clicks, and a music box that plays again. Run: python sound/key.py"""
from loop import *
N = 450; put = ring(N); R = (50, 50, 53, 55)
def walk(a, b, up=0):
    i = 0
    while a < b: put(a, tuba(R[i // 2 % 4] - 12 + up, .18), .75 if i % 2 == 0 else .4); put(a + 6, pluck(62 + up + (0, 3, 7, 3)[i % 4], .2, .5), .6, .2); put(a, tick(), .3); a += 12; i += 1
def rattle(a, b):
    j = 0
    while a < b: put(a, clank(), .34 - j % 2 * .1, (-.3, .3)[j % 2]); a += 3.7; j += 1
def no(a): put(a, square(47, .16), .32); put(a + 6, square(42, .3), .34)
walk(4, 80); put(0, whistle(64, .3, 78), .35); put(12, clank(), .6); rattle(14, 40); no(26 + 8)
put(40, thump(200, 60, .25), 1.6); put(40, reedy(38, .5), .9); put(42, whistle(82, .55, 58), .4); put(62, boing(.3), .7); put(58, thump(240, 90, .12), 1.3); put(64, swish(.4), .7)
walk(86, 160, 2); put(84, swish(.35), .6); put(96, whistle(66, .3, 80), .35); put(108, clank(), .6); rattle(110, 130); put(116, thump(160, 120, .06), 1.1); no(118); put(132, whistle(84, .55, 60), .4); put(152, boing(.3), .7); put(154, swish(.4), .7)
walk(168, 200, 4); put(166, swish(.35), .6); put(178, whistle(68, .3, 82), .35); put(190, clank(), .6); rattle(192, 203); put(205, boing(.5), 1.1); put(206, thump(200, 40, .4), 2.0); put(206, crash(.7), .7); put(208, whistle(70, .5, 94), .45)
put(235, thump(170, 60, .25), 1.5); put(236, clank(), .5); put(241, clank(), .25); play(246, [(62, .4), (60, .4), (57, .8)], lambda q, d: xylo(q, d + .6), .6); put(226, low(rng.normal(size=int(3.8 * SR)), 300) * np.sin(np.pi * t(3.8) / 3.8), .5)
play(268, [(69, .14), (74, .3)], lambda q, d: xylo(q, d + .4), .7); put(300, whistle(66, .4, 80), .35); put(314, clank(), .7)
for j, m in enumerate((316, 326, 336)): [put(m + z * 1.4, tick(), .8) for z in range(4)]; put(m, snap(), .9); put(m, thump(300 + j * 60, 180, .07), 1.0); put(m + 1, xylo(62 + j * 5, .4), .5 + j * .1)
put(348, thump(150, 40, .5), 1.5); put(348, crash(1.0), .45)
for q in (50, 57, 62, 66, 69): put(348, brass(q, 1.3), .24)
T = (74, 78, 81, 86, 85, 81, 78, 81, 83, 79, 83, 88, 86, 81, 78, 74)
for j, q in enumerate(T): put(354 + j * 5.7, xylo(q, .7), .8, (-.3, .3)[j % 2]); put(354 + j * 5.7, pluck(q - 12, .3, .4), .3)
[put(354 + j * 17.1, tuba((38, 45, 43, 45, 38, 38)[j], .3), .7) for j in range(6)]; [put(360 + j * 17.1 + z * 5.7, pluck((62, 66)[z], .2, .5), .5, .2) for j in range(5) for z in range(2)]; put(N - 11, swish(.3), .6); save("key", .01)
