"""Score for WHITE: every colour has its own tune, the white one only scratches. In the dark he gets a whole orchestra. Run: python sound/white.py"""
from loop import *
N = 446; put = ring(N)
def scratch(a, sec, v=.7, rate=19): x = t(sec); put(a, low(rng.normal(size=len(x)), 5200) * (.35 + .65 * np.abs(np.sin(x * rate))) * np.minimum(1, x * 30) * np.minimum(1, (sec - x) * 30), v)
def tune(a, notes, gap, v=.6): [put(a + j * gap, xylo(q, .4), v, (-.25, .25)[j % 2]) for j, q in enumerate(notes)]
def cheer(a): [put(a, pluck(q, .5, .5), .5, z) for q, z in ((60, -.3), (64, .3), (67, 0))]; put(a, tick(), .6)
for i in range(7): a = i * 12; put(a, tuba((36, 43, 41, 43)[i % 4], .2), .6); put(a + 6, tick(), .25)
scratch(0, .5, .4); tune(0, (72, 74, 76, 79, 76), 3.4); cheer(17); put(20, whistle(70, .2, 80), .25); scratch(28, .55, .4); tune(28, (76, 79, 81, 84, 81), 3.6); cheer(47); put(48, whistle(66, .2, 74), .25); scratch(56, .55, .4); tune(56, (67, 71, 74, 79, 83), 3.6); cheer(75)
put(84, whistle(72, .3, 90), .4); play(84, [(72, .1), (76, .1), (79, .1)], lambda q, d: brass(q - 12, d + .1), .35); scratch(94, .72, .6, 24); put(121, bubble(300, 180, .14), .8); put(123, square(47, .15), .3); put(129, square(42, .3), .32)
put(143, whistle(66, .22, 84), .3); scratch(149, .84, 1.1, 46); [put(150 + j * 4, snare(.04), .22 + j * .03) for j in range(6)]; put(174, whistle(80, .35, 56), .35); put(182, thump(170, 60, .16), 1.1); put(180, square(45, .15), .3); put(186, square(40, .4), .32)
for j, q in enumerate((69, 65, 62, 64)): put(192 + j * 6, pluck(q, .8, .4), .7)
put(212, clank(), .5); put(213, thump(120, 50, .2), 1.0); x = t(.8); put(218, low(rng.normal(size=len(x)), 1500) * np.sin(np.pi * x / .8), 1.0); [put(a, brass(q, 2.4, -1, .4), .13) for a in (216,) for q in (45, 52, 57, 60)]
scratch(238, .3, .4); put(247, square(47, .15), .28); scratch(252, .3, .4); put(261, square(45, .15), .28); [put(268 + j * 6, tick(), .5) for j in range(4)]; put(270, bubble(400, 700, .1), .8); put(281, whistle(64, .35, 92), .4); put(280, snare(.3), .15)
scratch(292, .45, .35); [put(292 + j * 2, bell(q, .9), .4, (-.4, .4)[j % 2]) for j, q in enumerate((69, 73, 76, 81, 85, 88, 93))]; put(306, crash(1.0), .5); [put(306, brass(q, .8), .35) for q in (45, 57, 64, 69)]; put(306, thump(140, 44, .3), 1.5)
[put(310 + j * 3, bell(q, .8), .38) for j, q in enumerate((90, 88, 85, 81))]; [put(324 + i * 2, bell(93 + i * 2, .5), .4, (-.5, .5)[i % 2]) for i in range(6)]
R = ((45, 61, 64, 69), (50, 62, 66, 69), (52, 64, 68, 71), (45, 61, 64, 69))
for i in range(4): a = 336 + i * 11; put(a, tuba(R[i][0] - 12, .3), .8); [put(a, brass(q, .4), .22) for q in R[i][1:]]; put(a, thump(100, 46, .16), .9); put(a + 5.5, snare(.05), .25 + i * .05)
[put(340 + j * 2.4, bell(q, .4), .36, (-.4, .4)[j % 2]) for j, q in enumerate((69, 71, 73, 74, 76, 78, 80, 81, 83, 85, 86, 88, 90, 92, 93))]; scratch(340, 1.05, .3)
put(380, crash(1.3), .6); put(380, thump(140, 38, .5), 1.7); [put(380, brass(q, 1.9), .27) for q in (45, 57, 61, 64, 69, 73)]; put(384, whistle(50, 1.1, 62), .4)
for i in range(5): c = R[(i * 2) % 4]; a = 386 + i * 12; put(a, tuba(c[0] - 12, .2), .7); put(a, thump(110, 46, .15), .8); put(a + 6, snare(.05), .25); [put(a + 6, pluck(q, .2, .5), .4) for q in c[1:]]
for j, q in enumerate((81, 85, 88, 93, 90, 88, 85, 88, 93)): put(388 + j * 6, xylo(q, .4), .6, (-.3, .3)[j % 2])
put(398, bell(93, 1.2), .5); save("white", .01)
