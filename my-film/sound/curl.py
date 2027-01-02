"""Score for CURL: eleven flowers climb a scale and the twelfth note is missing until the very end. Run: python sound/curl.py"""
from loop import *
N = 450; put = ring(N)
CUT = [(24, 44), (69, 81), (97, 105), (116, 122)] + [(132 + i * 6, 138 + i * 6) for i in range(7)]
SAW, OUT, MISS, GHOST, TRY, NO1, NO2, SAD, IDEA, STOMP, WRAP, TALL, CALM = 128, 176, 192, 212, 236, 244, 256, 264, 284, 294, 304, 356, 412
SCALE = (65, 67, 69, 70, 72, 74, 76, 77, 79, 81, 82)
def saw(frames, v=.5):
    s = t(frames / 30); w = high(rng.standard_normal(len(s)), 1700); return w * (.35 + .65 * np.abs(np.sin(2 * np.pi * 7 * s))) * np.minimum(1, np.minimum(s / .02, (s[-1] - s) / .03 + .01)) * v * .3
def walk(at, b, xs, v=1.0, gap=7.5):
    put(at, tuba(b, .16), .5 * v); put(at, pluck(b + 12, .2, .5), .4 * v); [put(at + gap, pluck(n, .13, .6), .26 * v, s * .35) for n, s in zip(xs, (-1, 1))]; put(at + gap, tick(), .2 * v, .3)
# he comes, he goes
TUNE = [(0, 72), (7.5, 77), (15, 81)]
for a, n in TUNE: put(a, whistle(n, .2), .3, -.3)
for i in range(8): walk(i * 15, (41, 36, 38, 36, 46, 41, 43, 36)[i], ((69, 72), (70, 76), (69, 74), (70, 76), (70, 74), (69, 72), (70, 74), (70, 76))[i])
for a, n, p in ((46, 84, .3), (52, 81, .3), (56, 84, .3), (86, 86, .3), (90, 84, .3)): put(a, whistle(n, .16, n + 2), .24, p)
for a in (12, 62, 92, 112): put(a, swish(.16), .5, -.4); put(a, bubble(300, 700, .1), .4, -.4)
for i, (a, b) in enumerate(CUT):
    put(a, saw(b - a), 1.0, .2); q = (b - a) / 4
    for j in range(4): put(a + j * q, pluck(SCALE[i] - 12 + j % 2 * 4, .07, .8), .22, .2)
    put(b, bubble(500, 1300, .07), .4, .3); put(b + 9, xylo(SCALE[i] + 12, .5), .55, .1); put(b + 9, bell(SCALE[i] + 12, .5), .26); put(b + 9, snap(), .3)
for a, x in ((53, 1), (87, .8), (110, .8), (126, .8)): put(a, thump(150, 60, .1), .6 * x, -.4); put(a, boing(.1), .18 * x, -.4)
# faster and faster
for i in range(16):
    a = SAW + i * 3; put(a, pluck((41, 53, 45, 53, 46, 58, 48, 60)[i % 8], .08, .8), .5); put(a, tick(), .25)
    if i % 2: put(a, snare(), .1 + i * .008)
    if i % 4 == 0: put(a, tuba((41, 45, 46, 48)[i // 4], .14), .6)
put(OUT, whistle(96, .3, 72), .3, -.1); put(186, thump(150, 55, .15), .8, -.2); put(186, boing(.25), .36, -.2)
# one is missing
for i in range(3): put(MISS + i * 7, bubble(700, 1200, .06), .36, -.2)
for a in (194, 200, 206): put(a, xylo(SCALE[10] + 12, .3), .4); put(a + 3, tick(), .3)
put(GHOST, brass(53, .5, -1, .3), .3); put(GHOST, thump(110, 38, .4), .7); put(GHOST + 2, whistle(88, .4, 76), .24, .3)
for i, (b, x) in enumerate(((50, 65), (49, 65), (48, 64), (46, 62))): put(GHOST + 4 + i * 12, pluck(b, .8, .35), .5); put(GHOST + 10 + i * 12, pluck(x, .6, .4), .32, .3 if i % 2 else -.3)
put(TRY, swish(.2), .5, -.2); put(NO1 + 6, swish(.16), .5, -.2)
for a in (NO1, NO2): put(a, thump(190, 60, .2), .9, .1); put(a, clank(), .3, .1); put(a + 1, boing(.2), .4)
for a, n in ((SAD, 74), (SAD + 7, 72), (SAD + 13, 69)): put(a, whistle(n, .34, n - .6), .28, -.1); put(a, pluck(n - 24, .6, .35), .4)
# her idea
for i, n in enumerate((77, 81, 84, 89)): put(IDEA + i * 1.6, bell(n, .5), .4, .3)
put(IDEA + 3, whistle(72, .28, 91), .24, .3)
put(STOMP, thump(120, 32, .5), 1.1); put(STOMP, crash(.6), .34); put(STOMP, tuba(29, .4), .7)
for i in range(11): put(STOMP + 2 + i * .8, bubble(1200 - i * 50, 800 - i * 30, .05), .28, (-1) ** i * .4)
# round and round, back up the same scale
for i in range(17):
    a = WRAP + i * 3; put(a, snare(), .07 + i * .016); put(a, high(swish(.14), 900), .6, np.sin(i * 1.26) * .7)
    put(a, pluck((41, 48, 53, 48)[i % 4] + i // 4, .1, .8), .5)
for i, n in enumerate(SCALE): a = WRAP + 8 + i * 4; put(a, xylo(n + 12, .4), .5, np.sin(i) * .4); put(a, brass(n - 12, .16), .2); put(a, bubble(400 + i * 70, 800 + i * 90, .06), .28)
# the twelfth note
put(TALL, crash(.9), .42); put(TALL, thump(150, 42, .35), 1.0); [put(TALL, brass(n, .6), .22) for n in (53, 60, 65, 69, 77)]; put(TALL, bell(89, 1.2), .5); put(TALL, xylo(89, .8), .5)
JOY = [(0, 84), (7.5, 81), (11, 82), (15, 84), (22.5, 86), (26, 84), (30, 89), (37.5, 88), (41, 86), (45, 84), (52, 81)]
for a, n in JOY: put(TALL + 4 + a * .95, xylo(n, .35), .44, -.1); put(TALL + 4 + a * .95, whistle(n, .16), .17, .2)
for i in range(4): a = TALL + i * 14.2; walk(a, (41, 46, 48, 41)[i], ((69, 72), (70, 74), (70, 76), (69, 72))[i], 1.05, 7.1); put(a, thump(120, 50, .1), .5); put(a + 7.1, snare(), .18)
# oh no, he looks at the wall again
put(CALM, snap(), .4, .3); put(CALM + 1, pluck(60, .3, .5), .4)
for i in range(4): put(CALM + 5 + i * 4, tick(), .4, -.3)
put(CALM + 24, whistle(77, .2, 84), .26, -.3); put(CALM + 30, reedy(64, .12, ), .34, .3); put(CALM + 33, reedy(62, .16), .34, .3); save("curl", .01)
