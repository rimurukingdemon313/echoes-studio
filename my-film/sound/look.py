"""Score for LOOK: something roars in, the music stops, one look, and it tiptoes out. Run: python sound/look.py"""
from phonk import *
N = 484; put = ring(N); EV = (-14, 88, 160, 232); H = 34; YOU, BEE, RUN = 306, 392, 446
put(0, slide(33, .8, 0), .8); put(2, bell(69), .7)
for n, e in enumerate(EV):
    x = t(1.05); put(e, low(rng.normal(size=len(x)), 500 + n * 200) * (x / 1.05) ** 2 * .9, 1.4); put(e, whistle(40 + n * 3, 1.0, 64 + n * 3), .3); [put(e + 4 + i * 5, thump(120, 40, .12), .5 + i * .16) for i in range(6)]
    q = e + H; boom(put, q, .75); put(q, high(bell(81, .5), 800), .8); put(q + 10, boing(.25), .5); [put(q + 18 + i * 4, bubble(700 - i * 60, 500 - i * 50, .06), .6) for i in range(4)]; ride(put, q + 6, min(q + 38, YOU), 57 + n, .85, 5.33)
[put(YOU + i * 9, thump(64, 34, .2), 1.3 + i * .1) for i in range(5)]; put(YOU + 14, whistle(45, 1.1, 81), .4); boom(put, YOU + 44, 1.0); ride(put, YOU + 46, BEE, 57, 1.05, 5.33)
[put(YOU + 50 + i * 6, high(crash(.12), 2500), .8) for i in range(4)]
x = t((RUN + 26 - BEE) / 30); put(BEE, np.tanh(3 * np.sin(2 * np.pi * np.cumsum(230 + 26 * np.sin(2 * np.pi * 5 * x)) / SR)) * np.clip(x * 3, 0, 1) * np.clip((x[-1] - x) * 5, 0, 1), .22)
put(BEE + 16, bubble(500, 900, .08), .8); y = t(.7); put(BEE + 28, np.tanh(2.6 * np.sin(2 * np.pi * np.cumsum(700 + 420 * np.sin(np.pi * y / .7) + 40 * np.sin(2 * np.pi * 9 * y)) / SR)) * np.sin(np.pi * y / .7) ** .5, .42)
put(BEE + 28, brass(50, .5, -4, .6), .7); [put(RUN + i * 3, thump(240, 90, .06), 1.1) for i in range(8)]; put(RUN, whistle(70, .6, 92), .35); put(N - 28, whistle(50, .7, 62), .25); put(N - 6, slide(33, .5, 0), .7)
save("look", .01)
