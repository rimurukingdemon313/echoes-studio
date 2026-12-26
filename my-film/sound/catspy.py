"""Score for CATSPY: spy jazz with a bored bass. Run: python sound/catspy.py"""
from mini import *

z = Story("catspy"); s, w = z.s, z.w
bass = lambda n, d=.4: pluck(n, d, .25)
def jazz(a, b, v=1.0, r=(40, 40, 45, 43)):
    walk(a, b, r, bass, .85 * v, (0, 3, 4, 7)); bars(a, b, [0], 15, lambda at, q, n: (put(at, high(rng.normal(size=int(.09 * SR)), 6500) * np.exp(-t(.09) * 40), .16 * v), n % 2 and put(at, snap(), .5 * v), n % 2 and put(at + 10, high(rng.normal(size=int(.05 * SR)), 6500) * np.exp(-t(.05) * 60), .1 * v)))
vib = lambda n, d=.8: xylo(n, max(d, .6)); stab = lambda at, c=(64, 67, 71, 74), v=.3: [put(at, brass(n, .22), v, (i - 1.5) * .3) for i, n in enumerate(c)]
jazz(0, s[3]); play(0, [(76, .67), (79, .33), (78, 1), (76, .67), (71, .33), (74, 2)], vib, .32); stab(w(0, "spy")); stab(w(0, "cat"), (66, 69, 73, 76), .36); put(w(0, "cat"), swish(.4), .6)
play(s[1], [(71, .67), (74, .33), (76, 2)], vib, .28); put(w(1, "hidden"), square(88, .07), .16); put(w(1, "hidden") + 6, square(88, .07), .16)
for q in ("walk", "sit", "listen"): put(w(2, q), tick(), .8); put(w(2, q), vib(83, .4), .26)
put(w(3, "no"), tuba(28, .8), 1.0); put(w(3, "no") + 2, clank(), .3)
for i in range(6): put(s[4] + i * 5, whistle(94 + i % 3 * 2, .1, 98), .12, .5 - i * .1)
put(w(4, "box") - 2, low(thump(180, 80, .2), 900), 1.2); jazz(s[4], s[5], .8, (43, 45, 40)); put(w(4, "lunch"), xylo(88, .5), .4); [put(w(4, "lunch") + 8 + i * 8, low(rng.normal(size=int(.06 * SR)), 1500), .4) for i in range(3)]
for q in np.arange(s[5], w(5, "costs"), 9): put(q, swish(.14), .4)
m = w(5, "costs"); [put(m + i * 5, high(clank(), 1800), .24, np.sin(i)) for i in range(16)]; jazz(s[5], s[6], .8, (40, 41, 42, 43)); stab(w(5, "millions"), (63, 66, 69, 72))
jazz(s[6], w(6, "this"), .7); put(w(6, "secret"), thump(240, 70, .16), 1.4); q = w(6, "this"); put(q, tuba(28, .6), .8); put(q + 24, snap(), .8)
k = w(7, "won"); stab(s[7], (64, 67, 71, 74)); put(k - 6, whistle(86, .3, 66), .14); put(k + 4, clank(), .4); jazz(k, s[8] - 16, 1.1); play(k, [(76, .67), (79, .33), (83, 1.5)], vib, .4); stab(s[8] - 14, (64, 68, 71, 76), .4); put(s[8] - 14, bass(28, 1), 1.0); z.end()
