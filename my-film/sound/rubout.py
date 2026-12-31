"""Score for RUBOUT: a lullaby with a squeak in it, a scribble that roars, and an eraser on ice. Run: python sound/rubout.py"""
from loop import *
N = 456; put = ring(N)
def rub(a, sec, v=.6, rate=15): x = t(sec); put(a, high(low(rng.normal(size=len(x)), 3600), 500) * np.abs(np.sin(x * rate)) ** 1.5 * np.minimum(1, x * 30) * np.minimum(1, (sec - x) * 30), v)
def pencil(a, sec, v=.5): x = t(sec); put(a, high(rng.normal(size=len(x)), 2500) * (.3 + .7 * np.abs(np.sin(x * 34))) * np.minimum(1, x * 40) * np.minimum(1, (sec - x) * 40), v * .32)
def chord(a, c, sec=.6, v=.17): [put(a, brass(q, sec), v) for q in c]; put(a, tuba(c[0] - 12, sec * .7), .75)
# hug one
chord(0, (48, 60, 64, 67), .4, .15); [put(i * 5, bell(q, .9), .42) for i, q in enumerate((79, 84))]; rub(6, .55, .9); [put(7 + i * 4, whistle(72 + i, .12, 78 + i), .2) for i in range(4)]
put(22, bubble(900, 300, .12), .9); put(24, whistle(86, .4, 58), .32); put(34, thump(300, 180, .05), .7); put(34, xylo(72, .2), .5); [put(26 + i * 4, brass(q, .16, -.8, .25), .3) for i, q in enumerate((59, 56))]
# hug two
[put(30 + i * 3.6, pluck(q, .16, .5), .6) for i, q in enumerate((67, 71, 74, 79))]; [put(45 + i * 3.2, bell(q, .4), .34) for i, q in enumerate((76, 79, 83, 79, 76))]; rub(50, .44, .9, 19); put(63, bubble(800, 260, .12), .9); put(66, brass(56, .3, -1.6, .3), .34); put(78, xylo(84, .3), .7); put(78, thump(420, 260, .04), .6)
# everybody runs
for i in range(8): put(73 + i * 2.6, pluck((60, 72)[i % 2] + i, .07, .3), .6); put(73 + i * 2.6, snare(.03), .22)
[put(a, whistle(84 + 2 * i, .34, 94), .22) for i, a in enumerate((73, 76, 79))]
for i, (a, q) in enumerate(((96, 69), (102, 67), (108, 64), (115, 60))): put(a, reedy(q, .34), .36); put(a, tuba(q - 24, .26), .36)
# the scribble grows
x = t(2.2); put(120, low(np.sign(np.sin(2 * np.pi * (34 + 14 * x) * x)) * .5 + rng.normal(size=len(x)) * .6, 480) * np.minimum(1, x / 1.6) * np.minimum(1, (2.2 - x) * 5), .5); pencil(122, 1.5, .4)
for i in range(10): put(124 + i * 4.6, thump(100, 40, .1), .5 + .08 * i); put(124 + i * 4.6, tuba(29 + i, .14), .4 + .05 * i)
[put(130 + i * 3, pluck(74 - i, .07, .3), .4) for i in range(8)]; [put(150, brass(q, .7, -.6, .3), .3) for q in (40, 46, 52)]; put(162, brass(39, .4, -1, .4), .4)
# he looks at his hands
[put(171 + i * 2.6, bell(q, .9), .4) for i, q in enumerate((72, 76, 79))]; put(178, bell(88, 1.2), .6); put(178, boing(.3), .4); put(184, snare(.12), .5); put(188, whistle(58, .3, 90), .36); put(188, swish(.35), .8)
# on ice
put(194, crash(1.1), .34); rub(194, 1.95, .6, 22); TUNE = (84, 88, 91, 88, 93, 91, 88, 86, 89, 93, 96)
for i in range(11):
    a = 194 + i * 5.3; put(a, tuba((36, 43, 41, 43)[i % 4] + (0, 0, 2)[i // 4], .15), .66); put(a, thump(130, 48, .08), .66); put(a + 2.65, snap(), .6); put(a, bell(TUNE[i], .5), .46); put(a, brass(TUNE[i] - 12, .2), .25); put(a + 2.65, pluck(TUNE[i] - 5, .1, .5), .4)
put(252, bubble(300, 1200, .12), 1.0); put(253, crash(.7), .35); put(264, thump(200, 60, .14), 1.3); put(266, bubble(600, 400, .08), .6); chord(264, (48, 60, 64, 67), .34, .2); [put(265 + i * 2.6, bell(q, .6), .4) for i, q in enumerate((79, 84, 88))]
put(277, reedy(67, .22), .34); put(283, reedy(63, .34), .34); put(283, tuba(39, .3), .4)
# the pencil
pencil(292, .6, .7); [put(292 + i * 3, bell(q, .6), .36) for i, q in enumerate((60, 64, 67, 72, 76, 79))]; pencil(308, .4, .6); [put(309 + i * 2.8, bell(q, .5), .34) for i, q in enumerate((81, 84, 88))]; pencil(322, .4, .6); [put(322 + i * 2.6, xylo(q, .2), .5) for i, q in enumerate((72, 74, 76, 79))]
put(334, swish(.2), .5); put(338, snap(), 1.0); put(338, bell(91, .9), .6); put(341, snap(), 1.0); put(341, bell(96, .9), .5)
[put(343 + i * 1.7, pluck(64 + i, .06, .3), .4) for i in range(4)]; [put(350 + i * 1.9, snare(.03), .1 + .02 * i) for i in range(8)]; put(350, reedy(62, .4), .2)
# she is still there
put(366, crash(1.4), .36); SONG = (84, 88, 91, 96, 95, 91, 93, 91, 88)
for i, q in enumerate(SONG): a = 366 + i * 5.4; put(a, bell(q, 1.0), .46, (-.3, .3)[i % 2]); put(a, brass(q - 12, .24), .24); i % 2 or put(a, thump(120, 50, .08), .7); i % 2 and put(a, snap(), .6)
for a, c in ((366, (48, 60, 64, 67)), (377, (53, 57, 60, 65)), (388, (55, 59, 62, 67)), (399, (48, 60, 64, 72))): chord(a, c, .5, .14)
[put(414 + i * 3.4, xylo(q, .2), .55) for i, q in enumerate((79, 76, 72, 76, 74))]; put(424, whistle(70, .24, 80), .22); put(432, whistle(78, .3, 66), .24); put(442, thump(280, 150, .06), .8); put(443.6, thump(260, 140, .06), .7)
[put(438 + i * 4, bell(q, .8), .42) for i, q in enumerate((72, 74, 76, 77))]; chord(438, (43, 55, 59, 62), .5, .13)
save("rubout", .01)
