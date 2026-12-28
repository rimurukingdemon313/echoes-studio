"""Score for PIPES: a plumber's tiptoe, water that climbs in pitch, a flood and a duck. Run: python sound/pipes.py"""
from loop import *
N, OPEN, FULL, FLOOD = 420, 112, 258, 300; put = ring(N)
def noise(a, b, lo, hi, v): x = t((b - a) / 30); put(a, high(low(rng.normal(size=len(x)), hi), lo) * np.clip(x * 6, 0, 1) * np.clip((x[-1] - x) * 4, 0, 1), v)
for i in range(13): a = 2 + i * 8; put(a, pluck((48, 55, 51, 55, 50, 57, 53, 57)[i % 8], .2, .6), .9); put(a, tick(), .4 + i * .03)
put(OPEN - 8, whistle(80, .3, 92), .3); put(OPEN, clank(), .5); put(OPEN, thump(140, 50, .2), 1.4); noise(OPEN + 6, FLOOD, 500, 3500, .35)
for i in range(18): a = OPEN + 8 + i * 8; put(a, bubble(260 + i * 42, 420 + i * 55, .14), .9, (-.4, .4)[i % 2]); put(a, thump(130, 48, .12), .9 if i % 2 == 0 else .4)
play(FULL - 20, [(72, .12), (76, .12), (79, .12), (84, .5)], brass, .9); cheer(FULL - 20, 1.0, .5)
put(FLOOD, low(brass(38, 1.4, 4, 3), 700), 1.2); noise(FLOOD, 366, 100, 1600, 1.0); put(FLOOD + 34, brass(63, .1), .8); put(FLOOD + 40, brass(63, .16), .8)
bars(FLOOD + 34, 400, (60,), 8, lambda at, r, n: (put(at, xylo(r + (12, 16, 19, 16)[n % 4], .4), .55), put(at, tuba(r - 12, .15), .7) if n % 2 == 0 else None)); noise(366, 416, 200, 2500, .7); put(414, thump(180, 60, .15), 1.2)
save("pipes", .01)
