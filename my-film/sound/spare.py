"""Score for SPARE: a road song upstairs, one lonely reed downstairs, and for eighty frames the song is his. Run: python sound/spare.py"""
from loop import *
N = 456; put = ring(N)
SONG = (72, 76, 79, 76, 81, 79, 76, 74, 77, 81, 84, 81, 83, 79, 74, 77)
def road(a, b, v, up=0, step=6.5, full=False):
    j = 0
    while a < b - 1:
        root = (48, 53, 55, 48)[(j // 4) % 4]; put(a, tuba(root - 12 + (0, 7, 0, 7)[j % 4] + up, .16), .8 * v); put(a, thump(120, 50, .07), .7 * v); put(a + step / 2, snap(), .5 * v); put(a + step / 2, pluck(root + 16 + up, .16, .5), .5 * v)
        q = SONG[j % 16] + up; put(a, bell(q, .5) if full else xylo(q, .25), .6 * v); full and put(a, brass(q - 12, .24), .34 * v); full and put(a + step / 2, bell(q + 12, .3), .2 * v); a += step; j += 1
# upstairs they sing; downstairs he hears it through the floor
road(0, 98, .8); [put(28 * i + 13, reedy((64, 62, 60, 59)[i], .3), .26) for i in range(4)]; [put(a, scr, .5) for a, scr in ((28, tick()), (54, tick()), (80, tick()))]
put(92, whistle(90, .28, 76), .3); put(100, thump(220, 40, .3), 2.0); put(100, crash(.5), .7); put(101, whistle(84, .8, 44), .32); [put(106 + j * 3, brass(58 - j * 2, .14, -.8, .3), .26) for j in range(4)]; put(114, low(rng.normal(size=int(.3 * SR)), 900) * np.sin(np.pi * t(.3) / .3), .7)
# the lid opens
[put(128 + j * 2.2, bell(q, 1.2), .5) for j, q in enumerate((60, 67, 72, 76, 79, 84))]; [put(128, brass(q, .7), .16) for q in (48, 60, 64, 67)]; put(136, whistle(88, .4, 66), .26); [put(139 + j * 3, bubble(400 + 80 * j, 760 + 120 * j, .07), .6) for j in range(3)]
put(149, snap(), 1.0); put(150, whistle(60, .4, 86), .34); put(152, swish(.3), .6); [put(160 + j * 2, pluck(60 + 3 * j, .1, .4), .5) for j in range(5)]
put(170, clank(), .7); put(170, thump(240, 80, .1), 1.4); put(171, boing(.35), .6); [put(174 + j * 1.3, snare(.05), .16 + .07 * j) for j in range(6)]
# his day
put(182, crash(1.2), .55); road(182, 262, 1.05, 0, 5.2, True); x = t(2.1); put(182, low(np.sign(np.sin(2 * np.pi * (70 + 9 * x) * x)) * .4 + rng.normal(size=len(x)) * .25, 700) * np.minimum(1, (2.1 - x) * 6), .22)
put(204, swish(.25), .5); put(225, swish(.25), .5); put(246, boing(.4), .5); put(246, whistle(64, .5, 95), .34); [put(247 + j * 1.8, bell(q, .9), .36, (-.4, .4)[j % 2]) for j, q in enumerate((79, 84, 88, 91, 96, 100))]
put(261, high(snap(), 1500), 1.6); put(262, clank(), .5); put(264, high(rng.normal(size=int(.22 * SR)), 3000) * np.linspace(1, 0, int(.22 * SR)), .4); [put(266, bell(q, 1.4), .3) for q in (72, 76, 79)]
# the shop
[put(286 + j * 6, tuba((41, 48)[j % 2], .16), .6) for j in range(5)]; [put(286 + j * 6, brass((65, 64, 60, 62, 65)[j], .14), .28) for j in range(5)]; put(290, whistle(86, .28, 62), .24); put(298, snap(), .9); put(299, whistle(76, .5, 92), .26); put(300, brass(56, .4, -2, .2), .3); put(310, clank(), .6); put(310, thump(230, 90, .09), 1.0)
for j, q in enumerate((72, 71, 67, 64)): put(319 + j * 5.5, reedy(q, .3), .3); put(319 + j * 5.5, tuba(q - 24, .2), .35)
put(333, thump(200, 80, .1), .9); put(344, thump(120, 34, .4), 2.0); put(344, clank(), .5); put(346, low(rng.normal(size=int(.4 * SR)), 500) * np.linspace(1, 0, int(.4 * SR)), .6)
put(350, reedy(60, .4), .3); put(357, reedy(59, .4), .28)
# the picture
put(362, swish(.3), .5); put(372, thump(420, 260, .04), 1.2); put(372, bell(84, 1.2), .6)
for j, q in enumerate((72, 76, 79, 84, 83, 79, 84)): put(376 + j * 5.6, bell(q, 1.0), .46); put(376 + j * 5.6, reedy(q - 12, .24), .2); j % 2 == 0 and put(376 + j * 5.6, tuba((36, 41, 43, 36)[j // 2], .2), .6); j < 4 and put(379 + j * 7.6, thump(280, 140, .05), .6)
put(416, swish(.4), .5); [put(420 + j * 6.5, a, .55 + .06 * j) for j, a in enumerate((thump(120, 50, .07),) * 5)]; [put(420 + j * 6.5, tuba((36, 43, 41, 43, 43)[j], .16), .5 + .05 * j) for j in range(5)]; [put(423.2 + j * 6.5, snap(), .3) for j in range(5)]
save("spare", .01)
