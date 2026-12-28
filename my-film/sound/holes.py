"""Score for HOLES: a lazy washing day, eight pops up the scale, one doubt. Run: python sound/holes.py"""
from loop import *
N, C0, CS = 450, 138, 20; SUM = C0 + CS * 8 + 14; put = ring(N)
def day(a, b, v=1.0): bars(a, b, (60, 65, 62, 67), 15, lambda at, r, n: (put(at, pluck(r - 12 if n % 2 == 0 else r + 7, .4, .6), .9 * v), put(at, thump(130, 50, .12), .6 * v) if n % 2 == 0 else put(at, snare(.06), .3 * v))); [put(at, whistle(m, .22, m + 1), .16 * v) for at, m in zip(np.arange(a, b - 8, 15), (84, 88, 91, 88, 89, 86, 84, 81) * 4)]
day(0, C0 - 6); [put(C0 - 46 + i * 10, tick(), .7) for i in range(4)]
for i in range(8): a = C0 + i * CS; put(a, bubble(300 + i * 90, 700 + i * 130, .12), 1.2); put(a, xylo((72, 74, 76, 77, 79, 81, 83, 84)[i], .6), .8); put(a, thump(150, 55, .14), 1.1); put(a + 10, tick(), .5)
put(C0 + CS * 6 - 14, swish(.5), 1.0); put(SUM, crash(1.0), .4); play(SUM, [(79, .1), (84, .6)], brass, 1.0); put(SUM + 42, boing(.35), .8); put(SUM + 42, brass(58, .5, -1, .3), .6); day(SUM + 60, N, .8)
save("holes", .01)
