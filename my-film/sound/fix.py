"""Score for FIX: a crack, three repairs that sound wrong, a music box, and gold. Run: python sound/fix.py"""
from loop import *
N = 456; put = ring(N); K = ((57, 60, 64), (53, 57, 60), (50, 53, 57), (52, 56, 59))
put(0, xylo(84, .3), .5); put(6, crash(.7), .7); put(6, thump(190, 50, .35), 1.6); put(8, square(44, .3), .35)
for i in range(22):
    a = 28 + i * 12
    if 98 < a < 108 or 262 < a < 276: continue
    c = K[i // 4 % 4]; put(a, tuba(c[0] - 24, .26), .7 if i % 2 == 0 else .35); put(a + 6, pluck(c[1 + i % 2], .3, .5), .6, .2); put(a, tick(), .3)
put(44, swish(.4), .9); put(62, snap(), 1.4); play(66, [(72, .12), (76, .2)], xylo, .6); [put(84 + j * 4, square(50 + j, .06), .22) for j in range(4)]; put(100, snap(), 2.0); put(100, thump(240, 80, .2), 1.2); put(104, square(42, .3), .5)
put(130, whistle(76, .4, 64), .25); put(144, bubble(240, 420, .3), 1.0); put(156, bubble(420, 700, .15), .7); play(158, [(74, .12), (77, .2)], xylo, .6); put(172, whistle(70, .95, 46), .4); put(194, square(41, .3), .5)
[put(218 + j * 5, clank(), .22) for j in range(7)]; put(250, whistle(62, .6, 50), .35); put(268, boing(.6), 1.0); put(268, thump(150, 36, .4), 1.7); put(268, crash(.6), .4); put(278, square(40, .35), .5)
play(286, [(69, .3), (68, .3), (65, .3), (64, .6)], lambda q, d: brass(q - 12, d + .1), .42)
[put(304 + j * 5, pluck(79 + j % 2 * 3, .1, .3), .5) for j in range(5)]
for j, q in enumerate((72, 76, 79, 84, 83, 79, 76, 72)): put(330 + j * 5, xylo(q, .5), .55, (-.3, .3)[j % 2])
put(344, whistle(60, .85, 84), .3)
put(370, thump(150, 40, .5), 1.6); put(370, crash(1.0), .5)
for q in (45, 57, 61, 64, 69): put(370, brass(q, 2.1), .34); put(370, pluck(q + 12, 1.6, .5), .5)
play(376, [(81, .12), (85, .12), (88, .12), (93, .5)], lambda q, d: xylo(q, d + .4), .8); [put(376 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(5)]; save("fix", .01)
