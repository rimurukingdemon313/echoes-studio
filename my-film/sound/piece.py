"""Score for PIECE: a bouncing march, three wrong holes, a click. Run: python sound/piece.py"""
from loop import *
N = 440; put = ring(N); K = ((55, 59, 62), (52, 55, 59), (48, 52, 55), (50, 54, 57))
for i in range(44):
    a = i * 7.6
    if a > 262: break
    c = K[i // 8 % 4]
    if i % 2 == 0: put(a, tuba(c[(0, 2)[i // 2 % 2]] - 12, .2), .85); put(a, thump(120, 46, .16), .7)
    else: put(a, snare(.06), .4)
    put(a, xylo(c[(0, 1, 2, 1, 0, 2, 1, 2)[i % 8]] + 24, .2), .4, (-.3, .3)[i % 2])
for T, bad in ((-6, 0), (86, 1), (178, 2)):
    if T > 0: put(T, swish(.3), .8)
    put(T + 16, whistle(84, .4, 64), .35); put(T + 30, thump(230, 80, .14), 1.2); put(T + 34, square(46, .14), .5); put(T + 39, square(42, .26), .55)
    [put(T + 34 + j * 3, clank() if bad == 2 else snap(), .3 if bad == 2 else .9) for j in range(5)]; put(T + 50, whistle(60, .5, 86), .3); put(T + 66, boing(.35), .8)
put(36, high(low(rng.normal(size=int(.28 * SR)), 3000), 500) * np.linspace(0, 1, int(.28 * SR)) ** 2, .7); put(44, crash(.35), .9); put(44, low(rng.normal(size=int(.3 * SR)), 2400) * np.exp(-t(.3) * 12), 1.6)
play(268, [(67, .28), (66, .28), (62, .5)], lambda q, d: brass(q - 12, d + .1), .4); put(272, swish(.4), .7); put(300, whistle(82, .4, 62), .3); put(314, thump(220, 90, .12), 1.0); put(317, square(58, .1), .4); put(323, square(65, .16), .4)
put(340, swish(.45), 1.0); put(346, whistle(72, .5, 91), .3); put(366, snap(), 2.2); put(366, thump(160, 40, .5), 1.6); put(366, crash(1.0), .5)
for q in (43, 55, 59, 62, 67): put(366, brass(q, 2.1), .34); put(366, pluck(q + 12, 1.5, .5), .5)
play(372, [(79, .12), (83, .12), (86, .12), (91, .5)], lambda q, d: xylo(q, d + .4), .8); [put(372 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(5)]; save("piece", .01)
