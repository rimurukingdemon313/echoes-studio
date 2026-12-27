"""Score for SCARE: every step the same tune, lower and louder, until the smallest one. Run: python sound/scare.py"""
from loop import *
N, G = 400, 80; put = ring(N)
for n in range(5):
    o = n * G; root = (72, 64, 57, 50, 43)[n]; ins = (xylo, lambda q, d: pluck(q, d, .5), lambda q, d: square(q, d), brass, tuba)[n]; vol = (.6, .8, .35, .5, 1.0)[n]
    play(o, [(root, .16), (root + 3, .16), (root + 7, .16), (root + 3, .16)], ins, vol); put(o, thump(150 - n * 18, 44, .2), .7 + n * .12); put(o + 10, tick(), .4)
    if n < 4: [put(o + 14 + j * 9, thump(110 - n * 14, 36, .28), .9 + n * .2) for j in range(3)]; put(o + 14, whistle(44 - n * 2, .9, 56 - n * 2), .3)
    else: [put(o + 6 + j * 5, xylo(90 + j % 2 * 2, .1), .45) for j in range(6)]
    put(o + 42, square(88 - n * 5, .1), .4); put(o + 42, thump(240, 60, .12), 1.0); put(o + 43, whistle(92 - n * 7, .42, 70 - n * 7), .5)
    [put(o + 54 + j * 3, snap(), .7) for j in range(7)]; put(o + 54, swish(.6), 1.0)
    if n == 4: put(o + 46, crash(.8), .5); put(o + 60, swish(.5), 1.2)
save("scare", .01)
