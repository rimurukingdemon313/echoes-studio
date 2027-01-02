"""Score for LIGHTS: a music box while the light is on, a cellar while it is off, then a fight. Run: python sound/lights.py"""
from loop import *
N = 456; put = ring(N)
C, FACE, UND, B, NIGHT, ON, TIDY = (34, 62, 86, 108, 130), 130, 160, (190, 210, 230, 250), 272, 320, 366
def click(a, off): put(a, snap(), .8, -.2); put(a + .6, tick(), .9, -.2); put(a, thump(300 if off else 420, 90 if off else 200, .06), .7)
def drone(at, frames, n, v=.3):
    s = t(frames / 30); w = sum(np.sin(2 * np.pi * 440 * 2 ** ((m - 69) / 12) * s * (1 + .002 * i) + 1.5 * np.sin(2 * np.pi * 3.1 * s)) for i, m in enumerate((n, n + 1, n + 7, n + 12))) / 4
    put(at, w * np.minimum(1, s / .06) * np.minimum(1, (s[-1] - s) / .04), v)
def heart(a, v=1.0): put(a, thump(90, 45, .12), v); put(a + 5, thump(75, 40, .1), .7 * v)
def box(at, xs, gap=4, v=.34): [put(at + i * gap, bell(n, .5), v, np.sin(i * 1.3) * .4) for i, n in enumerate(xs) if n]
# on
box(0, (79, 84, 88, 86, 84, 79, 81, 83), 4); [put(i * 8, pluck(n, .3, .5), .34) for i, n in enumerate((48, 55, 52, 55))]
put(6, whistle(72, .5, 62), .2, -.3)
# off: it opens its eyes
click(34, True); drone(35, 27, 33, .5); heart(38, .9); heart(50, 1.0); put(43, bubble(180, 420, .12), .6, .4); [put(44 + i, xylo(97 - i, .1), .2, .4) for i in range(2)]; [put(46 + i * 1.5, tick(), .24, -.3) for i in range(9)]
# on: clothes
click(62, False); box(64, (84, 88, 91), 3); put(74, whistle(79, .4, 67), .24, -.3); put(66, pluck(48, .4, .5), .4); put(76, pluck(43, .4, .5), .4)
# off: arms up
click(86, True); drone(87, 21, 34, .55); put(88, brass(39, .6, .6, .25), .5, .3); put(88, whistle(70, .5, 90), .2, .3); heart(90); heart(98); heart(104, .7); [put(91 + i * 1.3, tick(), .3, -.3) for i in range(12)]
# on: it is nearer
click(108, False); put(110, xylo(84, .2), .4); put(114, xylo(78, .4), .4); [put(117 + i * 4, pluck(45 - i, .2, .5), .4) for i in range(3)]; put(109, clank(), .2, .4)
# off: face to face, then it points
put(130, snap(), .9); put(130, crash(.5), .3); put(130, thump(140, 34, .5), 1.0); [put(130, brass(n, .4, .4, .3), .3) for n in (40, 46, 52)]; [put(132 + i * 1.3, tick(), .3, -.2) for i in range(7)]
for i in range(5): put(143 + i * 3.5, reedy((62, 65)[i % 2], .1), .34, .2); put(143 + i * 3.5, tick(), .4, -.3)
# the real one
drone(160, 30, 28, .8); put(164, low(swish(.9), 400), .9); [put(162 + i * 3, xylo(60 + i * 2, .1), .26) for i in range(5)]
s = t(.72); g = np.sin(2 * np.pi * np.cumsum(70 + 26 * np.sin(2 * np.pi * 27 * s)) / SR) + .5 * low(rng.standard_normal(len(s)), 900); put(169, np.tanh(2 * g) * np.minimum(1, s / .05) * np.minimum(1, (s[-1] - s) / .1), .5); put(174, crash(.4), .3); put(174, thump(160, 32, .4), 1.0)
# the fight: a small big band
for i in range(16):
    a = 190 + i * 5; n = (45, 45, 48, 50, 45, 45, 43, 40, 45, 45, 48, 50, 52, 50, 48, 43)[i]; put(a, tuba(n - 12, .12), .6); put(a, thump(130, 48, .09), .7); put(a + 2.5, snare(), .32); put(a + 2.5, pluck(n + 12, .1, .8), .3, .3)
for a, n in ((190, 69), (195, 72), (197.5, 74), (200, 76), (205, 76), (207.5, 74), (210, 79), (217.5, 76), (220, 74), (225, 72), (230, 76), (235, 79), (237.5, 81), (240, 84), (245, 81), (250, 86), (255, 84), (260, 88), (265, 91)): put(a, brass(n, .14, .3), .36); put(a, brass(n - 5, .14, .3), .22)
put(193, swish(.3), .8); put(198, boing(.2), .4, -.3); put(217, shot(), .6, -.2); put(217, crash(.4), .34); put(217, thump(170, 36, .3), 1.1)
put(232, whistle(70, .2, 88), .3); put(238, bubble(500, 180, .14), .8, -.2); [put(a, swish(.14), .7) for a in (238, 243)]; [put(a, thump(260, 110, .08), .9, -.1) for a in (243, 248)]
put(253, whistle(96, .55, 60), .34, -.3); put(253, swish(.5), .8, -.3); put(268, bell(103, .9), .5, -.3); put(268, bell(108, .9), .3, -.3)
# goodnight
for i, (a, n) in enumerate(((272, 48), (280, 55), (288, 53), (296, 55), (304, 48), (312, 43))): put(a, pluck(n, .6, .4), .42)
box(273, (88, 86, 84, 0, 81, 84, 86, 0, 84, 79, 76), 4, .36); put(276, reedy(43, .6), .26, .2); put(292, reedy(40, .7), .26, .2); [put(274 + i * 9.8, high(snap(), 1500), .2, -.2) for i in range(4)]
# and the light goes on
click(320, False); put(322, brass(60, .1), .4); put(325, brass(54, .4, -2), .44); put(328, swish(.3), .6, .5)
for i, (n, m) in enumerate(((66, 70), (64, 60), (68, 72), (65, 58), (70, 62))): put(334 + i * 6, reedy(n, .15), .44, .4); put(337 + i * 6, reedy(m, .1), .34, .4)
put(352, whistle(64, .3, 72), .2, -.3)
# tidying up, and there it is again
for i in range(5):
    a = 376 + i * 9; put(a, swish(.2), .5, -.3 + i * .15); put(a, pluck((48, 50, 52, 53, 55)[i], .25, .6), .42); put(a + 8, thump(180, 80, .09), .8, .3); put(a + 8, xylo((72, 74, 76, 77, 79)[i], .2), .38, .3)
put(428, boing(.2), .24, -.3); put(430, pluck(48, .5, .5), .4); put(437, whistle(74, .5, 64), .2, -.3); put(440, bubble(160, 360, .12), .6); [put(440 + i * 4, pluck((45, 46, 43)[i], .3, .4), .4) for i in range(3)]; save("lights", .01)
