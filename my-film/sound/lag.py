"""Score for LAG: a game tune that stutters, stops, and arrives all at once. Run: python sound/lag.py"""
from mini import *
z = Story("lag"); s, w = z.s, z.w; chip = lambda n: square(n, .12) * .55
def game(a, b, r, v=1.0, st=6, lag=0): walk(a, b, r, chip, .6 * v, (0, 7, 12, 7, 4, 7, 12, 16), st); walk(a, b, r, lambda n: tuba(n - 24, .2), .9 * v, (0, 0, 7, 0), st * 2); bars(a, b, r, st * 4, lambda at, q, n: (put(at, thump(150, 44, .22), v), put(at + st * 2, snare(), .5 * v)))
for i in range(int(s[1] // 34)): game(i * 34, i * 34 + 24, ((60, 62, 64, 65)[i % 4],)); put(i * 34 + 25, square(72, .16), .25)
j = w(1, "jumps") - 3; put(j, whistle(60, .4, 84), .4); put(w(1, "monday") - 5, xylo(79, .5), .7); [put(i, tick(), .5) for i in np.arange(j + 14, w(2, "lands") - 3, 7)]; put(w(2, "lands") - 3, thump(130, 34, .4), 1.7); put(w(2, "wednesday") - 5, xylo(72, .5), .7)
walk(s[3], w(3, "hit") - 4, (45, 46), lambda n: brass(n, .14, 0, 1), .6, (0, 0, 3, 5), 6); h = w(3, "hit") - 4; put(h - 4, swish(.2), 1.2); put(h, high(clank(), 1500), 1.0); put(h + 14, boing(.5), .6); walk(h + 40, s[4], (57,), lambda n: pluck(n, .4), .6, (0, 3, 7, 3), 9)
b = w(4, "fire") - 6; put(s[4], brass(33, .7, -2, 2), .9); x = t((s[5] - b) / 30); put(b, low(rng.normal(size=len(x)), 1500) * np.clip(x * 8, 0, 1) * np.clip((x[-1] - x) * 4, 0, 1), .9); [put(i, xylo(76 + (k % 4) * 3, .3), .55) for k, i in enumerate(np.arange(w(4, "walks"), s[5], 11))]
game(s[5], s[6], (60, 65, 67), 1.3, 5); play(s[5], [(72, .1), (76, .1), (79, .1), (84, .5)], brass, .8)
[put(s[6] + i * 15, pluck((60, 64, 67, 64)[i % 4], .5), .5) for i in range(int((s[7] - s[6]) // 15))]; g = w(6, "fixes") + 6; play(g, [(79, .12), (84, .12), (88, .4)], lambda n, d: xylo(n, d + .2), .8)
T = s[7] + min(34, (s[-1] - s[7]) * .45); put(s[7], reedy(48, .7), .4); [put(T + i * 2.5, thump(220 - i * 9, 34, .25), 1.5) for i in range(12)]; [put(T + i * 5, clank(), .8) for i in range(5)]; put(T, crash(1.0), 1.0); put(T + 4, whistle(84, .6, 55), .4); z.end(.3)
