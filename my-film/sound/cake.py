"""Score for CAKE. A Paris accordion that meets two Mexican trumpets. Times match src/Cake.tsx. Run: python sound/cake.py"""
from kit import *

song(3210); say("cake")
S = [0, 240, 525, 600, 720, 1065, 1140, 1245, 1425, 1650, 1935, 2130, 2355, 2535, 2700, 2850]


def reed(note, sec):
    """An accordion reed: two tongues slightly out of tune with each other."""
    x = t(sec); y = sum(np.sin(2 * np.pi * hz(note) * k * d * x + k) / k ** 1.2 for k in range(1, 8) for d in (1, 1.006))
    return low(y, 3400) * np.minimum(1, x * 40) * np.minimum(1, (sec - x) * 24) * .17
def waltz(a, b, chords, vol=1.0):
    """One low, two high, in threes."""
    for i, at in enumerate(np.arange(a, b, 10)):
        r, th = chords[(i // 6) % len(chords)]
        if i % 3 == 0: put(at, tuba(r - 24 + (7 if i % 6 else 0), .3), .45 * vol)
        else:
            for d in (0, th, 7): put(at, reed(r + d, .16), .22 * vol, .25)
def squeeze(at, notes, vol=.5, up=12):
    for n, b in notes:
        if n: put(at, reed(n + up, b / 3 * .92), vol, -.2); put(at, reed(n + up + 12, b / 3 * .8), vol * .3, .1)
        at += b * 10
def trumpets(at, notes, vol=.36):
    for n, b in notes:
        if n: put(at, brass(n + 12, b * .5 * .9, 0, .15), vol, -.3); put(at, brass(n + 8 + (n % 12 in (0, 5, 7)), b * .5 * .9, 0, .15), vol * .8, .3)
        at += b * 15
def strum(a, b, chords, vol=.3):
    """Guitars: long, short short, long."""
    for i, at in enumerate(np.arange(a, b, 7.5)):
        r, th = chords[(i // 8) % len(chords)]
        if i % 8 in (0, 2, 3, 4, 6, 7):
            for j, d in enumerate((-12, -5, 0, th, 7)): put(at + j * .35, pluck(r + d, .3, .85), vol * (1 if i % 4 == 0 else .6), .15)
        if i % 4 == 0: put(at, tuba(r - 24 + (7 if i % 8 else 0), .3), .42)
def splat(at, vol=.6): put(at, low(rng.normal(size=int(.12 * SR)), 1500) * np.exp(-t(.12) * 30), vol); put(at, bubble(500, 140, .12), vol * .7)
def stampit(at): put(at, thump(150, 40, .5), 1.2); put(at, clank(), .3); put(at + 1, brass(38, .5), .6)


PARIS, FIESTA = [(D, 3), (D, 3), (G, 3), (A - 12, 4)], [(G - 12, 4), (C, 4), (D, 4), (G - 12, 4)]
# the bill
waltz(0, 150, PARIS); squeeze(0, [(D, 2), (F, 1), (A, 3), (A, 2), (G, 1), (F, 3), (E, 2), (F, 1), (G, 2)], .4)
for i in range(14): put(16 + i * 4, tick(.04), .4)
put(70, thump(120, 40), .8); put(72, clank(), .4)
put(156, swish(.2), .5); put(158, bubble(300, 900), .5); waltz(170, 240, [(F, 4), (C, 4)], .7); put(190, clank(), .4)
# rewind, then the officers
x = t(2.1); put(240, np.sin(2 * np.pi * np.cumsum(500 + 380 * np.sin(2 * np.pi * 5 * x) + 260 * x) / SR) * .2 * np.minimum(1, (2.1 - x) * 6), .7)
put(306, clank(), .4); squeeze(312, [(A, 2), (F, 1), (D, 3)], .34); waltz(312, 366, PARIS, .6)
for i in range(6): put(370 + i * 11, thump(100, 55, .12), .6, -.6 + i * .15); put(375 + i * 11, tuba(38 + i, .2), .35)
for i in range(6): splat(452 + i * 8, .7); put(448 + i * 7, clank(), .25, (-1) ** i * .5)
put(446, thump(170, 35, .6), 1.1); trumpets(450, [(62, .5), (63, .5), (62, .5), (63, .5), (68, 1.4)], .34)
put(561, bubble(300, 1200), .6); put(563, brass(50, .4, 2), .35); squeeze(530, [(D, 1), (A - 12, 1)], .3)
# no
waltz(600, 672, PARIS, .5); put(676, swish(.15), .5); stampit(680)
# the king
waltz(720, 790, [(C, 4), (G - 12, 4)], .7)
for i in range(9): put(724 + i * 6.5, reed(76 + (i * 3) % 5, .16), .35, -.4)
for i in range(6): put(798 + i * 12, tick(), .5); put(804 + i * 12, tick(), .3)
for i in range(2): put(806 + i * 34, low(rng.normal(size=int(.7 * SR)), 500) * np.sin(np.pi * t(.7) / .7) ** 2, .8, .4)
put(872, thump(150, 40, .5), .9); trumpets(874, [(67, .5), (67, .25), (67, .25), (72, 1.4)], .4)
for i in range(38): put(880 + i * 4.4, tick(.03), .28)
waltz(930, 1060, [(C, 3), (F, 3), (G, 4), (C, 3)], .9)
stampit(1085); stampit(1111)
# the navy
strum(1140, 1245, [(C, 4), (G - 12, 4)]); trumpets(1140, [(72, .75), (72, .25), (76, 1), (79, 1), (76, .5), (79, .5), (84, 2)], .4)
for i in range(3): put(1145 + i * 34, low(swish(.8), 1400), .7)
for h in (4, 26, 48, 70, 92): put(1245 + h - 13, whistle(86, .4, 96), .16); put(1245 + h, shot(), 1.2); put(1245 + h, thump(150, 30, .7), 1.3)
for i in range(9): put(1350 + i * 5, thump(120 - i * 7, 40, .3), .8 - i * .05, (i % 3 - 1) / 2); put(1352 + i * 5, clank(), .15)
squeeze(1366, [(A, 1), (G, 1), (F, 1), (E, 3)], .3)
# the hero
strum(1425, 1650, FIESTA, .32); trumpets(1425, [(None, 1), (67, .5), (71, .5), (74, 1), (71, .5), (74, .5), (76, 1.5), (None, .5), (76, .5), (74, .5), (72, .5), (71, 1.5)], .3)
for i in range(6): put(1440 + i * 34, pluck(96 + (i * 5) % 9, .5, 1), .25, (-1) ** i * .5)
put(1537, clank(), .4); trumpets(1537, [(79, .33), (79, .33), (79, .33), (83, 2)], .38)
# the charge
for at in np.arange(1650, 1838, 15): put(at, thump(140, 80, .07), .5, -.2); put(at + 4, thump(120, 70, .07), .4); put(at + 7.5, thump(150, 85, .07), .5, .2)
strum(1650, 1838, [(A - 12, 3), (D, 3), (E, 4), (A - 12, 3)], .34); trumpets(1650, [(69, .5), (69, .25), (69, .25), (72, .5), (76, 1), (74, .5), (72, .5), (74, .5), (76, 2), (None, 1), (76, .5), (77, .5), (76, 2)], .32)
put(1846, shot(), 1.3); put(1846, thump(170, 28, 1), 1.5)
put(1850, whistle(62, .5, 90), .3)
for i, n in enumerate((69, 68, 67, 64)): put(1896 + i * 9, reed(n + 12, .4), .4)
for i in range(4): put(1868 + i * 16, swish(.2), .3, .3)
# the grave, the president, the shovel
for i, n in enumerate((57, 60, 64, 60, 56, 59, 64, 59)): put(1937 + i * 9, pluck(n, .8, .4), .4)
put(1970, thump(100, 45), .6); put(2015, thump(150, 40, .5), .9); trumpets(2015, [(72, .5), (72, .5), (76, .5), (79, 1.3)], .4); strum(2030, 2130, FIESTA, .3)
for i in range(4): put(2063 + i * 8, high(low(rng.normal(size=int(.15 * SR)), 3500), 600) * np.exp(-t(.15) * 18), .7)
put(2086, bubble(200, 1100, .3), .7); put(2088, boing(.7), .4)
# a state funeral
for i, (n, b) in enumerate(((57, 1), (57, .75), (57, .25), (57, 1), (60, .75), (59, .25), (59, .75), (57, .25), (57, .75), (56, .25), (57, 2), (64, 1), (62, 1), (60, 1), (59, 1), (57, 2))):
    at = 2130 + 15 * sum((1, .75, .25, 1, .75, .25, .75, .25, .75, .25, 2, 1, 1, 1, 1, 2)[:i]); put(at, brass(n, b * .5, 0, .2), .42); put(at, brass(n + 7, b * .5, 0, .2), .2)
for at in np.arange(2130, 2350, 30): put(at, thump(75, 40, .4), .7); put(at + 15, snare(), .25)
for i in range(4): put(2156 + i * 60, shot(), .6, -.5); put(2156 + i * 60, thump(120, 32, .7), .8, -.4)
# the mob
strum(2355, 2535, [(E, 3), (A - 12, 3), (B - 12, 4), (E, 3)], .36)
for at in np.arange(2355, 2530, 14): put(at, clank(), .13, -.5); put(at + 5, thump(170, 90, .08), .5, -.5)
trumpets(2445, [(76, .5), (77, .5), (76, .5), (74, .5), (72, .5), (71, .5), (64, 2)], .34)
# the fake one
waltz(2535, 2605, [(G - 12, 4), (D, 4)], .6)
for at in (2541, 2555, 2570, 2585): put(at, high(low(rng.normal(size=int(.07 * SR)), 2600), 500) * np.exp(-t(.07) * 45), .5)
for i in range(6): put(2608 + i * 5, thump(170, 110, .06), .4, .6 - i * .1)
put(2627, bubble(250, 900), .6)
for i in range(9): put(2632 + i * 5, thump(170, 110, .06), .45, .1 * i); put(2632 + i * 5, pluck(64 + i, .15, .9), .3)
put(2653, brass(52, .5, -4), .5); put(2654, tick(), .6)
# fine
for i in range(3): put(2705 + i * 15, tick(), .4)
put(2746, low(rng.normal(size=int(.9 * SR)), 900) * np.sin(np.pi * t(.9) / .9) ** 2, .6)
stampit(2788)
for i in range(3): put(2792 + i * 6, clank(), .4)
waltz(2800, 2850, [(G - 12, 4), (D, 4)], 1.0); trumpets(2790, [(74, .5), (76, .5), (79, 2)], .4)
# the title
for i in range(4): put(2865 + i * 9, bubble(420 + i * 90, 900 + i * 200), .5); put(2865 + i * 9, pluck((62, 66, 69, 74)[i], .6, .8), .5)
waltz(2950, 3150, PARIS, .8); squeeze(2966, [(D, 2), (F, 1), (A, 3), (A, 2), (G, 1), (F, 3), (E, 2), (G, 1), (C + 12, 3)], .34)
put(2966, thump(120, 50), .7); splat(2966, .4); put(3096, high(low(rng.normal(size=int(.09 * SR)), 2600), 500) * np.exp(-t(.09) * 40), .6); put(3112, clank(), .4)
for n in (50, 57, 62, 66, 69): put(3150, pluck(n, 1.4, .8), .4)
put(3150, tuba(38, .6), .5); put(3165, bubble(300, 1300), .4)

save("cake")
