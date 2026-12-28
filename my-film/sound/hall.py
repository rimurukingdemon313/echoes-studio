"""Score for HALL: two monsters stamping down a corridor, a ruler, and a swap. Run: python sound/hall.py"""
from loop import *
N = 450; put = ring(N)
def stamp(a, b, v=1.0): bars(a, b, (43, 43, 46, 41), 7.5, lambda at, r, n: (put(at, tuba(r + (0, 12, 7, 12)[n % 4], .16), .95 * v), put(at, thump(150, 45, .16), 1.2 * v) if n % 2 == 0 else put(at, snare(.07), .5 * v), put(at, pluck(r + (24, 31, 27, 34)[n % 4], .16, .6), .5 * v)))
stamp(0, 116); [put(86 + i * 8, tick(), .5 + i * .1) for i in range(4)]
for i in range(6): put(118 + i * 7, bubble(900 - i * 90, 700 - i * 80, .1), .8); put(118 + i * 7, thump(120, 50, .1), .8)
put(166, swish(.4), .9); put(176, crash(.8), .35); put(176, thump(190, 45, .3), 1.5); play(176, [(72, .1), (76, .1), (79, .1), (84, .5)], brass, .9); put(206, boing(.3), .4)
put(214, swish(.5), .9); [put(238 + i * 7, bubble(400 + i * 90, 560 + i * 100, .1), .7) for i in range(6)]; stamp(240, 298, .8)
put(298, whistle(72, 1.4, 90), .22); stamp(300, 345, 1.0); play(345, [(79, .1), (84, .1), (88, .4)], xylo, .9); stamp(352, N, 1.0); put(396, whistle(90, 1.4, 72), .2)
save("hall", .01)
