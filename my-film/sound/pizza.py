"""Score for PIZZA: a tarantella on a nervous mandolin. Run: python sound/pizza.py"""
from mini import *

z = Story("pizza"); s, w = z.s, z.w
def mand(n, d=.4):
    x = np.zeros(int((d + .3) * SR))
    for i in range(max(1, int(d / .065))): p = pluck(n, .22, .9); j = int(i * .065 * SR); p = p[:len(x) - j]; x[j:j + len(p)] += p * (.8 if i % 2 else 1)
    return x
def taran(a, b, v=1.0, r=(45, 50, 52, 45)):
    bars(a, b, r, 15, lambda at, q, n: put(at, tuba(q - (0, 5)[n % 2], .2), .6 * v)); [chop(a, b, r, lambda n: pluck(n, .25, .7), .13 * v, True, 15, g) for g in (5, 10)]; bars(a, b, [0], 15, lambda at, q, n: put(at + 10, tick(), .5 * v))
tn = [(69, .67), (71, .33), (72, .67), (71, .33), (69, .67), (68, .33), (69, 1), (76, .67), (74, .33), (72, .67), (71, .33), (69, 1)]
taran(0, s[2]); play(0, tn, mand, .26); put(w(0, "passport"), brass(45, .4), .5)
for q in ("cheese", "tomato", "mushroom"): put(w(1, q) - 6, swish(.25), .5)
for q in (w(1, "come"), w(1, "come", 1), w(1, "in", 2)): put(q, thump(220, 80, .1), 1.1); ding(q + 3, .3)
put(w(1, "weird"), boing(), .35); put(s[2], shot(), .5)
for i in range(5): put(s[3] + 6 + i * 20, thump(70, 42, .25), .7)
put(s[3] + 4, whistle(57, 2.8, 58), .06); p = w(4, "pineapple"); drop(p, 1.2); play(p, [(57, .33), (57, .33), (57, .33), (63, 2)], lambda n, d: brass(n, d, 0, .4), .7)
for i, q in enumerate(np.arange(s[5], s[6], 15)): put(q, square(76 if i % 2 else 71, .22, .5), .17)
taran(s[5], s[6], 1.2, (45, 46, 47, 48)); 
for i in range(6): put(s[6] + 6 + i * 15, thump(130, 60, .12), .6)
for i, q in enumerate(np.arange(w(6, "looks"), s[7], 15)): put(q, pluck((45, 46)[i % 2], .5, .4), .4)
b = w(6, "bite"); put(b, high(low(rng.normal(size=int(.12 * SR)), 4000), 900) * np.exp(-t(.12) * 24), 1.0); [put(b + 14 + i * 10, low(rng.normal(size=int(.07 * SR)), 1200) * .8, .5) for i in range(3)]
put(s[7] + 6, mand(64, .9), .2)
put(w(8, "yes"), brass(69, .3), .4, -.5); put(w(8, "no"), brass(57, .3), .5, .5); st = w(8, "still"); taran(s[8], st, .7); drop(st, 1.0); taran(st, s[9] - 14, 1.2); play(st, tn, mand, .28)
[put(st + 6 + i * 6, bubble(400, 180, .1), .3, np.sin(i * 2)) for i in range(8)]; put(s[9] - 12, tuba(45, .5), 1.0); put(s[9] - 12, mand(69, .3), .3); z.end()
