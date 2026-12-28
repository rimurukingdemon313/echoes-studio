"""Score for PAUSE: a game show that gets faster, with a bell on every perfect picture. Run: python sound/pause.py"""
from loop import *
N, PR, PT = 504, 140, (56, 48, 24); put = ring(N)
for n, T in enumerate(PT):
    o = n * PR; r = 48 + n * 3; h = T / 2; q = o + T / 8; beat = h / 4 if n < 2 else h / 2
    while q < o + PR - 3: put(q, xylo(84 + n * 2, .4), .9); put(q, thump(190, 55, .16), 1.5); put(q + h / 2, swish(.2), .7, .4); q += h
    for i in range(int(PR / beat)): a = o + i * beat + (T / 8) % beat; put(a, tuba(r + (0, 12, 7, 12)[i % 4], .15), .8); put(a, tick(), .5); put(a, snare(.05), .35) if i % 2 else None
    put(o + PR - 8, swish(.3), .8)
D = PR * 3; put(D, crash(1.0), .4); put(D, thump(170, 40, .4), 1.6); play(D, [(72, .12), (76, .12), (79, .12), (84, .12), (79, .12), (84, .6)], brass, .9); cheer(D, 1.6, .4)
bars(D + 20, N - 4, (48, 53), 7, lambda at, r, n: (put(at, tuba(r + (0, 7)[n % 2], .15), .8), put(at, snare(.05), .4) if n % 2 else put(at, thump(150, 50, .12), 1.0)))
save("pause", .01)
