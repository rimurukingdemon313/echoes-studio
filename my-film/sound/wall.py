"""Score for WALL: left ear him, right ear her, and one bump in the middle. Run: python sound/wall.py"""
from loop import *
N = 436; put = ring(N); K = ((48, 52, 55, 60), (45, 48, 52, 57), (53, 57, 60, 65), (55, 59, 62, 67))
for i in range(31):
    a = i * 7.6; c = K[i // 8 % 4]
    if i % 2 == 0: put(a, tuba(c[0] - 12, .2), .8); put(a, thump(120, 46, .16), .7)
    put(a, xylo(c[(0, 2, 1, 3, 2, 3, 1, 2)[i % 8]] + 24, .25), .45, (-.8, .8)[i // 2 % 2]); put(a + 3.8, tick(), .3)
[put(j * 5, thump(300, 200, .06), .7, (-.6, .6)[j % 2]) for j in range(3)]
for T in (16, 92):
    put(T, whistle(88, .5, 60), .4); put(T + 15, whistle(62, .5, 88), .35); [put(T + 4 + j * 4, low(rng.normal(size=int(.09 * SR)), 900) * np.exp(-t(.09) * 20), 1.3) for j in range(6)]; put(T + 30, thump(200, 60, .16), 1.2)
    put(T + 33, square(58, .1), .4, -.6); put(T + 37, square(63, .1), .4, .6); put(T + 48, boing(.3), .5)
put(172, whistle(92, .55, 60), .5); put(189, crash(.6), .8); put(189, thump(180, 44, .4), 1.9); put(190, clank(), .4); put(194, whistle(56, .5, 84), .35); put(207, thump(120, 40, .3), 1.5); put(214, square(42, .3), .45)
play(240, [(67, .32), (65, .32), (64, .32), (60, .7)], lambda q, d: brass(q - 12, d + .1), .45); [put(262 + j * 10, xylo((79, 76, 72, 71)[j], .5), .35, (-.6, .6)[j % 2]) for j in range(4)]
[put(280 + j * 6, snap(), .5 + j * .3) for j in range(4)]; put(304, high(low(rng.normal(size=int(.7 * SR)), 4200), 700) * np.exp(-t(.7) * 3), 1.3); put(306, crash(.8), .7); put(312, thump(130, 36, .5), 1.7)
[put(322 + j * 5, xylo((72, 76, 79, 84)[j], .4), .5) for j in range(4)]; put(340, whistle(66, .5, 86), .4)
put(356, thump(150, 40, .5), 1.6); put(356, crash(1.0), .5)
for q in (48, 60, 64, 67, 72): put(356, brass(q, 2.1), .34); put(356, pluck(q + 12, 1.6, .5), .5)
play(362, [(84, .12), (88, .12), (91, .12), (96, .5)], lambda q, d: xylo(q, d + .4), .8); [put(362 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(5)]; save("wall", .01)
