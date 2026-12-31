"""Score for SIX: a small waltz for somebody who has to go, and the same waltz as a march when he comes back. Our own tune. Run: python sound/six.py"""
from loop import *
N = 456; put = ring(N)
BONG, SIGN, LIFT, GRAB, SNAP, DROP, INSIDE, LAND, SLIP, HEAD, TURN, OUT, EIGHT, DIVE, NINE, QUEUE, FLOP, DOWN = 24, 38, 66, 82, 102, 126, 150, 162, 224, 246, 262, 290, 306, 324, 346, 374, 424, 436
TUNE = (67, 71, 74, 72, 71, 69, 74, 78, 81, 79)
def chord(a, c, sec=.6, v=.16): [put(a, brass(q, sec), v) for q in c]
def boom(a, big=1.0): put(a, thump(150, 38, .3), 1.5 * big); put(a, crash(1.2), .5 * big)
def rocket(a, p=0): put(a, whistle(72, .3, 96), .12, p); put(a + 7, high(rng.normal(size=int(SR * .5)), 2500) * np.exp(-t(.5) * 9), .3, p); [put(a + 8 + j * 1.6, tick(), .3, p) for j in range(5)]
# one minute to twelve
for j in range(4): put(j * 6, tick(), .8); put(j * 6, thump(300 + 60 * j, 180, .05), .5); put(j * 6, pluck(55 + j, .14, .3), .5)
put(2, bubble(300, 620, .1), .5); [put(4 + j * 5, bubble(500, 760, .05), .35, .4) for j in range(3)]
[put(BONG, bell(q, 2.4), v) for q, v in ((48, 1.0), (55, .6), (60, .7), (67, .4))]; boom(BONG, .8); rocket(BONG - 6, -.4); rocket(BONG, .4)
[put(BONG + 2 + j * 4, brass(q, .14), .34) for j, q in enumerate((67, 71, 74))]
# he has an idea
put(SIGN, boing(.3), .6); put(SIGN, snap(), .7)
for j, q in enumerate((60, 63, 66, 63, 60, 63, 66)): put(SIGN + 5 + j * 3.4, pluck(q, .12, .3), .6); j % 2 or put(SIGN + 5 + j * 3.4, tuba(q - 24, .12), .55)
put(LIFT - 10, whistle(86, .35, 62), .28); put(LIFT, snap(), .9); put(LIFT, swish(.25), .6); put(LIFT + 6, brass(55, .2, -1.2, .3), .5)
put(GRAB - 8, whistle(84, .3, 60), .28); put(GRAB, thump(220, 90, .1), 1.1)
x = t(20 / 30); put(GRAB, np.sin(2 * np.pi * np.cumsum(180 + 460 * (x / x[-1]) ** 2) / SR) * (1 + .5 * np.sin(2 * np.pi * 17 * x)) * .3, .5)
[put(GRAB + 2 + j * 2, snare(.03), .2 + .03 * j) for j in range(9)]; put(SNAP, snap(), 1.3); put(SNAP, boing(.4), .8); put(SNAP, thump(240, 60, .12), 1.2)
# goodbye, and hello
[put(SNAP + 4 + j * 4, reedy(q, .22), .36) for j, q in enumerate((74, 72, 71, 67, 66))]; put(106, whistle(62, .5, 82), .24, .4)
put(DROP - 2, thump(180, 60, .14), 1.2, .4); boom(DROP, .8); put(DROP, clank(), .3); rocket(DROP - 6, .4); rocket(DROP + 3, -.4); chord(DROP, (55, 59, 62, 67), .5, .2)
[put(DROP + 1 + j * 3.4, bell(q, .7), .4) for j, q in enumerate((79, 83, 86, 91))]; put(138, whistle(76, .4, 54), .22)
# ten years are long
put(LAND, thump(140, 40, .2), 1.4); put(LAND + 1, pluck(43, .3, .4), .5)
for j, q in enumerate((67, 71, 74, 72, 71)): put(168 + j * 10, bell(q - 12, 1.5), .5); put(168 + j * 10, reedy(q, .32), .16)
for a, c in ((168, (43, 58, 62)), (188, (48, 60, 63)), (206, (45, 57, 60))): put(a, tuba(c[0], .5), .6); [put(a + 6 + i * 6, pluck(q, .3, .5), .4) for i, q in enumerate(c[1:])]
for j in range(6): put(171 + j * 2.2, high(rng.normal(size=int(SR * .05)), 3500) * np.exp(-t(.05) * 40), .35, .2)
for a, v in ((210, .9), (217, .6), (SLIP, .5)): put(a, thump(520, 260, .06), v); put(a, bubble(600, 900, .05), .3)
# he slips
put(SLIP, whistle(64, .7, 96), .42); [put(SLIP + j * 2.6, pluck(60 + j * 2, .08, .3), .6) for j in range(8)]; boom(HEAD, 1.1); put(HEAD, boing(.6), .9)
[put(HEAD + 4 + j * 2.6, bell(q, .3), .28, (-.4, .4)[j % 2]) for j, q in enumerate((91, 95, 91, 95))]
put(TURN - 6, bubble(260, 1100, .24), .9); put(TURN + 2, bell(91, 1.6), .7); put(TURN + 2, bell(98, 1.6), .4); [put(TURN + 4 + j * 2, tick(), .6) for j in range(3)]
put(TURN + 12, snap(), 1.2); chord(TURN + 12, (55, 59, 62, 67, 74), .7, .2); put(TURN + 12, crash(.9), .4); put(TURN + 12, thump(180, 60, .14), 1.3)
[put(TURN + 13 + j * 3, bell(q, .6), .42) for j, q in enumerate((79, 83, 86, 91, 95))]
# two years in two seconds
for j in range(27): put(OUT + 2 + j * 2, tick(), .55); j % 3 or put(OUT + 2 + j * 2, tuba((43, 50, 45, 52, 47, 54, 48, 55, 50)[j // 3], .1), .75)
put(OUT + 6, snap(), .8); put(OUT + 6, whistle(66, .3, 92), .26); put(EIGHT + 2, thump(190, 70, .12), 1.2); put(EIGHT + 2, boing(.25), .6); put(DIVE - 6, snap(), .8); put(DIVE - 6, whistle(66, .3, 92), .26); put(DIVE, whistle(92, .3, 58), .26); put(DIVE + 8, snap(), 1.1)
[put(DIVE + 9 + j * 1.6, snare(.03), .18 + .035 * j) for j in range(8)]
# back
boom(NINE, 1.25); rocket(NINE - 6, .4); rocket(NINE - 1, -.4); rocket(NINE + 8, .3); rocket(NINE + 22, -.3)
for j, q in enumerate(TUNE): put(NINE + j * 5.4, bell(q + 12, .9), .5, (-.25, .25)[j % 2]); put(NINE + j * 5.4, brass(q, .2), .24)
for a, c in ((NINE, (43, 55, 59, 62)), (NINE + 13.5, (48, 55, 60, 64)), (NINE + 27, (50, 57, 62, 66)), (NINE + 40.5, (43, 55, 59, 62))): chord(a, c[1:], .4, .16); put(a, tuba(c[0], .16), .85); put(a + 5.4, snap(), .5); put(a + 8, tuba(c[0] + 7, .14), .7); put(a + 10.8, snap(), .5)
# the real one
[put(QUEUE + 2 + j * 5, bubble(420, 640, .05), .4, .4) for j in range(3)]; put(QUEUE + 18, brass(58, .3, -1, .3), .5); put(QUEUE + 18, brass(64, .3, -1, .3), .4); put(QUEUE + 18, snap(), .6)
for j in range(9): put(396 + j * 3.2, pluck(52 + j, .09, .3), .45 + .03 * j); put(396 + j * 3.2, bubble(300 + j * 20, 420 + j * 40, .06), .25)
put(FLOP, whistle(90, .4, 56), .4); boom(DOWN, 1.0); put(DOWN, boing(.4), .6)
x = t(.72); put(FLOP + 5, np.sin(2 * np.pi * np.cumsum(900 - 700 * (x / x[-1])) / SR) * np.sin(np.pi * x / x[-1]) * .22, .6); [put(FLOP + 5 + j * 1.7, tick(), .6) for j in range(12)]
put(448, whistle(60, .2, 72), .2)
save("six", .01)
