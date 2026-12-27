"""Score for DUEL: drums, strings and steel, and one old lady. No words. Run: python sound/duel.py"""
from mini import *
N = 555; song(N); T0, B = 60, 14; HITS = [2, 4, 5, 7, 10, 11, 13, 15, 16, 18]; n_ = 19; T1 = T0 + B * n_
for i in (0, 20, 36, 48, 56): put(i, thump(70, 32, .5), 1.2)
[put(i, pluck(n, .6, .4), .6) for i, n in ((4, 57), (24, 58), (38, 57), (50, 62))]; put(34, high(clank(), 2500), .5); put(38, high(clank(), 3000), .5)
walk(T0, T1, (57, 57, 58, 57, 62, 60), lambda n: pluck(n, .18, .6), .7, (0, 12, 7, 5, 0, 7, 1, 0), 3.5); walk(T0, T1, (57, 57, 58, 57, 62, 60), lambda n: tuba(n - 24, .2), .8, (0, 0), 7)
for i in range(n_):
    a = T0 + i * B; put(a, thump(95, 36, .3), 1.0); put(a + 7, snare(), .5); put(a, swish(.18), .5, (-1) ** i * .5)
    if i in HITS: put(a + 4, high(clank(), 2200), 1.1); put(a + 4, high(clank(), 3400), .8); put(a + 4, brass(57 + (0, 3, 5, 7)[i % 4], .3, 0, .9), .5); put(a + 4, thump(130, 40, .3), 1.1)
    elif i % 3 == 0: put(a, whistle(74, .3, 88), .25)
drop(T1, 1.0); put(T1 + 2, square(50, .4), .25)
walk(T1 + 8, T1 + 66, (60,), lambda n: reedy(n, .16), .4, (0, 4, 7, 4), 6); walk(T1 + 8, T1 + 66, (60,), lambda n: tuba(n - 12, .2), .7, (0, 7), 12)
[put(T1 + 84 + i * 7, high(rng.normal(size=int(.07 * SR)), 2500) * np.exp(-t(.07) * 40), .6) for i in range(6)]
put(T1 + 129, xylo(84, .7), .8); put(T1 + 150, brass(48, .7, 0, .9), .6); drop(T1 + 150, .9); walk(T1 + 156, N, (60, 65), lambda n: tuba(n - 12, .2), .9, (0, 12, 7, 12), 7); walk(T1 + 156, N, (60, 65), lambda n: brass(n, .16, 0, .7), .4, (0, 7, 10, 12), 7); bars(T1 + 156, N, (60,), 14, lambda at, q, n: (put(at, thump(140, 46, .2), .9), put(at + 7, snap(), .6))); save("duel", .05)
