"""Score for TOWER: a game tune that keeps falling over. Run: python sound/tower.py"""
from mini import *
z = Story("tower"); s, w = z.s, z.w
chip = lambda n: square(n, .13) * .55
def game(a, b, r, v=1.0, step=6):
    walk(a, b, r, chip, .6 * v, (0, 7, 12, 7, 4, 7, 12, 16), step); walk(a, b, r, lambda n: tuba(n - 24, .2), .9 * v, (0, 0, 7, 0), step * 2); bars(a, b, r, step * 4, lambda at, q, n: put(at, thump(150, 44, .22), v)); bars(a + step * 2, b, r, step * 4, lambda at, q, n: put(at, snare(), .5 * v)); bars(a, b, r, step, lambda at, q, n: put(at, tick(), .3 * v))
def fall(at): put(at, whistle(88, .5, 60), .35); put(at + 15, thump(110, 34, .35), 1.4); put(at + 15, boing(.4), .5)
game(0, s[1], (57, 60, 62, 64)); play(s[1], [(65, .1), (69, .1), (72, .1), (77, .5)], brass, .7); game(s[1] + 8, s[2], (65, 67), 1.15, 5); [put(w(1, "million") + i * 4, xylo(84 + i % 5 * 2, .3), .5) for i in range(12)]
put(w(2, "tim") - 3, reedy(52, .5), .5); [put(s[2] + i * 14, tick(), .4) for i in range(4)]
game(s[3], s[4], (60, 62, 64), .8); [fall(w(3, "falls", i) - 14) for i in range(3)]; game(s[4], w(4, "misses") - 4, (57, 58), 1.1, 5); fall(w(4, "misses") - 4); drop(w(4, "noooo") - 2, 1.3)
[put(at + 6, thump(110, 36, .22), 1.2) for at in range(int(s[5]), int(s[6]), 12)]; [put(at, chip(72 - (at // 12) % 5), .4) for at in range(int(s[5]), int(s[6]), 12)]
[put(s[6] + i * 12, xylo(72 + i * 2, .6), .5) for i in range(int((s[7] - s[6]) // 12))]; put(s[7], crash(.8), .6); play(w(7, "bottom") - 5, [(65, .1), (69, .1), (72, .1), (77, .1), (81, .5)], brass, .8); drop(w(7, "bottom") - 5, 1.1)
cheer(s[8], 2.0, .9); game(s[8], s[-1], (60, 65, 67, 60), 1.2, 5); play(w(8, "wins", 1) - 4, [(72, .1), (76, .1), (79, .1), (84, .6)], brass, .8); z.end(.7)
