"""Score for GENERAL. A very dignified brass band, followed everywhere by a waddling clarinet. Times match src/General.tsx. Run: python sound/general.py"""
from kit import *

song(2865); say("general")


def reedy(note, sec):
    """A clarinet: hollow, a little proud of itself."""
    x = t(sec); p = 2 * np.pi * np.cumsum(hz(note) * (1 + .006 * np.sin(2 * np.pi * 5 * x))) / SR
    y = sum(np.sin(k * p) / k ** 1.15 for k in (1, 3, 5, 7, 9)); return low(y, 2600) * np.minimum(1, x * 45) * np.minimum(1, (sec - x) * 26) * .3
def tune(at, notes, how, vol, pan=0.0):
    for n, b in notes:
        if n: put(at, how(n, max(.1, b * .5 * .88)), vol, pan)
        at += b * 15
def horns(n, d): return brass(n, d, 0, .15)
def waddle(a, b, roots, vol=1.0):
    """Left foot, right foot."""
    for i, at in enumerate(np.arange(a, b, 15)):
        r, th = roots[(i // 4) % len(roots)]; put(at, tuba(r - 24 + (7 if i % 2 else 0), .24), .5 * vol)
        for d in (th, 7): put(at + 7.5, pluck(r + d, .14, .7), .3 * vol, .3)
        put(at + 7.5, tick(.03), .22 * vol, -.3)
def parade(a, b, roots, vol=1.0):
    for i, at in enumerate(np.arange(a, b, 7.5)):
        r, th = roots[(i // 8) % len(roots)]
        if i % 2 == 0: put(at, tuba(r - 24 + (7 if i % 4 else 0), .22), .48 * vol)
        else:
            for d in (0, th, 7): put(at, brass(r + d, .1, 0, .1), .1 * vol, .25)
        put(at, snare(), (.28 if i % 8 in (0, 6) else .11) * vol, -.2)
    for at in np.arange(a, b, 60): put(at, thump(80, 38, .4), .7 * vol)
def quack(at, vol=.5): put(at, reedy(58, .09), vol); put(at + 3, reedy(52, .14), vol)


F_, NOBLE = [(F - 12, 4), (C, 4), (C, 4), (F - 12, 4)], [(F - 12, 4), (A + 1 - 12, 4), (C, 4), (F - 12, 4)]
# a very important chest
for i in range(16): put(i * 3.75, snare(), .08 + i * .012, -.2)
tune(4, [(60, .5), (65, 1.5), (67, .5), (69, 1.5), (65, .5), (72, 2), (70, .5), (69, .5), (67, 1)], horns, .42)
for i in range(4): put(20 + i * 30, thump(80, 38, .4), .6)
put(128, swish(.2), .5); quack(137, .9); put(134, boing(.4), .4); waddle(165, 210, F_, .8)
# the zoo
waddle(210, 306, F_); tune(213, [(None, 1), (72, .5), (69, .5), (65, .5), (69, .5), (67, .5), (64, .5), (60, 1), (62, .5), (64, .5)], reedy, .3)
parade(306, 366, F_, .7)
for i, n in enumerate((65, 69, 72, 77, 81, 84)): put(412 + i * 6, pluck(n, 1.0, .5), .45, (-1) ** i * .4)
waddle(420, 480, F_, .7)
# signed, hatted, promoted
waddle(480, 592, NOBLE, .7); tune(488, [(69, .5), (70, .5), (72, 1), (69, .5), (65, .5)], reedy, .28); put(518, thump(130, 60, .12), .6); quack(521, .4)
put(598, thump(140, 45, .3), .9); put(598, clank(), .3); parade(600, 720, NOBLE, .75); tune(600, [(72, .5), (72, .25), (72, .25), (77, 1.5)], horns, .4); tune(706, [(72, .5), (77, 1)], horns, .42)
# the job
waddle(735, 825, F_); tune(765, [(65, .5), (67, .5), (69, .5), (70, .5)], reedy, .3)
put(820, whistle(92, .9, 64), .2); put(853, bubble(420, 130, .18), .9); put(855, thump(110, 60, .15), .7); quack(862, .5)
# so good at it
waddle(870, 990, NOBLE, 1.1); tune(870, [(72, .5), (74, .5), (72, .5), (69, .5), (70, 1), (67, 1), (69, .5), (65, .5), (67, .5), (64, .5), (65, 2)], reedy, .34)
for i in range(60): put(872 + i * 1.9, high(low(rng.normal(size=int(.03 * SR)), 3200), 700) * np.exp(-t(.03) * 90), .28, np.sin(i * 2.1) * .7)
# promotions
parade(990, 1260, F_, .8)
for a, n in ((1129, 65), (1175, 69), (1198, 72)): tune(a, [(n, .25), (n, .25), (n + 5, 1)], horns, .45); put(a, clank(), .4); put(a, thump(130, 45, .25), .8)
for i in range(13): put(1204 + i * 4, clank(), .2, (-1) ** i * .5); put(1204 + i * 4, pluck(72 + i, .25, .9), .35)
# the next penguin
for i, n in enumerate((65, 72, 69, 72, 62, 70, 65, 70, 60, 67, 64, 67)): put(1262 + i * 7.5, pluck(n, .9, .4), .34, (-1) ** i * .3)
waddle(1352, 1392, F_, .8); put(1392, whistle(70, .5, 84), .16)
for a, n in ((1396, 65), (1434, 69), (1482, 72)): put(a, thump(130, 55, .15), .6); put(a, horns(n, .3), .4); put(a, horns(n + 4, .3), .3)
waddle(1410, 1500, F_, .6)
# knighted
for i, (n, m) in enumerate(((53, 60), (57, 65), (58, 65), (55, 64))):
    for q in (n, m, m + 5): put(1500 + i * 30, horns(q, .95), .22)
put(1612, clank(), .3); put(1646, clank(), .5); tune(1642, [(77, .5), (81, 1.5)], lambda n, d: pluck(n, d + .5, .9), .5)
# the king
for i in range(5): put(1668 + i * 15, tick(), .35)
put(1720, bubble(300, 700), .4); put(1751, thump(150, 40, .5), 1.2); put(1751, clank(), .3); tune(1753, [(72, .33), (72, .33), (72, .33), (77, 1.6)], horns, .42)
# MAJOR GENERAL
for i in range(30): put(1806 + i * 3.7, snare(), .07 + i * .011, -.2)
put(1919, thump(170, 28, 1), 1.5); put(1919, clank(), .5); parade(1920, 1995, NOBLE, 1.2)
tune(1920, [(77, .75), (77, .25), (81, 1), (79, .5), (77, .5), (84, 2)], horns, .5); tune(1920, [(72, .75), (72, .25), (77, 1), (76, .5), (72, .5), (77, 2)], horns, .36)
# the inspection
put(1996, thump(120, 50, .2), .9)
for i in range(4): put(2004 + i * 15, snare(), .2)
for i in range(7): put(2080 + i * 17, tuba((41, 48)[i % 2], .3), .55); put(2088 + i * 17, reedy((65, 64, 63, 62, 61, 60, 59)[i], .22), .36)
# do not laugh
for i in range(9): put(2192 + i * 15, tick(), .4)
for a in (2247, 2262, 2296, 2306, 2314): put(a, reedy(80, .05), .3, .3)
x = t(1.2); put(2282, high(np.sin(2 * np.pi * np.cumsum(620 + 90 * np.sin(2 * np.pi * 9 * x) + 160 * x) / SR), 300) * .1 * np.minimum(1, (1.2 - x) * 5), 1.0)
# the record
waddle(2325, 2400, F_, .8); put(2384, reedy(53, .5), .5); put(2384, reedy(47, .5), .4)
for i in range(17): put(2410 + i * 4, bubble(420, 160, .08), .5, (-1) ** i * .4); put(2410 + i * 4, pluck(60 + i, .15, .9), .3)
tune(2476, [(72, .5), (77, 1.2)], horns, .45); put(2476, clank(), .4)
# the title
for i, n in enumerate((65, 69, 72, 77, 81)): put(2517 + i * 7.5, pluck(n, .8, .8), .5)
waddle(2590, 2625, F_, .9); put(2623, thump(120, 50, .25), .8)
tune(2628, [(60, .5), (65, 1), (69, .5), (72, 1.4)], horns, .3)
quack(2702, .4); waddle(2730, 2820, NOBLE, .9); tune(2730, [(69, .5), (72, .5), (77, 1), (76, .5), (74, .5), (72, 1), (70, .5), (67, .5)], reedy, .34)
for n in (41, 53, 60, 65, 69): put(2820, horns(n, .8), .24)
put(2820, thump(90, 40, .4), .8); quack(2846, .5)

save("general")
