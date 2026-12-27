"""Score for PILE: nine grunts and one kazoo. Run: python sound/pile.py"""
from loop import *
N, M = 300, 9; put = ring(N); S = N / M; TUNE = (60, 64, 67, 72, 71, 67, 65, 69, 62)
for i in range(M):
    a = i * S; put(a, thump(140, 44, .25), 1.1); put(a + S / 2, snare(), .55); [put(a + q * S / 4, tick(), .35) for q in range(4)]
    [put(a + q * S / 4, square(TUNE[i] + (0, 12, 7, 4)[q], .11), .3) for q in range(4)]; put(a, tuba(TUNE[i] - 24, .4), .9); put(a + S / 2, tuba(TUNE[i] - 17, .25), .7)
    x = t(.16); put(a + 6, low(np.sign(np.sin(2 * np.pi * np.cumsum((190 + (i * 53) % 130) * (1 - 1.2 * x)) / SR)) * np.sin(np.pi * x / .16), 900), .5)
odd = 0
for a in (52, 58, 64, 70): put(a, reedy((76, 79, 76, 84)[(a - 52) // 6], .22), .3)
put(52, boing(.4), .7); save("pile", .01)
