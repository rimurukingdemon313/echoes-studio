"""Score for CUPS: a sneaky bass, a swish for every swap, a drum roll and a cheer. Run: python sound/cups.py"""
from loop import *
N = 480; put = ring(N); T = [52]
for i in range(13): T.append(T[-1] + int(30 - i * 1.4 + .5))
DONE, OPEN = T[-1], T[-1] + 44
for i in range(64):
    a = i * 7.5
    if DONE < a < OPEN + 4: continue
    put(a, tick(), .35 if i % 2 else .2)
    if i % 2 == 0: put(a, tuba((36, 0, 39, 41, 36, 0, 34, 35)[i // 2 % 8] or 36, .25), .8 if (36, 0, 39, 41, 36, 0, 34, 35)[i // 2 % 8] else 0)
    if i % 4 == 2: put(a, snap(), .5)
    if i % 8 == 0: put(a, thump(130, 44, .22), .9)
[put(14 + i * 7, thump(200, 60, .12), .7 * (i == 3)) for i in range(4)]; put(4, xylo(84, .5), .4)
for i in range(13): put(T[i], swish((T[i + 1] - T[i]) / 30), 1.0, (-1) ** i * .4); put(T[i], pluck((60, 63, 65, 66, 67, 70, 72)[i % 7] + 12 * (i > 6), .3), .7); put(T[i + 1], thump(180, 70, .08), .5)
[put(DONE + 2 + i * 4, bubble(400 + i * 200, 1000 + i * 200, .1), .8) for i in range(3)]; [put(DONE + 6 + i * 2.5, snare(.06), .12 + i * .035) for i in range(15)]
put(OPEN, swish(.4), 1.0); put(OPEN + 6, crash(.9), .6); [put(OPEN + 6 + i * 5, xylo((72, 76, 79, 84, 88)[i], .5), .7) for i in range(5)]; [put(OPEN + 6 + i * 15, boing(.25), .5) for i in range(3)]; put(OPEN + 26, swish(.4), .8)
put(OPEN + 32, reedy(76, .3), .25); put(OPEN + 62, whistle(67, .8, 79), .3); put(OPEN + 88, thump(160, 70, .12), .7); save("cups", .01)
