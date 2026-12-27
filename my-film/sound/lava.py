"""Score for LAVA: every hop is a note and it climbs all the way. No words. Run: python sound/lava.py"""
from mini import *
N = 600; song(N); HOP, HOPS = 21, 19; TOP = HOP * HOPS; SC = (0, 2, 4, 7, 9)
for i in range(HOPS):
    a = i * HOP; n = 57 + SC[i % 5] + 12 * (i // 5) // 2; r = (45, 45, 48, 50)[i // 2 % 4]
    put(a, boing(.18), .45); put(a, xylo(n + 12, .4), .7); put(a + 10.5, xylo(n + 19, .3), .4); put(a + 15, thump(150, 60, .16), .8)
    put(a, tuba(r - 12, .3), .9); put(a + 10.5, tuba(r - 5, .25), .7); put(a, thump(120, 42, .22), .9); put(a + 10.5, snare(), .45); [put(a + j * 5.25, tick(), .3) for j in range(4)]
    walk(a, a + HOP, (r + 12 + i // 4,), lambda q: pluck(q, .2, .6), .45, (0, 7, 12, 7), 5.25)
    put(a + 4, bubble(180, 420, .16), .5, .5); put(a + 13, bubble(140, 300, .2), .5, -.5)
    if i % 6 == 5: put(a, low(rng.normal(size=int(.6 * SR)), 500) * np.exp(-t(.6) * 4), 1.0)
drop(TOP, 1.2); [put(TOP + 14 + j * 14, bubble(200, 380, .2), .7) for j in range(3)]; put(TOP + 52, xylo(84, .6), .8); play(TOP + 86, [(65, .1), (69, .1), (72, .1), (77, .6)], brass, .7); put(TOP + 86, boing(.4), .6)
walk(TOP + 98, N - 4, (65, 60, 62, 65), lambda n: xylo(n + 12, .4), .5, (0, 4, 7, 12, 7, 4), 7); walk(TOP + 98, N - 4, (65, 60, 62, 65), lambda n: tuba(n - 12, .4), .6, (0, 7), 21); cheer(TOP + 90, 1.0, .3); save("lava", .05)
