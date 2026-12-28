"""Score for WALK: heavy steps, five bangs, each one bigger, and a duckling. Run: python sound/walk.py"""
from phonk import *
N = 432; put = ring(N); B = (34, 82, 130, 190, 256); DUCK, TURN = 322, 352
ride(put, 0, 312, 55, .85, 6.0); [put(i * 12, thump(90, 45, .1), .9) for i in range(26)]
for i, b in enumerate(B): put(b, thump(150 - i * 14, 20, .5 + i * .2), 1.5 + i * .25); x = t(.6 + i * .25); put(b, low(rng.normal(size=len(x)), 1800 - i * 200) * np.exp(-x * (6 - i * .8)), .8 + i * .22); put(b, crash(.8), .3)
put(312, slide(31, .5, -7), .9)
for q in (DUCK - 4, DUCK + 8, DUCK + 14): x = t(.1); put(q, np.tanh(2.4 * np.sin(2 * np.pi * np.cumsum(1500 + 500 * np.sin(np.pi * x / .1)) / SR)) * np.sin(np.pi * x / .1), .4)
put(TURN, brass(55, .5, -5, .5), .8); put(TURN + 4, boing(.4), .7); play(TURN + 12, [(72, .15), (76, .15), (79, .15), (84, .3), (79, .15), (84, .4)], xylo, .8); bars(TURN + 12, 414, (60, 65), 7.5, lambda at, r, n: (put(at, pluck(r + (0, 7, 12, 7)[n % 4], .25, .6), .8), put(at, thump(130, 60, .1), .7) if n % 2 == 0 else None))
put(414, whistle(80, .5, 50), .3)
save("walk", .01)
