"""Score for HALL: two monsters stamping down a corridor, a ruler, and a swap. Run: python sound/hall.py"""
from loop import *
N = 416; put = ring(N)
def stamp(a, b, v=1.0): bars(a, b, (43, 43, 46, 41), 7.5, lambda at, r, n: (put(at, tuba(r + (0, 12, 7, 12)[n % 4], .16), .95 * v), put(at, thump(150, 45, .16), 1.2 * v) if n % 2 == 0 else put(at, snare(.07), .5 * v), put(at, pluck(r + (24, 31, 27, 34)[n % 4], .16, .6), .5 * v)))
stamp(0, 82); [put(52 + i * 8, tick(), .5 + i * .1) for i in range(4)]
for i in range(6): put(84 + i * 7, bubble(900 - i * 90, 700 - i * 80, .1), .8); put(84 + i * 7, thump(86, 50, .1), .8)
put(132, swish(.4), .9); put(142, crash(.8), .35); put(142, thump(156, 45, .3), 1.5); play(142, [(72, .1), (76, .1), (79, .1), (84, .5)], brass, .9); put(172, boing(.3), .4)
put(180, swish(.5), .9); [put(204 + i * 7, bubble(400 + i * 90, 560 + i * 100, .1), .7) for i in range(6)]; stamp(206, 264, .8)
put(264, whistle(72, 1.4, 90), .22); stamp(266, 311, 1.0); play(311, [(79, .1), (84, .1), (88, .4)], xylo, .9); stamp(318, N, 1.0); put(362, whistle(90, 1.4, 72), .2)
save("hall", .01)
