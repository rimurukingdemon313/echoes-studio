"""Score for SOAP: they laugh, a monster stamps in, a scrubbing samba, the drain, a lullaby, and the samba again three times faster. Run: python sound/soap.py"""
from loop import *
N = 470; put = ring(N)
THUD, FLEE, BRAVE, SCRUB, CLEAN, WHERE, DRIFT, SWIRL, BURST, SMACK, UP, WASH, BACK = 34, 56, 84, 98, 154, 192, 214, 242, 262, 280, 288, (334, 360, 386), 414
def ha(at, n, top, p, v=.34): [put(at + i * 3.4, reedy(top - i % 2 * 3 - i * .4, .085), v, p) for i in range(n)]
def scrub(at, v=1.0, q=3.5): [put(at + i * q, high(swish(q / 30 * .9), 2600 if i % 2 else 1700), .8 * v, (-1) ** i * .3) for i in range(2)]
def samba(at, beats, root, v=1.0, q=7.0, lead=None):
    for i in range(beats):
        a = at + i * q; b = (root, root + 7, root + 5, root + 7)[i % 4]; put(a, tuba(b - 12, .14), .55 * v); put(a, thump(120, 50, .1), .55 * v); put(a + q * .5, snare(), .13 * v)
        for h in (0, .5, .75): put(a + q * h, tick(), .22 * v, .4)
        for h, n in ((.25, 16), (.5, 19), (.75, 24)): put(a + q * h, pluck(b + n - 12, .09, .8), .28 * v, -.35)
        scrub(a, .6 * v, q / 2)
    for i, n in enumerate(lead or []):
        if n: put(at + i * q / 2, xylo(n, .25), .44 * v, .1); put(at + i * q / 2, whistle(n, .1), .13 * v, .2)
# they laugh
def tease(at):
    for i, (b, x) in enumerate(((48, 64), (43, 65), (48, 67), (43, 62))): put(at + i * 8.5, tuba(b - 12, .14), .45); put(at + i * 8.5 + 4.2, pluck(x, .1, .6), .3, .3); put(at + i * 8.5 + 4.2, tick(), .2)
tease(0); ha(0, 9, 76, -.5); ha(2, 9, 71, .4, .28); ha(5, 8, 83, .6, .2); put(12, whistle(72, .5, 69), .16)
for a in (THUD, THUD + 9): put(a, thump(90, 28, .5), 1.1); put(a, tuba(29, .3), .7); put(a, crash(.3), .12); put(a + 1, clank(), .16, .5)
put(THUD + 15, brass(41, .6, -2, .5), .5, .3); put(THUD + 15, brass(47, .6, -2, .5), .34, .3); put(THUD + 18, low(rng.standard_normal(int(.6 * SR)), 300) * np.linspace(1, 0, int(.6 * SR)), .8)
# they run
for i in range(9): a = FLEE + i * 3; put(a, pluck(72 - (i % 4) * 2 + (i // 4), .07, .9), .5, -.1 * i); put(a, tick(), .4); put(a + 1.5, thump(260, 140, .04), .3, -.1 * i)
for i, n in enumerate((91, 88, 93, 86)): put(FLEE + 1 + i * 2.4, whistle(n, .3, n - 9), .2, (-1) ** i * .5)
# she does not
for i in range(3): put(70 + i * 4.5, brass(60 + (0, 4, 7)[i], .14), .36); put(70 + i * 4.5, snare(), .2)
put(BRAVE, boing(.2), .44); put(BRAVE, whistle(72, .36, 91), .34, -.2)
samba(SCRUB, 8, 48, 1.0, 7.0, [84, 0, 83, 84, 88, 0, 86, 84, 79, 0, 81, 83, 84, 86, 88, 91])
for i in range(20): put(SCRUB + i * 2.7, bubble(500 + (i * 137) % 700, 1100 + (i * 211) % 700, .05), .22, np.sin(i * 2) * .6)
put(CLEAN, crash(.8), .36); put(CLEAN, thump(160, 44, .3), .9); put(CLEAN, bubble(300, 2200, .2), .5); [put(CLEAN, brass(n, .5), .22) for n in (52, 60, 64, 67)]
for i, n in enumerate((84, 88, 91, 96, 91, 96, 100)): put(CLEAN + 2 + i * 2, bell(n, .5), .34, np.sin(i) * .5)
def woof(at, v=.5): put(at, brass(55, .09, 4, .1), v, .3); put(at, thump(300, 140, .08), v * 1.2, .3)
for a in (168, 174, 183): woof(a)
put(CLEAN + 12, xylo(91, .2), .3, -.3)
for i, (b, x) in enumerate(((48, 67), (45, 64), (41, 65))): put(170 + i * 8, tuba(b - 12, .15), .4); put(174 + i * 8, pluck(x, .12, .6), .3)
# where is she?
put(WHERE, whistle(79, .2, 84), .26, .3); put(WHERE + 8, whistle(76, .2, 81), .26, -.3); put(206, pluck(60, .5, .4), .5); put(206, whistle(88, .3, 80), .2)
def water(a, sec, v): w = rng.standard_normal(int(sec * SR)); s = t(sec); put(a, low(high(w, 300), 1500) * (.6 + .4 * np.sin(2 * np.pi * 3.2 * s)) * np.minimum(1, np.minimum(s / .2, (sec - s) / .2)), v, -.2)
water(DRIFT - 4, 2.5, .3)
for i in range(12): put(DRIFT + i * 2.4, pluck(76 - i, .12, .7), .36, .3 - i * .05)
for i in range(13): a = SWIRL + i * 3; n = (57, 60, 63, 66)[i % 4]; put(a, pluck(n + i // 4, .09, .8), .5, np.sin(i * .8) * .6); put(a, tuba(33 + i // 4, .09), .5 if i % 2 == 0 else 0); put(a, tick(), .3); put(a + 1.5, bubble(900 - i * 30, 500 - i * 20, .05), .3)
for a in (222, 236, 250): put(a, brass(62, .2, 5, .3), .22, .4)
put(BURST, snap(), .8, .4); put(BURST, crash(.4), .24, .4); put(BURST, whistle(96, .6, 67), .36, .2); [put(BURST + i * 2, brass(55 + i * 2, .1), .26) for i in range(8)]
put(SMACK, thump(190, 50, .3), 1.1, -.2); put(SMACK, low(swish(.2), 900), .9, -.2); put(SMACK, boing(.3), .4); put(SMACK, crash(.5), .24)
# a music box
LULL = [(0, 79), (4, 84), (8, 88), (12, 86), (16, 84), (20, 83), (24, 84), (31, 91), (35, 88), (40, 84)]
for a, n in LULL: put(UP + 2 + a, bell(n, 1.0), .5, -.1); put(UP + 2 + a, xylo(n - 12, .5), .22, .1)
for i, (b, x) in enumerate(((48, 64), (45, 60), (41, 57), (43, 59))): put(UP + 2 + i * 11, pluck(b, 1.0, .35), .5); put(UP + 7 + i * 11, pluck(x, .8, .35), .3, .3)
put(UP + 17, bubble(500, 1200, .1), .5); woof(WASH[0] - 14, .4); put(WASH[0] - 8, snare(), .2); put(WASH[0] - 5, snare(), .26); put(WASH[0] - 2, snare(), .32)
# again, and again, and again
for j, a in enumerate(WASH):
    L = [84, 88, 86, 84, 91, 88, 86, 0]; samba(a, 4, 48 + j * 2, .95, 6.5, [n + j * 2 if n else 0 for n in L]); put(a, swish(.16), .5, .4); put(a + 15, thump(170, 55, .15), .7); put(a + 15, crash(.3), .2); put(a + 16, bell(96 + j * 2, .4), .36); put(a + 20, swish(.16), .4, -.4)
put(WASH[0] + 18, whistle(86, .22, 79), .24); put(WASH[1] + 18, whistle(98, .12, 101), .22); woof(WASH[2] + 18)
# the new ones
for i, p in enumerate((-.5, -.2, .2, .5)): a = BACK + i * 5; put(a, whistle(84 + i * 2, .2, 74 + i * 2), .14, p); put(a + 7, thump(170, 70, .1), .7, p); put(a + 7, pluck((60, 64, 67, 72)[i], .2, .7), .5, p)
put(BACK + 12, bubble(400, 900, .1), .3, .5); put(BACK + 12, thump(140, 70, .1), .4, .5)
ha(N - 32, 9, 76, -.5); ha(N - 29, 9, 71, .4, .28); ha(N - 26, 7, 83, .6, .2); tease(N - 34); save("soap", .01)
