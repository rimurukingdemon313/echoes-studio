"""Score for GHOST: a wobbly theremin that turns into a lullaby. Run: python sound/ghost.py"""
from mini import *

z = Story("ghost"); s, w = z.s, z.w
th = lambda n, d=.6: (lambda x: np.sin(2 * np.pi * np.cumsum(hz(n) * (1 + .018 * np.sin(2 * np.pi * 5.5 * x))) / SR) * np.clip(x * 8, 0, 1) * np.clip((d - x) * 8, 0, 1))(t(d))
org = lambda n, d=1.8: reedy(n, d)
def spook(a, b, v=1.0):
    bars(a, b, [45, 41, 38, 40], 60, lambda at, r, n: [put(at, org(r + q), .09 * v) for q in (0, 12, 15, 19)])
spook(0, s[1]); play(0, [(69, 1), (72, 1), (76, 2), (75, 1), (72, 1), (69, 2)], lambda n, d: th(n, d * .55), .24); put(w(0, "perfect") + 6, high(clank(), 3000), .14)
put(w(1, "buys"), whistle(90, .4, 70), .2); drop(w(1, "buys") + 6, .7); spook(s[1], s[2], .7)
for i in range(3): put(s[2] + 6 + i * 26, xylo(57, 1.6), .4); put(s[2] + 6 + i * 26, tuba(45, .8), .25)
q = w(2, "terrible"); [put(q + i * 4, th(80 + i * 1.5, .3), .1 + .02 * i) for i in range(10)]
wah = lambda: brass(72, .4, -3, .8)
for i in range(3): put(s[3] + 4 + i * 14, wah(), .35)
for i, q in enumerate(np.arange(s[4], w(4, "boo") - 6, 20)): put(q, wah(), .13, .5); put(q, tuba((45, 44, 43, 42)[i % 4], .4), .5)
b = w(4, "boo") - 3; drop(b, 1.2); put(b, th(52, .9), .5); put(b, brass(45, .8, 3, .6), .6)
giggle = lambda at, v=.4: [put(at + i * 4, bubble(700 + 160 * (i % 3), 1200 + 160 * (i % 3), .07), v) for i in range(6)]
giggle(w(5, "laughs")); giggle(w(6, "boo") + 12, .3); giggle(w(6, "boo", 1) + 12, .3)
lull = lambda a, b, v=1.0: walk(a, b, [48, 53, 55, 48], lambda n: pluck(n, 1.2, .3), .36 * v, (0, 7, 12, 16))
lull(s[5], s[8]); play(s[6], [(76, 1), (72, 1), (67, 2), (77, 1), (74, 1), (69, 2), (79, 1), (77, 1), (74, 1), (71, 1), (72, 3)], xylo, .28)
play(s[7], [(72, .5), (76, .5), (79, 1), (84, 1), (79, .5), (76, .5), (72, 2)], xylo, .36); ding(w(7, "best"), .4); lull(s[8], s[9] - 20)
q = w(8, "nothing", 1); put(q, whistle(72, 1.1, 96), .16); put(q + 18, bubble(1200, 2600, .12), .5); put(s[9] - 14, xylo(84, .6), .35); z.end()
