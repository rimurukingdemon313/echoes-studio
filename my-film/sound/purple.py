"""Score for PURPLE: a detective tiptoes, a clock runs backwards, two colours dance, a small one runs. Run: python sound/purple.py"""
from loop import *
N = 460; put = ring(N)
PEEK, REW, NIGHT, TIP, CROSS, WOW, TOG, MORE, KISS, BABY, RUN, STACHE, GLASS, LIGHT, SEE, ANGRY, TEST, NOBODY = 16, 48, 66, 88, 104, 128, 148, 184, 214, 226, 246, 262, 282, 304, 312, 336, 344, 394
B = 11.5
SNEAK = (45, 48, 52, 51, 50, 47, 44, 40)
def detective(at, beats, first=0, vol=1.0):
    for i in range(beats):
        a = at + i * B; n = SNEAK[(i + first) % 8]; put(a, pluck(n, .3, .6), .8 * vol); put(a, tuba(n - 12, .14), .4 * vol); put(a + B / 2, snap(), .38 * vol, .3); put(a + B / 2, pluck(n + 19, .1, .8), .22 * vol, -.3)
        for q in (0, .33, .66): put(a + q * B, tick(), .1 * vol, .4)
def innocent(at, vol=1.0):
    for q, n, d in ((0, 88, .14), (5, 85, .14), (9, 88, .14), (14, 91, .3), (24, 88, .14), (28, 86, .14), (33, 83, .3)): put(at + q, whistle(n, d, n - .7), .26 * vol, .15)
detective(0, 4); innocent(2)
for a in (6, 24): put(a, reedy(57, .12), .4, -.4 if a == 6 else .4); put(a, reedy(56, .12), .2, -.4 if a == 6 else .4)
for i, n in enumerate((84, 88, 91)): put(PEEK + 2 + i * 3, xylo(n, .25), .44)
put(PEEK, bubble(500, 1100, .1), .5); put(31, bell(96, .4), .36); put(40, bubble(900, 400, .1), .4)
# backwards
for i in range(9): put(REW + i * 2, xylo(96 - i * 3, .14), .34, (-1) ** i * .4); put(REW + i * 2, tick(), .5)
put(REW, (swish(.6) * np.linspace(.2, 1, int(.6 * SR))), .9); put(NIGHT - 2, bell(76, .9), .3)
# the night: a slow waltz that gets faster
for i, (b, x1, x2) in enumerate(((41, 60, 65), (46, 62, 65), (48, 58, 64), (41, 60, 69))): a = NIGHT + i * 11; put(a, pluck(b, .8, .35), .62); put(a + 3.7, pluck(x1, .4, .4), .28, -.3); put(a + 7.3, pluck(x2, .4, .4), .28, .3)
for i in range(3): put(NIGHT + i * 16, low(swish(.45), 420), .5, -.5); put(NIGHT + 8 + i * 16, low(swish(.45), 420), .5, .5)
for a, n in ((74, 77), (82, 81)): put(a, whistle(n, .2, n + 3), .3, .3 if a == 74 else -.3)
for i in range(6): put(TIP + i * 2.7, pluck(65 + i * 2, .12, .7), .4, -.5 if i % 2 else .5)
for i in range(12): put(CROSS + i * 2, high(swish(.08), 2200), .4, -.6 + i * .05); put(CROSS + i * 2, high(swish(.08), 2200), .4, .6 - i * .05)
for i, (l, h) in enumerate(((65, 81), (67, 79), (69, 77), (70, 76), (72, 72))): put(CROSS + i * 4.6, bell(l, .5), .3, -.5); put(CROSS + i * 4.6, bell(h, .5), .3, .5)
put(WOW, crash(.7), .3); put(WOW, thump(170, 50, .25), .8); [put(WOW, brass(n, .5), .24) for n in (53, 60, 65, 69)]; [put(WOW + i * 2, xylo(n, .5), .34) for i, n in enumerate((77, 81, 84, 89))]
put(WOW + 9, whistle(81, .2, 86), .26, -.2); put(WOW + 13, whistle(77, .2, 84), .26, .2)
LOVE = [(0, 77), (4, 81), (8, 84), (12, 82), (16, 81), (20, 79), (24, 77), (28, 79), (32, 81), (36, 84), (39, 86), (42, 88), (45, 89), (48, 91), (51, 93), (54, 91), (57, 93), (60, 96)]
for q, n in LOVE: put(TOG + q, xylo(n, .35), .46, -.15); put(TOG + q, whistle(n, .16), .15, .2)
for i in range(11):
    a = TOG + i * 6; b = (41, 48, 46, 48)[i // 2 % 4]; put(a, tuba(b, .16), .55); put(a, thump(125, 50, .1), .5); put(a + 3, snare(), .12 + i * .008); [put(a + 3, pluck(n, .12, .6), .24, s * .4) for n, s in ((60, -1), (65, 1))]
for a in (MORE + 7, MORE + 14, MORE + 21, MORE + 27): put(a, bubble(600, 1300, .08), .44)
put(KISS + 7, bubble(1500, 700, .07), .8); put(KISS + 8, boing(.3), .4); put(KISS + 8, crash(.4), .24); put(KISS + 8, thump(150, 50, .2), .7)
for i, n in enumerate((89, 93, 96)): put(BABY + 2 + i * 3, bell(n, .6), .42)
def giggle(at, n, v=.4, p=0): [put(at + i * 2.4, bubble(900 + (i % 2) * 260, 1250 + (i % 2) * 200, .06), v, p) for i in range(n)]
giggle(BABY + 11, 4)
# run!
for i in range(19):
    a = RUN + i * 3; put(a, pluck((45, 52, 57, 52, 44, 52, 56, 52)[i % 8], .1, .8), .62); put(a, snare(), .17 if i % 2 else .05); put(a, tick(), .3); put(a + 1.5, pluck(81 + (0, 3, 2, 5, 3, 7)[i % 6], .08, .9), .3, .3)
    if i % 4 == 0: put(a, tuba(45 - (i // 4) % 2, .12), .6)
for i in range(6): put(RUN + 8 + i * 8, reedy(72 - (i % 2) * 5, .1), .26, (-1) ** i * .5)
for a, p in ((STACHE, -.5), (GLASS, .5)): put(a, high(swish(.14), 1800), 1.1, p); put(a, whistle(84, .14, 96), .34, p); giggle(a + 5, 4, .36, p * .4)
put(LIGHT, clank(), .7); put(LIGHT, snap(), .8); put(LIGHT, brass(56, .3, -.3, .2), .4); put(LIGHT, brass(62, .3, -.3, .2), .4)
# the two of them look at each other
for i in range(6): put(SEE + 6 + i * 3.2, reedy(76 - (i % 2) * 4, .1), .36, -.4); put(SEE + 7.5 + i * 3.2, reedy(64 - (i % 2) * 4, .1), .36, .4)
put(ANGRY, brass(53, .28, -2, .2), .4); put(ANGRY, tuba(41, .25), .6)
for i, n in enumerate((65, 69, 77, 72)): a = TEST + i * 12; put(a, boing(.14), .24); put(a + 3, high(swish(.2), 2000), .8, (-.5, .5, -.2, .2)[i]); put(a + 3, xylo(n + 12, .25), .4); put(a + 9, reedy(50, .1), .3); put(a, pluck(45, .15, .5), .4); put(a + 6, tick(), .3)
for i, n in enumerate((69, 68, 72)): put(NOBODY + i * 4, pluck(n, .3, .5), .5); put(NOBODY + i * 4, whistle(n + 12, .12, n + 14), .16)
detective(N - 5 * B, 5, 3); innocent(408, 1.0); put(405, bubble(500, 1100, .1), .5); giggle(412, 5); put(421, bell(96, .4), .36); put(436, bubble(900, 400, .1), .4); save("purple", .01)
