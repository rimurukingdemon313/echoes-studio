"""Score for MIRROR: 150 beats a minute, a blow on every second one, a storm, a truce. Run: python sound/mirror.py"""
from loop import *
N, FL, MEGA, BOOM, IDEA, SHAKE, THIRD = 420, 168, 228, 246, 296, 344, 376; put = ring(N); R = (45, 45, 48, 43)
for i in range(19):
    a = i * 12
    if a >= MEGA: break
    r = R[i // 4 % 4]; put(a, thump(130, 42, .2), 1.1); put(a + 6, tick(), .5); [put(a + j * 3, square(r + (0, 12, 0, 7)[j], .07), .3) for j in range(4)]; put(a, tuba(r - 12, .16), .8)
    if i % 2: put(a, snare(.1), .6)
for m in range(6):
    h = 24 + m * 24 + 12; put(h - 5, swish(.2), .9); put(h, thump(220 - m * 12, 40, .22), 1.8); put(h, crash(.35), .3 + m * .05); put(h, brass(57 + m * 2, .2), .6)
    if m == 4: put(h, clank(), .8)
    if m == 5: put(h - 9, bubble(300, 1600, .3), .9)
for i in range(10): put(FL + i * 6, thump(230 + i * 12, 60, .1), 1.4, (-.3, .3)[i % 2]); put(FL + i * 6, snare(.06), .5 + i * .03); put(FL + i * 6, brass(57 + i, .1), .45)
put(MEGA, whistle(50, .75, 86), .6); put(MEGA, low(rng.normal(size=int(.6 * SR)), 900) * np.linspace(.1, 1, int(.6 * SR)), 1.3); put(BOOM, thump(170, 22, .9), 2.4); put(BOOM, crash(1.6), 1.0)
for i in range(4): put(BOOM + 22 + i * 8, low(rng.normal(size=int(.2 * SR)), 1400) * np.sin(np.pi * t(.2) / .2), .5, (-.5, .5)[i % 2])
put(IDEA + 4, xylo(88, .5), .7); put(IDEA + 6, xylo(93, .5), .6); play(IDEA + 18, [(69, .16), (73, .16), (76, .16), (73, .16), (76, .16), (81, .3)], xylo, .6)
[put(IDEA + 24 + i * 12, pluck((57, 64, 61, 64, 57)[i], .4, .5), .8) for i in range(5)]; put(SHAKE, thump(150, 70, .12), .9)
put(THIRD, clank(), .5); put(THIRD + 2, whistle(40, .5, 52), .5); put(THIRD + 8, brass(50, .5), .8); put(THIRD + 8, brass(56, .5), .7); put(THIRD + 8, thump(120, 30, .5), 1.6); put(THIRD + 14, whistle(92, .5, 74), .5); save("mirror", .01)
