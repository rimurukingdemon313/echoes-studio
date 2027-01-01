"""Score for SCUFF: a laughing shelf, a lid, a stadium with ten seconds left, and the same laugh once more. Run: python sound/scuff.py"""
from loop import *
N = 456; put = ring(N); B = 10
WIPE, TING, DRIP, GRAB, BIN, PITCH, G1, G2, G3, PANIC, OPEN, SPOT, KICK, SPIKE, GOAL, FLASH, WALL, OUT, HOME, MUD, RAIN, LAUGH = 30, 44, 49, 70, 90, 98, 102, 126, 146, 166, 180, 198, 208, 236, 246, 290, 292, 326, 346, 370, 404, 428
VOICE = (84, 72, None, 60, 79)
def ha(at, n, vol=1.0):
    """Four balls laughing: each has its own note, all out of step."""
    for i, q in enumerate(VOICE):
        if q is None: continue
        for j in range(n): put(at + j * 4.5 + i * 1.1, reedy(q - (j % 2) * 3, .09), .26 * vol, (i - 2) * .4); put(at + j * 4.5 + i * 1.1, bubble(300 + i * 90, 240 + i * 80, .06), .14 * vol, (i - 2) * .4)
def bounce(at, beats, vol=1.0):
    for i in range(beats):
        a = at + i * B; b = (48, 55, 53, 55)[i % 4]
        put(a, tuba(b, .2), .6 * vol); put(a, thump(130, 52, .12), .5 * vol); [put(a + B / 2, pluck(n, .14, .7), .28 * vol, (j - .5) * .6) for j, n in enumerate(((64, 67), (62, 67), (65, 69), (62, 65))[i % 4])]; put(a + B / 2, snare(), .15 * vol)
bounce(0, 3); ha(0, 6)
for i, n in enumerate((72, 71, 69, 67)): put(8 + i * 5, whistle(n, .2, n + .6), .2)
for i in range(4): put(WIPE + i * 3.5, high(swish(.1), 2000), .7, (-1) ** i * .3); put(WIPE + i * 3.5, whistle(76 + i * 2, .09), .2)
put(TING, bell(96, .9), .5); put(TING, bell(91, .9), .3); put(DRIP - 4, whistle(96, .14, 84), .22); put(DRIP, low(swish(.14), 900), .9); put(DRIP, bubble(260, 120, .12), .6)
ha(DRIP + 3, 4, 1.1)
put(GRAB - 12, whistle(50, .4, 66), .24)
for i, n in enumerate((60, 59, 57, 56, 55)): put(GRAB - 2 + i * 3.4, pluck(n, .25, .4), .55); put(GRAB - 2 + i * 3.4, tuba(n - 24, .12), .4)
put(GRAB + 14, whistle(88, .2, 62), .3); put(BIN, thump(150, 40, .3), 1.0); put(BIN, clank(), .4); put(BIN + 6, clank(), .55); put(BIN + 6, thump(210, 70, .12), .7)
# ten seconds left
def crowd(at, sec, vol): x = t(sec); n = high(low(rng.normal(size=len(x)), 1700), 350); put(at, n * np.minimum(1, x * 6) * np.minimum(1, (sec - x) * 5) * (1 + .3 * np.sin(x * 9)), vol)
crowd(PITCH, 2.3, .3); [put(PITCH + a, whistle(95 + .6 * (i % 2), .07), .3) for i, a in enumerate((0, 2, 4, 6))]
for i in range(7): a = G1 + i * 9; put(a, tuba((40, 40, 43, 40, 38, 38, 41)[i], .14), .5); put(a, thump(110, 50, .1), .5); put(a + 4.5, snare(), .14); put(a + 2.2, tick(), .16); put(a + 6.7, tick(), .16)
def kick(at): put(at, thump(260, 60, .14), 1.0); put(at, snap(), .5)
kick(G1 + 4); put(G1 + 5, whistle(70, .24, 86), .3); put(G1 + 12, shot(), .8); put(G1 + 13, high(swish(.5), 1800), .7); [put(G1 + 15 + i * 2, square(64 - i * 3, .05), .16) for i in range(4)]
put(G2 + 4, clank(), .7); put(G2 + 4, thump(90, 40, .2), .9); put(G2 + 6, boing(.3), .4); [put(G2 + 8 + i * 5, reedy(74, .12), .3) for i in range(2)]
kick(G3 + 4); put(G3 + 5, boing(.22), .36); put(G3 + 9, whistle(72, .34, 98), .32); put(G3 + 18, bell(98, .5), .36)
# nobody breathes
put(PANIC, reedy(69, .2), .3); put(PANIC, brass(45, .3, -1, .2), .34)
for i in range(3): put(PANIC + i * 5, tick(), .6); put(PANIC + i * 5, pluck(45, .12, .5), .4)
put(PANIC + 8, bell(84, .4), .46); put(PANIC + 10.5, bell(88, .6), .46)
for i, n in enumerate((57, 64, 69)): put(OPEN, pluck(n, .5, .3), .34)
for i, n in enumerate((60, 64, 67, 72, 76, 79)): put(OPEN + 4 + i * 2, pluck(n + 12, .5, .5), .36); put(OPEN + 4 + i * 2, bell(n + 12, .6), .12)
put(OPEN + 3, clank(), .25)
for i in range(3): put(SPOT + i * 3.3, tuba(36, .1), .7); put(SPOT + i * 3.3, thump(80, 40, .1), .8); put(SPOT + i * 3.3, snare(), .1 + i * .07)
kick(KICK); put(KICK, crash(.5), .3); put(KICK, low(swish(1.2), 1400), .8)
for i in range(7): a = KICK + 1 + i * 4; r = (48, 48, 50, 50, 52, 53, 55)[i]; put(a, brass(r, .13), .36); put(a, brass(r + 7, .13), .26, .3); put(a, thump(120, 46, .1), .7); put(a + 2, snare(), .16 + i * .015)
for i in range(4): put(SPIKE + i * 1.6, bell(100 - i * 3, .2), .3, (-1) ** i * .4)
put(SPIKE, clank(), .36); put(SPIKE + 3, whistle(79, .25, 91), .3)
put(GOAL, thump(170, 36, .5), 1.0); put(GOAL, crash(1.0), .46); cheer(GOAL, 1.5, .5); crowd(GOAL, 1.55, .34)
for a, c in ((0, (48, 64, 67, 72)), (7, (48, 64, 67, 72)), (10, (53, 65, 69, 77)), (20, (55, 67, 71, 79)), (30, (48, 67, 72, 84))): [put(GOAL + a, brass(n, .5 if a == 30 else .2), .24, (j - 1.5) * .3) for j, n in enumerate(c)]; put(GOAL + a, tuba(c[0] - 12, .2), .6); put(GOAL + a, thump(120, 46, .12), .6)
for i, n in enumerate((84, 88, 91, 96)): put(GOAL + 2 + i * 2.5, xylo(n, .3), .3)
put(FLASH, high(swish(.2), 3000), .8); put(FLASH, snap(), .7)
# every photo
for i, n in enumerate((60, 64, 67, 72, 76, 79)): put(WALL + 6 + i * 4.5, pluck(n, .7, .4), .46, -.5 + i * .2); put(WALL + 6 + i * 4.5, bell(n + 12, .6), .18, -.5 + i * .2)
for i, q in enumerate((84, 72, 60, 79)): put(OUT + i * 2, whistle(q, .3, q + 5), .2, (i - 1.5) * .4)                       # oooh
put(HOME - 14, whistle(84, .4, 72), .16); put(HOME, thump(150, 52, .2), .9); put(HOME, boing(.2), .36)
for i, n in enumerate((72, 76, 79, 84)): put(HOME + 3 + i * 3, xylo(n, .3), .44)
for n in (48, 64, 67): put(HOME + 3, pluck(n, .7, .4), .4)
for i in range(4): a = MUD + i * 6; put(a, low(swish(.14), 1000), 1.0, (i - 1.5) * .4); put(a, bubble(280 - i * 20, 110, .12), .7, (i - 1.5) * .4); put(a, tuba((48, 52, 55, 60)[i], .14), .6)
for i, n in enumerate((72, 76, 79)): put(MUD + 24 + i * 2.5, brass(n - 12, .12 if i < 2 else .3), .32)
x = t(.85); put(RAIN, high(rng.normal(size=len(x)), 1500) * np.minimum(1, x * 12) * np.minimum(1, (.85 - x) * 5), .3)
for i in range(12): put(RAIN + i * 1.9, bubble(700 + (i * 173) % 700, 1300 + (i * 97) % 500, .05), .3, (-1) ** i * .5)
put(RAIN, whistle(67, .5, 60), .22)
ha(LAUGH, 7); bounce(N - 3 * B, 3); save("scuff", .01)
