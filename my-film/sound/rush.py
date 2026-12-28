"""Score for RUSH: a chase at 150 beats a minute; every trick is played by the band. Run: python sound/rush.py"""
from loop import *
N = 360; put = ring(N); C = ("box", "bar", "lava", "box", "hen", "bar", "tower", "bar", "saw", "lava", "hen", "box", "bar", "tower", "saw"); R = (45, 41, 48, 43, 45)
for i in range(30):
    a = i * 12; r = R[i // 6]; put(a, thump(135, 42, .2), 1.1); put(a + 6, snap(), .55); put(a + 3, tick(), .3); put(a + 9, tick(), .4)
    [put(a + j * 3, pluck(r + (0, 0, 12, 0)[j], .14, .8), .7) for j in range(4)]
    if i % 2: put(a, snare(.09), .55)
    put(a, square(r + 24 + (0, 3, 7, 10, 7, 3)[i % 6], .12), .26); put(a + 6, square(r + 24 + (7, 10, 12, 15, 12, 10)[i % 6], .1), .22)
for n, c in enumerate(C):
    o = n * 24; r = R[n // 3] + 12
    if c == "bar": put(o + 3, whistle(80, .35, 62), .5); put(o + 4, swish(.4), .9)
    else: put(o + 3, bubble(300, 900 + n * 50, .22), .9); put(o + 21, thump(110, 60, .1), .9)
    if c == "hen": put(o + 12, square(90, .06), .5); put(o + 14, square(86, .1), .5)
    if c == "saw": put(o + 6, whistle(98, .35, 95), .25)
    if c == "lava": put(o + 8, bubble(120, 260, .3), 1.0)
    put(o + 12, brass(r + (0, 3, 7)[n % 3], .16), .55); put(o + 24 + 10, thump(170, 50, .1), .5)
save("rush", .01)
