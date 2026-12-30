"""Score for FORGET: a waltz he does not know, until he does. Run: python sound/forget.py"""
from loop import *
N = 450; put = ring(N); W = (67, 71, 74, 79, 78, 74, 71, 74, 76, 74, 71, 67)
def waltz(a, n, step=5.6, how=lambda q: pluck(q, .5, .6), v=.9, st=0, bass=True):
    for j in range(n):
        put(a + j * step, how(W[(j + st) % 12]), v)
        if bass: put(a + j * step, tuba((43, 38, 40, 36)[(j // 3) % 4], .2) if j % 3 == 0 else tick(), .9 if j % 3 == 0 else .4)
put(0, whistle(94, .3, 74), .55); put(0, pluck(67, .3), .7); put(8, thump(190, 46, .4), 2.1); put(8, crash(.6), .9); [put(10 + j * 2.3, clank(), .25 - j * .04) for j in range(4)]
for j in range(6): put(14 + j * 4.6, xylo((88, 84, 90, 83, 91, 82)[j], .4), .35, (-.6, .6)[j % 2])
put(28, square(58, .1), .35); put(33, square(64, .18), .35)
waltz(46, 9); put(44, swish(.2), .8); put(74, square(56, .1), .35); put(79, square(61, .2), .35); put(92, whistle(76, .3, 66), .25)
waltz(104, 4, st=9); [put(127 + j * 5, high(low(rng.normal(size=int(.07 * SR)), 4000), 900) * np.exp(-t(.07) * 40), 1.3) for j in range(5)]; put(126, thump(260, 130, .1), 1.0); play(132, [(72, .12), (76, .24)], lambda q, d: xylo(q, d + .2), .5); put(131, square(43, .3), .4)
put(156, whistle(60, .3, 80), .3)
for j in range(9): put(166 + j * 5.4, reedy((60, 64, 67, 72, 71, 67, 69, 65, 64)[j], .26), .5); put(166 + j * 5.4, tuba((36, 43, 43)[j % 3], .15), .7)
for j, q in enumerate((67, 71, 74, 71, 67)): put(220 + j * 8, xylo(q, .8), .5); put(220 + j * 8, brass(q - 24, .4), .22)
put(258, thump(230, 90, .15), 1.3); put(258, clank(), .5); put(260, whistle(60, .5, 88), .4)
# click: the heart knows
put(276, thump(120, 40, .5), 2.1); put(276, clank(), .4); [put(280 + j * 14, thump(80, 44, .16), 1.4) for j in range(4)]; [put(284 + j * 14, thump(74, 42, .14), 1.0) for j in range(4)]
for i in range(3): put(290 + i * 14, swish(.18), .7); [put(290 + i * 14 + m * 3, xylo((79, 83, 86, 91, 90, 86, 83, 86, 88)[i * 3 + m], .7), .6) for m in range(3)]
waltz(330, 3, 4.6, lambda q: pluck(q, .4, .6), .8, 0, False); put(344, thump(150, 40, .5), 1.6); put(344, crash(1.0), .5)
for q in (43, 55, 59, 62, 67): put(344, brass(q, 1.9), .34); put(344, pluck(q + 12, 1.6, .5), .5)
waltz(350, 8, 6, lambda q: xylo(q + 12, .5), .7); put(394, bubble(400, 700, .1), .8); put(410, whistle(64, .3, 72), .25); put(428, swish(.2), .7); put(430, whistle(94, .66, 90), .4)
save("forget", .01)
