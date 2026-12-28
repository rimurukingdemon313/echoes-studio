"""Score for READER: a cheerful line-up, a hypnosis, a disappearance. Run: python sound/reader.py"""
from loop import *
N, R1, R2 = 510, 180, 300; put = ring(N)
bars(0, R1, (57, 57, 62, 64), 7.5, lambda at, r, n: (put(at, pluck(r + (0, 7, 12, 15, 12, 7, 3, 7)[n % 8], .25, .5), .8), put(at, thump(130, 46, .14), .9) if n % 4 == 0 else None, put(at, snare(.06), .4) if n % 4 == 2 else None))
[put(24 + i * 30, xylo(88 - i, .4), .7) or put(24 + i * 30, tick(), .8) for i in range(5)]
put(R1, thump(120, 24, .9), 2.0); x = t(4.0)
put(R1, np.sin(2 * np.pi * np.cumsum(hz(45) * (1 + .012 * np.sin(2 * np.pi * 2.5 * x))) / SR) * np.clip(x * 3, 0, 1) * np.clip((4 - x) * 3, 0, 1), .8)
for i in range(16): put(R1 + i * 7.5, xylo((69, 72, 75, 78, 81, 78, 75, 72)[i % 8], .9), .5, (-.4, .4)[i % 2])
[put(R1 + 4 + i * 15, thump(70, 34, .2), 1.1) for i in range(8)]; put(R2 - 26, high(swish(.85), 700), 1.0)
put(R2, thump(150, 24, .9), 2.2); put(R2, crash(1.2), .5); [put(R2 + 2 + i * 4, bubble(400 + i * 100, 800 + i * 120, .12), .8) for i in range(5)]; put(R2 + 22, boing(.4), .7)
g = R2 + 34; play(g, [(69, .12), (73, .12), (76, .12), (81, .6)], brass, .9); cheer(g, 1.2, .4)
bars(g + 10, N, (57, 62, 64, 57), 7.5, lambda at, r, n: (put(at, tuba(r - 12, .16) if n % 2 == 0 else pluck(r + 12 + (0, 4, 7, 4)[n // 2 % 4], .2, .6), .8), put(at, thump(140, 46, .14), 1.0) if n % 4 == 0 else None, put(at, snare(.07), .5) if n % 4 == 2 else None))
[put(g + 88 + i * 9, xylo(n, .8), .55) for i, n in enumerate((81, 85, 88, 87, 88))]
save("reader", .01)
