"""Score for PARROT: a sea shanty on a squeezebox. Run: python sound/parrot.py"""
from mini import *

z = Story("parrot"); s, w = z.s, z.w
box = lambda n, d=.35: reedy(n, d)
def shanty(a, b, v=1.0, r=(50, 55, 57, 50)):
    bars(a, b, r, 30, lambda at, q, n: (put(at, tuba(q - 12 + (0, 7)[n % 2], .35), .75 * v), put(at, thump(120, 50, .12), .5 * v)))
    for g in (10, 20): chop(a, b, r, box, .1 * v, step=30, off=g)
tune1 = [(69, 1.33), (71, .67), (69, 1.33), (66, .67), (62, 2), (64, 1.33), (66, .67), (67, 1.33), (64, .67), (69, 2)]
shanty(0, s[1]); play(0, tune1, box, .32)
squawk = lambda k=1.0: (lambda x: np.sign(np.sin(2 * np.pi * np.cumsum(900 * k + 500 * np.sin(2 * np.pi * 9 * x)) / SR)) * np.exp(-x * 7) * np.clip(x * 60, 0, 1) * .35)(t(.3))
for i in range(3): put(w(0, "repeats") + i * 8, squawk(1 + i * .12), .4, .3)
put(s[1], brass(45, .9, 0, .4), .7); bars(s[1], w(1, "whispers"), [38], 15, lambda at, r, n: put(at, thump(90, 45, .2), .7))
for i, q in enumerate(np.arange(w(1, "whispers"), s[2], 15)): put(q, pluck((50, 53, 56, 53)[i % 4], .3, .5), .3)
def panic(a, b):
    put(a, squawk(), .7); drop(a, .8); bars(a, b, [50, 51], 7.5, lambda at, r, n: put(at, (tuba(r - 12, .15), snare())[n % 2], .55)); [put(q, squawk(1.2), .3, .5) for q in np.arange(a + 14, b, 22)]
panic(s[2], s[3]); panic(s[4], s[5]); put(w(4, "mommy"), squawk(1.5), .7)
for i, q in enumerate(np.arange(s[3], s[4], 15)): put(q, pluck((50, 53, 56, 53)[i % 4], .3, .5), .3)
put(s[5] + 8, whistle(70, .9, 58), .16); put(w(5, "mommy") + 14, tuba(36, .6), .6)
shanty(s[6], w(6, "fall")); f = w(6, "fall")
for i in range(4): put(f + i * 6, whistle(66, .5, 88), .14, i * .3 - .4); put(f + 22 + i * 6, high(swish(.5), 600), .9, i * .3 - .4); put(f + 22 + i * 6, thump(110, 40, .3), .6)
play(s[7], [(62, .5), (62, .5), (66, .5), (69, .5), (74, 2)], brass, .5); shanty(s[7] + 30, s[8]); put(s[7] + 18, clank(), .5); ding(s[7] + 24, .3)
for i, q in enumerate(np.arange(s[8], s[9] - 14, 20)): put(q, box((62, 57)[i % 2], .3), .16)
put(w(8, "bird") + 22, squawk(.8), .3); put(s[9] - 12, tuba(38, .5), .9); z.end()
