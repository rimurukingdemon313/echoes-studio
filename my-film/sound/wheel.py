"""Score for WHEEL: one chain, eight sounds, no first one. Run: python sound/wheel.py"""
from loop import *
N = 240; put = ring(N)
for i in range(32): put(i * 7.5, pluck((60, 64, 67, 72, 65, 69, 72, 77, 67, 71, 74, 79, 60, 67, 64, 72)[i // 2 % 16] - (0 if i % 2 else 12), .4, .6), .4); put(i * 7.5, tick(), .3 if i % 2 else .5)
for i in range(16): put(i * 15, tuba((36, 43, 41, 48, 43, 50, 36, 43)[i // 2] + (0, 7)[i % 2], .3), .7); put(i * 15 + 7.5, snare(.07), .22)
[put(i * 5, thump(300, 180, .05), .35) for i in range(48)]
[put(34 + i * 5, clank(), .12 + i * .05) for i in range(5)]; put(63, swish(.2), 1.2); put(66, thump(170, 30, .5), 1.9); put(66, crash(.5), .5); put(68, boing(.4), .5)
[put(74 + i * 4, bubble(1500 + i % 4 * 200, 700, .06), .35) for i in range(17)]; put(90, whistle(60, 2.1, 48), .22); put(164, bubble(300, 1300, .15), 1.3); put(170, boing(.3), .6)
[put(a, thump(220, 90, .1), .9) for a in (186, 200, 213)]; [put(220 + i * 6, snap(), 1.0) for i in range(5)]; put(224, xylo(84, .6), .5); put(228, xylo(91, .6), .5); save("wheel", .01)
