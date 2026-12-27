"""Score for BOULDER: a climbing scale, a fanfare, a giggle, everything back down. Run: python sound/boulder.py"""
from loop import *
N = 360; put = ring(N); sc = (45, 47, 48, 50, 52, 53, 55, 57, 59, 60, 62, 64, 65, 67, 69)
for i in range(15):
    a = i * 11.3; put(a, tuba(sc[i] - 12, .3), .9); put(a, thump(100, 40, .2), .8); put(a + 5.6, pluck(sc[i] + 12, .3, .6), .7); put(a + 5.6, high(low(rng.normal(size=int(.12 * SR)), 1800), 300) * np.exp(-t(.12) * 18), .7)
play(172, [(69, .1), (69, .1), (69, .1), (76, .5)], brass, .8); put(172, crash(.8), .4)
put(192, bubble(300, 900, .2), .9); put(200, xylo(81, .3), .5); put(212, square(76, .08), .35)
[put(218 + j * 4, bubble(420 + j % 2 * 160, 700 + j % 2 * 160, .09), .7) for j in range(5)]
for i in range(24): put(238 + i * 4, thump(150 - i * 3, 44, .12), .9 + .4 * np.sin(np.pi * i / 24)); put(238 + i * 4, pluck(sc[14 - int(i * 14 / 24)] + 12, .15, .6), .5)
put(238, whistle(90, 2.8, 58), .3); [put(252 + i * 5, snap(), .4) for i in range(17)]; put(334, thump(160, 40, .3), 1.4); put(344, clank(), .3); save("boulder", .01)
