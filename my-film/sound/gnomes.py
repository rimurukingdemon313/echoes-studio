"""Score for GNOMES: three quiet searches in a garden, then the lights go down and they all smile. Run: python sound/gnomes.py"""
from loop import *
N, RG = 484, 132; put = ring(N)
for n in range(3):
    o = n * RG; r = 55 + n * 2
    for i in range(12): a = o + 4 + i * 7.4; put(a, pluck(r + (0, 6, 3, 7, 0, 8, 3, 6)[i % 8], .22, .5), .85); put(a, tick(), .3 + i * .04); put(a, thump(110, 48, .1), .6) if i % 2 == 0 else None
    play(o + 92, [(r + 17, .1), (r + 21, .1), (r + 24, .4)], xylo, .9); put(o + 92, thump(200, 60, .16), 1.3); put(o + 104, boing(.25), .5)
D = RG * 3; put(D, thump(120, 22, 1.0), 2.2); put(D, brass(38, 1.6, -1, 2), .9); put(D + 12, whistle(70, .5, 66), .3)
[put(D + 26 + i * 3, xylo(84 + (i % 4) * 3, .3), .5, (-.5, .5)[i % 2]) for i in range(7)]; put(D + 22, brass(44, 2.0, 0, 2), .8); put(D + 22, brass(50, 2.0, 0, 2), .7)
for i in range(9): x = t(.13); put(D + 34 + i * 6, np.tanh(3 * np.sin(2 * np.pi * np.cumsum(330 - i * 9 + 70 * np.sin(np.pi * x / .13)) / SR)) * np.sin(np.pi * x / .13), .5, (-.5, .5)[i % 2])
put(473, swish(.3), .7)
save("gnomes", .01)
