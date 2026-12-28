"""Score for MONTH: one hit for every month, and April slips. Run: python sound/month.py"""
from phonk import *
N, MT = 444, 36; put = ring(N); K = (57, 57, 60, None, 57, 57, 62, 62, 60, 60, 64, 57)
for i, r in enumerate(K):
    a = i * MT
    if r is None: put(a, brass(50, .5, -5, .6), .9); put(a + 4, boing(.5), .8); [put(a + 14 + j * 7, pluck((60, 64, 60)[j], .2, .5), .8) for j in range(3)]; continue
    boom(put, a, .62 if i < 11 else 1.0); ride(put, a, a + MT, r, .9 + i * .015, 4.5); put(a, high(bell(r + 24, .5), 800), .7); put(a + 3, swish(.15), .5)
put(N - 12, swish(.4), 1.0)
save("month", .01)
