"""Score for LIFT: lift music, a lot of useless clicking, and one click that works. Run: python sound/lift.py"""
from loop import *
N = 444; put = ring(N); B = 46
SHUT1, OPEN2, SHUT2, SEES, OPEN3, WILL, ZAP, HAND, TAKE, WIDE, OUT, SHUT4, AGAIN = 46, 68, 104, 142, 184, 232, 284, 318, 352, 366, 398, 410, 430
CH = [(48, 64, 67, 71), (45, 60, 64, 67), (50, 65, 69, 72), (43, 62, 65, 71)]
TUNE = [[(0, 76), (1.5, 74), (2, 79), (3.5, 76)], [(0.5, 72), (1.5, 74), (2, 76)], [(0, 77), (1, 76), (1.5, 74), (2.5, 81)], [(0, 79), (1.5, 77), (2, 74), (3, 71)]]
def lounge(at, bar, vol=1.0, sad=0):
    b, *up = CH[bar % 4]; q = B / 4
    for i in (0, 2): put(at + i * q, pluck(b - sad, .7, .5), .75 * vol); put(at + (i + 1.5) * q, pluck(b + 7 - sad, .35, .5), .4 * vol)
    for i in (0, 1.5, 2.5): [put(at + i * q, pluck(n - sad, .35, .4), .3 * vol, (j - 1) * .4) for j, n in enumerate(up)]
    for i in range(8): put(at + i * q / 2, tick(), (.16 if i % 2 else .09) * vol, .3)
    for i, n in TUNE[bar % 4]: put(at + i * q, xylo(n - sad, .5), .42 * vol, -.15); put(at + i * q, bell(n + 12 - sad, .5), .07 * vol)
for i in range(3): lounge(i * B, i)
lounge(3 * B + 6, 3, .55, 1)                                              # he has seen the plug: the same tune, a little lower
def doors(at, shut): put(at, swish(.3), .5); put(at + 7, thump(150 if shut else 210, 60, .14), .55 if shut else .25)
for a in (SHUT1, SHUT2, SHUT4): doors(a, True); put(a + 9, bell(84, .5), .3)
for a in (OPEN2, OPEN3, AGAIN): put(a - 3, bell(88, .6), .34); put(a + 3, bell(84, .7), .34); doors(a, False)
JABS = [12, 18, 24, 30, 36, 78, 83, 88, 93, 98] + [204 + i * 4 for i in range(19)]
for i, a in enumerate(JABS): put(a, clank(), .16); put(a, tick(), .7); put(a, bubble(520, 380, .05), .3)
for a in (SHUT1 + 10, SHUT2 + 10): [put(a + i * 3, xylo(n, .25), .5) for i, n in enumerate((72, 76, 79, 84))]   # I did that!
put(SEES - 8, bubble(700, 240, .3), .5); put(SEES, tuba(41, .7), .6); put(SEES + 16, whistle(72, .7, 67), .3)
# somebody big is coming
for i in range(8): a = OPEN3 + 12 + i * 11.5; put(a, thump(95, 34, .32), .55 + i * .09); put(a, low(snare(), 900), .12 + i * .03); put(a + 5.75, pluck(36 + (i % 2), .25, .5), .6)
for i in range(4): a = OPEN3 + 14 + i * 24; put(a, square(81, .16) * .5, .17); put(a + 8, square(76, .16) * .5, .17)
for i in range(9): put(WILL + i * 5.6, reedy(52 + i, .18), .34 + i * .02)
put(OPEN3 + 26, brass(38, .5, -2, .3), .5); put(WILL + 24, brass(41, .6, -3, .4), .62)
put(ZAP, crash(.5), .42); put(ZAP, square(93, .08) * .5, .4); put(ZAP + 2, square(98, .1) * .5, .36); put(ZAP + 4, thump(190, 38, .5), 1.15); put(ZAP + 4, clank(), .5)
for i, n in enumerate((60, 64, 67, 72, 76)): put(ZAP + 9 + i * 2.5, brass(n, .5 if i == 4 else .14), .42)
for i in (0, 9): put(HAND + i, thump(120, 70, .1), .7)                    # knock, knock
put(HAND + 10, swish(.3), .35); put(HAND + 22, boing(.3), .3); put(TAKE - 4, bubble(300, 800, .16), .6)
for i, n in enumerate((76, 79, 84)): put(TAKE + 2 + i * 3, bell(n, .6), .34)
put(WIDE + 4, brass(60, .22), .4); put(WIDE + 12, brass(65, .5), .4)
for i in range(3): lounge(N - 2.5 * B + i * B, i + 2, .8) if i < 2 else [put(N - .5 * B + q, pluck(n, .3, .4), .3) for q, n in ((0, 67), (11.5, 71), (17, 74))]
put(OUT, square(90, .07) * .5, .3); put(OUT + 2, bubble(600, 200, .25), .55)
save("lift", .01)
