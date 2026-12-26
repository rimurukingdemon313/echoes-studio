"""Score for AIR. A 1944 dance band that keeps losing air. Times match src/Air.tsx. Run: python sound/air.py"""
from kit import *

song(3120); say("air")
_put, _tune = put, tune


def T(f):
    """The score was written to the pictures; the narrator needed longer in some shots."""
    return f + (34 if 98 <= f < 180 else 0) + sum(x for a, x in ((180, 45), (345, 30), (525, 30), (1470, 15), (2460, 30)) if f >= a)
def put(at, x, vol=1.0, pan=0.0): _put(T(at), x, vol, pan)
def tune(at, *a, **k): _tune(T(at), *a, **k)


BLUES = [(C, 4), (C, 4), (F, 4), (C, 4), (G, 4), (F, 4), (C, 4), (G, 4)]


def swing(a, b, chords=BLUES, vol=1.0, ride=True):
    """Walking bass, a ride cymbal that skips, and a snare that answers."""
    for i, at in enumerate(np.arange(T(a), T(b), 15)):
        r, th = chords[(i // 4) % len(chords)]; _put(at, pluck(r - 24 + (0, th, 7, 9)[i % 4], .5, .25), .62 * vol, -.1); _put(at, thump(80, 42, .16), .2 * vol)
        if ride:
            _put(at, tick(.09), .3 * vol, .35)
            if i % 2: _put(at + 10, tick(.06), .24 * vol, .35); _put(at, snare(.09), .2 * vol, .2)
def horns(at, notes, vol=.34, up=0):
    """Three horns moving together, off the beat."""
    for n, b in notes:
        if n:
            for d, g in ((0, 1), (-5, .6), (-8, .5)): put(at, brass(n + d + up, max(.12, b * .42)), vol * g, -.15)
        at += b * 15
def leak(at, sec, vol=.5, top=5200):
    x = t(sec); put(at, high(rng.normal(size=len(x)), 1800) * np.minimum(1, x * 30) * (1 - x / sec) ** .4 * (.8 + .2 * np.sin(2 * np.pi * 27 * x)), vol * .6)
def raspberry(at, sec, f0=190, f1=70, vol=.6):
    x = t(sec); f = np.linspace(f0, f1, len(x)) * (1 + .12 * np.sin(2 * np.pi * 9 * x)); put(at, low(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * (.6 + .4 * np.sin(2 * np.pi * 33 * x)), 1300) * np.minimum(1, x * 40) * np.minimum(1, (sec - x) * 8), vol * .6)
def pump(at, vol=.45): put(at, swish(.22), vol); put(at + 5, bubble(200, 380, .12), vol * .8)
def engine(a, sec, f=52, vol=.14):
    x = t(sec); put(a, low(np.sign(np.sin(2 * np.pi * np.cumsum(f + 5 * np.sin(2 * np.pi * 7 * x)) / SR)), 300) * np.minimum(1, x * 3) * np.minimum(1, (sec - x) * 3), vol)


# 0 forty tons
engine(0, 3.0, 40, .2)
for i in range(6): put(i * 15, thump(70, 34, .4), .55)
for n in (36, 43, 48): put(0, brass(n, 2.4), .22)
for i in range(4): put(60 + i * 7, bubble(1700, 2300, .05), .2)
put(88, clank(), .12); put(98, tick(), .5); put(107, tick(), .5)
put(112, thump(200, 60, .15), .9); raspberry(113, 2.1, 260, 90, .7); leak(112, 2.1, .4); put(168, boing(.5), .3)
# 180 artists
swing(180, 345); horns(180, [(None, 1), (67, .5), (70, .5), (72, 1), (None, 1), (67, .5), (72, 1.4)], .3)
for a in (195, 215, 236, 258): put(a, swish(.18), .3, .4)
horns(324, [(72, .5), (76, .5), (79, 1.6)], .4); put(324, clank(), .3)
# 345 pumping
swing(345, 525, vol=.8)
for at in np.arange(349, 505, 15): pump(at, .4)
for i in range(3): put(380 + i * 24, bubble(160, 520 + i * 90, .5), .4, -.4 + i * .4); put(417 + i * 24, thump(170, 90, .12), .6)
raspberry(457, .6, 150, 60, .45); put(498, bubble(500, 1300), .4)
# 525 two bicycles
for i, n in enumerate((72, 76, 79, 76, 81, 79, 76, 72)): put(527 + i * 7.5, whistle(n, .22), .24)
swing(525, 585, [(F, 4), (C, 4)], .5, False); put(562, clank(), .22); put(570, clank(), .18)
put(591, swish(.4), .4); put(595, whistle(64, .8, 52), .3)
for i in range(4): put(627 + i * 7, brass(48 + i * 2, .2), .25)
for a in (655, 663): put(a, tick(), .5)
put(692, tick(), .5); swing(700, 750, [(C, 4)], .35); put(757, thump(150, 40, .5), 1.0); put(757, clank(), .25)
# 765 the truck
engine(765, 2.6, 58, .2); swing(765, 855, [(E, 3), (A, 3)], .8); put(835, brass(40, .4, -1), .5)
put(855, tick(), .7); x = t(3.4)
put(857, low(rng.normal(size=len(x)), 150) * (.7 + .3 * np.sin(2 * np.pi * 2 * x)) * np.minimum(1, x * 8) * np.minimum(1, (3.4 - x) * 4), 1.5)
for i, at in enumerate(np.arange(857, 958, 15)): put(at, thump(95, 32, .4), 1.0); put(at + 7, clank(), .14, (-1) ** i * .6)
# 960 fifteen miles away
for i, at in enumerate(np.arange(960, 1120, 15)): put(at, thump(66, 36, .4), .45 + .02 * i, .7)
for i in range(16): put(962 + i * 9.5, pluck(90 + (i * 5) % 7, .12, 1), .16, -.4)
for n in (44, 47, 50): put(960, brass(n, 1.6, 0, .5), .14); put(1035, brass(n + 1, 2.0, 0, .7), .16)
put(1032, bubble(500, 1400), .5)
# 1125 badges
swing(1125, 1290, vol=.9)
for i in range(9):
    at = 1159 + i * 14; put(at, swish(.16), .5, (-1) ** i * .4); put(at + 4, bubble(420 + i * 70, 1000 + i * 120, .09), .5); horns(at + 4, [(60 + (0, 3, 5, 6, 7, 10, 12, 15, 12)[i], .4)], .26)
put(1283, brass(48, .4, -3), .4)
# 1290 the plan
for i, n in enumerate((48, 51, 54, 57, 60, 57, 54, 51, 48, 51, 54, 57)): put(1290 + i * 15, pluck(n, .5, .3), .5); put(1290 + i * 15, tick(), .2, .4)
put(1360, swish(.9), .5); put(1366, thump(120, 50), .6); put(1402, swish(.9), .5); put(1408, bubble(300, 1200, .15), .6); put(1432, boing(.6), .35)
# 1470 thirty thousand
for i in range(4): put(1472 + i * 9, tuba(43 - i, .3), .4)
for i in range(26): put(1510 + i * 3, tick(.03), .25 + i * .008)
put(1530, whistle(76, .8, 60), .25); put(1588, clank(), .5); horns(1588, [(72, .5), (72, .5), (76, .5), (79, 1.4)], .4)
swing(1568, 1710, vol=1.0)
for i in range(21): put(1568 + i * 4.6, bubble(180 + (i * 53) % 200, 520 + (i * 91) % 400, .16), .34, (i % 7 - 3) / 4)
for i, at in enumerate(np.arange(1640, 1705, 7.5)): put(at, snare(.08), .25 + .02 * i)
# 1710 the hole
for i in range(5): put(1712 + i * 8, pluck(48 - i, .3, .2), .4)
put(1750, tick(), .8); leak(1750, 2.5, .75); raspberry(1756, 2.1, 420, 180, .25)
put(1768, brass(60, .3, 4), .4)
for i in range(6): put(1770 + i * 5, thump(170, 110, .08), .4)
put(1822, thump(240, 90, .1), .9); put(1828, bubble(160, 700, .9), .5); put(1862, whistle(62, .4, 72), .3)
# 1875 the binoculars
for i in range(13): put(1877 + i * 9, thump(62, 38, .26), .45 + .02 * i)
for n in (45, 48, 51, 54): put(1875, brass(n, 1.8, 0, .4), .12); put(1932, brass(n + 1, 1.9, 0, .7), .14)
put(1927, tick(), .6); put(1979, tick(), .6); raspberry(1931, .3, 160, 80, .3)
put(1993, thump(160, 32, .7), 1.2); horns(1993, [(75, .3), (74, .3), (75, .3), (79, 1.6)], .45); swing(2008, 2070, [(C, 3), (G, 4)], 1.0)
for at in np.arange(1998, 2068, 5): put(at, thump(140, 80, .07), .3, .3)
# 2070 the quiet river
for i, n in enumerate((60, 64, 67, 71, 72, 71, 67, 64, 65, 69, 72, 76, 74)): put(2070 + i * 15, pluck(n, .8, .4), .32)
for i in range(5): put(2076 + i * 38, low(swish(.7), 1600), .7, -.3)
for a in (2212, 2219, 2232): put(a, whistle(95, .09, 88), .2, .5)
# 2265 the medal
for n in (48, 55, 64): put(2265, brass(n, 3.2, 0, .3), .16)
tune(2280, [(G - 12, 1), (C, 1), (E, 1), (G, 2)], .4)
horns(2393, [(72, .33), (72, .33), (72, .33), (76, 1), (74, .5), (76, .5), (79, 2)], .46); put(2393, clank(), .35); put(2393, thump(130, 40, .5), .9); swing(2408, 2460, [(C, 4), (G, 4)], .9)
# 2460 up, up
swing(2460, 2535, [(C, 4), (F, 4)], .5); tune(2460, [(E, 1), (G, .67), (A, .33), (C + 12, 1), (A, 1)], .36)
put(2532, tick(), .7); put(2544, whistle(88, 1.9, 62), .3); raspberry(2548, .4, 120, 160, .3)
# 2610 the title
for i in range(3): put(2625 + i * 9, bubble(420 + i * 120, 900 + i * 250), .5); put(2625 + i * 9, pluck((60, 64, 67)[i], .6, .8), .5)
swing(2670, 2910, vol=.75); horns(2700, [(67, .67), (70, .33), (72, 1), (None, .67), (70, .33), (72, .67), (76, 1.3)], .26); engine(2806, .9, 60, .2)
put(2862, thump(180, 90, .1), .5); put(2872, boing(.5), .4)
for n in (48, 60, 64, 67, 70): put(2910, pluck(n, 1.4, .8), .4)
put(2910, tuba(36, .6), .5); raspberry(2926, .9, 170, 60, .5)

save("air")
