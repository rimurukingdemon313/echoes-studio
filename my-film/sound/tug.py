"""Score for TUG: drums of a great match, one pull, one secret. Run: python sound/tug.py"""
from loop import *
N, Y, S = 296, 146, 216; put = ring(N)
for i in range(22):
    a = i * 8
    if a >= Y - 6: break
    put(a, thump(130, 42, .24), 1.1 if i % 4 == 0 else .55)
    if i % 4 == 2: put(a, snare(), .55)
    put(a, tuba((33, 33, 36, 33, 38, 36, 33, 31)[i % 8] + i // 11, .22), .8); put(a + 4, tick(), .35)
[put(50 + i * 8, bubble(300, 700, .1), .3 + i * .04) for i in range(11)]; put(88, whistle(52, 1.9, 76), .28)
play(8, [(57, .12), (60, .12), (64, .3)], brass, .6); put(Y - 2, swish(.3), 1.2); put(Y, thump(170, 30, .6), 2.0); put(Y, crash(1.1), .8); put(Y + 4, whistle(66, 1.0, 98), .5); play(Y + 8, [(36, .3), (43, .3)], brass, .5)
play(192, [(69, .1), (73, .1), (76, .1), (81, .4)], brass, .7); [put(192 + j * 7, snare(.05), .4) for j in range(4)]
[put(S + 4 + j * 6, tuba(28 + j, .2), .9) for j in range(6)]; put(S + 40, bubble(400, 1100, .15), .9)
for i in range(3): put(S + 44 + i * 11, pluck((52, 55, 59, 57, 55, 52, 50, 52, 45)[i], .35, .7), .9); put(S + 49.5 + i * 11, snap(), .5)
put(264, xylo(88, .5), .9); put(267, xylo(95, .6), .7); play(276, [(57, .1), (45, .35)], tuba, 1.0); put(285, swish(.3), .7); save("tug", .01)
