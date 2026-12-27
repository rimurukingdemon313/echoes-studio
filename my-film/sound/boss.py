"""Score for BOSS: an evil march, a tired walk home, and a very small hero. Run: python sound/boss.py"""
from mini import *
z = Story("boss"); s, w = z.s, z.w
def evil(a, b, v=1.0, step=8): walk(a, b, (45, 45, 46, 43), lambda n: brass(n, .22, 0, 1.0), .6 * v, (0, 0, 7, 0, 6, 3), step); walk(a, b, (45, 46), lambda n: tuba(n - 12, .25), .9 * v, (0, 0), step * 2); bars(a, b, (45,), step * 2, lambda at, q, n: put(at, thump(90, 34, .35), 1.2 * v)); bars(a + step, b, (45,), step * 2, lambda at, q, n: put(at, snare(), .5 * v))
def home(a, b, r, v=1.0, step=9): walk(a, b, r, lambda n: xylo(n + 12, .4), .45 * v, (0, 4, 7, 4), step); walk(a, b, r, lambda n: pluck(n - 12, .5, .5), .6 * v, (0, 7), step * 2)
evil(0, s[1]); drop(w(0, "boss") - 4, 1.3); drop(w(0, "fear") - 4, 1.6)
i = s[1]
while i < w(1, "lose") - 6: put(i + 11, thump(130, 36, .3), 1.3); put(i + 11, high(clank(), 2000), .7); put(i, tuba(45, .2), .6); put(i + 12, reedy(50, .25), .3); i += 24
sad(w(1, "lose") - 4, .5); ding(s[2] + 2, .6); [put(s[2] + k * 14, tuba(48 - k % 2 * 5, .3), .7) for k in range(int((s[3] - s[2]) // 14))]
home(s[3], s[4], (65, 67), 1.2, 6); [put(s[3] + k * 14, boing(.25), .4) for k in range(4)]; home(s[4], s[5], (57, 53), .9, 12)
play(s[5], [(67, .1), (72, .1), (76, .1), (79, .5)], brass, .7); walk(s[5] + 8, s[6], (60, 65), lambda n: brass(n, .16, 0, .7), .5, (0, 4, 7, 12), 6); bars(s[5], s[6], (60,), 12, lambda at, q, n: (put(at, thump(140, 46, .2), 1.0), put(at + 6, snare(), .5)))
l = w(6, "leave") - 4; [put(k, thump(60, 40, .3), .8) for k in range(int(s[6]), int(l), 15)]; put(w(6, "tiny") - 4, xylo(91, .8), .7); drop(l, 1.2); [put(l + k * 5, snare(), .25 + k * .05) for k in range(int((s[7] - l) // 5))]; walk(l, s[7], (57, 60), lambda n: brass(n, .15, 0, 1.0), .6, (0, 0, 3, 5), 5)
p = w(7, "punch") - 6; put(p, thump(200, 28, .8), 2.0); put(p, crash(1.0), 1.0); put(p, high(clank(), 1500), .8); m = w(7, "moon") - 2; put(w(7, "flies") - 3, whistle(60, max(.3, (m - w(7, "flies")) / 30), 96), .4); put(m, boing(.6), .8); put(m, xylo(96, .8), .6)
play(s[8], [(65, .1), (69, .1), (72, .1), (77, .5)], brass, .7); evil(s[8] + 10, s[-1], .8, 7); cheer(w(8, "boss") - 4, 1.8, .9); z.end(.7)
