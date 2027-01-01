"""Score for PENNY: a hopeful little street tune, a winter, and the one cent that was missing. Run: python sound/penny.py"""
from loop import *
N = 456; put = ring(N); B = 12
HAND, PASS, GRAB, STOMP, OFF, SNOW, SHOP, NO, MOUSE, ST2, STOPS, WAKE, ME, NOD, PICK, SHOP2, DROP, TEN, CROWN, HUG, BACK, LIE, MELT, LAST = 56, 72, 84, 104, 114, 122, 154, 188, 200, 222, 240, 250, 258, 276, 284, 306, 314, 324, 340, 356, 390, 414, 420, 436
# the penny's own tune: five notes that climb and never quite arrive, until the till
HOPE = (67, 71, 74, 76, 78)
CH = [(43, 59, 62, 67), (40, 59, 64, 67), (36, 60, 64, 67), (38, 57, 62, 66)]
def street(at, beats, vol=1.0, first=0):
    for i in range(beats):
        b, *up = CH[((i + first) // 2) % 4]; a = at + i * B
        put(a, pluck(b + (7 if i % 2 else 0), .35, .5), .75 * vol); put(a, thump(120, 50, .12), .5 * vol); [put(a + B / 2, pluck(n + 12, .12, .8), .2 * vol, (j - 1) * .45) for j, n in enumerate(up)]; put(a + B / 2, snap(), .3 * vol, .2)
        put(a + B / 4, tick(), .1 * vol, -.4); put(a + 3 * B / 4, tick(), .1 * vol, .4)
street(0, 5)
for i, n in enumerate(HOPE[:4] + (74, 76, 74, 71)): put(i * 6, xylo(n + 12, .3), .45, -.1); put(i * 6, whistle(n + 12, .15), .13, .2)
for a, p in ((8, -.6), (20, .5), (34, -.6), (46, .5), (LAST, .5)):
    put(a, thump(150, 44, .22), .95, p); put(a, low(swish(.12), 1600), .4, p); put(a + 10, swish(.28), .3, p)
for a in (36, 58): put(a, boing(.18), .32)
# the hand that is not for him
for i, n in enumerate(HOPE[:4]): put(HAND + i * 4, bell(n + 12, .5), .36); put(HAND + i * 4, pluck(n, .3, .5), .4)
put(HAND - 6, whistle(72, .5, 84), .2)
put(PASS, whistle(82, .5, 64), .4); put(PASS + 2, brass(58, .5, -2, .3), .36); put(GRAB, bubble(500, 1300, .12), .6, .5)
for i, n in enumerate((79, 83, 86)): put(GRAB + 2 + i * 3, brass(n - 12, .16), .28, .5)
put(GRAB + 8, whistle(62, .5, 66), .28); put(STOMP - 9, whistle(50, .3, 78), .22)
put(STOMP, thump(190, 34, .5), 1.0); put(STOMP, crash(.4), .3); put(STOMP + 1, square(40, .12), .2); put(OFF, bubble(200, 700, .18), .6)
for i in range(4): put(OFF + 3 + i * 3, xylo(93 - (i % 2) * 4, .2), .18, (-1) ** i * .5)
# winter
for i, (b, a1, a2) in enumerate(((52, 67, 71), (48, 64, 72), (45, 64, 69))): put(SNOW + i * 11, pluck(b, 1.1, .3), .62); put(SNOW + i * 11 + 4, pluck(a1, .7, .3), .26, -.3); put(SNOW + i * 11 + 7, pluck(a2, .7, .3), .26, .3)
for q, n, d in ((0, 79, .4), (8, 76, .4), (16, 74, .35), (24, 71, .5)): put(SNOW + q, bell(n, d + .5), .26)
put(SNOW, high(low(swish(1.1), 1500), 300), .5)
# the shop: a small waltz of hope, three cents, and one short
for i, a in enumerate((SHOP, SHOP + 12, SHOP + 24)): put(a, tuba((43, 48, 50)[i], .25), .5); [put(a + 6, pluck(n, .15, .6), .28) for n in ((67, 71), (67, 72), (66, 72))[i]]
for i, a in enumerate((167, 175, 183)): put(a, clank(), .28); put(a, bell(HOPE[i] + 12, .5), .46); put(a, tick(), .4)
for a in (NO, NO + 6): put(a, square(46, .14), .34); put(a, reedy(45, .14), .34)
for i, n in enumerate((71, 67, 64, 59)): put(MOUSE + i * 5, whistle(n + 12, .3, n + 12.5), .3)
for n in (40, 59, 64, 67): put(MOUSE, pluck(n, 1.2, .3), .4)
for i in range(12): put(MOUSE + 2 + i * 1.5, tick(), .28 if i % 2 else .16, -.3)
# the cat finds him
for i in range(3): put(ST2 + i * 7, low(swish(.15), 1100), .6, -.5 + i * .15); put(ST2 + i * 7, pluck(40, .25, .4), .4)
put(STOPS, pluck(74, .3, .7), .42); put(STOPS + 3, pluck(79, .4, .7), .42); put(STOPS, tick(), .5)
for i in range(3): put(WAKE - 5 + i * 3, low(swish(.1), 2400), .5)
put(WAKE + 1, bubble(300, 900, .16), .6)
for i, n in enumerate((74, 78)): put(ME + 3 + i * 6, xylo(n, .25), .5); put(ME + 3 + i * 6, whistle(n, .16, n - 2), .24)                 # me?
for i in range(2): put(NOD + i * 5, pluck(67 + i * 7, .25, .6), .5)
for i in range(11): put(PICK + i * 2, pluck(62 + [0, 2, 5, 7, 9, 12, 14, 17, 19, 21, 24][i], .4, .6), .4, -.4 + i * .08); put(PICK + i * 2, tick(), .2)
put(PICK, swish(.6), .5); [put(PICK, brass(n, .6, 1, .1), .2) for n in (50, 57, 62)]
for i in range(6): put(SHOP2 + i * 3, snare(), .12 + i * .04); put(SHOP2 + i * 3, tuba(38, .1), .4)
put(DROP, whistle(74, .3, 90), .34)
# ten dollars: the fifth note at last
put(TEN, crash(.9), .46); put(TEN, thump(180, 40, .4), 1.0); put(TEN, clank(), .3)
for a, c in ((TEN, (55, 62, 67, 71)), (TEN + 8, (57, 62, 66, 74)), (CROWN, (55, 62, 67, 79))): [put(a, brass(n, .26 if a < CROWN else .55), .28, (j - 1.5) * .3) for j, n in enumerate(c)]; put(a, tuba(43, .3), .7)
for i, n in enumerate(HOPE + (79,)): put(TEN + i * 2.5, bell(n + 12, .8), .4)
for i in range(10): put(TEN + 4 + i * 2.4, xylo(91 + (i * 5) % 12, .25), .22, (-1) ** i * .5)
put(CROWN, bell(91, 1.0), .44); cheer(TEN + 2, 1.0, .22)
# a warm mouse
for i, (b, a1, a2) in enumerate(((48, 64, 67), (50, 66, 69), (43, 62, 67))): put(HUG + i * 11, pluck(b, 1.0, .4), .66); put(HUG + i * 11 + 4, pluck(a1, .6, .4), .32, -.3); put(HUG + i * 11 + 8, pluck(a2, .6, .4), .32, .3)
for q, n, d in ((0, 76, .4), (8, 79, .3), (14, 78, .3), (20, 74, .3), (26, 79, .5)): put(HUG + q, whistle(n, d, n - .5), .34); put(HUG + q, bell(n, .5), .12)
# and back to his place, whistling
for q, n in ((0, 79), (5, 83), (9, 86), (13, 83), (18, 79)): put(BACK + q, whistle(n, .16), .34)
for i in range(4): put(BACK + i * 6, tick(), .5); put(BACK + i * 6, pluck(55 + (i % 2) * 7, .15, .6), .45)
put(LIE + 3, bell(93, .7), .5); put(LIE + 3, bubble(900, 1500, .07), .4)
for i, n in enumerate((62, 66, 69, 74)): put(MELT + i * 3, pluck(n + 12, .3, .5), .3)
street(N - 2 * B, 2, 1.0, 6); put(LAST + 2, whistle(91, .3, 72), .28, .5); put(LAST + 10, clank(), .24, .5); save("penny", .01)
