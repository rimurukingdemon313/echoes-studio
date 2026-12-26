"""Score for EMUS. Times match src/Emu.tsx. Run: python sound/emu.py

Each section keeps its own clock: `at(old, new)` says where frame `old` of its notes now falls.
"""
import kit
from kit import *

song(1725); off = 0
def at_(a, b): global off; off = b - a
def put(at, *a): kit.put(at + off, *a)
def tune(at, *a): kit.tune(at + off, *a)
def oompah(a, b, *c): kit.oompah(a + off, b + off, *c)

say("emu")

# 0: the enemy, straight away
tune(0, [(E, .5), (G, .5), (C + 12, 1), (A, .5), (G, .5), (E, 1), (None, 1), (E, .5), (G, .5), (A, 1), (G, 1)], .4); oompah(15, 150, [(C, 4), (F, 4), (G, 4)], .6)
put(7, bubble(260, 1000, .16), .7); put(8, boing(.6), .25); put(46, tick(), .5); put(56, tick(), .5); put(97, brass(62, .25, 2), .25); put(166, swish(.2), .6); put(168, thump(150, 40, .5), .9); put(170, boom(), .8); put(182, boom(), .6)
# 195: big, angry, six foot tall
oompah(195, 345, [(C, 4), (C, 4), (F, 4), (G, 4)], .7); put(259, bubble(180, 700, .25), .8); put(259, brass(48, .4, 3), .4); put(283, thump(110, 45), .8)
for i in range(16): put(303 + i, tick(), .22 + i * .02)
put(319, clank(), .55); put(319, bubble(900, 1600), .5); put(335, boom(), .9); put(337, boing(.7), .5); put(347, boom(), .7)
# 360: everybody else
at_(120, 360)
for i in range(15):
    if i != 7: put(124 + ((i * 7) % 15) * 4.6, bubble(330 + 30 * i, 800 + 70 * i), .34, (i - 7) / 9)
tune(120, [(G, .5), (A, .5), (G, .5), (E, .5), (F, .5), (G, .5), (E, 1), (D, .5), (E, .5), (F, .5), (D, .5)], .4); oompah(120, 240, [(C, 4), (F, 4), (G, 4)], .8)
put(236, brass(50, .3, 3), .35)
# 495: the army, very sure of itself
at_(225, 495)
for i in range(16): put(225 + i * 7.5, snare(), .3 if i % 4 else .55); 
for i in range(8): put(225 + i * 15, thump(100, 50), .5)
for at, n, b in ((225, 60, .75), (236.25, 60, .25), (240, 64, .5), (247.5, 67, .5), (255, 72, 1), (270, 67, .5), (277.5, 72, .9)): put(at, brass(n, b * .5), .5); put(at, brass(n - 12, b * .5), .25)
put(285, swish(.4), .4); put(297, thump(150, 38, .6), 1.0); put(297, clank(), .7); put(310, brass(72, .25), .4); put(317.5, brass(76, .25), .4); put(325, brass(79, .55), .45); put(347, brass(50, .35, 3), .4)
# 645: the stare
at_(345, 645)
for i in range(6): put(345 + i * 15, thump(80, 42, .4), .7)
put(345, swish(), .5, -.6); put(363, swish(), .5, .6)
for at, n, s, fr in ((372, 76, .22, None), (378, 81, .22, None), (384, 76, .22, None), (390, 81, .22, None), (397, 76, 1.0, 81)): put(at, whistle(n, s, fr), .3)
put(405, tick(), .6); put(420, tick(), .6)
# 735: rat-tat-tat, nothing hit
at_(435, 735)
for at in np.arange(441, 600, 4): put(at, shot(), .55, -.3)
oompah(435, 600, [(A - 12, 3), (E, 3)], .9)
tune(435, 2 * [(A, .5), (C + 12, .5), (B, .5), (A, .5), (E + 12, .5), (D + 12, .5), (C + 12, .5), (B, .5), (A, .5), (C + 12, .5), (E + 12, .5), (A + 12, .5)], .4)
for at in np.arange(441, 640, 5): put(at, thump(170, 80, .1), .28, .5)
put(602, clank(), .8); put(606, boing(), .55); put(640, boom(), .45, -.7); put(654, boom(), .5, -.6)
# 975: the truck
at_(585, 975)
x = t(5.0); put(585, low(np.sign(np.sin(2 * np.pi * np.cumsum(27 + 4 * np.sin(2 * np.pi * 1.0 * x)) / SR)) * (.6 + .4 * rng.random(len(x))), 420) * np.minimum(1, (5 - x) * 5), .28)
oompah(585, 735, [(G, 4), (G, 4), (D, 4), (G, 4)], 1.0)
tune(585, [(G, .5), (B, .5), (D + 12, .5), (B, .5), (G, .5), (B, .5), (D + 12, 1), (A, .5), (C + 12, .5), (D + 12, .5), (C + 12, .5), (B, .5), (D + 12, .5), (G + 12, 1), (G + 12, .25), (E + 12, .25), (D + 12, .5), (B, .5), (G, .5)], .46)
for at in np.arange(607, 735, 5.5): put(at, thump(170, 80, .1), .3, .3)
for at in (585, 622, 659, 696): put(at + 3, clank(), .22, -.2)
put(659, swish(.3), .6); put(663, bubble(700, 1700), .5); put(670, brass(74, .35, -5), .35)
# 1125: so smug
at_(735, 1125)
for at, n in ((735, 50), (742.5, 53), (750, 55)): put(at, pluck(n, .8, .5), .7); put(at, tuba(n - 12), .4)
put(775, bubble(1500, 2300, .09), .35); put(780, pluck(86, .8, 1), .4); put(795, boom(), .5)
# 1200: the walk home
at_(810, 1200)
for i, (n, b) in enumerate(((65, 0), (64, 0), (63, 0), (62, -2.5))): put(815 + i * 20, brass(n - 5, .58 if i < 3 else 1.5, b, .0 if i < 3 else .9), .55)
for i in range(8): put(810 + i * 15, thump(90, 45, .2), .45); put(817 + i * 15, tick(), .25)
put(889, boom(), .5, .4); put(900, boom(), .4, .5)
# 1320: the score
at_(0, 1320)
for i in range(0, 38, 2): put(i, snare(), .1 + i * .008)
put(1, swish(.3), .6); put(6, thump(120, 50), .8); put(41, clank(), .7)
for i, n in enumerate((60, 64, 67, 72)): put(41 + i * 4, brass(n, .3 if i < 3 else .7), .4)
for i in range(0, 34, 2): put(78 + i, snare(), .1 + i * .009)
for i, n in enumerate((60, 57, 53, 48)): put(113 + i * 5, brass(n, .25 if i < 3 else .5, -1), .42)
put(113, thump(140, 38, .6), 1.0)
# 1455: the title
at_(0, 1455)
for i in range(5): put(11 + i * 6.75, bubble(420 + i * 70, 900 + i * 160), .5); put(11 + i * 6.75, pluck((60, 64, 67, 72, 76)[i], .6, .8), .5)
put(58, swish(.6), .3); oompah(60, 225, [(C, 4), (F, 4), (G, 4), (C, 4)], .9)
tune(60, [(E, .5), (G, .5), (C + 12, 1), (A, .5), (C + 12, .5), (A, 1), (G, .5), (B, .5), (D + 12, .5), (B, .5), (C + 12, 1), (G, 1), (E, .5), (G, .5), (C + 12, 1)], .46)
put(135, thump(), .6); put(159, bubble(), .4); put(199, bubble(1500, 2300, .09), .3)
for n in (48, 60, 64, 67, 72): put(225, pluck(n, 1.4, .8), .4)
put(236, boom(), .55); put(225, tuba(36, .6), .5)

save("emu")
