"""Score for COUNT: twelve jumps in a happy tune that gives nothing away, then the reveal. Run: python sound/count.py"""
from loop import *
N, J0, JL, JN = 630, 30, 24, 12; JE = J0 + JL * JN; put = ring(N)
def tune(a, b, roots, v=1.0): bars(a, b, roots, 12, lambda at, r, n: (put(at, tuba(r - 12, .22) if n % 2 == 0 else pluck(r + 12, .15, .6), .9 * v), put(at, thump(140, 46, .14), .9 * v) if n % 2 == 0 else put(at, snare(.07), .5 * v), put(at + 6, tick(), .45 * v)))
tune(6, JE, (60, 65, 67, 60))
for j in range(JN): a = J0 + j * JL; put(a, bubble(260, 760, .22), .9); put(a + 9, xylo((72, 76, 79, 77, 81, 79, 76, 79, 84, 83, 81, 84)[j], .5), .55); put(a + 18, thump(200, 70, .12), 1.4)
put(JE + 6, thump(300, 150, .08), 1.5); [put(JE + 12 + i * 8, tick(), .8) for i in range(4)]; play(JE + 44, [(72, .1), (76, .1), (79, .35)], xylo, .9); put(JE + 44, thump(200, 60, .2), 1.4)
q = JE + 74; [put(q + i * 7.5, pluck(45 + i % 4, .25, .5), .9) for i in range(5)]; put(q, brass(45, 1.0, 0, 1.2), .4)
for i in range(7): a = 432 + i * 24; put(a, thump(130, 40, .3), 1.8); put(a, brass((52, 57)[i % 2], .4), .7); put(a, brass((59, 64)[i % 2], .4), .6); put(a, clank(), .2); put(a + 12, snare(.07), .6)
[put(480 + i * 10, bubble(500 + i * 90, 900 + i * 120, .1), .9) for i in range(6)]
put(556, crash(1.2), .5); play(556, [(72, .12), (76, .12), (79, .12), (84, .7)], brass, .9); cheer(556, 1.3, .7); tune(600, N, (67,), .8)
save("count", .01)
