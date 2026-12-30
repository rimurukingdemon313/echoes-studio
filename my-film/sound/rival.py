"""Score for RIVAL: two shy notes, a swagger, a storm, and one leaf. Run: python sound/rival.py"""
from loop import *
N = 404; put = ring(N)
put(0, whistle(96, .36, 62), .6); put(0, xylo(76, .3), .5); put(5, xylo(79, .3), .5); put(11, crash(.8), .8); put(11, thump(170, 36, .5), 2.0); put(14, whistle(62, .4, 84), .35); put(27, thump(220, 90, .12), .9)
B = (40, 40, 43, 45, 40, 40, 47, 45)
for i in range(19):
    a = 30 + i * 7.6; put(a, tuba(B[i % 8] - 4, .18), .95); put(a, thump(120, 46, .15), .8) if i % 2 == 0 else put(a, snare(.07), .55); put(a + 3.8, tick(), .35)
    if i % 4 in (1, 3): put(a, square(B[i % 8] + 20, .09), .22)
for T, q in ((42, 64), (98, 66)): play(T, [(q, .09), (q + 4, .09), (q + 7, .09), (q + 12, .32)], lambda n, d: brass(n - 12, d + .08), .55); [put(T + j * 3, xylo(q + 24 + j * 2, .3), .35) for j in range(5)]
put(66, bubble(500, 800, .1), .8); put(70, pluck(76, .3), .5); [put(82 + j * 5, xylo((76, 74, 71, 67)[j], .3), .5) for j in range(4)]; put(90, square(43, .3), .4)
[put(112 + j * 2.4, high(low(rng.normal(size=int(.05 * SR)), 5000), 1500) * np.exp(-t(.05) * 40), .55, -.4) for j in range(16)]; play(150, [(64, .26), (60, .26), (57, .3)], lambda n, d: brass(n - 12, d + .1), .4)
# the storm
put(174, low(rng.normal(size=int(1.4 * SR)), 500) * np.exp(-t(1.4) * 2.4), 3.0); put(175, crash(.9), .9); put(176, thump(90, 28, .7), 2.0)
rain = high(low(rng.normal(size=int(5.1 * SR)), 5200), 900); put(177, rain * np.minimum(1, t(5.1) * 4) * np.minimum(1, (5.1 - t(5.1)) * 2), .16)
[put(188 + j * 4, bubble(900 - j * 60, 500 - j * 30, .09), .7) for j in range(10)]; put(190, whistle(80, 1.2, 52), .4); put(198, clank(), .3); put(214, clank(), .55); put(218, clank(), .3); put(236, boing(.6), 1.2); put(237, whistle(60, .7, 92), .5)
play(244, [(64, .2), (62, .2), (57, .36)], lambda n, d: xylo(n + 12, d + .4), .55); put(262, swish(.35), .9)
for j, q in enumerate((57, 60, 64, 67, 69, 72, 76, 79)): put(268 + j * 6, pluck(q, .5, .5), .8); put(268 + j * 6, xylo(q + 12, .4), .3)
put(318, whistle(66, .4, 86), .4)
put(330, thump(150, 40, .5), 1.6); put(330, crash(1.0), .5)
for q in (45, 57, 61, 64, 69): put(330, brass(q, 2.1), .34); put(330, pluck(q + 12, 1.6, .5), .5)
play(336, [(81, .12), (85, .12), (88, .12), (93, .5)], lambda q, d: xylo(q, d + .4), .8); [put(336 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(5)]; save("rival", .01)
