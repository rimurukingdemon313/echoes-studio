"""Score for TIN: a choir sings for every box, and every box lets it down. The last one does not. Run: python sound/tin.py"""
from loop import *
N = 462; put = ring(N)
TIN, TUB, CHOC, FAST, LOW, SEW, END = 62, 126, 180, (228, 246, 264), 282, 334, 402
def choir(notes, frames, v=.3, rise=.7):
    s = t(frames / 30); w = np.zeros(len(s))
    for i, n in enumerate(notes):
        q = 440 * 2 ** ((n - 69) / 12)
        for d in (-.004, .003): ph = 2 * np.pi * np.cumsum(q * (1 + d + .006 * np.sin(2 * np.pi * 5.2 * s + i))) / SR; w += np.sin(ph) + .45 * np.sin(2 * ph) + .2 * np.sin(3 * ph)
    return w / len(notes) * (s / s[-1]) ** rise * np.minimum(1, (s[-1] - s) / .03) * v
def hope(at, frames, root, v=1.0):
    put(at, choir((root, root + 4, root + 7, root + 12), frames, .34 * v))
    for i in range(int(frames // 4)): put(at + i * 4, bell(root + 12 + (0, 4, 7, 12, 16, 19, 24)[i % 7], .4), .16 * v + .02 * i, np.sin(i) * .6)
def wah(at, n=58, v=.5, gap=5): [put(at + i * gap, brass(n - i, .16 if i < 2 else .5, -.6 if i < 2 else -2.2, .25), v, (-1) ** i * .15) for i in range(3)]
def pluckbass(at, b, xs, v=1.0, q=5.0): put(at, tuba(b - 12, .13), .5 * v); put(at, pluck(b, .15, .6), .4 * v); [put(at + q, pluck(x, .1, .7), .26 * v, s * .3) for x, s in zip(xs, (-1, 1))]; put(at + q, snap(), .24 * v)
# he wants it
for i in range(4): pluckbass(i * 10, (48, 43, 45, 47)[i], ((64, 67), (65, 71), (64, 69), (65, 74))[i])
for a, n in ((0, 84), (5, 83), (10, 84), (15, 88)): put(a, xylo(n, .25), .42); put(a, whistle(n, .12), .14)
for a, n, m in ((22, 72, 84), (38, 77, 91)): put(a, boing(.16), .34); put(a, whistle(n, .3, m), .28, .3)
for a, p in ((34, .4), (47, .1)): put(a, thump(190, 80, .1), .7, p); put(a, xylo(91, .2), .4, p)
for i in range(5): put(36 + i * 3.2, pluck(60 + i * 2, .1, .8), .36); put(36 + i * 3.2, tick(), .3)
put(50, clank(), .24); put(51, whistle(96, .36, 64), .32); put(TIN - 1, thump(130, 40, .3), 1.0); put(TIN - 1, clank(), .5); put(TIN - 1, crash(.3), .16)
# the tin
o = TIN + 30; hope(TIN + 2, 27, 60); put(TIN + 1, tick(), .5); put(o, bubble(400, 1100, .1), .6); put(o, clank(), .3)
for i in range(4): put(o + 2 + i * 2, xylo((79, 78, 79, 78)[i], .1), .3)
for i in range(3): put(o + 9 + i * 2.3, tick(), .5)
put(o + 16, whistle(100, .5, 74), .36); put(o + 16, thump(300, 120, .08), .9); put(o + 16, crash(.3), .2); put(o + 16, boing(.3), .4); wah(o + 21, 58, .42, 4)
# the ice cream
o = TUB + 22; hope(TUB + 1, 20, 62); put(o, bubble(400, 1100, .1), .5); put(o, high(swish(.5), 2400), .8)
for i in range(6): put(o + 3 + i * 1.6, bell(103 - i * 2, .3), .22, np.sin(i * 2) * .6)
wah(o + 8, 56, .36, 4.5)
for i in range(11): put(o + 13 + i * 1.5, tick(), .5, (-1) ** i * .2); put(o + 13 + i * 1.5, xylo(96 + i % 2, .05), .16)
# the chocolates
o = CHOC + 18; hope(CHOC + 1, 16, 64); put(o, bubble(400, 1100, .1), .5); put(o + 1, brass(52, .2, 1, .2), .3)
s = t(.56); z = np.sign(np.sin(2 * np.pi * 110 * s)) * (.5 + .5 * np.sign(np.sin(2 * np.pi * 15 * s))) + .6 * high(rng.standard_normal(len(s)), 3000); put(o + 7, z * np.minimum(1, (s[-1] - s) / .05), .26)
put(o + 7, thump(200, 60, .2), .8); put(o + 7, whistle(84, .55, 88), .26)
for i in range(8): put(o + 7 + i * 2, snap(), .5, (-1) ** i * .5)
put(o + 25, thump(140, 60, .1), .5)
# jam, cake, a present
for j, a in enumerate(FAST):
    put(a, choir((65 + j * 2, 69 + j * 2, 72 + j * 2, 77 + j * 2), 5, .42, .4)); put(a + 5, bubble(400, 1100, .08), .5); put(a + 5, brass(57 - j, .36, -2.4, .25), .46); put(a + 5, tuba(45 - j, .2), .5); put(a + 5, thump(150, 60, .12), .7)
for i in range(7): put(FAST[0] + 6 + i * 1.6, clank(), .13, np.sin(i * 2) * .6)
put(FAST[1] + 8, reedy(50, .2), .4); put(FAST[2] + 8, boing(.25), .4)
# nothing. nobody. no cookie
put(LOW, thump(120, 38, .4), .9); put(LOW, crash(.3), .18)
for i, (a, n, m) in enumerate(((LOW + 2, 81, 74), (LOW + 8, 79, 72), (LOW + 14, 77, 69))): put(a, whistle(n, .22, m), .3); put(a, pluck((45, 43, 41)[i], .6, .35), .5); put(a + 3, pluck((60, 59, 57)[i], .5, .35), .3)
for a in (LOW + 20, LOW + 23, LOW + 28, LOW + 31): put(a, high(swish(.08), 2600), .8, -.2)
for i, n in enumerate((67, 71, 74, 79)): put(LOW + 32 + i * 4, pluck(n, .2, .7), .42, -.1 * i); put(LOW + 32 + i * 4, tick(), .3)
# the last box
o = SEW + 18; put(SEW, tick(), .4); [put(SEW + 3 + i * 5, pluck(43 + i, .3, .4), .4) for i in range(3)]
put(o, crash(.9), .34); put(o, thump(150, 42, .3), .9); put(o, choir((60, 64, 67, 72, 76), 17, .5, .05)); [put(o, brass(n, .6), .17) for n in (48, 60, 64, 67, 72)]
for i, n in enumerate((84, 88, 91, 96, 100, 103, 108)): put(o + i * 1.7, bell(n, .8), .34, np.sin(i) * .6)
o = SEW + 33
JOY = [88, 91, 88, 86, 84, 86, 88, 0, 89, 93, 89, 88, 86, 88, 91, 96]
for i in range(8):
    a = o + i * 4.4; put(a, tuba((48, 43, 48, 43, 41, 48, 43, 48)[i] - 12, .12), .55); put(a, thump(120, 50, .08), .55); put(a + 2.2, snare(), .15); put(a + 2.2, pluck((64, 65)[i % 2], .1, .7), .3, -.3); put(a + 2.2, pluck((67, 71)[i % 2], .1, .7), .3, .3)
    put(a + .5, high(snap(), 1200), .7, -.1); put(a + 2.6, high(snap(), 1200), .6, .1)
for i, n in enumerate(JOY):
    if n: put(o + i * 2.2, xylo(n, .2), .4, .1); put(o + i * 2.2, whistle(n, .08), .12)
# grandma puts it all back
put(END, tuba(36, .4), .5); put(END, bubble(300, 160, .25), .6)
for a in (END + 8, END + 26): put(a, low(swish(.5), 500), .7); put(a + 4, whistle(69, .3, 65), .14)
for i in range(6): a = END + 16 + i * 6; put(a, swish(.12), .4, .4 - i * .1); put(a + 6, thump(210, 100, .07), .55, .3 - i * .1); put(a + 6, xylo((72, 76, 79, 84, 88, 91)[i], .2), .34, .3 - i * .1)
put(444, bubble(500, 1200, .1), .5, .2); put(446, bell(96, .4), .3); [put(449 + i * 4, pluck(n, .16, .7), .36) for i, n in enumerate((67, 71, 74))]; save("tin", .01)
