"""Score for TWINS: a quiz show, two wrong answers, one tear. Run: python sound/twins.py"""
from loop import *
N = 420; put = ring(N)
def show(a, b, up=0):
    i = 0
    while a < b:
        q = (43, 50, 46, 50)[i % 4] + up; put(a, tuba(q - 12, .2), .95); put(a, thump(130, 48, .15), .85); put(a + 4, snare(.06), .45); put(a + 4, tick(), .3)
        if i % 2: put(a, square(q + 27, .08), .2, -.3); put(a + 2.6, square(q + 31, .08), .16, .3)
        a += 8; i += 1
put(0, brass(62, .4), .45); put(0, crash(.7), .6); show(0, 102)
for j in range(3): put(8 + j * 32, xylo(86, .4), .8); [put(8 + j * 32 + m * 8, tick(), .8) for m in range(4)]
[put(88 + m * 2, snare(.05), .15 + m * .05) for m in range(8)]; put(104, crash(.6), .6); put(110, whistle(76, .3, 60), .35)
put(122, pluck(67, .4, .6), .8); put(126, pluck(71, .4, .6), .8); put(133, whistle(60, .3, 84), .3); put(138, square(41, .45), .55); put(138, thump(160, 40, .4), 1.6); put(144, brass(47, .5, -2), .5); put(158, thump(240, 80, .2), 1.6); put(158, crash(.35), .5)
show(162, 180, 1); put(166, whistle(77, .3, 61), .35); put(183, crash(.9), .9); put(183, thump(180, 40, .4), 1.9); play(188, [(79, .1), (76, .1), (79, .22)], lambda q, d: square(q, d), .28); put(192, square(41, .4), .5); put(210, boing(.5), .8)
# lights out
put(222, thump(90, 34, .6), 1.8); play(228, [(70, .5), (67, .5), (63, .7)], lambda q, d: brass(q - 12, d + .1), .4); put(246, whistle(92, .8, 70), .4); put(269, bubble(1200, 500, .16), 1.3); put(270, xylo(91, .8), .7); put(274, xylo(94, .8), .6)
put(286, thump(230, 90, .14), 1.0); put(289, thump(230, 90, .14), 1.0); [put(278 + j * 6, pluck((58, 62, 65, 70, 74, 77)[j], .4, .5), .9) for j in range(6)]; put(294, whistle(64, .5, 88), .4)
put(324, thump(150, 40, .5), 1.6); put(324, crash(1.0), .5)
for q in (46, 58, 62, 65, 70): put(324, brass(q, 2.2), .34); put(324, pluck(q + 12, 1.6, .5), .5)
play(330, [(82, .12), (86, .12), (89, .12), (94, .5)], lambda q, d: xylo(q, d + .4), .8); [put(330 + j * 14.5, thump(110, 46, .2), 1.1) for j in range(6)]; put(344, bubble(600, 1000, .1), .7); put(N - 11, swish(.3), .6); save("twins", .01)
