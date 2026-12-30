"""Score for TRAFFIC: each light has its own note, and all three together are a chord. Run: python sound/traffic.py"""
from loop import *
N = 440; put = ring(N); LIGHT = (67, 72, 76)
def lamp(a, i, v=1.0): put(a, snap(), .7 * v); put(a, bell(LIGHT[i], .7), .5 * v); put(a, thump(300 + 60 * i, 140, .05), .7 * v)
def motor(a, sec, v=.5, up=1): x = t(sec); n = len(x); put(a, low(np.sign(np.sin(2 * np.pi * np.cumsum(np.linspace(46, 46 + 60 * up, n)) / SR)) * .5, 500) * np.sin(np.pi * x / sec) ** .5, v)
def horn(a, sec, v=.3, up=0): [put(a, square(q + up, sec), v) for q in (62, 66)]
def groove(a, b, roots, v=.8):
    j = 0
    while a < b - 1: put(a, tuba(roots[(j // 4) % len(roots)] - 12 + (0, 7)[j % 2], .15), .75 * v); put(a, thump(100, 48, .08), .6 * v) if j % 2 == 0 else put(a, snare(.05), .3 * v); put(a + 3.5, tick(), .3 * v); a += 7; j += 1
lamp(0, 0); groove(2, 34, (48,)); [put(3 + a, reedy(q, .13), .4) for a, q in ((0, 67), (5, 72), (12, 71), (17, 67), (24, 64))]; put(10, whistle(86, .5, 66), .3); put(25, bubble(300, 500, .07), .5)
lamp(34, 1); put(38, reedy(50, .28), .4); put(40, whistle(80, .4, 60), .24); put(51, bubble(300, 500, .07), .5)
lamp(52, 2); motor(52, .8, .5); groove(54, 100, (53, 55)); [put(58 + a, bell(q, .5), .45) for a, q in ((0, 76), (5, 79), (10, 84), (18, 83), (24, 79))]; motor(78, .6, .3, -.5); put(84, brass(64, .4, -1, .3), .34)
lamp(100, 1); put(102, reedy(48, .28), .4); put(101, whistle(64, .4, 80), .24); lamp(114, 0); [put(118 + a, reedy(q, .13), .4) for a, q in ((0, 72), (5, 76), (10, 79), (17, 84))]; groove(116, 150, (48, 45)); put(138, xylo(88, .3), .5)
for j, i in enumerate((1, 2, 1, 0, 1, 2, 1, 0, 1, 2)): lamp(150 + j * 6, i, .85); put(150 + j * 6, tuba(36 + j, .1), .7); put(153 + j * 6, tick(), .4); j % 2 and put(150 + j * 6, bubble(260, 520, .07), .5)
lamp(210, 0); [put(212 + j * 8, brass(q, .28, -.6, .3), .38) for j, q in enumerate((64, 63, 62))]; [put(218 + j * 5, pluck(45 + j, .2, .3), .85) for j in range(5)]; put(240, xylo(90, .12), .4); put(246, thump(500, 160, .05), 1.0)
x = t(.62); put(250, np.sign(np.sin(2 * np.pi * 58 * x)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 23 * x))) * np.exp(-x * 3) * .4 + high(rng.normal(size=len(x)), 3000) * np.exp(-x * 5) * .3, 1.0); put(250, thump(120, 34, .4), 1.8); put(250, crash(.7), .6)
[put(251, bell(q, 1.2), .4) for q in LIGHT]; motor(251, .5, .6); put(256, whistle(60, .3, 84), .2); put(263, whistle(96, .2, 92), .22); put(266, thump(170, 40, .3), 1.8); put(266, clank(), .7); put(266, crash(.5), .6); horn(271, .16); horn(277, .3); horn(288, .1, .18, 3)
for i, (a, q) in enumerate(((272, 84), (279, 83), (286, 79), (292, 84))): put(a, bell(q, .9), .45)
[put(298 + i * 5, xylo((67, 76, 72)[i], .3), .7) for i in range(3)]; put(309, bell(88, .5), .5); groove(300, 322, (50,), .6)
put(322, reedy(76, .14), .6); put(326, reedy(79, .2), .6); put(338, reedy(71, .14), .6); put(342, reedy(74, .22), .6); [put(346 + j * 3, snare(.05), .2 + j * .06) for j in range(6)]
put(366, thump(140, 40, .3), 1.4); put(366, crash(.6), .5)
for i, (a, q) in enumerate(((366, 79), (373, 84), (380, 88), (391, 86), (395, 84), (402, 83), (409, 79), (413, 81))): put(a, bell(q, 1), .52); put(a, brass(q - 12, .28), .2)
for a, c in ((366, (48, 60, 64, 67)), (391, (43, 59, 62, 67)), (409, (45, 57, 60, 64))): [put(a, brass(q, .75), .16) for q in c]; put(a, tuba(c[0] - 12, .4), .65)
groove(366, 420, (48, 48, 43, 45), .8); lamp(426, 0); put(427, thump(300, 60, .15), .9); put(430, reedy(67, .12), .35); put(434, reedy(71, .14), .35)
save("traffic", .01)
