"""Score for ROUND: a bouncy square world, too many balls, a royal march and a small tuba. Run: python sound/round.py"""
from mini import *
z = Story("round"); s, w = z.s, z.w
def hop(a, b, r, v=1.0, st=7.5): walk(a, b, r, lambda n: xylo(n + 12, .3), .45 * v, (0, 4, 7, 12, 9, 7, 4, 2), st); walk(a, b, r, lambda n: tuba(n - 12, .3), .9 * v, (0, 7), st * 2); bars(a, b, (0,), st * 2, lambda at, q, n: put(at + st, snare(.08), .4 * v))
hop(0, s[1], (60, 65)); hop(s[1], s[2], (62, 67, 60), 1.15, 6); [put(i, boing(.25), .6) for i in np.arange(w(1, "ball"), s[2], 22)]
[put(s[2] + i * 15, thump(60, 38, .3), .9) for i in range(int((s[3] - s[2]) // 15))]; q = w(2, "two") - 5; put(q, bubble(300, 1100, .14), 1.2); put(q + 3, xylo(84, .5), .6)
t0 = w(3, "thousand") - 6; put(s[3], reedy(45, .5), .5); [put(t0 + i * 2, thump(200 + (i * 37) % 200, 80, .09), .7) for i in range(int((s[4] - t0) // 2))]; drop(t0, 1.2)
hop(s[4], s[5], (60, 62), 1.1, 5); [put(s[4] + 6 + i * 12, boing(.3), .6) for i in range(int((s[5] - s[4] - 6) // 12))]
walk(s[5], s[6], (48, 48, 53, 55), lambda n: brass(n, .22, 0, .8), .7, (0, 0, 7, 0), 10); [put(i, thump(100, 36, .3), 1.2) for i in np.arange(s[5], s[6], 20)]; put(w(5, "banned") - 4, clank(), 1.0); drop(w(5, "forever") - 4, 1.1)
put(s[6], tuba(41, .7), .8); put(s[6] + 26, tuba(40, .7), .8); b = w(7, "belly") - 4; put(b, boing(.7), 1.1); put(b, tuba(31, .5), 1.0); put(b + 14, bubble(250, 120, .2), 1.0); z.end(.5)
