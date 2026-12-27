"""Score for RUN: a chase at full speed, and what the chicken wanted. No words. Run: python sound/run.py"""
from mini import *
N = 600; song(N); STOP, GO = 450, 576
EV = [(38, "log"), (72, "c"), (106, "gate"), (140, "c"), (172, "log"), (206, "gate"), (236, "c"), (266, "log"), (292, "log"), (322, "gate"), (350, "c"), (380, "log"), (404, "gate"), (430, "log")]
def chase(a, b, r, v=1.0):
    walk(a, b, r, lambda n: tuba(n - 12, .16), .85 * v, (0, 0, 7, 0, 10, 7, 5, 7), 5); walk(a, b, r, lambda n: pluck(n + 12, .2, .6), .5 * v, (0, 3, 7, 12, 10, 7, 3, 7), 5); walk(a, b, r, lambda n: brass(n, .14, 0, .8), .28 * v, (0, 0, 3, 0), 10)
    bars(a, b, r, 10, lambda at, q, n: put(at, thump(140, 46, .2), .95 * v)); bars(a + 5, b, r, 10, lambda at, q, n: put(at, snare(), .5 * v)); bars(a, b, r, 2.5, lambda at, q, n: put(at, tick(), .2 * v))
chase(0, STOP, (57, 57, 60, 62)); [put(i, thump(70, 34, .25), .7) for i in range(0, STOP, 8)]
cluck = lambda at, v=.4: [put(at + i * 4, reedy(76 + (i == 2) * 7, .1), v) for i in range(3)]
[cluck(i) for i in range(20, STOP, 62)]
for t0, k in EV:
    if k == "c": [put(t0 - 8 + j * 4, xylo(88 + j * 4, .3), .7) for j in range(3)]
    else: put(t0 - 13, whistle(70, .3, 86) if k == "log" else swish(.25), .3); put(t0 + 17, crash(.4), .5); put(t0 + 17, thump(90, 34, .35), 1.2); [put(t0 + 18 + j * 2, clank(), .25) for j in range(4)]
put(STOP, square(48, .5), .3); drop(STOP, 1.3); [put(STOP + 10 + j * 12, thump(60, 40, .2), .7) for j in range(3)]; put(STOP + 40, ding if False else xylo(84, .6), .7)
walk(STOP + 52, GO - 14, (60, 65), lambda n: xylo(n + 12, .3), .5, (0, 4, 7, 4), 9); walk(STOP + 52, GO - 14, (60, 65), lambda n: tuba(n - 12, .3), .5, (0, 7), 18); cluck(STOP + 92, .5); play(GO - 12, [(67, .1), (67, .1), (72, .2)], brass, .6); chase(GO, N, (57,)); save("run", .05)
